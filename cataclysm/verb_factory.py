#!/usr/bin/env python3
"""
Aurea Romana v8.0 GA Combinatorial Verb Factory (verb_factory.py)
=================================================================
Deterministic morphological & lexical production engine for:
    [Prefix2 (optional outer)] + Prefix1 (inner) + CoreVerb

Complies 100% with Aurea Romana v8.0 GA (Empirical Foundations):
  - Pure ASCII 23-letter orthography (no acute accents, no macrons; prae- unified)
  - 18 official non-separable prefixes (13 prepositional + 5 verb-only)
    with PREMOVE 3D metadata (spatial_vector, telicity_shift, valency_effect; Farina et al. 2026)
  - Unified 2-stem architecture (Present P-stem + Unified Participle/Derivation S-stem)
  - Strict 10 irregular synthetic perfects (zero present/perfect homophony; venire -> venivi, ire -> ivi)
  - Strict 30 irregular S-stems closed set (17 core + 13 extended)
  - PREMOVE-aware intransitive -bile guard: pure intransitives (ire, venire, stare, currere, fluere)
    are guarded ("—"), while strictly 8 transitivized compounds (adire, inire, subire, transire,
    invenire, contravenire, praevenire, percurrere + depth-2) unlock S-stem + -ibile
  - Pure ASCII conditional endings (-ia / -ias / -iat / -iamos / -iates / -iant)
  - Classical + Romance morphophonological sandhi (vowel weakening & assimilation)
  - Automatic 5-way derivational cascade (-tio [F], -tor [M], -bile [B],
    -nte [B], -tus/-ta [A]) with H(Deriv | S-stem) = 0.000 bits
  - Semantic synthesis, tier scoring (S/A/B), anti-collision & anti-gibberish guards
  - Mass production CLI outputting Markdown / JSON / CSV
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


# ============================================================================
# 1. PREFIX DEFINITIONS (18 OFFICIAL v6.0 PREFIXES)
# ============================================================================

@dataclass(frozen=True)
class PrefixSpec:
    name: str
    origin: str          # "prep" | "verb_only"
    outer_role: str      # semantic gloss when used as Prefix2 (outer)
    inner_role: str      # semantic gloss when used as Prefix1 (inner)
    outer_productive: bool
    tier_weight: int     # 3=highest productivity, 2=high, 1=selective
    # v8.0 PREMOVE metadata (Farina et al. 2026: spatial vector, telicity, valency effect)
    spatial_vector: str = "LOCATION"    # SOURCE | GOAL | PATH | LOCATION | COUNTER | ITERATIVE | REVERSAL
    telicity_shift: str = "neutral"     # telic | atelic | neutral
    valency_effect: str = "preserve"    # preserve | transitivize | applicative_dat


PREFIX_SPECS: Dict[str, PrefixSpec] = {
    "re":     PrefixSpec("re",     "verb_only", "再〜・復元",         "再び・戻す",     True,  3, "ITERATIVE", "neutral", "preserve"),
    "dis":    PrefixSpec("dis",    "verb_only", "解除・逆操作・分散", "分離・解除",     True,  3, "REVERSAL",  "telic",   "preserve"),
    "de":     PrefixSpec("de",     "prep",      "分解・除去・解除",   "下へ・離脱",     True,  3, "SOURCE",    "telic",   "preserve"),
    "prae":   PrefixSpec("prae",   "verb_only", "事前〜・先在・前提", "前もって・予見", True,  3, "PATH",      "telic",   "transitivize"),
    "super":  PrefixSpec("super",  "prep",      "過剰・上書き・上位", "上から・監視",   True,  3, "LOCATION",  "neutral", "preserve"),
    "sub":    PrefixSpec("sub",    "prep",      "下位・過少・暗黙",   "下から・従属",   True,  3, "GOAL",      "telic",   "applicative_dat"),
    "con":    PrefixSpec("con",    "prep",      "共同・同時・協調",   "共に・統合",     True,  3, "GOAL",      "telic",   "preserve"),
    "ad":     PrefixSpec("ad",     "prep",      "接近・適合・追加",   "〜へ・付加",     True,  3, "GOAL",      "telic",   "transitivize"),
    "inter":  PrefixSpec("inter",  "prep",      "相互・クロス〜",     "間へ・介入",     True,  2, "LOCATION",  "neutral", "preserve"),
    "contra": PrefixSpec("contra", "prep",      "対抗・反証・副署",   "反対・対抗",     True,  2, "COUNTER",   "telic",   "transitivize"),
    "trans":  PrefixSpec("trans",  "prep",      "横断・完全変換",     "横断・転送",     True,  2, "PATH",      "telic",   "transitivize"),
    "in":     PrefixSpec("in",     "prep",      "内部組込・内向",     "中へ・導入",     True,  2, "GOAL",      "telic",   "transitivize"),
    "ex":     PrefixSpec("ex",     "prep",      "外部切出・出力",     "外へ・抽出",     True,  2, "SOURCE",    "telic",   "preserve"),
    "per":    PrefixSpec("per",    "prep",      "徹底・網羅・完遂",   "貫通・完遂",     True,  2, "PATH",      "telic",   "transitivize"),
    "pro":    PrefixSpec("pro",    "prep",      "先行・前方展開",     "前へ・提示",     True,  2, "PATH",      "atelic",  "preserve"),
    "ante":   PrefixSpec("ante",   "prep",      "先行・最優先",       "前に・先行",     True,  1, "LOCATION",  "neutral", "preserve"),
    "post":   PrefixSpec("post",   "prep",      "事後・後処理",       "後に・延期",     True,  1, "LOCATION",  "neutral", "preserve"),
    "ob":     PrefixSpec("ob",     "prep",      "対向・直面",         "対向・提示",     False, 1, "COUNTER",   "telic",   "applicative_dat"),
}

# Semantic incompatibility / clutter guards for Prefix2 + Prefix1
FORBIDDEN_PREFIX_PAIRS: Set[Tuple[str, str]] = {
    # Identical prefix doubling (except con+con -> coco- for joint composition)
    ("re", "re"), ("dis", "dis"), ("de", "de"), ("prae", "prae"),
    ("super", "super"), ("sub", "sub"), ("ad", "ad"), ("inter", "inter"),
    ("contra", "contra"), ("trans", "trans"), ("in", "in"), ("ex", "ex"),
    ("per", "per"), ("pro", "pro"), ("ante", "ante"), ("post", "post"),
    ("ob", "ob"),
    # Direct semantic/phonological clashes
    ("super", "sub"), ("sub", "super"),
    ("ante", "post"), ("post", "ante"), ("prae", "post"), ("post", "prae"),
    ("prae", "ante"), ("ante", "prae"),
    ("dis", "de"), ("de", "dis"),
    ("in", "ex"), ("ex", "in"),
    ("ad", "contra"),
    ("ob", "contra"),
    ("per", "dis"), ("per", "contra"),
    ("ante", "dis"), ("ante", "de"), ("ante", "sub"), ("ante", "super"),
    ("ante", "contra"), ("ante", "ob"), ("ante", "re"), ("ante", "inter"),
    ("ante", "trans"), ("ante", "per"), ("ante", "ex"), ("ante", "ad"),
    ("post", "dis"), ("post", "de"), ("post", "sub"), ("post", "super"),
    ("post", "contra"), ("post", "ob"), ("post", "re"), ("post", "inter"),
    ("post", "trans"), ("post", "per"), ("post", "ad"),
}

# High-synergy outer+inner prefix combinations (boosted to Tier S/A)
SYNERGY_PAIRS: Set[Tuple[str, str]] = {
    # re-
    ("re", "ad"), ("re", "con"), ("re", "de"), ("re", "dis"), ("re", "ex"),
    ("re", "in"), ("re", "ob"), ("re", "per"), ("re", "pro"), ("re", "sub"),
    ("re", "trans"),
    # dis- / de-
    ("de", "con"), ("de", "ex"), ("de", "in"), ("de", "re"),
    ("dis", "ad"), ("dis", "con"), ("dis", "in"), ("dis", "ob"),
    ("dis", "per"), ("dis", "pro"), ("dis", "re"), ("dis", "sub"), ("dis", "trans"),
    # prae-
    ("prae", "ad"), ("prae", "con"), ("prae", "de"), ("prae", "dis"), ("prae", "ex"),
    ("prae", "in"), ("prae", "ob"), ("prae", "per"), ("prae", "pro"), ("prae", "sub"),
    ("prae", "trans"),
    # super- / sub-
    ("super", "ad"), ("super", "con"), ("super", "de"), ("super", "ex"),
    ("super", "in"), ("super", "ob"), ("super", "pro"), ("super", "re"),
    ("super", "trans"),
    ("sub", "ad"), ("sub", "con"), ("sub", "de"), ("sub", "dis"), ("sub", "ex"),
    ("sub", "in"), ("sub", "inter"), ("sub", "per"), ("sub", "pro"),
    ("sub", "re"), ("sub", "trans"),
    # con- / ad-
    ("con", "ad"), ("con", "con"), ("con", "de"), ("con", "ex"), ("con", "in"),
    ("con", "ob"), ("con", "pro"), ("con", "re"), ("con", "sub"), ("con", "trans"),
    ("ad", "con"), ("ad", "de"), ("ad", "ex"), ("ad", "in"), ("ad", "ob"),
    ("ad", "per"), ("ad", "pro"), ("ad", "re"), ("ad", "sub"), ("ad", "trans"),
    # inter- / contra-
    ("inter", "ad"), ("inter", "con"), ("inter", "de"), ("inter", "ex"),
    ("inter", "in"), ("inter", "per"), ("inter", "pro"), ("inter", "re"),
    ("inter", "sub"), ("inter", "trans"),
    ("contra", "ad"), ("contra", "con"), ("contra", "de"), ("contra", "ex"),
    ("contra", "in"), ("contra", "ob"), ("contra", "pro"), ("contra", "re"),
    ("contra", "sub"), ("contra", "trans"),
    # trans- / in- / ex- / per- / pro- / ante- / post-
    ("trans", "con"), ("trans", "in"), ("trans", "pro"),
    ("in", "con"), ("in", "de"),
    ("ex", "con"), ("ex", "de"), ("ex", "re"),
    ("per", "con"), ("per", "de"), ("per", "inter"),
    ("pro", "con"), ("pro", "in"),
    ("ante", "in"), ("ante", "pro"),
    ("post", "ex"), ("post", "in"), ("post", "pro"),
}


# ============================================================================
# 2. CORE VERB DEFINITIONS (20 OFFICIAL CORE + 10 OPTIONAL EXTENDED)
#    & v6.0 GA CLOSED SETS (10 IRREG PERFECTS / 30 UNIFIED IRREG S-STEMS)
# ============================================================================

# Strict 10 irregular synthetic perfects (zero present/perfect collision)
CORE_IRREG_PERF_10: Dict[str, str] = {
    "esse":    "fui",
    "dare":    "dedi",
    "videre":  "vidi",
    "vincere": "vici",
    "facere":  "feci",
    "dicere":  "dixi",
    "habere":  "habui",
    "stare":   "steti",
    "ferre":   "tuli",
    "volere":  "volui",
}

# Strict 30 irregular unified S-stems (17 core + 13 extended; est- ghost stem abolished)
CORE_IRREG_S_STEMS_17: Dict[str, str] = {
    "facere":   "fact",
    "dicere":   "dict",
    "scribere": "script",
    "videre":   "vis",
    "venire":   "vent",
    "legere":   "lect",
    "ponere":   "posit",
    "ferre":    "lat",
    "ducere":   "duct",
    "mittere":  "miss",
    "capere":   "capt",
    "tenere":   "tent",
    "trahere":  "tract",
    "cedere":   "cess",
    "currere":  "curs",
    "vertere":  "vers",
    "agere":    "act",
}

EXTENDED_IRREG_S_STEMS: Dict[str, str] = {
    "habere":   "habit",
    "vincere":  "vict",
    "aperire":  "apert",
    "claudere": "claus",
    "morire":   "mort",
    "nascere":  "nat",
    "tendere":  "tens",
    "premere":  "press",
    "fluere":   "flux",
    "struere":  "struct",
    "movere":   "mot",
    "solvere":  "solut",
    "rumpere":  "rupt",
}

UNIFIED_IRREG_S_STEMS_30: Dict[str, str] = {
    **CORE_IRREG_S_STEMS_17,
    **EXTENDED_IRREG_S_STEMS,
}

# 5 intransitive core verbs guarded against artificial -bile derivation
INTRANSITIVE_CORES_5: Set[str] = {"ire", "venire", "stare", "currere", "fluere"}

# v8.0 PREMOVE-attested transitivized compound bases (strict 8-verb whitelist):
# When an intransitive motion core becomes transitive via preverbation (Farina et al. 2026),
# its unified S-stem unlocks transparent potential -ibile (H(-bile | S-stem) = 0.0 bits).
PREMOVE_TRANSITIVIZED_BASES_8: Set[str] = {
    "adire",         # ad + ire       -> aditibile (accessible)
    "inire",         # in + ire       -> initibile (enterable / initiable)
    "subire",        # sub + ire      -> subitibile (endurable / undergoable)
    "transire",      # trans + ire    -> transitibile (crossable / migratable)
    "invenire",      # in + venire    -> inventibile (discoverable / findable)
    "contravenire",  # contra + venire-> contraventibile (violable)
    "praevenire",    # prae + venire  -> praeventibile (preventable)
    "percurrere",    # per + currere  -> percursibile (traversable / scannable)
}


@dataclass(frozen=True)
class CoreVerbSpec:
    infinitive: str
    conj: str              # "1", "2L", "3S", "4"
    stem: str              # present stem (P-stem) before thematic endings
    pres_1sg_alt: str      # e.g., "facio", "capio", "video", "" -> stem + "o"
    pres_3sg: str          # base 3sg form (for irregulars like "it", "fert", "sta")
    pres_3pl: str          # base 3pl form
    perf_1sg: str          # 1sg synthetic perfect (base)
    perf_is_irreg: bool    # True ONLY if in v6.0 GA 10-irregular closed set
    pp_stem: str           # unified S-stem (pp_stem == deriv_tio_stem invariant)
    deriv_tio_stem: str    # unified S-stem before -io/-or (identical to pp_stem)
    meaning_ja: str
    # Optional weakened root when prefixed (infinitive, stem, perf_1sg, pp_stem, deriv_stem)
    prefixed_inf: Optional[str] = None
    prefixed_stem: Optional[str] = None
    prefixed_perf_1sg: Optional[str] = None
    prefixed_pp_stem: Optional[str] = None
    prefixed_deriv_stem: Optional[str] = None
    intransitive: bool = False
    lexicalized_bile_stem: Optional[str] = None
    extended: bool = False


CORE_VERBS: Dict[str, CoreVerbSpec] = {
    "ire": CoreVerbSpec(
        "ire", "4", "i", "eo", "it", "eunt", "ivi", False, "it", "it", "行く",
        intransitive=True,
    ),
    "venire": CoreVerbSpec(
        "venire", "4", "ven", "venio", "venit", "veniunt", "venivi", False, "vent", "vent", "来る",
        intransitive=True,
    ),
    "ferre": CoreVerbSpec(
        "ferre", "3S", "fer", "fero", "fert", "ferunt", "tuli", True, "lat", "lat", "運ぶ・もたらす"
    ),
    "ducere": CoreVerbSpec(
        "ducere", "3S", "duc", "duco", "ducit", "ducunt", "ducevi", False, "duct", "duct", "導く・引く"
    ),
    "mittere": CoreVerbSpec(
        "mittere", "3S", "mitt", "mitto", "mittit", "mittunt", "mittevi", False, "miss", "miss", "送る・放つ"
    ),
    "ponere": CoreVerbSpec(
        "ponere", "3S", "pon", "pono", "ponit", "ponunt", "ponevi", False, "posit", "posit", "置く"
    ),
    "facere": CoreVerbSpec(
        "facere", "3S", "fac", "facio", "facit", "faciunt", "feci", True, "fact", "fact", "作る・する",
        prefixed_inf="ficere", prefixed_stem="fic", prefixed_perf_1sg="feci",
        prefixed_pp_stem="fect", prefixed_deriv_stem="fect",
    ),
    "capere": CoreVerbSpec(
        "capere", "3S", "cap", "capio", "capit", "capiunt", "capevi", False, "capt", "capt", "掴む・取る",
        prefixed_inf="cipere", prefixed_stem="cip", prefixed_perf_1sg="cepevi",
        prefixed_pp_stem="cept", prefixed_deriv_stem="cept",
    ),
    "stare": CoreVerbSpec(
        "stare", "1", "st", "sto", "sta", "stan", "steti", True, "stat", "stat", "立つ・ある・留まる",
        prefixed_inf="stare", prefixed_stem="st", prefixed_perf_1sg="steti",
        prefixed_pp_stem="stat", prefixed_deriv_stem="stat",
        intransitive=True,
    ),
    "videre": CoreVerbSpec(
        "videre", "2L", "vid", "video", "videt", "vident", "vidi", True, "vis", "vis", "見る",
        lexicalized_bile_stem="vis",
    ),
    "dicere": CoreVerbSpec(
        "dicere", "3S", "dic", "dico", "dicit", "dicunt", "dixi", True, "dict", "dict", "言う"
    ),
    "scribere": CoreVerbSpec(
        "scribere", "3S", "scrib", "scribo", "scribit", "scribunt", "scribevi", False, "script", "script", "書く"
    ),
    "dare": CoreVerbSpec(
        "dare", "1", "d", "do", "dat", "dant", "dedi", True, "dat", "dat", "与える",
        prefixed_inf="dere", prefixed_stem="d", prefixed_perf_1sg="devi",
        prefixed_pp_stem="dit", prefixed_deriv_stem="dit",
    ),
    "tenere": CoreVerbSpec(
        "tenere", "2L", "ten", "teneo", "tenet", "tenent", "tenevi", False, "tent", "tent", "保つ・握る",
        prefixed_inf="tinere", prefixed_stem="tin", prefixed_perf_1sg="tinevi",
        prefixed_pp_stem="tent", prefixed_deriv_stem="tent",
    ),
    "trahere": CoreVerbSpec(
        "trahere", "3S", "trah", "traho", "trahit", "trahunt", "trahevi", False, "tract", "tract", "引く・抽出する"
    ),
    "cedere": CoreVerbSpec(
        "cedere", "3S", "ced", "cedo", "cedit", "cedunt", "cedevi", False, "cess", "cess", "進む・譲る"
    ),
    "currere": CoreVerbSpec(
        "currere", "3S", "curr", "curro", "currit", "currunt", "currevi", False, "curs", "curs", "走る・流れる",
        intransitive=True,
    ),
    "vertere": CoreVerbSpec(
        "vertere", "3S", "vert", "verto", "vertit", "vertunt", "vertevi", False, "vers", "vers", "回す・変える"
    ),
    "legere": CoreVerbSpec(
        "legere", "3S", "leg", "lego", "legit", "legunt", "legevi", False, "lect", "lect", "読む・選ぶ"
    ),
    "agere": CoreVerbSpec(
        "agere", "3S", "ag", "ago", "agit", "agunt", "agevi", False, "act", "act", "動かす・行う"
    ),
    # --- Optional Extended 10 Core Verbs (--extended) ---
    "portare": CoreVerbSpec(
        "portare", "1", "port", "porto", "portat", "portant", "portavi", False, "portat", "portat", "運ぶ・搬送する",
        extended=True,
    ),
    "vocare": CoreVerbSpec(
        "vocare", "1", "voc", "voco", "vocat", "vocant", "vocavi", False, "vocat", "vocat", "呼ぶ・呼び出す",
        extended=True,
    ),
    "claudere": CoreVerbSpec(
        "claudere", "3S", "claud", "claudo", "claudit", "claudunt", "claudevi", False, "claus", "claus", "閉じる",
        prefixed_inf="cludere", prefixed_stem="clud", prefixed_perf_1sg="cludevi",
        prefixed_pp_stem="clus", prefixed_deriv_stem="clus", extended=True,
    ),
    "tendere": CoreVerbSpec(
        "tendere", "3S", "tend", "tendo", "tendit", "tendunt", "tendevi", False, "tens", "tens", "伸ばす・向ける",
        extended=True,
    ),
    "premere": CoreVerbSpec(
        "premere", "3S", "prem", "premo", "premit", "premunt", "premevi", False, "press", "press", "押す・圧する",
        prefixed_inf="primere", prefixed_stem="prim", prefixed_perf_1sg="primevi",
        prefixed_pp_stem="press", prefixed_deriv_stem="press", extended=True,
    ),
    "fluere": CoreVerbSpec(
        "fluere", "3S", "flu", "fluo", "fluit", "fluunt", "fluevi", False, "flux", "flux", "流れる",
        intransitive=True, extended=True,
    ),
    "struere": CoreVerbSpec(
        "struere", "3S", "stru", "struo", "struit", "struunt", "struevi", False, "struct", "struct", "築く・構築する",
        extended=True,
    ),
    "movere": CoreVerbSpec(
        "movere", "2L", "mov", "moveo", "movet", "movent", "movevi", False, "mot", "mot", "動かす",
        extended=True,
    ),
    "formare": CoreVerbSpec(
        "formare", "1", "form", "formo", "format", "formant", "formavi", False, "format", "format", "形づくる・成形する",
        extended=True,
    ),
    "spirare": CoreVerbSpec(
        "spirare", "1", "spir", "spiro", "spirat", "spirant", "spiravi", False, "spirat", "spirat", "息をする・吹き込む",
        extended=True,
    ),
}


# ============================================================================
# 3. MORPHOPHONOLOGICAL SANDHI ENGINE (PREFIX1 + VERB, PREFIX2 + STEM)
# ============================================================================

# Special lexicalized inner stems where Classical Latin differs from naive sandhi
# Unified 2-stem invariant: pp_stem == deriv_stem across all entries
INNER_SPECIAL_OVERRIDES: Dict[Tuple[str, str], Tuple[str, str, str, str, str]] = {
    # (p1, core) -> (inf, stem, perf_1sg, pp_stem, deriv_stem)
    ("re", "ire"):        ("redire",       "redi",     "redivi",     "redit",     "redit"),
    ("pro", "ire"):       ("prodire",      "prodi",    "prodivi",    "prodit",    "prodit"),
    ("con", "ire"):       ("coire",        "coi",      "coivi",      "coit",      "coit"),
    ("ex", "legere"):     ("eligere",      "elig",     "eligevi",    "elect",     "elect"),
    ("con", "legere"):    ("colligere",    "collig",   "colligevi",  "collect",   "collect"),
    ("inter", "legere"):  ("intellegere",  "intelleg", "intellegevi","intellect", "intellect"),
    ("ex", "agere"):      ("exigere",      "exig",     "exigevi",    "exact",     "exact"),
    ("re", "agere"):      ("reagere",      "reag",     "reagevi",    "react",     "react"),
    ("trans", "agere"):   ("transigere",   "transig",  "transigevi", "transact",  "transact"),
    ("trans", "dare"):    ("tradere",      "trad",     "tradevi",    "tradit",    "tradit"),
    ("sub", "tenere"):    ("sustinere",    "sustin",   "sustinevi",  "sustent",   "sustent"),
    ("ob", "mittere"):    ("omittere",     "omitt",    "omittevi",   "omiss",     "omiss"),
    ("dis", "stare"):     ("distare",      "dist",     "disteti",    "distat",    "distat"),
    ("dis", "vertere"):   ("divertere",    "divert",   "divertevi",  "divers",    "divers"),
    ("ad", "stare"):      ("astare",       "ast",      "asteti",     "astat",     "astat"),
    ("ad", "scribere"):   ("ascribere",    "ascrib",   "ascribevi",  "ascript",   "ascript"),
    ("ex", "stare"):      ("exstare",      "exst",     "exsteti",    "exstat",    "exstat"),
    ("con", "dare"):      ("condere",      "cond",     "condevi",    "condit",    "condit"),
    ("ex", "dare"):       ("edere",        "ed",       "edevi",      "edit",      "edit"),
    ("re", "dare"):       ("reddere",      "redd",     "reddevi",    "reddit",    "reddit"),
    ("ad", "dare"):       ("addere",       "add",      "addevi",     "addit",     "addit"),
    ("sub", "dare"):      ("subdere",      "subd",     "subdevi",    "subdit",    "subdit"),
    ("de", "dare"):       ("dedere",       "ded",      "dedevi",     "dedit",     "dedit"),
    ("per", "dare"):      ("perdere",      "perd",     "perdevi",    "perdit",    "perdit"),
    ("pro", "dare"):      ("prodere",      "prod",     "prodevi",    "prodit",    "prodit"),
}


def assimilate_inner(p1: str, target_word: str) -> str:
    """Apply Classical Latin inner-prefix assimilation for Prefix1 + Verb."""
    if not target_word:
        return p1
    c0 = target_word[0]
    if p1 == "ad":
        if c0 in "cq":
            return "ac" + target_word
        if c0 == "f":
            return "af" + target_word
        if c0 == "p":
            return "ap" + target_word
        if c0 == "t":
            return "at" + target_word
        if c0 == "l":
            return "al" + target_word
        if c0 == "g":
            return "ag" + target_word
        return "ad" + target_word
    if p1 == "in":
        if c0 in "pbm":
            return "im" + target_word
        if c0 == "l":
            return "il" + target_word
        if c0 == "r":
            return "ir" + target_word
        return "in" + target_word
    if p1 == "con":
        if c0 in "pbm":
            return "com" + target_word
        if c0 == "l":
            return "col" + target_word
        if c0 == "r":
            return "cor" + target_word
        if c0 in "aeiouh":
            return "co" + target_word
        return "con" + target_word
    if p1 == "ex":
        if c0 == "f":
            return "ef" + target_word
        if c0 in "dlmnv":
            return "e" + target_word
        return "ex" + target_word
    if p1 == "sub":
        if c0 == "p":
            return "sup" + target_word
        if c0 == "f":
            return "suf" + target_word
        if c0 == "c":
            return "suc" + target_word
        return "sub" + target_word
    if p1 == "ob":
        if c0 == "c":
            return "oc" + target_word
        if c0 == "f":
            return "of" + target_word
        if c0 == "p":
            return "op" + target_word
        return "ob" + target_word
    if p1 == "dis":
        if c0 == "f":
            return "dif" + target_word
        return "dis" + target_word
    if p1 == "trans":
        # Classical Latin s-degemination: trans + scribere -> transcribere
        if c0 == "s":
            return "tran" + target_word
        return "trans" + target_word
    return p1 + target_word


def assimilate_outer(p2: str, inner_word: str) -> str:
    """Apply transparent outer-prefix assimilation for Prefix2 + (Prefix1+Verb).
    Outer prefixes stay maximally transparent so 2-layer compounds are instantly parsable.
    """
    if not inner_word:
        return p2
    c0 = inner_word[0]
    if p2 == "con":
        # Outer con- becomes co- before vowels & prefixed stems (coexstare, cocomponere, coproducere)
        return "co" + inner_word
    if p2 == "ad":
        if c0 in "cq":
            return "ac" + inner_word
        if c0 == "f":
            return "af" + inner_word
        if inner_word.startswith(("pro", "prae")):
            return "ap" + inner_word
        if c0 == "s":
            return "as" + inner_word
        if c0 == "t":
            return "at" + inner_word
        return "ad" + inner_word
    if p2 == "in":
        if c0 in "pbm":
            return "im" + inner_word
        return "in" + inner_word
    if p2 == "ob":
        if c0 == "c":
            return "oc" + inner_word
        if c0 == "f":
            return "of" + inner_word
        if c0 == "p":
            return "op" + inner_word
        return "ob" + inner_word
    # re-, dis-, de-, prae-, super-, sub-, inter-, contra-, trans-, ex-, per-, pro-, ante-, post-
    # remain transparently unassimilated at outer boundary!
    return p2 + inner_word


def build_inner_parts(p1: str, core: CoreVerbSpec) -> Tuple[str, str, str, str, str, str]:
    """Return (inf, stem, perf_1sg, pp_stem, deriv_stem, eff_conj) for Prefix1 + CoreVerb."""
    key = (p1, core.infinitive)
    if key in INNER_SPECIAL_OVERRIDES:
        inf, stem, perf, pp, deriv = INNER_SPECIAL_OVERRIDES[key]
        eff_conj = "3S" if core.infinitive == "dare" else core.conj
        return inf, stem, perf, pp, deriv, eff_conj

    base_inf = core.prefixed_inf or core.infinitive
    base_stem = core.prefixed_stem or core.stem
    base_perf = core.prefixed_perf_1sg or core.perf_1sg
    base_pp = core.prefixed_pp_stem or core.pp_stem
    base_deriv = core.prefixed_deriv_stem or core.deriv_tio_stem
    eff_conj = "3S" if core.infinitive == "dare" else core.conj

    # Special perfect for ferre compounds (attuli, extuli, detuli, retuli, protuli, pertuli, contuli, intuli, transtuli)
    if core.infinitive == "ferre":
        inf = assimilate_inner(p1, base_inf)
        stem = assimilate_inner(p1, base_stem)
        if p1 == "ad":
            perf = "attuli"
        elif p1 == "ex":
            perf = "extuli"
        elif p1 == "con":
            perf = "contuli"
        elif p1 == "ob":
            perf = "obtuli"
        elif p1 == "sub":
            perf = "sustuli"
        elif p1 == "dis":
            perf = "distuli"
        else:
            perf = p1 + "tuli"
        if p1 == "dis":
            s_stem = "dilat"
        else:
            s_stem = assimilate_inner(p1, base_pp)
        return inf, stem, perf, s_stem, s_stem, eff_conj

    inf = assimilate_inner(p1, base_inf)
    stem = assimilate_inner(p1, base_stem)
    perf = assimilate_inner(p1, base_perf)
    pp = assimilate_inner(p1, base_pp)
    deriv = assimilate_inner(p1, base_deriv)
    return inf, stem, perf, pp, deriv, eff_conj


# ============================================================================
# 4. CONJUGATION & 5-WAY DERIVATION ENGINE (v6.0 COMPLIANT)
# ============================================================================

@dataclass
class GeneratedVerb:
    verb: str
    depth: int                 # 1 or 2
    p2: Optional[str]
    p1: str
    core: str
    formula: str
    conj: str
    tier: str                  # "S", "A", "B"
    meaning_ja: str
    present: Dict[str, str]
    imperfect: Dict[str, str]
    perfect: Dict[str, str]
    conditional: Dict[str, str]
    imperative: Dict[str, str]
    gerund: str                # -ndo (fixed)
    pp_fixed: str              # -tu (fixed active perfect)
    pp_stem: str               # unified S-stem (identical to deriv_stem)
    deriv_stem: str            # unified S-stem (identical to pp_stem)
    derivations: Dict[str, str]  # -tio, -tor, -bile, -nte, -tus/-ta
    premove: Dict[str, str] = field(default_factory=dict)  # v8.0 PREMOVE spatial/telicity/valency metadata


def conjugate_v6(
    inf: str,
    stem: str,
    perf_1sg: str,
    pp_stem: str,
    deriv_stem: str,
    conj: str,
    core: CoreVerbSpec,
    inner_inf: Optional[str] = None,
) -> Tuple[Dict[str, str], Dict[str, str], Dict[str, str], Dict[str, str], Dict[str, str], str, str, Dict[str, str]]:
    """Generate full Aurea Romana v6.0 conjugation + 5 derivational outputs."""
    # Prefix chunk before base stem for irregular base forms (ire / ferre / stare)
    if core.infinitive == "ire":
        pref = inf[:-3]  # before 'ire'
        present = {
            "1sg": pref + "eo",
            "2sg": pref + "is",
            "3sg": pref + "it",
            "1pl": pref + "imos",
            "2pl": pref + "ites",
            "3pl": pref + "eunt",
        }
        imperfect = {
            "1sg": pref + "ibam", "2sg": pref + "ibas", "3sg": pref + "ibat",
            "1pl": pref + "ibamos", "2pl": pref + "ibates", "3pl": pref + "ibant",
        }
        imperative = {"2sg": pref + "i", "2pl": pref + "ite"}
        gerund = pref + "endo"
        pres_part = pref + "ente"
        bile = pref + "ibile"
    elif core.infinitive == "ferre":
        pref = inf[:-5]  # before 'ferre'
        present = {
            "1sg": pref + "fero",
            "2sg": pref + "fers",
            "3sg": pref + "fert",
            "1pl": pref + "feremos",
            "2pl": pref + "feretes",
            "3pl": pref + "ferunt",
        }
        imperfect = {
            "1sg": pref + "ferebam", "2sg": pref + "ferebas", "3sg": pref + "ferebat",
            "1pl": pref + "ferebamos", "2pl": pref + "ferebates", "3pl": pref + "ferebant",
        }
        imperative = {"2sg": pref + "fer", "2pl": pref + "ferete"}
        gerund = pref + "ferendo"
        pres_part = pref + "ferente"
        bile = pref + "feribile"
    elif conj == "1":
        # 1st conjugation -are (including stare compounds: consto/constas/constat/constamos/constates/constant)
        present = {
            "1sg": stem + "o", "2sg": stem + "as", "3sg": stem + "at",
            "1pl": stem + "amos", "2pl": stem + "ates", "3pl": stem + "ant",
        }
        imperfect = {
            "1sg": stem + "abam", "2sg": stem + "abas", "3sg": stem + "abat",
            "1pl": stem + "abamos", "2pl": stem + "abates", "3pl": stem + "abant",
        }
        imperative = {"2sg": stem + "a", "2pl": stem + "ate"}
        gerund = stem + "ando"
        pres_part = stem + "ante"
        bile = stem + "abile"
    elif conj == "2L":
        first = stem + ("eo" if core.pres_1sg_alt.endswith("eo") else "o")
        present = {
            "1sg": first, "2sg": stem + "es", "3sg": stem + "et",
            "1pl": stem + "emos", "2pl": stem + "etes", "3pl": stem + "ent",
        }
        imperfect = {
            "1sg": stem + "ebam", "2sg": stem + "ebas", "3sg": stem + "ebat",
            "1pl": stem + "ebamos", "2pl": stem + "ebates", "3pl": stem + "ebant",
        }
        imperative = {"2sg": stem + "e", "2pl": stem + "ete"}
        gerund = stem + "endo"
        pres_part = stem + "ente"
        bile = stem + "ibile"
    elif conj in ("3S", "3"):
        is_io = core.pres_1sg_alt.endswith("io")
        first = stem + ("io" if is_io else "o")
        third_pl = stem + ("iunt" if is_io else "unt")
        present = {
            "1sg": first, "2sg": stem + "is", "3sg": stem + "it",
            "1pl": stem + "emos", "2pl": stem + "etes", "3pl": third_pl,
        }
        imperfect = {
            "1sg": stem + "ebam", "2sg": stem + "ebas", "3sg": stem + "ebat",
            "1pl": stem + "ebamos", "2pl": stem + "ebates", "3pl": stem + "ebant",
        }
        imperative = {"2sg": stem + "e", "2pl": stem + "ete"}
        gerund = stem + "endo"
        pres_part = stem + "ente"
        bile = stem + "ibile"
    else:  # "4" (-ire)
        first = stem + ("io" if core.pres_1sg_alt.endswith("io") else "o")
        present = {
            "1sg": first, "2sg": stem + "is", "3sg": stem + "it",
            "1pl": stem + "imos", "2pl": stem + "ites", "3pl": stem + "iunt",
        }
        imperfect = {
            "1sg": stem + "ibam", "2sg": stem + "ibas", "3sg": stem + "ibat",
            "1pl": stem + "ibamos", "2pl": stem + "ibates", "3pl": stem + "ibant",
        }
        imperative = {"2sg": stem + "i", "2pl": stem + "ite"}
        gerund = stem + "iendo"
        pres_part = stem + "iente"
        bile = stem + "ibile"

    # Synthetic perfect (all 6 persons from perf_1sg ending in -i)
    pbase = perf_1sg[:-1]  # strip final 'i'
    perfect = {
        "1sg": pbase + "i",
        "2sg": pbase + "is",
        "3sg": pbase + "it",
        "1pl": pbase + "imos",
        "2pl": pbase + "ites",
        "3pl": pbase + "erunt",
    }

    # Conditional (pure ASCII -ia / -ias / -iat / -iamos / -iates / -iant on infinitive stem minus final 'e')
    cbase = inf[:-1]  # amare->amar, ponere->poner, venire->venir, ferre->ferr
    conditional = {
        "1sg": cbase + "ia",
        "2sg": cbase + "ias",
        "3sg": cbase + "iat",
        "1pl": cbase + "iamos",
        "2pl": cbase + "iates",
        "3pl": cbase + "iant",
    }

    # Slot 3: PREMOVE-aware intransitive -bile guard & lexicalized stems (videre -> visibile)
    base_for_trans = inner_inf or inf
    is_premove_transitivized = (inf in PREMOVE_TRANSITIVIZED_BASES_8) or (base_for_trans in PREMOVE_TRANSITIVIZED_BASES_8)
    if core.intransitive and not is_premove_transitivized:
        bile = "—"
    elif core.intransitive and is_premove_transitivized:
        # Unified S-stem + -ibile (e.g., invenire -> inventibile, transire -> transitibile)
        bile = pp_stem + "ibile"
    elif core.lexicalized_bile_stem:
        pref_len = len(inf) - len(core.prefixed_inf or core.infinitive)
        pref_part = inf[:pref_len] if pref_len > 0 else ""
        bile = pref_part + core.lexicalized_bile_stem + "ibile"

    # 5-way derivations (unified S-stem: pp_stem == deriv_stem)
    pp_fixed = pp_stem + "u"
    pp_free = f"{pp_stem}us / {pp_stem}a"
    tio_noun = deriv_stem + "io"
    tor_noun = deriv_stem + "or"
    derivations = {
        "noun_action_F": tio_noun,
        "noun_agent_M": tor_noun,
        "adj_potential_B": bile,
        "part_pres_B": pres_part,
        "part_past_A": pp_free,
    }
    return present, imperfect, perfect, conditional, imperative, gerund, pp_fixed, derivations


# ============================================================================
# 5. CURATED LEXICON GLOSS LOADER (SYNCS WITH AUREA_V6_VERB_DERIVATION_LEXICON)
# ============================================================================

_CURATED_GLOSS_RE = re.compile(r"^\|\s*\*\*`([a-z]+)`\*\*\s*\|\s*`[^`]+`\s*\|\s*([^|]+?)\s*\|", re.M)
_CURATED_SINGLE_RE = re.compile(r"^\|\s*\*\*`([a-z]+)`\*\*", re.M)
_PAREN_JA_RE = re.compile(r"（[^）]+）")


@lru_cache(maxsize=4)
def _load_curated_lexicon_cached(path_str: str) -> Tuple[Dict[str, str], frozenset]:
    """Read AUREA_V6_VERB_DERIVATION_LEXICON.md once and extract glosses + curated single-prefix verbs."""
    lex_path = Path(path_str)
    if not lex_path.exists():
        return {}, frozenset()
    text = lex_path.read_text(encoding="utf-8")
    glosses = {m.group(1): m.group(2).strip() for m in _CURATED_GLOSS_RE.finditer(text)}
    s3 = text.split("## 4.", 1)[0]
    singles = frozenset(_CURATED_SINGLE_RE.findall(s3))
    return glosses, singles


def load_curated_glosses(lexicon_path: Optional[Path] = None) -> Dict[str, str]:
    """Load human-curated Japanese meanings from AUREA_V6_VERB_DERIVATION_LEXICON.md."""
    if lexicon_path is None:
        lexicon_path = Path(__file__).parent / "AUREA_V6_VERB_DERIVATION_LEXICON.md"
    glosses, _ = _load_curated_lexicon_cached(str(lexicon_path.resolve()))
    return dict(glosses)


def synthesize_meaning(p2: Optional[str], p1: str, core: CoreVerbSpec, curated: Dict[str, str], verb: str, inner_verb: str) -> str:
    """Return curated Japanese gloss if known, else deterministic compositional gloss."""
    if verb in curated:
        return curated[verb]
    p1_spec = PREFIX_SPECS[p1]
    if p2 is None:
        return f"［{p1_spec.inner_role}］{core.meaning_ja}"
    p2_spec = PREFIX_SPECS[p2]
    inner_gloss = curated.get(inner_verb)
    if inner_gloss:
        # Clean parenthetical notes from inner gloss for concise composition
        short_inner = _PAREN_JA_RE.sub("", inner_gloss).split("・")[0]
        return f"［{p2_spec.outer_role}］{short_inner}"
    return f"［{p2_spec.outer_role}］［{p1_spec.inner_role}］{core.meaning_ja}"


# ============================================================================
# 6. FACTORY CLASS
# ============================================================================

class AureaVerbFactory:
    """Combinatorial verb factory for Aurea Romana v6.0."""

    def __init__(self, include_extended: bool = False, lexicon_path: Optional[Path] = None):
        self.include_extended = include_extended
        self.verbs: Dict[str, CoreVerbSpec] = {
            k: v for k, v in CORE_VERBS.items()
            if include_extended or not v.extended
        }
        if lexicon_path is None:
            lexicon_path = Path(__file__).parent / "AUREA_V6_VERB_DERIVATION_LEXICON.md"
        glosses, singles = _load_curated_lexicon_cached(str(lexicon_path.resolve()))
        self.curated_glosses = dict(glosses)
        # Extract curated single-prefix combos from lexicon to know established bases
        self.curated_singles: Set[str] = set(singles)

    def make(self, p1: str, core_name: str, p2: Optional[str] = None) -> GeneratedVerb:
        """Synthesize a single (p1 + core) or compound (p2 + p1 + core) verb."""
        if p1 not in PREFIX_SPECS:
            raise ValueError(f"Unknown inner prefix '{p1}'. Valid: {sorted(PREFIX_SPECS)}")
        if p2 is not None and p2 not in PREFIX_SPECS:
            raise ValueError(f"Unknown outer prefix '{p2}'. Valid: {sorted(PREFIX_SPECS)}")
        if core_name not in CORE_VERBS:
            raise ValueError(f"Unknown core verb '{core_name}'. Valid: {sorted(CORE_VERBS)}")

        core = CORE_VERBS[core_name]
        in_inf, in_stem, in_perf, in_pp, in_deriv, eff_conj = build_inner_parts(p1, core)

        if p2 is None:
            inf, stem, perf, pp, deriv = in_inf, in_stem, in_perf, in_pp, in_deriv
            formula = f"{p1} + {core_name}"
            depth = 1
        else:
            inf = assimilate_outer(p2, in_inf)
            stem = assimilate_outer(p2, in_stem)
            perf = assimilate_outer(p2, in_perf)
            pp = assimilate_outer(p2, in_pp)
            deriv = assimilate_outer(p2, in_deriv)
            formula = f"{p2} + {p1} + {core_name}"
            depth = 2

        present, imperfect, perfect, conditional, imperative, gerund, pp_fixed, derivations = conjugate_v6(
            inf, stem, perf, pp, deriv, eff_conj, core, inner_inf=in_inf
        )

        # v8.0 PREMOVE metadata synthesis
        p1_spec = PREFIX_SPECS[p1]
        p2_spec = PREFIX_SPECS[p2] if p2 is not None else None
        is_transitivized = (inf in PREMOVE_TRANSITIVIZED_BASES_8) or (in_inf in PREMOVE_TRANSITIVIZED_BASES_8)
        if core.intransitive:
            valency_class = "transitive_via_preverb" if is_transitivized else "intransitive"
        else:
            valency_class = "transitive"
        telicity = (
            p2_spec.telicity_shift
            if (p2_spec is not None and p2_spec.telicity_shift != "neutral")
            else p1_spec.telicity_shift
        )
        spatial_vec = (
            f"{p2_spec.spatial_vector}>{p1_spec.spatial_vector}"
            if p2_spec is not None
            else p1_spec.spatial_vector
        )
        premove_meta = {
            "spatial_vector": spatial_vec,
            "telicity": telicity,
            "valency_class": valency_class,
            "preverb_valency_effect": p1_spec.valency_effect,
        }

        # Tier assignment
        if inf in self.curated_glosses:
            tier = "S"
        elif p2 is None:
            tier = "A" if PREFIX_SPECS[p1].tier_weight >= 2 else "B"
        else:
            if (p2, p1) in SYNERGY_PAIRS and (in_inf in self.curated_singles or core.extended):
                tier = "A"
            else:
                tier = "B"

        meaning = synthesize_meaning(p2, p1, core, self.curated_glosses, inf, in_inf)
        return GeneratedVerb(
            verb=inf,
            depth=depth,
            p2=p2,
            p1=p1,
            core=core_name,
            formula=formula,
            conj=eff_conj,
            tier=tier,
            meaning_ja=meaning,
            present=present,
            imperfect=imperfect,
            perfect=perfect,
            conditional=conditional,
            imperative=imperative,
            gerund=gerund,
            pp_fixed=pp_fixed,
            pp_stem=pp,
            deriv_stem=deriv,
            derivations=derivations,
            premove=premove_meta,
        )

    def mass_generate(
        self,
        depths: Sequence[int] = (1, 2),
        tiers: Sequence[str] = ("S", "A"),
        p2_filter: Optional[Sequence[str]] = None,
        p1_filter: Optional[Sequence[str]] = None,
        core_filter: Optional[Sequence[str]] = None,
        only_curated_inner_for_d2: bool = True,
        limit: Optional[int] = None,
    ) -> List[GeneratedVerb]:
        """Mass-produce verbs with anti-collision and anti-gibberish filtering."""
        tier_set = {t.upper() for t in tiers}
        p2_list = list(p2_filter) if p2_filter else [k for k, v in PREFIX_SPECS.items() if v.outer_productive]
        p1_list = list(p1_filter) if p1_filter else list(PREFIX_SPECS.keys())
        core_list = list(core_filter) if core_filter else list(self.verbs.keys())

        results: List[GeneratedVerb] = []
        seen_verbs: Set[str] = set()

        # First collect all valid depth-1 verbs (also needed to prevent depth-2 collisions)
        d1_all: Dict[Tuple[str, str], GeneratedVerb] = {}
        d1_names: Set[str] = set()
        for c in core_list:
            for p1 in p1_list:
                # Skip edere (ex+dare) collision with edere (eat) unless explicitly requested
                if p1 == "ex" and c == "dare":
                    continue
                gv = self.make(p1, c, None)
                d1_all[(p1, c)] = gv
                d1_names.add(gv.verb)
                if 1 in depths and gv.tier in tier_set and gv.verb not in seen_verbs:
                    seen_verbs.add(gv.verb)
                    results.append(gv)

        # Depth-2 generation: Prefix2 + Prefix1 + CoreVerb
        if 2 in depths:
            for p2 in p2_list:
                for p1 in p1_list:
                    if (p2, p1) in FORBIDDEN_PREFIX_PAIRS:
                        continue
                    for c in core_list:
                        if p1 == "ex" and c == "dare":
                            continue
                        inner_gv = d1_all.get((p1, c))
                        if inner_gv is None:
                            continue
                        if only_curated_inner_for_d2 and not CORE_VERBS[c].extended:
                            if inner_gv.verb not in self.curated_singles:
                                continue
                        gv = self.make(p1, c, p2)
                        if gv.verb in seen_verbs or gv.verb in d1_names:
                            continue
                        if gv.tier in tier_set:
                            seen_verbs.add(gv.verb)
                            results.append(gv)

        # Sort by depth, tier (S < A < B), p2, p1, verb
        tier_rank = {"S": 0, "A": 1, "B": 2}
        results.sort(key=lambda g: (g.depth, tier_rank.get(g.tier, 9), g.p2 or "", g.p1, g.verb))
        if limit is not None:
            results = results[:limit]
        return results


# ============================================================================
# 7. FORMATTERS & CLI
# ============================================================================

def format_single_detail(gv: GeneratedVerb) -> str:
    lines = [
        f"=== {gv.verb} [{gv.formula}] (Tier {gv.tier} / 活用:{gv.conj}) ===",
        f"意味        : {gv.meaning_ja}",
        f"現在        : " + " / ".join(gv.present.values()),
        f"未完了過去  : " + " / ".join(gv.imperfect.values()),
        f"合成過去    : " + " / ".join(gv.perfect.values()),
        f"条件法      : " + " / ".join(gv.conditional.values()),
        f"命令 (2単/複): {gv.imperative['2sg']} / {gv.imperative['2pl']}",
        f"固定分詞    : 進行 {gv.gerund} | 能動完了 {gv.pp_fixed} ha",
        f"5連鎖派生   : 名詞(女) {gv.derivations['noun_action_F']} | 行為者(男) {gv.derivations['noun_agent_M']} | 可能(B) {gv.derivations['adj_potential_B']} | 現分(B) {gv.derivations['part_pres_B']} | 過分(A) {gv.derivations['part_past_A']}",
    ]
    return "\n".join(lines)


def export_records(records: List[GeneratedVerb], fmt: str) -> str:
    if fmt == "json":
        return json.dumps([asdict(r) for r in records], ensure_ascii=False, indent=2)
    if fmt == "csv":
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow([
            "verb", "depth", "tier", "formula", "conj", "meaning_ja",
            "pres_3sg", "perf_1sg", "cond_3sg", "pp_fixed",
            "noun_action_F", "noun_agent_M", "adj_potential_B", "part_pres_B", "part_past_A",
        ])
        for r in records:
            w.writerow([
                r.verb, r.depth, r.tier, r.formula, r.conj, r.meaning_ja,
                r.present["3sg"], r.perfect["1sg"], r.conditional["3sg"], r.pp_fixed,
                r.derivations["noun_action_F"], r.derivations["noun_agent_M"],
                r.derivations["adj_potential_B"], r.derivations["part_pres_B"],
                r.derivations["part_past_A"],
            ])
        return buf.getvalue()
    # Markdown table
    lines = [
        f"# Aurea Romana v6.0 量産動詞カタログ（計 {len(records)} 語 / 5連鎖派生で計 {len(records) * 5:,} 語）",
        "",
        "| 動詞 | Tier | 分解 | 3単現在 / 合成過去 / 過分幹 | 意味 | `-tio`(女) / `-tor`(男) / `-bile`(B) |",
        "|---|---|---|---|---|---|",
    ]
    for r in records:
        lines.append(
            f"| **`{r.verb}`** | {r.tier} | `{r.formula}` | "
            f"`{r.present['3sg']}` / `{r.perfect['1sg']}` / `{r.pp_fixed}` | "
            f"{r.meaning_ja} | "
            f"`{r.derivations['noun_action_F']}` / `{r.derivations['noun_agent_M']}` / `{r.derivations['adj_potential_B']}` |"
        )
    return "\n".join(lines) + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Aurea Romana v6.0 Combinatorial Verb Factory: (Prefix2) + Prefix1 + CoreVerb"
    )
    parser.add_argument("--extended", action="store_true", help="Include 10 extended core verbs (total 30 cores)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # make
    p_make = sub.add_parser("make", help="Synthesize one verb: make <p1> <core> OR make <p2> <p1> <core>")
    p_make.add_argument("parts", nargs="+", help="2 args: <p1> <core> | 3 args: <p2> <p1> <core>")
    p_make.add_argument("--json", action="store_true", help="Output JSON")

    # mass
    p_mass = sub.add_parser("mass", help="Mass-produce verbs into md/json/csv")
    p_mass.add_argument("--depths", default="1,2", help="Comma-separated depths: 1, 2, or 1,2 (default: 1,2)")
    p_mass.add_argument("--tiers", default="S,A", help="Comma-separated tiers: S, A, B (default: S,A)")
    p_mass.add_argument("--p2", default=None, help="Filter outer Prefix2 (comma-separated, e.g. re,dis,prae)")
    p_mass.add_argument("--p1", default=None, help="Filter inner Prefix1 (comma-separated)")
    p_mass.add_argument("--core", default=None, help="Filter core verbs (comma-separated, e.g. ponere,ducere)")
    p_mass.add_argument("--all-inner", action="store_true", help="Allow uncurated inner bases for depth-2 (max scale)")
    p_mass.add_argument("--limit", type=int, default=None, help="Cap output count")
    p_mass.add_argument("--format", choices=["md", "json", "csv"], default="md")
    p_mass.add_argument("--out", type=str, default=None, help="Write output to file path")

    # matrix
    p_mat = sub.add_parser("matrix", help="Show full derivation tree for one core verb")
    p_mat.add_argument("core", help="Core verb infinitive (e.g. ponere, ducere, scribere)")
    p_mat.add_argument("--tiers", default="S,A", help="Tiers to include (default: S,A)")

    # stats
    sub.add_parser("stats", help="Show production capacity statistics")

    args = parser.parse_args(argv)
    factory = AureaVerbFactory(include_extended=args.extended)

    if args.cmd == "make":
        if len(args.parts) == 2:
            gv = factory.make(args.parts[0], args.parts[1], None)
        elif len(args.parts) == 3:
            gv = factory.make(args.parts[1], args.parts[2], args.parts[0])
        else:
            parser.error("make requires 2 args (<p1> <core>) or 3 args (<p2> <p1> <core>)")
        if args.json:
            print(json.dumps(asdict(gv), ensure_ascii=False, indent=2))
        else:
            print(format_single_detail(gv))
        return 0

    if args.cmd == "mass":
        depths = [int(x.strip()) for x in args.depths.split(",") if x.strip()]
        tiers = [x.strip().upper() for x in args.tiers.split(",") if x.strip()]
        p2f = [x.strip() for x in args.p2.split(",")] if args.p2 else None
        p1f = [x.strip() for x in args.p1.split(",")] if args.p1 else None
        cf = [x.strip() for x in args.core.split(",")] if args.core else None
        recs = factory.mass_generate(
            depths=depths,
            tiers=tiers,
            p2_filter=p2f,
            p1_filter=p1f,
            core_filter=cf,
            only_curated_inner_for_d2=not args.all_inner,
            limit=args.limit,
        )
        out_str = export_records(recs, args.format)
        if args.out:
            out_path = Path(args.out)
            out_path.write_text(out_str, encoding="utf-8")
            print(f"Wrote {len(recs)} verbs ({len(recs) * 5:,} derived forms) -> {out_path}")
        else:
            print(out_str)
        return 0

    if args.cmd == "matrix":
        tiers = [x.strip().upper() for x in args.tiers.split(",") if x.strip()]
        recs = factory.mass_generate(depths=(1, 2), tiers=tiers, core_filter=[args.core])
        print(export_records(recs, "md"))
        return 0

    if args.cmd == "stats":
        d1_sa = factory.mass_generate(depths=(1,), tiers=("S", "A"))
        d1_all = factory.mass_generate(depths=(1,), tiers=("S", "A", "B"))
        d2_s = factory.mass_generate(depths=(2,), tiers=("S",))
        d2_sa = factory.mass_generate(depths=(2,), tiers=("S", "A"))
        d2_cur_all = factory.mass_generate(depths=(2,), tiers=("S", "A", "B"))
        d2_max = factory.mass_generate(depths=(2,), tiers=("S", "A", "B"), only_curated_inner_for_d2=False)
        print(f"Core verbs active               : {len(factory.verbs)} ({'20 core + 10 ext' if args.extended else '20 core'})")
        print(f"Official prefixes               : {len(PREFIX_SPECS)}")
        print(f"Depth-1 (Prefix1+Verb) S+A / All: {len(d1_sa):,} / {len(d1_all):,}")
        print(f"Depth-2 (P2+P1+Verb) Tier S     : {len(d2_s):,} (curated catalog)")
        print(f"Depth-2 (P2+P1+Verb) Tier S+A   : {len(d2_sa):,} (high-synergy curated base)")
        print(f"Depth-2 (P2+P1+Verb) Curated All: {len(d2_cur_all):,} (all non-forbidden outer on curated base)")
        print(f"Depth-2 (P2+P1+Verb) Max Engine : {len(d2_max):,} (all valid pairs × all cores)")
        total_sa = len(d1_sa) + len(d2_sa)
        total_max = len(d1_all) + len(d2_max)
        print(f"---")
        print(f"Recommended Production (S+A)    : {total_sa:,} verbs -> {total_sa * 6:,} total lexical items (verbs + 5 derivations)")
        print(f"Maximum Theoretical Capacity    : {total_max:,} verbs -> {total_max * 6:,} total lexical items")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
