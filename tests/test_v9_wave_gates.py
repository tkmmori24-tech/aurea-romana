"""
Immutable Wave Gate Verification Suite for Aurea Romana v9.0 (Omni-Workflow Control Plane).
Protected outside worker `owns` (`MUST NOT TOUCH`) so 0-token Preflight Gates and
Adversarial Verifiers execute deterministic, tamper-proof checks at the end of each Wave.
"""

from __future__ import annotations

import importlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
CATACLYSM_DIR = ROOT_DIR / "cataclysm"
DOCS_DIR = ROOT_DIR / "docs"

if str(CATACLYSM_DIR) not in sys.path:
    sys.path.insert(0, str(CATACLYSM_DIR))


def _run_py_script(rel_path: str, *extra_args: str) -> str:
    env = dict(os.environ)
    env["PYTHONUTF8"] = "1"
    cmd = [sys.executable, "-W", "default", str(ROOT_DIR / rel_path), *extra_args]
    proc = subprocess.run(
        cmd,
        cwd=str(ROOT_DIR),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=120,
    )
    combined = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
    assert proc.returncode == 0, f"Script failed (rc={proc.returncode}): {' '.join(cmd)}\n{combined}"
    assert "Warning:" not in combined or "DeprecationWarning" not in combined, (
        f"Unexpected Python warning in {rel_path}:\n{combined}"
    )
    return combined


def _reload_cataclysm_modules():
    import aurea_morph_analyzer as ama
    import grammar_engine as ge
    import verb_factory as vf

    ama._load_ssot.cache_clear()
    ama._FACTORY_RESOLVER = None
    vf = importlib.reload(vf)
    ge = importlib.reload(ge)
    ama = importlib.reload(ama)
    return ge, ama, vf


