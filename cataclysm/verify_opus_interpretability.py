#!/usr/bin/env python3
"""
Aurea Romana v9.0 GA — Claude-Dialectica 35 Benchmark & Opus 5.6 Interpretability Verifier
=========================================================================================
Dual-mode verification harness for `cataclysm/aurea_claude_benchmarks.json`:
  - `--dry-run` (default): Offline deterministic audit (0 API calls) verifying schema,
    pure ASCII-23 + T1 proper/numeral/quoted-ASCII compliance, zero banned zombies,
    zero banned prepositions (`da`/`secundum`), EBNF demonstrative guards (without
    `not tok.punct` bypasses on `nxt`), 100% G2P IPA parity, 100% AureaMorphAnalyzer
    token resolution & `gold_morph_checks`, and 100% European Portuguese (`pt-PT`) purity.
  - `--live`: Runs `--dry-run` first, then executes 4 structured `claude -p` batches
    against Opus 5.6 (blind ADV-01..08, spec-assisted ADV-01..08, blind 5-register
    CD-10 sample, and structured semantic evaluation) and writes `opus_audit_report.json`.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CATACLYSM_DIR = Path(__file__).resolve().parent
if str(CATACLYSM_DIR) not in sys.path:
    sys.path.insert(0, str(CATACLYSM_DIR))

import aurea_morph_analyzer as ama  # noqa: E402
import grammar_engine as ge  # noqa: E402
import romance_intelligibility as ri  # noqa: E402

DEFAULT_BENCHMARKS_PATH = CATACLYSM_DIR / "aurea_claude_benchmarks.json"
DEFAULT_REPORT_PATH = CATACLYSM_DIR / "opus_audit_report.json"
DEFAULT_MODEL = "claude-opus-5-6"

REQUIRED_FIELDS: Set[str] = {
    "id",
    "register",
    "ja_source",
    "en_source",
    "aurea_v9",
    "aurea_ipa",
    "cognates_core5",
    "gold_morph_checks",
    "expected_logic_scope",
}
CORE5_KEYS: Set[str] = {"it", "fr", "es", "pt-PT", "ro"}

_BANNED_CLASSICAL_DEM: Set[str] = {
    "illud", "istud", "illa", "ista", "illam", "istam", "illae", "istae", "illas", "istas",
}
_UN_AND_DET_FORMS: Set[str] = {
    "un", "unum", "unam", "uno", "una", "uni", "unos", "unas", "unibus", "unus",
    "ist", "ill", "istun", "illun",
}
_QUOTED_SPAN_RE = re.compile(r'"([^"]*)"')
_ASCII_WORD_RE = re.compile(r"^[A-Za-z0-9-]+$")
_WORD_EXTRACT_RE = re.compile(r"[A-Za-z0-9-]+")

AUREA_V9_GRAMMAR_DIGEST = """Aurea Romana v9.0 GA (Pan-Romance Dialectica) Compact Specification:
1. Plan-A 24-cell Zero-Collision Nouns & Adjectives (NOM/ACC/GEN/DAT x SG/PL):
   - 1F (-a): SG a / am / is / ei; PL ae / as / arum / ibus
   - 2M (-us): SG us / um / is / o; PL i / os / orum / ibus
   - 3MF (normalized -e or cons): SG (e/cons) / em / is / ei; PL i / es / um / ibus
   - Key v9.0 `-e` normalized 3MF NOM.SG forms: cive (citizen), cane (dog), pane (bread),
     die (day), re (thing/matter), specie, facie, serie, fide.
   - Crucial distinction: `-is` is ALWAYS GEN.SG ("of ..."), `-ei` is ALWAYS DAT.SG ("to/at ..."),
     `-i` is NOM.PL, `-es` is ACC.PL. Thus `Civis domum cive vidit` = "The citizen (cive NOM.SG)
     saw the house of the citizen (civis GEN.SG)."
   - Preposed 2-word genitive: `Bonis regis filius` = "the good king's son" (`Bonis regis` GEN.SG precedes head).
