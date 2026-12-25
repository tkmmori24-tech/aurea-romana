#!/usr/bin/env python3
"""
Aurea Romana v8.0 GA — Mathematical & Empirical Foundations Audit Gate
======================================================================
Mechanically verifies all 5 scholarly empirical gates of Aurea Romana v8.0 GA
(8.0.0-GA-EmpiricalFoundations):

  1. Kodner (2022, H095) Tolerance Principle (theta_N = N / ln N):
     - Productive regular perfect & S-stem rules hold with large safety margin
       against 10 irregular perfects and 30 irregular S-stems across N=462, 1690, 2970.
  2. Pellegrini et al. (2026) Derivational Conditional Entropy & Farina et al. (2026) PREMOVE:
     - H(-or | S-stem) == 0.000 bits, H(-io | S-stem) == 0.000 bits,
       H(-bile | S-stem, eligible) == 0.000 bits across all 1,690 core + 2,970 extended verbs.
     - 0 fictional WFL -bile forms on pure intransitive base verbs & un-transitivized compounds.
     - All 8 PREMOVE transitivized motion compounds carry 3D metadata & unlock S-stem + -ibile.
  3. Storme / Ainsworth (H004) / LRFG (2026) Plan-A 24-Cell Zero-Collision & Metasyncretism:
     - 0/24 intra-declension collisions; shared cross-declension GEN.SG=-is, DAT.PL=-ibus,
       1F/3MF DAT.SG=-ei.
  4. Ongenae (2026) Anticausative 3-Way Split, Mateu (2026) Dative-of-Agent Ban,
     Danckaert & Schaden (2026) Zero-Article Perfect Contrast, Romanian-type 2-Mood Etsi,
     Spevak/Laurs (2026) Domain Integrity (0 discontinuous NPs across 110 benchmarks),
     and Uban (2026) Romance Stability + 750-Core Vocabulary Readability Profile.
  5. Bidirectional GF Smart-Paradigm Synthesizer & Hierarchical Backoff Morph Analyzer:
     - 110/110 benchmark round-trip analysis (100% deterministic LR(1) resolution)
     - Smart-paradigm synthesis -> re-analysis round-trip checks (nouns, adjectives, proper nouns, verbs).
"""

from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List, Set

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CATACLYSM_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(CATACLYSM_DIR))

import aurea_morph_analyzer as ama  # noqa: E402
import grammar_engine as ge  # noqa: E402
import verb_factory as vf  # noqa: E402


def _conditional_entropy_bits(mapping_counts: Dict[str, Counter]) -> float:
    """Compute H(Y | X) in bits from {x: Counter({y: count})}."""
    total = sum(sum(c.values()) for c in mapping_counts.values())
    if total == 0:
        return 0.0
    h = 0.0
    for c in mapping_counts.values():
        nx = sum(c.values())
        px = nx / total
        hx = 0.0
        for ny in c.values():
            py_given_x = ny / nx
            if py_given_x > 0:
                hx -= py_given_x * math.log2(py_given_x)
        h += px * hx
    return h


# ============================================================================
# GATE 1: KODNER (2022) TOLERANCE PRINCIPLE
# ============================================================================

def verify_gate1_kodner_tolerance(ssot: Dict) -> None:
    tp_spec = ssot["empirical_gates_v8"]["tolerance_principle"]
    e_perf = len(vf.CORE_IRREG_PERF_10)
    e_s = len(vf.UNIFIED_IRREG_S_STEMS_30)
    assert e_perf == tp_spec["irreg_perf_closed"] == 10, f"Expected 10 irregular perfects, got {e_perf}"
    assert e_s == tp_spec["irreg_s_stem_closed"] == 30, f"Expected 30 irregular S-stems, got {e_s}"

    for _n_label, n_val in (("lexicon_462", 462), ("core_1690", 1690), ("extended_2970", 2970)):
        theta = n_val / math.log(n_val)
        assert e_perf < theta, f"Tolerance Principle violated for perfect at N={n_val}: {e_perf} >= {theta:.2f}"
        assert e_s < theta, f"Tolerance Principle violated for S-stem at N={n_val}: {e_s} >= {theta:.2f}"
        if n_val == 462:
            assert abs(theta - tp_spec["factory_462_theta"]) < 0.15, (
                f"SSOT factory_462_theta mismatch: computed={theta:.2f}, ssot={tp_spec['factory_462_theta']}"
            )
        elif n_val == 1690:
            assert abs(theta - tp_spec["factory_1690_theta"]) < 0.25, (
                f"SSOT factory_1690_theta mismatch: computed={theta:.2f}, ssot={tp_spec['factory_1690_theta']}"
            )

    theta_462 = 462 / math.log(462)
    theta_1690 = 1690 / math.log(1690)
    print(
        f"[PASS] Gate 1 (Kodner 2022 Tolerance Principle): "
        f"e_perf={e_perf}, e_S={e_s} << theta_462={theta_462:.2f} << theta_1690={theta_1690:.2f} (100% productive)."
    )