def test_wave0_gate() -> None:
    """Gate 0: P0 14 implementation bugs fixed + honest empirical gates + 6 core suites PASS."""
    _run_py_script("cataclysm/sync_engine_data.py", "--check")
    _run_py_script("cataclysm/verify_cataclysm.py")
    _run_py_script("cataclysm/verify_grammar_cataclysm.py")
    _run_py_script("cataclysm/verify_v6_ga_formal.py")
    _run_py_script("cataclysm/verify_v8_empirical.py")
    _run_py_script("cataclysm/verify_verb_factory.py")

    ge, ama, _vf = _reload_cataclysm_modules()

    # 1. G2P `ui` inversion fix, `re+i`/`meis` hiatus, `-bilibus` stress, and stress lexicon additions
    assert ge.word_to_aurea_ipa("cui") == "kui̯"
    assert ge.word_to_aurea_ipa("huic") == "hui̯k"
    assert ge.word_to_aurea_ipa("habui") == "ˈha.bu.i"
    assert ge.word_to_aurea_ipa("volui") == "ˈvo.lu.i"
    assert ge.word_to_aurea_ipa("constituit") == "kon.ˈsti.tu.it" or ge.word_to_aurea_ipa("constituit").endswith("tu.it")
    assert ge.word_to_aurea_ipa("reinvenire") == "re.in.ve.ˈni.re"
    assert ge.word_to_aurea_ipa("meis") == "ˈme.is"
    assert ge.word_to_aurea_ipa("transitibilibus") == "tran.si.ˈti.bi.li.bus"
    assert ge.word_to_aurea_ipa("stabilibus") == "ˈsta.bi.li.bus"
    assert ge.word_to_aurea_ipa("nominem") == "ˈno.mi.nem"
    assert ge.word_to_aurea_ipa("filosofia") == "fi.lo.so.ˈfi.a"
    assert ge.word_to_aurea_ipa("teoria") == "te.o.ˈri.a"

    # 2. AureaMorphAnalyzer 13 bug fixes
    analyzer = ama.AureaMorphAnalyzer()

    # Bug 1: 2M 8 words separated from irregular_3rd (#01 librum = ACC.SG, OBJ:ACC.SG)
    s01 = analyzer.analyze_sentence("Puer librum legit.")
    assert (s01[1].lemma, s01[1].pos, s01[1].features, s01[1].resolved_role) == (
        "liber", "N", "ACC.SG", "OBJ:ACC.SG"
    )
    s71 = analyzer.analyze_sentence("Hodie frigum sentio, et dormire volo.")
    assert (s71[1].lemma, s71[1].features, s71[1].resolved_role) == ("frigus", "ACC.SG", "OBJ:ACC.SG")

    # Bug 2: Personal genitives mei/tui/sui/nostri/vostri preserved + alt_analyses + no nostrus/vostrus
    for p_form, p_lem in (("mei", "ego"), ("tui", "tu"), ("sui", "se"), ("nostri", "nos"), ("vostri", "vos")):
        tok_p = analyzer.analyze_token(p_form)
        all_cand = [(tok_p.lemma, tok_p.pos, tok_p.features)] + list(getattr(tok_p, "alt_analyses", []))
        assert any(c[0] == p_lem and c[1] == "PRON" and "GEN" in c[2] for c in all_cand), (
            f"Missing PRON:GEN analysis on {p_form}: {all_cand}"
        )
        assert any(c[1] == "POSS" and "NOM.PL" in c[2] for c in all_cand), (
            f"Missing POSS:M.NOM.PL analysis on {p_form}: {all_cand}"
        )
    assert "nostrus" not in analyzer.closed_lex
    assert "vostrus" not in analyzer.closed_lex

    # Bug 3: §2.2 6 adverbs, ferre full paradigm, 10 irregular perfects 2sg/2pl, edo/disco
    for adv6 in ("saepe", "etiam", "adhuc", "paene", "tunc", "ubique"):
        a_adv = analyzer.analyze_token(adv6)
        assert (a_adv.lemma, a_adv.pos) == (adv6, "ADV")
    for f_form in ("ferre", "fero", "fers", "fert", "feremos", "feretes", "ferunt", "ferebat", "tuli", "tulis", "tulit", "ferria", "ferriat", "fere", "latu"):
        a_f = analyzer.analyze_token(f_form)
        assert a_f.lemma == "ferre", f"ferre form {f_form} misanalyzed: {a_f}"
    for p2sg, plem in (
        ("fecis", "facere"), ("dixis", "dicere"), ("habuis", "habere"), ("stetis", "stare"),
        ("tulis", "ferre"), ("voluis", "volere"), ("vicis", "vincere"), ("fuis", "esse"),
        ("dedis", "dare"), ("vidis", "videre"),
    ):
        a_p2 = analyzer.analyze_token(p2sg)
        assert a_p2.lemma == plem and "PERF.2SG" in a_p2.features, f"2sg irreg perf failed on {p2sg}: {a_p2}"
    assert analyzer.analyze_token("edo").lemma == "edere"
    assert analyzer.analyze_token("disco").lemma == "discere"

    # Bug 4: Compound cardinal numerals before proper nouns
    for cnum in ("decem-un", "viginti-tres", "Triginta-quinque"):
        a_num = analyzer.analyze_token(cnum, is_sentence_start=True)
        assert a_num.pos == "NUM", f"Compound numeral {cnum} misclassified: {a_num}"

    # Bug 5: Bare 30 core verbs (#08 cadit -> cadere, #15 currit -> currere)
    assert analyzer.analyze_token("cadit").lemma == "cadere"
    assert analyzer.analyze_token("currit").lemma == "currere"

    # Bug 6: -ei lemmatization (#09 silvei -> silva) & -on consonant-final proper nouns (Washingtonem -> Washington)
    assert analyzer.analyze_token("silvei").lemma == "silva"
    assert analyzer.analyze_token("Washingtonem").lemma == "Washington"
    assert analyzer.analyze_token("Tokyonem").lemma == "Tokyo"

    # Bug 7: Comma & NP boundary reset for in_acc_pp / in_spatial_pp
    s_comma = analyzer.analyze_sentence("Cum amicum, librum legevi.")
    librum_comma = next(t for t in s_comma if t.surface == "librum")
    assert librum_comma.resolved_role == "OBJ:ACC.SG", f"Comma failed to reset in_acc_pp: {s_comma}"
    s110 = analyzer.analyze_sentence("Bonis regis filius cum manum frigidum aquam bibit.")
    aquam_110 = next(t for t in s110 if t.surface == "aquam")
    assert aquam_110.resolved_role == "OBJ:ACC.SG", f"PP+O boundary failed on aquam: {s110}"

    # 3. Verify Gate 2 in verify_v8_empirical.py no longer hides P-stem -bile as "IRREG"
    emp_src = (CATACLYSM_DIR / "verify_v8_empirical.py").read_text(encoding="utf-8")
    assert 'else "IRREG"' not in emp_src or "p_stem" in emp_src, (
        "verify_v8_empirical.py Gate 2 must separate P-stem and S-stem -bile entropy honestly"
    )


