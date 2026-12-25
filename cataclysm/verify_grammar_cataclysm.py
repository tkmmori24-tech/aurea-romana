#!/usr/bin/env python3
"""
Cataclysmic Latin & Aurea Romana v8.0 GA / Fusion — Automated Verification Suite
================================================================================
Verifies:
  1. SSOT synchronization (aurea_spec_data.json == grammar_engine.py == HTML lab JS).
  2. 100% Python vs HTML-embedded JS parity across all 212 inputs x 6 modes x 4 scripts
     = 5,088 test cases (including full trace, IPA, outputs, and lex_tiers parity).
  3. All 110 benchmark sentences match AUREA_V6_BENCHMARK_90.md & SSOT 100% identically.
  4. 110/110 engine re-input idempotency: T(T(x)) == T(x) across all 110 benchmarks.
  5. All v7.0 & v8.0 GA invariants & syntactic regression suite:
     - Plan A zero-collision 24-cell endings (-is / -ibus / -ei / 3rd NOM.PL -i vs ACC.PL -es)
     - Hybrid proper-noun & acronym 4-case inflection (Tanakam, Tokyonei, Tokyonem, Pythonem, AI-em, iPhone-em)
     - Anticausative 3-way split (Ongenae 2026: se + active vs per + ACC vs sta) & no dative of agent (Mateu 2026)
     - Zero-article perfect 3-way contrast (Danckaert & Schaden 2026), 2-mood etsi, Domain Integrity (Spevak 2026)
     - PREMOVE transitivized -bile (inventibile, transitibile), Technica 3-route coinage (antebracium, JSON-em/CSV-em/API-em)
     - Diphthong ei = [ei̯] & direct restored phonetic Cyrillic (силвеи)
  6. Non-destructive preservation of Collapse Route (L1-L4) & FUSION route.
  7. Determinism, 1,000-word stress test, and CLI smoke tests.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from typing import Any, Dict, List

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT_DIR = Path(__file__).resolve().parent.parent
CATACLYSM_DIR = Path(__file__).resolve().parent
ENGINE_PY = CATACLYSM_DIR / "grammar_engine.py"
SYNC_PY = CATACLYSM_DIR / "sync_engine_data.py"
BENCH_MD = CATACLYSM_DIR / "AUREA_V6_BENCHMARK_90.md"
LAB_HTML = ROOT_DIR / "docs" / "cataclysmic_latin_grammar_lab.html"

sys.path.insert(0, str(CATACLYSM_DIR))
import grammar_engine as ge  # noqa: E402

MODES = ("L1", "L2", "L3", "L4", "AUREA", "FUSION")
SCRIPTS = ("standard", "khimera", "abyssal", "cyrillic")

EDGE_INPUTS: List[str] = [
    "",
    "   ",
    "Draco magnificus montem superavit.",
    "Nauta navem celeriter gubernat!",
    "Server in Shinjuku non laborat.",
    "12345 @@@",
    "Rex se videt.",
    "Rex videtur.",
    "Ianua clausa est.",
    "Tu bonus es.",
    "Ego librum legeram.",
    "Rex filiis gladium dedit.",
    "Rex puellis librum dedit.",
    "Rex reges videt.",
    "Puer librum legebat.",
    "Tum cafeam bibebam.",
    "Heri puer fessus erat.",
    "Liber bonus erat.",
    "Ianua clausa erat.",
    "Epistula a puella scribebatur.",
    "Heri epistulam scripsi.",
    "Heri Sato vidi.",
    "In Osaka laboro.",
    "Heri ramen edo.",
    "Heri sushi edo.",
    "In cafeo computator clico.",
    "Ego interretem nunc programmo.",
    "Heri manuphonum in bus oblivi.",
    "Puer bonus librum legit.",
    "Heri cafeum frigidum bibi.",
    "Puer neque librum habet.",
    "Puer nec librum, nec aquam habet.",
    "Si rex venisset, urbs staret.",
    "Puer tristis est.",
    "In cafeo eo.",
    "Ad Tokyo eo.",
    "Frigus est.",
    "In operi laboro.",
    "Rex ab hoste videtur.",
    "In cafeo venio.",
    "In statione venio.",
    "In silvae pluit.",
    # v7.0 GA syntactic regression inputs
    "Rex puellei librum dedit.",
    "Puellae librum legunt.",
    "In silvis domo dormit.",
    "In silvei puella ambulat.",
    "Dominis servi domum viderunt.",
    "Regi forti milites legales viderunt.",
    "Heri Tanaka vidit.",
    "Heri Tanakam vidit.",
    "Rex, quem heri laudavi, servum vidit.",
    "Rex servum, quem heri laudavi, vidit.",
    "Hic dormire non potes.",
    "Hic non dormire potes.",
    "Nemo librum non habet.",
    # v7.0 GA adversarial-audit remediation regressions
    "Rex puellae librum dedit.",
    "Dominus puellae librum vidit.",
    "In examinei est.",
    "In sistemae laboro.",
    "Omnes datos percolligemos.",
    "Wi-Fi vidi.",
    "PDF legi.",
    "JSON optimizavi.",
    "API optimizavi.",
    # v8.0 GA empirical foundation regressions
    "Porta spontaneamente se aperit.",
    "Porta per ventum aperta fuit.",
    "Liber per me legendus est.",
    "Etsi plueriat, exiriamos.",
    "Rex magnam urbem vidit.",
    "Non est que timeo, sed celeremente laboro.",
    "Solutio nova inventa esse potet; inventibile est.",
    # v9.0 GA OOV Latin generalization & Plan-A clean refresh regressions (10)
    "In urbe dormio.",
    "In codice error est.",
    "In monte domus est.",
    "In nave dormit.",
    "Tu librum legisti.",
    "Tu epistulam scripsisti.",
    "Vos libros legistis.",
    "Milites fortes pugnant.",
    "Cives fideles manent.",
    "Heri Claude in Kyushu vidi.",
    # v9.0 GA destructive-audit regressions: OOV -i / AUX pl / da imp / sta! / gen2 / statu / quale / quasi / aut (21)
    "Cives fortes pugnant.",
    "Dies longi sunt.",
    "Hodie homines felices sunt.",
    "Hodie homines felices stan.",
    "Dies longi han.",
    "Da librum mihi.",
    "Da puellae rosam.",
    "Da librum puellae.",
    "Da servus aquam.",
    "Da regei librum.",
    "Da amico librum.",
    "Sta hic!",
    "Librum boni regis lego.",
    "Amico boni regis librum do.",
    "Filius boni regis et mater boni regis veniunt.",
    "Rex librum boni regis legit.",
    "Epistula scripta statu ha.",
    "Puer ambulat quasi rex est.",
    "Puer dicit qualem librum sciriat.",
    "Nescio qualem librum puer sciriat.",
    "Puer aut puella venit.",
]


def extract_js_engine(html_path: Path) -> str:
    html = html_path.read_text(encoding="utf-8")
    start_marker = "/* === CATACLYSMIC_GRAMMAR_ENGINE_START === */"
    end_marker = "/* === CATACLYSMIC_GRAMMAR_ENGINE_END === */"
    s_idx = html.find(start_marker)
    e_idx = html.find(end_marker)
    if s_idx == -1 or e_idx == -1 or e_idx <= s_idx:
        raise RuntimeError(f"Engine markers not found in {html_path}")
    return html[s_idx : e_idx + len(end_marker)]


def run_js_batch(js_engine_code: str, cases: List[Dict[str, str]]) -> List[Dict[str, Any]]:
    runner = (
        js_engine_code
        + "\n"
        + """
