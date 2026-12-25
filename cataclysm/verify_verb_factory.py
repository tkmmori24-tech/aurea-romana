#!/usr/bin/env python3
"""Verification suite for Aurea Romana v6.0 GA Combinatorial Verb Factory.
Verifies:
  1. 100% exact parity against all 462 verbs (162 single + 300 compound)
     in AUREA_V6_VERB_DERIVATION_LEXICON.md (with prae- normalization).
  2. Unified 2-stem invariant (pp_stem == deriv_stem across all verbs).
  3. Strict 10 irregular synthetic perfects & zero present/perfect homophony
     across all 6 persons (including venire/bibere regularization).
  4. Strict 30 unified irregular S-stems closed set (17 core + 13 extended).
  5. Intransitive -bile guard (ire, venire, stare, currere, fluere -> "—")
     and videre -> visibile lexicalization.
  6. Pure ASCII 23-letter orthography (no acute accents, no k/w/y, no pre- prefix).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verb_factory import (
    AureaVerbFactory,
    CORE_IRREG_PERF_10,
    CORE_IRREG_S_STEMS_17,
    CORE_VERBS,
    EXTENDED_IRREG_S_STEMS,
    FORBIDDEN_PREFIX_PAIRS,
    INTRANSITIVE_CORES_5,
    PREFIX_SPECS,
    PREMOVE_TRANSITIVIZED_BASES_8,
    UNIFIED_IRREG_S_STEMS_30,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PURE_ASCII_23_RE = re.compile(r"^[abcdefghijlmnopqrstuvxz]+$")


def assert_pure_ascii_23(word: str, label: str) -> None:
    assert PURE_ASCII_23_RE.match(word), f"Non-pure-ASCII-23 word in {label}: {word!r}"


def main() -> int:
    lex_path = Path(__file__).parent / "AUREA_V6_VERB_DERIVATION_LEXICON.md"
    text = lex_path.read_text(encoding="utf-8")
    factory = AureaVerbFactory(include_extended=False, lexicon_path=lex_path)

    # 0. Closed-set invariants
    assert len(PREFIX_SPECS) == 18, f"Expected 18 prefixes, got {len(PREFIX_SPECS)}"
    assert "prae" in PREFIX_SPECS and "pre" not in PREFIX_SPECS, "Prefix pre- must be normalized to prae-"
    assert len(CORE_IRREG_PERF_10) == 10, f"Expected 10 irregular perfects, got {len(CORE_IRREG_PERF_10)}"
    assert "venire" not in CORE_IRREG_PERF_10 and "bibere" not in CORE_IRREG_PERF_10 and "ire" not in CORE_IRREG_PERF_10
    assert len(CORE_IRREG_S_STEMS_17) == 17
    assert len(EXTENDED_IRREG_S_STEMS) == 13
    assert len(UNIFIED_IRREG_S_STEMS_30) == 30
    assert "est" not in UNIFIED_IRREG_S_STEMS_30.values() and "esse" not in UNIFIED_IRREG_S_STEMS_30
    assert UNIFIED_IRREG_S_STEMS_30["habere"] == "habit"
    assert UNIFIED_IRREG_S_STEMS_30["vincere"] == "vict"
    assert UNIFIED_IRREG_S_STEMS_30["ponere"] == "posit"
    assert INTRANSITIVE_CORES_5 == {"ire", "venire", "stare", "currere", "fluere"}
    assert len(PREMOVE_TRANSITIVIZED_BASES_8) == 8
    for pname, pspec in PREFIX_SPECS.items():
        assert pspec.spatial_vector in {"SOURCE", "GOAL", "PATH", "LOCATION", "COUNTER", "ITERATIVE", "REVERSAL"}, pname
        assert pspec.telicity_shift in {"telic", "atelic", "neutral"}, pname
        assert pspec.valency_effect in {"preserve", "transitivize", "applicative_dat"}, pname

    for cname, cspec in CORE_VERBS.items():
        assert cspec.pp_stem == cspec.deriv_tio_stem, f"3-stem split in core {cname}: {cspec.pp_stem} != {cspec.deriv_tio_stem}"
        if cspec.prefixed_pp_stem or cspec.prefixed_deriv_stem:
            assert cspec.prefixed_pp_stem == cspec.prefixed_deriv_stem, (
                f"3-stem split in prefixed {cname}: {cspec.prefixed_pp_stem} != {cspec.prefixed_deriv_stem}"
            )
        assert cspec.perf_is_irreg == (cname in CORE_IRREG_PERF_10), f"perf_is_irreg mismatch for {cname}"

    # 1. Exact parity against all 162 single + 300 compound verbs in lexicon
    singles = re.findall(
        r"^\|\s*\*\*`([a-z]+)`\*\*[^|]*\|\s*`([a-z]+)\s*\+\s*([a-z]+)`\s*\|",
        text,
        re.M,
    )
    compounds = re.findall(
        r"^\|\s*\*\*`([a-z]+)`\*\*[^|]*\|\s*`([a-z]+)\s*\+\s*([a-z]+)\s*\+\s*([a-z]+)`\s*\|",
        text,
        re.M,
    )

    assert len(singles) == 162, f"Expected 162 singles in lexicon, got {len(singles)}"
    assert len(compounds) == 300, f"Expected 300 compounds in lexicon, got {len(compounds)}"

    # Historical doublets sharing the same formula (e.g. re + agere -> reagere [modern] / redigere [classical])
    DOUBLETS = {("re", "agere"): {"reagere", "redigere"}}

    mismatches = []
    for expected, p1, core in singles:
        gv = factory.make(p1, core, None)
        if gv.verb != expected and expected not in DOUBLETS.get((p1, core), set()):
            mismatches.append((f"{p1} + {core}", expected, gv.verb))

    for expected, p2, p1, core in compounds:
        gv = factory.make(p1, core, p2)
        if gv.verb != expected:
            mismatches.append((f"{p2} + {p1} + {core}", expected, gv.verb))

    if mismatches:
        print(f"PARITY MISMATCHES ({len(mismatches)}):")
        for formula, exp, got in mismatches:
            print(f"  {formula}: expected={exp}, got={got}")
        return 1

    print(f"[PASS] 100% Lexicon Parity: {len(singles)}/{len(singles)} single + {len(compounds)}/{len(compounds)} compound = 462/462 exact match.")

    d2_s = factory.mass_generate(depths=(2,), tiers=("S",))
    assert len(d2_s) == 300, f"Expected 300 Tier-S depth-2 verbs from mass_generate, got {len(d2_s)}"
    print(f"[PASS] Mass Generation Tier-S Depth-2 completeness: {len(d2_s)}/300.")

    # Spot checks for unified 2-stem, prae-, videre->visibile, intransitive guard, venire->venivi
    gv_prae_sup = factory.make("sub", "ponere", "prae")
    assert gv_prae_sup.verb == "praesupponere"
    assert gv_prae_sup.pp_stem == gv_prae_sup.deriv_stem == "praesupposit"
    assert gv_prae_sup.pp_fixed == "praesuppositu"
    assert gv_prae_sup.derivations["part_past_A"] == "praesuppositus / praesupposita"

    gv_reprod = factory.make("pro", "ducere", "re")
    assert gv_reprod.pp_stem == gv_reprod.deriv_stem == "reproduct"
    assert gv_reprod.derivations["part_past_A"] == "reproductus / reproducta"

    gv_perv = factory.make("per", "venire")
    assert gv_perv.perfect["1sg"] == "pervenivi"
    assert gv_perv.perfect["3sg"] == "pervenivit"
    assert gv_perv.present["3sg"] == "pervenit"
    assert gv_perv.derivations["adj_potential_B"] == "—"
    assert gv_perv.premove["valency_class"] == "intransitive"

    # v8.0 PREMOVE transitivized compound spot checks
    gv_inv = factory.make("in", "venire")
    assert gv_inv.verb == "invenire"
    assert gv_inv.derivations["adj_potential_B"] == "inventibile"
    assert gv_inv.premove["valency_class"] == "transitive_via_preverb"
    gv_reinv = factory.make("in", "venire", "re")
    assert gv_reinv.verb == "reinvenire"
    assert gv_reinv.derivations["adj_potential_B"] == "reinventibile"
    gv_trans = factory.make("trans", "ire")
    assert gv_trans.derivations["adj_potential_B"] == "transitibile"
    gv_percur = factory.make("per", "currere")
    assert gv_percur.derivations["adj_potential_B"] == "percursibile"

    gv_praevid = factory.make("prae", "videre")
    assert gv_praevid.verb == "praevidere"
    assert gv_praevid.derivations["adj_potential_B"] == "praevisibile"

    # 2. Conjugation, unified 2-stem, zero homophony, pure ASCII 23, and 5-way derivation invariants on mass production (S+A)
    sa_all = factory.mass_generate(depths=(1, 2), tiers=("S", "A"))
    seen = set()
    for gv in sa_all:
        assert gv.verb not in seen, f"Duplicate generated verb: {gv.verb}"
        seen.add(gv.verb)
        assert_pure_ascii_23(gv.verb, "verb")
        assert gv.pp_stem == gv.deriv_stem, f"3-stem split in {gv.verb}: {gv.pp_stem} != {gv.deriv_stem}"
        assert gv.present["1pl"].endswith("mos"), f"1pl must end in -mos: {gv.present['1pl']}"
        assert gv.present["2pl"].endswith("tes"), f"2pl must end in -tes: {gv.present['2pl']}"
        assert gv.imperfect["1pl"].endswith("bamos"), f"impf 1pl: {gv.imperfect['1pl']}"
        assert gv.perfect["1pl"].endswith("imos"), f"perf 1pl: {gv.perfect['1pl']}"
        assert gv.conditional["1sg"].endswith("ia"), f"cond 1sg: {gv.conditional['1sg']}"
        assert gv.conditional["3sg"].endswith("iat"), f"cond 3sg: {gv.conditional['3sg']}"
        assert gv.conditional["3pl"].endswith("iant"), f"cond 3pl: {gv.conditional['3pl']}"
        assert gv.pp_fixed == gv.pp_stem + "u", f"fixed pp mismatch: {gv.pp_fixed}"
        assert gv.gerund.endswith("ndo"), f"gerund must end in -ndo: {gv.gerund}"

        # Zero present/perfect homophony across all 6 persons
        pres_set = set(gv.present.values())
        perf_set = set(gv.perfect.values())
        overlap = pres_set & perf_set
        assert not overlap, f"Present/Perfect homophony collision in {gv.verb}: {overlap}"

        # Pure ASCII 23 across all conjugated forms
        for tbl_name, tbl in (
            ("present", gv.present),
            ("imperfect", gv.imperfect),
            ("perfect", gv.perfect),
            ("conditional", gv.conditional),
            ("imperative", gv.imperative),
        ):
            for form in tbl.values():
                assert_pure_ascii_23(form, f"{gv.verb}.{tbl_name}")
        assert_pure_ascii_23(gv.pp_fixed, f"{gv.verb}.pp_fixed")
        assert_pure_ascii_23(gv.gerund, f"{gv.verb}.gerund")

        # Derivations & PREMOVE-aware intransitive -bile guard
        assert gv.derivations["noun_action_F"] == gv.deriv_stem + "io"
        assert gv.derivations["noun_agent_M"] == gv.deriv_stem + "or"
        assert gv.derivations["part_pres_B"].endswith("nte")
        assert gv.derivations["part_past_A"] == f"{gv.pp_stem}us / {gv.pp_stem}a"
        assert "spatial_vector" in gv.premove and "telicity" in gv.premove and "valency_class" in gv.premove
        if gv.core in INTRANSITIVE_CORES_5 and gv.premove["valency_class"] == "intransitive":
            assert gv.derivations["adj_potential_B"] == "—", (
                f"Intransitive {gv.verb} must guard -bile with '—', got {gv.derivations['adj_potential_B']}"
            )
        elif gv.core in INTRANSITIVE_CORES_5:
            assert gv.derivations["adj_potential_B"] == gv.pp_stem + "ibile", (
                f"PREMOVE transitivized {gv.verb} must use S-stem + -ibile, got {gv.derivations['adj_potential_B']}"
            )
            assert_pure_ascii_23(gv.derivations["adj_potential_B"], f"{gv.verb}.bile")
        else:
            assert gv.derivations["adj_potential_B"].endswith("bile")
            assert_pure_ascii_23(gv.derivations["adj_potential_B"], f"{gv.verb}.bile")

        if gv.p2 is not None:
            assert (gv.p2, gv.p1) not in FORBIDDEN_PREFIX_PAIRS

    print(f"[PASS] Mass Generation (20 core, S+A): {len(sa_all):,} unique verbs ({len(sa_all)*6:,} lexical items) passed all v6.0 GA invariants.")

    # 3. Extended 30-core factory test (including fluere intransitive guard)
    ext_factory = AureaVerbFactory(include_extended=True, lexicon_path=lex_path)
    ext_sa = ext_factory.mass_generate(depths=(1, 2), tiers=("S", "A"))
    ext_names = [g.verb for g in ext_sa]
    assert len(ext_names) == len(set(ext_names)), "Duplicates found in extended generation!"
    assert ext_factory.make("con", "struere", "re").verb == "reconstruere"
    assert ext_factory.make("con", "struere", "re").pp_stem == "reconstruct"
    assert ext_factory.make("in", "claudere", "re").verb == "reincludere"
    assert ext_factory.make("ex", "portare", "re").verb == "reexportare"
    assert ext_factory.make("con", "formare", "trans").verb == "transconformare"
    assert ext_factory.make("in", "fluere").derivations["adj_potential_B"] == "—"
    for gv in ext_sa:
        assert gv.pp_stem == gv.deriv_stem
        assert not (set(gv.present.values()) & set(gv.perfect.values()))
        if gv.core in INTRANSITIVE_CORES_5 and gv.premove["valency_class"] == "intransitive":
            assert gv.derivations["adj_potential_B"] == "—"
        elif gv.core in INTRANSITIVE_CORES_5:
            assert gv.derivations["adj_potential_B"] == gv.pp_stem + "ibile"
    print(f"[PASS] Extended Mass Generation (30 core, S+A): {len(ext_sa):,} unique verbs ({len(ext_sa)*6:,} lexical items), unified 2-stem & PREMOVE intransitive guards passed.")

    # 4. Verify minified aurea_v6_verbs_generated.json matches mass_generate(depths=(1,2), tiers=('S','A')) 100% losslessly
    import json as _json
    from dataclasses import asdict as _asdict
    gen_json_path = Path(__file__).parent / "aurea_v6_verbs_generated.json"
    assert gen_json_path.exists(), f"Missing {gen_json_path}"
    disk_verbs = _json.loads(gen_json_path.read_text(encoding="utf-8"))
    expected_verbs = [_asdict(gv) for gv in sa_all]
    assert disk_verbs == expected_verbs, f"aurea_v6_verbs_generated.json mismatch: {len(disk_verbs)} vs {len(expected_verbs)}"
    print(f"[PASS] Minified aurea_v6_verbs_generated.json ({gen_json_path.stat().st_size:,} B) 100% lossless parity verified ({len(disk_verbs):,} verbs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