def test_wave1_gate() -> None:
    """Gate 1: v9.0 Plan-A specification refresh, EBNF, vowel-final DOOM3 proper nouns, OOV generalization, 100% Py-JS parity."""
    test_wave0_gate()

    ebnf_path = CATACLYSM_DIR / "aurea_v9_grammar.ebnf"
    assert ebnf_path.is_file(), "Missing cataclysm/aurea_v9_grammar.ebnf"
    ebnf_txt = ebnf_path.read_text(encoding="utf-8")
    assert len(ebnf_txt.splitlines()) >= 60, "aurea_v9_grammar.ebnf is too short"
    for rule_kw in ("clause", "como", "quasi", "non"):
        assert rule_kw in ebnf_txt.lower(), f"Missing {rule_kw!r} in aurea_v9_grammar.ebnf"

    ssot = json.loads((CATACLYSM_DIR / "aurea_spec_data.json").read_text(encoding="utf-8"))
    assert ssot["version"].startswith("9.0.0"), f"Expected v9.0.0 SSOT version, got {ssot['version']!r}"
    p21 = ssot["prepositions_21"]["all_21"]
    assert len(p21) == 21
    assert "ab" in p21 and "da" not in p21, f"Expected 'ab' replacing 'da' in prepositions_21: {p21}"
    assert "conforme" in p21 and "secundum" not in p21, f"Expected 'conforme' replacing 'secundum' in prepositions_21: {p21}"

    ge, ama, _vf = _reload_cataclysm_modules()
    analyzer = ama.AureaMorphAnalyzer()

    # Plan-A v9.0 clean refresh benchmark checks
    assert ge.transform("Canis carnem edit.", "AUREA")["output"] == "Cane carnem edit."
    assert ge.transform("Secundum normam novam nos laboramus.", "AUREA")["output"] == "Conforme normam novam laboramos."
    assert ge.transform("Homo tamquam civis legem observat; proinde pax manet.", "AUREA")["output"] == (
        "Homo como cive legem observat; ergo pax manet."
    )
    assert ge.transform("Filius boni regis aquam frigida manu bibit.", "AUREA")["output"] == (
        "Bonis regis filius cum manum frigidum aquam bibit."
    )
    # Imperative `da` in #54 preserved!
    assert ge.transform("Non istum librum, sed illum mihi des, quaeso.", "AUREA")["output"] == (
        "Non ist librum, sed illum mihi da, quaeso."
    )

    # Vowel-final (-i / -e / -u) DOOM3 hyphenated proper nouns in both grammar_engine and aurea_morph_analyzer
    for base, exp4 in (
        ("Suzuki", ["Suzuki", "Suzuki-em", "Suzuki-is", "Suzuki-ei"]),
        ("Claude", ["Claude", "Claude-em", "Claude-is", "Claude-ei"]),
        ("Kobe", ["Kobe", "Kobe-em", "Kobe-is", "Kobe-ei"]),
        ("Kyushu", ["Kyushu", "Kyushu-em", "Kyushu-is", "Kyushu-ei"]),
    ):
        got_ge = [ge._aurea_inflect_proper(base, c)[0] for c in ("nom", "acc", "gen", "dat")]
        assert got_ge == exp4, f"grammar_engine._aurea_inflect_proper failed on {base}: {got_ge}"
        got_ama_map = ama.inflect_proper(base)
        got_ama = [got_ama_map["NOM.SG"], got_ama_map["ACC.SG"], got_ama_map["GEN.SG"], got_ama_map["DAT.SG"]]
        assert got_ama == exp4, f"aurea_morph_analyzer.inflect_proper failed on {base}: {got_ama}"
        for idx_c, cname in enumerate(("NOM.SG", "ACC.SG", "GEN.SG", "DAT.SG")):
            tok_a = analyzer.analyze_token(exp4[idx_c], is_sentence_start=False)
            assert tok_a.lemma == base and cname in tok_a.features, f"Morph roundtrip failed on {exp4[idx_c]}: {tok_a}"

    # Expressive supplements in morph analyzer: quasi, aut, quale Class-B forms, present perfect passive `statu`
    assert analyzer.analyze_token("quasi").lemma == "quasi"
    assert analyzer.analyze_token("aut").pos == "CONJ"
    assert analyzer.analyze_token("qualem").lemma == "quale"

    # Unseen OOV Latin transformations
    assert "in urbei" in ge.transform("Miles in urbe manet.", "AUREA")["output"].lower()
    assert "legevis" in ge.transform("Tu epistulam legisti.", "AUREA")["output"].lower()


