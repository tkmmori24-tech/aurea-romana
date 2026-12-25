#!/usr/bin/env python3
"""
Aurea Romana v9.0 GA — Pan-Romance Mutual Intelligibility (PRMI) & European Portuguese (EP) Purity Engine
=========================================================================================================
Pure Python 3 stdlib quantitative analyzer (zero external dependencies) operating on
`cataclysm/pan_romance_matrix.json`:
  1. Diacritic-folded & Romance-orthography-normalized Levenshtein similarity,
     character bigram Dice similarity, and cognate stem overlap -> composite PRMI (0.0-100.0%).
  2. Centroid & Minimax Distance Proof across all 9 Romance languages (IT/FR/ES/PT-PT/RO + SC/CA/OC/GL)
     and Classical Latin (LA), comparing Aurea Romana v9.0 as a Pan-Romance hub against every single
     natural Romance language.
  3. Deterministic European Portuguese (pt-PT / EP) purity checker (`check_ep_purity(text)`).
  4. Schema, ASCII-23, zero-zombie, G2P IPA, and AureaMorphAnalyzer `--check` gate.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CATACLYSM_DIR = Path(__file__).resolve().parent
MATRIX_PATH = CATACLYSM_DIR / "pan_romance_matrix.json"

CORE_5: Tuple[str, ...] = ("it", "fr", "es", "pt-PT", "ro")
EXTENDED_4: Tuple[str, ...] = ("sc", "ca", "oc", "gl")
ROMANCE_9: Tuple[str, ...] = CORE_5 + EXTENDED_4
ALL_TARGET_LANGS: Tuple[str, ...] = ("la",) + ROMANCE_9

PURE_ASCII_23_WORD = re.compile(r"^[abcdefghijlmnopqrstuvxz-]+$")
_NUM_LITERAL_RE = re.compile(r"^\d+(?:-\d+)*$")

T1_PROPER_PASSTHROUGH = {
    "Tanaka", "Tanakam", "Tanakis", "Tanakei",
    "Tokyo", "Tokyonem", "Tokyonis", "Tokyonei",
    "Sato", "Satonem", "Satonis", "Satonei",
    "Python", "Pythonem", "Pythonis", "Pythonei",
    "iPhone", "iPhone-em", "iPhone-is", "iPhone-ei",
    "AI", "AI-em", "AI-is", "AI-ei",
    "API", "API-em", "API-is", "API-ei",
    "PDF", "PDF-em", "CPU",
    "JSON", "JSON-em", "CSV", "CSV-em", "SQL", "SQL-em",
    "Wi-Fi", "Wi-Fi-em", "Euro", "Shinjuku", "Osaka",
    "Suzuki", "Suzuki-em", "Suzuki-is", "Suzuki-ei",
    "Claude", "Claude-em", "Claude-is", "Claude-ei",
    "Kobe", "Kobe-em", "Kobe-is", "Kobe-ei",
    "Kyushu", "Kyushu-em", "Kyushu-is", "Kyushu-ei",
    "Washington", "Washingtonem", "Washingtonis", "Washingtonei",
}

BANNED_ZOMBIES = (
    "systema", "bicyclus", "ille-tuo", "Nemo librum non habet",
    "cum gusto", "cafeario", "intellectrum", "tresginta",
    "Hodie-nox", "hodie-nox", "ille-meo", "illi-nostre",
    "Vamos ad hotelum ire", "Vamos statim partire",
    "In silvae pluit", "In stationi manevi", "In ist noctem",
    "In examini", "Meo novus", "Meo nominem", "Tuo epistulam",
)

# --- European Portuguese (EP) purity rules (SSOT: cataclysm/pan_romance_matrix.json) ---
@lru_cache(maxsize=1)
def _load_ep_rules() -> Tuple[re.Pattern[str], re.Pattern[str], re.Pattern[str], re.Pattern[str], re.Pattern[str]]:
    matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))
    ep_rules = matrix["ep_norm_rules"]
    pats = ep_rules["banned_bp_patterns"]
    return (
        re.compile(pats[0], re.IGNORECASE),
        re.compile(pats[1], re.IGNORECASE),
        re.compile(pats[2], re.IGNORECASE),
        re.compile(pats[3], re.IGNORECASE),
        re.compile(ep_rules["conditional_se_followers_pattern"], re.IGNORECASE),
    )


_SENTENCE_SPLIT_RE = re.compile(r'(?:\r?\n)+|(?<=[.!?;:])["\'”’»)\]]*\s+|(?<=[—–(\[«])\s*')
_LEADING_PUNCT_RE = re.compile(r'^[\s—–\-("\'\[«“‘„‹…]+')


def check_ep_purity(text: str) -> List[str]:
    """
    Deterministically check European Portuguese (pt-PT) purity against SSOT rules in
    `cataclysm/pan_romance_matrix.json` (`ep_norm_rules`).
    Returns a list of violation descriptions (empty list [] = pure EP).
    """
    if not text or not text.strip():
        return []
    bp_gerund_re, bp_voce_re, bp_lexicon_re, ep_sent_start_clitic_re, ep_cond_se_followers = _load_ep_rules()
    violations: List[str] = []

    for m in bp_gerund_re.finditer(text):
        violations.append(f"BP_PROGRESSIVE_GERUND: {m.group(0)!r} (EP requires 'estar a + Inf')")

    for m in bp_voce_re.finditer(text):
        violations.append(f"BP_PRONOUN_VOCE: {m.group(0)!r} (EP standard uses 'tu')")

    for m in bp_lexicon_re.finditer(text):
        violations.append(f"BP_LEXICON_LEAK: {m.group(0)!r} (use EP equivalent)")

    _SPAN_SPLIT_RE = re.compile(r'(?:\r?\n)+|(?<=[.!?;:,])["\'”’»)\]]*\s+|[(\[«]|(?<=[—–])\s*')
    for clause in _SPAN_SPLIT_RE.split(text.strip()):
        clause_s = _LEADING_PUNCT_RE.sub("", clause.strip())
        if not clause_s or clause_s.rstrip('"\'”’»)]').endswith("?"):
            continue
        m_cl = ep_sent_start_clitic_re.match(clause_s)
        if m_cl:
            pron = m_cl.group(1)
            after_pron = clause_s[m_cl.end(1) :].strip()
            # Distinguish EP conditional subordinator 'Se <fut-subj/impf-subj/copula/neg/subj-pron>...'
            # from BP sentence-initial proclitic 'Se <pres-ind-verb>' (e.g. 'Se vê o erro' vs EP 'Se vir o erro' / 'Vê-se o erro')
            if pron.lower() == "se" and ep_cond_se_followers.match(after_pron):
                continue
            violations.append(
                f"BP_SENTENCE_INITIAL_CLITIC: {m_cl.group(0)!r} in {clause_s!r} "
                "(EP requires enclisis in unconditioned affirmative main clauses)"
            )

    return violations


# --- Romance Orthography Normalization & Similarity ---
_ORTHO_SUBS: Tuple[Tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"oe|ae"), "e"),
    (re.compile(r"ph"), "f"),
    (re.compile(r"th"), "t"),
    (re.compile(r"qu"), "k"),
    (re.compile(r"gu(?=[ei])"), "g"),
    (re.compile(r"ch(?=[ei])"), "k"),  # IT/RO/SC ch+e/i = [k]
    (re.compile(r"gh(?=[ei])"), "g"),  # IT/RO/SC gh+e/i = [g]
    (re.compile(r"ch"), "c"),
    (re.compile(r"lh|ll|gli(?=[aeiou])|gl(?=[i])"), "l"),
    (re.compile(r"nh|gn|ny"), "n"),
    (re.compile(r"tz|ts|zz|sc(?=[ei])"), "s"),
    (re.compile(r"eau|au|ou"), "o"),
    (re.compile(r"ie|ia(?=[rt])|uo|ue|ua(?=[rt])|oa|ea"), "e"),
    (re.compile(r"ct|pt|it(?=[aeiou]|$)"), "t"),
    (re.compile(r"c(?=[ei])"), "s"),
    (re.compile(r"c"), "k"),
    (re.compile(r"w|v"), "b"),
    (re.compile(r"y"), "i"),
    (re.compile(r"^h"), ""),
    (re.compile(r"^e(?=(?:st|sk|sp|kr|kl|pl|fl))"), ""),
    (re.compile(r"([a-z])\1+"), r"\1"),
)

_ARTICLES_AND_CLITICS = {
    "il", "lo", "la", "i", "gli", "le", "l", "un", "uno", "una", "unha", "unu", "um", "uma", "une",
    "el", "los", "las", "o", "a", "os", "as", "su", "sa", "sos", "sas", "s", "d", "du", "des", "del",
    "al", "ao", "à", "do", "da", "dos", "das", "no", "na", "nos", "nas", "pel", "pelo", "pola", "coa",
    "els", "les", "pels",
}

_STEM_SUFFIX_RE = re.compile(
    r"(?:ibus|orum|arum|erunt|iamo|amos|emos|imos|ates|etes|ites|ando|endo|iendo|"
    r"mente|zione|sion|tion|ment|ura|ate|ade|eza|eia|ia|"
    r"um|am|em|us|os|as|es|is|ei|ul|le|ao|oes|"
    r"ar|er|ir|re|nt|it|at|et|a|e|i|o|u|s)$"
)


def fold_diacritics(text: str) -> str:
    """Fold diacritics and ligatures to base lowercase ASCII characters."""
    s = text.replace("œ", "oe").replace("Œ", "oe").replace("æ", "ae").replace("Æ", "ae").replace("ß", "ss")
    nfd = unicodedata.normalize("NFD", s)
    stripped = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return stripped.lower()


def _normalize_token_ortho(tok: str) -> str:
    s = fold_diacritics(tok)
    for pat, repl in _ORTHO_SUBS:
        s = pat.sub(repl, s)
    return s


def _stem_token(norm_tok: str) -> str:
    st = _STEM_SUFFIX_RE.sub("", norm_tok)
    return st if len(st) >= 2 else norm_tok


def normalize_romance_orthography(text: str, *, stem: bool = False) -> List[str]:
    """Tokenize and normalize a sentence across Pan-Romance diachronic spelling conventions."""
    folded = fold_diacritics(text)
    raw = re.findall(r"[a-z0-9]+", folded)
    out: List[str] = []
    for w in raw:
        if w in _ARTICLES_AND_CLITICS:
            continue
        nw = _normalize_token_ortho(w)
        if stem:
            nw = _stem_token(nw)
        if nw:
            out.append(nw)
    return out if out else [_normalize_token_ortho(w) for w in raw]


def _levenshtein_distance(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr.append(min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def levenshtein_similarity(a: str, b: str) -> float:
    """Order-invariant token-aligned normalized Levenshtein similarity across Romance orthography."""
    ta = normalize_romance_orthography(a, stem=True)
    tb = normalize_romance_orthography(b, stem=True)
    if not ta or not tb:
        return 0.0

    def _one_side(xs: List[str], ys: List[str]) -> float:
        tot_w, tot_s = 0.0, 0.0
        for x in xs:
            w = float(max(len(x), 1))
            best = max(1.0 - _levenshtein_distance(x, y) / max(len(x), len(y), 1) for y in ys)
            tot_w += w
            tot_s += w * best
        return tot_s / max(tot_w, 1.0)

    return 0.5 * (_one_side(ta, tb) + _one_side(tb, ta))


def bigram_dice_similarity(a: str, b: str) -> float:
    """Character bigram Dice similarity on Romance-orthography-normalized stems."""
    sa = "_".join(normalize_romance_orthography(a, stem=True))
    sb = "_".join(normalize_romance_orthography(b, stem=True))
    if not sa or not sb:
        return 0.0
    if len(sa) < 2 or len(sb) < 2:
        return 1.0 if sa == sb else 0.0
    ba = Counter(sa[i : i + 2] for i in range(len(sa) - 1))
    bb = Counter(sb[i : i + 2] for i in range(len(sb) - 1))
    overlap = sum((ba & bb).values())
    total = sum(ba.values()) + sum(bb.values())
    return (2.0 * overlap / total) if total > 0 else 0.0


def _token_cognate_score(s1: str, s2: str) -> float:
    if s1 == s2:
        return 1.0
    if not s1 or not s2:
        return 0.0
    pref = 0
    for c1, c2 in zip(s1, s2):
        if c1 == c2:
            pref += 1
        else:
            break
    pref_sim = pref / max(len(s1), len(s2))
    edit_sim = 1.0 - (_levenshtein_distance(s1, s2) / max(len(s1), len(s2)))
    best = max(edit_sim, 0.5 * edit_sim + 0.5 * pref_sim)
    return best if best >= 0.50 else 0.0


def cognate_stem_overlap(a: str, b: str) -> float:
    stems_a = normalize_romance_orthography(a, stem=True)
    stems_b = normalize_romance_orthography(b, stem=True)
    if not stems_a or not stems_b:
        return 0.0
    score_ab = sum(max(_token_cognate_score(sa, sb) for sb in stems_b) for sa in stems_a) / len(stems_a)
    score_ba = sum(max(_token_cognate_score(sb, sa) for sa in stems_a) for sb in stems_b) / len(stems_b)
    return 0.5 * (score_ab + score_ba)


def compute_sentence_prmi(a: str, b: str) -> float:
    """Compute composite PRMI (0.0-100.0%) between two parallel sentences."""
    lev = levenshtein_similarity(a, b)
    dice = bigram_dice_similarity(a, b)
    cog = cognate_stem_overlap(a, b)
    score = 100.0 * (0.35 * lev + 0.30 * dice + 0.35 * cog)
    return round(max(0.0, min(100.0, score)), 2)


def _get_sentence_text(entry: Dict[str, Any], lang: str) -> str:
    if lang == "la":
        return entry["la"]
    if lang == "aurea":
        return entry["aurea"]
    return entry["translations"][lang]


def compute_prmi_report(matrix: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Compute full Pan-Romance Mutual Intelligibility (PRMI) scores and Centroid / Minimax
    Distance proof across all 30 parallel sentences.
    """
    if matrix is None:
        matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))

    sents: List[Dict[str, Any]] = matrix["parallel_sentences_30"]
    n_sents = len(sents)

    # 1. Aurea v9.0 -> each target language (LA + 9 Romance)
    aurea_pairwise: Dict[str, Dict[str, float]] = {}
    for lang in ALL_TARGET_LANGS:
        levs, dices, cogs, prmis = [], [], [], []
        for entry in sents:
            sa = entry["aurea"]
            sb = _get_sentence_text(entry, lang)
            levs.append(levenshtein_similarity(sa, sb) * 100.0)
            dices.append(bigram_dice_similarity(sa, sb) * 100.0)
            cogs.append(cognate_stem_overlap(sa, sb) * 100.0)
            prmis.append(compute_sentence_prmi(sa, sb))
        aurea_pairwise[lang] = {
            "prmi": round(sum(prmis) / n_sents, 2),
            "distance": round(100.0 - (sum(prmis) / n_sents), 2),
            "levenshtein_pct": round(sum(levs) / n_sents, 2),
            "bigram_dice_pct": round(sum(dices) / n_sents, 2),
            "cognate_overlap_pct": round(sum(cogs) / n_sents, 2),
        }

    # 2. Candidate hub comparison: Aurea v9.0 vs each natural Romance language as a hub
    candidate_hubs: Tuple[str, ...] = ("aurea",) + ROMANCE_9
    hub_comparison: Dict[str, Dict[str, Any]] = {}
    for hub in candidate_hubs:
        per_lang_prmi: Dict[str, float] = {}
        for tgt in ROMANCE_9:
            if hub == tgt:
                per_lang_prmi[tgt] = 100.0
            else:
                vals = [
                    compute_sentence_prmi(_get_sentence_text(e, hub), _get_sentence_text(e, tgt))
                    for e in sents
                ]
                per_lang_prmi[tgt] = round(sum(vals) / n_sents, 2)

        other_targets = [t for t in ROMANCE_9 if t != hub]
        core5_vals = [per_lang_prmi[t] for t in CORE_5 if t != hub]
        ext4_vals = [per_lang_prmi[t] for t in EXTENDED_4 if t != hub]
        other_vals = [per_lang_prmi[t] for t in other_targets]

        worst_lang = min(other_targets, key=lambda t: per_lang_prmi[t])
        worst_prmi = per_lang_prmi[worst_lang]
        minimax_dist = round(100.0 - worst_prmi, 2)

        east_targets = [per_lang_prmi[t] for t in ("it", "ro") if t != hub]
        west_targets = [per_lang_prmi[t] for t in ("es", "pt-PT", "fr", "ca", "oc", "gl") if t != hub]
        south_targets = [per_lang_prmi[t] for t in ("sc",) if t != hub]
        east_avg = round(sum(east_targets) / len(east_targets), 2) if east_targets else None
        west_avg = round(sum(west_targets) / len(west_targets), 2) if west_targets else None
        south_avg = round(sum(south_targets) / len(south_targets), 2) if south_targets else None
        branch_vals = [v for v in (east_avg, west_avg, south_avg) if v is not None]
        branch_spread = round(max(branch_vals) - min(branch_vals), 2) if len(branch_vals) >= 2 else 0.0
        ew_spread = round(abs((east_avg or 0.0) - (west_avg or 0.0)), 2)

        hub_comparison[hub] = {
            "core5_avg_prmi": round(sum(core5_vals) / len(core5_vals), 2),
            "ext4_avg_prmi": round(sum(ext4_vals) / len(ext4_vals), 2),
            "all9_avg_prmi": round(sum(other_vals) / len(other_vals), 2),
            "cross_lang_avg_prmi": round(sum(other_vals) / len(other_vals), 2),
            "minimax_worst_distance": minimax_dist,
            "worst_target_lang": worst_lang,
            "worst_target_prmi": worst_prmi,
            "east_avg_prmi": east_avg,
            "west_avg_prmi": west_avg,
            "south_avg_prmi": south_avg,
            "east_west_spread": ew_spread,
            "branch_spread": branch_spread,
            "per_lang_prmi": per_lang_prmi,
        }

    # Rank hubs by lowest minimax_worst_distance (tie-break: highest cross_lang_avg_prmi)
    ranked_minimax = sorted(
        candidate_hubs,
        key=lambda h: (hub_comparison[h]["minimax_worst_distance"], -hub_comparison[h]["cross_lang_avg_prmi"]),
    )
    ranked_cross_avg = sorted(
        candidate_hubs,
        key=lambda h: -hub_comparison[h]["cross_lang_avg_prmi"],
    )

    # Category breakdown for Aurea v9.0
    by_category: Dict[str, Dict[str, float]] = {}
    categories = sorted({e["category"] for e in sents})
    for cat in categories:
        cat_sents = [e for e in sents if e["category"] == cat]
        cat_scores: Dict[str, float] = {}
        for tgt in ROMANCE_9:
            vals = [compute_sentence_prmi(e["aurea"], e["translations"][tgt]) for e in cat_sents]
            cat_scores[tgt] = round(sum(vals) / len(vals), 2)
        cat_scores["all9_avg"] = round(sum(cat_scores[t] for t in ROMANCE_9) / len(ROMANCE_9), 2)
        by_category[cat] = cat_scores

    return {
        "version": matrix.get("version", "9.0.0"),
        "sentence_count": n_sents,
        "aurea_pairwise": aurea_pairwise,
        "hub_comparison": hub_comparison,
        "centroid_proof": {
            "minimax_rank": ranked_minimax,
            "cross_avg_rank": ranked_cross_avg,
            "aurea_is_minimax_optimal": ranked_minimax[0] == "aurea",
            "aurea_is_cross_avg_optimal": ranked_cross_avg[0] == "aurea",
            "aurea_minimax_distance": hub_comparison["aurea"]["minimax_worst_distance"],
            "best_natural_hub_minimax": min(
                hub_comparison[h]["minimax_worst_distance"] for h in ROMANCE_9
            ),
            "aurea_cross_avg_prmi": hub_comparison["aurea"]["cross_lang_avg_prmi"],
            "best_natural_cross_avg_prmi": max(
                hub_comparison[h]["cross_lang_avg_prmi"] for h in ROMANCE_9
            ),
        },
        "by_category": by_category,
    }


