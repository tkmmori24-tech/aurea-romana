#!/usr/bin/env python3
"""
SSOT Synchronization Script (sync_engine_data.py)
=================================================
Reads all 3 SSOT JSON files (+ opus_audit_report.json when present) and
synchronizes (or verifies with --check) the embedded SSOT blocks in:
  - cataclysm/grammar_engine.py (`SSOT_AUREA_DATA`)
  - docs/cataclysmic_latin_grammar_lab.html (`SSOT_AUREA_DATA`,
    `SSOT_PAN_ROMANCE`, `SSOT_CLAUDE_DIALECTICA`)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CATACLYSM_DIR = Path(__file__).resolve().parent
ROOT_DIR = CATACLYSM_DIR.parent
SSOT_JSON = CATACLYSM_DIR / "aurea_spec_data.json"
PAN_ROMANCE_JSON = CATACLYSM_DIR / "pan_romance_matrix.json"
CLAUDE_BENCH_JSON = CATACLYSM_DIR / "aurea_claude_benchmarks.json"
OPUS_AUDIT_JSON = CATACLYSM_DIR / "opus_audit_report.json"
ENGINE_PY = CATACLYSM_DIR / "grammar_engine.py"
LAB_HTML = ROOT_DIR / "docs" / "cataclysmic_latin_grammar_lab.html"

PY_START = "# === SSOT_AUREA_DATA_START ==="
PY_END = "# === SSOT_AUREA_DATA_END ==="
JS_START = "/* === SSOT_AUREA_DATA_START === */"
JS_END = "/* === SSOT_AUREA_DATA_END === */"
PAN_JS_START = "/* === SSOT_PAN_ROMANCE_START === */"
PAN_JS_END = "/* === SSOT_PAN_ROMANCE_END === */"
CD_JS_START = "/* === SSOT_CLAUDE_DIALECTICA_START === */"
CD_JS_END = "/* === SSOT_CLAUDE_DIALECTICA_END === */"
ENGINE_JS_END = "/* === CATACLYSMIC_GRAMMAR_ENGINE_END === */"
UI_CONTROLLER_START = "(function () {"


def build_py_block(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    return (
        f"{PY_START}\n"
        f"SSOT_AUREA_DATA: Dict[str, Any] = json.loads(r'''\n{payload}\n''')\n"
        f"{PY_END}"
    )


def build_js_block(
    data: dict,
    start_marker: str = JS_START,
    end_marker: str = JS_END,
    var_name: str = "SSOT_AUREA_DATA",
) -> str:
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    return f"{start_marker}\nconst {var_name} = {payload};\n{end_marker}"


def build_pan_romance_payload(pan_data: Dict[str, Any]) -> Dict[str, Any]:
    if str(CATACLYSM_DIR) not in sys.path:
        sys.path.insert(0, str(CATACLYSM_DIR))
    import romance_intelligibility as ri

    payload = dict(pan_data)
    payload["prmi_report"] = ri.compute_prmi_report(pan_data)
    return payload


def build_claude_dialectica_payload(cd_data: Dict[str, Any]) -> Dict[str, Any]:
    payload = dict(cd_data)
    if OPUS_AUDIT_JSON.is_file():
        audit_raw = json.loads(OPUS_AUDIT_JSON.read_text(encoding="utf-8"))
        payload["opus_audit"] = {
            "canonical_model": audit_raw.get("canonical_model"),
            "blind_isolated_accuracy": audit_raw.get("blind_isolated_accuracy"),
            "spec_assisted_isolated_accuracy": audit_raw.get("spec_assisted_isolated_accuracy"),
            "claude_dialectic_blind_fidelity": audit_raw.get("claude_dialectic_blind_fidelity"),
            "offline_dry_run": audit_raw.get("offline_dry_run"),
        }
    else:
        payload["opus_audit"] = None
    return payload


def verify_html_marker_placement(html_path: Path) -> Tuple[bool, List[str]]:
    """Ensure SSOT_PAN_ROMANCE & SSOT_CLAUDE_DIALECTICA sit after CATACLYSMIC_GRAMMAR_ENGINE_END and before UI IIFE."""
    text = html_path.read_text(encoding="utf-8")
    errors: List[str] = []
    eng_end = text.find(ENGINE_JS_END)
    ui_start = text.find(UI_CONTROLLER_START, eng_end if eng_end != -1 else 0)
    if eng_end == -1 or ui_start == -1 or ui_start <= eng_end:
        errors.append("Missing or misordered CATACLYSMIC_GRAMMAR_ENGINE_END / UI controller markers in HTML lab")
        return False, errors
    for label, s_mark, e_mark in (
        ("SSOT_PAN_ROMANCE", PAN_JS_START, PAN_JS_END),
        ("SSOT_CLAUDE_DIALECTICA", CD_JS_START, CD_JS_END),
    ):
        s_idx = text.find(s_mark)
        e_idx = text.find(e_mark)
        if s_idx == -1 or e_idx == -1 or e_idx <= s_idx:
            errors.append(f"Missing {label} markers in {html_path}")
        elif not (eng_end < s_idx and e_idx < ui_start):
            errors.append(
                f"{label} must be placed AFTER {ENGINE_JS_END} and BEFORE {UI_CONTROLLER_START} in {html_path}"
            )
    return (len(errors) == 0), errors


def verify_ep_purity_all(pan_data: Dict[str, Any], cd_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Verify 0 European Portuguese (pt-PT) purity violations across 30 Pan-Romance + 35 Dialectica sentences."""
    if str(CATACLYSM_DIR) not in sys.path:
        sys.path.insert(0, str(CATACLYSM_DIR))
    import romance_intelligibility as ri

    errors: List[str] = []
    pan_sents = pan_data.get("parallel_sentences_30", [])
    if len(pan_sents) != 30:
        errors.append(f"Expected 30 pan_romance_matrix sentences, got {len(pan_sents)}")
    for entry in pan_sents:
        pt_text = entry.get("translations", {}).get("pt-PT", "")
        viols = ri.check_ep_purity(pt_text)
        if viols:
            errors.append(f"EP purity violation in pan_romance {entry.get('id')}: {viols}")

    cd_items = cd_data.get("benchmarks", [])
    if len(cd_items) != 35:
        errors.append(f"Expected 35 aurea_claude_benchmarks sentences, got {len(cd_items)}")
    for entry in cd_items:
        pt_text = entry.get("cognates_core5", {}).get("pt-PT", "")
        viols = ri.check_ep_purity(pt_text)
        if viols:
            errors.append(f"EP purity violation in claude_benchmarks {entry.get('id')}: {viols}")

    return (len(errors) == 0), errors