# ============================================================================
# GATE 2: PELLEGRINI (2026) 0.0-BIT ENTROPY & FARINA (2026) PREMOVE
# ============================================================================

def verify_gate2_derivational_entropy_and_premove(ssot: Dict) -> None:
    ext_factory = vf.AureaVerbFactory(include_extended=True)
    all_verbs = ext_factory.mass_generate(depths=(1, 2), tiers=("S", "A"))
    assert len(all_verbs) == 2970, f"Expected 2,970 extended verbs, got {len(all_verbs)}"

    or_counts: Dict[str, Counter] = defaultdict(Counter)
    io_counts: Dict[str, Counter] = defaultdict(Counter)
    bile_counts: Dict[str, Counter] = defaultdict(Counter)

    for gv in all_verbs:
        s_stem = gv.pp_stem
        d_or = gv.derivations["noun_agent_M"]
        d_io = gv.derivations["noun_action_F"]
        d_bile = gv.derivations["adj_potential_B"]
        # Check deterministic affixation rule relative to S-stem
        or_suffix = d_or[len(s_stem):] if d_or.startswith(s_stem) else "IRREG"
        io_suffix = d_io[len(s_stem):] if d_io.startswith(s_stem) else "IRREG"
        or_counts[s_stem][or_suffix] += 1
        io_counts[s_stem][io_suffix] += 1

        if d_bile != "—":
            bile_suffix = d_bile[len(s_stem):] if d_bile.startswith(s_stem) else "IRREG"
            bile_counts[s_stem][bile_suffix] += 1

    h_or = _conditional_entropy_bits(or_counts)
    h_io = _conditional_entropy_bits(io_counts)
    h_bile = _conditional_entropy_bits(bile_counts)
    assert h_or == 0.0, f"Non-zero entropy H(-or | S-stem) = {h_or:.6f}"
    assert h_io == 0.0, f"Non-zero entropy H(-io | S-stem) = {h_io:.6f}"
    assert h_bile == 0.0, f"Non-zero entropy H(-bile | S-stem, eligible) = {h_bile:.6f}"

    # Verify 0 fictional WFL -bile on pure intransitive base verbs & un-transitivized compounds
    for base_v in vf.INTRANSITIVE_CORES_5:
        c = ext_factory.verbs[base_v]
        _p, _im, _pf, _cd, _iv, _gr, _pp, derivs = vf.conjugate_v6(
            c.infinitive, c.stem, c.perf_1sg, c.pp_stem, c.deriv_tio_stem, c.conj, c
        )
        assert derivs["adj_potential_B"] == "—", f"Fictional WFL -bile leaked on pure intransitive {base_v}: {derivs['adj_potential_B']}"

    by_verb = {gv.verb: gv for gv in all_verbs}
    for verb in ("exire", "redire", "evenire", "effluere", "accurrere"):
        assert verb in by_verb, f"Expected compound {verb} in factory output"
        assert by_verb[verb].derivations["adj_potential_B"] == "—", (
            f"Fictional WFL -bile leaked on untransitivized {verb}: {by_verb[verb].derivations['adj_potential_B']}"
        )
    # Exhaustive check across ALL 2,970 verbs: every non-transitivized intransitive compound MUST have "—"
    fictional_bil_leaks = [
        gv.verb for gv in all_verbs
        if gv.core in vf.INTRANSITIVE_CORES_5
        and gv.premove.get("valency_class") != "transitive_via_preverb"
        and gv.derivations["adj_potential_B"] != "—"
    ]
    assert not fictional_bil_leaks, f"Fictional WFL -bile leaks: {fictional_bil_leaks[:10]}"

    # Verify all 8 PREMOVE transitivized motion compounds unlock unified S-stem + -ibile
    expected_premove_8 = {
        "adire": "aditibile",
        "inire": "initibile",
        "subire": "subitibile",
        "transire": "transitibile",
        "invenire": "inventibile",
        "contravenire": "contraventibile",
        "praevenire": "praeventibile",
        "percurrere": "percursibile",
    }
    ssot_pm = ssot["premove_verb_metadata_v8"]["transitivized_bile_whitelist_8"]
    assert set(expected_premove_8.keys()) == set(ssot_pm) == vf.PREMOVE_TRANSITIVIZED_BASES_8
    for verb, exp_bile in expected_premove_8.items():
        gv = by_verb[verb]
        got_bile = gv.derivations["adj_potential_B"]
        assert got_bile == exp_bile, f"PREMOVE -bile mismatch for {verb}: got={got_bile!r}, exp={exp_bile!r}"
        assert gv.premove["spatial_vector"], f"Missing PREMOVE spatial_vector for {verb}"
        assert gv.premove["telicity"], f"Missing PREMOVE telicity for {verb}"
        assert gv.premove["valency_class"] == "transitive_via_preverb", (
            f"PREMOVE valency_class must be transitive_via_preverb for {verb}: got {gv.premove}"
        )

    print(
        f"[PASS] Gate 2 (Pellegrini 2026 & Farina PREMOVE 2026): "
        f"H(-or/-io/-bile | S-stem) = {h_or:.3f}/{h_io:.3f}/{h_bile:.3f} bits across {len(all_verbs):,} verbs; "
        f"0 fictional WFL -bile; 8/8 PREMOVE transitivized compounds unlocked."
    )