def _check_matrix_and_run_gates(matrix: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    if str(CATACLYSM_DIR) not in sys.path:
        sys.path.insert(0, str(CATACLYSM_DIR))
    import aurea_morph_analyzer as ama  # noqa: E402
    import grammar_engine as ge  # noqa: E402

    is_canonical_matrix = matrix is None
    if matrix is None:
        assert MATRIX_PATH.is_file(), f"Missing {MATRIX_PATH}"
        matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))

    # EBNF det_pre rule alignment
    ebnf_path = CATACLYSM_DIR / "aurea_v9_grammar.ebnf"
    assert ebnf_path.is_file(), f"Missing {ebnf_path}"
    ebnf_txt = ebnf_path.read_text(encoding="utf-8")
    assert 'det_pre         = "ist" | "ill" | "istun" | "illun"' in ebnf_txt, (
        "aurea_v9_grammar.ebnf missing canonical det_pre rule"
    )

    # 1. Top-level schema & languages
    assert matrix.get("version") == "9.0.0", f"Expected version 9.0.0, got {matrix.get('version')!r}"
    langs = matrix.get("languages", {})
    expected_langs = {"la", "aurea", "it", "es", "ro", "pt-PT", "fr", "sc", "ca", "oc", "gl"}
    assert set(langs.keys()) == expected_langs, f"Language key mismatch: {set(langs.keys()) ^ expected_langs}"
    assert "EP" in langs["pt-PT"].get("standard", ""), "pt-PT must specify EP standard"

    ep_rules = matrix.get("ep_norm_rules", {})
    for req_ep in ("progressive", "second_person", "clitics", "phonology_markers", "lexicon"):
        assert req_ep in ep_rules, f"Missing ep_norm_rules.{req_ep}"

    typo = matrix.get("typology_parameters_9langs", [])
    assert len(typo) >= 12, f"Expected >=12 typology parameters, got {len(typo)}"
    for tp in typo:
        for k in expected_langs:
            assert k in tp and str(tp[k]).strip(), f"Missing {k} in typology parameter {tp.get('id')}"

    # 2. 30 parallel sentences (6 categories x 5 sentences)
    sents = matrix.get("parallel_sentences_30", [])
    assert len(sents) == 30, f"Expected 30 parallel sentences, got {len(sents)}"
    cat_counts = Counter(e.get("category") for e in sents)
    expected_cats = {"phonology_core", "syntax_case", "tma_aspect", "modal_negation", "technica", "claude_dialectic"}
    assert set(cat_counts.keys()) == expected_cats, f"Category mismatch: {set(cat_counts.keys())}"
    for cat, cnt in cat_counts.items():
        assert cnt == 5, f"Category {cat} has {cnt} sentences (expected 5)"

    analyzer = ama.AureaMorphAnalyzer()
    total_tokens = 0
    ep_violations_all: List[str] = []

    for idx, entry in enumerate(sents, 1):
        expected_id = f"PR-{idx:02d}"
        assert entry.get("id") == expected_id, f"Expected id {expected_id}, got {entry.get('id')!r}"
        for fld in ("gloss_ja", "la", "aurea", "aurea_ipa", "translations", "ep_note", "aurea_bridge_note"):
            assert fld in entry, f"Missing {fld} in {expected_id}"

        aurea = entry["aurea"]
        for zombie in BANNED_ZOMBIES:
            assert zombie not in aurea, f"Banned zombie {zombie!r} found in {expected_id}: {aurea!r}"

        # Pure ASCII-23 check (allowing T1 proper nouns & numeric literals)
        for raw_tok in re.findall(r"[A-Za-z0-9-]+", aurea):
            if raw_tok in T1_PROPER_PASSTHROUGH or _NUM_LITERAL_RE.match(raw_tok):
                continue
            assert PURE_ASCII_23_WORD.match(raw_tok.lower()), (
                f"Non-ASCII-23 letter in {expected_id}: {raw_tok!r} in {aurea!r}"
            )

        # Exact G2P IPA check via grammar_engine
        computed_ipa = ge.generate_aurea_ipa(ge.tokenize_latin(aurea))
        assert entry["aurea_ipa"] == computed_ipa, (
            f"IPA mismatch in {expected_id}:\n  stored  ={entry['aurea_ipa']!r}\n  computed={computed_ipa!r}"
        )

        # AureaMorphAnalyzer 0 unresolved tokens + EBNF structural integrity guards
        analyses = analyzer.analyze_sentence(aurea)
        assert analyses, f"Empty morph analysis in {expected_id}"
        for tok in analyses:
            total_tokens += 1
            assert tok.lemma and tok.resolved_role and tok.resolved_role != "UNRESOLVED", (
                f"Unresolved morph token in {expected_id}: {tok}"
            )
            assert not (tok.pos == "PREP" and tok.surface.lower() == "da"), (
                f"Banned preposition 'da' in {expected_id}: {aurea!r}"
            )

        assert not re.search(r"\bsecundum\b", aurea, re.IGNORECASE), (
            f"Banned preposition 'secundum' in {expected_id}: {aurea!r}"
        )

        # Reject non-Aurea Classical demonstratives (illud/istud/illa/ista/...),
        # standalone demonstrative PRON (iste/istum/ille/illum/...) before N/ADJ/PROPER/NUM/DET/POSS,
        # split 'ist un*' / 'ill un*', and doubled determiners ('istun un*' / 'illun un*' etc.).
        _banned_classical_dem = {
            "illud", "istud", "illa", "ista", "illam", "istam", "illae", "istae", "illas", "istas",
        }
        _un_and_det_forms = {
            "un", "unum", "unam", "uno", "una", "uni", "unos", "unas", "unibus", "unus",
            "ist", "ill", "istun", "illun",
        }
        for tok in analyses:
            if tok.surface.lower() in _banned_classical_dem:
                raise AssertionError(
                    f"Banned non-Aurea Classical demonstrative {tok.surface!r} in {expected_id}; "
                    "must use det_pre ('ist'/'ill'/'istun'/'illun') or Aurea standalone 'iste'/'ille'"
                )
        for tok, nxt in zip(analyses, analyses[1:]):
            if not tok.punct:
                if (
                    tok.pos == "PRON"
                    and tok.lemma in {"iste", "ille", "istunus", "illunus"}
                    and nxt.pos in {"N", "ADJ", "N/ADJ", "PROPER", "NUM", "DET", "POSS"}
                ):
                    raise AssertionError(
                        f"Standalone demonstrative PRON {tok.surface!r} ({tok.lemma}) before "
                        f"{nxt.pos} {nxt.surface!r} in {expected_id}; must use det_pre ('ist'/'ill')"
                    )
                if tok.lemma in {"ist", "ill", "istun", "illun"} and nxt.surface.lower() in _un_and_det_forms:
                    raise AssertionError(
                        f"Invalid split/doubled determiner '{tok.surface} {nxt.surface}' in {expected_id}; "
                        "must use single det_pre ('ist'/'ill'/'istun'/'illun')"
                    )

        # Exact grammar_engine alignment & morph role check on PR-18
        if expected_id == "PR-18":
            pr18_tx = ge.transform(entry["la"], "AUREA")
            assert aurea == pr18_tx["output"], (
                f"PR-18 Aurea mismatch vs grammar_engine.transform:\n"
                f"  matrix={aurea!r}\n  engine={pr18_tx['output']!r}"
            )
            assert entry["aurea_ipa"] == pr18_tx["ipa"], (
                f"PR-18 IPA mismatch vs grammar_engine.transform:\n"
                f"  matrix={entry['aurea_ipa']!r}\n  engine={pr18_tx['ipa']!r}"
            )
            ill_toks = [t for t in analyses if t.surface.lower() == "ill"]
            librum_toks = [t for t in analyses if t.surface.lower() == "librum"]
            assert ill_toks and all(t.resolved_role == "DET:INVAR" for t in ill_toks), (
                f"PR-18 'ill' must be DET:INVAR, got {ill_toks}"
            )
            assert len(librum_toks) == 2 and all(t.resolved_role == "OBJ:ACC.SG" for t in librum_toks), (
                f"PR-18 'librum' tokens must be OBJ:ACC.SG, got {librum_toks}"
            )

        # All 9 Romance translations + EP purity
        tr = entry["translations"]
        assert set(tr.keys()) == set(ROMANCE_9), f"Translation keys mismatch in {expected_id}"
        for lk, text in tr.items():
            assert isinstance(text, str) and len(text.strip()) >= 5, f"Empty translation {lk} in {expected_id}"

        ep_v = check_ep_purity(tr["pt-PT"])
        if ep_v:
            ep_violations_all.append(f"{expected_id}: {ep_v}")

    assert not ep_violations_all, f"EP purity violations detected:\n" + "\n".join(ep_violations_all)

    # Sanity self-checks on check_ep_purity negative & positive controls
    assert check_ep_purity("Estou bebendo café agora."), "EP checker failed to flag BP progressive gerund"
    assert check_ep_purity("Estavas falando muito."), "EP checker failed to flag 'estavas + gerund'"
    assert check_ep_purity("Estando falando muito."), "EP checker failed to flag 'estando + gerund'"
    assert check_ep_purity("Você pode fazer isso."), "EP checker failed to flag 'você'"
    assert check_ep_purity("Esqueci o celular no ônibus."), "EP checker failed to flag BP lexicon"
    assert check_ep_purity("Abri a geladeira para o café da manhã."), "EP checker failed to flag 'geladeira' / 'café da manhã'"
    assert check_ep_purity("O mouse está na tela."), "EP checker failed to flag 'mouse' / 'tela'"
    assert check_ep_purity("Me dá aquele livro."), "EP checker failed to flag sentence-initial proclitic"
    assert check_ep_purity("me dá aquele livro."), "EP checker failed to flag lowercase sentence-initial proclitic"
    assert check_ep_purity("Vos digo a verdade."), "EP checker failed to flag sentence-initial 'Vos'"
    assert check_ep_purity("Atenção: me dá o livro."), "EP checker failed to flag proclitic after colon"
    assert check_ep_purity("Ontem, te vi no café."), "EP checker failed to flag proclitic after comma"
    assert check_ep_purity("Se for preciso, me avisa."), "EP checker failed to flag proclitic after conditional-clause comma"
    assert check_ep_purity("Sim, lhe disse tudo."), "EP checker failed to flag proclitic after 'Sim,'"
    assert check_ep_purity("Não, te digo que não."), "EP checker failed to flag proclitic after 'Não,'"
    assert check_ep_purity("Se vê o erro aqui."), "EP checker failed to flag unconditioned initial 'Se'"
    assert check_ep_purity("Se vê o erro, para."), "EP checker failed to flag initial proclitic 'Se' before comma"
    assert check_ep_purity("Se quer saber mais."), "EP checker failed to flag unconditioned initial 'Se quer'"
    assert check_ep_purity("Se me dá o livro."), "EP checker failed to flag 'Se me' before non-subjunctive 'dá'"
    assert check_ep_purity("«Me dá aquele livro.»"), "EP checker failed to flag proclitic after «"
    assert check_ep_purity("— Me dá aquele livro."), "EP checker failed to flag proclitic after —"
    assert check_ep_purity("(Te vejo amanhã.)"), "EP checker failed to flag proclitic after ("
    assert check_ep_purity("Deletei o ficheiro ontem."), "EP checker failed to flag inflected 'Deletei'"
    assert check_ep_purity("Deletá-lo agora é mau."), "EP checker failed to flag 'Deletá-lo'"
    assert check_ep_purity("Deletamo-lo ontem."), "EP checker failed to flag 'Deletamo-lo'"
    assert not check_ep_purity("Estou lindo hoje."), "EP checker falsely flagged non-gerund 'lindo'"
    assert not check_ep_purity("O tempo está tremendo."), "EP checker falsely flagged non-gerund 'tremendo'"
    assert not check_ep_purity("Esse hábito é deletério."), "EP checker falsely flagged 'deletério'"
    assert not check_ep_purity("Se chover, ficamos em casa."), "EP checker falsely flagged conditional 'Se'"
    assert not check_ep_purity("Se todos os dados forem verdadeiros, ficamos."), "EP checker falsely flagged conditional 'Se'"
    assert not check_ep_purity("Se é verdade, diz-me."), "EP checker falsely flagged conditional 'Se é'"
    assert not check_ep_purity("Se há tempo, vamos."), "EP checker falsely flagged conditional 'Se há'"
    assert not check_ep_purity("Se der tempo, vamos."), "EP checker falsely flagged conditional 'Se der'"
    assert not check_ep_purity("Se me deres tempo, termino."), "EP checker falsely flagged conditional 'Se me deres'"
    assert not check_ep_purity("Se se fizer assim, funciona."), "EP checker falsely flagged conditional 'Se se fizer'"
    assert not check_ep_purity("Não te digo que não."), "EP checker falsely flagged valid negation proclisis"
    assert not check_ep_purity("Se for preciso, avisa-me."), "EP checker falsely flagged valid EP enclisis after conditional"
    assert not check_ep_purity("Ontem vi-te no café."), "EP checker falsely flagged valid EP enclisis"
    assert not check_ep_purity("Digo-vos a verdade."), "EP checker falsely flagged valid EP 'Digo-vos'"

    report = compute_prmi_report(matrix)
    report["morph_tokens_verified"] = total_tokens
    report["ep_violations"] = 0

    # 3. Cross-check skill reference documentation against computed PRMI & terminology
    laws_path = CATACLYSM_DIR.parent / "skills/romance-phonology/references/romance_diachronic_phonology_laws.md"
    if laws_path.is_file():
        laws_txt = laws_path.read_text(encoding="utf-8")
        assert "グレアダ" not in laws_txt, "Typo 'グレアダ' found in romance_diachronic_phonology_laws.md (expected 'gheada')"
        assert "gheada" in laws_txt, "Missing 'gheada' in romance_diachronic_phonology_laws.md"
        n_hubs = len(report["hub_comparison"])
        assert "9候補中" not in laws_txt, (
            f"Stale '9候補中' in romance_diachronic_phonology_laws.md (expected '{n_hubs}候補中')"
        )
        assert f"{n_hubs}候補中" in laws_txt, (
            f"Missing '{n_hubs}候補中' in romance_diachronic_phonology_laws.md"
        )
        if is_canonical_matrix:
            expected_snippets = (
                f"la` PRMI = `{report['aurea_pairwise']['la']['prmi']:.2f}%`",
                f"E-W Gap = {report['hub_comparison']['aurea']['east_west_spread']:.2f}",
                f"**`{report['hub_comparison']['aurea']['cross_lang_avg_prmi']:.2f}%`**",
                f"**`{report['hub_comparison']['aurea']['minimax_worst_distance']:.2f}`**",
                f"**`{report['hub_comparison']['oc']['minimax_worst_distance']:.2f}`**",
                f"**`{report['hub_comparison']['gl']['cross_lang_avg_prmi']:.2f}%`**",
            )
            for snip in expected_snippets:
                assert snip in laws_txt, (
                    f"Reference doc mismatch in romance_diachronic_phonology_laws.md; missing {snip!r}"
                )

    return report