def replace_block(path: Path, start_marker: str, end_marker: str, new_block: str, check_only: bool) -> bool:
    text = path.read_text(encoding="utf-8")
    s_idx = text.find(start_marker)
    e_idx = text.find(end_marker)
    if s_idx == -1 or e_idx == -1 or e_idx <= s_idx:
        raise RuntimeError(f"SSOT markers not found in {path}")
    current_block = text[s_idx : e_idx + len(end_marker)]
    if current_block == new_block:
        return True
    if check_only:
        return False
    updated = text[:s_idx] + new_block + text[e_idx + len(end_marker) :]
    path.write_text(updated, encoding="utf-8")
    return True


def verify_python_modules_ssot(data: dict) -> Tuple[bool, List[str]]:
    """Verify verb_factory.py and aurea_morph_analyzer.py stay aligned with aurea_spec_data.json."""
    if str(CATACLYSM_DIR) not in sys.path:
        sys.path.insert(0, str(CATACLYSM_DIR))
    import aurea_morph_analyzer as ama
    import verb_factory as vf

    errors: List[str] = []
    if vf.CORE_IRREG_PERF_10 != data["core_irreg_perf_10"]:
        errors.append("verb_factory.CORE_IRREG_PERF_10 != SSOT core_irreg_perf_10")
    if vf.UNIFIED_IRREG_S_STEMS_30 != data["unified_s_stems_30"]["all_30"]:
        errors.append("verb_factory.UNIFIED_IRREG_S_STEMS_30 != SSOT unified_s_stems_30.all_30")
    if vf.INTRANSITIVE_CORES_5 != set(data["intransitive_bile_guard_5"]):
        errors.append("verb_factory.INTRANSITIVE_CORES_5 != SSOT intransitive_bile_guard_5")
    premove_ssot = data.get("premove_verb_metadata_v8", {})
    wl8 = set(premove_ssot.get("transitivized_bile_whitelist_8", []))
    if wl8 and vf.PREMOVE_TRANSITIVIZED_BASES_8 != wl8:
        errors.append("verb_factory.PREMOVE_TRANSITIVIZED_BASES_8 != SSOT premove_verb_metadata_v8.transitivized_bile_whitelist_8")
    for pname, pmeta in premove_ssot.get("prefixes_18", {}).items():
        ps = vf.PREFIX_SPECS.get(pname)
        if ps is None or (
            ps.spatial_vector != pmeta.get("spatial_vector")
            or ps.telicity_shift != pmeta.get("telicity_shift")
            or ps.valency_effect != pmeta.get("valency_effect")
        ):
            errors.append(f"verb_factory.PREFIX_SPECS[{pname!r}] drifted from SSOT premove_verb_metadata_v8.prefixes_18")

    # Verify aurea_morph_analyzer closed-class auxiliaries match SSOT auxiliaries_v6 (incl. esse_plup.3_pl == 'fueran')
    analyzer = ama.AureaMorphAnalyzer()
    for aux_key, forms_map in data["auxiliaries_v6"].items():
        if aux_key in ("cond_end", "reg_perf"):
            continue
        for pn, form in forms_map.items():
            if form not in analyzer.closed_lex:
                errors.append(f"aurea_morph_analyzer.closed_lex missing SSOT auxiliary {aux_key}.{pn}={form!r}")
    return (len(errors) == 0), errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync all 3 SSOT JSONs (+ opus_audit_report.json) into Python engine and HTML lab JS"
    )
    parser.add_argument("--check", action="store_true", help="Verify sync without modifying files")
    parser.add_argument("--py-only", action="store_true", help="Only sync/check grammar_engine.py (+ Python SSOT modules), skip HTML lab")
    args = parser.parse_args()

    data = json.loads(SSOT_JSON.read_text(encoding="utf-8"))
    py_ok = replace_block(ENGINE_PY, PY_START, PY_END, build_py_block(data), args.check)

    if args.py_only:
        if args.check:
            mod_ok, mod_errors = verify_python_modules_ssot(data)
            if not (py_ok and mod_ok):
                print(f"[FAIL] SSOT out of sync (--py-only): py_ok={py_ok}, py_modules_ok={mod_ok}")
                for err in mod_errors:
                    print(f"  - {err}")
                return 1
            print("[PASS] SSOT aurea_spec_data.json is 100% in sync with grammar_engine.py, verb_factory.py, and aurea_morph_analyzer.py.")
            return 0
        print("[OK] Synchronized aurea_spec_data.json -> grammar_engine.py")
        return 0

    pan_data = json.loads(PAN_ROMANCE_JSON.read_text(encoding="utf-8"))
    cd_data = json.loads(CLAUDE_BENCH_JSON.read_text(encoding="utf-8"))
    pan_payload = build_pan_romance_payload(pan_data)
    cd_payload = build_claude_dialectica_payload(cd_data)

    place_ok, place_errors = verify_html_marker_placement(LAB_HTML)
    if not place_ok:
        print("[FAIL] HTML lab marker placement error:")
        for err in place_errors:
            print(f"  - {err}")
        return 1

    js_aurea_ok = replace_block(LAB_HTML, JS_START, JS_END, build_js_block(data, JS_START, JS_END, "SSOT_AUREA_DATA"), args.check)
    js_pan_ok = replace_block(
        LAB_HTML,
        PAN_JS_START,
        PAN_JS_END,
        build_js_block(pan_payload, PAN_JS_START, PAN_JS_END, "SSOT_PAN_ROMANCE"),
        args.check,
    )
    js_cd_ok = replace_block(
        LAB_HTML,
        CD_JS_START,
        CD_JS_END,
        build_js_block(cd_payload, CD_JS_START, CD_JS_END, "SSOT_CLAUDE_DIALECTICA"),
        args.check,
    )

    if args.check:
        mod_ok, mod_errors = verify_python_modules_ssot(data)
        ep_ok, ep_errors = verify_ep_purity_all(pan_data, cd_data)
        all_errors = mod_errors + ep_errors
        if not (py_ok and js_aurea_ok and js_pan_ok and js_cd_ok and mod_ok and ep_ok):
            print(
                f"[FAIL] SSOT out of sync: py_ok={py_ok}, js_aurea_ok={js_aurea_ok}, "
                f"js_pan_ok={js_pan_ok}, js_cd_ok={js_cd_ok}, py_modules_ok={mod_ok}, ep_ok={ep_ok}"
            )
            for err in all_errors:
                print(f"  - {err}")
            return 1
        print(
            "[PASS] All 3 SSOT JSONs (+ opus_audit_report.json, 65 EP sentences, verb_factory.py, "
            "and aurea_morph_analyzer.py) are 100% in sync with grammar_engine.py and HTML lab."
        )
        return 0

    print(
        "[OK] Synchronized aurea_spec_data.json, pan_romance_matrix.json (+ PRMI), and "
        "aurea_claude_benchmarks.json (+ opus_audit) -> grammar_engine.py & cataclysmic_latin_grammar_lab.html"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
