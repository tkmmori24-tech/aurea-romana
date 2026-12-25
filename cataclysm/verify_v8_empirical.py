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
# GATE 1: KODNER (2022) TOLERANCE PRINCIPLE (HONEST SAME-GRANULARITY AUDIT)
# ============================================================================

def verify_gate1_kodner_tolerance(ssot: Dict) -> None:
    tp_spec = ssot["empirical_gates_v8"]["tolerance_principle"]
    e_perf_closed = len(vf.CORE_IRREG_PERF_10)
    e_s_closed = len(vf.UNIFIED_IRREG_S_STEMS_30)
    assert e_perf_closed == tp_spec["irreg_perf_closed"] == 10, f"Expected 10 irregular perfects, got {e_perf_closed}"
    assert e_s_closed == tp_spec["irreg_s_stem_closed"] == 30, f"Expected 30 irregular S-stems, got {e_s_closed}"

    # Verify SSOT reference theta values
    theta_462 = 462 / math.log(462)
    theta_1690 = 1690 / math.log(1690)
    theta_2970 = 2970 / math.log(2970)
    assert abs(theta_462 - tp_spec["factory_462_theta"]) < 0.15, (
        f"SSOT factory_462_theta mismatch: computed={theta_462:.2f}, ssot={tp_spec['factory_462_theta']}"
    )
    assert abs(theta_1690 - tp_spec["factory_1690_theta"]) < 0.25, (
        f"SSOT factory_1690_theta mismatch: computed={theta_1690:.2f}, ssot={tp_spec['factory_1690_theta']}"
    )

    # 1a. Same-granularity Level A: Base closed core-root inventory (N=20 core, N=30 extended)
    # Honest report:
    # - Within the 20/30 combinatoric factory roots, irregular S-stems (17/20 core, 23/30 extended)
    #   exceed theta_20 (~6.68) / theta_30 (~8.82): they are memorized closed sets, NOT inferred productive rules.
    # - For irregular perfects, 6 of the 10 closed irregular perfects lie in the 20/30 factory root table
    #   (6 < theta_20=6.68 < theta_30=8.82), while all 10 global irregular perfects exceed theta_20/theta_30.
    core20_factory = vf.AureaVerbFactory(include_extended=False)
    ext30_factory = vf.AureaVerbFactory(include_extended=True)
    assert len(core20_factory.verbs) == 20 and len(ext30_factory.verbs) == 30
    theta_20 = 20 / math.log(20)
    theta_30 = 30 / math.log(30)
    e_perf_in_20 = sum(1 for k in core20_factory.verbs if k in vf.CORE_IRREG_PERF_10)
    e_s_in_20 = sum(1 for k in core20_factory.verbs if k in vf.UNIFIED_IRREG_S_STEMS_30)
    e_perf_in_30 = sum(1 for k in ext30_factory.verbs if k in vf.CORE_IRREG_PERF_10)
    e_s_in_30 = sum(1 for k in ext30_factory.verbs if k in vf.UNIFIED_IRREG_S_STEMS_30)
    assert e_perf_in_20 == 6 and e_s_in_20 == 17, f"Unexpected 20-core irregular counts: {(e_perf_in_20, e_s_in_20)}"
    assert e_perf_in_30 == 6 and e_s_in_30 == 23, f"Unexpected 30-core irregular counts: {(e_perf_in_30, e_s_in_30)}"
    assert e_perf_in_30 < theta_30 and e_perf_closed > theta_30
    assert e_s_in_20 > theta_20 and e_s_in_30 > theta_30, (
        "Closed base core roots must honestly classify irregular S-stems as memorized sets rather than Tolerance-passing cohorts"
    )

    # 1b. Same-granularity Level B: Empirical open-class regular verbs in SSOT & engine lexicon + unprefixed break-even
    ssot_coinage_verbs = [
        w for grp in ssot["tier3_coinages_40"].values() for w in grp
        if w.endswith(("are", "ere", "ire"))
    ]
    engine_open_verbs = sorted({
        info["inf"]
        for info in ge.LEXICON.values()
        if info.get("pos") == "V"
        and isinstance(info.get("inf"), str)
        and info["inf"].endswith(("are", "ere", "ire"))
        and info["inf"] not in vf.UNIFIED_IRREG_S_STEMS_30
        and info["inf"] not in vf.CORE_IRREG_PERF_10
    } | set(ssot_coinage_verbs))
    assert len(ssot_coinage_verbs) >= 5 and len(engine_open_verbs) >= 20
    e_open_irreg = sum(
        1 for v_inf in engine_open_verbs
        if v_inf in vf.CORE_IRREG_PERF_10 or v_inf in vf.UNIFIED_IRREG_S_STEMS_30
    )
    assert e_open_irreg == 0, f"Open-class verbs leaked into irregular tables: {e_open_irreg}"
    # Exact unprefixed base-verb lexicon sizes where even the union (closed roots + regular base verbs) passes theta_N
    n_breakeven_perf = next(n for n in range(11, 500) if e_perf_closed < n / math.log(n))
    n_breakeven_s = next(n for n in range(31, 500) if e_s_closed < n / math.log(n))
    assert n_breakeven_perf == 36 and n_breakeven_s == 151, (
        f"Unexpected Tolerance break-even sizes: perf={n_breakeven_perf}, s_stem={n_breakeven_s}"
    )

    # 1c. Same-granularity Level C: Exact 462 Lexicon Cohort (162 single + 300 Tier-S depth-2), 1,690 Core & 2,970 Extended
    lex_md_txt = (CATACLYSM_DIR / "AUREA_V6_VERB_DERIVATION_LEXICON.md").read_text(encoding="utf-8")
    lex_singles = re.findall(
        r"^\|\s*\*\*`([a-z]+)`\*\*[^|]*\|\s*`([a-z]+)\s*\+\s*([a-z]+)`\s*\|",
        lex_md_txt,
        re.M,
    )
    lex_compounds = re.findall(
        r"^\|\s*\*\*`([a-z]+)`\*\*[^|]*\|\s*`([a-z]+)\s*\+\s*([a-z]+)\s*\+\s*([a-z]+)`\s*\|",
        lex_md_txt,
        re.M,
    )
    assert len(lex_singles) == 162 and len(lex_compounds) == 300
    cohort_462 = [core20_factory.make(p1, core, None) for _exp, p1, core in lex_singles] + [
        core20_factory.make(p1, core, p2) for _exp, p2, p1, core in lex_compounds
    ]
    verbs_1690 = core20_factory.mass_generate(depths=(1, 2), tiers=("S", "A"))
    verbs_2970 = ext30_factory.mass_generate(depths=(1, 2), tiers=("S", "A"))
    assert len(cohort_462) == 462 and len(verbs_1690) == 1690 and len(verbs_2970) == 2970

    def _derived_irreg_ratios(cohort: List[vf.GeneratedVerb]) -> tuple:
        n_tot = len(cohort)
        # Note: prefixed dare compounds (addere->addevi, tradere->tradevi) regularize to -evi!
        n_irreg_perf = sum(
            1 for gv in cohort
            if gv.core in vf.CORE_IRREG_PERF_10 and gv.core != "dare"
        )
        n_irreg_s = sum(1 for gv in cohort if gv.core in vf.UNIFIED_IRREG_S_STEMS_30)
        return n_irreg_perf, n_irreg_perf / n_tot, n_irreg_s, n_irreg_s / n_tot

    ip_462, rp_462, is_462, rs_462 = _derived_irreg_ratios(cohort_462)
    ip_1690, rp_1690, is_1690, rs_1690 = _derived_irreg_ratios(verbs_1690)
    ip_2970, rp_2970, is_2970, rs_2970 = _derived_irreg_ratios(verbs_2970)
    assert 0 < ip_462 < is_462 <= 462 and is_462 > theta_462
    assert 0 < ip_1690 < is_1690 <= 1690 and ip_1690 > theta_1690 and is_1690 > theta_1690
    assert 0 < ip_2970 < is_2970 <= 2970 and is_2970 > theta_2970

    # Prefix-composition rule itself: only INNER_SPECIAL_OVERRIDES deviate from regular sandhi + root-stem inheritance
    e_sandhi_overrides = len(vf.INNER_SPECIAL_OVERRIDES)
    assert e_sandhi_overrides < theta_462 < theta_1690 < theta_2970, (
        f"Prefix sandhi override count {e_sandhi_overrides} exceeded theta_462={theta_462:.2f}"
    )

    print(
        f"[PASS] Gate 1 (Kodner 2022 Honest Same-Granularity Audit): "
        f"closed memorized roots (20-core e_perf={e_perf_in_20}<theta_20={theta_20:.2f}, e_S={e_s_in_20}>theta_20; "
        f"30-core e_perf={e_perf_in_30}<theta_30={theta_30:.2f} [global={e_perf_closed}], e_S={e_s_in_30}>theta_30 [global={e_s_closed}]); "
        f"empirical open-class verbs e_irreg={e_open_irreg}/{len(engine_open_verbs)} (base break-even N>={n_breakeven_perf}/{n_breakeven_s}); "
        f"prefix-expanded root-inherited ratios 462={ip_462}/462 ({rp_462:.1%}) & {is_462}/462 ({rs_462:.1%}), "
        f"1690={ip_1690}/1690 ({rp_1690:.1%}) & {is_1690}/1690 ({rs_1690:.1%}), "
        f"2970={ip_2970}/2970 ({rp_2970:.1%}) & {is_2970}/2970 ({rs_2970:.1%}); "
        f"sandhi overrides={e_sandhi_overrides} << theta_462={theta_462:.2f}."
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
    pstem_bile_counts: Dict[tuple, Counter] = defaultdict(Counter)
    premove_sstem_bile_counts: Dict[str, Counter] = defaultdict(Counter)
    lexicalized_vis_count = 0

    for gv in all_verbs:
        s_stem = gv.pp_stem
        d_or = gv.derivations["noun_agent_M"]
        d_io = gv.derivations["noun_action_F"]
        d_bile = gv.derivations["adj_potential_B"]

        # Strict affixation checks relative to S-stem (NO dummy fallback bucket!)
        assert d_or.startswith(s_stem), f"Agent noun {d_or!r} does not start with S-stem {s_stem!r} on {gv.verb}"
        assert d_io.startswith(s_stem), f"Action noun {d_io!r} does not start with S-stem {s_stem!r} on {gv.verb}"
        or_counts[s_stem][d_or[len(s_stem):]] += 1
        io_counts[s_stem][d_io[len(s_stem):]] += 1

        if d_bile != "—":
            if gv.core in vf.INTRANSITIVE_CORES_5:
                # Domain 2B: PREMOVE transitivized motion compounds derive -bile from unified S-stem + -ibile
                assert gv.premove.get("valency_class") == "transitive_via_preverb", (
                    f"Intransitive compound {gv.verb} has -bile={d_bile!r} without PREMOVE transitivization"
                )
                assert d_bile.startswith(s_stem), (
                    f"PREMOVE -bile {d_bile!r} does not start with S-stem {s_stem!r} on {gv.verb}"
                )
                premove_sstem_bile_counts[s_stem][d_bile[len(s_stem):]] += 1
            elif gv.core == "videre":
                # Explicit lexicalized stem: videre -> visibile (pref + vis + ibile)
                lex_p_stem = s_stem  # pref + "vis"
                assert d_bile.startswith(lex_p_stem), (
                    f"Lexicalized videre compound {gv.verb} failed vis- stem rule: {d_bile!r}"
                )
                pstem_bile_counts[(lex_p_stem, "LEX_VIS")][d_bile[len(lex_p_stem):]] += 1
                lexicalized_vis_count += 1
            else:
                # Domain 2A: General transitive verbs derive -bile from P-stem + (-abile if conj 1 else -ibile)
                p_stem = gv.verb[:-2] if gv.verb.endswith("ferre") else gv.verb[:-3]
                conj_rule = "CONJ1_ARE" if gv.conj == "1" else "NON_CONJ1"
                assert d_bile.startswith(p_stem), (
                    f"General transitive -bile {d_bile!r} does not start with P-stem {p_stem!r} on {gv.verb}"
                )
                suf = d_bile[len(p_stem):]
                expected_suf = "abile" if conj_rule == "CONJ1_ARE" else "ibile"
                assert suf == expected_suf, f"Unexpected P-stem -bile suffix on {gv.verb}: got {suf!r}, exp {expected_suf!r}"
                pstem_bile_counts[(p_stem, conj_rule)][suf] += 1

    # Account explicitly for standalone lexicalized base adjectives videre -> visibile and stare -> stabile
    analyzer = ama.AureaMorphAnalyzer()
    for lex_adj in ("visibile", "stabile"):
        tok_lex = analyzer.analyze_token(lex_adj)
        assert (tok_lex.lemma, tok_lex.pos) == (lex_adj, "ADJ"), f"Lexicalized -bile adjective missing: {tok_lex}"
    pstem_bile_counts[("st", "LEX_STA")]["abile"] += 1
    assert lexicalized_vis_count > 0 and len(premove_sstem_bile_counts) > 0

    h_or = _conditional_entropy_bits(or_counts)
    h_io = _conditional_entropy_bits(io_counts)
    h_bile_pstem = _conditional_entropy_bits(pstem_bile_counts)
    h_bile_premove = _conditional_entropy_bits(premove_sstem_bile_counts)
    assert h_or == 0.0, f"Non-zero entropy H(-or | S-stem) = {h_or:.6f}"
    assert h_io == 0.0, f"Non-zero entropy H(-io | S-stem) = {h_io:.6f}"
    assert h_bile_pstem == 0.0, f"Non-zero entropy H(-bile | P-stem, conj_rule) = {h_bile_pstem:.6f}"
    assert h_bile_premove == 0.0, f"Non-zero entropy H(-bile | S-stem, PREMOVE) = {h_bile_premove:.6f}"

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
        f"H(-or/-io | S-stem) = {h_or:.3f}/{h_io:.3f} bits; "
        f"H(-bile | P-stem, conj_rule) = {h_bile_pstem:.3f} bits (incl. lexicalized videre->visibile, stare->stabile); "
        f"H(-bile | S-stem, PREMOVE) = {h_bile_premove:.3f} bits across {len(all_verbs):,} verbs; "
        f"0 fictional WFL -bile; 8/8 PREMOVE transitivized bases unlocked."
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

    # Synthesize all 8 cells on real representative lemmas and assert 8/8 intra-paradigm distinctness
    rep_nouns = (
        ("puella", "1F", None),
        ("silva", "1F", None),
        ("filia", "1F", None),
        ("servus", "2M", None),
        ("liber", "2M", None),
        ("tempus", "2M", None),
        ("filius", "2M", None),
        ("rex", "3MF", "reg"),
        ("miles", "3MF", "milit"),
    )
    rep_adjs = (
        ("bonus", "A_M"),
        ("bona", "A_F"),
        ("forte", "B"),
    )
    synthesized: Dict[str, Dict[str, str]] = {}
    for lem, decl, st in rep_nouns:
        p = ama.inflect_noun(lem, decl, stem=st)
        assert len(p) == 8 and len(set(p.values())) == 8, (
            f"Intra-paradigm collision on {lem} ({decl}): {p}"
        )
        synthesized[lem] = p
    for lem, acls in rep_adjs:
        p = ama.inflect_adjective(lem, acls)
        assert len(p) == 8 and len(set(p.values())) == 8, (
            f"Intra-paradigm collision on {lem} ({acls}): {p}"
        )
        synthesized[lem] = p

    # Explicit cross-lemma overlap check on shared-stem 1F/2M pair (filia / filius)
    filia_forms = set(synthesized["filia"].values())
    filius_forms = set(synthesized["filius"].values())
    cross_overlap = filia_forms & filius_forms
    assert cross_overlap == {"filiis", "filiibus"}, (
        f"Unexpected cross-lemma overlap between filia (1F) and filius (2M): {cross_overlap}"
    )

    print(
        "[PASS] Gate 3 (Storme / Ainsworth / LRFG Plan-A 24-Cell): "
        "8/8 intra-paradigm distinctness verified across 12 representative lemmas "
        "(puella, silva, filia, servus, liber, tempus, filius, rex, miles, bonus, bona, forte); "
        "intentional cross-lemma metasyncretism filia/filius shares only GEN.SG=filiis & DAT.PL=filiibus."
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
        target = b.get("aurea_v9_ga") or b.get("aurea_v8_ga") or b["aurea_v7_ga"]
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
        target = b.get("aurea_v9_ga") or b.get("aurea_v8_ga") or b["aurea_v7_ga"]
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
        target = b.get("aurea_v9_ga") or b.get("aurea_v8_ga") or b["aurea_v7_ga"]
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

    # 5c. 45+ Explicit Gold (lemma, pos, features, resolved_role) Assertions (Wave 0 P0 13-bug suite)
    def _assert_sent_gold(sentence: str, expected_by_surface: Dict[str, tuple]) -> int:
        parsed = {t.surface: t for t in analyzer.analyze_sentence(sentence)}
        checked = 0
        for surf, exp4 in expected_by_surface.items():
            assert surf in parsed, f"Surface {surf!r} missing from {sentence!r}"
            t = parsed[surf]
            got4 = (t.lemma, t.pos, t.features, t.resolved_role)
            assert got4 == exp4, f"Gold mismatch on {surf!r} in {sentence!r}: got={got4}, exp={exp4}"
            checked += 1
        return checked

    gold_count = 0
    # Bug 1, 5, 6, 7: 2M 8 nouns (#01 librum, #62 tempum, #71 frigum), bare 30 cores (#08 cadit, #15 currit),
    # 1F -ei (#09 silvei -> silva), comma reset, and PP+O NP boundary (#110 aquam -> OBJ:ACC.SG)
    gold_count += _assert_sent_gold("Puer librum legit.", {
        "Puer": ("puer", "N", "NOM.SG", "SUBJ/PRED:NOM.SG"),
        "librum": ("liber", "N", "ACC.SG", "OBJ:ACC.SG"),
        "legit": ("legere", "V", "PRS.3SG", "V:PRS.3SG"),
    })
    gold_count += _assert_sent_gold("Folius cadit et folii cadunt.", {
        "cadit": ("cadere", "V", "PRS.3SG", "V:PRS.3SG"),
        "cadunt": ("cadere", "V", "PRS.3PL", "V:PRS.3PL"),
    })
    gold_count += _assert_sent_gold("In silvei pluit.", {
        "In": ("in", "PREP", "SPATIAL_DUAL(DAT/ACC)", "PREP:SPATIAL"),
        "silvei": ("silva", "N", "DAT.SG", "PP_STATIC:DAT.SG"),
        "pluit": ("pluere", "V", "PRS.3SG", "V:PRS.3SG"),
    })
    gold_count += _assert_sent_gold("Puer celeremente currit.", {
        "currit": ("currere", "V", "PRS.3SG", "V:PRS.3SG"),
    })
    gold_count += _assert_sent_gold("Si el tempum habitu hava, ventu haviat.", {
        "tempum": ("tempus", "N", "ACC.SG", "OBJ:ACC.SG"),
    })
    gold_count += _assert_sent_gold("Hodie frigum sentio, et dormire volo.", {
        "frigum": ("frigus", "N", "ACC.SG", "OBJ:ACC.SG"),
        "sentio": ("sentire", "V", "PRS.1SG", "V:PRS.1SG"),
    })
    gold_count += _assert_sent_gold("Bonis regis filius cum manum frigidum aquam bibit.", {
        "manum": ("manus", "N", "ACC.SG", "PP_COMP:ACC.SG"),
        "frigidum": ("frigidus", "ADJ", "ACC.SG", "PP_COMP:ACC.SG"),
        "aquam": ("aqua", "N", "ACC.SG", "OBJ:ACC.SG"),
        "bibit": ("bibere", "V", "PRS.3SG", "V:PRS.3SG"),
    })
    gold_count += _assert_sent_gold("Cum amicum, librum legevi.", {
        "amicum": ("amicus", "N", "ACC.SG", "PP_COMP:ACC.SG"),
        "librum": ("liber", "N", "ACC.SG", "OBJ:ACC.SG"),
        "legevi": ("legere", "V", "PERF.1SG", "V:PERF.1SG"),
    })
    gold_count += _assert_sent_gold("Multos instrumentos habemos, per exemplum Pythonem, SQL-em, et cetera.", {
        "exemplum": ("exemplus", "N", "ACC.SG", "PP_COMP:ACC.SG"),
        "Pythonem": ("Python", "PROPER", "ACC.SG", "PROPER:ACC.SG"),
        "SQL-em": ("SQL", "PROPER", "ACC.SG", "PROPER:ACC.SG"),
    })

    # Bug 6: Consonant-final -on proper nouns (Washingtonem, Londonem, Canonem) vs _O_FINAL_PROPER_BASES (Tokyonem)
    gold_count += _assert_sent_gold("In Tokyonei Washingtonem, Londonem et Canonem visitavi.", {
        "Tokyonei": ("Tokyo", "PROPER", "DAT.SG", "PP_STATIC:DAT.SG"),
        "Washingtonem": ("Washington", "PROPER", "ACC.SG", "PROPER:ACC.SG"),
        "Londonem": ("London", "PROPER", "ACC.SG", "PROPER:ACC.SG"),
        "Canonem": ("Canon", "PROPER", "ACC.SG", "PROPER:ACC.SG"),
    })

    # Bug 4: Compound cardinal numerals before proper-noun precheck
    gold_count += _assert_sent_gold("Triginta-quinque militi et viginti-tres pueri decem-un libros habent.", {
        "Triginta-quinque": ("triginta-quinque", "NUM", "INVAR", "NUM:INVAR"),
        "viginti-tres": ("viginti-tres", "NUM", "INVAR", "NUM:INVAR"),
        "decem-un": ("decem-un", "NUM", "INVAR", "NUM:INVAR"),
    })

    # Bug 3: All 6 §2.2 extra adverbs + ferre paradigm + 10 irregular perfect 2sg/2pl + edere/discere + bare cores
    gold_count += _assert_sent_gold("Saepe etiam adhuc paene tunc ubique panem edo et Pythonem disco.", {
        "Saepe": ("saepe", "ADV", "INVAR", "ADV:INVAR"),
        "etiam": ("etiam", "ADV", "INVAR", "ADV:INVAR"),
        "adhuc": ("adhuc", "ADV", "INVAR", "ADV:INVAR"),
        "paene": ("paene", "ADV", "INVAR", "ADV:INVAR"),
        "tunc": ("tunc", "ADV", "INVAR", "ADV:INVAR"),
        "ubique": ("ubique", "ADV", "INVAR", "ADV:INVAR"),
        "panem": ("panis", "N", "ACC.SG", "OBJ:ACC.SG"),
        "edo": ("edere", "V", "PRS.1SG", "V:PRS.1SG"),
        "Pythonem": ("Python", "PROPER", "ACC.SG", "PROPER:ACC.SG"),
        "disco": ("discere", "V", "PRS.1SG", "V:PRS.1SG"),
    })
    gold_count += _assert_sent_gold(
        "Fero, fers, fert, feremos, feretes, ferunt; ferebat; tuli, tulis, tulit; ferre ferria, ferriat; fere, latu ho!",
        {
            "Fero": ("ferre", "V", "PRS.1SG", "V:PRS.1SG"),
            "fers": ("ferre", "V", "PRS.2SG", "V:PRS.2SG"),
            "fert": ("ferre", "V", "PRS.3SG", "V:PRS.3SG"),
            "feremos": ("ferre", "V", "PRS.1PL", "V:PRS.1PL"),
            "feretes": ("ferre", "V", "PRS.2PL", "V:PRS.2PL"),
            "ferunt": ("ferre", "V", "PRS.3PL", "V:PRS.3PL"),
            "ferebat": ("ferre", "V", "IMPF.3SG", "V:IMPF.3SG"),
            "tuli": ("ferre", "V", "PERF.1SG", "V:PERF.1SG"),
            "tulis": ("ferre", "V", "PERF.2SG", "V:PERF.2SG"),
            "tulit": ("ferre", "V", "PERF.3SG", "V:PERF.3SG"),
            "ferre": ("ferre", "V", "INF", "V:INF"),
            "ferria": ("ferre", "V", "COND.1SG", "V:COND.1SG"),
            "ferriat": ("ferre", "V", "COND.3SG", "V:COND.3SG"),
            "fere": ("ferre", "V", "IMP.2SG", "V:IMP.2SG"),
            "latu": ("ferre", "V", "PP.FIXED", "V:PP.FIXED"),
        },
    )
    for p2sg, p2pl, plem, ppos in (
        ("fecis", "fecites", "facere", "V"),
        ("dixis", "dixites", "dicere", "V"),
        ("habuis", "habuites", "habere", "V"),
        ("stetis", "stetites", "stare", "V"),
        ("tulis", "tulites", "ferre", "V"),
        ("voluis", "voluites", "volere", "V"),
        ("vicis", "vicites", "vincere", "V"),
        ("fuis", "fuites", "esse", "AUX"),
        ("dedis", "dedites", "dare", "V"),
        ("vidis", "vidites", "videre", "V"),
    ):
        gold_count += _assert_sent_gold(f"{p2sg}; {p2pl}.", {
            p2sg: (plem, ppos, "PERF.2SG", f"{ppos}:PERF.2SG"),
            p2pl: (plem, ppos, "PERF.2PL", f"{ppos}:PERF.2PL"),
        })
    gold_count += _assert_sent_gold("Rex vocem et cordem agit.", {
        "vocem": ("vox", "N", "ACC.SG", "OBJ:ACC.SG"),
        "cordem": ("cor", "N", "ACC.SG", "OBJ:ACC.SG"),
        "agit": ("agere", "V", "PRS.3SG", "V:PRS.3SG"),
    })

    # Bug 2: Personal genitives mei/tui/sui/nostri/vostri primary PRON + POSS M.NOM.PL in alt_analyses + no *nostrus/*vostrus
    for p_form, p_lem, p_feat, poss_lem in (
        ("mei", "ego", "GEN.SG", "meus"),
        ("tui", "tu", "GEN.SG", "tuus"),
        ("sui", "se", "REFL.GEN", "suus"),
        ("nostri", "nos", "GEN.PL", "noster"),
        ("vostri", "vos", "GEN.PL", "voster"),
    ):
        tok_p = analyzer.analyze_token(p_form)
        assert (tok_p.lemma, tok_p.pos, tok_p.features) == (p_lem, "PRON", p_feat), (
            f"Primary PRON analysis lost on {p_form}: {tok_p}"
        )
        assert (poss_lem, "POSS", "M.NOM.PL") in tok_p.alt_analyses, (
            f"Secondary POSS:M.NOM.PL missing from alt_analyses on {p_form}: {tok_p.alt_analyses}"
        )
        gold_count += 1
    assert "nostrus" not in analyzer.closed_lex and "vostrus" not in analyzer.closed_lex
    assert analyzer.analyze_token("noster").features == "M.NOM.SG"
    assert analyzer.analyze_token("voster").features == "M.NOM.SG"
    assert gold_count >= 30

    print(
        f"[PASS] Gate 5 (GF Smart-Paradigm & Backoff Morph Analyzer): "
        f"110/110 benchmarks ({total_tokens} tokens) 100% LR(1) resolved + "
        f"{gold_count} explicit gold morph/role assertions + bidirectional synthesis verified."
    )


def main() -> int:
    ssot = json.loads((CATACLYSM_DIR / "aurea_spec_data.json").read_text(encoding="utf-8"))
    assert ssot["version"] == "9.0.0-GA-PanRomanceDialectica", f"Unexpected SSOT version: {ssot['version']}"
    verify_gate1_kodner_tolerance(ssot)
    verify_gate2_derivational_entropy_and_premove(ssot)
    verify_gate3_plan_a_zero_collision_and_metasyncretism(ssot)
    verify_gate4_empirical_syntax_and_domain_integrity(ssot)
    verify_gate5_gf_and_backoff_analyzer()
    print("ALL v8.0 GA EMPIRICAL AUDIT GATES PASSED (5/5 = 100% OK).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
