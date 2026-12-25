#!/usr/bin/env python3
"""
SSOT Synchronization Script (sync_engine_data.py)
=================================================
Reads cataclysm/aurea_spec_data.json and synchronizes (or verifies with --check)
the embedded SSOT blocks in:
  - cataclysm/grammar_engine.py
  - docs/cataclysmic_latin_grammar_lab.html
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CATACLYSM_DIR = Path(__file__).resolve().parent
ROOT_DIR = CATACLYSM_DIR.parent
SSOT_JSON = CATACLYSM_DIR / "aurea_spec_data.json"
ENGINE_PY = CATACLYSM_DIR / "grammar_engine.py"
LAB_HTML = ROOT_DIR / "docs" / "cataclysmic_latin_grammar_lab.html"

PY_START = "# === SSOT_AUREA_DATA_START ==="
PY_END = "# === SSOT_AUREA_DATA_END ==="
JS_START = "/* === SSOT_AUREA_DATA_START === */"
JS_END = "/* === SSOT_AUREA_DATA_END === */"


def build_py_block(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    return (
        f"{PY_START}\n"
        f"SSOT_AUREA_DATA: Dict[str, Any] = json.loads(r'''\n{payload}\n''')\n"
        f"{PY_END}"
    )


def build_js_block(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    return f"{JS_START}\nconst SSOT_AUREA_DATA = {payload};\n{JS_END}"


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
    parser = argparse.ArgumentParser(description="Sync SSOT JSON into Python engine and HTML lab JS")
    parser.add_argument("--check", action="store_true", help="Verify sync without modifying files")
    parser.add_argument("--py-only", action="store_true", help="Only sync/check grammar_engine.py (+ Python SSOT modules), skip HTML lab")
    args = parser.parse_args()

    data = json.loads(SSOT_JSON.read_text(encoding="utf-8"))
    py_ok = replace_block(ENGINE_PY, PY_START, PY_END, build_py_block(data), args.check)
    js_ok = True if args.py_only else replace_block(LAB_HTML, JS_START, JS_END, build_js_block(data), args.check)

    if args.check:
        mod_ok, mod_errors = verify_python_modules_ssot(data)
        if not (py_ok and js_ok and mod_ok):
            print(f"[FAIL] SSOT out of sync: py_ok={py_ok}, js_ok={js_ok}, py_modules_ok={mod_ok}")
            for err in mod_errors:
                print(f"  - {err}")
            return 1
        if args.py_only:
            print("[PASS] SSOT aurea_spec_data.json is 100% in sync with grammar_engine.py, verb_factory.py, and aurea_morph_analyzer.py.")
        else:
            print("[PASS] SSOT aurea_spec_data.json is 100% in sync with grammar_engine.py, verb_factory.py, aurea_morph_analyzer.py, and HTML lab.")
        return 0

    if args.py_only:
        print("[OK] Synchronized aurea_spec_data.json -> grammar_engine.py")
    else:
        print("[OK] Synchronized aurea_spec_data.json -> grammar_engine.py & cataclysmic_latin_grammar_lab.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