# ============================================================================
# GATE 3: STORME / AINSWORTH / LRFG PLAN-A 24-CELL ZERO-COLLISION
# ============================================================================

def verify_gate3_plan_a_zero_collision_and_metasyncretism(ssot: Dict) -> None:
    intra_collisions = 0
    gen_sg_set: Set[str] = set()
    dat_pl_set: Set[str] = set()
    dat_sg_by_cls: Dict[str, str] = {}

    for group_key in ("nouns_24_paradigm", "adjectives_2class"):
        for cls_name, tbl in ssot[group_key].items():
            if not isinstance(tbl, dict) or "sg" not in tbl or "pl" not in tbl:
                continue
            cells = list(tbl["sg"].values()) + list(tbl["pl"].values())
            assert len(cells) == 8
            intra_collisions += (len(cells) - len(set(cells)))
            gen_sg_set.add(tbl["sg"]["gen"])
            dat_pl_set.add(tbl["pl"]["dat"])
            dat_sg_by_cls[f"{group_key}.{cls_name}"] = tbl["sg"]["dat"]

    assert intra_collisions == 0, f"Plan-A intra-declension collisions detected: {intra_collisions}"
    assert gen_sg_set == {"is"}, f"Metasyncretism GEN.SG violated: {gen_sg_set}"
    assert dat_pl_set == {"ibus"}, f"Metasyncretism DAT.PL violated: {dat_pl_set}"
    assert dat_sg_by_cls["nouns_24_paradigm.decl1_f"] == "ei"
    assert dat_sg_by_cls["nouns_24_paradigm.decl3_mf"] == "ei"
    assert dat_sg_by_cls["nouns_24_paradigm.decl2_m"] == "o"

    print(
        "[PASS] Gate 3 (Storme / Ainsworth / LRFG Plan-A 24-Cell): "
        "0/24 intra-declension collisions; cross-declension metasyncretism GEN.SG=-is, DAT.PL=-ibus, 1F/3MF DAT.SG=-ei verified."
    )