def _print_summary_table(report: Dict[str, Any]) -> None:
    print(f"=== Pan-Romance 9-Language Matrix & PRMI Report (v{report['version']}, {report['sentence_count']} sentences) ===")
    print(f"Verified tokens (AureaMorphAnalyzer): {report.get('morph_tokens_verified', 'N/A')} (0 unresolved)")
    print(f"European Portuguese (pt-PT / EP) purity violations: {report.get('ep_violations', 0)}")
    print()
    print("1. Aurea Romana v9.0 -> Target Languages PRMI Breakdown:")
    print(f"{'Lang':<8} {'PRMI (%)':>9} {'Dist':>8} {'Lev (%)':>9} {'Dice (%)':>9} {'Cognate (%)':>12}")
    print("-" * 60)
    for lang in ALL_TARGET_LANGS:
        row = report["aurea_pairwise"][lang]
        print(
            f"{lang:<8} {row['prmi']:>9.2f} {row['distance']:>8.2f} "
            f"{row['levenshtein_pct']:>9.2f} {row['bigram_dice_pct']:>9.2f} {row['cognate_overlap_pct']:>12.2f}"
        )

    print()
    print("2. Centroid & Minimax Distance Proof (Hub vs All 9 Romance Languages):")
    print(f"{'Hub':<8} {'CrossAvg':>9} {'Core5':>8} {'Ext4':>8} {'MinimaxDist':>12} {'WorstLang':>10} {'East':>7} {'West':>7} {'South':>7} {'E-W Gap':>8}")
    print("-" * 92)
    for hub in ("aurea",) + ROMANCE_9:
        hc = report["hub_comparison"][hub]
        e_str = f"{hc['east_avg_prmi']:7.2f}" if hc["east_avg_prmi"] is not None else "    N/A"
        w_str = f"{hc['west_avg_prmi']:7.2f}" if hc["west_avg_prmi"] is not None else "    N/A"
        s_str = f"{hc['south_avg_prmi']:7.2f}" if hc["south_avg_prmi"] is not None else "    N/A"
        print(
            f"{hub:<8} {hc['cross_lang_avg_prmi']:>9.2f} {hc['core5_avg_prmi']:>8.2f} "
            f"{hc['ext4_avg_prmi']:>8.2f} {hc['minimax_worst_distance']:>12.2f} "
            f"{hc['worst_target_lang']:>10} {e_str} {w_str} {s_str} {hc['east_west_spread']:>8.2f}"
        )
    cp = report["centroid_proof"]
    status_tag = "[PASS]" if (cp["aurea_is_minimax_optimal"] and cp["aurea_is_cross_avg_optimal"]) else "[INFO]"
    print()
    print(
        f"{status_tag} Minimax rank #1: {cp['minimax_rank'][0]} "
        f"(Aurea worst-case dist={cp['aurea_minimax_distance']:.2f} vs best natural={cp['best_natural_hub_minimax']:.2f}, "
        f"aurea_is_minimax_optimal={cp['aurea_is_minimax_optimal']}); "
        f"Cross-avg rank #1: {cp['cross_avg_rank'][0]} "
        f"(Aurea={cp['aurea_cross_avg_prmi']:.2f}% vs best natural={cp['best_natural_cross_avg_prmi']:.2f}%, "
        f"aurea_is_cross_avg_optimal={cp['aurea_is_cross_avg_optimal']})."
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Aurea Romana v9.0 Pan-Romance PRMI & European Portuguese (EP) Purity Engine"
    )
    parser.add_argument("--check", action="store_true", help="Run full schema, ASCII-23, IPA, MorphAnalyzer & EP purity checks")
    parser.add_argument("--json", action="store_true", help="Output PRMI & Centroid report as JSON")
    args = parser.parse_args(argv)

    if args.check:
        report = _check_matrix_and_run_gates()
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            _print_summary_table(report)
        return 0

    report = compute_prmi_report()
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _print_summary_table(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