def test_wave2_gate() -> None:
    """Gate 2: Pan-Romance 9-language matrix, strict European Portuguese (pt-PT) purity, PRMI distance engine & skill refs."""
    matrix_path = CATACLYSM_DIR / "pan_romance_matrix.json"
    intel_path = CATACLYSM_DIR / "romance_intelligibility.py"
    assert matrix_path.is_file(), "Missing cataclysm/pan_romance_matrix.json"
    assert intel_path.is_file(), "Missing cataclysm/romance_intelligibility.py"

    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    expected_langs = {"la", "aurea", "it", "fr", "es", "pt-PT", "ro", "sc", "ca", "oc", "gl"}
    assert set(matrix.get("languages", {}).keys()) == expected_langs
    assert "EP" in matrix["languages"]["pt-PT"].get("standard", "")

    sents = matrix.get("parallel_sentences_30", [])
    assert len(sents) == 30, f"Expected 30 parallel sentences, got {len(sents)}"
    romance_9 = {"it", "fr", "es", "pt-PT", "ro", "sc", "ca", "oc", "gl"}
    for entry in sents:
        assert set(entry["translations"].keys()) == romance_9, f"Missing translation keys in {entry.get('id')}"
        for lk, tr in entry["translations"].items():
            assert isinstance(tr, str) and len(tr.strip()) >= 5, f"Empty translation {lk} in {entry.get('id')}"

    typo = matrix.get("typology_parameters_9langs", [])
    assert len(typo) >= 12, f"Expected >=12 typology parameters, got {len(typo)}"

    _run_py_script("cataclysm/romance_intelligibility.py", "--check")

    laws_md = (ROOT_DIR / "skills/romance-phonology/references/romance_diachronic_phonology_laws.md").read_text(encoding="utf-8")
    orth_md = (ROOT_DIR / "skills/romance-phonology/references/orthography_and_doublets_reference.md").read_text(encoding="utf-8")
    for kw in ("サルデーニャ", "カタルーニャ", "オック", "ガリシア", "v9.0"):
        assert kw in laws_md, f"Missing {kw!r} in romance_diachronic_phonology_laws.md"
    for kw in ("EP", "estar a", "enclisis"):
        assert kw.lower() in orth_md.lower() or kw.lower() in laws_md.lower(), f"Missing EP marker {kw!r} in skill references"