# ============================================================================
# GATE 4: ANTICAUSATIVE 3-WAY, NO DATIVE OF AGENT, SYNTAX & DOMAIN INTEGRITY
# ============================================================================

def verify_gate4_empirical_syntax_and_domain_integrity(ssot: Dict) -> None:
    # 4a. Ongenae (2026) Anticausative 3-Way Split
    r91 = ge.transform("Porta sua sponte aperitur.", "AUREA")["output"]
    assert r91 == "Porta spontaneamente se aperit.", f"Internal spontaneous anticausative failed: {r91!r}"
    assert " per " not in r91.lower()

    r92 = ge.transform("Porta vento aperta est.", "AUREA")["output"]
    assert r92 == "Porta per ventum aperta fuit.", f"External Force dynamic passive failed: {r92!r}"
    assert " se " not in f" {r92.lower()} ", "External Force MUST NOT take reflexive se!"

    r64 = ge.transform("Porta ab eo aperta est, et nunc aperta stat.", "AUREA")["output"]
    assert "aperta fuit" in r64 and "aperta sta" in r64

    # 4b. Mateu (2026) Ban on Dative of Agent (Gerundive)
    r93 = ge.transform("Liber mihi legendus est.", "AUREA")["output"]
    assert r93 == "Liber per me legendus est.", f"Mateu dative-of-agent ban failed: {r93!r}"
    assert "mihi" not in r93.lower()

    # 4c. Danckaert & Schaden (2026) Zero-Article Perfect 3-Way Contrast
    r94 = ge.transform("Epistulam longam iam scripsi.", "AUREA")["output"]
    r95 = ge.transform("Epistulam scriptam habeo.", "AUREA")["output"]
    assert r94 == "Jam epistulam longam scriptu ho.", f"#94 mismatch: {r94!r}"
    assert r95 == "Epistulam scriptam habeo.", f"#95 mismatch: {r95!r}"

    # 4d. Romanian-type 2-Mood Etsi Concessive
    r96 = ge.transform("Etsi pluit, nos eximus.", "AUREA")["output"]
    r97 = ge.transform("Etsi plueret, nos exiremus.", "AUREA")["output"]
    assert r96 == "Etsi pluit, eximos.", f"#96 mismatch: {r96!r}"
    assert r97 == "Etsi plueriat, exiriamos.", f"#97 mismatch: {r97!r}"

    # 4e. Spevak / Laurs (2026) Domain Integrity: 0 discontinuous NPs across all 110 benchmarks
    r100 = ge.transform("Magnam rex urbem vidit.", "AUREA")["output"]
    assert r100 == "Rex magnam urbem vidit.", f"Domain Integrity repair failed on #100: {r100!r}"

    discontinuous_count = 0
    analyzer = ama.AureaMorphAnalyzer()
    for b in ge.ALL_BENCHMARKS:
        target = b.get("aurea_v8_ga") or b["aurea_v7_ga"]
        toks = ge.tokenize_latin(target)
        # Check within each clause that no attributive ACC adjective is separated from its ACC noun by a NOM subject or finite V
        for cl, _sep in ge.split_aurea_clauses(toks):
            for i, t in enumerate(cl):
                if t["pos"] == "ADJ" and t["case"] == "acc":
                    prev_is_acc_n = i > 0 and cl[i - 1]["pos"] in ("N", "PRON", "ADJ") and cl[i - 1]["case"] == "acc"
                    next_is_acc_n = i + 1 < len(cl) and cl[i + 1]["pos"] in ("N", "PRON", "ADJ") and cl[i + 1]["case"] == "acc"
                    has_acc_n_in_cl = any(x["pos"] == "N" and x["case"] == "acc" for x in cl)
                    if has_acc_n_in_cl and not (prev_is_acc_n or next_is_acc_n):
                        discontinuous_count += 1
    assert discontinuous_count == 0, f"Detected {discontinuous_count} discontinuous ACC NP(s) across 110 benchmarks!"

    # 4f. 750-core vocabulary readability profile & Uban (2026) Romance stability anchors
    unique_lemmas: Set[str] = set()
    for b in ge.ALL_BENCHMARKS:
        target = b.get("aurea_v8_ga") or b["aurea_v7_ga"]
        for tok in analyzer.analyze_sentence(target):
            unique_lemmas.add(tok.lemma.lower())
    assert len(unique_lemmas) <= 750, f"110-benchmark vocabulary exceeded 750-core ceiling: {len(unique_lemmas)}"
    anchors = ssot["technica_v8"]["romance_stability_audit"]["high_stability_anchors"]
    assert len(anchors) >= 6, "Expected >=6 Uban (2026) Romance stability anchors in SSOT"

    print(
        f"[PASS] Gate 4 (Empirical Syntax, Domain Integrity & Lexicon Profile): "
        f"Anticausative 3-way, Mateu no-DAT-agent, 2-mood etsi, 0/110 hyperbaton, "
        f"corpus unique lemmas={len(unique_lemmas)} <= 750-core ceiling."
    )