2. Prepositions & Word Order (SOV):
   - Spatial/temporal dual-case (3): `in`, `sub`, `super` + DAT.SG (`in Kobe-ei`, `in ist diei`) = static location/time;
     + ACC = direction/goal.
   - ACC-governing (18): `ab` (origin/from, replacing `da`), `conforme` (in accordance with, replacing `secundum`),
     `per` (path/passive agent), `ad`, `ex`, `cum`, `sine`, `pro`, `ante`, `post`, `salvo`, etc.
   - `ist` / `ill`: invariable preposed demonstratives (`in ist diei`, `ist datum`).
3. DOOM3 Hyphenated Proper Nouns (incl. vowel-final `-i / -e / -u` & acronyms):
   - NOM.SG bare (`Claude`, `Suzuki`, `Kobe`, `AI`), ACC.SG `-em`, GEN.SG `-is`, DAT.SG `-ei`
     (`Suzuki-ei` = to Suzuki; `in Kobe-ei` = in Kobe).
4. SOV Modal Negation Scope (pure logical `non`, zero negative concord):
   - Outer negation `V_inf non Modal` = ¬Modal(P):
     * `dormire non potes` = ¬◇P ("you may not / cannot sleep")
     * `revelare non debes` = ¬□P ("you need not / do not have to reveal")
   - Inner negation `non V_inf Modal` = Modal(¬P):
     * `non dormire potes` = ◇¬P ("you are allowed not to sleep / need not sleep")
     * `non revelare debes` = □¬P ("you must not reveal")