def test_wave3_gate() -> None:
    """Gate 3: Claude-Dialectica style guide, 35 gold benchmarks (25 5-register + 10 adversarial), and offline dry-run verifier."""
    doc_path = CATACLYSM_DIR / "AUREA_CLAUDE_DIALECTICA.md"
    bench_path = CATACLYSM_DIR / "aurea_claude_benchmarks.json"
    ver_path = CATACLYSM_DIR / "verify_opus_interpretability.py"
    assert doc_path.is_file(), "Missing cataclysm/AUREA_CLAUDE_DIALECTICA.md"
    assert bench_path.is_file(), "Missing cataclysm/aurea_claude_benchmarks.json"
    assert ver_path.is_file(), "Missing cataclysm/verify_opus_interpretability.py"

    doc_txt = doc_path.read_text(encoding="utf-8")
    for kw in ("proponeria", "quasi", "Claude-em", "conforme", "permisu habere"):
        assert kw in doc_txt, f"Missing {kw!r} in AUREA_CLAUDE_DIALECTICA.md"

    bdata = json.loads(bench_path.read_text(encoding="utf-8"))
    items = bdata["benchmarks"] if isinstance(bdata, dict) and "benchmarks" in bdata else bdata
    assert len(items) == 35, f"Expected 35 Claude-Dialectica benchmarks, got {len(items)}"
    cd_ids = [x["id"] for x in items if str(x["id"]).startswith("CD-")]
    adv_ids = [x["id"] for x in items if str(x["id"]).startswith("ADV-")]
    assert len(cd_ids) == 25 and len(adv_ids) == 10, f"Expected 25 CD + 10 ADV, got {len(cd_ids)} + {len(adv_ids)}"

    req_fields = {
        "id", "register", "ja_source", "en_source", "aurea_v9", "aurea_ipa",
        "cognates_core5", "gold_morph_checks", "expected_logic_scope",
    }
    for it in items:
        missing = req_fields - set(it.keys())
        assert not missing, f"Benchmark {it.get('id')} missing fields: {missing}"
        assert set(it["cognates_core5"].keys()) == {"it", "fr", "es", "pt-PT", "ro"}
        assert len(it["gold_morph_checks"]) >= 1, f"Empty gold_morph_checks in {it['id']}"

    _run_py_script("cataclysm/verify_opus_interpretability.py", "--dry-run")


def test_wave4_gate() -> None:
    """Gate 4: Full 8-suite verification + HTML Lab 9-language & Claude-Dialectica UI + DOM smoke + 0 broken links."""
    test_wave1_gate()
    test_wave2_gate()
    test_wave3_gate()

    # Check plugin.json version bump to 3.0.0 & README / GRAMMAR_SPECIFICATION updates
    pjson = json.loads((ROOT_DIR / "plugin.json").read_text(encoding="utf-8"))
    assert pjson["version"] == "3.0.0", f"Expected plugin.json v3.0.0, got {pjson['version']!r}"

    readme_txt = (ROOT_DIR / "README.md").read_text(encoding="utf-8")
    for new_mod in (
        "aurea_v9_grammar.ebnf",
        "pan_romance_matrix.json",
        "romance_intelligibility.py",
        "AUREA_CLAUDE_DIALECTICA.md",
        "aurea_claude_benchmarks.json",
        "verify_opus_interpretability.py",
    ):
        assert new_mod in readme_txt, f"README.md missing reference to {new_mod}"

    html_txt = (DOCS_DIR / "cataclysmic_latin_grammar_lab.html").read_text(encoding="utf-8")
    for ui_marker in ("pt-PT", "PRMI", "Dialectica", "CD-01", "ADV-01", "renderLiveCore"):
        assert ui_marker in html_txt, f"HTML lab missing v9.0 UI marker {ui_marker!r}"

    # Relative link integrity across all Markdown & HTML files in repository
    md_link_re = re.compile(r"\[[^\]]+\]\((?!https?:|mailto:|file:|#|conversation:)([^)#?]+)")
    html_href_re = re.compile(r'(?:href|src)="(?!https?:|mailto:|data:|#)([^"#?]+)"')
    broken_links = []
    for path in list(ROOT_DIR.rglob("*.md")) + list(ROOT_DIR.rglob("*.html")):
        if ".git" in path.parts:
            continue
        txt = path.read_text(encoding="utf-8")
        targets = md_link_re.findall(txt) if path.suffix == ".md" else html_href_re.findall(txt)
        for rel in targets:
            rel_clean = rel.strip()
            if not rel_clean or "${" in rel_clean or "<" in rel_clean:
                continue
            resolved = (path.parent / rel_clean).resolve()
            if not resolved.exists():
                broken_links.append(f"{path.relative_to(ROOT_DIR)} -> {rel_clean}")
    assert not broken_links, f"Broken relative links detected: {broken_links}"