const fs = require('fs');
const payload = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const results = payload.map(c => transform(c.sentence, c.level, c.script));
process.stdout.write(JSON.stringify(results));
"""
    )
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        js_file = tmp / "runner.js"
        in_file = tmp / "cases.json"
        js_file.write_text(runner, encoding="utf-8")
        in_file.write_text(json.dumps(cases, ensure_ascii=False), encoding="utf-8")
        proc = subprocess.run(
            ["node", str(js_file), str(in_file)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        return json.loads(proc.stdout)


def main() -> int:
    # 0. Verify SSOT sync
    subprocess.run([sys.executable, str(SYNC_PY), "--check"], check=True)

    # 1. Parity across 212 inputs x 6 modes x 4 scripts = 5,088 cases
    assert len(ge.BENCHMARK_SENTENCES) == 30
    assert len(ge.DAILY_BENCHMARKS) == 20
    assert len(ge.ADVANCED_BENCHMARKS) == 20
    assert len(ge.V51_BENCHMARKS) == 10
    assert len(ge.V52_BENCHMARKS) == 10
    assert len(ge.EMPIRICAL_V8_BENCHMARKS) == 20
    assert len(ge.ALL_BENCHMARKS) == 110
    sentences = [b["latin"] for b in ge.ALL_BENCHMARKS] + EDGE_INPUTS
    assert len(sentences) == 212

    cases: List[Dict[str, str]] = [
        {"sentence": s, "level": m, "script": sc}
        for s in sentences
        for m in MODES
        for sc in SCRIPTS
    ]
    assert len(cases) == 5088

    js_code = extract_js_engine(LAB_HTML)
    js_results = run_js_batch(js_code, cases)
    assert len(js_results) == len(cases)

    mismatches = 0
    for case, js_res in zip(cases, js_results):
        py_res = ge.transform(case["sentence"], case["level"], case["script"])
        if py_res != js_res:
            mismatches += 1
            if mismatches <= 5:
                print(f"[MISMATCH #{mismatches}] case={case}")
                for k in py_res:
                    if py_res[k] != js_res.get(k):
                        print(f"  key={k}")
                        print(f"    PY: {py_res[k]!r}")
                        print(f"    JS: {js_res.get(k)!r}")
    assert mismatches == 0, f"Found {mismatches} Python/JS mismatches out of {len(cases)} cases!"
    print(f"[PASS] Python / HTML-JS 100% parity verified: {len(cases)} / {len(cases)} cases identical (trace + IPA + tiers included).")

    # 2. All 110 benchmark sentences match SSOT & AUREA_V6_BENCHMARK_90.md 100%
    bench_md_text = BENCH_MD.read_text(encoding="utf-8")
    md_rows = re.findall(
        r"^\|\s*\*\*(\d+)\*\*\s*\|[^|]+\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|",
        bench_md_text,
        re.M,
    )
    assert len(md_rows) == 110, f"Expected 110 rows in AUREA_V6_BENCHMARK_90.md, got {len(md_rows)}"
    md_by_id = {int(num): (lat, out, ipa) for num, lat, out, ipa in md_rows}

    idem_fails = []
    for b in ge.ALL_BENCHMARKS:
        r_au = ge.transform(b["latin"], "AUREA")
        expected_out = b.get("aurea_v8_ga") or b["aurea_v7_ga"]
        assert r_au["script"] == "standard", "AUREA default script must be 'standard'"
        assert r_au["output"] == expected_out, f"Benchmark #{b['id']} output mismatch: {r_au['output']} != {expected_out}"
        md_lat, md_out, md_ipa = md_by_id[b["id"]]
        assert md_lat == b["latin"] and md_out == r_au["output"] and md_ipa == r_au["ipa"], (
            f"AUREA_V6_BENCHMARK_90.md mismatch at #{b['id']}"
        )
        # Gate 1: Engine re-input idempotency T(T(x)) == T(x)
        r_au_2 = ge.transform(r_au["output"], "AUREA")
        if r_au_2["output"] != r_au["output"]:
            idem_fails.append((b["id"], r_au["output"], r_au_2["output"]))

        # Divergence bands & NFC normalization
        r_fu = ge.transform(b["latin"], "FUSION", "khimera")
        r_l4 = ge.transform(b["latin"], "L4", "khimera")
        assert 34 <= r_au["divergence"] <= 48, f"AUREA divergence out of band: {b['id']} -> {r_au['divergence']}"
        assert 72 <= r_fu["divergence"] <= 84, f"FUSION divergence out of band: {b['id']} -> {r_fu['divergence']}"
        assert 97 <= r_l4["divergence"] <= 100, f"L4 divergence out of band: {b['id']} -> {r_l4['divergence']}"
        assert r_au["divergence"] < r_fu["divergence"] < r_l4["divergence"]
        for r in (r_au, r_fu):
            assert unicodedata.normalize("NFC", r["raw_output"]) == r["raw_output"]
            for sc, out_txt in r["outputs"].items():
                assert unicodedata.normalize("NFC", out_txt) == out_txt
    assert not idem_fails, f"Idempotency failures ({len(idem_fails)}): {idem_fails}"
    print("[PASS] All 110/110 benchmarks match SSOT & AUREA_V6_BENCHMARK_90.md + 110/110 idempotency T(T(x))==T(x) verified.")

    # 3. v9.0 GA SSOT & Behavioral Invariants
    ssot = ge.SSOT_AUREA_DATA
    assert ssot["version"] == "9.0.0-GA-PanRomanceDialectica"
    assert len(ssot["core_irreg_perf_10"]) == 10
    assert "venire" not in ssot["core_irreg_perf_10"] and "bibere" not in ssot["core_irreg_perf_10"]
    assert len(ssot["unified_s_stems_30"]["core_17"]) == 17
    assert len(ssot["unified_s_stems_30"]["extended_13"]) == 13
    assert len(ssot["unified_s_stems_30"]["all_30"]) == 30
    assert len(ssot["prepositions_21"]["spatial_dual_3"]) == 3
    assert len(ssot["prepositions_21"]["acc_18"]) == 18
    assert len(ssot["prepositions_21"]["all_21"]) == 21
    assert "salvo" in ssot["prepositions_21"]["acc_18"]
    assert "conforme" in ssot["prepositions_21"]["acc_18"]
    assert "ab" in ssot["prepositions_21"]["acc_18"]
    assert "da" not in ssot["prepositions_21"]["acc_18"]
    assert "secundum" not in ssot["prepositions_21"]["acc_18"]
    assert ssot["prepositions_21"]["role_coordinator"] == "como"
    assert len(ssot["subordinators_7"]) == 7 and "dummodo" in ssot["subordinators_7"]
    assert len(ssot["discourse_markers_12"]) == 12
    assert set(ssot["light_verbs_3"].keys()) == {"facere", "habere", "dare"}
    assert len(ssot["loanword_collision_5"]) == 5
    assert len(ssot["phonology_v7"]["alphabet_23"]) == 23
    assert len(ssot["phonology_v7"]["diphthongs_5"]) == 5 and "ei" in ssot["phonology_v7"]["diphthongs_5"]
    assert len(ssot["phonology_v7"]["eu_diphthong_roots_7"]) == 7
    assert "proper_noun_inflection_v7" in ssot

    # Key v7.0 GA behavioral & syntactic regression checks (Gate 2)
    assert ge.transform("Veni, vidi, vici.", "AUREA")["output"] == "Venivi, vidi, vici."
    assert ge.transform("Heri ego bonum cafeum frigidum bibi.", "AUREA")["output"] == "Heri bonum cafeum frigidum bibevi."
    assert ge.transform("Eamus ad hotel!", "AUREA")["output"] == "Vamos, ad hotelum imos!"
    assert ge.transform("Non time, statim proficiscamur!", "AUREA")["output"] == "Non time, vamos, statim partimos!"
    assert ge.transform("Fortasse dormit.", "AUREA")["output"] == "Forsan nunc dormit."
    assert ge.transform("Epistula a puella scribitur.", "AUREA")["output"] == "Epistula per puellam scripta est."
    assert ge.transform("Porta ab eo aperta est, et nunc aperta stat.", "AUREA")["output"] == "Porta per elum aperta fuit, et nunc aperta sta."
    assert ge.transform("Pluit in silva.", "AUREA")["output"] == "In silvei pluit."
    assert ge.transform("Homo est in domo.", "AUREA")["output"] == "Homo in domo sta."
    assert ge.transform("iPhone in bus oblivi.", "AUREA")["output"] == "In buso iPhone-em oblivivi."
    assert ge.transform("In busum ascendit et juxta supermercatum descendit.", "AUREA")["output"] == "In busum ascendevit et juxta supermercatum descendevit."
    assert ge.transform("Allora, factum! Cum gaudio te adjuvare volo.", "AUREA")["output"] == "Allora, factu! Cum gustum te adjuvare volo."
    assert ge.transform("De systemam, ego eum intra unam horam optimizavi.", "AUREA")["output"] == "De sistemam, elum intra un horam optimizavi."
    assert ge.transform("Puer tristis est.", "AUREA")["output"] == "Puer triste sta."
    # Plan A zero-collision 24-cell
    assert ge.transform("Rex puellei librum dedit.", "AUREA")["output"] == "Rex puellei librum dedit."
    assert ge.transform("Puellae librum legunt.", "AUREA")["output"] == "Puellae librum legunt."
    assert ge.transform("In silvis domo dormit.", "AUREA")["output"] == "In silvis domo dormit."
    assert ge.transform("In silvei puella ambulat.", "AUREA")["output"] == "In silvei puella ambulat."
    assert ge.transform("Dominis servi domum viderunt.", "AUREA")["output"] == "Dominis servi domum viderunt."
    assert ge.transform("Regi forti milites legales viderunt.", "AUREA")["output"] == "Regi forti milites legales viderunt."
    assert ge.transform("Rex filiis gladium dedit.", "AUREA")["output"] == "Rex filiibus gladium dedit."
    assert ge.transform("Rex puellis librum dedit.", "AUREA")["output"] == "Rex puellibus librum dedit."
    assert ge.transform("In camerae dormit.", "AUREA")["output"] == "In camerei dormit."
    # Proper-noun & acronym 4-case inflection
    assert ge.transform("Heri Tanaka vidi.", "AUREA")["output"] == "Heri Tanakam vidi."
    assert ge.transform("Heri Tanaka vidit.", "AUREA")["output"] == "Heri Tanaka vidit."
    assert ge.transform("Heri Tanakam vidit.", "AUREA")["output"] == "Heri Tanakam vidit."
    assert ge.transform("Python in Tokyo disco.", "AUREA")["output"] == "In Tokyonei Pythonem disco."
    assert ge.transform("Ad Tokyo eo.", "AUREA")["output"] == "Ad Tokyonem eo."
    assert ge.transform("Bona programmatista AI optimizavit.", "AUREA")["output"] == "Bona programmatista AI-em optimizavit."
    assert ge.transform("Amicae, iPhone videte!", "AUREA")["output"] == "Amicae, iPhone-em videte!"
    # Relative clauses: antecedent-adjacent (2-noun) vs single-noun extraposition
    assert ge.transform("Rex, quem heri laudavi, servum vidit.", "AUREA")["output"] == "Rex, quem heri laudavi, servum vidit."
    assert ge.transform("Rex servum, quem heri laudavi, vidit.", "AUREA")["output"] == "Rex servum, quem heri laudavi, vidit."
    assert ge.transform("Liber quem ego heri emi valde bonus est.", "AUREA")["output"] == "Liber valde bonus est, quem heri comparavi."
    # Temporal in + DAT & Class-A possessives
    assert ge.transform("Tu hac nocte ramenum edisne?", "AUREA")["output"] == "In ist noctei ramenum edis?"
    assert ge.transform("Meus novus computator plus rapidus quam tuus est.", "AUREA")["output"] == "Meus novus computator plus rapidus quam tuus est."
    # Pure logical negation (NC abolished, modal outer vs inner, double negation)
    assert ge.transform("Nemo librum habet.", "AUREA")["output"] == "Nemo librum habet."
    assert ge.transform("Puer neque librum habet.", "AUREA")["output"] == "Puer nec librum habet."
    assert ge.transform("Puer nec librum, nec aquam habet.", "AUREA")["output"] == "Puer nec librum, nec aquam habet."
    assert ge.transform("Hic dormire non potes.", "AUREA")["output"] == "Hic dormire non potes."
    assert ge.transform("Hic non dormire potes.", "AUREA")["output"] == "Hic non dormire potes."
    assert ge.transform("Nemo librum non habet.", "AUREA")["output"] == "Nemo librum non habet."
    # Other edge regressions & adversarial-audit remediation checks (incl. idempotency)
    adv_cases = [
        ("Rex puellae librum dedit.", "Rex puellei librum dedit."),
        ("Dominus puellae librum vidit.", "Dominus puellis librum vidit."),
        ("In examinei est.", "In examinei sta."),
        ("In sistemae laboro.", "In sistemei laboro."),
        ("Omnes datos percolligemos.", "Omnes datos percolligemos."),
        ("Wi-Fi vidi.", "Wi-Fi-em vidi."),
        ("PDF legi.", "PDF-em legevi."),
        ("JSON optimizavi.", "JSON-em optimizavi."),
        ("API optimizavi.", "API-em optimizavi."),
    ]
    for src_s, exp_s in adv_cases:
        out_s = ge.transform(src_s, "AUREA")["output"]
        assert out_s == exp_s, f"Adv check failed: {src_s!r} -> {out_s!r} (exp {exp_s!r})"
        out_s2 = ge.transform(out_s, "AUREA")["output"]
        assert out_s2 == out_s, f"Adv idempotency failed: {out_s!r} -> {out_s2!r}"
    assert ge.transform("In cafeo eo.", "AUREA")["output"] == "In cafeum eo."
    assert ge.transform("Frigus est.", "AUREA")["output"] == "Frigus est."
    assert ge.transform("In operi laboro.", "AUREA")["output"] == "In opo laboro."
    assert ge.transform("Rex ab hoste videtur.", "AUREA")["output"] == "Rex per hostem visus est."
    assert ge.transform("In cafeo venio.", "AUREA")["output"] == "In cafeum venio."
    assert ge.transform("In statione venio.", "AUREA")["output"] == "In stationem venio."

    # Restored phonetic Cyrillic (NO khimera palatalization!)
    t_pacem = ge.transform("Nos pacem quaerimus.", "AUREA", "cyrillic")
    assert t_pacem["output"] == "Пакем кваеремос.", f"Restored Cyrillic broken: {t_pacem['output']!r}"
    assert "пасем" not in t_pacem["output"].lower()
    t_puellae = ge.transform("Pluit in silva.", "AUREA", "cyrillic")
    assert "силвеи" in t_puellae["output"].lower()
    assert "ј" in ge.transform("Ianuam iam clausi.", "AUREA", "cyrillic")["output"].lower()
    assert "iPhone-em" in ge.transform("Amicae, iPhone videte!", "AUREA", "cyrillic")["output"]
    # v8.0 GA empirical behavioral regression checks
    assert ge.transform("Porta sua sponte aperitur.", "AUREA")["output"] == "Porta spontaneamente se aperit."
    assert ge.transform("Porta vento aperta est.", "AUREA")["output"] == "Porta per ventum aperta fuit."
    assert ge.transform("Liber mihi legendus est.", "AUREA")["output"] == "Liber per me legendus est."
    assert ge.transform("Etsi plueret, nos exiremus.", "AUREA")["output"] == "Etsi plueriat, exiriamos."
    assert ge.transform("Magnam rex urbem vidit.", "AUREA")["output"] == "Rex magnam urbem vidit."
    assert ge.transform("Solutio nova inveniri potest; inventibilis est.", "AUREA")["output"] == "Solutio nova inventa esse potet; inventibile est."
    assert ge.transform("Medicus antebrachium aegroti examinat.", "AUREA")["output"] == "Medicus aegrotis antebracium examinat."
    assert ge.transform("Non est quod timeam, sed celeriter laboro.", "AUREA")["output"] == "Non est que timeo, sed celeremente laboro."
    # Phase 2 regressions: Tier C #104, BUG-2 (ferria), BUG-3 (y/Y Cyrillic), BUG-5 (proper idempotency), fast mode parity
    r104 = ge.transform("Flumen transitibile celeriter transivimus.", "AUREA")
    assert r104["output"] == "Fluminem transitibilem celeremente transivimos.", f"#104 mismatch: {r104['output']!r}"
    assert r104["ipa"] == "/ˈflu.mi.nem tran.si.ˈti.bi.lem ke.le.re.ˈmen.te tran.si.ˈvi.mos./", f"#104 IPA mismatch: {r104['ipa']!r}"
    assert ge.word_to_aurea_ipa("ferria") == "fer.ˈri.a"
    assert ge.render_cyrillic_aurea("python") == "питхон"
    assert ge.render_cyrillic_aurea("Syria") == "Сириа"
    r_prop1 = ge.transform("Aurea Romana v8 est bona.", "AUREA")
    r_prop2 = ge.transform(r_prop1["output"], "AUREA")
    assert r_prop1["output"] == r_prop2["output"] and r_prop1["ipa"] == r_prop2["ipa"], (
        f"Proper idempotency regression: {r_prop1['output']!r} -> {r_prop2['output']!r}"
    )
    r104_fast = ge.transform("Flumen transitibile celeriter transivimus.", "AUREA", include_trace=False, all_scripts=False)
    assert r104_fast["output"] == r104["output"] and r104_fast["ipa"] == r104["ipa"] and r104_fast["divergence"] == r104["divergence"]

    # v9.0 GA Plan-A clean refresh & 10 unseen OOV Latin generalization regressions (+ idempotency)
    oov_regressions = [
        ("In urbe dormio.", "In urbei dormio."),
        ("In codice error est.", "In codicei error sta."),
        ("In monte domus est.", "In montei domus sta."),
        ("In nave dormit.", "In navei dormit."),
        ("Tu librum legisti.", "Librum legevis."),
        ("Tu epistulam scripsisti.", "Epistulam scribevis."),
        ("Vos libros legistis.", "Libros legevites."),
        ("Milites fortes pugnant.", "Militi forti pugnant."),
        ("Cives fideles manent.", "Civi fideli manent."),
        ("Heri Claude in Kyushu vidi.", "Heri in Kyushu-ei Claude-em vidi."),
    ]
    for src_oov, exp_oov in oov_regressions:
        out_oov = ge.transform(src_oov, "AUREA")["output"]
        assert out_oov == exp_oov, f"OOV regression mismatch: {src_oov!r} -> {out_oov!r} (exp {exp_oov!r})"
        out_oov2 = ge.transform(out_oov, "AUREA")["output"]
        assert out_oov2 == out_oov, f"OOV idempotency mismatch: {out_oov!r} -> {out_oov2!r}"
    assert ge.transform("Da Roma ad Kyushu venisti.", "AUREA")["output"] == "Ab Romam ad Kyushu-em venivis."
    assert ge.transform("Hostis urbem videt.", "AUREA")["output"] == "Hoste urbem videt."

    # v9.0 GA destructive-audit regressions (OOV -i/AUX pl, da imp vs ab, sta!, gen2, statu/quale/quasi/aut)
    destructive_regressions = [
        ("Cives fortes pugnant.", "Civi forti pugnant."),
        ("Dies longi sunt.", "Dii longi son."),
        ("Hodie homines felices sunt.", "Hodie homini felici son."),
        ("Hodie homines felices stan.", "Hodie homini felici stan."),
        ("Dies longi han.", "Dii longi han."),
        ("Da librum mihi.", "Da librum mihi."),
        ("Da puellae rosam.", "Da puellei rosam."),
        ("Da librum puellae.", "Da librum puellei."),
        ("Da servus aquam.", "Da servus aquam."),
        ("Da regei librum.", "Da regei librum."),
        ("Da amico librum.", "Da amico librum."),
        ("Sta hic!", "Hic mane!"),
        ("Librum boni regis lego.", "Bonis regis librum lego."),
        ("Amico boni regis librum do.", "Bonis regis amico librum do."),
        ("Filius boni regis et mater boni regis veniunt.", "Bonis regis filius et bonis regis mater veniunt."),
        ("Rex librum boni regis legit.", "Rex bonis regis librum legit."),
        ("Epistula scripta statu ha.", "Epistula scripta statu ha."),
        ("Puer ambulat quasi rex est.", "Puer ambulat quasi rex est."),
        ("Puer dicit qualem librum sciriat.", "Puer dicit qualem librum sciriat."),
        ("Nescio qualem librum puer sciriat.", "Nescio qualem librum puer sciriat."),
        ("Puer aut puella venit.", "Puer aut puella venit."),
    ]
    for src_d, exp_d in destructive_regressions:
        out_d = ge.transform(src_d, "AUREA")["output"]
        assert out_d == exp_d, f"Destructive regression mismatch: {src_d!r} -> {out_d!r} (exp {exp_d!r})"
        out_d2 = ge.transform(out_d, "AUREA")["output"]
        assert out_d2 == out_d, f"Destructive idempotency mismatch: {out_d!r} -> {out_d2!r}"
    print("[PASS] All v7.0, v8.0 & v9.0 GA invariants (Plan A, proper 4-case, OOV Latin, Anticausative 3-way, PREMOVE -bile, Domain Integrity, ei/Cyrillic) passed.")

    # 4. Non-destructive L1-L4 & FUSION regression checks
    assert ge.transform("Rex filio gladium dedit.", "FUSION", "khimera")["output"] == "reg fîl glàd dát=vi."
    assert ge.transform("Rex filiis gladium dedit.", "FUSION", "khimera")["output"] == "reg fîls glàd dát=vi."
    assert ge.transform("Filii multos serveros administrant.", "FUSION", "khimera")["output"] == "fils mult sèrvrs admi=zə."
    assert ge.transform("Non time, nunc partiamos!", "FUSION", "khimera")["output"] == "ne-tim, nunk part=ra!"
    assert ge.transform("Scusa, nunc aquam non ihabet!", "FUSION", "khimera")["output"] == "skusa, nunk ǎk n-ihab=zə!"
    assert ge.transform("Scusa, nunc aquam non i habet!", "FUSION", "khimera")["output"] == "skusa, nunk ǎk n-ihab=zə!"
    assert ge.transform("Quispiam totum cafeum de perbibere venit ke.", "FUSION", "khimera")["output"] == "qpia tot kàfe de per-bib ven=ke."
    assert ge.transform("Allora, hic subdormire licet ne?", "FUSION", "khimera")["output"] == "allora, hik sub-dor liset=ne?"
    assert ge.transform("Illa ad aeroportum ire ibat.", "FUSION", "khimera")["output"] == "illa ad àero ire íbat=vi."
    assert ge.transform("Flumen transit.", "FUSION", "khimera")["output"] == "flùm trans-it=zə."
    assert ge.transform("Trans flumen it.", "FUSION", "khimera")["output"] == "trans flùm it=zə."
    assert ge.transform("Legem derogat.", "FUSION", "khimera")["output"] == "lèx de-rog=zə."
    assert ge.transform("Puer neque librum habet.", "FUSION", "khimera")["output"] == "puer nek lìbr hab=zə."
    print("[PASS] Non-destructive Collapse Route (L1-L4) & FUSION regression checks passed.")

    # 5. Determinism & 1,000-word stress test
    for mode in ("L4", "AUREA", "FUSION"):
        r1 = ge.transform("Si rex venisset, urbs duravisset.", mode)
        r2 = ge.transform("Si rex venisset, urbs duravisset.", mode)
        assert r1 == r2, f"Non-deterministic output detected in {mode}!"

    stress_input = " ".join(["Puer librum legit."] * 334)
    for mode in ("L4", "AUREA", "FUSION"):
        st_res = ge.transform(stress_input, mode)
        assert len(st_res["output"]) > 0
    print("[PASS] Determinism & 1,000-word stress test passed across L4/AUREA/FUSION.")

    # 6. CLI smoke tests
    cli_l4 = subprocess.run(
        [sys.executable, str(ENGINE_PY), "Puer vult legere librum.", "--level", "L4", "--json"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    assert json.loads(cli_l4.stdout)["level"] == "L4"

    cli_aurea = subprocess.run(
        [sys.executable, str(ENGINE_PY), "Heri Tanaka vidi.", "--level", "AUREA", "--trace"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    assert "Heri Tanakam vidi." in cli_aurea.stdout and "A01-A08" in cli_aurea.stdout and "IPA" in cli_aurea.stdout
    assert "Script: standard" in cli_aurea.stdout

    cli_fusion = subprocess.run(
        [sys.executable, str(ENGINE_PY), "Rex filio gladium dedit.", "--level", "FUSION", "--json"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    assert json.loads(cli_fusion.stdout)["output"] == "reg fîl glàd dát=vi."

    cli_bench = subprocess.run(
        [sys.executable, str(ENGINE_PY), "--benchmark", "--level", "AUREA"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    assert "[90]" in cli_bench.stdout and "[110]" in cli_bench.stdout
    print("[PASS] CLI smoke tests (L4/AUREA[standard default]/FUSION, --json, --trace, --benchmark 110) passed.")

    print("ALL VERIFICATION CHECKS PASSED (100% OK).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