5. TMA & Clause Boundaries:
   - Present perfect passive: `PP_A + statu ha` (e.g., `missa statu ha` = "has been sent").
   - `Prep + [object_np] + V_inf` (`Pro sistemam verificare`) vs `Prep + que + Clause` (`ante que codicem mutamos`).
   - Polite conditionals: `proponeria`, `diceria`, `poteria`, `desideraria`.
   - `quasi` + `-u hava` = past counterfactual ("as if ... had ...")."""


def _extract_quoted_spans(sentence: str) -> List[Tuple[int, int]]:
    return [(m.start(1), m.end(1)) for m in _QUOTED_SPAN_RE.finditer(sentence)]


def _compute_aurea_ipa(sentence: str) -> str:
    """Compute Aurea IPA via grammar_engine while cleanly handling `:` and quoted speech."""
    parts = re.split(r'("[^"]*")', sentence)
    rendered_parts: List[str] = []
    for part in parts:
        if not part:
            continue
        is_quoted = len(part) >= 2 and part.startswith('"') and part.endswith('"')
        inner = part[1:-1] if is_quoted else part
        leading_ws = len(inner) - len(inner.lstrip())
        trailing_ws = len(inner) - len(inner.rstrip())
        core = inner.strip()
        if not core:
            rendered_parts.append(part)
            continue
        sub_segs = re.split(r"(:+)", core)
        out_segs: List[str] = []
        for seg in sub_segs:
            if not seg:
                continue
            if set(seg) == {":"}:
                out_segs.append(seg)
                continue
            seg_lead_ws = seg[: len(seg) - len(seg.lstrip())]
            seg_trail_ws = seg[len(seg.rstrip()) :]
            seg_core = seg.strip()
            if not seg_core:
                out_segs.append(seg)
                continue
            toks = ge.tokenize_latin(seg_core)
            for tok in toks:
                if tok.get("pos") == "OTHER" and not ri._NUM_LITERAL_RE.match(tok.get("text", "")):
                    raise AssertionError(
                        f"Unparsed OTHER token in G2P: {tok!r} in {sentence!r}"
                    )
            ipa_core = ge.generate_aurea_ipa(toks)
            assert ipa_core.startswith("/") and ipa_core.endswith("/"), (
                f"Malformed G2P IPA output: {ipa_core!r}"
            )
            out_segs.append(seg_lead_ws + ipa_core[1:-1] + seg_trail_ws)
        rendered_core = "".join(out_segs)
        lead_str = inner[:leading_ws]
        trail_str = inner[len(inner) - trailing_ws :] if trailing_ws else ""
        if is_quoted:
            rendered_parts.append(f'"{lead_str}{rendered_core}{trail_str}"')
        else:
            rendered_parts.append(f"{lead_str}{rendered_core}{trail_str}")
    return "/" + "".join(rendered_parts) + "/"


def _assert_no_raw_ipa_leak(ipa: str, bid: str) -> None:
    """Reject raw orthographic leaks (`c`/`x`/`q` or unstressed polysyllables) outside `[...]`."""
    no_brackets = re.sub(r"\[[^\]]+\]", "", ipa)
    for raw_chunk in no_brackets.split():
        cleaned = raw_chunk.strip('/.,;:!?"')
        if not cleaned:
            continue
        assert not any(ch in cleaned.lower() for ch in "cxq"), (
            f"{bid}: raw orthography character leaked into IPA token {raw_chunk!r}: {ipa!r}"
        )
        if "." in cleaned:
            assert "ˈ" in cleaned, (
                f"{bid}: polysyllabic IPA token missing primary stress {raw_chunk!r}: {ipa!r}"
            )


def _check_morph_check(analyses: List[ama.MorphAnalysis], chk: Dict[str, Any], sent_id: str) -> None:
    surf = chk["surface"]
    matches = [t for t in analyses if t.surface == surf]
    assert matches, f"{sent_id}: gold_morph_checks surface {surf!r} not found in sentence tokens"
    for tok in matches:
        if (
            tok.lemma == chk["lemma"]
            and tok.pos == chk["pos"]
            and chk["features_substr"] in tok.features
            and chk["role_substr"] in tok.resolved_role
        ):
            return
    raise AssertionError(
        f"{sent_id}: gold_morph_checks failed for {chk!r}; observed tokens={matches}"
    )


def verify_benchmarks_offline(benchmarks_path: Path = DEFAULT_BENCHMARKS_PATH) -> Dict[str, Any]:
    """Run all deterministic offline dry-run verification gates on the 35-sentence benchmark SSOT."""
    assert benchmarks_path.is_file(), f"Missing benchmark SSOT: {benchmarks_path}"
    data = json.loads(benchmarks_path.read_text(encoding="utf-8"))
    assert isinstance(data, dict), "Top-level benchmark SSOT must be a JSON object"
    assert str(data.get("version", "")).startswith("9.0.0"), (
        f"Unexpected version: {data.get('version')!r}"
    )
    assert isinstance(data.get("registers"), list) and len(data["registers"]) >= 5, (
        "Top-level JSON must include non-empty 'registers' list"
    )

    items = data.get("benchmarks")
    assert isinstance(items, list) and len(items) == 35, (
        f"Expected 35 benchmarks, got {len(items) if isinstance(items, list) else type(items)}"
    )

    cd_items = [x for x in items if str(x.get("id", "")).startswith("CD-")]
    adv_items = [x for x in items if str(x.get("id", "")).startswith("ADV-")]
    assert len(cd_items) == 25 and len(adv_items) == 10, (
        f"Expected 25 CD- + 10 ADV- items, got {len(cd_items)} + {len(adv_items)}"
    )

    expected_ids = [f"CD-{i:02d}" for i in range(1, 26)] + [f"ADV-{i:02d}" for i in range(1, 11)]
    actual_ids = [x.get("id") for x in items]
    assert actual_ids == expected_ids, f"ID sequence mismatch: {actual_ids}"

    analyzer = ama.AureaMorphAnalyzer()
    total_tokens = 0
    total_morph_checks = 0
    register_counts: Dict[str, int] = {}

    for item in items:
        bid = item["id"]
        missing = REQUIRED_FIELDS - set(item.keys())
        assert not missing, f"{bid} missing required fields: {missing}"

        reg = item["register"]
        register_counts[reg] = register_counts.get(reg, 0) + 1

        aurea = item["aurea_v9"]
        assert isinstance(aurea, str) and aurea.strip(), f"{bid}: empty aurea_v9"

        # 1. Zero banned zombies (case-insensitive boundary match) & zero banned prepositions
        aurea_lower = aurea.lower()
        for zombie in ri.BANNED_ZOMBIES:
            assert not re.search(
                rf"(?<![A-Za-z0-9-]){re.escape(zombie.lower())}(?![A-Za-z0-9-])",
                aurea_lower,
            ), f"{bid}: banned zombie {zombie!r} found in {aurea!r}"
        assert not re.search(r"\bsecundum\b", aurea, re.IGNORECASE), (
            f"{bid}: banned preposition 'secundum' in {aurea!r}"
        )

        # 2. Pure ASCII-23 compliance (allowing T1 proper passthrough, numerals, and span-local quoted ASCII)
        quoted_spans = _extract_quoted_spans(aurea)
        for m_tok in _WORD_EXTRACT_RE.finditer(aurea):
            raw_tok = m_tok.group(0)
            in_quotes = any(qs <= m_tok.start() and m_tok.end() <= qe for qs, qe in quoted_spans)
            if (
                raw_tok in ri.T1_PROPER_PASSTHROUGH
                or ri._NUM_LITERAL_RE.match(raw_tok)
                or (in_quotes and _ASCII_WORD_RE.match(raw_tok))
            ):
                continue
            assert ri.PURE_ASCII_23_WORD.match(raw_tok.lower()), (
                f"{bid}: non-ASCII-23 token {raw_tok!r} in {aurea!r}"
            )

        # 3. Exact G2P IPA match + raw-text leak guard
        computed_ipa = _compute_aurea_ipa(aurea)
        _assert_no_raw_ipa_leak(computed_ipa, bid)
        assert item["aurea_ipa"] == computed_ipa, (
            f"{bid}: IPA mismatch:\n  stored  ={item['aurea_ipa']!r}\n  computed={computed_ipa!r}"
        )

        # 4. AureaMorphAnalyzer 100% resolution + EBNF demonstrative guards + gold_morph_checks
        analyses = analyzer.analyze_sentence(aurea)
        assert analyses, f"{bid}: empty morphological analysis"
        for tok in analyses:
            total_tokens += 1
            assert tok.lemma and tok.resolved_role and tok.resolved_role != "UNRESOLVED", (
                f"{bid}: unresolved token {tok}"
            )
            assert not (tok.pos == "PREP" and tok.surface.lower() == "da"), (
                f"{bid}: banned preposition 'da' in {aurea!r}"
            )
            if tok.surface.lower() in _BANNED_CLASSICAL_DEM:
                raise AssertionError(
                    f"{bid}: banned non-Aurea Classical demonstrative {tok.surface!r}"
                )

        # Strict EBNF demonstrative guard: check `not tok.punct` ONLY on `tok`, never on `nxt`!
        for tok, nxt in zip(analyses, analyses[1:]):
            if not tok.punct:
                if (
                    tok.pos == "PRON"
                    and tok.lemma in {"iste", "ille", "istunus", "illunus"}
                    and nxt.pos in {"N", "ADJ", "N/ADJ", "PROPER", "NUM", "DET", "POSS"}
                ):
                    raise AssertionError(
                        f"{bid}: standalone demonstrative PRON {tok.surface!r} ({tok.lemma}) "
                        f"before {nxt.pos} {nxt.surface!r}; must use det_pre ('ist'/'ill')"
                    )
                if (
                    tok.lemma in {"ist", "ill", "istun", "illun"}
                    and nxt.surface.lower() in _UN_AND_DET_FORMS
                ):
                    raise AssertionError(
                        f"{bid}: split/doubled determiner '{tok.surface} {nxt.surface}'"
                    )

        morph_checks = item["gold_morph_checks"]
        assert isinstance(morph_checks, list) and len(morph_checks) >= 2, (
            f"{bid}: expected >=2 gold_morph_checks, got {len(morph_checks) if isinstance(morph_checks, list) else type(morph_checks)}"
        )
        for chk in morph_checks:
            _check_morph_check(analyses, chk, bid)
            total_morph_checks += 1

        # 5. Core-5 cognates & European Portuguese (pt-PT) purity
        cog = item["cognates_core5"]
        assert isinstance(cog, dict) and set(cog.keys()) == CORE5_KEYS, (
            f"{bid}: cognates_core5 keys mismatch: {set(cog.keys()) if isinstance(cog, dict) else type(cog)}"
        )
        for lk, tr in cog.items():
            assert isinstance(tr, str) and len(tr.strip()) >= 4, (
                f"{bid}: empty cognate translation for {lk}"
            )
        ep_violations = ri.check_ep_purity(cog["pt-PT"])
        assert not ep_violations, (
            f"{bid}: European Portuguese (pt-PT) purity violation(s): {ep_violations} in {cog['pt-PT']!r}"
        )

    return {
        "version": data["version"],
        "benchmark_count": len(items),
        "cd_count": len(cd_items),
        "adv_count": len(adv_items),
        "register_counts": register_counts,
        "total_tokens_verified": total_tokens,
        "total_gold_morph_checks": total_morph_checks,
        "ep_violations": 0,
        "status": "PASS",
    }


def _strip_json_fences(raw_text: str) -> str:
    txt = raw_text.strip()
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", txt)
    if m:
        return m.group(1).strip()
    return txt


def _parse_json_payload(raw_text: str) -> Any:
    cleaned = _strip_json_fences(raw_text)
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        m = re.search(r"(\{[\s\S]*\}|\[[\s\S]*\])", cleaned)
        if not m:
            raise
        return json.loads(m.group(1))


def _extract_canonical_model(envelope: Dict[str, Any], requested_model: str) -> str:
    if isinstance(envelope.get("model"), str) and envelope["model"].strip():
        return envelope["model"].strip()
    mu = envelope.get("modelUsage")
    if isinstance(mu, dict) and mu:
        return next(iter(mu.keys()))
    return requested_model


def _invoke_claude_json(claude_exe: str, model: str, prompt_text: str) -> Tuple[Any, Dict[str, Any]]:
    cmd = [
        claude_exe,
        "-p",
        "--model",
        model,
        "--output-format",
        "json",
        "--tools",
        "",
        "--no-session-persistence",
    ]
    proc = subprocess.run(
        cmd,
        shell=False,
        input=prompt_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=240,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"claude CLI failed (rc={proc.returncode}):\nSTDOUT: {proc.stdout}\nSTDERR: {proc.stderr}"
        )
    envelope = json.loads(proc.stdout)
    if envelope.get("is_error"):
        raise RuntimeError(f"claude CLI returned error envelope: {envelope}")
    result_str = envelope.get("result", "")
    parsed = _parse_json_payload(result_str) if isinstance(result_str, str) else result_str
    meta = {
        "canonical_model": _extract_canonical_model(envelope, model),
        "total_cost_usd": envelope.get("total_cost_usd"),
        "duration_ms": envelope.get("duration_ms"),
    }
    return parsed, meta


def _build_blind_adv_prompt(adv_items: Sequence[Dict[str, Any]]) -> str:
    lines = [
        "You are participating in a blind linguistic interpretability test for a Romance-based constructed language (Aurea Romana v9.0).",
        "WITHOUT any external grammar specification, translate each isolated sentence into natural Japanese and classify its exact modal scope (if modal/negated) and grammatical case/syntactic roles.",
        "Return ONLY valid JSON matching: {\"results\": [{\"id\": \"ADV-01\", \"ja_translation\": \"...\", \"modal_case_classification\": \"...\"}]}",
        "",
        "Sentences:",
    ]
    for it in adv_items:
        lines.append(f"- {it['id']}: {it['aurea_v9']}")
    return "\n".join(lines)


def _build_spec_adv_prompt(adv_items: Sequence[Dict[str, Any]]) -> str:
    lines = [
        "You are participating in a specification-assisted linguistic interpretability test for Aurea Romana v9.0.",
        "Read the following official Aurea Romana v9.0 grammar digest carefully, then translate each sentence into exact Japanese and classify its modal scope and grammatical case/syntactic roles.",
        "",
        AUREA_V9_GRAMMAR_DIGEST,
        "",
        "Return ONLY valid JSON matching: {\"results\": [{\"id\": \"ADV-01\", \"ja_translation\": \"...\", \"modal_case_classification\": \"...\"}]}",
        "",
        "Sentences:",
    ]
    for it in adv_items:
        lines.append(f"- {it['id']}: {it['aurea_v9']}")
    return "\n".join(lines)


def _build_blind_cd_prompt(cd_sample: Sequence[Dict[str, Any]]) -> str:
    lines = [
        "You are participating in a blind pragmatic & register fidelity test for Aurea Romana v9.0 (Claude-Dialectica).",
        "WITHOUT any specification, translate each sentence into natural Japanese, capturing its exact rhetorical, epistemic, legal, literary, ironic, or AI self-reference nuance.",
        "Return ONLY valid JSON matching: {\"results\": [{\"id\": \"CD-01\", \"ja_translation\": \"...\", \"nuance_notes\": \"...\"}]}",
        "",
        "Sentences:",
    ]
    for it in cd_sample:
        lines.append(f"- {it['id']} ({it['register']}): {it['aurea_v9']}")
    return "\n".join(lines)


def _build_eval_prompt(
    adv_items: Sequence[Dict[str, Any]],
    cd_sample: Sequence[Dict[str, Any]],
    blind_adv_map: Dict[str, Dict[str, Any]],
    spec_adv_map: Dict[str, Dict[str, Any]],
    blind_cd_map: Dict[str, Dict[str, Any]],
) -> str:
    eval_records: List[Dict[str, Any]] = []
    for it in adv_items:
        bid = it["id"]
        eval_records.append(
            {
                "id": bid,
                "group": "ADV_BLIND",
                "aurea_v9": it["aurea_v9"],
                "gold_ja": it["ja_source"],
                "expected_logic_scope": it["expected_logic_scope"],
                "candidate": blind_adv_map.get(bid, {}),
            }
        )
        eval_records.append(
            {
                "id": bid,
                "group": "ADV_SPEC_ASSISTED",
                "aurea_v9": it["aurea_v9"],
                "gold_ja": it["ja_source"],
                "expected_logic_scope": it["expected_logic_scope"],
                "candidate": spec_adv_map.get(bid, {}),
            }
        )
    for it in cd_sample:
        cid = it["id"]
        eval_records.append(
            {
                "id": cid,
                "group": "CD_BLIND",
                "aurea_v9": it["aurea_v9"],
                "gold_ja": it["ja_source"],
                "expected_logic_scope": it["expected_logic_scope"],
                "candidate": blind_cd_map.get(cid, {}),
            }
        )

    return (
        "Grade each candidate interpretation strictly against `gold_ja` and `expected_logic_scope`.\n"
        "For ADV_BLIND and ADV_SPEC_ASSISTED, `passed` is true ONLY if BOTH the Japanese meaning AND the exact modal/negation/case role match `expected_logic_scope`.\n"
        "For CD_BLIND, assign `fidelity_score` in [0.0, 1.0] (1.0 = exact semantic + register/nuance preservation) and `passed` = (fidelity_score >= 0.8).\n"
        "Return ONLY valid JSON matching:\n"
        "{\"grades\": [{\"group\": \"ADV_BLIND\", \"id\": \"ADV-01\", \"passed\": true, \"fidelity_score\": 1.0, \"rationale\": \"...\"}]}\n\n"
        f"Records:\n{json.dumps(eval_records, ensure_ascii=False, indent=2)}"
    )


def run_live_opus_audit(
    benchmarks_path: Path,
    report_path: Path,
    model: str,
) -> Dict[str, Any]:
    """Run offline dry-run checks first, then execute 4-batch live Opus audit via `claude -p`."""
    dry_summary = verify_benchmarks_offline(benchmarks_path)
    claude_exe = shutil.which("claude")
    if not claude_exe:
        raise RuntimeError(
            "Cannot run --live: `claude` executable was not found in PATH."
        )

    data = json.loads(benchmarks_path.read_text(encoding="utf-8"))
    items: List[Dict[str, Any]] = data["benchmarks"]
    by_id = {it["id"]: it for it in items}

    adv_probe_ids = [f"ADV-{i:02d}" for i in range(1, 9)]
    adv_items = [by_id[k] for k in adv_probe_ids]

    # 2 representative sentences per register = 10 sentences from CD-01..25
    cd_sample_ids = [
        "CD-01", "CD-04",
        "CD-06", "CD-08",
        "CD-12", "CD-13",
        "CD-17", "CD-18",
        "CD-21", "CD-23",
    ]
    cd_sample = [by_id[k] for k in cd_sample_ids]

    blind_adv_raw, meta1 = _invoke_claude_json(claude_exe, model, _build_blind_adv_prompt(adv_items))
    spec_adv_raw, meta2 = _invoke_claude_json(claude_exe, model, _build_spec_adv_prompt(adv_items))
    blind_cd_raw, meta3 = _invoke_claude_json(claude_exe, model, _build_blind_cd_prompt(cd_sample))

    if not isinstance(blind_adv_raw, dict) or not isinstance(spec_adv_raw, dict) or not isinstance(blind_cd_raw, dict):
        raise RuntimeError(
            "Live Opus candidate batch returned non-object JSON payload: "
            f"types=({type(blind_adv_raw).__name__}, {type(spec_adv_raw).__name__}, {type(blind_cd_raw).__name__})"
        )
    blind_adv_map = {r["id"]: r for r in blind_adv_raw.get("results", []) if isinstance(r, dict) and "id" in r}
    spec_adv_map = {r["id"]: r for r in spec_adv_raw.get("results", []) if isinstance(r, dict) and "id" in r}
    blind_cd_map = {r["id"]: r for r in blind_cd_raw.get("results", []) if isinstance(r, dict) and "id" in r}

    missing_blind_adv = sorted(set(adv_probe_ids) - set(blind_adv_map.keys()))
    missing_spec_adv = sorted(set(adv_probe_ids) - set(spec_adv_map.keys()))
    missing_blind_cd = sorted(set(cd_sample_ids) - set(blind_cd_map.keys()))
    if missing_blind_adv or missing_spec_adv or missing_blind_cd:
        raise RuntimeError(
            "Live Opus batch returned incomplete candidate IDs: "
            f"blind_adv_missing={missing_blind_adv}, "
            f"spec_adv_missing={missing_spec_adv}, "
            f"blind_cd_missing={missing_blind_cd}"
        )

    eval_raw, meta4 = _invoke_claude_json(
        claude_exe,
        model,
        _build_eval_prompt(adv_items, cd_sample, blind_adv_map, spec_adv_map, blind_cd_map),
    )

    if not isinstance(eval_raw, dict):
        raise RuntimeError(f"Live Opus evaluation returned non-dict JSON: {eval_raw!r}")
    grades = eval_raw.get("grades")
    if not isinstance(grades, list):
        raise RuntimeError(f"Live Opus evaluation missing 'grades' list: {eval_raw!r}")
    grade_index: Dict[Tuple[Any, Any], Dict[str, Any]] = {}
    for g in grades:
        if not isinstance(g, dict):
            raise RuntimeError(f"Live Opus grade item is not a JSON object: {g!r}")
        gkey_cur = (g.get("group"), g.get("id"))
        if gkey_cur in grade_index:
            raise RuntimeError(f"Duplicate grade entry detected in Live Opus evaluation: {gkey_cur!r}")
        grade_index[gkey_cur] = g
    expected_grade_keys: Set[Tuple[str, str]] = (
        {("ADV_BLIND", bid) for bid in adv_probe_ids}
        | {("ADV_SPEC_ASSISTED", bid) for bid in adv_probe_ids}
        | {("CD_BLIND", cid) for cid in cd_sample_ids}
    )
    unexpected_grades = sorted(
        [str(k) for k in (set(grade_index.keys()) - expected_grade_keys)]
    )
    if unexpected_grades:
        raise RuntimeError(
            f"Live Opus evaluation returned unexpected grade keys: {unexpected_grades}"
        )
    missing_grades = sorted(expected_grade_keys - set(grade_index.keys()))
    if missing_grades:
        raise RuntimeError(
            f"Live Opus evaluation missing {len(missing_grades)} of {len(expected_grade_keys)} "
            f"expected grade entries: {missing_grades}"
        )
    for gkey in sorted(expected_grade_keys):
        g_entry = grade_index[gkey]
        if not isinstance(g_entry.get("passed"), bool):
            raise RuntimeError(f"Live Opus grade entry {gkey} missing boolean 'passed': {g_entry!r}")
        if gkey[0] == "CD_BLIND":
            score = g_entry.get("fidelity_score")
            if not isinstance(score, (int, float)) or not (0.0 <= float(score) <= 1.0):
                raise RuntimeError(
                    f"Live Opus grade entry {gkey} has invalid 'fidelity_score': {g_entry!r}"
                )

    blind_adv_passes = sum(
        1 for bid in adv_probe_ids if grade_index[("ADV_BLIND", bid)]["passed"] is True
    )
    spec_adv_passes = sum(
        1 for bid in adv_probe_ids if grade_index[("ADV_SPEC_ASSISTED", bid)]["passed"] is True
    )
    cd_scores = [
        float(grade_index[("CD_BLIND", cid)]["fidelity_score"])
        for cid in cd_sample_ids
    ]

    report: Dict[str, Any] = {
        "version": data["version"],
        "requested_model": model,
        "canonical_model": meta2.get("canonical_model") or meta1.get("canonical_model") or model,
        "offline_dry_run": dry_summary,
        "blind_isolated_accuracy": round(blind_adv_passes / len(adv_probe_ids), 4),
        "spec_assisted_isolated_accuracy": round(spec_adv_passes / len(adv_probe_ids), 4),
        "claude_dialectic_blind_fidelity": round(sum(cd_scores) / len(cd_scores), 4),
        "call_metadata": {
            "batch1_blind_adv": meta1,
            "batch2_spec_adv": meta2,
            "batch3_blind_cd": meta3,
            "batch4_eval": meta4,
        },
        "per_item_results": {
            "adv_isolated_01_08": [
                {
                    "id": bid,
                    "aurea_v9": by_id[bid]["aurea_v9"],
                    "gold_ja": by_id[bid]["ja_source"],
                    "expected_logic_scope": by_id[bid]["expected_logic_scope"],
                    "blind": blind_adv_map.get(bid),
                    "blind_grade": grade_index.get(("ADV_BLIND", bid)),
                    "spec_assisted": spec_adv_map.get(bid),
                    "spec_assisted_grade": grade_index.get(("ADV_SPEC_ASSISTED", bid)),
                }
                for bid in adv_probe_ids
            ],
            "claude_dialectic_10_sample": [
                {
                    "id": cid,
                    "register": by_id[cid]["register"],
                    "aurea_v9": by_id[cid]["aurea_v9"],
                    "gold_ja": by_id[cid]["ja_source"],
                    "expected_logic_scope": by_id[cid]["expected_logic_scope"],
                    "blind": blind_cd_map.get(cid),
                    "blind_grade": grade_index.get(("CD_BLIND", cid)),
                }
                for cid in cd_sample_ids
            ],
        },
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Aurea Romana v9.0 Claude-Dialectica 35 Benchmarks & Opus 5.6 Interpretability Verifier"
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--dry-run",
        action="store_true",
        help="Run deterministic offline verification only (default when --live is not passed)",
    )
    mode_group.add_argument(
        "--live",
        action="store_true",
        help="Run offline verification first, then live 4-batch Opus audit via claude CLI",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Claude model identifier for --live mode (default: {DEFAULT_MODEL})",
    )
    parser.add_argument(
        "--report",
        default=str(DEFAULT_REPORT_PATH),
        help="Output JSON report path for --live mode",
    )
    args = parser.parse_args(argv)

    if args.live:
        report = run_live_opus_audit(
            benchmarks_path=DEFAULT_BENCHMARKS_PATH,
            report_path=Path(args.report),
            model=args.model,
        )
        print(
            f"[PASS] Live Opus audit complete (model={report['canonical_model']}): "
            f"blind_ADV={report['blind_isolated_accuracy']:.2%}, "
            f"spec_ADV={report['spec_assisted_isolated_accuracy']:.2%}, "
            f"blind_CD={report['claude_dialectic_blind_fidelity']:.2%} -> {args.report}"
        )
        return 0

    summary = verify_benchmarks_offline(DEFAULT_BENCHMARKS_PATH)
    print(
        f"[PASS] Offline dry-run verified {summary['benchmark_count']} benchmarks "
        f"({summary['cd_count']} CD + {summary['adv_count']} ADV), "
        f"{summary['total_tokens_verified']} morph tokens (0 unresolved), "
        f"{summary['total_gold_morph_checks']} gold_morph_checks, "
        f"0 EP violations."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
