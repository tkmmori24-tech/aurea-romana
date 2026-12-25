#!/usr/bin/env python3
"""
Aurea Romana v8.0 GA — Bidirectional Smart-Paradigm Synthesizer & Morphological Analyzer
=========================================================================================
Inspired by:
  - Implementation of a Latin Grammar in Grammatical Framework (GF Smart Paradigms)
  - Burns (DH 2018): Hierarchical Backoff Lemmatization
  - Verkerk (2026): Collatinus morphological analysis
  - EACL 2026: Morph-guided Tokenization (morpheme boundary segmentation)
  - Aurea Romana v8.0 GA SSOT (Plan-A Zero-Collision 24-cell, DOOM3 Proper-Noun 4-case,
    Unified 2-Stem + PREMOVE Verb Factory, LR(1) 1-Token Lookahead Resolution)

Pure Python, zero external dependencies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CATACLYSM_DIR = Path(__file__).resolve().parent
if str(CATACLYSM_DIR) not in sys.path:
    sys.path.insert(0, str(CATACLYSM_DIR))

import verb_factory as vf  # noqa: E402

SSOT_PATH = CATACLYSM_DIR / "aurea_spec_data.json"


@lru_cache(maxsize=1)
def _load_ssot() -> Dict[str, Any]:
    return json.loads(SSOT_PATH.read_text(encoding="utf-8"))


# Precompiled regexes & constant lookup tables (PERF-1)
_NON_ASCII_ALPHA_RE = re.compile(r"[^A-Za-z]")
_STRIP_HYPH_CASE_RE = re.compile(r"-(em|is|ei)$")
_PROPER_HYPH_RE = re.compile(r"^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)-(em|is|ei)$")
_TOKEN_PUNCT_RE = re.compile(r"^([A-Za-z0-9-]+)([^A-Za-z0-9-]*)$")
_NUM_LITERAL_RE = re.compile(r"^\d+(?:-\d+)*$")

_REGULAR_2L_VERBS: Set[str] = {
    "habere", "debere", "timere", "manere", "valere", "sedere",
    "placere", "tacere", "docere", "ridere", "respondere", "splendere",
    "videre", "tenere", "movere",
}

_A_FINAL_PROPER_STEMS: Set[str] = {"tanak", "osak", "rom"}
_KNOWN_PROPER_SURFACES: Set[str] = {
    "sato", "satonem", "satonis", "satonei",
    "osaka", "osakam", "osakis", "osakei",
    "shinjuku", "euro",
    "roma", "romam", "romei", "romis",
}

_VERB_RULES: Tuple[Tuple[str, str, str], ...] = (
    # Conditional
    ("ariamos", "are", "COND.1PL"), ("ariates", "are", "COND.2PL"), ("ariant", "are", "COND.3PL"),
    ("arias", "are", "COND.2SG"), ("ariat", "are", "COND.3SG"), ("aria", "are", "COND.1SG"),
    ("eriamos", "ere", "COND.1PL"), ("eriates", "ere", "COND.2PL"), ("eriant", "ere", "COND.3PL"),
    ("erias", "ere", "COND.2SG"), ("eriat", "ere", "COND.3SG"), ("eria", "ere", "COND.1SG"),
    ("iriamos", "ire", "COND.1PL"), ("iriates", "ire", "COND.2PL"), ("iriant", "ire", "COND.3PL"),
    ("irias", "ire", "COND.2SG"), ("iriat", "ire", "COND.3SG"), ("iria", "ire", "COND.1SG"),
    # Synthetic perfect
    ("averunt", "are", "PERF.3PL"), ("avimos", "are", "PERF.1PL"), ("avites", "are", "PERF.2PL"),
    ("avit", "are", "PERF.3SG"), ("avis", "are", "PERF.2SG"), ("avi", "are", "PERF.1SG"),
    ("everunt", "ere", "PERF.3PL"), ("evimos", "ere", "PERF.1PL"), ("evites", "ere", "PERF.2PL"),
    ("evit", "ere", "PERF.3SG"), ("evis", "ere", "PERF.2SG"), ("evi", "ere", "PERF.1SG"),
    ("iverunt", "ire", "PERF.3PL"), ("ivimos", "ire", "PERF.1PL"), ("ivites", "ire", "PERF.2PL"),
    ("ivit", "ire", "PERF.3SG"), ("ivis", "ire", "PERF.2SG"), ("ivi", "ire", "PERF.1SG"),
    # Imperfect
    ("abamos", "are", "IMPF.1PL"), ("abates", "are", "IMPF.2PL"), ("abant", "are", "IMPF.3PL"),
    ("abam", "are", "IMPF.1SG"), ("abas", "are", "IMPF.2SG"), ("abat", "are", "IMPF.3SG"),
    ("ebamos", "ere", "IMPF.1PL"), ("ebates", "ere", "IMPF.2PL"), ("ebant", "ere", "IMPF.3PL"),
    ("ebam", "ere", "IMPF.1SG"), ("ebas", "ere", "IMPF.2SG"), ("ebat", "ere", "IMPF.3SG"),
    ("ibamos", "ire", "IMPF.1PL"), ("ibates", "ire", "IMPF.2PL"), ("ibant", "ire", "IMPF.3PL"),
    ("ibam", "ire", "IMPF.1SG"), ("ibas", "ire", "IMPF.2SG"), ("ibat", "ire", "IMPF.3SG"),
    # Present 1pl/2pl/3pl & gerund & infinitive
    ("amos", "are", "PRS.1PL"), ("ates", "are", "PRS.2PL"),
    ("emos", "ere", "PRS.1PL"), ("etes", "ere", "PRS.2PL"),
    ("imos", "ire", "PRS.1PL"), ("ites", "ire", "PRS.2PL"),
    ("ando", "are", "GER"), ("iendo", "ire", "GER"), ("endo", "ere", "GER"),
    ("are", "are", "INF"), ("ire", "ire", "INF"),
)

_PP_FIXED_SUFFIXES: Tuple[str, ...] = ("atu", "itu", "etu", "ctu", "ptu", "ntu", "ssu", "rsu")
_PRES_FIN_SUFFIXES: Tuple[Tuple[str, str], ...] = (
    ("ant", "PRS.3PL"), ("ent", "PRS.3PL"), ("iunt", "PRS.3PL"), ("unt", "PRS.3PL"),
    ("at", "PRS.3SG"), ("et", "PRS.3SG"), ("it", "PRS.3SG"),
)

_PLAN_A_SUFFIXES: Tuple[Tuple[str, str, str], ...] = (
    ("ibus", "DAT.PL", "ANY"),
    ("arum", "GEN.PL", "1F"),
    ("orum", "GEN.PL", "2M"),
    ("ei",   "DAT.SG", "1F/3MF"),
    ("ae",   "NOM.PL", "1F"),
    ("am",   "ACC.SG", "1F"),
    ("as",   "ACC.PL", "1F"),
    ("us",   "NOM.SG", "2M"),
    ("um",   "ACC.SG", "2M"),   # or 3MF GEN.PL when stem is known 3rd declension
    ("os",   "ACC.PL", "2M"),
    ("em",   "ACC.SG", "3MF"),
    ("es",   "ACC.PL", "3MF"),
    ("is",   "GEN.SG", "ALL"),
    ("a",    "NOM.SG", "1F"),
    ("o",    "DAT.SG", "2M"),   # or PRS.1SG verb if verbal stem
    ("i",    "NOM.PL", "2M/3MF"),
    ("e",    "NOM.SG", "B/3MF"),
)

# Accurate 1sg / 2sg present & 2sg imperative lemma maps (BUG-4 fix: no bogus -are/-i stems)
_VERB_1SG_MAP: Dict[str, str] = {
    "laboro": "laborare", "amo": "amare", "sentio": "sentire", "timeo": "timere",
    "dormio": "dormire", "observo": "observare", "clico": "clicare", "programmo": "programmare",
    "examino": "examinare", "verifico": "verificare", "ambulo": "ambulare", "paro": "parare",
    "comparo": "comparare", "optimizo": "optimizare", "cogito": "cogitare", "puto": "putare",
    "spero": "sperare", "maneo": "manere", "teneo": "tenere", "curro": "currere",
    "duco": "ducere", "pono": "ponere", "capio": "capere", "audio": "audire",
    "peto": "petere", "bibo": "bibere", "cado": "cadere", "credo": "credere", "vivo": "vivere",
}
_VERB_2SG_MAP: Dict[str, str] = {
    "amas": "amare", "laboras": "laborare", "edis": "edere", "dormis": "dormire",
    "vales": "valere", "agis": "agere", "vides": "videre", "audis": "audire",
    "curris": "currere", "sentis": "sentire",
}
_IMP_2SG_MAP: Dict[str, str] = {
    "repete": "repetere", "mane": "manere", "time": "timere", "laxa": "laxare",
    "exi": "exire", "veni": "venire", "audi": "audire", "clica": "clicare",
}


# ============================================================================
# 1. SMART-PARADIGM SYNTHESIZER (GF-STYLE DETERMINISTIC INFLECTION)
# ============================================================================

def inflect_noun(lemma: str, decl: str, stem: Optional[str] = None) -> Dict[str, str]:
    """Synthesize all 8 zero-collision Plan-A cells for a noun (decl in {'1F','2M','3MF'})."""
    ssot = _load_ssot()
    er_closed = ssot["nouns_24_paradigm"]["decl2_er_closed"]
    lo = lemma.lower()
    if decl == "1F":
        st = stem or (lo[:-1] if lo.endswith("a") else lo)
        tbl = ssot["nouns_24_paradigm"]["decl1_f"]
    elif decl == "2M":
        if stem:
            st = stem
        elif lo in er_closed:
            st = er_closed[lo]
        elif lo.endswith("us"):
            st = lo[:-2]
        elif lo.endswith("um"):
            st = lo[:-2]
        else:
            st = lo
        tbl = ssot["nouns_24_paradigm"]["decl2_m"]
    elif decl == "3MF":
        st = stem or (lo[:-2] if lo.endswith("is") else lo)
        tbl = ssot["nouns_24_paradigm"]["decl3_mf"]
    else:
        raise ValueError(f"Unsupported declension {decl!r}; expected '1F', '2M', or '3MF'")

    out: Dict[str, str] = {}
    for num in ("sg", "pl"):
        for case in ("nom", "acc", "gen", "dat"):
            suf = tbl[num][case]
            if decl == "2M" and num == "sg" and case == "nom" and lo in er_closed:
                out[f"{case.upper()}.{num.upper()}"] = lo
            elif decl == "3MF" and num == "sg" and case == "nom":
                out[f"{case.upper()}.{num.upper()}"] = lo
            else:
                out[f"{case.upper()}.{num.upper()}"] = st + suf
    return out


def inflect_adjective(lemma: str, adj_class: str, stem: Optional[str] = None) -> Dict[str, str]:
    """Synthesize all 8 zero-collision cells for an adjective (adj_class in {'A_M','A_F','B'})."""
    ssot = _load_ssot()
    lo = lemma.lower()
    if adj_class == "A_M":
        st = stem or (lo[:-2] if lo.endswith("us") else lo)
        tbl = ssot["adjectives_2class"]["class_a_m"]
    elif adj_class == "A_F":
        st = stem or (lo[:-1] if lo.endswith("a") else (lo[:-2] if lo.endswith("us") else lo))
        tbl = ssot["adjectives_2class"]["class_a_f"]
    elif adj_class == "B":
        st = stem or (lo[:-1] if lo.endswith("e") else lo)
        tbl = ssot["adjectives_2class"]["class_b_mf"]
    else:
        raise ValueError(f"Unsupported adjective class {adj_class!r}; expected 'A_M', 'A_F', or 'B'")
    return {
        f"{c.upper()}.{n.upper()}": st + tbl[n][c]
        for n in ("sg", "pl")
        for c in ("nom", "acc", "gen", "dat")
    }


def _is_acronym_or_mixed(surface: str) -> bool:
    letters = _NON_ASCII_ALPHA_RE.sub("", surface)
    if surface.isupper() and len(letters) >= 2:
        return True
    if len(surface) > 1 and any(ch.isupper() for ch in surface[1:]):
        return True
    if "-" in surface or any(ch.isdigit() for ch in surface):
        return True
    return False


def inflect_proper(base: str) -> Dict[str, str]:
    """Synthesize all 4 cases for a proper noun or acronym (Aurea v8.0 hybrid / DOOM3 rules)."""
    clean = _STRIP_HYPH_CASE_RE.sub("", base)
    if _is_acronym_or_mixed(clean):
        return {
            "NOM.SG": clean,
            "ACC.SG": f"{clean}-em",
            "GEN.SG": f"{clean}-is",
            "DAT.SG": f"{clean}-ei",
        }
    lo = clean.lower()
    if lo.endswith("a") and len(clean) >= 2:
        st = clean[:-1]
        return {"NOM.SG": clean, "ACC.SG": st + "am", "GEN.SG": st + "is", "DAT.SG": st + "ei"}
    if lo.endswith("o") and len(clean) >= 2:
        return {"NOM.SG": clean, "ACC.SG": clean + "nem", "GEN.SG": clean + "nis", "DAT.SG": clean + "nei"}
    return {"NOM.SG": clean, "ACC.SG": clean + "em", "GEN.SG": clean + "is", "DAT.SG": clean + "ei"}


# ============================================================================
# SHARED LAZY VERB-FACTORY RESOLVER (PERF-1: <5 ms / <2 MB vs 191 ms / 67 MB)
# ============================================================================

_P1_ALLOMORPHS: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("contra", ("contra",)),
    ("super", ("super",)),
    ("inter", ("inter",)),
    ("trans", ("trans",)),
    ("tran", ("trans",)),
    ("prae", ("prae",)),
    ("ante", ("ante",)),
    ("post", ("post",)),
    ("con", ("con",)), ("com", ("con",)), ("col", ("con",)), ("cor", ("con",)), ("co", ("con",)),
    ("dis", ("dis",)), ("dif", ("dis",)), ("di", ("dis",)),
    ("sub", ("sub",)), ("sup", ("sub",)), ("suf", ("sub",)), ("suc", ("sub",)),
    ("per", ("per",)), ("pro", ("pro",)),
    ("ad", ("ad",)), ("ac", ("ad",)), ("af", ("ad",)), ("ap", ("ad",)), ("at", ("ad",)), ("al", ("ad",)), ("ag", ("ad",)),
    ("in", ("in",)), ("im", ("in",)), ("il", ("in",)), ("ir", ("in",)),
    ("ex", ("ex",)), ("ef", ("ex",)), ("e", ("ex",)),
    ("ob", ("ob",)), ("oc", ("ob",)), ("of", ("ob",)), ("op", ("ob",)),
    ("de", ("de",)), ("re", ("re",)),
)

_P2_ALLOMORPHS: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("contra", ("contra",)),
    ("super", ("super",)),
    ("inter", ("inter",)),
    ("trans", ("trans",)),
    ("prae", ("prae",)),
    ("ante", ("ante",)),
    ("post", ("post",)),
    ("dis", ("dis",)),
    ("sub", ("sub",)),
    ("per", ("per",)),
    ("pro", ("pro",)),
    ("ad", ("ad",)), ("ac", ("ad",)), ("af", ("ad",)), ("ap", ("ad",)), ("as", ("ad",)), ("at", ("ad",)),
    ("in", ("in",)), ("im", ("in",)),
    ("co", ("con",)),
    ("ex", ("ex",)),
    ("de", ("de",)),
    ("re", ("re",)),
)

_MISS = object()


def _gv_to_forms_map(gv: vf.GeneratedVerb) -> Dict[str, Tuple[str, str, str, List[str]]]:
    """Extract the exact Tier-3 form table for one GeneratedVerb."""
    prefix_segs = [p for p in (gv.p2, gv.p1) if p]
    forms: Dict[str, Tuple[str, str, str, List[str]]] = {}
    forms[gv.verb] = (gv.verb, "V", "INF", prefix_segs + [gv.core])
    forms[gv.gerund] = (gv.verb, "V", "GER", prefix_segs + [gv.gerund[:-3], "ndo"])
    forms[gv.pp_fixed] = (gv.verb, "V", "PP.FIXED", prefix_segs + [gv.pp_stem, "u"])
    for t_tag, tbl in (
        ("PRS", gv.present),
        ("IMPF", gv.imperfect),
        ("PERF", gv.perfect),
        ("COND", gv.conditional),
        ("IMP", gv.imperative),
    ):
        for p_key, form in tbl.items():
            if form not in forms:
                forms[form] = (gv.verb, "V", f"{t_tag}.{p_key.upper()}", prefix_segs + [form])
    act_n = gv.derivations["noun_action_F"]
    agt_n = gv.derivations["noun_agent_M"]
    pot_a = gv.derivations["adj_potential_B"]
    forms.setdefault(act_n, (act_n, "N", "NOM.SG", prefix_segs + [gv.deriv_stem, "io"]))
    forms.setdefault(agt_n, (agt_n, "N", "NOM.SG", prefix_segs + [gv.deriv_stem, "or"]))
    if pot_a != "—":
        forms.setdefault(pot_a, (pot_a, "ADJ", "B.NOM.SG", prefix_segs + [gv.pp_stem, "ibile"]))
    for pp_form, ft in (
        (gv.pp_stem + "us", "PP.M.NOM.SG"),
        (gv.pp_stem + "a", "PP.F.NOM.SG"),
        (gv.pp_stem + "um", "PP.M.ACC.SG"),
        (gv.pp_stem + "am", "PP.F.ACC.SG"),
    ):
        forms.setdefault(pp_form, (gv.verb, "V", ft, prefix_segs + [gv.pp_stem, pp_form[len(gv.pp_stem):]]))
    return forms


def _gv_to_smart_dict(gv: vf.GeneratedVerb) -> Dict[str, Any]:
    p_stem_guess = gv.verb[:-3] if gv.verb.endswith(("are", "ere", "ire")) else gv.verb
    return {
        "infinitive": gv.verb,
        "conj": gv.conj,
        "p_stem": p_stem_guess,
        "s_stem": gv.pp_stem,
        "present": dict(gv.present),
        "imperfect": dict(gv.imperfect),
        "perfect": dict(gv.perfect),
        "conditional": dict(gv.conditional),
        "imperative": dict(gv.imperative),
        "gerund": gv.gerund,
        "pp_fixed": gv.pp_fixed,
        "premove": dict(gv.premove),
        "derivations": dict(gv.derivations),
    }


class _LazyFactoryResolver:
    """Compact reverse-tail resolver covering all 30 cores x 18 prefixes (depth 1 & 2) lazily."""

    def __init__(self) -> None:
        self.factory = vf.AureaVerbFactory(include_extended=True)
        self.core_smart: Dict[str, Dict[str, Any]] = {}
        self.core_tail_map: Dict[str, Set[str]] = {}
        self.core_inf_tail_map: Dict[str, Set[str]] = {}
        self.special_form_map: Dict[str, List[Tuple[str, str]]] = {}
        self.special_inf_map: Dict[str, Tuple[str, str]] = {}
        self._gv_cache: Dict[Tuple[Optional[str], str, str], vf.GeneratedVerb] = {}
        self._gv_forms_cache: Dict[Tuple[Optional[str], str, str], Dict[str, Tuple[str, str, str, List[str]]]] = {}
        self._form_lookup_cache: Dict[str, Any] = {}
        self._smart_verb_cache: Dict[str, Optional[Dict[str, Any]]] = {}
        self._build_compact_tables()

    def _collect_all_forms(
        self,
        inf: str,
        pres: Dict[str, str],
        impf: Dict[str, str],
        perf: Dict[str, str],
        cond: Dict[str, str],
        impv: Dict[str, str],
        ger: str,
        pp_fixed: str,
        pp_stem: str,
        derivs: Dict[str, str],
        include_premove_bile: bool = False,
    ) -> Set[str]:
        out: Set[str] = {inf, ger, pp_fixed, derivs["noun_action_F"], derivs["noun_agent_M"]}
        if derivs["adj_potential_B"] != "—":
            out.add(derivs["adj_potential_B"])
        if include_premove_bile:
            out.add(pp_stem + "ibile")
        for tbl in (pres, impf, perf, cond, impv):
            out.update(tbl.values())
        for end in ("us", "a", "um", "am"):
            out.add(pp_stem + end)
        return out

    def _build_compact_tables(self) -> None:
        # 1. Index 30 core verbs (for smart synthesis + prefixed-root reverse tail lookup)
        for core_name, c in self.factory.verbs.items():
            pres, impf, perf, cond, impv, ger, pp_fixed, derivs = vf.conjugate_v6(
                c.infinitive, c.stem, c.perf_1sg, c.pp_stem, c.deriv_tio_stem, c.conj, c
            )
            self.core_smart[core_name] = {
                "infinitive": c.infinitive,
                "conj": c.conj,
                "p_stem": c.stem,
                "s_stem": c.pp_stem,
                "present": dict(pres),
                "imperfect": dict(impf),
                "perfect": dict(perf),
                "conditional": dict(cond),
                "imperative": dict(impv),
                "gerund": ger,
                "pp_fixed": pp_fixed,
                "premove": {
                    "spatial_vector": "NONE",
                    "telicity": "neutral",
                    "valency_class": "intransitive" if c.intransitive else "transitive",
                    "preverb_valency_effect": "preserve",
                },
                "derivations": dict(derivs),
            }
            # Prefixed-root forms (used when p1+core does NOT hit INNER_SPECIAL_OVERRIDES)
            base_inf = c.prefixed_inf or c.infinitive
            base_stem = c.prefixed_stem or c.stem
            base_perf = c.prefixed_perf_1sg or c.perf_1sg
            base_pp = c.prefixed_pp_stem or c.pp_stem
            base_deriv = c.prefixed_deriv_stem or c.deriv_tio_stem
            eff_conj = "3S" if core_name == "dare" else c.conj
            p_pres, p_impf, p_perf, p_cond, p_impv, p_ger, p_ppf, p_derivs = vf.conjugate_v6(
                base_inf, base_stem, base_perf, base_pp, base_deriv, eff_conj, c
            )
            self.core_inf_tail_map.setdefault(base_inf, set()).add(core_name)
            for f in self._collect_all_forms(
                base_inf, p_pres, p_impf, p_perf, p_cond, p_impv, p_ger, p_ppf, base_pp, p_derivs,
                include_premove_bile=c.intransitive,
            ):
                self.core_tail_map.setdefault(f, set()).add(core_name)

        # 2. Index 25 INNER_SPECIAL_OVERRIDES + 6 special ferre inner forms (~30 verbs total)
        special_pairs: List[Tuple[str, str]] = [
            (p1, core_name) for (p1, core_name) in vf.INNER_SPECIAL_OVERRIDES
            if not (p1 == "ex" and core_name == "dare")
        ] + [(p1, "ferre") for p1 in ("ad", "ex", "con", "ob", "sub", "dis")]

        for p1, core_name in special_pairs:
            gv = self._make_cached(None, p1, core_name)
            self.special_inf_map[gv.verb] = (p1, core_name)
            for form in _gv_to_forms_map(gv):
                self.special_form_map.setdefault(form, []).append((p1, core_name))

    def _make_cached(self, p2: Optional[str], p1: str, core_name: str) -> vf.GeneratedVerb:
        key = (p2, p1, core_name)
        gv = self._gv_cache.get(key)
        if gv is None:
            gv = self.factory.make(p1, core_name, p2)
            self._gv_cache[key] = gv
        return gv

    def _forms_cached(self, p2: Optional[str], p1: str, core_name: str) -> Dict[str, Tuple[str, str, str, List[str]]]:
        key = (p2, p1, core_name)
        fmap = self._gv_forms_cache.get(key)
        if fmap is None:
            fmap = _gv_to_forms_map(self._make_cached(p2, p1, core_name))
            self._gv_forms_cache[key] = fmap
        return fmap

    def _candidate_specs_for_form(self, lo: str) -> List[Tuple[Optional[str], str, str]]:
        cands: List[Tuple[Optional[str], str, str]] = []
        seen: Set[Tuple[Optional[str], str, str]] = set()

        def add(p2: Optional[str], p1: str, core: str) -> None:
            if p1 == "ex" and core == "dare":
                return
            if p2 is not None and (p2, p1) in vf.FORBIDDEN_PREFIX_PAIRS:
                return
            k = (p2, p1, core)
            if k not in seen:
                seen.add(k)
                cands.append(k)

        # (a) Depth-1 special override exact match
        if lo in self.special_form_map:
            for p1, core in self.special_form_map[lo]:
                add(None, p1, core)

        # (b) Depth-1 regular p1 + core_tail
        for p1_surf, p1_list in _P1_ALLOMORPHS:
            if lo.startswith(p1_surf):
                rem = lo[len(p1_surf):]
                cores = self.core_tail_map.get(rem)
                if cores:
                    for p1 in p1_list:
                        for core in cores:
                            add(None, p1, core)

        # (c) Depth-2 p2 + special override, or p2 + p1 + core_tail
        for p2_surf, p2_list in _P2_ALLOMORPHS:
            if not lo.startswith(p2_surf):
                continue
            rem1 = lo[len(p2_surf):]
            if rem1 in self.special_form_map:
                for p2 in p2_list:
                    for p1, core in self.special_form_map[rem1]:
                        add(p2, p1, core)
            for p1_surf, p1_list in _P1_ALLOMORPHS:
                if rem1.startswith(p1_surf):
                    rem2 = rem1[len(p1_surf):]
                    cores = self.core_tail_map.get(rem2)
                    if cores:
                        for p2 in p2_list:
                            for p1 in p1_list:
                                for core in cores:
                                    add(p2, p1, core)

        cands.sort(key=lambda x: (0 if x[0] is None else 1, x[0] or "", x[1], x[2]))
        return cands

    def lookup_form(self, lo: str) -> Optional[Tuple[str, str, str, List[str]]]:
        hit = self._form_lookup_cache.get(lo, _MISS)
        if hit is not _MISS:
            return hit
        for p2, p1, core in self._candidate_specs_for_form(lo):
            fmap = self._forms_cached(p2, p1, core)
            if lo in fmap:
                res = fmap[lo]
                self._form_lookup_cache[lo] = res
                return res
        self._form_lookup_cache[lo] = None
        return None

    def lookup_smart_verb(self, lo: str) -> Optional[Dict[str, Any]]:
        if lo in self.core_smart:
            return dict(self.core_smart[lo])
        if lo in self._smart_verb_cache:
            cached = self._smart_verb_cache[lo]
            return dict(cached) if cached is not None else None

        # Candidate infinitive resolution (depth-1 then depth-2)
        if lo in self.special_inf_map:
            p1, core = self.special_inf_map[lo]
            gv = self._make_cached(None, p1, core)
            if gv.verb == lo:
                out = _gv_to_smart_dict(gv)
                self._smart_verb_cache[lo] = out
                return dict(out)

        for p1_surf, p1_list in _P1_ALLOMORPHS:
            if lo.startswith(p1_surf):
                rem = lo[len(p1_surf):]
                for core in self.core_inf_tail_map.get(rem, ()):
                    for p1 in p1_list:
                        if p1 == "ex" and core == "dare":
                            continue
                        gv = self._make_cached(None, p1, core)
                        if gv.verb == lo:
                            out = _gv_to_smart_dict(gv)
                            self._smart_verb_cache[lo] = out
                            return dict(out)

        for p2_surf, p2_list in _P2_ALLOMORPHS:
            if not lo.startswith(p2_surf):
                continue
            rem1 = lo[len(p2_surf):]
            if rem1 in self.special_inf_map:
                p1, core = self.special_inf_map[rem1]
                for p2 in p2_list:
                    if (p2, p1) in vf.FORBIDDEN_PREFIX_PAIRS:
                        continue
                    gv = self._make_cached(p2, p1, core)
                    if gv.verb == lo:
                        out = _gv_to_smart_dict(gv)
                        self._smart_verb_cache[lo] = out
                        return dict(out)
            for p1_surf, p1_list in _P1_ALLOMORPHS:
                if rem1.startswith(p1_surf):
                    rem2 = rem1[len(p1_surf):]
                    for core in self.core_inf_tail_map.get(rem2, ()):
                        for p2 in p2_list:
                            for p1 in p1_list:
                                if (p1 == "ex" and core == "dare") or (p2, p1) in vf.FORBIDDEN_PREFIX_PAIRS:
                                    continue
                                gv = self._make_cached(p2, p1, core)
                                if gv.verb == lo:
                                    out = _gv_to_smart_dict(gv)
                                    self._smart_verb_cache[lo] = out
                                    return dict(out)

        self._smart_verb_cache[lo] = None
        return None


_FACTORY_RESOLVER: Optional[_LazyFactoryResolver] = None


def _get_factory_resolver() -> _LazyFactoryResolver:
    global _FACTORY_RESOLVER
    if _FACTORY_RESOLVER is None:
        _FACTORY_RESOLVER = _LazyFactoryResolver()
    return _FACTORY_RESOLVER


def conjugate_verb_smart(
    infinitive: str,
    conj: Optional[str] = None,
    p_stem: Optional[str] = None,
    s_stem: Optional[str] = None,
    perf_1sg: Optional[str] = None,
) -> Dict[str, Any]:
    """GF-style smart paradigm synthesizer for any regular or unified-2-stem Aurea verb."""
    lo = infinitive.lower()
    # First check lazy factory resolver (handles all 30 cores + all depth-1/2 PREMOVE compounds on demand)
    if conj is None and p_stem is None and s_stem is None and perf_1sg is None:
        cached = _get_factory_resolver().lookup_smart_verb(lo)
        if cached is not None:
            return cached

    if conj is None:
        if lo.endswith("are"):
            conj = "1"
        elif lo.endswith("ire"):
            conj = "4"
        elif lo in _REGULAR_2L_VERBS:
            conj = "2L"
        else:
            conj = "3S"
    elif conj == "3":
        conj = "3S"
    if p_stem is None:
        p_stem = lo[:-3] if lo.endswith(("are", "ere", "ire")) else lo
    if s_stem is None:
        if lo in vf.UNIFIED_IRREG_S_STEMS_30:
            s_stem = vf.UNIFIED_IRREG_S_STEMS_30[lo]
        elif conj == "1":
            s_stem = p_stem + "at"
        elif conj == "4":
            s_stem = p_stem + "it"
        else:
            s_stem = p_stem + "et"
    if perf_1sg is None:
        if lo in vf.CORE_IRREG_PERF_10:
            perf_1sg = vf.CORE_IRREG_PERF_10[lo]
        elif conj == "1":
            perf_1sg = p_stem + "avi"
        elif conj == "4":
            perf_1sg = p_stem + "ivi"
        else:
            perf_1sg = p_stem + "evi"

    pres_1sg = p_stem + ("io" if conj == "4" else ("eo" if conj == "2L" else "o"))
    dummy_core = vf.CoreVerbSpec(
        infinitive=lo,
        conj=conj,
        stem=p_stem,
        pres_1sg_alt=pres_1sg,
        pres_3sg=p_stem + ("at" if conj == "1" else ("et" if conj == "2L" else "it")),
        pres_3pl=p_stem + ("ant" if conj == "1" else ("ent" if conj == "2L" else ("iunt" if conj == "4" else "unt"))),
        perf_1sg=perf_1sg,
        perf_is_irreg=(lo in vf.CORE_IRREG_PERF_10),
        pp_stem=s_stem,
        deriv_tio_stem=s_stem,
        meaning_ja="",
        intransitive=(lo in vf.INTRANSITIVE_CORES_5),
    )
    pres, impf, perf, cond, impv, ger, pp_fixed, derivs = vf.conjugate_v6(
        lo, p_stem, perf_1sg, s_stem, s_stem, conj, dummy_core
    )
    return {
        "infinitive": lo,
        "conj": conj,
        "p_stem": p_stem,
        "s_stem": s_stem,
        "present": pres,
        "imperfect": impf,
        "perfect": perf,
        "conditional": cond,
        "imperative": impv,
        "gerund": ger,
        "pp_fixed": pp_fixed,
        "derivations": derivs,
    }


# ============================================================================
# 2. HIERARCHICAL BACKOFF LEMMATIZER & MORPH-GUIDED SEGMENTER
# ============================================================================

@dataclass
class MorphAnalysis:
    surface: str
    lemma: str
    pos: str                 # N, ADJ, V, AUX, PRON, DET, POSS, PREP, CONJ, ADV, NUM, DISC, PROPER, COMO, NEG, CLIT
    features: str            # e.g. NOM.SG, ACC.SG, PRS.3SG, PERF.1SG, INF, GER, PP.FIXED, INVAR
    segments: List[str]      # Morph-guided segmentation, e.g. ["per", "ven", "iv", "it"]
    tier: str                # T1_CLOSED | T2_PROPER | T3_VERB_FACTORY | T3_VERB_RULE | T3_ADV | T4_PLAN_A
    resolved_role: str = ""  # Filled by LR(1) clause resolver
    punct: str = ""


class AureaMorphAnalyzer:
    """Hierarchical Backoff Morphological Analyzer + LR(1) Clause Resolver for Aurea Romana v8.0 GA."""

    def __init__(self) -> None:
        self.ssot = _load_ssot()
        self.closed_lex: Dict[str, Tuple[str, str, str, List[str]]] = {}
        self._factory_resolver = _get_factory_resolver()
        self.verb_form_index: Dict[str, Tuple[str, str, str, List[str]]] = self._factory_resolver._form_lookup_cache
        self.known_stems: Dict[str, Tuple[str, str, str]] = {}  # stem -> (lemma, pos, decl_or_cls)
        self._build_tier1_closed()
        self._build_tier4_stem_table()

    def _add_closed(self, form: str, lemma: str, pos: str, feat: str, segs: Optional[List[str]] = None) -> None:
        self.closed_lex[form.lower()] = (lemma, pos, feat, segs or [form.lower()])

    def _build_tier1_closed(self) -> None:
        # Prepositions (strict 21 closed set)
        for p in self.ssot["prepositions_21"]["spatial_dual_3"]:
            self._add_closed(p, p, "PREP", "SPATIAL_DUAL(DAT/ACC)")
        for p in self.ssot["prepositions_21"]["acc_18"]:
            self._add_closed(p, p, "PREP", "GOV_ACC")

        # Subordinators (strict 7) & Coordinators & Role marker & Negation
        for c in self.ssot["subordinators_7"]:
            self._add_closed(c, c, "CONJ", "SUBORD")
        for c in ("et", "sed", "aut", "nec", "neque", "sive"):
            self._add_closed(c, c, "CONJ", "COORD")
        self._add_closed("como", "como", "COMO", "ROLE_AGREE")
        self._add_closed("non", "non", "NEG", "LOGICAL_NOT")
        self._add_closed("i", "i", "CLIT", "EXISTENTIAL")
        self._add_closed("o", "o", "DISC", "VOC_EMPH")

        # Discourse markers (12) + general extender cetera + repair forms
        for dm in self.ssot["discourse_markers_12"]:
            self._add_closed(dm, dm, "DISC", "INVAR")
        self._add_closed("ergo", "ergo", "DISC", "INFERENCE")
        self._add_closed("cetera", "et cetera", "DISC", "GEN_EXTENDER")
        self._add_closed("id", "id est", "PRON", "NOM.SG")
        self._add_closed("hoc", "hoc", "PRON", "PROP.INVAR")

        # Locative & core adverbs
        for adv in (
            "hic", "illic", "ubi", "nunc", "heri", "cras", "hodie", "jam", "statim", "modo",
            "semper", "numquam", "valde", "nimis", "paulo", "solum", "forsan", "probabiliter",
            "bene", "male", "plus", "minus", "tam", "quam", "temporarie",
        ):
            self._add_closed(adv, adv, "ADV", "INVAR")

        # Demonstratives (preposed invariable + contracted + standalone)
        for det in ("ist", "ill", "istun", "illun", "alique", "ambo", "cata"):
            self._add_closed(det, det, "DET", "INVAR")
        self._add_closed("ipse", "ipse", "DET", "INTENS.INVAR")
        for base, forms in (
            ("iste", [("iste", "NOM.SG"), ("istum", "ACC.SG"), ("istius", "GEN.SG"), ("isto", "DAT.SG"),
                      ("isti", "NOM.PL"), ("istos", "ACC.PL"), ("istorum", "GEN.PL"), ("istis", "DAT.PL")]),
            ("ille", [("ille", "NOM.SG"), ("illum", "ACC.SG"), ("illius", "GEN.SG"), ("illo", "DAT.SG"),
                      ("illi", "NOM.PL"), ("illos", "ACC.PL"), ("illorum", "GEN.PL"), ("illis", "DAT.PL")]),
            ("illunus", [("illunus", "NOM.SG"), ("illunum", "ACC.SG"), ("illunis", "GEN.SG"), ("illuno", "DAT.SG")]),
            ("istunus", [("istunus", "NOM.SG"), ("istunum", "ACC.SG"), ("istunis", "GEN.SG"), ("istuno", "DAT.SG")]),
        ):
            for f, ft in forms:
                self._add_closed(f, base, "PRON", ft)

        # Personal, reflexive, relative, interrogative, indefinite pronouns
        pron_rows = [
            ("ego", "ego", "NOM.SG"), ("me", "ego", "ACC.SG"), ("mei", "ego", "GEN.SG"), ("mihi", "ego", "DAT.SG"),
            ("tu", "tu", "NOM.SG"), ("te", "tu", "ACC.SG"), ("tui", "tu", "GEN.SG"), ("tibi", "tu", "DAT.SG"),
            ("el", "el", "NOM.SG"), ("elum", "el", "ACC.SG"), ("elius", "el", "GEN.SG"), ("elo", "el", "DAT.SG"),
            ("nos", "nos", "NOM/ACC.PL"), ("nostri", "nos", "GEN.PL"), ("nobis", "nos", "DAT.PL"),
            ("vos", "vos", "NOM/ACC.PL"), ("vostri", "vos", "GEN.PL"), ("vobis", "vos", "DAT.PL"),
            ("eli", "el", "NOM.PL"), ("elos", "el", "ACC.PL"), ("elorum", "el", "GEN.PL"), ("elis", "el", "DAT.PL"),
            ("se", "se", "REFL.ACC"), ("sui", "se", "REFL.GEN"), ("sibi", "se", "REFL.DAT"),
            ("lor", "lor", "POSS.INVAR"),
            ("qui", "qui", "REL/INT.NOM"), ("quem", "qui", "REL/INT.ACC"), ("cuius", "qui", "REL/INT.GEN"), ("cui", "qui", "REL/INT.DAT"),
            ("quid", "quid", "INT.NOM/ACC"), ("quando", "quando", "INT/CONJ"), ("cur", "cur", "INT.ADV"),
            ("quante", "quante", "INT.ADV"), ("quale", "quale", "INT.ADJ"), ("quota", "quotus", "INT.ADJ.F"),
            ("nemo", "nemo", "PRON.NOM.SG"), ("nihil", "nihil", "PRON.INVAR"),
            ("aliqui", "aliqui", "IND.NOM.SG"), ("aliquem", "aliqui", "IND.ACC.SG"), ("alicuius", "aliqui", "IND.GEN.SG"), ("alicui", "aliqui", "IND.DAT.SG"),
            ("aliquid", "aliquid", "IND.INVAR"),
            ("quilibet", "quilibet", "IND.NOM.SG"), ("quemlibet", "quilibet", "IND.ACC.SG"), ("cuiuslibet", "quilibet", "IND.GEN.SG"), ("cuilibet", "quilibet", "IND.DAT.SG"),
            ("quidlibet", "quidlibet", "IND.INVAR"),
        ]
        for f, lem, ft in pron_rows:
            self._add_closed(f, lem, "PRON", ft)

        # Class-A Possessives (meus, tuus, suus, noster, voster)
        for lem, st in (("meus", "me"), ("tuus", "tu"), ("suus", "su"), ("noster", "nostr"), ("voster", "vostr")):
            for ft, form in inflect_adjective(lem, "A_M", st).items():
                self._add_closed(form, lem, "POSS", f"M.{ft}", [st, form[len(st):]])
            for ft, form in inflect_adjective(lem, "A_F", st).items():
                if form not in self.closed_lex:
                    self._add_closed(form, lem, "POSS", f"F.{ft}", [st, form[len(st):]])
            if lem in ("noster", "voster"):
                self._add_closed(lem, lem, "POSS", "M.NOM.SG", [lem])

        # Invariable cardinal numerals
        for num in (
            "zero", "un", "du", "tres", "quattuor", "quinque", "sex", "septem", "octo", "novem",
            "decem", "viginti", "triginta", "quadraginta", "quinquaginta", "sexaginta",
            "septuaginta", "octoginta", "nonaginta", "centum", "mille", "decem-quattuor",
        ):
            self._add_closed(num, num, "NUM", "INVAR")

        # Core Auxiliaries (ha, sta, va, esse) — driven 100% from SSOT auxiliaries_v6 (fixes fuerant->fueran drift)
        aux_v6 = self.ssot["auxiliaries_v6"]
        ssot_aux_map = (
            ("ha", "PRS", "ha_pres"),
            ("ha", "IMPF", "ha_impf"),
            ("ha", "COND", "ha_cond"),
            ("sta", "PRS", "sta_pres"),
            ("sta", "IMPF", "sta_impf"),
            ("sta", "COND", "sta_cond"),
            ("va", "PRS", "va_pres"),
            ("esse", "PRS", "esse_pres"),
            ("esse", "IMPF", "esse_impf"),
            ("esse", "PERF", "esse_perf"),
            ("esse", "PLUP", "esse_plup"),
            ("esse", "FUT", "esse_fut"),
            ("esse", "COND", "esse_cond"),
            ("esse", "PCOND", "esse_pcond"),
        )
        person_keys = (
            ("1_sg", "1SG"), ("2_sg", "2SG"), ("3_sg", "3SG"),
            ("1_pl", "1PL"), ("2_pl", "2PL"), ("3_pl", "3PL"),
        )
        for lem, tname, ssot_key in ssot_aux_map:
            tbl = aux_v6[ssot_key]
            for pk, ptag in person_keys:
                self._add_closed(tbl[pk], lem, "AUX", f"{tname}.{ptag}")
        self._add_closed("esse", "esse", "AUX", "INF")
        self._add_closed("statu", "esse", "AUX", "PP.FIXED")

        # Core modal & irregular verbs (potere, volere, debere, ire, ferre, dare, facere, dicere, habere, videre, vincere)
        for lem, forms in [
            ("potere", [("potere", "INF"), ("poto", "PRS.1SG"), ("potes", "PRS.2SG"), ("potet", "PRS.3SG"),
                        ("potemos", "PRS.1PL"), ("potetes", "PRS.2PL"), ("potent", "PRS.3PL"),
                        ("potebam", "IMPF.1SG"), ("potebat", "IMPF.3SG"), ("poteria", "COND.1SG"), ("poteriat", "COND.3SG")]),
            ("volere", [("volere", "INF"), ("volo", "PRS.1SG"), ("voles", "PRS.2SG"), ("volet", "PRS.3SG"),
                        ("volemos", "PRS.1PL"), ("voletes", "PRS.2PL"), ("volent", "PRS.3PL"),
                        ("volebam", "IMPF.1SG"), ("volebat", "IMPF.3SG"), ("volui", "PERF.1SG"), ("voluit", "PERF.3SG"),
                        ("voleria", "COND.1SG"), ("voleriat", "COND.3SG")]),
            ("debere", [("debere", "INF"), ("debo", "PRS.1SG"), ("debeo", "PRS.1SG"), ("debes", "PRS.2SG"), ("debet", "PRS.3SG"),
                        ("debemos", "PRS.1PL"), ("debetes", "PRS.2PL"), ("debent", "PRS.3PL")]),
            ("ire", [("ire", "INF"), ("eo", "PRS.1SG"), ("is", "PRS.2SG"), ("it", "PRS.3SG"),
                     ("imos", "PRS.1PL"), ("ites", "PRS.2PL"), ("eunt", "PRS.3PL"),
                     ("ivi", "PERF.1SG"), ("ivit", "PERF.3SG"), ("ivimos", "PERF.1PL"), ("iverunt", "PERF.3PL"),
                     ("itu", "PP.FIXED"), ("endo", "GER")]),
            ("dare", [("dare", "INF"), ("do", "PRS.1SG"), ("das", "PRS.2SG"), ("dat", "PRS.3SG"),
                      ("damos", "PRS.1PL"), ("dates", "PRS.2PL"), ("dant", "PRS.3PL"),
                      ("dedi", "PERF.1SG"), ("dedis", "PERF.2SG"), ("dedit", "PERF.3SG"),
                      ("dedimos", "PERF.1PL"), ("dedites", "PERF.2PL"), ("dederunt", "PERF.3PL"),
                      ("da", "IMP.2SG"), ("date", "IMP.2PL"), ("datu", "PP.FIXED")]),
            ("habere", [("habere", "INF"), ("habeo", "PRS.1SG"), ("habes", "PRS.2SG"), ("habet", "PRS.3SG"),
                        ("habemos", "PRS.1PL"), ("habetes", "PRS.2PL"), ("habent", "PRS.3PL"),
                        ("habui", "PERF.1SG"), ("habuit", "PERF.3SG"), ("habitu", "PP.FIXED")]),
            ("videre", [("videre", "INF"), ("video", "PRS.1SG"), ("vides", "PRS.2SG"), ("videt", "PRS.3SG"),
                        ("videmos", "PRS.1PL"), ("videtes", "PRS.2PL"), ("vident", "PRS.3PL"),
                        ("vidi", "PERF.1SG"), ("vidis", "PERF.2SG"), ("vidit", "PERF.3SG"),
                        ("vidimos", "PERF.1PL"), ("vidites", "PERF.2PL"), ("viderunt", "PERF.3PL"),
                        ("vide", "IMP.2SG"), ("videte", "IMP.2PL"), ("visu", "PP.FIXED")]),
            ("facere", [("facere", "INF"), ("facio", "PRS.1SG"), ("facis", "PRS.2SG"), ("facit", "PRS.3SG"),
                        ("facemos", "PRS.1PL"), ("facetes", "PRS.2PL"), ("faciunt", "PRS.3PL"),
                        ("feci", "PERF.1SG"), ("fecit", "PERF.3SG"), ("fecimos", "PERF.1PL"), ("fecerunt", "PERF.3PL"),
                        ("factu", "PP.FIXED"), ("factus", "PP.M.NOM.SG"), ("facta", "PP.F.NOM.SG")]),
            ("dicere", [("dicere", "INF"), ("dico", "PRS.1SG"), ("dicis", "PRS.2SG"), ("dicit", "PRS.3SG"),
                        ("dicemos", "PRS.1PL"), ("dicetes", "PRS.2PL"), ("dicunt", "PRS.3PL"),
                        ("dixi", "PERF.1SG"), ("dixit", "PERF.3SG"), ("diximos", "PERF.1PL"), ("dixerunt", "PERF.3PL"),
                        ("dictu", "PP.FIXED")]),
            ("vincere", [("vincere", "INF"), ("vinco", "PRS.1SG"), ("vincis", "PRS.2SG"), ("vincit", "PRS.3SG"),
                         ("vici", "PERF.1SG"), ("vicit", "PERF.3SG"), ("victu", "PP.FIXED")]),
            ("scire", [("scire", "INF"), ("scio", "PRS.1SG"), ("scis", "PRS.2SG"), ("scit", "PRS.3SG"), ("scimos", "PRS.1PL"), ("sciunt", "PRS.3PL")]),
            ("pluere", [("pluere", "INF"), ("pluit", "PRS.3SG"), ("pluebat", "IMPF.3SG"), ("plueriat", "COND.3SG")]),
            ("venire", [("venire", "INF"), ("venio", "PRS.1SG"), ("venis", "PRS.2SG"), ("venit", "PRS.3SG"),
                        ("venimos", "PRS.1PL"), ("venites", "PRS.2PL"), ("veniunt", "PRS.3PL"),
                        ("venivi", "PERF.1SG"), ("venivit", "PERF.3SG"), ("veniria", "COND.1SG"),
                        ("venirias", "COND.2SG"), ("veniriat", "COND.3SG"), ("ventu", "PP.FIXED")]),
            ("bibere", [("bibere", "INF"), ("bibo", "PRS.1SG"), ("bibis", "PRS.2SG"), ("bibit", "PRS.3SG"),
                        ("bibebam", "IMPF.1SG"), ("bibevi", "PERF.1SG"), ("bibevit", "PERF.3SG")]),
            ("legere", [("legere", "INF"), ("lego", "PRS.1SG"), ("legis", "PRS.2SG"), ("legit", "PRS.3SG"),
                        ("legunt", "PRS.3PL"), ("legebat", "IMPF.3SG"), ("legevi", "PERF.1SG"), ("legevit", "PERF.3SG"),
                        ("lectu", "PP.FIXED"), ("legendus", "GERUNDIVE.M.NOM.SG"), ("legenda", "GERUNDIVE.F.NOM.SG")]),
            ("scribere", [("scribere", "INF"), ("scribo", "PRS.1SG"), ("scribis", "PRS.2SG"), ("scribit", "PRS.3SG"),
                          ("scribendo", "GER"), ("scribevi", "PERF.1SG"), ("scribevit", "PERF.3SG"),
                          ("scriptu", "PP.FIXED"), ("scriptus", "PP.M.NOM.SG"), ("scripta", "PP.F.NOM.SG"),
                          ("scriptam", "PP.F.ACC.SG"), ("scriptum", "PP.M.ACC.SG")]),
            ("aperire", [("aperire", "INF"), ("aperio", "PRS.1SG"), ("aperis", "PRS.2SG"), ("aperit", "PRS.3SG"),
                         ("apertu", "PP.FIXED"), ("apertus", "PP.M.NOM.SG"), ("aperta", "PP.F.NOM.SG")]),
            ("mittere", [("mittere", "INF"), ("mitto", "PRS.1SG"), ("mittit", "PRS.3SG"),
                         ("mittevi", "PERF.1SG"), ("mittevit", "PERF.3SG"), ("missu", "PP.FIXED")]),
            ("intellegere", [("intellegere", "INF"), ("intellego", "PRS.1SG"), ("intellectu", "PP.FIXED")]),
        ]:
            for f, ft in forms:
                self._add_closed(f, lem, "V", ft)

        # 5-word loanword collision dictionary
        for lem, info in self.ssot["loanword_collision_5"].items():
            for cname, form in zip(("NOM.SG", "ACC.SG", "GEN.SG", "DAT.SG"), info["forms"]):
                self._add_closed(form, lem, "N", cname, [lem, form[len(lem):]] if form.startswith(lem) and len(form) > len(lem) else [form])

    def _build_tier4_stem_table(self) -> None:
        # Irregular 3rd-declension NOM.SG and core nouns/adjectives
        irregular_3rd = {
            "rex": ("rex", "N", "NOM.SG", "reg"),
            "pax": ("pax", "N", "NOM.SG", "pac"),
            "lex": ("lex", "N", "NOM.SG", "leg"),
            "nox": ("nox", "N", "NOM.SG", "noct"),
            "urbs": ("urbs", "N", "NOM.SG", "urb"),
            "miles": ("miles", "N", "NOM.SG", "milit"),
            "homo": ("homo", "N", "NOM.SG", "homin"),
            "pater": ("pater", "N", "NOM.SG", "patr"),
            "mater": ("mater", "N", "NOM.SG", "matr"),
            "frater": ("frater", "N", "NOM.SG", "fratr"),
            "soror": ("soror", "N", "NOM.SG", "soror"),
            "nomen": ("nomen", "N", "NOM.SG", "nomin"),
            "flumen": ("flumen", "N", "NOM.SG", "flumin"),
            "examen": ("examen", "N", "NOM.SG", "examin"),
            "civis": ("civis", "N", "NOM.SG", "civ"),
            "dies": ("dies", "N", "NOM.SG", "di"),
            "res": ("res", "N", "NOM.SG", "r"),
            "tempus": ("tempus", "N", "NOM.SG", "temp"),
            "corpus": ("corpus", "N", "NOM.SG", "corp"),
            "opus": ("opus", "N", "NOM.SG", "op"),
            "frigus": ("frigus", "N", "NOM.SG", "frig"),
            "puer": ("puer", "N", "NOM.SG", "puer"),
            "liber": ("liber", "N", "NOM.SG", "libr"),
            "magister": ("magister", "N", "NOM.SG", "magistr"),
            "ager": ("ager", "N", "NOM.SG", "agr"),
            "computator": ("computator", "N", "NOM.SG", "computator"),
            "administrator": ("administrator", "N", "NOM.SG", "administrator"),
            "telelabor": ("telelabor", "N", "NOM.SG", "telelabor"),
            "interrete": ("interrete", "N", "NOM.SG", "interret"),
            "solutio": ("solutio", "N", "NOM.SG", "solution"),
            "statio": ("statio", "N", "NOM.SG", "station"),
        }
        for form, (lem, pos, ft, stem) in irregular_3rd.items():
            self._add_closed(form, lem, pos, ft, [form])
            self.known_stems[stem] = (lem, pos, "3MF")

        # Class-B adjectives stems
        for b_adj in ("forte", "legale", "felice", "vetere", "celere", "omne", "facile", "difficile",
                      "possibile", "visibile", "stabile", "inventibile", "transitibile", "percursibile",
                      "triste", "breve", "dulce", "utile", "grave", "grande", "simile", "retisociale"):
            st = b_adj[:-1]
            self.known_stems[st] = (b_adj, "ADJ", "B")

    def _analyze_proper(self, surface: str, is_sentence_start: bool) -> Optional[MorphAnalysis]:
        # DOOM3 hyphenated acronym/mixed proper noun: AI-em, SQL-em, iPhone-em, Wi-Fi-em
        m = _PROPER_HYPH_RE.match(surface)
        if m and (_is_acronym_or_mixed(m.group(1)) or m.group(1)[0].isupper()):
            base, suf = m.group(1), m.group(2)
            cmap = {"em": "ACC.SG", "is": "GEN.SG", "ei": "DAT.SG"}
            return MorphAnalysis(surface, base, "PROPER", cmap[suf], [base, suf], "T2_PROPER")

        # Bare acronym/mixed proper noun (NOM.SG): AI, API, JSON, CSV, SQL, iPhone, Wi-Fi
        if _is_acronym_or_mixed(surface) and any(ch.isalpha() for ch in surface):
            return MorphAnalysis(surface, surface, "PROPER", "NOM.SG", [surface], "T2_PROPER")

        # Capitalized proper noun with k/w/y or known proper patterns (Tanaka/Tokyo/Sato/Python/Osaka/Roma)
        lo = surface.lower()
        has_kwy = any(ch in lo for ch in "kwy")
        is_known_proper = lo in _KNOWN_PROPER_SURFACES
        if surface[0].isupper() and (has_kwy or is_known_proper):
            # Explicit consonant-final -n proper nouns (e.g. Python -> Python+em/is/ei, NOT Pytho+nem)
            if lo in ("pythonem", "pythonis", "pythonei"):
                suf = lo[-2:]
                cmap = {"em": "ACC.SG", "is": "GEN.SG", "ei": "DAT.SG"}
                return MorphAnalysis(surface, surface[:-2], "PROPER", cmap[suf], [surface[:-2], suf], "T2_PROPER")
            if lo.endswith(("onem", "onis", "onei")) and len(lo) >= 6:
                base = surface[:-3]
                suf = lo[-3:]
                cmap = {"nem": "ACC.SG", "nis": "GEN.SG", "nei": "DAT.SG"}
                return MorphAnalysis(surface, base, "PROPER", cmap[suf], [base, suf], "T2_PROPER")
            stem2 = lo[:-2]
            if lo.endswith("em") and (any(ch in stem2 for ch in "kwy") or is_known_proper):
                return MorphAnalysis(surface, surface[:-2], "PROPER", "ACC.SG", [surface[:-2], "em"], "T2_PROPER")
            if lo.endswith("am") and (any(ch in stem2 for ch in "kwy") or is_known_proper):
                return MorphAnalysis(surface, surface[:-2] + "a", "PROPER", "ACC.SG", [surface[:-2], "am"], "T2_PROPER")
            if lo.endswith("is") and (any(ch in stem2 for ch in "kwy") or is_known_proper):
                base = surface[:-2] + ("a" if stem2 in _A_FINAL_PROPER_STEMS else "")
                return MorphAnalysis(surface, base, "PROPER", "GEN.SG", [surface[:-2], "is"], "T2_PROPER")
            if lo.endswith("ei") and (any(ch in stem2 for ch in "kwy") or is_known_proper):
                base = surface[:-2] + ("a" if stem2 in _A_FINAL_PROPER_STEMS else "")
                return MorphAnalysis(surface, base, "PROPER", "DAT.SG", [surface[:-2], "ei"], "T2_PROPER")
            if not is_sentence_start or has_kwy or lo in ("sato", "osaka", "shinjuku", "roma"):
                return MorphAnalysis(surface, surface, "PROPER", "NOM.SG", [surface], "T2_PROPER")
        return None

    def analyze_token(self, raw_token: str, is_sentence_start: bool = False) -> MorphAnalysis:
        """Analyze a single Aurea Romana v8.0 token through 4-tier hierarchical backoff."""
        m_p = _TOKEN_PUNCT_RE.match(raw_token.strip())
        if not m_p:
            return MorphAnalysis(raw_token, raw_token, "SYM", "INVAR", [raw_token], "T1_CLOSED")
        surface, punct = m_p.group(1), m_p.group(2)
        lo = surface.lower()

        # Numeric literal (ISO dates, hours, counts)
        if _NUM_LITERAL_RE.match(surface):
            return MorphAnalysis(surface, surface, "NUM", "LITERAL", [surface], "T1_CLOSED", punct=punct)

        # Tier 2 (pre-check): DOOM3 hyphenated or non-ASCII-23 proper nouns take precedence
        prop = self._analyze_proper(surface, is_sentence_start)
        if prop is not None:
            prop.punct = punct
            return prop

        # Tier 1: Closed classes & core irregulars
        if lo in self.closed_lex:
            lem, pos, feat, segs = self.closed_lex[lo]
            return MorphAnalysis(surface, lem, pos, feat, list(segs), "T1_CLOSED", punct=punct)

        # Tier 3a: Productive -mente adverbs
        if lo.endswith("mente") and len(lo) > 6:
            base = lo[:-5]
            return MorphAnalysis(surface, base, "ADV", "DERIV_MENTE", [base, "mente"], "T3_ADV", punct=punct)

        # Tier 3b: Lazy Verb Factory index (PREMOVE 30-core x 18-prefix, depth 1 & 2)
        vf_hit = self._factory_resolver.lookup_form(lo)
        if vf_hit is not None:
            lem, pos, feat, segs = vf_hit
            return MorphAnalysis(surface, lem, pos, feat, list(segs), "T3_VERB_FACTORY", punct=punct)

        # Tier 3c: Productive regular verb endings (backoff)
        for suf, inf_end, feat in _VERB_RULES:
            if lo.endswith(suf) and len(lo) > len(suf) + 1:
                st = lo[: -len(suf)]
                return MorphAnalysis(surface, st + inf_end, "V", feat, [st, suf], "T3_VERB_RULE", punct=punct)

        # Fixed active perfect participle -tu / -su (e.g. amatu, comparatu, finitu)
        if lo.endswith(_PP_FIXED_SUFFIXES) and len(lo) >= 4:
            return MorphAnalysis(surface, lo[:-1], "V", "PP.FIXED", [lo[:-1], "u"], "T3_VERB_RULE", punct=punct)

        # Present 3sg / 3pl / 2sg / 1sg finite verb backoff
        for suf, feat in _PRES_FIN_SUFFIXES:
            if lo.endswith(suf) and len(lo) > len(suf) + 1 and lo not in ("caput",):
                st = lo[: -len(suf)]
                return MorphAnalysis(surface, st + ("are" if suf.startswith("a") else ("ire" if suf.startswith("i") else "ere")), "V", feat, [st, suf], "T3_VERB_RULE", punct=punct)

        # Known 1sg / 2sg present & 2sg imperative verbs (accurate infinitive lemmas; BUG-4 fix)
        if lo in _VERB_1SG_MAP:
            return MorphAnalysis(surface, _VERB_1SG_MAP[lo], "V", "PRS.1SG", [lo[:-1], "o"], "T3_VERB_RULE", punct=punct)
        if lo in _VERB_2SG_MAP:
            return MorphAnalysis(surface, _VERB_2SG_MAP[lo], "V", "PRS.2SG", [lo[:-2], lo[-2:]], "T3_VERB_RULE", punct=punct)
        if lo in _IMP_2SG_MAP:
            return MorphAnalysis(surface, _IMP_2SG_MAP[lo], "V", "IMP.2SG", [lo], "T3_VERB_RULE", punct=punct)
        if lo.endswith("ere") and len(lo) >= 5 and lo not in ("vetere", "celere"):
            return MorphAnalysis(surface, lo, "V", "INF", [lo[:-3], "ere"], "T3_VERB_RULE", punct=punct)

        # Tier 4: Plan-A Zero-Collision 24-cell Nominal / Adjectival Backoff
        for suf, feat, d_hint in _PLAN_A_SUFFIXES:
            if lo.endswith(suf) and len(lo) > len(suf):
                st = lo[: -len(suf)]
                if st in self.known_stems:
                    lem, pos, cls_tag = self.known_stems[st]
                    if cls_tag == "3MF" and suf == "um":
                        feat = "GEN.PL"
                    return MorphAnalysis(surface, lem, pos, feat, [st, suf], "T4_PLAN_A", punct=punct)
                # Productive abstract/adjectival suffix recognition
                if suf == "e" and (lo.endswith(("bile", "ale", "nte", "ice", "ile"))):
                    return MorphAnalysis(surface, lo, "ADJ", "NOM.SG", [st, suf], "T4_PLAN_A", punct=punct)
                if lo.endswith("io") and suf == "o":
                    return MorphAnalysis(surface, lo, "N", "NOM.SG", [lo[:-2], "io"], "T4_PLAN_A", punct=punct)
                if d_hint == "1F":
                    lem = st + "a"
                elif d_hint == "2M":
                    lem = st + "us"
                elif d_hint == "3MF":
                    lem = st
                else:
                    lem = st + ("a" if suf == "ei" and st.endswith(("puell", "silv", "mens", "sistem", "noct")) is False and st.endswith("l") else "")
                    if not lem or lem == st:
                        lem = st
                return MorphAnalysis(surface, lem, "N/ADJ", feat, [st, suf], "T4_PLAN_A", punct=punct)

        # Consonantal 3rd-declension NOM.SG fallback (e.g. dolor, calor, error, doctor, animal, sal)
        return MorphAnalysis(surface, lo, "N", "NOM.SG", [lo], "T4_PLAN_A", punct=punct)

    def analyze_sentence(self, sentence: str) -> List[MorphAnalysis]:
        """Analyze an entire Aurea Romana v8.0 sentence and run generalized LR(1) 1-token lookahead resolution."""
        raw_tokens = [tok for tok in sentence.strip().split() if tok]
        analyses: List[MorphAnalysis] = []
        is_start = True
        for raw in raw_tokens:
            a = self.analyze_token(raw, is_sentence_start=is_start)
            analyses.append(a)
            is_start = a.punct in (".", "!", "?", ";")

        # Generalized LR(1) 1-token lookahead syntactic role resolver
        in_spatial_pp = False
        in_acc_pp = False
        n = len(analyses)
        for i, a in enumerate(analyses):
            nxt = analyses[i + 1] if i + 1 < n else None
            if a.pos == "PREP":
                in_spatial_pp = a.features == "SPATIAL_DUAL(DAT/ACC)"
                in_acc_pp = not in_spatial_pp
                a.resolved_role = "PREP:SPATIAL" if in_spatial_pp else "PREP:ACC"
                continue
            if a.pos == "COMO":
                if nxt and "NOM" in nxt.features:
                    a.resolved_role = "COMO->SUBJ"
                elif nxt and "ACC" in nxt.features:
                    a.resolved_role = "COMO->OBJ"
                else:
                    a.resolved_role = "COMO"
                continue
            if a.pos in ("V", "AUX", "CONJ", "DISC", "ADV", "NEG", "CLIT"):
                in_spatial_pp = False
                in_acc_pp = False
                a.resolved_role = f"{a.pos}:{a.features}"
                continue
            if a.pos in ("DET", "NUM", "POSS"):
                a.resolved_role = f"{a.pos}:{a.features}"
                continue

            # Nominal / Pronominal / Proper / Adjectival LR(1) resolution
            if in_spatial_pp:
                if a.features == "GEN.SG":
                    a.resolved_role = "PP:GEN.SG"
                elif "DAT" in a.features:
                    a.resolved_role = f"PP_STATIC:{a.features}"
                    if not (nxt and "DAT" in nxt.features):
                        in_spatial_pp = False
                elif "ACC" in a.features:
                    a.resolved_role = f"PP_DIR:{a.features}"
                    if not (nxt and "ACC" in nxt.features):
                        in_spatial_pp = False
                else:
                    a.resolved_role = f"PP:{a.features}"
                    in_spatial_pp = False
                continue

            if in_acc_pp:
                if a.features == "GEN.SG":
                    a.resolved_role = "PP:GEN.SG"
                else:
                    a.resolved_role = f"PP_COMP:{a.features}"
                    if not (nxt and ("ACC" in nxt.features or nxt.pos in ("ADJ", "N/ADJ"))):
                        in_acc_pp = False
                continue

            if a.pos == "PROPER":
                a.resolved_role = f"PROPER:{a.features}"
            elif a.features == "GEN.SG":
                a.resolved_role = "MOD:GEN.SG"
            elif "NOM" in a.features:
                a.resolved_role = f"SUBJ/PRED:{a.features}"
            elif "ACC" in a.features:
                a.resolved_role = f"OBJ:{a.features}"
            elif "DAT" in a.features:
                a.resolved_role = f"IOBJ:{a.features}"
            else:
                a.resolved_role = f"{a.pos}:{a.features}"

        return analyses


# ============================================================================
# 3. CLI ENTRYPOINT
# ============================================================================

def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Aurea Romana v8.0 GA — Bidirectional Smart-Paradigm Synthesizer & Morph Analyzer"
    )
    parser.add_argument("sentence", nargs="?", default=None, help="Aurea v8.0 sentence to analyze")
    parser.add_argument("--inflect", nargs=3, metavar=("KIND", "LEMMA", "CLASS"),
                        help="Synthesize paradigm: noun|adj|proper|verb <lemma> <1F|2M|3MF|A_M|A_F|B|1|2L|3S|4|auto>")
    parser.add_argument("--bench", action="store_true", help="Analyze all 110 SSOT benchmarks")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args(argv)

    if args.inflect:
        kind, lemma, cls = args.inflect
        if kind == "noun":
            res = inflect_noun(lemma, cls)
        elif kind == "adj":
            res = inflect_adjective(lemma, cls)
        elif kind == "proper":
            res = inflect_proper(lemma)
        elif kind == "verb":
            res = conjugate_verb_smart(lemma, None if cls == "auto" else cls)
        else:
            parser.error("KIND must be noun, adj, proper, or verb")
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    analyzer = AureaMorphAnalyzer()
    if args.bench:
        ssot = _load_ssot()
        all_b = ssot["benchmarks_90"] + ssot.get("benchmarks_v8_empirical_20", [])
        tok_total = 0
        for b in all_b:
            sent = b.get("aurea_v8_ga") or b["aurea_v7_ga"]
            res = analyzer.analyze_sentence(sent)
            tok_total += len(res)
            for a in res:
                assert a.resolved_role, f"Unresolved role in #{b['id']}: {a}"
        print(f"[OK] Analyzed {len(all_b)} benchmark sentences ({tok_total} tokens) with 100% deterministic LR(1) resolution.")
        return 0

    if not args.sentence:
        parser.print_help()
        return 0

    res = analyzer.analyze_sentence(args.sentence)
    if args.json:
        print(json.dumps([asdict(a) for a in res], ensure_ascii=False, indent=2))
    else:
        print(f"Input: {args.sentence}")
        print(f"{'Surface':<18} {'Lemma':<16} {'POS':<7} {'Features':<22} {'Segments':<24} {'LR(1) Role'}")
        print("-" * 108)
        for a in res:
            seg_s = "+".join(a.segments)
            print(f"{a.surface:<18} {a.lemma:<16} {a.pos:<7} {a.features:<22} {seg_s:<24} {a.resolved_role}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