# ============================================================================
# GATE 5: BIDIRECTIONAL GF SMART-PARADIGM & BACKOFF MORPHOLOGICAL ANALYZER
# ============================================================================

def verify_gate5_gf_and_backoff_analyzer() -> None:
    analyzer = ama.AureaMorphAnalyzer()

    # 5a. All 110 benchmarks round-trip analysis (100% deterministic LR(1) resolution)
    total_tokens = 0
    unresolved = 0
    for b in ge.ALL_BENCHMARKS:
        target = b.get("aurea_v8_ga") or b["aurea_v7_ga"]
        rows = analyzer.analyze_sentence(target)
        assert rows, f"Empty analysis for #{b['id']}: {target!r}"
        for row in rows:
            total_tokens += 1
            assert row.lemma, f"Missing lemma in #{b['id']}: {row}"
            assert row.segments, f"Missing segmentation in #{b['id']}: {row}"
            if not row.resolved_role or row.resolved_role == "UNRESOLVED":
                unresolved += 1
    assert unresolved == 0, f"Found {unresolved} unresolved LR(1) tokens across 110 benchmarks!"

    # 5b. Smart-paradigm synthesis -> backoff re-analysis round-trip checks
    # Nouns (Decl 1F, 2M, 3MF)
    p1 = ama.inflect_noun("silva", "1F")
    assert p1["GEN.SG"] == "silvis" and p1["DAT.SG"] == "silvei" and p1["DAT.PL"] == "silvibus"
    p2 = ama.inflect_noun("dominus", "2M")
    assert p2["GEN.SG"] == "dominis" and p2["DAT.SG"] == "domino" and p2["DAT.PL"] == "dominibus"
    p3 = ama.inflect_noun("rex", "3MF", stem="reg")
    assert p3["GEN.SG"] == "regis" and p3["DAT.SG"] == "regei" and p3["NOM.PL"] == "regi" and p3["ACC.PL"] == "reges"

    # Re-analyze synthesized noun forms
    for form, exp_feat in (
        ("silvei", "DAT.SG"),
        ("silvibus", "DAT.PL"),
        ("dominis", "GEN.SG"),
        ("regei", "DAT.SG"),
        ("regibus", "DAT.PL"),
    ):
        a = analyzer.analyze_token(form)
        assert exp_feat in a.features, f"Round-trip failed for {form}: got features={a.features!r}"

    # Proper nouns (DOOM3 hybrid 4-case)
    for base, exp_acc, exp_dat in (
        ("Tanaka", "Tanakam", "Tanakei"),
        ("Python", "Pythonem", "Pythonei"),
        ("Tokyo", "Tokyonem", "Tokyonei"),
        ("SQL", "SQL-em", "SQL-ei"),
        ("iPhone", "iPhone-em", "iPhone-ei"),
    ):
        pp = ama.inflect_proper(base)
        assert pp["ACC.SG"] == exp_acc and pp["DAT.SG"] == exp_dat, f"Proper synthesis mismatch for {base}: {pp}"
        a_acc = analyzer.analyze_token(exp_acc)
        assert a_acc.lemma == base and "ACC" in a_acc.features, f"Proper round-trip failed for {exp_acc}: {a_acc}"

    # Adjectives (Class A & B)
    adj_am = ama.inflect_adjective("bonus", "A_M")
    adj_af = ama.inflect_adjective("bona", "A_F")
    assert adj_am["GEN.SG"] == "bonis" and adj_af["DAT.SG"] == "bonei"
    adj_b = ama.inflect_adjective("forte", "B")
    assert adj_b["NOM.PL"] == "forti" and adj_b["ACC.PL"] == "fortes"

    # Verbs (GF smart-paradigm + PREMOVE transitivized -bile)
    v_inv = ama.conjugate_verb_smart("invenire")
    assert v_inv["s_stem"] == "invent" and v_inv["present"]["1sg"] == "invenio" and v_inv["derivations"]["adj_potential_B"] == "inventibile"
    v_tra = ama.conjugate_verb_smart("transire")
    assert v_tra["s_stem"] == "transit" and v_tra["derivations"]["adj_potential_B"] == "transitibile"
    v_ven = ama.conjugate_verb_smart("venire")
    assert v_ven["derivations"]["adj_potential_B"] == "—"

    # Phase 2 regression tests: BUG-1 (3rd-conj & 2L smart conjugation), BUG-4 (1sg/2sg/proper/fueran), #104
    for v_name, exp_conj, exp_1pl, exp_impf, exp_ger in (
        ("bibere", "3S", "bibemos", "bibebam", "bibendo"),
        ("cadere", "3S", "cademos", "cadebam", "cadendo"),
        ("habere", "2L", "habemos", "habebam", "habendo"),
    ):
        vs = ama.conjugate_verb_smart(v_name)
        assert vs["conj"] == exp_conj and vs["present"]["1pl"] == exp_1pl and vs["imperfect"]["1sg"] == exp_impf and vs["gerund"] == exp_ger, (
            f"BUG-1 smart conjugation regression for {v_name}: {vs}"
        )
    assert ama.conjugate_verb_smart("habere")["perfect"]["1sg"] == "habui"
    assert ama.conjugate_verb_smart("habere")["s_stem"] == "habit"
    for tok, exp_lem, exp_pos, exp_feat in (
        ("sentio", "sentire", "V", "PRS.1SG"),
        ("timeo", "timere", "V", "PRS.1SG"),
        ("curro", "currere", "V", "PRS.1SG"),
        ("amas", "amare", "V", "PRS.2SG"),
        ("edis", "edere", "V", "PRS.2SG"),
        ("Osakis", "Osaka", "PROPER", "GEN.SG"),
        ("Osakei", "Osaka", "PROPER", "DAT.SG"),
        ("Romam", "Roma", "PROPER", "ACC.SG"),
        ("Romei", "Roma", "PROPER", "DAT.SG"),
        ("fueran", "esse", "AUX", "PLUP.3PL"),
    ):
        at = analyzer.analyze_token(tok, is_sentence_start=False)
        assert (at.lemma, at.pos, at.features) == (exp_lem, exp_pos, exp_feat), (
            f"BUG-4 / SSOT regression on {tok!r}: got {at}"
        )

    print(
        f"[PASS] Gate 5 (GF Smart-Paradigm & Backoff Morph Analyzer): "
        f"110/110 benchmarks ({total_tokens} tokens) 100% LR(1) resolved + bidirectional synthesis round-trip verified."
    )


def main() -> int:
    ssot = json.loads((CATACLYSM_DIR / "aurea_spec_data.json").read_text(encoding="utf-8"))
    assert ssot["version"] == "8.0.0-GA-EmpiricalFoundations", f"Unexpected SSOT version: {ssot['version']}"
    verify_gate1_kodner_tolerance(ssot)
    verify_gate2_derivational_entropy_and_premove(ssot)
    verify_gate3_plan_a_zero_collision_and_metasyncretism(ssot)
    verify_gate4_empirical_syntax_and_domain_integrity(ssot)
    verify_gate5_gf_and_backoff_analyzer()
    print("ALL v8.0 GA EMPIRICAL AUDIT GATES PASSED (5/5 = 100% OK).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
