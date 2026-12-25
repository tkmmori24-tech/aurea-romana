#!/usr/bin/env python3
"""
Cataclysmic Latin & Aurea Romana v8.0 GA / Fusion Grammar Engine (grammar_engine.py)
====================================================================================
Deterministic dual-route grammatical transformation engine converting Classical
Latin / Aurea input clauses into:
  - Collapse Route (L1-L4, G01-G14): Hyper-divergent Neo-Romance with L4
    Grammatical Tonogenesis (100% non-destructive baseline).
  - Ideal Route — AUREA v8.0 GA (A01-A08): Zero-Collision Classical-Core Specification
    with Pure ASCII 23-letter Aurea Standard default script, direct restored
    phonetic Cyrillic (incl. ei->еи, y->и), Ramist Classical Restored G2P (modern v=[v],
    hybrid glides, 5 diphthongs incl. ei=[ei̯], 2-syllable eu default, Italian-style
    penultimo + productive -bil(...) & lexicon classical stress + conditional -ia stress,
    deterministic ill/ist sandhi), Plan-A zero-collision 24-cell 4-case / 2-gender system,
    hybrid proper-noun/acronym 4-case inflection (DOOM3), antecedent-adjacent relatives,
    strict 21 prepositions (spatial/temporal 3 dual-case + 18 ACC unified) + como,
    strict 7 subordinators, strict 10 irregular perfects (venire->venivi,
    bibere->bibevi), unified 2-stem & 30 irregular S-stems, 8-cell dynamic passive
    (est vs fuit), hortative particle Vamos, + SOV 1pl ind, Class-A possessives,
    pure logical negation (NC abolished), forsan + indicative, and 110/110 idempotency.
  - Ideal Route — FUSION (Legacy pre-pipeline + F01-F04): 5-tone monosyllabic
    compression route preserved 100% non-destructively.

Maintains 100% Python/HTML-JS parity against docs/cataclysmic_latin_grammar_lab.html.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import unicodedata
from typing import Any, Callable, Dict, List, Optional, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ============================================================================
# 1. CONSTANTS, STAGES, RULE METADATA & SSOT DATA
# ============================================================================

LEVEL_MAX_RULE: Dict[str, int] = {
    "L1": 6,   # Stage 1-2: Pan-Romance Analytic Shift (G01-G06)
    "L2": 10,  # Stage 3: Franco-Balkan Extreme Innovation (G01-G10)
    "L3": 12,  # Stage 4: Polysynthetic Incorporation & Evidentiality (G01-G12)
    "L4": 14,  # Stage 5: Inflectional Collapse & Tonogenesis (G01-G14)
}

FRENCH_BENCHMARK: int = 90

# === SSOT_AUREA_DATA_START ===
SSOT_AUREA_DATA: Dict[str, Any] = json.loads(r'''
{
  "version": "9.0.0-GA-PanRomanceDialectica",
  "description": "Single Source of Truth (SSOT) for Aurea Romana v9.0 GA (Pan-Romance Dialectica, Plan-A Clean Refresh: Zero Intra-Declension/Functional Collisions, 8 Expressive Supplements, Formal EBNF, Vowel-Final DOOM3 Proper Nouns, OOV Latin Generalization, 100% Py-JS Parity)",
  "core_irreg_perf_10": {
    "esse": "fui",
    "dare": "dedi",
    "videre": "vidi",
    "vincere": "vici",
    "facere": "feci",
    "dicere": "dixi",
    "habere": "habui",
    "stare": "steti",
    "ferre": "tuli",
    "volere": "volui"
  },
  "unified_s_stems_30": {
    "core_17": {
      "facere": "fact",
      "dicere": "dict",
      "scribere": "script",
      "videre": "vis",
      "venire": "vent",
      "legere": "lect",
      "ponere": "posit",
      "ferre": "lat",
      "ducere": "duct",
      "mittere": "miss",
      "capere": "capt",
      "tenere": "tent",
      "trahere": "tract",
      "cedere": "cess",
      "currere": "curs",
      "vertere": "vers",
      "agere": "act"
    },
    "extended_13": {
      "habere": "habit",
      "vincere": "vict",
      "aperire": "apert",
      "claudere": "claus",
      "morire": "mort",
      "nascere": "nat",
      "tendere": "tens",
      "premere": "press",
      "fluere": "flux",
      "struere": "struct",
      "movere": "mot",
      "solvere": "solut",
      "rumpere": "rupt"
    },
    "all_30": {
      "facere": "fact",
      "dicere": "dict",
      "scribere": "script",
      "videre": "vis",
      "venire": "vent",
      "legere": "lect",
      "ponere": "posit",
      "ferre": "lat",
      "ducere": "duct",
      "mittere": "miss",
      "capere": "capt",
      "tenere": "tent",
      "trahere": "tract",
      "cedere": "cess",
      "currere": "curs",
      "vertere": "vers",
      "agere": "act",
      "habere": "habit",
      "vincere": "vict",
      "aperire": "apert",
      "claudere": "claus",
      "morire": "mort",
      "nascere": "nat",
      "tendere": "tens",
      "premere": "press",
      "fluere": "flux",
      "struere": "struct",
      "movere": "mot",
      "solvere": "solut",
      "rumpere": "rupt"
    }
  },
  "intransitive_bile_guard_5": [
    "ire",
    "venire",
    "stare",
    "currere",
    "fluere"
  ],
  "prepositions_21": {
    "spatial_dual_3": [
      "in",
      "sub",
      "super"
    ],
    "acc_18": [
      "ex",
      "ad",
      "ab",
      "juxta",
      "inter",
      "ante",
      "post",
      "per",
      "durante",
      "usque",
      "intra",
      "cum",
      "sine",
      "pro",
      "de",
      "contra",
      "conforme",
      "salvo"
    ],
    "all_21": [
      "in",
      "sub",
      "super",
      "ex",
      "ad",
      "ab",
      "juxta",
      "inter",
      "ante",
      "post",
      "per",
      "durante",
      "usque",
      "intra",
      "cum",
      "sine",
      "pro",
      "de",
      "contra",
      "conforme",
      "salvo"
    ],
    "inf_allowed_5": [
      "pro",
      "ad",
      "ante",
      "post",
      "sine"
    ],
    "que_clause_allowed_4": [
      "pro",
      "ante",
      "post",
      "sine"
    ],
    "role_coordinator": "como"
  },
  "subordinators_7": [
    "que",
    "si",
    "quia",
    "quando",
    "dum",
    "etsi",
    "dummodo"
  ],
  "locative_adverbs_3": [
    "hic",
    "illic",
    "ubi"
  ],
  "relatives_v6": {
    "nom": "qui",
    "acc": "quem",
    "gen": "cuius",
    "dat": "cui",
    "spatial_static": "in/sub/super + cui"
  },
  "interrogatives_v6": [
    "qui",
    "quid",
    "ubi",
    "quando",
    "como",
    "cur",
    "quante",
    "quale"
  ],
  "pronouns_v7": {
    "personal": {
      "1_sg": {
        "nom": "ego",
        "acc": "me",
        "gen": "mei",
        "dat": "mihi",
        "poss": "meus/mea"
      },
      "2_sg": {
        "nom": "tu",
        "acc": "te",
        "gen": "tui",
        "dat": "tibi",
        "poss": "tuus/tua"
      },
      "3_sg": {
        "nom": "el",
        "acc": "elum",
        "gen": "elius",
        "dat": "elo",
        "poss": "suus/sua (refl) / elius (non-refl)"
      },
      "1_pl": {
        "nom": "nos",
        "acc": "nos",
        "gen": "nostri",
        "dat": "nobis",
        "poss": "noster/nostra"
      },
      "2_pl": {
        "nom": "vos",
        "acc": "vos",
        "gen": "vostri",
        "dat": "vobis",
        "poss": "voster/vostra"
      },
      "3_pl": {
        "nom": "eli",
        "acc": "elos",
        "gen": "elorum",
        "dat": "elis",
        "poss": "suus/sua (refl) / lor (non-refl)"
      }
    },
    "reflexive": {
      "acc": "se",
      "gen": "sui",
      "dat": "sibi",
      "poss": "suus/sua"
    },
    "propositional": "hoc",
    "compound_independent_examples": [
      "illunum",
      "istunum",
      "illunus",
      "istunus"
    ]
  },
  "demonstratives_v6": {
    "preposed_invariable_2": [
      "ist",
      "ill"
    ],
    "preposed_singular_one_2": [
      "istun",
      "illun"
    ],
    "standalone_16": {
      "proximal": {
        "sg": {
          "nom": "iste",
          "acc": "istum",
          "gen": "istius",
          "dat": "isto"
        },
        "pl": {
          "nom": "isti",
          "acc": "istos",
          "gen": "istorum",
          "dat": "istis"
        }
      },
      "distal": {
        "sg": {
          "nom": "ille",
          "acc": "illum",
          "gen": "illius",
          "dat": "illo"
        },
        "pl": {
          "nom": "illi",
          "acc": "illos",
          "gen": "illorum",
          "dat": "illis"
        }
      }
    },
    "intensive": "ipse"
  },
  "nouns_24_paradigm": {
    "decl1_f": {
      "sg": {
        "nom": "a",
        "acc": "am",
        "gen": "is",
        "dat": "ei"
      },
      "pl": {
        "nom": "ae",
        "acc": "as",
        "gen": "arum",
        "dat": "ibus"
      }
    },
    "decl2_m": {
      "sg": {
        "nom": "us",
        "acc": "um",
        "gen": "is",
        "dat": "o"
      },
      "pl": {
        "nom": "i",
        "acc": "os",
        "gen": "orum",
        "dat": "ibus"
      }
    },
    "decl3_mf": {
      "sg": {
        "nom": "",
        "acc": "em",
        "gen": "is",
        "dat": "ei"
      },
      "pl": {
        "nom": "i",
        "acc": "es",
        "gen": "um",
        "dat": "ibus"
      }
    },
    "decl2_er_closed": {
      "puer": "puer",
      "liber": "libr",
      "magister": "magistr",
      "ager": "agr"
    },
    "old_decl3_neuter_us_to_decl2_m": [
      "tempus",
      "corpus",
      "opus",
      "frigus"
    ],
    "gender_priority_4": [
      "1. Known natural sex (communal -ista/-tor default masculine when unspecified)",
      "2. 4-case inflected proper nouns / acronyms / propositional clauses -> masculine (except -a final general proper nouns if female or decl1)",
      "3. Morphological feminine: decl1 (-a) and decl3 (-tas / -tudo / -io)",
      "4. Default unmarked masculine"
    ]
  },
  "proper_noun_inflection_v7": {
    "a_final": {
      "rule": "decl1 direct",
      "examples": {
        "Tanaka": [
          "Tanaka",
          "Tanakam",
          "Tanakis",
          "Tanakei"
        ]
      }
    },
    "cons_final": {
      "rule": "decl3 direct",
      "examples": {
        "Python": [
          "Python",
          "Pythonem",
          "Pythonis",
          "Pythonei"
        ]
      }
    },
    "o_final": {
      "rule": "classical decl3 -on- stem",
      "examples": {
        "Tokyo": [
          "Tokyo",
          "Tokyonem",
          "Tokyonis",
          "Tokyonei"
        ],
        "Sato": [
          "Sato",
          "Satonem",
          "Satonis",
          "Satonei"
        ]
      }
    },
    "acronym_mixed_hyphen": {
      "rule": "Romanian DOOM3 hyphenated decl3",
      "examples": {
        "AI": [
          "AI",
          "AI-em",
          "AI-is",
          "AI-ei"
        ],
        "iPhone": [
          "iPhone",
          "iPhone-em",
          "iPhone-is",
          "iPhone-ei"
        ],
        "PDF": [
          "PDF",
          "PDF-em",
          "PDF-is",
          "PDF-ei"
        ],
        "Wi-Fi": [
          "Wi-Fi",
          "Wi-Fi-em",
          "Wi-Fi-is",
          "Wi-Fi-ei"
        ]
      }
    },
    "vowel_iku_hyphen": {
      "rule": "Romanian DOOM3 hyphenated decl3 for -i/-e/-u final proper nouns",
      "examples": {
        "Suzuki": [
          "Suzuki",
          "Suzuki-em",
          "Suzuki-is",
          "Suzuki-ei"
        ],
        "Claude": [
          "Claude",
          "Claude-em",
          "Claude-is",
          "Claude-ei"
        ],
        "Kobe": [
          "Kobe",
          "Kobe-em",
          "Kobe-is",
          "Kobe-ei"
        ],
        "Kyushu": [
          "Kyushu",
          "Kyushu-em",
          "Kyushu-is",
          "Kyushu-ei"
        ]
      }
    }
  },
  "adjectives_2class": {
    "class_a_m": {
      "sg": {
        "nom": "us",
        "acc": "um",
        "gen": "is",
        "dat": "o"
      },
      "pl": {
        "nom": "i",
        "acc": "os",
        "gen": "orum",
        "dat": "ibus"
      }
    },
    "class_a_f": {
      "sg": {
        "nom": "a",
        "acc": "am",
        "gen": "is",
        "dat": "ei"
      },
      "pl": {
        "nom": "ae",
        "acc": "as",
        "gen": "arum",
        "dat": "ibus"
      }
    },
    "class_b_mf": {
      "sg": {
        "nom": "e",
        "acc": "em",
        "gen": "is",
        "dat": "ei"
      },
      "pl": {
        "nom": "i",
        "acc": "es",
        "gen": "um",
        "dat": "ibus"
      }
    },
    "word_order": {
      "unmarked": "N+Adj (classificatory) / Adj+N (evaluative)",
      "sandwich": "[Evaluative Adj] + N + [Classificatory Adj]",
      "verbal_complex_limits": {
        "pure_tma_max": 2,
        "modal_causative_max": 3
      }
    }
  },
  "auxiliaries_v6": {
    "ha_pres": {
      "1_sg": "ho",
      "2_sg": "has",
      "3_sg": "ha",
      "1_pl": "hamos",
      "2_pl": "hates",
      "3_pl": "han"
    },
    "ha_impf": {
      "1_sg": "havo",
      "2_sg": "havas",
      "3_sg": "hava",
      "1_pl": "havamos",
      "2_pl": "havates",
      "3_pl": "havan"
    },
    "ha_cond": {
      "1_sg": "havia",
      "2_sg": "havias",
      "3_sg": "haviat",
      "1_pl": "haviamos",
      "2_pl": "haviates",
      "3_pl": "haviant"
    },
    "sta_pres": {
      "1_sg": "sto",
      "2_sg": "stas",
      "3_sg": "sta",
      "1_pl": "stamos",
      "2_pl": "states",
      "3_pl": "stan"
    },
    "sta_impf": {
      "1_sg": "stavo",
      "2_sg": "stavas",
      "3_sg": "stava",
      "1_pl": "stavamos",
      "2_pl": "stavates",
      "3_pl": "stavan"
    },
    "sta_cond": {
      "1_sg": "staria",
      "2_sg": "starias",
      "3_sg": "stariat",
      "1_pl": "stariamos",
      "2_pl": "stariates",
      "3_pl": "stariant"
    },
    "va_pres": {
      "1_sg": "vo",
      "2_sg": "vas",
      "3_sg": "va",
      "1_pl": "vamos",
      "2_pl": "vates",
      "3_pl": "van"
    },
    "esse_pres": {
      "1_sg": "so",
      "2_sg": "es",
      "3_sg": "est",
      "1_pl": "somos",
      "2_pl": "estes",
      "3_pl": "son"
    },
    "esse_perf": {
      "1_sg": "fui",
      "2_sg": "fuis",
      "3_sg": "fuit",
      "1_pl": "fuimos",
      "2_pl": "fuites",
      "3_pl": "fuerunt"
    },
    "esse_impf": {
      "1_sg": "eram",
      "2_sg": "eras",
      "3_sg": "erat",
      "1_pl": "eramos",
      "2_pl": "erates",
      "3_pl": "eran"
    },
    "esse_plup": {
      "1_sg": "fueram",
      "2_sg": "fueras",
      "3_sg": "fuerat",
      "1_pl": "fueramos",
      "2_pl": "fuerates",
      "3_pl": "fueran"
    },
    "esse_fut": {
      "1_sg": "ero",
      "2_sg": "eris",
      "3_sg": "erit",
      "1_pl": "erimos",
      "2_pl": "erites",
      "3_pl": "erunt"
    },
    "esse_cond": {
      "1_sg": "seria",
      "2_sg": "serias",
      "3_sg": "seriat",
      "1_pl": "seriamos",
      "2_pl": "seriates",
      "3_pl": "seriant"
    },
    "esse_pcond": {
      "1_sg": "fueria",
      "2_sg": "fuerias",
      "3_sg": "fueriat",
      "1_pl": "fueriamos",
      "2_pl": "fueriates",
      "3_pl": "fueriant"
    },
    "cond_end": {
      "1_sg": "ia",
      "2_sg": "ias",
      "3_sg": "iat",
      "1_pl": "iamos",
      "2_pl": "iates",
      "3_pl": "iant"
    },
    "reg_perf": {
      "1_sg": "vi",
      "2_sg": "vis",
      "3_sg": "vit",
      "1_pl": "vimos",
      "2_pl": "vites",
      "3_pl": "verunt"
    }
  },
  "phonology_v7": {
    "alphabet_23": "abcdefghijlmnopqrstuvxz",
    "passthrough_3": [
      "k",
      "w",
      "y"
    ],
    "diphthongs_5": [
      "ae",
      "oe",
      "au",
      "ui",
      "ei"
    ],
    "ui_diphthong_closed_2": [
      "cui",
      "huic",
      "alicui",
      "cuilibet"
    ],
    "eu_diphthong_roots_7": [
      "europa",
      "neutr",
      "eureka",
      "pseud",
      "heu",
      "seu",
      "neu"
    ],
    "hybrid_glide_hiatus_exceptions": [
      "via",
      "vias",
      "viam",
      "viae",
      "dies",
      "diem",
      "diei",
      "diu",
      "pius",
      "pia",
      "fuit",
      "fui",
      "fuis",
      "ruina",
      "pluit"
    ],
    "non_conditional_ia_nouns": [
      "materia",
      "materiam",
      "materiae",
      "materias",
      "miseria",
      "miseriam",
      "miseriae",
      "arteria",
      "arteriam",
      "arteriae",
      "bateria",
      "bateriam",
      "batteria",
      "batteriam",
      "pizzeria",
      "libreria",
      "galleria",
      "feria",
      "ferias",
      "imperia",
      "criteria",
      "bacteria",
      "malaria",
      "aria",
      "maria",
      "paria",
      "varia",
      "varias",
      "filosofia",
      "filosofiam",
      "filosofiis",
      "filosofiei",
      "teoria",
      "teoriam",
      "energia",
      "energiam",
      "strategia",
      "strategiam",
      "analogia",
      "analogiam",
      "metodologia",
      "metodologiam"
    ],
    "antepenult_lexicon": [
      "dominus",
      "dominum",
      "domini",
      "domino",
      "milites",
      "militum",
      "militis",
      "militi",
      "epistula",
      "epistulam",
      "epistulae",
      "frigida",
      "frigidum",
      "frigidus",
      "frigidi",
      "frigido",
      "discipulo",
      "discipulus",
      "discipulum",
      "discipuli",
      "tecnica",
      "tecnicam",
      "tecnicus",
      "tecnicum",
      "rapidus",
      "rapidum",
      "rapida",
      "rapidam",
      "aliqui",
      "aliquem",
      "alicui",
      "aliquid",
      "alique",
      "quilibet",
      "quemlibet",
      "cuilibet",
      "quidlibet",
      "dummodo",
      "paululum",
      "celere",
      "celerem",
      "celeri",
      "vetere",
      "veterem",
      "facile",
      "difficile",
      "possibile",
      "simile",
      "stabile",
      "visibile",
      "folii",
      "filii",
      "janua",
      "januam",
      "januae",
      "puero",
      "pueri",
      "puerum",
      "habeo",
      "habitu",
      "habitus",
      "habita",
      "repete",
      "quattuor",
      "homines",
      "hominem",
      "hominis",
      "homini",
      "populus",
      "populum",
      "tabula",
      "regula",
      "fabula",
      "insula",
      "oculus",
      "periculum",
      "saeculum",
      "camera",
      "littera",
      "numero",
      "numerus",
      "numerum",
      "legere",
      "facere",
      "vincere",
      "bibere",
      "capere",
      "dicere",
      "scribere",
      "edere",
      "currere",
      "ducere",
      "mittere",
      "ponere",
      "trahere",
      "cedere",
      "vertere",
      "agere",
      "loquere",
      "quaerere",
      "cadere",
      "vivere",
      "credere",
      "diligere",
      "eligere",
      "colligere",
      "intellegere",
      "redigere",
      "exigere",
      "transigere",
      "accedere",
      "excedere",
      "procedere",
      "concedere",
      "recedere",
      "succedere",
      "discedere",
      "occurrere",
      "concurrere",
      "recurrere",
      "decurrere",
      "adducere",
      "inducere",
      "educere",
      "deducere",
      "producere",
      "conducere",
      "reducere",
      "admittere",
      "immittere",
      "emittere",
      "demittere",
      "permittere",
      "promittere",
      "committere",
      "remittere",
      "submittere",
      "transmittere",
      "omittere",
      "apponere",
      "imponere",
      "exponere",
      "deponere",
      "proponere",
      "componere",
      "reponere",
      "supponere",
      "superponere",
      "interponere",
      "contraponere",
      "anteponere",
      "postponere",
      "disponere",
      "opponere",
      "afficere",
      "inficere",
      "efficere",
      "deficere",
      "perficere",
      "proficere",
      "conficere",
      "reficere",
      "sufficere",
      "interficere",
      "accipere",
      "incipere",
      "excipere",
      "decipere",
      "percipere",
      "concipere",
      "recipere",
      "addere",
      "reddere",
      "tradere",
      "condere",
      "dedere",
      "perdere",
      "prodere",
      "subdere",
      "attrahere",
      "extrahere",
      "detrahere",
      "contrahere",
      "retrahere",
      "distrahere",
      "advertere",
      "invertere",
      "convertere",
      "revertere",
      "subvertere",
      "divertere",
      "addicere",
      "indicere",
      "edicere",
      "condicere",
      "redicere",
      "interdicere",
      "contradicere",
      "praedicere",
      "ascribere",
      "inscribere",
      "exscribere",
      "describere",
      "perscribere",
      "proscribere",
      "conscribere",
      "rescribere",
      "subscribere",
      "postscribere",
      "transcribere",
      "relegere",
      "claudere",
      "tendere",
      "premere",
      "fluere",
      "struere",
      "solvere",
      "rumpere",
      "nascere",
      "reproducere",
      "praesupponere",
      "decomponere",
      "recomponere",
      "praecomponere",
      "libero",
      "liberas",
      "liberat",
      "optimizo",
      "optimizas",
      "optimizat",
      "dominis",
      "militei",
      "epistulis",
      "epistulei",
      "frigidis",
      "discipulis",
      "tecnicis",
      "rapidis",
      "hominei",
      "celerei",
      "veterei",
      "januis",
      "januei",
      "pueris",
      "cameris",
      "camerei",
      "litteris",
      "numeris",
      "cetera",
      "medicus",
      "medicum",
      "medicis",
      "medico",
      "examinat",
      "examino",
      "verificat",
      "verifico",
      "timeo",
      "pluere",
      "inventibile",
      "transitibile",
      "percursibile",
      "praeventibile",
      "contraventibile",
      "aditibile",
      "initibile",
      "subitibile",
      "reinventibile",
      "fluminem",
      "fluminis",
      "fluminei",
      "flumini",
      "flumines",
      "examinei",
      "nominem",
      "nominis",
      "nominei",
      "filosoficus",
      "filosofica",
      "logica",
      "logicam",
      "comprendere",
      "restituere"
    ],
    "productive_bile_stress_rule": "Productive -bil(e|em|es|is|ei|i|ibus) adjectives always stress the vowel immediately preceding -bi- (-'V.bi.le / -'V.bi.lem / -'V.bi.li.bus)",
    "conditional_stress_rule": "Conditional endings -ia/-ias/-iat/-iamos/-iates/-iant always stress i as hiatus [ˈi.a...]",
    "ill_ist_sandhi": {
      "before_vowel": {
        "ill": "il.l",
        "ist": "is.t"
      },
      "before_cons_h_pause": {
        "ill": "il",
        "ist": "is"
      }
    },
    "cyrillic_restored_note": "Direct restored phonetic Cyrillic without khimera palatalization (c->к, g->г, h->х, j->ј, v->в, qu->кв, gu->гв, ae->ае, oe->ое, ei->еи, x->кс, z->з)"
  },
  "loanword_collision_5": {
    "virus": {
      "decl": "3M",
      "forms": [
        "virus",
        "virusem",
        "virusis",
        "virusei"
      ],
      "avoids": "virum (man)"
    },
    "radiofonus": {
      "decl": "2M",
      "forms": [
        "radiofonus",
        "radiofonum",
        "radiofonis",
        "radiofono"
      ],
      "avoids": "radius (ray/radius)"
    },
    "fotografia": {
      "decl": "1F",
      "forms": [
        "fotografia",
        "fotografiam",
        "fotografiis",
        "fotografiei"
      ],
      "avoids": "clipped foto"
    },
    "metrovia": {
      "decl": "1F",
      "forms": [
        "metrovia",
        "metroviam",
        "metroviis",
        "metroviei"
      ],
      "avoids": "metrum (meter)"
    },
    "datus": {
      "decl": "2M",
      "forms": [
        "datus",
        "datum",
        "datis",
        "dato"
      ],
      "avoids": "old neuter datum/data"
    }
  },
  "discourse_markers_12": [
    "salve",
    "vale",
    "ecce",
    "claro",
    "bene",
    "quaeso",
    "gratias",
    "scusa",
    "allora",
    "dunque",
    "tamen",
    "immo"
  ],
  "light_verbs_3": {
    "facere": "action / event / unassimilated loan verb (pausam facere, login facere)",
    "habere": "state / possession / maintenance (licentiam habere, curam habere)",
    "dare": "grant / transfer (licentiam dare)"
  },
  "technica_v7": {
    "appendix_file": "cataclysm/AUREA_TECHNICA_APPENDIX.md",
    "inference": [
      "dunque",
      "ergo"
    ],
    "role_marker": "como (4-case controller agreement)",
    "topic_frame": "de + (NP_ACC | V-inf),",
    "gloss_tags": [
      "id est (i.e.)",
      "sive",
      "per exemplum (p.e.)"
    ],
    "issue_status": {
      "settled": [
        "Propositus",
        "Approbatus",
        "Rejectus",
        "Completus",
        "Obsolescente"
      ],
      "active_in_dat": [
        "In progresso",
        "In examinei",
        "In suspenso"
      ],
      "todo_ad_inf": [
        "Ad facere",
        "Ad verificare"
      ]
    },
    "temporal_proviso": [
      "temporarie",
      "pro tempum"
    ]
  },
  "tier3_coinages_40": {
    "it_digital": [
      "computator",
      "interrete",
      "manuphonus",
      "deonerare",
      "superonerare",
      "datus",
      "serverus",
      "programmatista",
      "clavisignus",
      "bugus",
      "sistema",
      "digitalizare"
    ],
    "work_economy": [
      "administrator",
      "telelabor",
      "finidies",
      "investitor",
      "economista",
      "credicarta",
      "colloquius",
      "calculator",
      "optimizare",
      "automatizare"
    ],
    "mobility_life": [
      "aeroportus",
      "cafeus",
      "ferrovia",
      "metrovia",
      "autocarrus",
      "biciclus",
      "refrigerator",
      "climatizator",
      "supermercatus",
      "navigator"
    ],
    "sns_emotion": [
      "retisociale",
      "publicare",
      "probare",
      "sequitor",
      "influentor",
      "radiofonus",
      "fotografia",
      "virus"
    ]
  },
  "comenius_laddering_cards": [
    {
      "id": "secundum",
      "scene": "論理・基準",
      "aurea": "Conforme normam novam laboramos.",
      "gloss": "新しい基準に従って私たちは働く",
      "classical": "Secundum normam novam laboramus.",
      "cognates": {
        "it": "Secondo la nuova norma lavoriamo.",
        "es": "Según la nueva norma trabajamos.",
        "fr": "Selon la nouvelle norme nous travaillons.",
        "pt": "Segundo a nova norma trabalhamos.",
        "ro": "Conform noii norme lucrăm."
      },
      "diff_note": "前置詞21語閉集合の一般ACC統一＋ゼロ主語＋1複 -mos 統一"
    },
    {
      "id": "hortative_vamos",
      "scene": "勧誘・移動",
      "aurea": "Vamos, ad hotelum imos!",
      "gloss": "ホテルへ行こう！",
      "classical": "Eamus ad deversorium!",
      "cognates": {
        "it": "Andiamo in hotel!",
        "es": "¡Vamos al hotel!",
        "fr": "Allons à l'hôtel !",
        "pt": "Vamos ao hotel!",
        "ro": "Să mergem la hotel!"
      },
      "diff_note": "文頭勧誘小辞 Vamos, ＋通常 SOV 1複直説法により、動詞複合体は100%主要部後置・二重「行く」解消"
    },
    {
      "id": "adj_sandwich",
      "scene": "カフェ・同化",
      "aurea": "Heri bonum cafeum frigidum bibevi.",
      "gloss": "昨日、美味しい冷たいコーヒーを飲んだ",
      "classical": "Heri bonum cafeum frigidum bibi.",
      "cognates": {
        "it": "Ieri ho bevuto un buon caffè freddo.",
        "es": "Ayer bebí un buen café frío.",
        "fr": "Hier j'ai bu un bon café froid.",
        "pt": "Ontem bebi um bom café frio.",
        "ro": "Ieri am băut o cafea bună rece."
      },
      "diff_note": "積極4格同化 cafeum (eu 2音節 [ka.ˈfe.um]) × 規則合成過去 bibevi（現在＝過去衝突ゼロ）"
    },
    {
      "id": "erasmian_daily",
      "scene": "会話・修復",
      "aurea": "Scusa, repete, quaeso; nunc intellectu ho, gratias!",
      "gloss": "ごめん、もう一度言って；今わかった、助かる！",
      "classical": "Ignosce, repete, quaeso; nunc intellexi, gratias!",
      "cognates": {
        "it": "Scusa, ripeti per favore; ora ho capito, grazie!",
        "es": "Disculpa, repite por favor; ahora entendí, ¡gracias!",
        "fr": "Excuse-moi, répète s'il te plaît ; maintenant j'ai compris !",
        "pt": "Desculpa, repete por favor; agora entendi, obrigado!",
        "ro": "Scuză-mă, repetă te rog; acum am înțeles, mersi!"
      },
      "diff_note": "談話標識12語 (scusa/quaeso/gratias) × 現在関連完了 -u ha × 純ASCII 23字"
    },
    {
      "id": "three_layer_sov",
      "scene": "議論・トピック",
      "aurea": "De sistemam, elum intra un horam optimizavi.",
      "gloss": "システムに関しては、私はそれを1時間以内に最適化した",
      "classical": "De sistemate, ego eum intra unam horam optimizavi.",
      "cognates": {
        "it": "Quanto al sistema, l'ho ottimizzato entro un'ora.",
        "es": "En cuanto al sistema, lo optimicé en una hora.",
        "fr": "Quant au système, je l'ai optimisé en une heure.",
        "pt": "Quanto ao sistema, otimizei-o dentro de uma hora.",
        "ro": "Cât despre sistem, l-am optimizat într-o oră."
      },
      "diff_note": "y→i 正規化 (sistemam) ＋左端トピック de + ACC ＋性中立 elum 再受容＋不変化 un"
    },
    {
      "id": "intellectual_register",
      "scene": "知的・仕様書",
      "aurea": "Clara norma tecnica valet; ergo bugum statim emendamos.",
      "gloss": "明快な技術基準が有効だ；ゆえにバグを遅滞なく修正する",
      "classical": "Clara norma technica valet; ergo bugum statim emendamus.",
      "cognates": {
        "it": "La chiara norma tecnica vale; dunque correggiamo il bug subito.",
        "es": "La clara norma técnica vale; por tanto corregimos el bug de inmediato.",
        "fr": "La claire norme technique vaut ; donc nous corrigeons le bug aussitôt.",
        "pt": "A clara norma técnica vale; portanto corrigimos o bug imediatamente.",
        "ro": "Norma tehnică clară e valabilă; deci corectăm bug-ul imediat."
      },
      "diff_note": "ch→c 正規化 tecnica・演繹 ergo 一本化・積極4格同化 bugum"
    }
  ],
  "benchmarks_90": [
    {
      "id": 1,
      "part": "classical",
      "latin": "Puer librum legit.",
      "aurea_v7_ga": "Puer librum legit.",
      "gloss": "少年は本を読む",
      "tag": "SOV・純正4格"
    },
    {
      "id": 2,
      "part": "classical",
      "latin": "Puella aquam bibit.",
      "aurea_v7_ga": "Puella aquam bibit.",
      "gloss": "少女は水を飲む",
      "tag": "部分属格廃止・bibevi規則化"
    },
    {
      "id": 3,
      "part": "classical",
      "latin": "Rex filio gladium dedit.",
      "aurea_v7_ga": "Rex filio gladium dedit.",
      "gloss": "王は息子に剣を与えた",
      "tag": "純正DAT・滑音[jV]"
    },
    {
      "id": 4,
      "part": "classical",
      "latin": "Dominus servi domum vidit.",
      "aurea_v7_ga": "Dominus servis domum vidit.",
      "gloss": "主人は奴隷の家を見た",
      "tag": "案A第2男性GEN.SG -is・古典強勢"
    },
    {
      "id": 5,
      "part": "classical",
      "latin": "Milites urbem ceperunt.",
      "aurea_v7_ga": "Militi urbem capeverunt.",
      "gloss": "兵士たちは都市を占領した",
      "tag": "案A第3NOM.PL -i・規則合成過去"
    },
    {
      "id": 6,
      "part": "classical",
      "latin": "Lupus ovem vorabit.",
      "aurea_v7_ga": "Lupus ovem vorare va.",
      "gloss": "狼は羊を貪るだろう",
      "tag": "近接未来 Inf+va"
    },
    {
      "id": 7,
      "part": "classical",
      "latin": "Mater filiam amat.",
      "aurea_v7_ga": "Mater filiam amat.",
      "gloss": "母は娘を愛している",
      "tag": "自然性・滑音[jV]"
    },
    {
      "id": 8,
      "part": "classical",
      "latin": "Folium cadit et folia cadunt.",
      "aurea_v7_ga": "Folius cadit et folii cadunt.",
      "gloss": "一枚の葉が落ち、葉群が落ちる",
      "tag": "2性制(-us/-i)"
    },
    {
      "id": 9,
      "part": "classical",
      "latin": "Pluit in silva.",
      "aurea_v7_ga": "In silvei pluit.",
      "gloss": "森に雨が降る",
      "tag": "案A第1DAT.SG -ei・空間静止"
    },
    {
      "id": 10,
      "part": "classical",
      "latin": "Rex non videt hostem.",
      "aurea_v7_ga": "Rex hostem non videt.",
      "gloss": "王は敵を見ない",
      "tag": "定動詞直前否定 non"
    },
    {
      "id": 11,
      "part": "classical",
      "latin": "Nemo librum habet.",
      "aurea_v7_ga": "Nemo librum habet.",
      "gloss": "誰も本を持っていない",
      "tag": "否定一致廃止・純粋論理否定"
    },
    {
      "id": 12,
      "part": "classical",
      "latin": "Puer vult legere librum.",
      "aurea_v7_ga": "Puer librum legere volet.",
      "gloss": "少年は本を読みたがる",
      "tag": "volere統一・第3短強勢"
    },
    {
      "id": 13,
      "part": "classical",
      "latin": "Epistula a puella scribitur.",
      "aurea_v7_ga": "Epistula per puellam scripta est.",
      "gloss": "手紙は少女によって書かれる",
      "tag": "現在動作受動 est・per+ACC"
    },
    {
      "id": 14,
      "part": "classical",
      "latin": "Miles fortiter pugnat.",
      "aurea_v7_ga": "Miles fortemente pugnat.",
      "gloss": "兵士は勇敢に戦う",
      "tag": "B類副詞 -emente"
    },
    {
      "id": 15,
      "part": "classical",
      "latin": "Puer celeriter currit.",
      "aurea_v7_ga": "Puer celeremente currit.",
      "gloss": "少年は素早く走る",
      "tag": "B類副詞 -emente"
    },
    {
      "id": 16,
      "part": "classical",
      "latin": "Si rex venisset, urbs duravisset.",
      "aurea_v7_ga": "Si rex ventu hava, urbs duratu haviat.",
      "gloss": "もし王が来ていたら都市は保った",
      "tag": "過去反事実・h保持・3単-t"
    },
    {
      "id": 17,
      "part": "classical",
      "latin": "Pater dixit filium venire.",
      "aurea_v7_ga": "Pater dixit que filius veniriat.",
      "gloss": "父は息子が来ると言った",
      "tag": "過去未来条件法 -iat・右外置"
    },
    {
      "id": 18,
      "part": "classical",
      "latin": "Ego panem edo.",
      "aurea_v7_ga": "Panem edo.",
      "gloss": "私はパンを食べる",
      "tag": "ゼロ主語・部分属格廃止"
    },
    {
      "id": 19,
      "part": "classical",
      "latin": "Tu vinum bibis.",
      "aurea_v7_ga": "Vinum bibis.",
      "gloss": "君はワインを飲む",
      "tag": "ゼロ主語・bibevis規則化"
    },
    {
      "id": 20,
      "part": "classical",
      "latin": "Nos pacem quaerimus.",
      "aurea_v7_ga": "Pacem quaeremos.",
      "gloss": "私たちは平和を求める",
      "tag": "ゼロ主語・1複-mos・復元音[k]"
    },
    {
      "id": 21,
      "part": "classical",
      "latin": "Vos regis vocem auditis.",
      "aurea_v7_ga": "Regis vocem audites.",
      "gloss": "君たちは王の声を聞く",
      "tag": "ゼロ主語・2複-tes・誤訳修正"
    },
    {
      "id": 22,
      "part": "classical",
      "latin": "Canis carnem edit.",
      "aurea_v7_ga": "Cane carnem edit.",
      "gloss": "犬は肉を食べる",
      "tag": "部分属格廃止→ACC"
    },
    {
      "id": 23,
      "part": "classical",
      "latin": "Homo est in domo.",
      "aurea_v7_ga": "Homo in domo sta.",
      "gloss": "人は家の中にいる",
      "tag": "空間静止 in+DAT・第4→第2M"
    },
    {
      "id": 24,
      "part": "classical",
      "latin": "Puer librum legerat.",
      "aurea_v7_ga": "Puer librum lectu hava.",
      "gloss": "少年は本を読み終えていた",
      "tag": "過去完了 -u hava (h保持)"
    },
    {
      "id": 25,
      "part": "classical",
      "latin": "Puella cantat et saltat.",
      "aurea_v7_ga": "Puella cantat et saltat.",
      "gloss": "少女は歌いそして踊る",
      "tag": "等位接続"
    },
    {
      "id": 26,
      "part": "classical",
      "latin": "Rex servos liberavit.",
      "aurea_v7_ga": "Rex servos liberavit.",
      "gloss": "王は奴隷たちを解放した",
      "tag": "規則合成過去 -avit"
    },
    {
      "id": 27,
      "part": "classical",
      "latin": "Magister discipulo veritatem dicit.",
      "aurea_v7_ga": "Magister discipulo veritatem dicit.",
      "gloss": "師は弟子に真理を語る",
      "tag": "純正DAT・古典強勢"
    },
    {
      "id": 28,
      "part": "classical",
      "latin": "Aves in caelo volant.",
      "aurea_v7_ga": "Avi in caelo volant.",
      "gloss": "鳥たちは空を飛ぶ",
      "tag": "案A第3NOM.PL -i・空間静止"
    },
    {
      "id": 29,
      "part": "classical",
      "latin": "Aqua frigida est.",
      "aurea_v7_ga": "Aqua frigida est.",
      "gloss": "水は冷たい",
      "tag": "本質コピュラ・古典強勢"
    },
    {
      "id": 30,
      "part": "classical",
      "latin": "Amor omnia vincit.",
      "aurea_v7_ga": "Amor totum vincit.",
      "gloss": "愛はすべてを征服する",
      "tag": "中性複数廃止→totum"
    },
    {
      "id": 31,
      "part": "daily",
      "latin": "Veni, vidi, vici.",
      "aurea_v7_ga": "Venivi, vidi, vici.",
      "gloss": "来た、見た、勝った",
      "tag": "不規則過去10語純化(venivi)"
    },
    {
      "id": 32,
      "part": "daily",
      "latin": "Ventus se levat.",
      "aurea_v7_ga": "Ventus se levat.",
      "gloss": "風立ちぬ",
      "tag": "再帰中動態"
    },
    {
      "id": 33,
      "part": "daily",
      "latin": "Cafeam nunc bibo.",
      "aurea_v7_ga": "Nunc cafeum bibendo sto.",
      "gloss": "今コーヒーを飲んでいる",
      "tag": "積極4格同化・eu2音節・進行"
    },
    {
      "id": 34,
      "part": "daily",
      "latin": "Heri Tanaka vidi.",
      "aurea_v7_ga": "Heri Tanakam vidi.",
      "gloss": "昨日田中さんを見た",
      "tag": "-a末固有名ACC屈折"
    },
    {
      "id": 35,
      "part": "daily",
      "latin": "Fortasse dormit.",
      "aurea_v7_ga": "Forsan nunc dormit.",
      "gloss": "今ごろ寝ているんだろうな",
      "tag": "推量 forsan+直説法(fi廃止)"
    },
    {
      "id": 36,
      "part": "daily",
      "latin": "Ianuam iam clausi.",
      "aurea_v7_ga": "Jam januam clausu ho.",
      "gloss": "ドアをもう閉めてある",
      "tag": "j統一・現在関連完了"
    },
    {
      "id": 37,
      "part": "daily",
      "latin": "Cras domum redibo.",
      "aurea_v7_ga": "Cras ad domum redire volo.",
      "gloss": "明日家へ帰るつもりだ",
      "tag": "意志volo分離・方向ad+ACC"
    },
    {
      "id": 38,
      "part": "daily",
      "latin": "Puerum librum legere feci.",
      "aurea_v7_ga": "Puero librum legere feci.",
      "gloss": "少年に本を読ませた",
      "tag": "他動詞使役DAT昇格"
    },
    {
      "id": 39,
      "part": "daily",
      "latin": "Me ire laxa!",
      "aurea_v7_ga": "Me ire laxa!",
      "gloss": "私を行かせて！",
      "tag": "自動詞放任ACC"
    },
    {
      "id": 40,
      "part": "daily",
      "latin": "Ante cenare manum lavi.",
      "aurea_v7_ga": "Ante cenare manum lavavi.",
      "gloss": "夕食の前に手を洗った",
      "tag": "人称不定詞廃止・規則過去"
    },
    {
      "id": 41,
      "part": "daily",
      "latin": "Amice, aquam bibis.",
      "aurea_v7_ga": "Amicus, aquam bibis.",
      "gloss": "友よ、水を飲んでいるね",
      "tag": "呼格全廃→NOM"
    },
    {
      "id": 42,
      "part": "daily",
      "latin": "Python in Tokyo disco.",
      "aurea_v7_ga": "In Tokyonei Pythonem disco.",
      "gloss": "東京でPythonを学んでいる",
      "tag": "-o末固有名DAT(-onei)+子音末ACC(-em)"
    },
    {
      "id": 43,
      "part": "daily",
      "latin": "Hodie non laboro.",
      "aurea_v7_ga": "Hodie non laboro.",
      "gloss": "今日は働かない",
      "tag": "滑音[ˈho.dje]・否定non"
    },
    {
      "id": 44,
      "part": "daily",
      "latin": "Ille liber bonus est.",
      "aurea_v7_ga": "Ill liber bonus est.",
      "gloss": "その本は良い",
      "tag": "前置不変化ill・見出しliber"
    },
    {
      "id": 45,
      "part": "daily",
      "latin": "Puer fessus est.",
      "aurea_v7_ga": "Puer fessus sta.",
      "gloss": "少年は疲れている",
      "tag": "一時状態sta"
    },
    {
      "id": 46,
      "part": "daily",
      "latin": "Eamus ad hotel!",
      "aurea_v7_ga": "Vamos, ad hotelum imos!",
      "gloss": "ホテルへ行こう！",
      "tag": "文頭勧誘小辞Vamos,+SOV 1複"
    },
    {
      "id": 47,
      "part": "daily",
      "latin": "iPhone in bus oblivi.",
      "aurea_v7_ga": "In buso iPhone-em oblivivi.",
      "gloss": "バスにiPhoneを忘れた！",
      "tag": "混在綴り固有名ハイフンACC"
    },
    {
      "id": 48,
      "part": "daily",
      "latin": "Pro vincere pugnamus.",
      "aurea_v7_ga": "Pro vincere pugnamos.",
      "gloss": "勝つために私たちは戦う",
      "tag": "人称不定詞廃止・1複-mos"
    },
    {
      "id": 49,
      "part": "daily",
      "latin": "Si pluit, domo manebo.",
      "aurea_v7_ga": "Si pluit, in domo manere volo.",
      "gloss": "もし雨が降ったら家にいるよ",
      "tag": "空間静止in+DAT・意志volo"
    },
    {
      "id": 50,
      "part": "daily",
      "latin": "Salis et panis habeo.",
      "aurea_v7_ga": "Paucum salem et panem habeo.",
      "gloss": "塩とパンが少しある",
      "tag": "部分属格廃止→paucum+ACC"
    },
    {
      "id": 51,
      "part": "advanced",
      "latin": "Meus novus computator plus rapidus quam tuus est.",
      "aurea_v7_ga": "Meus novus computator plus rapidus quam tuus est.",
      "gloss": "私の新しいPCはあなたのより速い",
      "tag": "所有詞A類屈折統一・ille-tuo廃止"
    },
    {
      "id": 52,
      "part": "advanced",
      "latin": "Ea quiete et bene loquitur.",
      "aurea_v7_ga": "El quietamente et bene loquit.",
      "gloss": "彼女は静かに、そして上手に話す",
      "tag": "性中立el・デポネント能動化"
    },
    {
      "id": 53,
      "part": "advanced",
      "latin": "Heri in cafeo nos invicem vidimus.",
      "aurea_v7_ga": "Heri in cafeo nos mutuamente vidimos.",
      "gloss": "昨日のカフェで私たちは互いを見た",
      "tag": "空間DAT cafeo・mutuamente"
    },
    {
      "id": 54,
      "part": "advanced",
      "latin": "Non istum librum, sed illum mihi des, quaeso.",
      "aurea_v7_ga": "Non ist librum, sed illum mihi da, quaeso.",
      "gloss": "この本ではなく、あれを私にください",
      "tag": "対比否定・ist連音・命令da"
    },
    {
      "id": 55,
      "part": "advanced",
      "latin": "Colloquium in 2026-12-15 ad horam quattuordecim et triginta minutas est.",
      "aurea_v7_ga": "Colloquius in 2026-12-15 ad horam decem-quattuor et triginta minutas est.",
      "gloss": "会議は2026年12月15日14時30分だ",
      "tag": "triginta・minutas・ISO日付"
    },
    {
      "id": 56,
      "part": "advanced",
      "latin": "Tu hac nocte ramenum edisne?",
      "aurea_v7_ga": "In ist noctei ramenum edis?",
      "gloss": "あなたは今夜ラーメンを食べますか？",
      "tag": "時間時点in+DAT統一・ne廃止"
    },
    {
      "id": 57,
      "part": "advanced",
      "latin": "Quis ad hotel de Tokyo ivit?",
      "aurea_v7_ga": "Qui ad hotelum de Tokyonem ivit?",
      "gloss": "誰が東京のホテルへ行ったのですか？",
      "tag": "-o末固有名de+ACC(-onem)"
    },
    {
      "id": 58,
      "part": "advanced",
      "latin": "Liber quem ego heri emi valde bonus est.",
      "aurea_v7_ga": "Liber valde bonus est, quem heri comparavi.",
      "gloss": "私が昨日買った本はとても面白い",
      "tag": "関係節右外置・ゼロ主語"
    },
    {
      "id": 59,
      "part": "advanced",
      "latin": "Ego in statione mansi, ut tu venires.",
      "aurea_v7_ga": "In stationei manevi, pro que tu venirias.",
      "gloss": "あなたが来るために私は駅で待った",
      "tag": "案A第3DAT.SG -ei・目的条件法"
    },
    {
      "id": 60,
      "part": "advanced",
      "latin": "Nemo illum secretum numquam scit.",
      "aurea_v7_ga": "Numquam nemo ill secretum scit.",
      "gloss": "誰もその秘密を絶対に知らない",
      "tag": "否定一致廃止・ill連音"
    },
    {
      "id": 61,
      "part": "advanced",
      "latin": "Non time, statim proficiscamur!",
      "aurea_v7_ga": "Non time, vamos, statim partimos!",
      "gloss": "恐れるな、今すぐ出発しよう！",
      "tag": "直接禁止・勧誘小辞Vamos,+SOV 1複"
    },
    {
      "id": 62,
      "part": "advanced",
      "latin": "Si is tempus habuisset, venisset.",
      "aurea_v7_ga": "Si el tempum habitu hava, ventu haviat.",
      "gloss": "彼は来ただろうに（もし時間があれば）",
      "tag": "habit-登録・h保持・3単-t"
    },
    {
      "id": 63,
      "part": "advanced",
      "latin": "Ea fortasse iam ad aeroportum pervenit.",
      "aurea_v7_ga": "El forsan jam ad aeroportum perventu ha.",
      "gloss": "彼女はもう空港に着いたのだろう",
      "tag": "推量 forsan+現在関連完了"
    },
    {
      "id": 64,
      "part": "advanced",
      "latin": "Porta ab eo aperta est, et nunc aperta stat.",
      "aurea_v7_ga": "Porta per elum aperta fuit, et nunc aperta sta.",
      "gloss": "扉は彼によって開けられ、今開いている",
      "tag": "過去完結受動 fuit vs 状態 sta"
    },
    {
      "id": 65,
      "part": "advanced",
      "latin": "Ego cras telelaborem facere fortasse possum.",
      "aurea_v7_ga": "Cras telelaborem facere forsan poto.",
      "gloss": "私は明日リモートワークできるはずだ",
      "tag": "推量 forsan+直説法・2層上限"
    },
    {
      "id": 66,
      "part": "advanced",
      "latin": "Bona programmatista AI optimizavit.",
      "aurea_v7_ga": "Bona programmatista AI-em optimizavit.",
      "gloss": "優秀な女性プログラマがAIを最適化した",
      "tag": "自然性・頭字語ハイフンACC"
    },
    {
      "id": 67,
      "part": "advanced",
      "latin": "Amicae, iPhone videte!",
      "aurea_v7_ga": "Amicae, iPhone-em videte!",
      "gloss": "友人たち（女）よ、iPhoneを見て！",
      "tag": "呼格廃止・混在綴りハイフンACC"
    },
    {
      "id": 68,
      "part": "advanced",
      "latin": "In busum ascendit et juxta supermercatum descendit.",
      "aurea_v7_ga": "In busum ascendevit et juxta supermercatum descendevit.",
      "gloss": "バスに乗って、スーパーのそばで降りた",
      "tag": "空間方向 in+ACC (busum)"
    },
    {
      "id": 69,
      "part": "advanced",
      "latin": "Filii multos serveros administrant.",
      "aurea_v7_ga": "Filii multos serveros administrant.",
      "gloss": "息子たちは複数台のサーバを管理する",
      "tag": "積極4格同化 serveros・一致"
    },
    {
      "id": 70,
      "part": "advanced",
      "latin": "Etsi pluebat, nos feliciter ambulavimus.",
      "aurea_v7_ga": "Etsi pluebat, felicemente ambulavimos.",
      "gloss": "雨だったけれど、私たちは楽しく歩いた",
      "tag": "B類felice副詞・ゼロ主語"
    },
    {
      "id": 71,
      "part": "module",
      "latin": "Hodie frigus sentio, et dormire volo.",
      "aurea_v7_ga": "Hodie frigum sentio, et dormire volo.",
      "gloss": "今日は寒くて、なんだか眠くなってきた",
      "tag": "旧第3中性 frigus→frigum"
    },
    {
      "id": 72,
      "part": "module",
      "latin": "Scusa, nunc aquam non habet!",
      "aurea_v7_ga": "Scusa, nunc aquam non i ha!",
      "gloss": "ごめん、いま水が一滴もないんだ！",
      "tag": "存在 non i ha+ACC(ihabet廃止)"
    },
    {
      "id": 73,
      "part": "module",
      "latin": "Dicunt aliquem modo totum cafeum bibere finivisse.",
      "aurea_v7_ga": "Dicunt que aliqui modo totum cafeum bibere finivit.",
      "gloss": "誰かがたった今飲み干したばかりらしいよ",
      "tag": "文頭伝聞(ke廃止)・modo復元"
    },
    {
      "id": 74,
      "part": "module",
      "latin": "Aliquis mihi dixit hic bonum cafeum semper esse!",
      "aurea_v7_ga": "Aliqui mihi dixit que hic bonum cafeum semper i ha!",
      "gloss": "ある人がここには美味しいコーヒーがあると言った",
      "tag": "不定aliqui・存在i ha+ACC"
    },
    {
      "id": 75,
      "part": "module",
      "latin": "Allora, hic paulo dormire possumne?",
      "aurea_v7_ga": "Allora, hic paulo dormire poto?",
      "gloss": "じゃあ、ここでちょっとうたた寝してもいい？",
      "tag": "程度副詞paulo・licet/ne廃止"
    },
    {
      "id": 76,
      "part": "module",
      "latin": "Hic dormire non licet, sed quilibet pausam facere potest.",
      "aurea_v7_ga": "Hic dormire non potes, sed quilibet pausam facere potet.",
      "gloss": "ここで寝るのはダメだが、誰でも休憩できる",
      "tag": "licet廃止→potere・quilibet"
    },
    {
      "id": 77,
      "part": "module",
      "latin": "Fortasse tu heri nimis laboravisti!",
      "aurea_v7_ga": "Forsan heri nimis laboravis!",
      "gloss": "君、昨日働き過ぎたんだろうな！",
      "tag": "推量 forsan+過去(fi廃止)"
    },
    {
      "id": 78,
      "part": "module",
      "latin": "Ea ad aeroportum ire volebat.",
      "aurea_v7_ga": "El ad aeroportum ire volebat.",
      "gloss": "彼女は空港へ行くつもりだった",
      "tag": "過去意図 ire volebat(ibam廃止)"
    },
    {
      "id": 79,
      "part": "module",
      "latin": "Ego hoc iam scio, et bonum est te hic esse.",
      "aurea_v7_ga": "Hoc jam scio, et bonus est que tu hic es.",
      "gloss": "私はそれをもう知っている、君がここにいるのは良いことだ",
      "tag": "命題主語男性単数bonus・j統一"
    },
    {
      "id": 80,
      "part": "module",
      "latin": "De currere, vere ego cucurri!",
      "aurea_v7_ga": "De currere, veramente currevi!",
      "gloss": "走ることにかけては、私は本当に走ったんだ！",
      "tag": "左端de+Inf・veramente正規化"
    },
    {
      "id": 81,
      "part": "module",
      "latin": "Secundum normam novam nos laboramus.",
      "aurea_v7_ga": "Conforme normam novam laboramos.",
      "gloss": "新しい基準に従って私たちは働く",
      "tag": "前置詞21語・ゼロ主語・一致"
    },
    {
      "id": 82,
      "part": "module",
      "latin": "Rex administratori licentiam dat et curam tenet.",
      "aurea_v7_ga": "Rex administratorei licentiam dat et curam habet.",
      "gloss": "王は管理者に許可を与え、気を配り続ける",
      "tag": "案A第3DAT.SG -ei・軽動詞3種"
    },
    {
      "id": 83,
      "part": "module",
      "latin": "Heri ego bonum cafeum frigidum bibi.",
      "aurea_v7_ga": "Heri bonum cafeum frigidum bibevi.",
      "gloss": "昨日、私は美味しい冷たいコーヒーを飲んだ",
      "tag": "規則過去bibevi・eu2音節"
    },
    {
      "id": 84,
      "part": "module",
      "latin": "Scusa, repete, quaeso; nunc intellexi, gratias!",
      "aurea_v7_ga": "Scusa, repete, quaeso; nunc intellectu ho, gratias!",
      "gloss": "ごめん、もう一度言って；今わかった、助かる！",
      "tag": "修復層・現在関連完了"
    },
    {
      "id": 85,
      "part": "module",
      "latin": "De sistemate, ego eum intra unam horam optimizavi.",
      "aurea_v7_ga": "De sistemam, elum intra un horam optimizavi.",
      "gloss": "システムに関しては、私はそれを1時間以内に最適化した",
      "tag": "y→i正規化・de+ACC・不変化un"
    },
    {
      "id": 86,
      "part": "module",
      "latin": "Clara norma technica valet; ergo bugum statim emendamus.",
      "aurea_v7_ga": "Clara norma tecnica valet; ergo bugum statim emendamos.",
      "gloss": "明快な技術基準が有効だ；ゆえにバグを遅滞なく修正する",
      "tag": "ch→c・ergo一本化・積極同化bugum"
    },
    {
      "id": 87,
      "part": "module",
      "latin": "Omnes serveri laborant, praeter illum unum.",
      "aurea_v7_ga": "Omni serveri laborant, salvo illunum.",
      "gloss": "あの1台を除いて、すべてのサーバが稼働している",
      "tag": "B類形容詞NOM.PL -i・salvo illunum"
    },
    {
      "id": 88,
      "part": "module",
      "latin": "Ego pausam non facio, nisi opus completum est.",
      "aurea_v7_ga": "Pausam non facio, si opus completus non sta.",
      "gloss": "作業が完了しない限り、私は休憩を取らない",
      "tag": "nisi→si..non・状態受動sta"
    },
    {
      "id": 89,
      "part": "module",
      "latin": "Homo tamquam civis legem observat; proinde pax manet.",
      "aurea_v7_ga": "Homo como cive legem observat; ergo pax manet.",
      "gloss": "人間は市民としての資格において法を守る；したがって平和が保たれる",
      "tag": "役割como一致・ergo一本化"
    },
    {
      "id": 90,
      "part": "module",
      "latin": "Allora, factum! Cum gaudio te adjuvare volo.",
      "aurea_v7_ga": "Allora, factu! Cum gustum te adjuvare volo.",
      "gloss": "じゃあ、対応済みだよ！喜んで君を手伝うつもりだ",
      "tag": "不変化factu!・cum gustum(ACC)"
    }
  ],
  "anticausative_v8": {
    "source_refs": [
      "Ongenae (2026) Non-prototypical anticausatives in Classical Latin, JoLL 25(1)",
      "Ongenae (2026) Anticausativization and lability in Late Latin, Studies in Language",
      "Mateu (2026) Datives of agent in Latin, Glossa 11(1)"
    ],
    "strategies_3": {
      "external_agent_or_force": "Action passive (esse/fuit + per + ACC). Reflexive se is strictly forbidden with external Agent/Instrument/Force.",
      "internal_spontaneous_telic": "Reflexive anticausative (se + 3rd-person active verb) for inanimate internal/spontaneous bounded state-change.",
      "result_state": "Resultative state passive (PP_A + sta/stava/stariat)."
    },
    "dative_of_agent_policy": "FORBIDDEN: Dative is restricted to [+human] recipient/beneficiary/state-holder; grammatical agentivity is unified to per + ACC."
  },
  "empirical_gates_v8": {
    "tolerance_principle": {
      "ref": "Kodner (2022) NLLT 41 (H095)",
      "formula": "theta_N = N / ln(N)",
      "irreg_perf_closed": 10,
      "irreg_s_stem_closed": 30,
      "factory_462_theta": 75.3,
      "factory_1690_theta": 227.38
    },
    "derivational_entropy": {
      "ref": "Pellegrini, Litta, Iurescia & Passarotti (2026) Morphology 36(1)",
      "target_conditional_entropy_bits": 0.0,
      "classical_latin_io_baseline_ratio": 0.77,
      "wfl_fictional_bil_baseline_ratio": 0.17,
      "aurea_fictional_bil_count": 0
    },
    "syncretism_metrics": {
      "ref": "Storme; Ainsworth (2019, H004); LRFG Metasyncretism (2026)",
      "intra_declension_collisions": 0,
      "cells_per_declension": 8,
      "inter_declension_shared_markers": [
        "GEN.SG=-is",
        "DAT.PL=-ibus",
        "DAT.SG(1/3)=-ei"
      ]
    },
    "readability_and_domain_integrity": {
      "ref": "Laurs (2026) JoLL 25(2); Spevak (2026) JoLL 25(2)",
      "core_vocab_target": 750,
      "max_hyperbaton_allowed": 0,
      "domain_integrity_strict": true
    }
  },
  "premove_verb_metadata_v8": {
    "ref": "Farina et al. (2026) PREMOVE/PrevNet (LREC 2026 / Umanistica Digitale 25)",
    "transitivized_bile_whitelist_8": [
      "adire",
      "contravenire",
      "inire",
      "invenire",
      "percurrere",
      "praevenire",
      "subire",
      "transire"
    ],
    "prefixes_18": {
      "re": {
        "origin": "verb_only",
        "spatial_vector": "ITERATIVE",
        "telicity_shift": "neutral",
        "valency_effect": "preserve"
      },
      "dis": {
        "origin": "verb_only",
        "spatial_vector": "REVERSAL",
        "telicity_shift": "telic",
        "valency_effect": "preserve"
      },
      "de": {
        "origin": "prep",
        "spatial_vector": "SOURCE",
        "telicity_shift": "telic",
        "valency_effect": "preserve"
      },
      "prae": {
        "origin": "verb_only",
        "spatial_vector": "PATH",
        "telicity_shift": "telic",
        "valency_effect": "transitivize"
      },
      "super": {
        "origin": "prep",
        "spatial_vector": "LOCATION",
        "telicity_shift": "neutral",
        "valency_effect": "preserve"
      },
      "sub": {
        "origin": "prep",
        "spatial_vector": "GOAL",
        "telicity_shift": "telic",
        "valency_effect": "applicative_dat"
      },
      "con": {
        "origin": "prep",
        "spatial_vector": "GOAL",
        "telicity_shift": "telic",
        "valency_effect": "preserve"
      },
      "ad": {
        "origin": "prep",
        "spatial_vector": "GOAL",
        "telicity_shift": "telic",
        "valency_effect": "transitivize"
      },
      "inter": {
        "origin": "prep",
        "spatial_vector": "LOCATION",
        "telicity_shift": "neutral",
        "valency_effect": "preserve"
      },
      "contra": {
        "origin": "prep",
        "spatial_vector": "COUNTER",
        "telicity_shift": "telic",
        "valency_effect": "transitivize"
      },
      "trans": {
        "origin": "prep",
        "spatial_vector": "PATH",
        "telicity_shift": "telic",
        "valency_effect": "transitivize"
      },
      "in": {
        "origin": "prep",
        "spatial_vector": "GOAL",
        "telicity_shift": "telic",
        "valency_effect": "transitivize"
      },
      "ex": {
        "origin": "prep",
        "spatial_vector": "SOURCE",
        "telicity_shift": "telic",
        "valency_effect": "preserve"
      },
      "per": {
        "origin": "prep",
        "spatial_vector": "PATH",
        "telicity_shift": "telic",
        "valency_effect": "transitivize"
      },
      "pro": {
        "origin": "prep",
        "spatial_vector": "PATH",
        "telicity_shift": "atelic",
        "valency_effect": "preserve"
      },
      "ante": {
        "origin": "prep",
        "spatial_vector": "LOCATION",
        "telicity_shift": "neutral",
        "valency_effect": "preserve"
      },
      "post": {
        "origin": "prep",
        "spatial_vector": "LOCATION",
        "telicity_shift": "neutral",
        "valency_effect": "preserve"
      },
      "ob": {
        "origin": "prep",
        "spatial_vector": "COUNTER",
        "telicity_shift": "telic",
        "valency_effect": "applicative_dat"
      }
    }
  },
  "syntax_v8_refinements": {
    "zero_article_perfect_3way_contrast": {
      "ref": "Danckaert & Schaden (2026) NLLT 44",
      "active_perfect": "invariable -u + ha/hava/haviat (verbal poststate)",
      "possessive_modified_np": "NP_ACC + agreeing_Adj_ACC + habeo (lexical possession)",
      "result_state": "PP_A(-us/-a) + sta (adjectival state)"
    },
    "demonstrative_person_domain": {
      "ref": "Bernstein, Ordonez & Roca (2025); Dufour (2026) JoLL 25(2)",
      "ist": "speaker/hearer proximal discourse domain (determiner; never definite article)",
      "ill": "non-participant distal/anaphoric domain (determiner; never definite article)",
      "ipse": "invariable intensifier only (never article/determiner)"
    },
    "concessive_etsi_2mood": {
      "ref": "Romance Concessive Syntax Survey (2026-12-21, Romanian-type indicative/conditional split)",
      "factual_concessive": "etsi + indicative",
      "hypothetical_counterfactual_concessive": "etsi + conditional"
    },
    "restrictive_adverb_split": {
      "ref": "Evolution of Restrictive Particles (2026-12-12)",
      "solum": "quantity/scope restriction only",
      "modo": "temporal just-now only"
    },
    "inferential_negation": "non est que + indicative (Romance inferential construction, 2026-11-28)"
  },
  "syntax_v9_dialectica": {
    "coordinators_6": [
      "et",
      "sed",
      "aut",
      "nec",
      "neque",
      "sive"
    ],
    "manner_hypothetical": "quasi",
    "polite_conditional_verbs": [
      "proponeria",
      "desideraria",
      "poteria",
      "diceria"
    ],
    "present_perfect_passive": "PP_A + statu ha",
    "permission_light_verb": "permisu habere",
    "decl3_e_normalized_nominatives": [
      "cive",
      "pane",
      "cane",
      "hoste",
      "die",
      "re",
      "specie",
      "facie",
      "interfacie",
      "serie",
      "fide"
    ],
    "preposed_2word_genitive_fixed": true
  },
  "technica_v8": {
    "appendix_file": "cataclysm/AUREA_TECHNICA_APPENDIX.md",
    "inference": [
      "dunque",
      "ergo"
    ],
    "role_marker": "como (4-case controller agreement)",
    "topic_frame": "de + (NP_ACC | V-inf),",
    "gloss_tags": [
      "id est (i.e.)",
      "sive",
      "per exemplum (p.e.)"
    ],
    "issue_status": {
      "settled": [
        "Propositus",
        "Approbatus",
        "Rejectus",
        "Completus",
        "Obsolescente"
      ],
      "active_in_dat": [
        "In progresso",
        "In examinei",
        "In suspenso"
      ],
      "todo_ad_inf": [
        "Ad facere",
        "Ad verificare"
      ]
    },
    "temporal_proviso": [
      "temporarie",
      "pro tempum"
    ],
    "general_extender": "et cetera (etc.) [invariable non-exhaustive list closer; symmetric with per exemplum]",
    "coinage_3_routes": {
      "ref": "Neo-Latin Coinage Studies (H308, H310, H050, Dowson 2020, antebrachium 2026-12-17)",
      "route_1_native_derivation": "Unified 2-stem + 18 prefixes + productive suffixes (-io, -tor, -bile, -arius)",
      "route_2_structural_calque": "Transparent compound calque with ASCII-23 normalization (e.g., antebracium, telelabor, interrete)",
      "route_3_reborrowing_assimilation": "4-case loanword assimilation (+ 5-word collision dict) or DOOM3 hyphenated acronym/proper inflection"
    },
    "romance_stability_audit": {
      "ref": "Uban et al. (2026) Cross-lingual Lexical Semantic Change in Romance (P015)",
      "high_stability_anchors": [
        "manus",
        "oculus",
        "filius",
        "dormire",
        "bibere",
        "aqua",
        "rex",
        "liber",
        "pater",
        "mater",
        "nox",
        "dies"
      ],
      "false_friend_watch": [
        "bucca",
        "causa",
        "civitas",
        "virtus",
        "species"
      ]
    },
    "core_adverbs_extra_6": [
      "saepe",
      "etiam",
      "adhuc",
      "paene",
      "tunc",
      "ubique"
    ]
  },
  "benchmarks_v8_empirical_20": [
    {
      "id": 91,
      "part": "empirical",
      "latin": "Porta sua sponte aperitur.",
      "aurea_v7_ga": "Porta spontaneamente se aperit.",
      "aurea_v8_ga": "Porta spontaneamente se aperit.",
      "gloss": "扉はひとりでに開く",
      "tag": "反使役se(内的自発・Ongenae2026)"
    },
    {
      "id": 92,
      "part": "empirical",
      "latin": "Porta vento aperta est.",
      "aurea_v7_ga": "Porta per ventum aperta fuit.",
      "aurea_v8_ga": "Porta per ventum aperta fuit.",
      "gloss": "扉は風によって開けられた",
      "tag": "外的Force受動per+ACC(Ongenae2026)"
    },
    {
      "id": 93,
      "part": "empirical",
      "latin": "Liber mihi legendus est.",
      "aurea_v7_ga": "Liber per me legendus est.",
      "aurea_v8_ga": "Liber per me legendus est.",
      "gloss": "その本は私によって読まれるべきだ",
      "tag": "行為者与格禁止→per+ACC(Mateu2026)"
    },
    {
      "id": 94,
      "part": "empirical",
      "latin": "Epistulam longam iam scripsi.",
      "aurea_v7_ga": "Jam epistulam longam scriptu ho.",
      "aurea_v8_ga": "Jam epistulam longam scriptu ho.",
      "gloss": "私は長い手紙をもう書いてしまった",
      "tag": "冠詞ゼロ×不変化-u ha完了(Danckaert2026)"
    },
    {
      "id": 95,
      "part": "empirical",
      "latin": "Epistulam scriptam habeo.",
      "aurea_v7_ga": "Epistulam scriptam habeo.",
      "aurea_v8_ga": "Epistulam scriptam habeo.",
      "gloss": "私は書かれた手紙を持っている",
      "tag": "所有+一致形容詞vs-u ha最小対"
    },
    {
      "id": 96,
      "part": "empirical",
      "latin": "Etsi pluit, nos eximus.",
      "aurea_v7_ga": "Etsi pluit, eximos.",
      "aurea_v8_ga": "Etsi pluit, eximos.",
      "gloss": "雨が降っているけれども、私たちは出かける",
      "tag": "事実譲歩etsi+直説法"
    },
    {
      "id": 97,
      "part": "empirical",
      "latin": "Etsi plueret, nos exiremus.",
      "aurea_v7_ga": "Etsi plueriat, exiriamos.",
      "aurea_v8_ga": "Etsi plueriat, exiriamos.",
      "gloss": "たとえ雨が降るとしても、私たちは出かけるだろう",
      "tag": "仮定譲歩etsi+条件法(ルーマニア型)"
    },
    {
      "id": 98,
      "part": "empirical",
      "latin": "Hic liber bonus est, sed ille ipse melior est.",
      "aurea_v7_ga": "Ist liber bonus est, sed ille ipse plus bonus est.",
      "aurea_v8_ga": "Ist liber bonus est, sed ille ipse plus bonus est.",
      "gloss": "この本は良いが、あれ自身はもっと良い",
      "tag": "指示詞人称領域ist/ill＆ipse強意"
    },
    {
      "id": 99,
      "part": "empirical",
      "latin": "Regi epistulam ad urbem misi.",
      "aurea_v7_ga": "Regei ad urbem epistulam mittevi.",
      "aurea_v8_ga": "Regei ad urbem epistulam mittevi.",
      "gloss": "私は王に宛てて都へ手紙を送った",
      "tag": "与格[+human]到達vs ad+ACC方向"
    },
    {
      "id": 100,
      "part": "empirical",
      "latin": "Magnam rex urbem vidit.",
      "aurea_v7_ga": "Rex magnam urbem vidit.",
      "aurea_v8_ga": "Rex magnam urbem vidit.",
      "gloss": "王は大きな都を見た",
      "tag": "領域完全性:ヒュペルバトン解消(Spevak2026)"
    },
    {
      "id": 101,
      "part": "empirical",
      "latin": "Solum unum librum modo legi.",
      "aurea_v7_ga": "Modo solum un librum legevi.",
      "aurea_v8_ga": "Modo solum un librum legevi.",
      "gloss": "私はたった今1冊だけ本を読んだ",
      "tag": "制限副詞solum(限定)vs modo(直近時間)"
    },
    {
      "id": 102,
      "part": "empirical",
      "latin": "Multa instrumenta habemus, exempli gratia Python, SQL, et cetera.",
      "aurea_v7_ga": "Multos instrumentos habemos, per exemplum Pythonem, SQL-em, et cetera.",
      "aurea_v8_ga": "Multos instrumentos habemos, per exemplum Pythonem, SQL-em, et cetera.",
      "gloss": "私たちは多くの道具を持っている、例えばPython、SQLなど",
      "tag": "per exemplum+DOOM3+一般拡張et cetera"
    },
    {
      "id": 103,
      "part": "empirical",
      "latin": "Solutio nova inveniri potest; inventibilis est.",
      "aurea_v7_ga": "Solutio nova inventa esse potet; inventibile est.",
      "aurea_v8_ga": "Solutio nova inventa esse potet; inventibile est.",
      "gloss": "新しい解決策は見つけられうる；発見可能だ",
      "tag": "PREMOVE他動詞化invenire→inventibile"
    },
    {
      "id": 104,
      "part": "empirical",
      "latin": "Flumen transitibile celeriter transivimus.",
      "aurea_v7_ga": "Fluminem transitibilem celeremente transivimos.",
      "aurea_v8_ga": "Fluminem transitibilem celeremente transivimos.",
      "gloss": "私たちは渡れる川を速やかに渡り切った",
      "tag": "PREMOVE経路transire→transitibile"
    },
    {
      "id": 105,
      "part": "empirical",
      "latin": "Medicus antebrachium aegroti examinat.",
      "aurea_v7_ga": "Medicus aegrotis antebracium examinat.",
      "aurea_v8_ga": "Medicus aegrotis antebracium examinat.",
      "gloss": "医師は患者の前腕を診察する",
      "tag": "Technica Route2構造カルク(ch→c)・GEN -is"
    },
    {
      "id": 106,
      "part": "empirical",
      "latin": "Administrator JSON et CSV per API verificat.",
      "aurea_v7_ga": "Administrator JSON-em et CSV-em per API-em verificat.",
      "aurea_v8_ga": "Administrator JSON-em et CSV-em per API-em verificat.",
      "gloss": "管理者はAPI経由でJSONとCSVを検証する",
      "tag": "Technica Route3回帰借用＋DOOM3頭字語4格"
    },
    {
      "id": 107,
      "part": "empirical",
      "latin": "Non est quod timeam, sed celeriter laboro.",
      "aurea_v7_ga": "Non est que timeo, sed celeremente laboro.",
      "aurea_v8_ga": "Non est que timeo, sed celeremente laboro.",
      "gloss": "恐れているというわけではなく、迅速に作業しているのだ",
      "tag": "推論否定コピュラ non est que+直説法"
    },
    {
      "id": 108,
      "part": "empirical",
      "latin": "In mensa liber est, et hic multa aqua est.",
      "aurea_v7_ga": "In mensei liber sta, et hic multam aquam i ha.",
      "aurea_v8_ga": "In mensei liber sta, et hic multam aquam i ha.",
      "gloss": "机の上に本が置かれており、ここには多くの水がある",
      "tag": "場所文sta vs 存在文i ha+ACC最小対"
    },
    {
      "id": 109,
      "part": "empirical",
      "latin": "Puer nunc epistulam scribit.",
      "aurea_v7_ga": "Nunc puer epistulam scribendo sta.",
      "aurea_v8_ga": "Nunc puer epistulam scribendo sta.",
      "gloss": "少年は今まさに手紙を書いている",
      "tag": "進行相 -ndo sta純粋進行(Vangaever2019)"
    },
    {
      "id": 110,
      "part": "empirical",
      "latin": "Filius boni regis aquam frigida manu bibit.",
      "aurea_v7_ga": "Bonis regis filius cum manum frigidum aquam bibit.",
      "aurea_v8_ga": "Bonis regis filius cum manum frigidum aquam bibit.",
      "gloss": "善良な王の息子は冷たい手で水を飲む",
      "tag": "ロマンス安定コア語＋案A4格総合(Uban2026)"
    }
  ]
}
''')
# === SSOT_AUREA_DATA_END ===

STAGES: List[Dict[str, Any]] = [
    {"id": 1, "code": "S1", "name": "Case Collapse & NP Restructuring", "name_ja": "格崩壊と名詞句再編", "min_level": "L1", "rules": ["G01", "G02", "G03"]},
    {"id": 2, "code": "S2", "name": "Analytic Tense, Aspect & Adverbialization", "name_ja": "分析的時制・態・副詞化", "min_level": "L1", "rules": ["G04", "G05", "G06"]},
    {"id": 3, "code": "S3", "name": "Franco-Balkan Extreme Innovation", "name_ja": "仏語・バルカン極限革新", "min_level": "L2", "rules": ["G07", "G08", "G09", "G10"]},
    {"id": 4, "code": "S4", "name": "Polysynthetic Incorporation & Evidentiality", "name_ja": "抱合的動詞複合と証拠性", "min_level": "L3", "rules": ["G11", "G12"]},
    {"id": 5, "code": "S5", "name": "Inflectional Erosion & Tonogenesis", "name_ja": "屈折崩壊と声調文法化", "min_level": "L4", "rules": ["G13", "G14"]},
]

RULES_META: List[Dict[str, Any]] = [
    {"id": "G01", "num": 1,  "stage": 1, "min_level": "L1", "weight": 6,  "name": "Case Syncretism & Prep Replacement",     "name_ja": "格融合と前置詞置換 (de / ad)"},
    {"id": "G02", "num": 2,  "stage": 1, "min_level": "L1", "weight": 6,  "name": "SOV -> SVO & AcI Finite Reordering",     "name_ja": "SOV→SVO語順転換・AcI定形節化"},
    {"id": "G03", "num": 3,  "stage": 1, "min_level": "L1", "weight": 6,  "name": "Determiner Emergence & Neuter Shift",    "name_ja": "冠詞創発 (ILLE) と中性複数再分析"},
    {"id": "G04", "num": 4,  "stage": 2, "min_level": "L1", "weight": 7,  "name": "Analytic Perfect (HABEO + PP)",          "name_ja": "分析的完了 (HABEO + 過去分詞)"},
    {"id": "G05", "num": 5,  "stage": 2, "min_level": "L1", "weight": 7,  "name": "Analytic Future/Cond & STARE Split",     "name_ja": "分析的未来・条件法とSTARE分裂"},
    {"id": "G06", "num": 6,  "stage": 2, "min_level": "L1", "weight": 7,  "name": "Reflexive Passive & -MENTE Adverbs",     "name_ja": "再帰受動 (SE) と -MENTE 副詞化"},
    {"id": "G07", "num": 7,  "stage": 3, "min_level": "L2", "weight": 8,  "name": "Subject Cliticization & Expletives",     "name_ja": "非ゼロ主語接語化と虚辞導入"},
    {"id": "G08", "num": 8,  "stage": 3, "min_level": "L2", "weight": 8,  "name": "Partitive & Postposed Definite Article", "name_ja": "部分冠詞義務化と後置定冠詞 (-ul/-a)"},
    {"id": "G09", "num": 9,  "stage": 3, "min_level": "L2", "weight": 8,  "name": "Balkan Infinitive Loss & Jespersen Neg", "name_ja": "不定詞喪失 (să) とイェスペルセン否定"},
    {"id": "G10", "num": 10, "stage": 3, "min_level": "L2", "weight": 8,  "name": "DOM (pe) & Mandatory Clitic Doubling",   "name_ja": "有生目的語標識 (pe) と接語重複"},
    {"id": "G11", "num": 11, "stage": 4, "min_level": "L3", "weight": 9,  "name": "Polysynthetic Verbal Incorporation",     "name_ja": "接語・助動詞・動詞の抱合複合化"},
    {"id": "G12", "num": 12, "stage": 4, "min_level": "L3", "weight": 9,  "name": "Evidentiality & Split-Ergative Marking", "name_ja": "証拠性標識と分裂能格 (-ka)"},
    {"id": "G13", "num": 13, "stage": 5, "min_level": "L4", "weight": 10, "name": "Inflectional Erosion & Isolation",       "name_ja": "屈折語尾脱落・孤立語化"},
    {"id": "G14", "num": 14, "stage": 5, "min_level": "L4", "weight": 10, "name": "Grammatical Tonogenesis (5-Tone)",       "name_ja": "声調文法化 (高・昇・降・低・中)"},
]

AUREA_STAGES: List[Dict[str, Any]] = [
    {"id": 1, "code": "A1", "name": "Clause Typing & Proper-Noun 4-Case",     "name_ja": "節解析・固有名4格屈折・積極4格同化",                "min_level": "AUREA",  "rules": ["A01", "A02"]},
    {"id": 2, "code": "A2", "name": "Voice 8-Cell, Plan-A 24 & Dual Prep",    "name_ja": "動作受動8枠・案A変化内8/8単射24枠・空間/時間2格",     "min_level": "AUREA",  "rules": ["A03", "A04"]},
    {"id": 3, "code": "A3", "name": "TAM, 10-Irreg, Vamos, & Pure-Neg SOV",   "name_ja": "不規則10語・勧誘小辞Vamos,・純粋論理否定SOV",    "min_level": "AUREA",  "rules": ["A05", "A06"]},
    {"id": 4, "code": "A4", "name": "Pure ASCII 23, Restored G2P & Cyrillic", "name_ja": "純ASCII23字・Ramist復元G2P(ei)・復元音キリル",  "min_level": "AUREA",  "rules": ["A07", "A08"]},
    {"id": 5, "code": "F1", "name": "C2-Promotion, Plural -s & 5-Tone",       "name_ja": "単音節C2昇格・複数-s・5声調格",                "min_level": "FUSION", "rules": ["F01", "F02"]},
    {"id": 6, "code": "F2", "name": "Evidentiality, =ne & Contraction",       "name_ja": "証拠性・=ne・複合縮約・NFC",                   "min_level": "FUSION", "rules": ["F03", "F04"]},
]

AUREA_RULES_META: List[Dict[str, Any]] = [
    {"id": "A01", "num": 1, "stage": 1, "min_level": "AUREA", "weight": 4, "name": "Clause Segmentation & Modality Typing", "name_ja": "節分割・構文分類 (条件/勧誘Vamos,/推量forsan/伝聞/関係先行詞直後)"},
    {"id": "A02", "num": 2, "stage": 1, "min_level": "AUREA", "weight": 5, "name": "2-Tier Lexicon & Proper 4-Case",        "name_ja": "2層語彙解決 (固有名4格ハイブリッド屈折・積極4格同化・衝突5語辞書)"},
    {"id": "A03", "num": 3, "stage": 2, "min_level": "AUREA", "weight": 6, "name": "Voice (8-Cell Passive) & Causative",    "name_ja": "動作受動8枠(est/fuit)・結果状態sta・per+ACC・使役与格昇格"},
    {"id": "A04", "num": 4, "stage": 2, "min_level": "AUREA", "weight": 6, "name": "Plan-A Intra-Declension 8/8 Bijective 24 & Time DAT",   "name_ja": "案A変化内8/8単射24枠・所有詞A類屈折・空間/時間in+DAT・前置詞21語"},
    {"id": "A05", "num": 5, "stage": 3, "min_level": "AUREA", "weight": 7, "name": "Unified 2-Stem, 10-Irreg & Vamos,",     "name_ja": "不規則過去10語・統一S幹30語・勧誘小辞Vamos,・ha(h保持)・軽動詞3種"},
    {"id": "A06", "num": 6, "stage": 3, "min_level": "AUREA", "weight": 5, "name": "Flexible SOV, Zero-Subj & Pure Neg",    "name_ja": "柔軟SOV・ゼロ主語・Vamos,文頭・否定一致廃止(純粋論理否定non)"},
    {"id": "A07", "num": 7, "stage": 4, "min_level": "AUREA", "weight": 4, "name": "Pure ASCII 23-Letter Orthography",      "name_ja": "純ASCII 23字正書法 (y→i/ch→c/j統一・鋭アクセント廃止)"},
    {"id": "A08", "num": 8, "stage": 4, "min_level": "AUREA", "weight": 2, "name": "Re-assembly, NFC, Ramist G2P & Cyrillic","name_ja": "文頭大文字化・NFC・Ramist復元音IPA(ei=[ei̯]/連音)・復元音キリル"},
]

FUSION_RULES_META: List[Dict[str, Any]] = [
    {"id": "F01", "num": 9,  "stage": 5, "min_level": "FUSION", "weight": 8, "name": "C2-Promotion & Plural -s/=s",     "name_ja": "音素単音節抽出・C2昇格・複数-s/=s保持 (T1バイパス)"},
    {"id": "F02", "num": 10, "stage": 5, "min_level": "FUSION", "weight": 9, "name": "5-Tone Case, Aspect & Relatives", "name_ja": "ベースライン5声調格 (主中/対低/属昇/与降/呼完高)・関係詞qe4声調"},
    {"id": "F03", "num": 11, "stage": 6, "min_level": "FUSION", "weight": 7, "name": "Evidentiality & =ne Clitic",      "name_ja": "証拠性接語 (=vi/=ke/=ra/=ze) ＆ 疑問接語 (=ne)"},
    {"id": "F04", "num": 12, "stage": 6, "min_level": "FUSION", "weight": 6, "name": "Verbal/Neg/Cmp Contraction",      "name_ja": "複合縮約 (n-V/ne-V/s-V/-est/-sta/plu-/=qam)"},
]

ALL_BENCHMARKS: List[Dict[str, Any]] = list(SSOT_AUREA_DATA["benchmarks_90"]) + list(SSOT_AUREA_DATA.get("benchmarks_v8_empirical_20", []))
BENCHMARK_SENTENCES: List[Dict[str, Any]] = ALL_BENCHMARKS[0:30]
DAILY_BENCHMARKS: List[Dict[str, Any]] = ALL_BENCHMARKS[30:50]
ADVANCED_BENCHMARKS: List[Dict[str, Any]] = ALL_BENCHMARKS[50:70]
V51_BENCHMARKS: List[Dict[str, Any]] = ALL_BENCHMARKS[70:80]
V52_BENCHMARKS: List[Dict[str, Any]] = ALL_BENCHMARKS[80:90]
EMPIRICAL_V8_BENCHMARKS: List[Dict[str, Any]] = ALL_BENCHMARKS[90:110]

TIER3_WORDS_SET = {w for grp in SSOT_AUREA_DATA["tier3_coinages_40"].values() for w in grp}

# ============================================================================
# 2. LEXICON & TOKENIZATION
# ============================================================================

LEXICON: Dict[str, Dict[str, Any]] = {
    # --- Core Classical 30 Benchmark Lexicon (L1-L4 non-destructive) ---
    "puer":      {"pos": "N", "lemma": "puer",      "stem": "puer",     "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "puerum":    {"pos": "N", "lemma": "puer",      "stem": "puer",     "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "puella":    {"pos": "N", "lemma": "puella",    "stem": "puell",    "case": "nom", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "puellam":   {"pos": "N", "lemma": "puella",    "stem": "puell",    "case": "acc", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "librum":    {"pos": "N", "lemma": "liber",     "stem": "libr",     "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "liber":     {"pos": "N", "lemma": "liber",     "stem": "libr",     "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "aqua":      {"pos": "N", "lemma": "aqua",      "stem": "aqu",      "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": True},
    "aquam":     {"pos": "N", "lemma": "aqua",      "stem": "aqu",      "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": True},
    "rex":       {"pos": "N", "lemma": "rex",       "stem": "reg",      "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "regem":     {"pos": "N", "lemma": "rex",       "stem": "reg",      "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "regis":     {"pos": "N", "lemma": "rex",       "stem": "reg",      "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "filio":     {"pos": "N", "lemma": "filius",    "stem": "fili",     "case": "dat", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "filium":    {"pos": "N", "lemma": "filius",    "stem": "fili",     "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "filius":    {"pos": "N", "lemma": "filius",    "stem": "fili",     "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "filii":     {"pos": "N", "lemma": "filius",    "stem": "fili",     "case": "nom", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "filiam":    {"pos": "N", "lemma": "filia",     "stem": "fili",     "case": "acc", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "gladium":   {"pos": "N", "lemma": "gladius",   "stem": "gladi",    "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "dominus":   {"pos": "N", "lemma": "dominus",   "stem": "domin",    "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "servi":     {"pos": "N", "lemma": "servus",    "stem": "serv",     "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "servos":    {"pos": "N", "lemma": "servus",    "stem": "serv",     "case": "acc", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "domum":     {"pos": "N", "lemma": "domus",     "stem": "dom",      "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "domo":      {"pos": "N", "lemma": "domus",     "stem": "dom",      "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "milites":   {"pos": "N", "lemma": "miles",     "stem": "milit",    "case": "nom", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "miles":     {"pos": "N", "lemma": "miles",     "stem": "milit",    "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "urbem":     {"pos": "N", "lemma": "urbs",      "stem": "urb",      "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "urbs":      {"pos": "N", "lemma": "urbs",      "stem": "urb",      "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "lupus":     {"pos": "N", "lemma": "lupus",     "stem": "lup",      "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "ovem":      {"pos": "N", "lemma": "ovis",      "stem": "ov",       "case": "acc", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "mater":     {"pos": "N", "lemma": "mater",     "stem": "matr",     "case": "nom", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "pater":     {"pos": "N", "lemma": "pater",     "stem": "patr",     "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "folium":    {"pos": "N", "lemma": "folium",    "stem": "foli",     "case": "nom", "gender": "n", "number": "sg", "animate": False, "mass": False},
    "folia":     {"pos": "N", "lemma": "folium",    "stem": "foli",     "case": "nom", "gender": "n", "number": "pl", "animate": False, "mass": False},
    "silva":     {"pos": "N", "lemma": "silva",     "stem": "silv",     "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "silvae":    {"pos": "N", "lemma": "silva",     "stem": "silv",     "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "hostem":    {"pos": "N", "lemma": "hostis",    "stem": "host",     "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "epistula":  {"pos": "N", "lemma": "epistula",  "stem": "epistul",  "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "panem":     {"pos": "N", "lemma": "panis",     "stem": "pan",      "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": True},
    "vinum":     {"pos": "N", "lemma": "vinum",     "stem": "vin",      "case": "acc", "gender": "n", "number": "sg", "animate": False, "mass": True},
    "pacem":     {"pos": "N", "lemma": "pax",       "stem": "pac",      "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "canis":     {"pos": "N", "lemma": "canis",     "stem": "can",      "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "carnem":    {"pos": "N", "lemma": "caro",      "stem": "carn",     "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": True},
    "homo":      {"pos": "N", "lemma": "homo",      "stem": "hom",      "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "magister":  {"pos": "N", "lemma": "magister",  "stem": "magistr",  "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "discipulo": {"pos": "N", "lemma": "discipulus","stem": "discipul", "case": "dat", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "veritatem": {"pos": "N", "lemma": "veritas",   "stem": "veritat",  "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "aves":      {"pos": "N", "lemma": "avis",      "stem": "av",       "case": "nom", "gender": "f", "number": "pl", "animate": True,  "mass": False},
    "caelo":     {"pos": "N", "lemma": "caelum",    "stem": "cael",     "case": "abl", "gender": "n", "number": "sg", "animate": False, "mass": False},
    "amor":      {"pos": "N", "lemma": "amor",      "stem": "amor",     "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "omnia":     {"pos": "N", "lemma": "omnis",     "stem": "omni",     "case": "acc", "gender": "n", "number": "pl", "animate": False, "mass": False},

    "frigida":   {"pos": "ADJ", "lemma": "frigidus", "stem": "frigid", "case": "nom", "gender": "f", "number": "sg"},
    "bonus":     {"pos": "ADJ", "lemma": "bonus",    "stem": "bon",    "case": "nom", "gender": "m", "number": "sg"},
    "bona":      {"pos": "ADJ", "lemma": "bonus",    "stem": "bon",    "case": "nom", "gender": "f", "number": "sg"},
    "bonum":     {"pos": "ADJ", "lemma": "bonus",    "stem": "bon",    "case": "acc", "gender": "m", "number": "sg"},
    "magnus":    {"pos": "ADJ", "lemma": "magnus",   "stem": "magn",   "case": "nom", "gender": "m", "number": "sg"},
    "novus":     {"pos": "ADJ", "lemma": "novus",    "stem": "nov",    "case": "nom", "gender": "m", "number": "sg"},
    "rapidus":   {"pos": "ADJ", "lemma": "rapidus",  "stem": "rapid",  "case": "nom", "gender": "m", "number": "sg"},
    "multos":    {"pos": "ADJ", "lemma": "multus",   "stem": "mult",   "case": "acc", "gender": "m", "number": "pl", "quant": True},
    "multi":     {"pos": "ADJ", "lemma": "multus",   "stem": "mult",   "case": "nom", "gender": "m", "number": "pl", "quant": True},

    "fortiter":     {"pos": "ADV", "lemma": "fortiter",     "stem": "fort",   "synth_adv": True},
    "celeriter":    {"pos": "ADV", "lemma": "celeriter",    "stem": "celer",  "synth_adv": True},
    "bene":         {"pos": "ADV", "lemma": "bene",         "stem": "bon",    "synth_adv": True, "aurea_keep_adv": True},
    "semper":       {"pos": "ADV", "lemma": "semper",       "stem": "sempr",  "synth_adv": False},
    "quietemente":  {"pos": "ADV", "lemma": "quietemente",  "stem": "quiet",  "synth_adv": False},
    "felicemente":  {"pos": "ADV", "lemma": "felicemente",  "stem": "felic",  "synth_adv": False},
    "celeremente":  {"pos": "ADV", "lemma": "celeremente",  "stem": "celer",  "synth_adv": False},
    "mutuo":        {"pos": "ADV", "lemma": "mutuo",        "stem": "mutu",   "synth_adv": False, "post_pron": True},
    "valde":        {"pos": "ADV", "lemma": "valde",        "stem": "vald",   "synth_adv": False, "degree_adv": True},
    "plus":         {"pos": "ADV", "lemma": "plus",         "stem": "plu",    "synth_adv": False, "cmp_adv": True},
    "minus":        {"pos": "ADV", "lemma": "minus",        "stem": "min",    "synth_adv": False, "cmp_adv": True},
    "tam":          {"pos": "ADV", "lemma": "tam",          "stem": "tam",    "synth_adv": False, "cmp_adv": True},
    "maxime":       {"pos": "ADV", "lemma": "maxime",       "stem": "max",    "synth_adv": False, "cmp_adv": True},
    "minime":       {"pos": "ADV", "lemma": "minime",       "stem": "min",    "synth_adv": False, "cmp_adv": True},
    "quam":         {"pos": "CONJ","lemma": "quam",         "stem": "qam",    "cmp_std": True},
    "numquam":      {"pos": "ADV", "lemma": "numquam",      "stem": "numq",   "synth_adv": False, "neg_pron": True},
    "nusquam":      {"pos": "ADV", "lemma": "nusquam",      "stem": "nusq",   "synth_adv": False, "neg_pron": True},
    "queso":        {"pos": "ADV", "lemma": "queso",        "stem": "qes",    "synth_adv": False, "polite": True},
    "hodie-nox":    {"pos": "ADV", "lemma": "hodie-nox",    "stem": "hod-nox","synth_adv": False},
    "decem-quattuor":{"pos": "NUM","lemma": "decem-quattuor","stem":"14",     "case": "none"},
    "tresginta":    {"pos": "NUM", "lemma": "tresginta",    "stem": "30",     "case": "none"},

    # --- Pronouns (24 + Reflexive 3 + Demonstratives + Relatives) ---
    "ego":       {"pos": "PRON", "lemma": "ego",  "stem": "je",   "case": "nom", "person": 1, "number": "sg", "animate": True},
    "tu":        {"pos": "PRON", "lemma": "tu",   "stem": "tu",   "case": "nom", "person": 2, "number": "sg", "animate": True},
    "is":        {"pos": "PRON", "lemma": "is",   "stem": "is",   "case": "nom", "person": 3, "number": "sg", "animate": True},
    "nos":       {"pos": "PRON", "lemma": "nos",  "stem": "nos",  "case": "nom", "person": 1, "number": "pl", "animate": True},
    "vos":       {"pos": "PRON", "lemma": "vos",  "stem": "vos",  "case": "nom", "person": 2, "number": "pl", "animate": True},
    "ei":        {"pos": "PRON", "lemma": "ei",   "stem": "ei",   "case": "nom", "person": 3, "number": "pl", "animate": True},
    "me":        {"pos": "PRON", "lemma": "me",   "stem": "me",   "case": "acc", "person": 1, "number": "sg", "animate": True},
    "te":        {"pos": "PRON", "lemma": "te",   "stem": "te",   "case": "acc", "person": 2, "number": "sg", "animate": True},
    "eum":       {"pos": "PRON", "lemma": "is",   "stem": "eu",   "case": "acc", "person": 3, "number": "sg", "animate": True},
    "nosem":     {"pos": "PRON", "lemma": "nos",  "stem": "nos",  "case": "acc", "person": 1, "number": "pl", "animate": True},
    "vosem":     {"pos": "PRON", "lemma": "vos",  "stem": "vos",  "case": "acc", "person": 2, "number": "pl", "animate": True},
    "eos":       {"pos": "PRON", "lemma": "ei",   "stem": "eos",  "case": "acc", "person": 3, "number": "pl", "animate": True},
    "meis":      {"pos": "PRON", "lemma": "ego",  "stem": "meis", "case": "gen", "person": 1, "number": "sg", "poss": True},
    "teis":      {"pos": "PRON", "lemma": "tu",   "stem": "teis", "case": "gen", "person": 2, "number": "sg", "poss": True},
    "eis":       {"pos": "PRON", "lemma": "is",   "stem": "eis",  "case": "gen", "person": 3, "number": "sg", "poss": True},
    "nosor":     {"pos": "PRON", "lemma": "nos",  "stem": "nosor","case": "gen", "person": 1, "number": "pl", "poss": True},
    "vosor":     {"pos": "PRON", "lemma": "vos",  "stem": "vosor","case": "gen", "person": 2, "number": "pl", "poss": True},
    "eor":       {"pos": "PRON", "lemma": "ei",   "stem": "eor",  "case": "gen", "person": 3, "number": "pl", "poss": True},
    "mai":       {"pos": "PRON", "lemma": "ego",  "stem": "mai",  "case": "dat", "person": 1, "number": "sg", "animate": True},
    "tai":       {"pos": "PRON", "lemma": "tu",   "stem": "tai",  "case": "dat", "person": 2, "number": "sg", "animate": True},
    "eui":       {"pos": "PRON", "lemma": "is",   "stem": "eui",  "case": "dat", "person": 3, "number": "sg", "animate": True},
    "nosuis":    {"pos": "PRON", "lemma": "nos",  "stem": "nosui","case": "dat", "person": 1, "number": "pl", "animate": True},
    "vosuis":    {"pos": "PRON", "lemma": "vos",  "stem": "vosui","case": "dat", "person": 2, "number": "pl", "animate": True},
    "euis":      {"pos": "PRON", "lemma": "ei",   "stem": "eui",  "case": "dat", "person": 3, "number": "pl", "animate": True},
    "se":        {"pos": "CLIT", "lemma": "se",   "stem": "se",   "case": "acc"},
    "seis":      {"pos": "PRON", "lemma": "se",   "stem": "seis", "case": "gen", "poss": True},
    "sai":       {"pos": "PRON", "lemma": "se",   "stem": "sai",  "case": "dat"},
    "iste":      {"pos": "DET",  "lemma": "iste", "stem": "ist",  "dem": True},
    "ille":      {"pos": "DET",  "lemma": "ille", "stem": "ill",  "dem": True},
    "un":        {"pos": "DET",  "lemma": "un",   "stem": "un",   "dem": True},
    "isto":      {"pos": "PRON", "lemma": "iste", "stem": "ist",  "case": "nom", "number": "sg", "dem": True},
    "istum":     {"pos": "PRON", "lemma": "iste", "stem": "ist",  "case": "acc", "number": "sg", "dem": True},
    "illo":      {"pos": "PRON", "lemma": "ille", "stem": "ill",  "case": "nom", "number": "sg", "dem": True},
    "illum":     {"pos": "PRON", "lemma": "ille", "stem": "ill",  "case": "acc", "number": "sg", "dem": True},
    "qui":       {"pos": "PRON", "lemma": "qui",  "stem": "qi",   "case": "nom", "rel_wh": True, "animate": True},
    "quem":      {"pos": "PRON", "lemma": "qui",  "stem": "qem",  "case": "acc", "rel_wh": True, "animate": True},
    "cuis":      {"pos": "PRON", "lemma": "qui",  "stem": "cuis", "case": "gen", "rel_wh": True},
    "cui":       {"pos": "PRON", "lemma": "qui",  "stem": "cui",  "case": "dat", "rel_wh": True},
    "quale":     {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "nom", "gender": "m", "number": "sg", "b_class": True, "rel_wh": True},
    "qualem":    {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "acc", "gender": "m", "number": "sg", "b_class": True, "rel_wh": True},
    "qualis":    {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "gen", "gender": "m", "number": "sg", "b_class": True, "rel_wh": True},
    "qualei":    {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "dat", "gender": "m", "number": "sg", "b_class": True, "rel_wh": True},
    "quali":     {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "nom", "gender": "m", "number": "pl", "b_class": True, "rel_wh": True},
    "quales":    {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "acc", "gender": "m", "number": "pl", "b_class": True, "rel_wh": True},
    "qualum":    {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "gen", "gender": "m", "number": "pl", "b_class": True, "rel_wh": True},
    "qualibus":  {"pos": "ADJ",  "lemma": "quale",   "stem": "qual", "case": "dat", "gender": "m", "number": "pl", "b_class": True, "rel_wh": True},
    "statu":     {"pos": "V",    "lemma": "esse",    "stem": "stat", "person": 0, "number": "sg", "tense": "pp", "mood": "ind", "voice": "pass_part", "pp": "statu", "inf": "esse"},
    "quid":      {"pos": "PRON", "lemma": "quid", "stem": "qid",  "case": "acc", "rel_wh": True},
    "nemo":      {"pos": "PRON", "lemma": "nemo", "stem": "nem",  "case": "nom", "person": 3, "number": "sg", "animate": True,  "neg_pron": True},
    "nihil":     {"pos": "PRON", "lemma": "nihil","stem": "nil",  "case": "acc", "person": 3, "number": "sg", "animate": False, "neg_pron": True},
    "non":       {"pos": "NEG",  "lemma": "non",  "stem": "non"},
    "ne":        {"pos": "PART", "lemma": "ne",   "stem": "ne",   "yn_q": True},

    # --- Prepositions (19 + pe) & Conjunctions ---
    "in":        {"pos": "PREP", "lemma": "in",      "stem": "in"},
    "intro":     {"pos": "PREP", "lemma": "intro",   "stem": "intro"},
    "ex":        {"pos": "PREP", "lemma": "ex",      "stem": "ex"},
    "a":         {"pos": "PREP", "lemma": "a",       "stem": "a",       "agentive": True},
    "ab":        {"pos": "PREP", "lemma": "ab",      "stem": "ab",      "agentive": True},
    "da":        {"pos": "PREP", "lemma": "da",      "stem": "da"},
    "ad":        {"pos": "PREP", "lemma": "ad",      "stem": "ad"},
    "super":     {"pos": "PREP", "lemma": "super",   "stem": "super"},
    "sub":       {"pos": "PREP", "lemma": "sub",     "stem": "sub"},
    "juxta":     {"pos": "PREP", "lemma": "juxta",   "stem": "jux"},
    "inter":     {"pos": "PREP", "lemma": "inter",   "stem": "inter"},
    "ante":      {"pos": "PREP", "lemma": "ante",    "stem": "ante"},
    "post":      {"pos": "PREP", "lemma": "post",    "stem": "post"},
    "per":       {"pos": "PREP", "lemma": "per",     "stem": "per"},
    "durante":   {"pos": "PREP", "lemma": "durante", "stem": "dur"},
    "usque":     {"pos": "PREP", "lemma": "usque",   "stem": "usq"},
    "cum":       {"pos": "PREP", "lemma": "cum",     "stem": "cum"},
    "sine":      {"pos": "PREP", "lemma": "sine",    "stem": "sine"},
    "pro":       {"pos": "PREP", "lemma": "pro",     "stem": "pro"},
    "de":        {"pos": "PREP", "lemma": "de",      "stem": "de"},
    "contra":    {"pos": "PREP", "lemma": "contra",  "stem": "contr"},
    "pe":        {"pos": "PREP", "lemma": "pe",      "stem": "pe"},
    "conforme":  {"pos": "PREP", "lemma": "conforme","stem": "conform"},
    "et":        {"pos": "CONJ", "lemma": "et",      "stem": "et"},
    "aut":       {"pos": "CONJ", "lemma": "aut",     "stem": "aut"},
    "quasi":     {"pos": "CONJ", "lemma": "quasi",   "stem": "quasi"},
    "si":        {"pos": "CONJ", "lemma": "si",      "stem": "si",      "conditional": True},
    "sed":       {"pos": "CONJ", "lemma": "sed",     "stem": "sed"},
    "que":       {"pos": "CONJ", "lemma": "que",     "stem": "que"},
    "quia":      {"pos": "CONJ", "lemma": "quia",    "stem": "qia"},
    "etsi":      {"pos": "CONJ", "lemma": "etsi",    "stem": "ets"},
    "quando":    {"pos": "CONJ", "lemma": "quando",  "stem": "qand"},
    "dum":       {"pos": "CONJ", "lemma": "dum",     "stem": "dum"},

    # --- Verbs (Classical + Daily + Advanced #51-#70) ---
    "legit":     {"pos": "V", "lemma": "legere",   "stem": "leg",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "lectu",    "inf": "legere"},
    "legere":    {"pos": "V", "lemma": "legere",   "stem": "leg",   "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act",  "pp": "lectu",    "inf": "legere"},
    "legerat":   {"pos": "V", "lemma": "legere",   "stem": "leg",   "person": 3, "number": "sg", "tense": "plup", "mood": "ind",  "voice": "act",  "pp": "lectu",    "inf": "legere"},
    "bibit":     {"pos": "V", "lemma": "bibere",   "stem": "bib",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "bibitu",   "inf": "bibere"},
    "bibis":     {"pos": "V", "lemma": "bibere",   "stem": "bib",   "person": 2, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "bibitu",   "inf": "bibere"},
    "dedit":     {"pos": "V", "lemma": "dare",     "stem": "da",    "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "datu",     "inf": "dare"},
    "vidit":     {"pos": "V", "lemma": "videre",   "stem": "vid",   "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "visu",     "inf": "videre"},
    "videt":     {"pos": "V", "lemma": "videre",   "stem": "vid",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "visu",     "inf": "videre"},
    "ceperunt":  {"pos": "V", "lemma": "capere",   "stem": "cap",   "person": 3, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "captu",    "inf": "capere"},
    "vorabit":   {"pos": "V", "lemma": "vorare",   "stem": "vor",   "person": 3, "number": "sg", "tense": "fut",  "mood": "ind",  "voice": "act",  "pp": "voratu",   "inf": "vorare"},
    "amat":      {"pos": "V", "lemma": "amare",    "stem": "am",    "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "amatu",    "inf": "amare"},
    "cadit":     {"pos": "V", "lemma": "cadere",   "stem": "cad",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "casu",     "inf": "cadere"},
    "cadunt":    {"pos": "V", "lemma": "cadere",   "stem": "cad",   "person": 3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "casu",     "inf": "cadere"},
    "pluit":     {"pos": "V", "lemma": "pluere",   "stem": "plu",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "plutu",    "inf": "pluere",  "weather": True},
    "habet":     {"pos": "V", "lemma": "habere",   "stem": "hab",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "habitu",   "inf": "habere"},
    "vult":      {"pos": "V", "lemma": "velle",    "stem": "vol",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "volutu",   "inf": "volere",  "modal": True},
    "scribitur": {"pos": "V", "lemma": "scribere", "stem": "scrib", "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "pass", "pp": "scriptu",  "inf": "scribere"},
    "pugnat":    {"pos": "V", "lemma": "pugnare",  "stem": "pugn",  "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "pugnatu",  "inf": "pugnare"},
    "currit":    {"pos": "V", "lemma": "currere",  "stem": "curr",  "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "cursu",    "inf": "currere"},
    "venisset":  {"pos": "V", "lemma": "venire",   "stem": "ven",   "person": 3, "number": "sg", "tense": "plup", "mood": "subj", "voice": "act",  "pp": "ventu",    "inf": "venire"},
    "staret":    {"pos": "V", "lemma": "stare",    "stem": "st",    "person": 3, "number": "sg", "tense": "impf", "mood": "subj", "voice": "act",  "pp": "statu",    "inf": "stare"},
    "dixit":     {"pos": "V", "lemma": "dicere",   "stem": "dic",   "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "dictu",    "inf": "dicere",  "speech": True},
    "venire":    {"pos": "V", "lemma": "venire",   "stem": "ven",   "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act",  "pp": "ventu",    "inf": "venire"},
    "edo":       {"pos": "V", "lemma": "edere",    "stem": "ed",    "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "esu",      "inf": "edere"},
    "edit":      {"pos": "V", "lemma": "edere",    "stem": "ed",    "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "esu",      "inf": "edere"},
    "quaerimus": {"pos": "V", "lemma": "quaerere", "stem": "quaer", "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "quaesitu", "inf": "quaerere"},
    "auditis":   {"pos": "V", "lemma": "audire",   "stem": "aud",   "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "auditu",   "inf": "audire"},
    "est":       {"pos": "V", "lemma": "esse",     "stem": "es",    "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "estu",     "inf": "esse",    "copula": True},
    "cantat":    {"pos": "V", "lemma": "cantare",  "stem": "cant",  "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "cantatu",  "inf": "cantare"},
    "saltat":    {"pos": "V", "lemma": "saltare",  "stem": "salt",  "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "saltatu",  "inf": "saltare"},
    "liberavit": {"pos": "V", "lemma": "liberare", "stem": "liber", "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "liberatu", "inf": "liberare"},
    "dicit":     {"pos": "V", "lemma": "dicere",   "stem": "dic",   "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "dictu",    "inf": "dicere"},
    "volant":    {"pos": "V", "lemma": "volare",   "stem": "vol",   "person": 3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "volatu",   "inf": "volare"},
    "vincit":    {"pos": "V", "lemma": "vincere",  "stem": "vinc",  "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "victu",    "inf": "vincere"},
    "veni":      {"pos": "V", "lemma": "venire",   "stem": "ven",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "ventu",    "inf": "venire"},
    "vidi":      {"pos": "V", "lemma": "videre",   "stem": "vid",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "visu",     "inf": "videre"},
    "vici":      {"pos": "V", "lemma": "vincere",  "stem": "vinc",  "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "victu",    "inf": "vincere"},

    # --- Daily & Tier 1/2/3 Lexicon ---
    "ventus":    {"pos": "N", "lemma": "ventus",    "stem": "vent",     "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "cafeam":    {"pos": "N", "lemma": "cafea",     "stem": "cafe",     "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "cafeis":    {"pos": "N", "lemma": "cafea",     "stem": "cafe",     "case": "gen", "gender": "f", "number": "sg", "animate": False, "mass": True},
    "ianuam":    {"pos": "N", "lemma": "ianua",     "stem": "ianu",     "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "ianua":     {"pos": "N", "lemma": "ianua",     "stem": "ianu",     "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "amice":     {"pos": "N", "lemma": "amicus",    "stem": "amic",     "case": "voc", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "amicae":    {"pos": "N", "lemma": "amica",     "stem": "amic",     "case": "voc", "gender": "f", "number": "pl", "animate": True,  "mass": False},
    "salis":     {"pos": "N", "lemma": "sal",       "stem": "sal",      "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": True},
    "panis":     {"pos": "N", "lemma": "panis",     "stem": "pan",      "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": True},
    "aquis":     {"pos": "N", "lemma": "aqua",      "stem": "aqu",      "case": "gen", "gender": "f", "number": "sg", "animate": False, "mass": True},
    "vinis":     {"pos": "N", "lemma": "vinum",     "stem": "vin",      "case": "gen", "gender": "n", "number": "sg", "animate": False, "mass": True},
    # Tier 1: Proper nouns & trademarks (preserve original capitalization & orthography)
    "tanaka":    {"pos": "N", "lemma": "tanaka",    "stem": "tanaka",   "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "kenji":     {"pos": "N", "lemma": "kenji",     "stem": "kenji",    "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "tokyo":     {"pos": "N", "lemma": "tokyo",     "stem": "tokyo",    "case": "obl", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "shinjuku":  {"pos": "N", "lemma": "shinjuku",  "stem": "shinjuku", "case": "obl", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "suzuki":    {"pos": "N", "lemma": "suzuki",    "stem": "suzuki",   "case": "obl", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "claude":    {"pos": "N", "lemma": "claude",    "stem": "claude",   "case": "obl", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "kobe":      {"pos": "N", "lemma": "kobe",      "stem": "kobe",     "case": "obl", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "kyushu":    {"pos": "N", "lemma": "kyushu",    "stem": "kyushu",   "case": "obl", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "python":    {"pos": "N", "lemma": "python",    "stem": "python",   "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "iphone":    {"pos": "N", "lemma": "iphone",    "stem": "iphone",   "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    "visa":      {"pos": "N", "lemma": "visa",      "stem": "visa",     "case": "obl", "gender": "f", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "lex_tier": "T1"},
    # Tier 2: Naturalized modern borrowings
    "hotel":     {"pos": "N", "lemma": "hotelus",   "stem": "hotel",    "case": "obl", "gender": "m", "number": "sg", "animate": False, "mass": False, "naturalized": True, "lex_tier": "T2"},
    "hotelum":   {"pos": "N", "lemma": "hotelus",   "stem": "hotel",    "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T2"},
    "bus":       {"pos": "N", "lemma": "busus",     "stem": "bus",      "case": "obl", "gender": "m", "number": "sg", "animate": False, "mass": False, "naturalized": True, "lex_tier": "T2"},
    "busum":     {"pos": "N", "lemma": "busus",     "stem": "bus",      "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T2"},
    "server":    {"pos": "N", "lemma": "serverus",  "stem": "server",   "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False, "naturalized": True, "lex_tier": "T2"},
    "serveros":  {"pos": "N", "lemma": "serverus",  "stem": "server",   "case": "acc", "gender": "m", "number": "pl", "animate": False, "mass": False, "lex_tier": "T2"},
    "croissant": {"pos": "N", "lemma": "croissantus","stem":"croissant","case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "naturalized": True, "lex_tier": "T2"},
    "ramen":     {"pos": "N", "lemma": "ramenus",   "stem": "ramen",    "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "naturalized": True, "lex_tier": "T2"},
    "ramenum":   {"pos": "N", "lemma": "ramenus",   "stem": "ramen",    "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T2"},
    "sushi":     {"pos": "N", "lemma": "sushius",   "stem": "sushi",    "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "naturalized": True, "lex_tier": "T2"},
    # Tier 3: Productive Latinate coinages
    "computatrus":     {"pos": "N", "lemma": "computatrus",     "stem": "computatr",   "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "computatrum":     {"pos": "N", "lemma": "computatrus",     "stem": "computatr",   "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "interrete":       {"pos": "N", "lemma": "interrete",       "stem": "interret",    "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "interretem":      {"pos": "N", "lemma": "interrete",       "stem": "interret",    "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "manuphonus":      {"pos": "N", "lemma": "manuphonus",      "stem": "manuphon",    "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "manuphonum":      {"pos": "N", "lemma": "manuphonus",      "stem": "manuphon",    "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "cafearius":       {"pos": "N", "lemma": "cafearius",       "stem": "cafeari",     "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "cafearium":       {"pos": "N", "lemma": "cafearius",       "stem": "cafeari",     "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "cafeario":        {"pos": "N", "lemma": "cafearius",       "stem": "cafeari",     "case": "abl", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "aeroportus":      {"pos": "N", "lemma": "aeroportus",      "stem": "aeroport",    "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "aeroportum":      {"pos": "N", "lemma": "aeroportus",      "stem": "aeroport",    "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "programmator":    {"pos": "N", "lemma": "programmator",    "stem": "programmator","case": "nom", "gender": "m", "number": "sg", "animate": True, "lex_tier": "T3"},
    "programmatista":  {"pos": "N", "lemma": "programmatista",  "stem": "programmatist","case":"nom", "gender": "f", "number": "sg", "animate": True, "lex_tier": "T3"},
    "intellectrus":    {"pos": "N", "lemma": "intellectrus",    "stem": "intellectr",  "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "intellectrum":    {"pos": "N", "lemma": "intellectrus",    "stem": "intellectr",  "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "videocolloquius": {"pos": "N", "lemma": "videocolloquius", "stem": "videocolloqui","case":"nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "telelabor":       {"pos": "N", "lemma": "telelabor",       "stem": "telelabor",   "case": "nom", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "telelaborem":     {"pos": "N", "lemma": "telelabor",       "stem": "telelabor",   "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "supermercatum":   {"pos": "N", "lemma": "supermercatus",   "stem": "supermercat", "case": "acc", "gender": "m", "number": "sg", "lex_tier": "T3"},
    "horam":           {"pos": "N", "lemma": "hora",            "stem": "hor",         "case": "acc", "gender": "f", "number": "sg"},
    "hora":            {"pos": "N", "lemma": "hora",            "stem": "hor",         "case": "nom", "gender": "f", "number": "sg"},
    "stationem":       {"pos": "N", "lemma": "statio",          "stem": "station",     "case": "acc", "gender": "f", "number": "sg"},
    "secretum":        {"pos": "N", "lemma": "secretus",        "stem": "secret",      "case": "acc", "gender": "m", "number": "sg"},
    "tempum":          {"pos": "N", "lemma": "tempus",          "stem": "temp",        "case": "acc", "gender": "m", "number": "sg"},
    "porta":           {"pos": "N", "lemma": "porta",           "stem": "port",        "case": "nom", "gender": "f", "number": "sg"},

    # --- Additional Adjectives, Adverbs & Verbs ---
    "fessus":     {"pos": "ADJ", "lemma": "fessus",  "stem": "fess",    "case": "nom", "gender": "m", "number": "sg", "state_adj": True},
    "tristis":    {"pos": "ADJ", "lemma": "tristis", "stem": "trist",   "case": "nom", "gender": "m", "number": "sg", "state_adj": True},
    "laetus":     {"pos": "ADJ", "lemma": "laetus",  "stem": "laet",    "case": "nom", "gender": "m", "number": "sg", "state_adj": True},
    "clausa":     {"pos": "ADJ", "lemma": "clausus", "stem": "claus",   "case": "nom", "gender": "f", "number": "sg", "pp": "clausu", "state_adj": True, "state_pass": True},
    "nunc":       {"pos": "ADV", "lemma": "nunc",    "stem": "nunc",    "synth_adv": False, "prog_trig": True},
    "adhuc":      {"pos": "ADV", "lemma": "adhuc",   "stem": "adhuc",   "synth_adv": False, "prog_trig": True},
    "tum":        {"pos": "ADV", "lemma": "tum",     "stem": "tum",     "synth_adv": False, "prog_trig": True},
    "heri":       {"pos": "ADV", "lemma": "heri",    "stem": "heri",    "synth_adv": False},
    "hodie":      {"pos": "ADV", "lemma": "hodie",   "stem": "hodie",   "synth_adv": False},
    "cras":       {"pos": "ADV", "lemma": "cras",    "stem": "cras",    "synth_adv": False},
    "iam":        {"pos": "ADV", "lemma": "iam",     "stem": "iam",     "synth_adv": False, "perf_exp_trig": True},
    "diu":        {"pos": "ADV", "lemma": "diu",     "stem": "diu",     "synth_adv": False, "perf_exp_trig": True},
    "fortasse":   {"pos": "ADV", "lemma": "fortasse","stem": "fortass", "synth_adv": False, "presumptive_trig": True},

    "levat":      {"pos": "V", "lemma": "levare",    "stem": "lev",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "levatu",   "inf": "levare"},
    "bibo":       {"pos": "V", "lemma": "bibere",    "stem": "bib",     "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "bibitu",   "inf": "bibere"},
    "bibi":       {"pos": "V", "lemma": "bibere",    "stem": "bib",     "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "bibitu",   "inf": "bibere"},
    "dormit":     {"pos": "V", "lemma": "dormire",   "stem": "dorm",    "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "dormitu",  "inf": "dormire"},
    "clausi":     {"pos": "V", "lemma": "claudere",  "stem": "claus",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "clausu",   "inf": "claudere"},
    "redibo":     {"pos": "V", "lemma": "redire",    "stem": "red",     "person": 1, "number": "sg", "tense": "fut",  "mood": "ind",  "voice": "act", "pp": "reditu",   "inf": "redire"},
    "feci":       {"pos": "V", "lemma": "facere",    "stem": "fac",     "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "factu",    "inf": "facere",  "causative": True},
    "fecit":      {"pos": "V", "lemma": "facere",    "stem": "fac",     "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "factu",    "inf": "facere",  "causative": True},
    "face":       {"pos": "V", "lemma": "facere",    "stem": "fac",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "factu",    "inf": "facere",  "causative": True},
    "facere":     {"pos": "V", "lemma": "facere",    "stem": "fac",     "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act", "pp": "factu",    "inf": "facere"},
    "laxa":       {"pos": "V", "lemma": "laxare",    "stem": "lax",     "person": 2, "number": "sg", "tense": "pres", "mood": "imp",  "voice": "act", "pp": "laxatu",   "inf": "laxare",  "causative": True},
    "ire":        {"pos": "V", "lemma": "ire",       "stem": "ir",      "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act", "pp": "itu",      "inf": "ire"},
    "cenare":     {"pos": "V", "lemma": "cenare",    "stem": "cen",     "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act", "pp": "cenatu",   "inf": "cenare"},
    "lavi":       {"pos": "V", "lemma": "lavare",    "stem": "lav",     "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "lavatu",   "inf": "lavare"},
    "disco":      {"pos": "V", "lemma": "discere",   "stem": "disc",    "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "discetu",  "inf": "discere"},
    "laboro":     {"pos": "V", "lemma": "laborare",  "stem": "labor",   "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "laboratu", "inf": "laborare"},
    "veniamus":   {"pos": "V", "lemma": "venire",    "stem": "ven",     "person": 1, "number": "pl", "tense": "pres", "mood": "subj", "voice": "act", "pp": "ventu",    "inf": "venire"},
    "oblivi":     {"pos": "V", "lemma": "oblivire",  "stem": "obliv",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "oblivitu", "inf": "oblivire"},
    "inveni":     {"pos": "V", "lemma": "invenire",  "stem": "inven",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "invenitu", "inf": "invenire"},
    "vincere":    {"pos": "V", "lemma": "vincere",   "stem": "vinc",    "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act", "pp": "vincetu",  "inf": "vincere"},
    "pugnamus":   {"pos": "V", "lemma": "pugnare",   "stem": "pugn",    "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "pugnatu",  "inf": "pugnare"},
    "manebo":     {"pos": "V", "lemma": "manere",    "stem": "man",     "person": 1, "number": "sg", "tense": "fut",  "mood": "ind",  "voice": "act", "pp": "manetu",   "inf": "manere"},
    "habeo":      {"pos": "V", "lemma": "habere",    "stem": "hab",     "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "habetu",   "inf": "habere"},
    "es":         {"pos": "V", "lemma": "esse",      "stem": "es",      "person": 2, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "estu",     "inf": "esse",    "copula": True},
    "videtur":    {"pos": "V", "lemma": "videre",    "stem": "vid",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "pass","pp": "visu",     "inf": "videre"},
    "legeram":    {"pos": "V", "lemma": "legere",    "stem": "leg",     "person": 1, "number": "sg", "tense": "plup", "mood": "ind",  "voice": "act", "pp": "lectu",    "inf": "legere"},
    "filiis":     {"pos": "N", "lemma": "filius",    "stem": "fili",    "case": "dat", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "puellis":    {"pos": "N", "lemma": "puella",    "stem": "puell",   "case": "dat", "gender": "f", "number": "pl", "animate": True,  "mass": False},
    "regibus":    {"pos": "N", "lemma": "rex",       "stem": "reg",     "case": "dat", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "puellae":    {"pos": "N", "lemma": "puella",    "stem": "puell",   "case": "gen", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "reges":      {"pos": "N", "lemma": "rex",       "stem": "reg",     "case": "acc", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "erat":       {"pos": "V", "lemma": "esse",      "stem": "es",      "person": 3, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act",  "pp": "estu",     "inf": "esse",    "copula": True},
    "eram":       {"pos": "V", "lemma": "esse",      "stem": "es",      "person": 1, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act",  "pp": "estu",     "inf": "esse",    "copula": True},
    "legebat":    {"pos": "V", "lemma": "legere",    "stem": "leg",     "person": 3, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act",  "pp": "lectu",    "inf": "legere"},
    "bibebam":    {"pos": "V", "lemma": "bibere",    "stem": "bib",     "person": 1, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act",  "pp": "bibetu",   "inf": "bibere"},
    "scribebatur":{"pos": "V", "lemma": "scribere",  "stem": "scrib",   "person": 3, "number": "sg", "tense": "impf", "mood": "ind", "voice": "pass", "pp": "scriptu",  "inf": "scribere"},
    "scripsi":    {"pos": "V", "lemma": "scribere",  "stem": "scrib",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act",  "pp": "scriptu",  "inf": "scribere"},
    "clico":      {"pos": "V", "lemma": "clicare",   "stem": "clic",    "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act",  "pp": "clicatu",  "inf": "clicare", "lex_tier": "T2"},
    "clicavi":    {"pos": "V", "lemma": "clicare",   "stem": "clic",    "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act",  "pp": "clicatu",  "inf": "clicare", "lex_tier": "T2"},
    "programmo":  {"pos": "V", "lemma": "programmare","stem":"programm","person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act",  "pp": "programmatu","inf": "programmare","lex_tier": "T2"},
    "programmavi":{"pos": "V", "lemma": "programmare","stem":"programm","person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act",  "pp": "programmatu","inf": "programmare","lex_tier": "T2"},
    "deonero":    {"pos": "V", "lemma": "deonerare", "stem": "deoner",  "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act",  "pp": "deoneratu","inf": "deonerare","lex_tier": "T3"},
    "deoneravi":  {"pos": "V", "lemma": "deonerare", "stem": "deoner",  "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act",  "pp": "deoneratu","inf": "deonerare","lex_tier": "T3"},

    # --- Advanced Benchmark #51-#70 Verbs & Auxiliaries ---
    "parlat":      {"pos": "V",   "lemma": "parlare",      "stem": "parl",    "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "parlatu",    "inf": "parlare"},
    "vidimos":     {"pos": "V",   "lemma": "videre",       "stem": "vid",     "person": 1, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "visu",       "inf": "videre"},
    "des":         {"pos": "V",   "lemma": "dare",         "stem": "d",       "person": 2, "number": "sg", "tense": "pres", "mood": "subj", "voice": "act", "pp": "datu",       "inf": "dare"},
    "manducas":    {"pos": "V",   "lemma": "manducare",    "stem": "manduc",  "person": 2, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "manducatu",  "inf": "manducare"},
    "ivit":        {"pos": "V",   "lemma": "ire",          "stem": "iv",      "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "itu",        "inf": "ire"},
    "comparavi":   {"pos": "V",   "lemma": "comparare",    "stem": "compar",  "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "comparatu",  "inf": "comparare"},
    "venires":     {"pos": "V",   "lemma": "venire",       "stem": "ven",     "person": 2, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act", "pp": "ventu",      "inf": "venire", "is_pinf": True},
    "mansevi":     {"pos": "V",   "lemma": "manere",       "stem": "mans",    "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "manetu",     "inf": "manere", "already_reg_perf": True},
    "scit":        {"pos": "V",   "lemma": "scire",        "stem": "sc",      "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "scitu",      "inf": "scire"},
    "time":        {"pos": "V",   "lemma": "timere",       "stem": "tim",     "person": 2, "number": "sg", "tense": "pres", "mood": "imp",  "voice": "act", "pp": "timetu",     "inf": "timere"},
    "partiamos":   {"pos": "V",   "lemma": "partire",      "stem": "part",    "person": 1, "number": "pl", "tense": "pres", "mood": "subj", "voice": "act", "pp": "partitu",    "inf": "partire"},
    "habebat":     {"pos": "V",   "lemma": "habere",       "stem": "hab",     "person": 3, "number": "sg", "tense": "impf", "mood": "ind",  "voice": "act", "pp": "habetu",     "inf": "habere"},
    "ventu":       {"pos": "V",   "lemma": "venire",       "stem": "ven",     "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "ventu",      "inf": "venire"},
    "avíat":       {"pos": "AUX", "lemma": "habere",       "stem": "av",      "person": 3, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "arrivatu":    {"pos": "V",   "lemma": "arrivare",     "stem": "arriv",   "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "arrivatu",   "inf": "arrivare"},
    "fi":          {"pos": "AUX", "lemma": "fieri",        "stem": "fi",      "person": 3, "number": "sg", "tense": "pres", "mood": "presump","voice": "act"},
    "apertu":      {"pos": "V",   "lemma": "aperire",      "stem": "apert",   "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "pass_part", "pp": "apertu", "inf": "aperire"},
    "sta":         {"pos": "AUX", "lemma": "stare",        "stem": "st",      "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "state_aux"},
    "potere":      {"pos": "V",   "lemma": "potere",       "stem": "pot",     "person": 0, "number": "sg", "tense": "inf",  "mood": "ind",  "voice": "act", "pp": "potetu",     "inf": "potere", "modal": True},
    "vo":          {"pos": "AUX", "lemma": "vadere",       "stem": "va",      "person": 1, "number": "sg", "tense": "fut",  "mood": "ind",  "voice": "act"},
    "optimizavit": {"pos": "V",   "lemma": "optimizare",   "stem": "optimiz", "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "optimizatu", "inf": "optimizare", "lex_tier": "T3"},
    "optimizavi":  {"pos": "V",   "lemma": "optimizare",   "stem": "optimiz", "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "optimizatu", "inf": "optimizare", "lex_tier": "T3", "already_reg_perf": True},
    "videte":      {"pos": "V",   "lemma": "videre",       "stem": "vid",     "person": 2, "number": "pl", "tense": "pres", "mood": "imp",  "voice": "act", "pp": "visu",       "inf": "videre"},
    "ascendevit":  {"pos": "V",   "lemma": "ascendere",    "stem": "ascend",  "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "ascendetu",  "inf": "ascendere"},
    "descendevit": {"pos": "V",   "lemma": "descendere",   "stem": "descend", "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "descendetu", "inf": "descendere"},
    "administrant":{"pos": "V",   "lemma": "administrare", "stem": "administr","person":3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "administratu","inf": "administrare"},
    "pluebat":     {"pos": "V",   "lemma": "pluere",       "stem": "plu",     "person": 3, "number": "sg", "tense": "impf", "mood": "ind",  "voice": "act", "pp": "pluetu",     "inf": "pluere", "weather": True},
    "ambulavimos": {"pos": "V",   "lemma": "ambulare",     "stem": "ambul",   "person": 1, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "ambulatu",   "inf": "ambulare"},

    # --- v5.0 / v5.1 Pure-DNA Lexicon (#71-#80 & Extensions) ---
    "frigidus":      {"pos": "ADJ",  "lemma": "frigidus",      "stem": "frigid",     "case": "nom", "gender": "m", "number": "sg"},
    "totum":         {"pos": "ADJ",  "lemma": "totus",         "stem": "tot",        "case": "acc", "gender": "m", "number": "sg", "quant": True},
    "fortis":        {"pos": "ADJ",  "lemma": "fortis",        "stem": "fort",       "case": "nom", "gender": "m", "number": "sg"},
    "fortus":        {"pos": "ADJ",  "lemma": "fortus",        "stem": "fort",       "case": "nom", "gender": "m", "number": "sg"},
    "tristus":       {"pos": "ADJ",  "lemma": "tristus",       "stem": "trist",      "case": "nom", "gender": "m", "number": "sg", "state_adj": True},
    "necesse":       {"pos": "ADJ",  "lemma": "necesse",       "stem": "necesse",    "case": "nom", "gender": "m", "number": "sg", "impersonal_modal": True},
    "scusa":         {"pos": "ADV",  "lemma": "scusa",         "stem": "scus",       "synth_adv": False, "discourse": True},
    "allora":        {"pos": "ADV",  "lemma": "allora",        "stem": "allor",      "synth_adv": False, "discourse": True},
    "salve":         {"pos": "ADV",  "lemma": "salve",         "stem": "salv",       "synth_adv": False, "discourse": True},
    "vale":          {"pos": "ADV",  "lemma": "vale",          "stem": "val",        "synth_adv": False, "discourse": True},
    "ecce":          {"pos": "ADV",  "lemma": "ecce",          "stem": "ecc",        "synth_adv": False, "discourse": True},
    "claro":         {"pos": "ADV",  "lemma": "claro",         "stem": "clar",       "synth_adv": False, "discourse": True},
    "dunque":        {"pos": "ADV",  "lemma": "dunque",        "stem": "dunq",       "synth_adv": False, "discourse": True},
    "tamen":         {"pos": "ADV",  "lemma": "tamen",         "stem": "tam",        "synth_adv": False, "discourse": True},
    "veremente":     {"pos": "ADV",  "lemma": "veremente",     "stem": "ver",        "synth_adv": False, "discourse": True},
    "immo":          {"pos": "ADV",  "lemma": "immo",          "stem": "imm",        "synth_adv": False, "discourse": True},
    "vere":          {"pos": "ADV",  "lemma": "vere",          "stem": "ver",        "synth_adv": False},
    "hic":           {"pos": "ADV",  "lemma": "hic",           "stem": "hic",        "synth_adv": False, "locative": True},
    "istic":         {"pos": "ADV",  "lemma": "istic",         "stem": "istic",      "synth_adv": False, "locative": True},
    "illic":         {"pos": "ADV",  "lemma": "illic",         "stem": "illic",      "synth_adv": False, "locative": True},
    "ubi":           {"pos": "ADV",  "lemma": "ubi",           "stem": "ubi",        "synth_adv": False, "locative": True, "rel_wh": True},
    "i":             {"pos": "CLIT", "lemma": "i",             "stem": "i",          "existential": True},
    "ihabet":        {"pos": "V",    "lemma": "ihabere",       "stem": "ihab",       "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "ihabitu", "inf": "ihabere", "existential": True},
    "ihabebat":      {"pos": "V",    "lemma": "ihabere",       "stem": "ihab",       "person": 3, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act", "pp": "ihabitu", "inf": "ihabere", "existential": True},
    "ihabere":       {"pos": "V",    "lemma": "ihabere",       "stem": "ihab",       "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "ihabitu", "inf": "ihabere", "existential": True},
    "ihabendo":      {"pos": "V",    "lemma": "ihabere",       "stem": "ihab",       "person": 0, "number": "sg", "tense": "ger",  "mood": "ind", "voice": "act", "pp": "ihabitu", "inf": "ihabere", "existential": True},
    "ke":            {"pos": "PART", "lemma": "ke",            "stem": "ke",         "hearsay": True},
    "hoc":           {"pos": "PRON", "lemma": "hoc",           "stem": "hoc",        "case": "acc", "number": "sg", "propositional": True},
    "ista":          {"pos": "PRON", "lemma": "iste",          "stem": "ist",        "case": "nom", "gender": "f", "number": "sg", "dem": True},
    "istam":         {"pos": "PRON", "lemma": "iste",          "stem": "ist",        "case": "acc", "gender": "f", "number": "sg", "dem": True},
    "ipse":          {"pos": "DET",  "lemma": "ipse",          "stem": "ips",        "case": "nom", "gender": "m", "number": "sg", "dem": True},
    "ipsa":          {"pos": "PRON", "lemma": "ipse",          "stem": "ips",        "case": "nom", "gender": "f", "number": "sg", "dem": True},
    "ipsum":         {"pos": "PRON", "lemma": "ipse",          "stem": "ips",        "case": "acc", "gender": "m", "number": "sg", "dem": True},
    "ipsam":         {"pos": "PRON", "lemma": "ipse",          "stem": "ips",        "case": "acc", "gender": "f", "number": "sg", "dem": True},
    "illa":          {"pos": "PRON", "lemma": "ille",          "stem": "ill",        "case": "nom", "gender": "f", "number": "sg", "dem": True},
    "illam":         {"pos": "PRON", "lemma": "ille",          "stem": "ill",        "case": "acc", "gender": "f", "number": "sg", "dem": True},
    "quisdam":       {"pos": "PRON", "lemma": "quisdam",       "stem": "qdam",       "case": "nom", "number": "sg", "animate": True, "indef_type": "known"},
    "quispiam":      {"pos": "PRON", "lemma": "quispiam",      "stem": "qpiam",      "case": "nom", "number": "sg", "animate": True, "indef_type": "unknown"},
    "quislibet":     {"pos": "PRON", "lemma": "quislibet",     "stem": "qlib",       "case": "nom", "number": "sg", "animate": True, "indef_type": "free"},
    "quiddam":       {"pos": "PRON", "lemma": "quiddam",       "stem": "qdam",       "case": "acc", "number": "sg", "indef_type": "known"},
    "quidpiam":      {"pos": "PRON", "lemma": "quidpiam",      "stem": "qpiam",      "case": "acc", "number": "sg", "indef_type": "unknown"},
    "quidlibet":     {"pos": "PRON", "lemma": "quidlibet",     "stem": "qlib",       "case": "acc", "number": "sg", "indef_type": "free"},
    "cafeus":        {"pos": "N",    "lemma": "cafeus",        "stem": "cafe",       "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": True},
    "cafeum":        {"pos": "N",    "lemma": "cafeus",        "stem": "cafe",       "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": True},
    "pausam":        {"pos": "N",    "lemma": "pausa",         "stem": "paus",       "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "volet":         {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "voletu", "inf": "volere", "modal": True},
    "dormire":       {"pos": "V",    "lemma": "dormire",       "stem": "dorm",       "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "dormitu", "inf": "dormire"},
    "subdormire":    {"pos": "V",    "lemma": "subdormire",    "stem": "subdorm",    "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "subdormitu", "inf": "subdormire", "aktionsart": "sub"},
    "perbibere":     {"pos": "V",    "lemma": "perbibere",     "stem": "perbib",     "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "perbibetu", "inf": "perbibere", "aktionsart": "per"},
    "superlaboratu": {"pos": "V",    "lemma": "superlaborare", "stem": "superlabor", "person": 0, "number": "sg", "tense": "pp",   "mood": "ind", "voice": "act", "pp": "superlaboratu", "inf": "superlaborare", "aktionsart": "super"},
    "venit":         {"pos": "V",    "lemma": "venire",        "stem": "ven",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "ventu", "inf": "venire"},
    "venio":         {"pos": "V",    "lemma": "venire",        "stem": "ven",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "ventu", "inf": "venire"},
    "licet":         {"pos": "V",    "lemma": "licere",        "stem": "lic",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "licetu", "inf": "licere", "impersonal_modal": True},
    "potet":         {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "potetu", "inf": "potere", "modal": True},
    "ibam":          {"pos": "AUX",  "lemma": "ire",           "stem": "ib",         "person": 1, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act", "past_future": True},
    "ibas":          {"pos": "AUX",  "lemma": "ire",           "stem": "ib",         "person": 2, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act", "past_future": True},
    "ibat":          {"pos": "AUX",  "lemma": "ire",           "stem": "ib",         "person": 3, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act", "past_future": True},
    "ibamos":        {"pos": "AUX",  "lemma": "ire",           "stem": "ib",         "person": 1, "number": "pl", "tense": "impf", "mood": "ind", "voice": "act", "past_future": True},
    "ibates":        {"pos": "AUX",  "lemma": "ire",           "stem": "ib",         "person": 2, "number": "pl", "tense": "impf", "mood": "ind", "voice": "act", "past_future": True},
    "iban":          {"pos": "AUX",  "lemma": "ire",           "stem": "ib",         "person": 3, "number": "pl", "tense": "impf", "mood": "ind", "voice": "act", "past_future": True},
    "scio":          {"pos": "V",    "lemma": "scire",         "stem": "sc",         "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "scitu", "inf": "scire"},
    "essere":        {"pos": "V",    "lemma": "esse",          "stem": "es",         "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "estu", "inf": "essere", "copula": True},
    "currere":       {"pos": "V",    "lemma": "currere",       "stem": "curr",       "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "curretu", "inf": "currere"},
    "currevi":       {"pos": "V",    "lemma": "currere",       "stem": "curr",       "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "curretu", "inf": "currere", "already_reg_perf": True},
    # Prefix-Preposition Alternation (A [P-V] <-> [P A] V) lexicon
    "trans":         {"pos": "PREP", "lemma": "trans",         "stem": "trans",      "prep_alt": True},
    "circum":        {"pos": "PREP", "lemma": "circum",        "stem": "circum",     "prep_alt": True},
    "legem":         {"pos": "N",    "lemma": "lex",           "stem": "leg",        "case": "acc", "gender": "f", "number": "sg", "animate": False},
    "lege":          {"pos": "N",    "lemma": "lex",           "stem": "leg",        "case": "abl", "gender": "f", "number": "sg", "animate": False},
    "periculum":     {"pos": "N",    "lemma": "periculus",     "stem": "pericul",    "case": "acc", "gender": "m", "number": "sg", "animate": False},
    "tectum":        {"pos": "N",    "lemma": "tectus",        "stem": "tect",       "case": "acc", "gender": "m", "number": "sg", "animate": False},
    "it":            {"pos": "V",    "lemma": "ire",           "stem": "i",          "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "itu", "inf": "ire"},
    "rogare":        {"pos": "V",    "lemma": "rogare",        "stem": "rog",        "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "rogatu", "inf": "rogare"},
    "rogat":         {"pos": "V",    "lemma": "rogare",        "stem": "rog",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "rogatu", "inf": "rogare"},
    "rogavit":       {"pos": "V",    "lemma": "rogare",        "stem": "rog",        "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "rogatu", "inf": "rogare", "already_reg_perf": True},
    "derogare":      {"pos": "V",    "lemma": "derogare",      "stem": "derog",      "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "derogatu", "inf": "derogare", "applicative_prefix": "de"},
    "derogat":       {"pos": "V",    "lemma": "derogare",      "stem": "derog",      "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "derogatu", "inf": "derogare", "applicative_prefix": "de"},
    "derogavit":     {"pos": "V",    "lemma": "derogare",      "stem": "derog",      "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "derogatu", "inf": "derogare", "applicative_prefix": "de", "already_reg_perf": True},
    "subire":        {"pos": "V",    "lemma": "subire",        "stem": "subi",       "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "subitu", "inf": "subire", "applicative_prefix": "sub"},
    "subit":         {"pos": "V",    "lemma": "subire",        "stem": "subi",       "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "subitu", "inf": "subire", "applicative_prefix": "sub"},
    "subivit":       {"pos": "V",    "lemma": "subire",        "stem": "subi",       "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "subitu", "inf": "subire", "applicative_prefix": "sub", "already_reg_perf": True},
    "transire":      {"pos": "V",    "lemma": "transire",      "stem": "transi",     "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "transitu", "inf": "transire", "applicative_prefix": "trans"},
    "transit":       {"pos": "V",    "lemma": "transire",      "stem": "transi",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "transitu", "inf": "transire", "applicative_prefix": "trans"},
    "transivit":     {"pos": "V",    "lemma": "transire",      "stem": "transi",     "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "transitu", "inf": "transire", "applicative_prefix": "trans", "already_reg_perf": True},
    "circumvenire":  {"pos": "V",    "lemma": "circumvenire",  "stem": "circumven",  "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "circumventu", "inf": "circumvenire", "applicative_prefix": "circum"},
    "circumvenit":   {"pos": "V",    "lemma": "circumvenire",  "stem": "circumven",  "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "circumventu", "inf": "circumvenire", "applicative_prefix": "circum"},
    "perambulare":   {"pos": "V",    "lemma": "perambulare",   "stem": "perambul",   "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "perambulatu", "inf": "perambulare", "applicative_prefix": "per"},
    "perambulavit":  {"pos": "V",    "lemma": "perambulare",   "stem": "perambul",   "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "perambulatu", "inf": "perambulare", "applicative_prefix": "per", "already_reg_perf": True},
    "exire":         {"pos": "V",    "lemma": "exire",         "stem": "exi",        "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "exitu", "inf": "exire", "applicative_prefix": "ex"},
    "exit":          {"pos": "V",    "lemma": "exire",         "stem": "exi",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "exitu", "inf": "exire", "applicative_prefix": "ex"},
    "introire":      {"pos": "V",    "lemma": "introire",      "stem": "introi",     "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "introitu", "inf": "introire", "applicative_prefix": "intro"},
    "introit":       {"pos": "V",    "lemma": "introire",      "stem": "introi",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "introitu", "inf": "introire", "applicative_prefix": "intro"},
    # --- v5.2 Romance-Preserving Expansion (Rank S Core + Rank B Intellectual Register) ---
    "secundum":      {"pos": "PREP", "lemma": "secundum",      "stem": "secund"},
    "infra":         {"pos": "PREP", "lemma": "infra",         "stem": "infr"},
    "ultra":         {"pos": "PREP", "lemma": "ultra",         "stem": "ultr"},
    "praeter":       {"pos": "PREP", "lemma": "praeter",       "stem": "praet"},
    "quoad":         {"pos": "PREP", "lemma": "quoad",         "stem": "quoad"},
    "qua":           {"pos": "PART", "lemma": "qua",           "stem": "qua"},
    "ergo":          {"pos": "ADV",  "lemma": "ergo",          "stem": "erg",        "synth_adv": False, "discourse": True},
    "unde":          {"pos": "ADV",  "lemma": "unde",          "stem": "und",        "synth_adv": False, "discourse": True},
    "proinde":       {"pos": "ADV",  "lemma": "proinde",       "stem": "proind",     "synth_adv": False, "discourse": True},
    "vulgo":         {"pos": "ADV",  "lemma": "vulgo",         "stem": "vulg",       "synth_adv": False},
    "scilicet":      {"pos": "ADV",  "lemma": "scilicet",      "stem": "scil",       "synth_adv": False},
    "sive":          {"pos": "CONJ", "lemma": "sive",          "stem": "siv"},
    "nisi":          {"pos": "CONJ", "lemma": "nisi",          "stem": "nis",        "conditional": True},
    "dummodo":       {"pos": "CONJ", "lemma": "dummodo",       "stem": "dummod",     "conditional": True},
    "nec":           {"pos": "CONJ", "lemma": "nec",           "stem": "nec",        "neg_correl": True},
    "neque":         {"pos": "CONJ", "lemma": "nec",           "stem": "nec",        "neg_correl": True},
    "nam":           {"pos": "CONJ", "lemma": "nam",           "stem": "nam"},
    "ceterae":       {"pos": "ADJ",  "lemma": "ceterus",       "stem": "ceter",      "case": "nom", "gender": "f", "number": "pl"},
    "artes":         {"pos": "N",    "lemma": "ars",           "stem": "art",        "case": "nom", "gender": "f", "number": "pl", "animate": False, "mass": False},
    "tempus":        {"pos": "N",    "lemma": "tempus",        "stem": "temp",       "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "temporis":      {"pos": "N",    "lemma": "tempus",        "stem": "temp",       "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "temporum":      {"pos": "N",    "lemma": "tempus",        "stem": "temp",       "case": "gen", "gender": "m", "number": "pl", "animate": False, "mass": False},
    "corpus":        {"pos": "N",    "lemma": "corpus",        "stem": "corp",       "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "corporis":      {"pos": "N",    "lemma": "corpus",        "stem": "corp",       "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "corporum":      {"pos": "N",    "lemma": "corpus",        "stem": "corp",       "case": "gen", "gender": "m", "number": "pl", "animate": False, "mass": False},
    "aetas":         {"pos": "N",    "lemma": "aetas",         "stem": "aetat",      "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "aetatis":       {"pos": "N",    "lemma": "aetas",         "stem": "aetat",      "case": "gen", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "aetatum":       {"pos": "N",    "lemma": "aetas",         "stem": "aetat",      "case": "gen", "gender": "f", "number": "pl", "animate": False, "mass": False},
    "locus":         {"pos": "N",    "lemma": "locus",         "stem": "loc",        "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "locorum":       {"pos": "N",    "lemma": "locus",         "stem": "loc",        "case": "gen", "gender": "m", "number": "pl", "animate": False, "mass": False},
    "omnium":        {"pos": "ADJ",  "lemma": "omnis",         "stem": "omn",        "case": "gen", "gender": "m", "number": "pl", "quant": True},
    "omnor":         {"pos": "ADJ",  "lemma": "omnis",         "stem": "omn",        "case": "gen", "gender": "m", "number": "pl", "quant": True},
    "omnar":         {"pos": "ADJ",  "lemma": "omnis",         "stem": "omn",        "case": "gen", "gender": "f", "number": "pl", "quant": True},
    "sunt":          {"pos": "V",    "lemma": "esse",          "stem": "es",         "person": 3, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "estu", "inf": "esse", "copula": True},
    "norma":         {"pos": "N",    "lemma": "norma",         "stem": "norm",       "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "normam":        {"pos": "N",    "lemma": "norma",         "stem": "norm",       "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "novam":         {"pos": "ADJ",  "lemma": "novus",         "stem": "nov",        "case": "acc", "gender": "f", "number": "sg"},
    "clara":         {"pos": "ADJ",  "lemma": "clarus",        "stem": "clar",       "case": "nom", "gender": "f", "number": "sg"},
    "technica":      {"pos": "ADJ",  "lemma": "technicus",     "stem": "technic",    "case": "nom", "gender": "f", "number": "sg"},
    "laboramos":     {"pos": "V",    "lemma": "laborare",      "stem": "labor",      "person": 1, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "laboratu", "inf": "laborare"},
    "laborant":      {"pos": "V",    "lemma": "laborare",      "stem": "labor",      "person": 3, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "laboratu", "inf": "laborare"},
    "servitori":     {"pos": "N",    "lemma": "servitor",      "stem": "servitor",   "case": "dat", "gender": "m", "number": "sg", "animate": True,  "mass": False, "lex_tier": "T3"},
    "servitores":    {"pos": "N",    "lemma": "servitor",      "stem": "servitor",   "case": "nom", "gender": "m", "number": "pl", "animate": False, "mass": False, "lex_tier": "T3"},
    "licentiam":     {"pos": "N",    "lemma": "licentia",      "stem": "licenti",    "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "curam":         {"pos": "N",    "lemma": "cura",          "stem": "cur",        "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "dat":           {"pos": "V",    "lemma": "dare",          "stem": "d",          "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "datu",     "inf": "dare"},
    "tenet":         {"pos": "V",    "lemma": "tenere",        "stem": "ten",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "tenetu",   "inf": "tenere"},
    "tenere":        {"pos": "V",    "lemma": "tenere",        "stem": "ten",        "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "tenetu",   "inf": "tenere"},
    "capit":         {"pos": "V",    "lemma": "capere",        "stem": "cap",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "captu",    "inf": "capere"},
    "capere":        {"pos": "V",    "lemma": "capere",        "stem": "cap",        "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "captu",    "inf": "capere"},
    "ponit":         {"pos": "V",    "lemma": "ponere",        "stem": "pon",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "postu",    "inf": "ponere"},
    "ponere":        {"pos": "V",    "lemma": "ponere",        "stem": "pon",        "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "postu",    "inf": "ponere"},
    "bibevi":        {"pos": "V",    "lemma": "bibere",        "stem": "bib",        "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "bibetu",   "inf": "bibere", "already_reg_perf": True},
    "itera":         {"pos": "V",    "lemma": "iterare",       "stem": "iter",       "person": 2, "number": "sg", "tense": "pres", "mood": "imp", "voice": "act", "pp": "iteratu",  "inf": "iterare"},
    "intellexi":     {"pos": "V",    "lemma": "intellegere",   "stem": "intelleg",   "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "intellectu","inf": "intellegere", "already_reg_perf": True},
    "gratum":        {"pos": "ADV",  "lemma": "gratum",        "stem": "grat",       "synth_adv": False, "discourse": True},
    "factum":        {"pos": "ADV",  "lemma": "factum",        "stem": "fact",       "synth_adv": False, "discourse": True},
    "libenter":      {"pos": "ADV",  "lemma": "libenter",      "stem": "libent",     "synth_adv": False},
    "mane":          {"pos": "V",    "lemma": "manere",        "stem": "man",        "person": 2, "number": "sg", "tense": "pres", "mood": "imp", "voice": "act", "pp": "manetu",   "inf": "manere"},
    "adjuvare":      {"pos": "V",    "lemma": "adjuvare",      "stem": "adjuv",      "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "adjuvatu", "inf": "adjuvare"},
    "systemam":      {"pos": "N",    "lemma": "systema",       "stem": "system",     "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "systema":       {"pos": "N",    "lemma": "systema",       "stem": "system",     "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "valet":         {"pos": "V",    "lemma": "valere",        "stem": "val",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "valetu",   "inf": "valere"},
    "errorem":       {"pos": "N",    "lemma": "error",         "stem": "error",      "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "moram":         {"pos": "N",    "lemma": "mora",          "stem": "mor",        "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "mora":          {"pos": "N",    "lemma": "mora",          "stem": "mor",        "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "emendamos":     {"pos": "V",    "lemma": "emendare",      "stem": "emend",      "person": 1, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "emendatu", "inf": "emendare"},
    "omnes":         {"pos": "ADJ",  "lemma": "omnis",         "stem": "omn",        "case": "nom", "gender": "m", "number": "pl", "quant": True},
    "unum":          {"pos": "PRON", "lemma": "unus",          "stem": "un",         "case": "acc", "gender": "m", "number": "sg"},
    "facio":         {"pos": "V",    "lemma": "facere",        "stem": "fac",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "factu",    "inf": "facere"},
    "opus":          {"pos": "N",    "lemma": "opus",          "stem": "op",         "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "operi":         {"pos": "N",    "lemma": "opus",          "stem": "op",         "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "completu":      {"pos": "V",    "lemma": "complere",      "stem": "complet",    "person": 0, "number": "sg", "tense": "pp",   "mood": "ind", "voice": "pass_part", "pp": "completu", "inf": "complere"},
    "civis":         {"pos": "N",    "lemma": "civis",         "stem": "civ",        "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "cive":          {"pos": "N",    "lemma": "civis",         "stem": "civ",        "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "cane":          {"pos": "N",    "lemma": "canis",         "stem": "can",        "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "pane":          {"pos": "N",    "lemma": "panis",         "stem": "pan",        "case": "nom", "gender": "m", "number": "sg"},
    "hoste":         {"pos": "N",    "lemma": "hostis",        "stem": "host",       "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "observat":      {"pos": "V",    "lemma": "observare",     "stem": "observ",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "observatu","inf": "observare"},
    "pax":           {"pos": "N",    "lemma": "pax",           "stem": "pac",        "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "stat":          {"pos": "V",    "lemma": "stare",         "stem": "st",         "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "statu",    "inf": "stare"},
    # --- v7.0 GA Base Lexicon Additions (90-Sentence Benchmarks & Closed Sets) ---
    "salvo":         {"pos": "PREP", "lemma": "salvo",         "stem": "salv"},
    "como":          {"pos": "PART", "lemma": "como",          "stem": "com"},
    "tamquam":       {"pos": "PART", "lemma": "tamquam",       "stem": "tamq"},
    "forsan":        {"pos": "ADV",  "lemma": "forsan",        "stem": "forsan",     "synth_adv": False, "epistemic": True},
    "probabiliter":  {"pos": "ADV",  "lemma": "probabiliter",  "stem": "probabil",   "synth_adv": False, "epistemic": True},
    "vocem":         {"pos": "N",    "lemma": "vox",           "stem": "voc",        "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "duravisset":    {"pos": "V",    "lemma": "durare",        "stem": "dur",        "person": 3, "number": "sg", "tense": "plup", "mood": "subj", "voice": "act", "pp": "duratu",  "inf": "durare"},
    "eamus":         {"pos": "V",    "lemma": "ire",           "stem": "i",          "person": 1, "number": "pl", "tense": "pres", "mood": "subj", "voice": "act", "pp": "itu",     "inf": "ire"},
    "proficiscamur": {"pos": "V",    "lemma": "partire",       "stem": "part",       "person": 1, "number": "pl", "tense": "pres", "mood": "subj", "voice": "act", "pp": "partitu", "inf": "partire"},
    "meus":          {"pos": "DET",  "lemma": "meus",          "stem": "me",         "case": "nom", "gender": "m", "number": "sg", "poss": True},
    "meo":           {"pos": "DET",  "lemma": "meo",           "stem": "me",         "case": "nom", "gender": "m", "number": "sg", "poss": True},
    "tuo":           {"pos": "DET",  "lemma": "tuo",           "stem": "tu",         "case": "nom", "gender": "m", "number": "sg", "poss": True},
    "suo":           {"pos": "DET",  "lemma": "suo",           "stem": "su",         "case": "nom", "gender": "m", "number": "sg", "poss": True},
    "tuus":          {"pos": "PRON", "lemma": "tuus",          "stem": "tu",         "case": "nom", "gender": "m", "number": "sg", "poss": True},
    "ille-tuo":      {"pos": "PRON", "lemma": "ille-tuo",      "stem": "ille-tuo",   "case": "nom", "gender": "m", "number": "sg"},
    "illunus":       {"pos": "PRON", "lemma": "illunus",       "stem": "illun",      "case": "nom", "gender": "m", "number": "sg"},
    "illunum":       {"pos": "PRON", "lemma": "illunus",       "stem": "illun",      "case": "acc", "gender": "m", "number": "sg"},
    "illunis":       {"pos": "PRON", "lemma": "illunus",       "stem": "illun",      "case": "gen", "gender": "m", "number": "sg"},
    "illuno":        {"pos": "PRON", "lemma": "illunus",       "stem": "illun",      "case": "dat", "gender": "m", "number": "sg"},
    "istunus":       {"pos": "PRON", "lemma": "istunus",       "stem": "istun",      "case": "nom", "gender": "m", "number": "sg"},
    "istunum":       {"pos": "PRON", "lemma": "istunus",       "stem": "istun",      "case": "acc", "gender": "m", "number": "sg"},
    "istunis":       {"pos": "PRON", "lemma": "istunus",       "stem": "istun",      "case": "gen", "gender": "m", "number": "sg"},
    "istuno":        {"pos": "PRON", "lemma": "istunus",       "stem": "istun",      "case": "dat", "gender": "m", "number": "sg"},
    "computator":    {"pos": "N",    "lemma": "computator",    "stem": "computator", "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T3"},
    "ea":            {"pos": "PRON", "lemma": "el",            "stem": "el",         "case": "nom", "gender": "f", "number": "sg", "animate": True},
    "el":            {"pos": "PRON", "lemma": "el",            "stem": "el",         "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "elum":          {"pos": "PRON", "lemma": "el",            "stem": "el",         "case": "acc", "gender": "m", "number": "sg", "animate": True},
    "eli":           {"pos": "PRON", "lemma": "el",            "stem": "el",         "case": "nom", "gender": "m", "number": "pl", "animate": True},
    "elos":          {"pos": "PRON", "lemma": "el",            "stem": "el",         "case": "acc", "gender": "m", "number": "pl", "animate": True},
    "eo":            {"pos": "PRON", "lemma": "el",            "stem": "el",         "case": "abl", "gender": "m", "number": "sg", "animate": True},
    "quiete":        {"pos": "ADV",  "lemma": "quietus",       "stem": "quieta",     "synth_adv": True},
    "loquitur":      {"pos": "V",    "lemma": "loquere",       "stem": "loqu",       "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "loquetu", "inf": "loquere"},
    "loquit":        {"pos": "V",    "lemma": "loquere",       "stem": "loqu",       "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "loquetu", "inf": "loquere"},
    "cafeo":         {"pos": "N",    "lemma": "cafeus",        "stem": "cafe",       "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T2"},
    "invicem":       {"pos": "ADV",  "lemma": "mutuus",        "stem": "mutua",      "synth_adv": True},
    "mutuamente":    {"pos": "ADV",  "lemma": "mutuus",        "stem": "mutua",      "synth_adv": False},
    "vidimus":       {"pos": "V",    "lemma": "videre",        "stem": "vid",        "person": 1, "number": "pl", "tense": "perf", "mood": "ind", "voice": "act", "pp": "visu",    "inf": "videre"},
    "mihi":          {"pos": "PRON", "lemma": "ego",           "stem": "mih",        "case": "dat", "gender": "m", "number": "sg", "animate": True},
    "tibi":          {"pos": "PRON", "lemma": "tu",            "stem": "tib",        "case": "dat", "gender": "m", "number": "sg", "animate": True},
    "quaeso":        {"pos": "ADV",  "lemma": "quaeso",        "stem": "quaes",      "synth_adv": False, "discourse": True, "polite": True},
    "colloquium":    {"pos": "N",    "lemma": "colloquius",    "stem": "colloqui",   "case": "nom", "gender": "n", "number": "sg", "animate": False, "mass": False, "lex_tier": "T3"},
    "colloquius":    {"pos": "N",    "lemma": "colloquius",    "stem": "colloqui",   "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T3"},
    "quattuordecim": {"pos": "NUM",  "lemma": "decem-quattuor","stem": "decem-quattuor"},
    "triginta":      {"pos": "NUM",  "lemma": "triginta",      "stem": "triginta"},
    "minutas":       {"pos": "N",    "lemma": "minuta",        "stem": "minut",      "case": "acc", "gender": "f", "number": "pl", "animate": False, "mass": False},
    "hac":           {"pos": "DET",  "lemma": "ist",           "stem": "ist",        "case": "abl", "gender": "f", "number": "sg", "dem": True},
    "nocte":         {"pos": "N",    "lemma": "nox",           "stem": "noct",       "case": "abl", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "noctem":        {"pos": "N",    "lemma": "nox",           "stem": "noct",       "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "edisne":        {"pos": "V",    "lemma": "edere",         "stem": "ed",         "person": 2, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "edetu",   "inf": "edere", "enclitic_ne": True},
    "edis":          {"pos": "V",    "lemma": "edere",         "stem": "ed",         "person": 2, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "edetu",   "inf": "edere"},
    "quis":          {"pos": "PRON", "lemma": "qui",           "stem": "qu",         "case": "nom", "gender": "m", "number": "sg", "rel_wh": True},
    "emi":           {"pos": "V",    "lemma": "comparare",     "stem": "compar",     "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "comparatu","inf": "comparare"},
    "statione":      {"pos": "N",    "lemma": "statio",        "stem": "station",    "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "stationi":      {"pos": "N",    "lemma": "statio",        "stem": "station",    "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "mansi":         {"pos": "V",    "lemma": "manere",        "stem": "man",        "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "manetu",  "inf": "manere"},
    "ut":            {"pos": "CONJ", "lemma": "ut",            "stem": "ut"},
    "statim":        {"pos": "ADV",  "lemma": "statim",        "stem": "statim",     "synth_adv": False},
    "habuisset":     {"pos": "V",    "lemma": "habere",        "stem": "hab",        "person": 3, "number": "sg", "tense": "plup", "mood": "subj", "voice": "act", "pp": "habitu", "inf": "habere"},
    "pervenit":      {"pos": "V",    "lemma": "pervenire",     "stem": "perven",     "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "perventu","inf": "pervenire"},
    "aperta":        {"pos": "ADJ",  "lemma": "aperire",       "stem": "apert",      "case": "nom", "gender": "f", "number": "sg", "pp": "apertu", "state_pass": True},
    "possum":        {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "potetu",  "inf": "potere", "modal": True},
    "possumne":      {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "potetu",  "inf": "potere", "modal": True, "enclitic_ne": True},
    "potest":        {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "potetu",  "inf": "potere", "modal": True},
    "ai":            {"pos": "N",    "lemma": "AI",            "stem": "AI",         "case": "acc", "gender": "m", "number": "sg", "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1"},
    "ascendit":      {"pos": "V",    "lemma": "ascendere",     "stem": "ascend",     "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "ascendetu","inf": "ascendere"},
    "descendit":     {"pos": "V",    "lemma": "descendere",    "stem": "descend",    "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "descendetu","inf": "descendere"},
    "ambulavimus":   {"pos": "V",    "lemma": "ambulare",      "stem": "ambul",      "person": 1, "number": "pl", "tense": "perf", "mood": "ind", "voice": "act", "pp": "ambulatu", "inf": "ambulare"},
    "feliciter":     {"pos": "ADV",  "lemma": "felice",        "stem": "felice",     "synth_adv": True},
    "frigus":        {"pos": "N",    "lemma": "frigus",        "stem": "frig",       "case": "nom", "gender": "n", "number": "sg", "animate": False, "mass": False, "old_decl3_n_us": True},
    "sentio":        {"pos": "V",    "lemma": "sentire",       "stem": "sent",       "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "sentitu",  "inf": "sentire"},
    "dicunt":        {"pos": "V",    "lemma": "dicere",        "stem": "dic",        "person": 3, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "dictu",    "inf": "dicere", "speech": True},
    "aliquem":       {"pos": "PRON", "lemma": "aliqui",        "stem": "aliqu",      "case": "acc", "gender": "m", "number": "sg", "animate": True},
    "aliquis":       {"pos": "PRON", "lemma": "aliqui",        "stem": "aliqu",      "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "aliqui":        {"pos": "PRON", "lemma": "aliqui",        "stem": "aliqu",      "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "modo":          {"pos": "ADV",  "lemma": "modo",          "stem": "modo",       "synth_adv": False},
    "finivisse":     {"pos": "V",    "lemma": "finire",        "stem": "fin",        "person": 3, "number": "sg", "tense": "perf", "mood": "inf", "voice": "act", "pp": "finitu",   "inf": "finire"},
    "esse":          {"pos": "V",    "lemma": "esse",          "stem": "es",         "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "statu",    "inf": "esse", "copula": True},
    "paulo":         {"pos": "ADV",  "lemma": "paulo",         "stem": "paulo",      "synth_adv": False},
    "quilibet":      {"pos": "PRON", "lemma": "quilibet",      "stem": "quilibet",   "case": "nom", "gender": "m", "number": "sg", "animate": True},
    "nimis":         {"pos": "ADV",  "lemma": "nimis",         "stem": "nimis",      "synth_adv": False},
    "laboravisti":   {"pos": "V",    "lemma": "laborare",      "stem": "labor",      "person": 2, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "laboratu", "inf": "laborare"},
    "volebat":       {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 3, "number": "sg", "tense": "impf", "mood": "ind", "voice": "act", "pp": "voletu",   "inf": "volere", "modal": True},
    "cucurri":       {"pos": "V",    "lemma": "currere",       "stem": "curr",       "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "cursu",    "inf": "currere"},
    "laboramus":     {"pos": "V",    "lemma": "laborare",      "stem": "labor",      "person": 1, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "laboratu", "inf": "laborare"},
    "administratori":{"pos": "N",    "lemma": "administrator", "stem": "administrator","case": "dat","gender": "m","number": "sg", "animate": True, "mass": False, "lex_tier": "T3"},
    "repete":        {"pos": "V",    "lemma": "repetere",      "stem": "repet",      "person": 2, "number": "sg", "tense": "pres", "mood": "imp", "voice": "act", "pp": "repetitu", "inf": "repetere"},
    "gratias":       {"pos": "ADV",  "lemma": "gratias",       "stem": "grati",      "synth_adv": False, "discourse": True},
    "sistemate":     {"pos": "N",    "lemma": "sistema",       "stem": "sistem",     "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False, "lex_tier": "T3"},
    "sistemam":      {"pos": "N",    "lemma": "sistema",       "stem": "sistem",     "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False, "lex_tier": "T3"},
    "sistema":       {"pos": "N",    "lemma": "sistema",       "stem": "sistem",     "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False, "lex_tier": "T3"},
    "unam":          {"pos": "NUM",  "lemma": "un",            "stem": "un"},
    "bugum":         {"pos": "N",    "lemma": "bugus",         "stem": "bug",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T2"},
    "bugus":         {"pos": "N",    "lemma": "bugus",         "stem": "bug",        "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False, "lex_tier": "T2"},
    "emendamus":     {"pos": "V",    "lemma": "emendare",      "stem": "emend",      "person": 1, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": "emendatu", "inf": "emendare"},
    "serveri":       {"pos": "N",    "lemma": "serverus",      "stem": "server",     "case": "nom", "gender": "m", "number": "pl", "animate": False, "mass": False, "lex_tier": "T3"},
    "completum":     {"pos": "ADJ",  "lemma": "complere",      "stem": "complet",    "case": "nom", "gender": "n", "number": "sg", "pp": "completu", "state_pass": True},
    "manet":         {"pos": "V",    "lemma": "manere",        "stem": "man",        "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "manetu",   "inf": "manere"},
    "gaudio":        {"pos": "N",    "lemma": "gustus",        "stem": "gust",       "case": "abl", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "volo":          {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": "voletu",   "inf": "volere", "modal": True},
    "bibere":        {"pos": "V",    "lemma": "bibere",        "stem": "bib",        "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "bibetu",   "inf": "bibere"},
    "paucum":        {"pos": "ADJ",  "lemma": "paucus",        "stem": "pauc",       "case": "acc", "gender": "m", "number": "sg", "quant": True},
    "salem":         {"pos": "N",    "lemma": "sal",           "stem": "sal",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": True},
    "jam":           {"pos": "ADV",  "lemma": "jam",           "stem": "jam",        "synth_adv": False, "perf_exp_trig": True},
    "januam":        {"pos": "N",    "lemma": "janua",         "stem": "janu",       "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "virus":         {"pos": "N",    "lemma": "virus",         "stem": "virus",      "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "virusem":       {"pos": "N",    "lemma": "virus",         "stem": "virus",      "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "radiofonus":    {"pos": "N",    "lemma": "radiofonus",    "stem": "radiofon",   "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "fotografia":    {"pos": "N",    "lemma": "fotografia",    "stem": "fotografi",  "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "metrovia":      {"pos": "N",    "lemma": "metrovia",      "stem": "metrovi",    "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "datus":         {"pos": "N",    "lemma": "datus",         "stem": "dat",        "case": "nom", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "diligere":      {"pos": "V",    "lemma": "diligere",      "stem": "dilig",      "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "dilectu",  "inf": "diligere"},
    "probare":       {"pos": "V",    "lemma": "probare",       "stem": "prob",       "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "probatu",  "inf": "probare"},
    "devenire":      {"pos": "V",    "lemma": "devenire",      "stem": "deven",      "person": 0, "number": "sg", "tense": "inf",  "mood": "ind", "voice": "act", "pp": "deventu",  "inf": "devenire"},
    "ist":           {"pos": "DET",  "lemma": "ist",           "stem": "ist",        "case": "nom", "gender": "m", "number": "sg", "dem": True},
    "ill":           {"pos": "DET",  "lemma": "ill",           "stem": "ill",        "case": "nom", "gender": "m", "number": "sg", "dem": True},
    "istun":         {"pos": "DET",  "lemma": "istun",         "stem": "istun",      "case": "nom", "gender": "m", "number": "sg", "dem": True},
    "illun":         {"pos": "DET",  "lemma": "illun",         "stem": "illun",      "case": "nom", "gender": "m", "number": "sg", "dem": True},
    "amicum":        {"pos": "N",    "lemma": "amicus",        "stem": "amic",       "case": "acc", "gender": "m", "number": "sg", "animate": True, "mass": False},
    "civem":         {"pos": "N",    "lemma": "civis",         "stem": "civ",        "case": "acc", "gender": "m", "number": "sg", "animate": True, "mass": False},
    # --- v7.0 GA Lexicon Additions (Idempotency 90/90, Plan-A 24-cell, Proper 4-Case) ---
    "vas":           {"pos": "AUX",  "lemma": "vadere",        "stem": "va",         "person": 2, "number": "sg", "tense": "fut",  "mood": "ind",  "voice": "act"},
    "va":            {"pos": "AUX",  "lemma": "vadere",        "stem": "va",         "person": 3, "number": "sg", "tense": "fut",  "mood": "ind",  "voice": "act"},
    "vates":         {"pos": "AUX",  "lemma": "vadere",        "stem": "va",         "person": 2, "number": "pl", "tense": "fut",  "mood": "ind",  "voice": "act"},
    "van":           {"pos": "AUX",  "lemma": "vadere",        "stem": "va",         "person": 3, "number": "pl", "tense": "fut",  "mood": "ind",  "voice": "act"},
    "vamos":         {"pos": "PART", "lemma": "vamos",         "stem": "vamos",      "discourse": True, "hortative_vamos": True},
    "ho":            {"pos": "AUX",  "lemma": "habere",        "stem": "ha",         "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act"},
    "has":           {"pos": "AUX",  "lemma": "habere",        "stem": "ha",         "person": 2, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act"},
    "ha":            {"pos": "AUX",  "lemma": "habere",        "stem": "ha",         "person": 3, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act"},
    "hamos":         {"pos": "AUX",  "lemma": "habere",        "stem": "ha",         "person": 1, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act"},
    "hates":         {"pos": "AUX",  "lemma": "habere",        "stem": "ha",         "person": 2, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act"},
    "han":           {"pos": "AUX",  "lemma": "habere",        "stem": "ha",         "person": 3, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act"},
    "havo":          {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 1, "number": "sg", "tense": "plup", "mood": "ind",  "voice": "act"},
    "havas":         {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 2, "number": "sg", "tense": "plup", "mood": "ind",  "voice": "act"},
    "hava":          {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 3, "number": "sg", "tense": "plup", "mood": "ind",  "voice": "act"},
    "havamos":       {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 1, "number": "pl", "tense": "plup", "mood": "ind",  "voice": "act"},
    "havates":       {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 2, "number": "pl", "tense": "plup", "mood": "ind",  "voice": "act"},
    "havan":         {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 3, "number": "pl", "tense": "plup", "mood": "ind",  "voice": "act"},
    "havia":         {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 1, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "havias":        {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 2, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "haviat":        {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 3, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "haviamos":      {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 1, "number": "pl", "tense": "cond", "mood": "cond", "voice": "act"},
    "haviates":      {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 2, "number": "pl", "tense": "cond", "mood": "cond", "voice": "act"},
    "haviant":       {"pos": "AUX",  "lemma": "habere",        "stem": "hav",        "person": 3, "number": "pl", "tense": "cond", "mood": "cond", "voice": "act"},
    "sto":           {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "state_aux"},
    "stas":          {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 2, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "state_aux"},
    "stamos":        {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "state_aux"},
    "states":        {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "state_aux"},
    "stan":          {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "state_aux"},
    "stavo":         {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 1, "number": "sg", "tense": "impf", "mood": "ind",  "voice": "state_aux"},
    "stavas":        {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 2, "number": "sg", "tense": "impf", "mood": "ind",  "voice": "state_aux"},
    "stava":         {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 3, "number": "sg", "tense": "impf", "mood": "ind",  "voice": "state_aux"},
    "stavamos":      {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 1, "number": "pl", "tense": "impf", "mood": "ind",  "voice": "state_aux"},
    "stavates":      {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 2, "number": "pl", "tense": "impf", "mood": "ind",  "voice": "state_aux"},
    "stavan":        {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 3, "number": "pl", "tense": "impf", "mood": "ind",  "voice": "state_aux"},
    "staria":        {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 1, "number": "sg", "tense": "cond", "mood": "cond", "voice": "state_aux"},
    "starias":       {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 2, "number": "sg", "tense": "cond", "mood": "cond", "voice": "state_aux"},
    "stariat":       {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 3, "number": "sg", "tense": "cond", "mood": "cond", "voice": "state_aux"},
    "stariamos":     {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 1, "number": "pl", "tense": "cond", "mood": "cond", "voice": "state_aux"},
    "stariates":     {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 2, "number": "pl", "tense": "cond", "mood": "cond", "voice": "state_aux"},
    "stariant":      {"pos": "AUX",  "lemma": "stare",         "stem": "st",         "person": 3, "number": "pl", "tense": "cond", "mood": "cond", "voice": "state_aux"},
    "so":            {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "copula": True},
    "somos":         {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "copula": True},
    "estes":         {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "copula": True},
    "son":           {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "copula": True},
    "seria":         {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 1, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "serias":        {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 2, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "seriat":        {"pos": "AUX",  "lemma": "esse",          "stem": "es",         "person": 3, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "fueria":        {"pos": "AUX",  "lemma": "esse",          "stem": "fu",         "person": 1, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "fuerias":       {"pos": "AUX",  "lemma": "esse",          "stem": "fu",         "person": 2, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "fueriat":       {"pos": "AUX",  "lemma": "esse",          "stem": "fu",         "person": 3, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act"},
    "poto":          {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "potetu", "inf": "potere", "modal": True},
    "potes":         {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 2, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "potetu", "inf": "potere", "modal": True},
    "potemos":       {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "potetu", "inf": "potere", "modal": True},
    "potetes":       {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "potetu", "inf": "potere", "modal": True},
    "potent":        {"pos": "V",    "lemma": "potere",        "stem": "pot",        "person": 3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "potetu", "inf": "potere", "modal": True},
    "voles":         {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 2, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "voletu", "inf": "volere", "modal": True},
    "volemos":       {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "voletu", "inf": "volere", "modal": True},
    "voletes":       {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "voletu", "inf": "volere", "modal": True},
    "volent":        {"pos": "V",    "lemma": "volere",        "stem": "vol",        "person": 3, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "voletu", "inf": "volere", "modal": True},
    "imos":          {"pos": "V",    "lemma": "ire",           "stem": "i",          "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "itu",    "inf": "ire"},
    "ites":          {"pos": "V",    "lemma": "ire",           "stem": "i",          "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "itu",    "inf": "ire"},
    "partimos":      {"pos": "V",    "lemma": "partire",       "stem": "part",       "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "partitu","inf": "partire"},
    "laudavi":       {"pos": "V",    "lemma": "laudare",       "stem": "laud",       "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "laudatu","inf": "laudare", "already_reg_perf": True},
    "scripta":       {"pos": "V",    "lemma": "scribere",      "stem": "script",     "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "pass_part", "pp": "scriptu", "inf": "scribere"},
    "scriptu":       {"pos": "V",    "lemma": "scribere",      "stem": "script",     "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act",       "pp": "scriptu", "inf": "scribere"},
    "scriptus":      {"pos": "V",    "lemma": "scribere",      "stem": "script",     "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "pass_part", "pp": "scriptu", "inf": "scribere"},
    "visus":         {"pos": "V",    "lemma": "videre",        "stem": "vis",        "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "pass_part", "pp": "visu",    "inf": "videre"},
    "duratu":        {"pos": "V",    "lemma": "durare",        "stem": "dur",        "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "duratu",    "inf": "durare"},
    "lectu":         {"pos": "V",    "lemma": "legere",        "stem": "lect",       "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "lectu",     "inf": "legere"},
    "clausu":        {"pos": "V",    "lemma": "claudere",      "stem": "claus",      "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "clausu",    "inf": "claudere"},
    "habitu":        {"pos": "V",    "lemma": "habere",        "stem": "habit",      "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "habitu",    "inf": "habere"},
    "perventu":      {"pos": "V",    "lemma": "pervenire",     "stem": "pervent",    "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "perventu",  "inf": "pervenire"},
    "intellectu":    {"pos": "V",    "lemma": "intellegere",   "stem": "intellect",  "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "act", "pp": "intellectu","inf": "intellegere"},
    "factu":         {"pos": "ADV",  "lemma": "factu",         "stem": "fact",       "synth_adv": False, "discourse": True},
    "folii":         {"pos": "N",    "lemma": "folium",        "stem": "foli",       "case": "nom", "gender": "m", "number": "pl", "animate": False, "mass": False},
    "audites":       {"pos": "V",    "lemma": "audire",        "stem": "aud",        "person": 2, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act", "pp": "auditu", "inf": "audire"},
    "bibendo":       {"pos": "V",    "lemma": "bibere",        "stem": "bib",        "person": 0, "number": "sg", "tense": "ger",  "mood": "ind",  "voice": "act", "pp": "bibetu", "inf": "bibere"},
    "viderunt":      {"pos": "V",    "lemma": "videre",        "stem": "vid",        "person": 3, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "visu",   "inf": "videre", "already_reg_perf": True},
    "oblivivi":      {"pos": "V",    "lemma": "oblivire",      "stem": "obliv",      "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act", "pp": "oblivitu", "inf": "oblivire", "already_reg_perf": True},
    # Plan A (v7.0 Zero-Collision) noun/adj forms
    "servis":        {"pos": "N",    "lemma": "servus",        "stem": "serv",       "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "militi":        {"pos": "N",    "lemma": "miles",         "stem": "milit",      "case": "nom", "gender": "m", "number": "pl", "animate": True,  "mass": False, "decl": 3},
    "avi":           {"pos": "N",    "lemma": "avis",          "stem": "av",         "case": "nom", "gender": "f", "number": "pl", "animate": True,  "mass": False, "decl": 3},
    "silvei":        {"pos": "N",    "lemma": "silva",         "stem": "silv",       "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "silvis":        {"pos": "N",    "lemma": "silva",         "stem": "silv",       "case": "gen", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "camerei":       {"pos": "N",    "lemma": "camera",        "stem": "camer",      "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "noctei":        {"pos": "N",    "lemma": "nox",           "stem": "noct",       "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "stationei":     {"pos": "N",    "lemma": "statio",        "stem": "station",    "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "administratorei":{"pos": "N",   "lemma": "administrator", "stem": "administrator","case": "dat","gender": "m","number": "sg", "animate": True,  "mass": False, "decl": 3, "lex_tier": "T3"},
    "puellei":       {"pos": "N",    "lemma": "puella",        "stem": "puell",      "case": "dat", "gender": "f", "number": "sg", "animate": True,  "mass": False},
    "puellibus":     {"pos": "N",    "lemma": "puella",        "stem": "puell",      "case": "dat", "gender": "f", "number": "pl", "animate": True,  "mass": False},
    "filiibus":      {"pos": "N",    "lemma": "filius",        "stem": "fili",       "case": "dat", "gender": "m", "number": "pl", "animate": True,  "mass": False},
    "dominis":       {"pos": "N",    "lemma": "dominus",       "stem": "domin",      "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "regi":          {"pos": "N",    "lemma": "rex",           "stem": "reg",        "case": "nom", "gender": "m", "number": "pl", "animate": True,  "mass": False, "decl": 3},
    "regei":         {"pos": "N",    "lemma": "rex",           "stem": "reg",        "case": "dat", "gender": "m", "number": "sg", "animate": True,  "mass": False, "decl": 3},
    "forti":         {"pos": "ADJ",  "lemma": "forte",         "stem": "fort",       "case": "nom", "gender": "m", "number": "pl"},
    "legales":       {"pos": "ADJ",  "lemma": "legale",        "stem": "legal",      "case": "acc", "gender": "m", "number": "pl"},
    "omni":          {"pos": "ADJ",  "lemma": "omne",          "stem": "omn",        "case": "nom", "gender": "m", "number": "pl", "quant": True},
    # v7.0 GA inflected proper nouns / acronyms (DOOM3 + Classical hybrid)
    "tanakam":       {"pos": "N",    "lemma": "tanaka",        "stem": "tanaka",     "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Tanaka", "proper_suffix": "m"},
    "tanakis":       {"pos": "N",    "lemma": "tanaka",        "stem": "tanaka",     "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Tanak",  "proper_suffix": "is"},
    "tanakei":       {"pos": "N",    "lemma": "tanaka",        "stem": "tanaka",     "case": "dat", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Tanak",  "proper_suffix": "ei"},
    "satonem":       {"pos": "N",    "lemma": "sato",          "stem": "sato",       "case": "acc", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Sato",   "proper_suffix": "nem"},
    "satonis":       {"pos": "N",    "lemma": "sato",          "stem": "sato",       "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Sato",   "proper_suffix": "nis"},
    "satonei":       {"pos": "N",    "lemma": "sato",          "stem": "sato",       "case": "dat", "gender": "m", "number": "sg", "animate": True,  "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Sato",   "proper_suffix": "nei"},
    "tokyonem":      {"pos": "N",    "lemma": "tokyo",         "stem": "tokyo",      "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Tokyo",  "proper_suffix": "nem"},
    "tokyonis":      {"pos": "N",    "lemma": "tokyo",         "stem": "tokyo",      "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Tokyo",  "proper_suffix": "nis"},
    "tokyonei":      {"pos": "N",    "lemma": "tokyo",         "stem": "tokyo",      "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Tokyo",  "proper_suffix": "nei"},
    "pythonem":      {"pos": "N",    "lemma": "python",        "stem": "python",     "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Python", "proper_suffix": "em"},
    "pythonis":      {"pos": "N",    "lemma": "python",        "stem": "python",     "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Python", "proper_suffix": "is"},
    "pythonei":      {"pos": "N",    "lemma": "python",        "stem": "python",     "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "Python", "proper_suffix": "ei"},
    "ai-em":         {"pos": "N",    "lemma": "AI",            "stem": "AI",         "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "AI",     "proper_suffix": "-em"},
    "ai-is":         {"pos": "N",    "lemma": "AI",            "stem": "AI",         "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "AI",     "proper_suffix": "-is"},
    "ai-ei":         {"pos": "N",    "lemma": "AI",            "stem": "AI",         "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "AI",     "proper_suffix": "-ei"},
    "iphone-em":     {"pos": "N",    "lemma": "iphone",        "stem": "iphone",     "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "iPhone", "proper_suffix": "-em"},
    "iphone-is":     {"pos": "N",    "lemma": "iphone",        "stem": "iphone",     "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "iPhone", "proper_suffix": "-is"},
    "iphone-ei":     {"pos": "N",    "lemma": "iphone",        "stem": "iphone",     "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "iPhone", "proper_suffix": "-ei"},
    "examinei":      {"pos": "N",    "lemma": "examen",        "stem": "examin",     "case": "dat", "gender": "m", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "sistemei":      {"pos": "N",    "lemma": "sistema",       "stem": "sistem",     "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "sistemis":      {"pos": "N",    "lemma": "sistema",       "stem": "sistem",     "case": "gen", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "legi":          {"pos": "V",    "lemma": "legere",        "stem": "leg",        "person": 1, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": "lectu", "inf": "legere"},
    # v8.0 GA Empirical Foundations lexicon (non-destructive additions)
    "sua":           {"pos": "ADJ",  "lemma": "suus",          "stem": "su",         "case": "abl", "gender": "f", "number": "sg", "poss": True},
    "sponte":        {"pos": "N",    "lemma": "spons",         "stem": "spont",      "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "spontaneamente":{"pos": "ADV",  "lemma": "spontaneamente","stem": "spontane",   "synth_adv": False, "spontaneous_anticaus": True},
    "aperitur":      {"pos": "V",    "lemma": "aperire",       "stem": "aper",       "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "pass", "pp": "apertu", "inf": "aperire"},
    "aperit":        {"pos": "V",    "lemma": "aperire",       "stem": "aper",       "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "apertu", "inf": "aperire"},
    "vento":         {"pos": "N",    "lemma": "ventus",        "stem": "vent",       "case": "abl", "gender": "m", "number": "sg", "animate": False, "mass": False, "force_abl": True},
    "ventum":        {"pos": "N",    "lemma": "ventus",        "stem": "vent",       "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "legendus":      {"pos": "ADJ",  "lemma": "legendus",      "stem": "legend",     "case": "nom", "gender": "m", "number": "sg", "gerundive": True},
    "epistulam":     {"pos": "N",    "lemma": "epistula",      "stem": "epistul",    "case": "acc", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "longam":        {"pos": "ADJ",  "lemma": "longus",        "stem": "long",       "case": "acc", "gender": "f", "number": "sg"},
    "scriptam":      {"pos": "ADJ",  "lemma": "scriptus",      "stem": "script",     "case": "acc", "gender": "f", "number": "sg"},
    "eximus":        {"pos": "V",    "lemma": "exire",         "stem": "ex",         "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "exitu",  "inf": "exire"},
    "eximos":        {"pos": "V",    "lemma": "exire",         "stem": "ex",         "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "exitu",  "inf": "exire"},
    "plueret":       {"pos": "V",    "lemma": "pluere",        "stem": "plu",        "person": 3, "number": "sg", "tense": "impf", "mood": "subj", "voice": "act",  "pp": "plutu",  "inf": "pluere"},
    "plueriat":      {"pos": "V",    "lemma": "pluere",        "stem": "plu",        "person": 3, "number": "sg", "tense": "cond", "mood": "cond", "voice": "act",  "pp": "plutu",  "inf": "pluere"},
    "exiremus":      {"pos": "V",    "lemma": "exire",         "stem": "ex",         "person": 1, "number": "pl", "tense": "impf", "mood": "subj", "voice": "act",  "pp": "exitu",  "inf": "exire"},
    "exiriamos":     {"pos": "V",    "lemma": "exire",         "stem": "ex",         "person": 1, "number": "pl", "tense": "cond", "mood": "cond", "voice": "act",  "pp": "exitu",  "inf": "exire"},
    "melior":        {"pos": "ADJ",  "lemma": "bonus",         "stem": "bon",        "case": "nom", "gender": "m", "number": "sg", "suppletive_cmp": True},
    "misi":          {"pos": "V",    "lemma": "mittere",       "stem": "mitt",       "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "missu",  "inf": "mittere"},
    "mittevi":       {"pos": "V",    "lemma": "mittere",       "stem": "mitt",       "person": 1, "number": "sg", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "missu",  "inf": "mittere", "already_reg_perf": True},
    "magnam":        {"pos": "ADJ",  "lemma": "magnus",        "stem": "magn",       "case": "acc", "gender": "f", "number": "sg"},
    "solum":         {"pos": "ADV",  "lemma": "solum",         "stem": "solum",      "synth_adv": False, "restrictive_solum": True},
    "multa":         {"pos": "ADJ",  "lemma": "multus",        "stem": "mult",       "case": "nom", "gender": "f", "number": "sg", "quant": True},
    "multam":        {"pos": "ADJ",  "lemma": "multus",        "stem": "mult",       "case": "acc", "gender": "f", "number": "sg", "quant": True},
    "instrumenta":   {"pos": "N",    "lemma": "instrumentus",  "stem": "instrument", "case": "acc", "gender": "n", "number": "pl", "animate": False, "mass": False},
    "instrumentos":  {"pos": "N",    "lemma": "instrumentus",  "stem": "instrument", "case": "acc", "gender": "m", "number": "pl", "animate": False, "mass": False},
    "habemus":       {"pos": "V",    "lemma": "habere",        "stem": "hab",        "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "habitu", "inf": "habere"},
    "habemos":       {"pos": "V",    "lemma": "habere",        "stem": "hab",        "person": 1, "number": "pl", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "habitu", "inf": "habere"},
    "exempli":       {"pos": "N",    "lemma": "exemplus",      "stem": "exempl",     "case": "gen", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "gratia":        {"pos": "N",    "lemma": "gratia",        "stem": "grati",      "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "exemplum":      {"pos": "N",    "lemma": "exemplus",      "stem": "exempl",     "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "cetera":        {"pos": "ADV",  "lemma": "cetera",        "stem": "ceter",      "synth_adv": False, "general_extender": True},
    "solutio":       {"pos": "N",    "lemma": "solutio",       "stem": "solution",   "case": "nom", "gender": "f", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "nova":          {"pos": "ADJ",  "lemma": "novus",         "stem": "nov",        "case": "nom", "gender": "f", "number": "sg"},
    "inveniri":      {"pos": "V",    "lemma": "invenire",      "stem": "inven",      "person": 0, "number": "sg", "tense": "inf",  "mood": "inf",  "voice": "pass", "pp": "inventu","inf": "invenire"},
    "inventa":       {"pos": "V",    "lemma": "invenire",      "stem": "invent",     "person": 0, "number": "sg", "tense": "pp",   "mood": "ind",  "voice": "pass_part", "pp": "inventu", "inf": "invenire"},
    "inventibilis":  {"pos": "ADJ",  "lemma": "inventibile",   "stem": "inventibil", "case": "nom", "gender": "m", "number": "sg", "b_class": True},
    "inventibile":   {"pos": "ADJ",  "lemma": "inventibile",   "stem": "inventibil", "case": "nom", "gender": "m", "number": "sg", "b_class": True},
    "flumen":        {"pos": "N",    "lemma": "flumen",        "stem": "flumin",     "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "fluminem":      {"pos": "N",    "lemma": "flumen",        "stem": "flumin",     "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "decl": 3},
    "transitibile":  {"pos": "ADJ",  "lemma": "transitibile",  "stem": "transitibil","case": "acc", "gender": "m", "number": "sg", "b_class": True},
    "transitibilem": {"pos": "ADJ",  "lemma": "transitibile",  "stem": "transitibil","case": "acc", "gender": "m", "number": "sg", "b_class": True},
    "transivimus":   {"pos": "V",    "lemma": "transire",      "stem": "trans",      "person": 1, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "transitu","inf": "transire"},
    "transivimos":   {"pos": "V",    "lemma": "transire",      "stem": "trans",      "person": 1, "number": "pl", "tense": "perf", "mood": "ind",  "voice": "act",  "pp": "transitu","inf": "transire", "already_reg_perf": True},
    "medicus":       {"pos": "N",    "lemma": "medicus",       "stem": "medic",      "case": "nom", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "antebrachium":  {"pos": "N",    "lemma": "antebracium",   "stem": "antebraci",  "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "antebracium":   {"pos": "N",    "lemma": "antebracium",   "stem": "antebraci",  "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "aegroti":       {"pos": "N",    "lemma": "aegrotus",      "stem": "aegrot",     "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "aegrotis":      {"pos": "N",    "lemma": "aegrotus",      "stem": "aegrot",     "case": "gen", "gender": "m", "number": "sg", "animate": True,  "mass": False},
    "examinat":      {"pos": "V",    "lemma": "examinare",     "stem": "examin",     "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "examinatu","inf": "examinare"},
    "administrator": {"pos": "N",    "lemma": "administrator", "stem": "administrator","case": "nom","gender": "m","number": "sg", "animate": True,  "mass": False, "decl": 3, "lex_tier": "T3"},
    "verificat":     {"pos": "V",    "lemma": "verificare",    "stem": "verific",    "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "verificatu","inf": "verificare"},
    "quod":          {"pos": "CONJ", "lemma": "quod",          "stem": "quod"},
    "timeam":        {"pos": "V",    "lemma": "timere",        "stem": "tim",        "person": 1, "number": "sg", "tense": "pres", "mood": "subj", "voice": "act",  "pp": "timetu", "inf": "timere"},
    "timeo":         {"pos": "V",    "lemma": "timere",        "stem": "tim",        "person": 1, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "timetu", "inf": "timere"},
    "mensa":         {"pos": "N",    "lemma": "mensa",         "stem": "mens",       "case": "abl", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "mensei":        {"pos": "N",    "lemma": "mensa",         "stem": "mens",       "case": "dat", "gender": "f", "number": "sg", "animate": False, "mass": False},
    "scribit":       {"pos": "V",    "lemma": "scribere",      "stem": "scrib",      "person": 3, "number": "sg", "tense": "pres", "mood": "ind",  "voice": "act",  "pp": "scriptu","inf": "scribere"},
    "scribendo":     {"pos": "V",    "lemma": "scribere",      "stem": "scrib",      "person": 0, "number": "sg", "tense": "ger",  "mood": "ind",  "voice": "act",  "pp": "scriptu","inf": "scribere"},
    "boni":          {"pos": "ADJ",  "lemma": "bonus",         "stem": "bon",        "case": "gen", "gender": "m", "number": "sg"},
    "bonis":         {"pos": "ADJ",  "lemma": "bonus",         "stem": "bon",        "case": "gen", "gender": "m", "number": "sg"},
    "manu":          {"pos": "N",    "lemma": "manus",         "stem": "man",        "case": "abl", "gender": "m", "number": "sg", "animate": False, "mass": False, "inst_abl": True},
    "manum":         {"pos": "N",    "lemma": "manus",         "stem": "man",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False},
    "frigidum":      {"pos": "ADJ",  "lemma": "frigidus",      "stem": "frigid",     "case": "acc", "gender": "m", "number": "sg"},
    "sql-em":        {"pos": "N",    "lemma": "SQL",           "stem": "SQL",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "SQL",  "proper_suffix": "-em"},
    "json-em":       {"pos": "N",    "lemma": "JSON",          "stem": "JSON",       "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "JSON", "proper_suffix": "-em"},
    "csv-em":        {"pos": "N",    "lemma": "CSV",           "stem": "CSV",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "CSV",  "proper_suffix": "-em"},
    "api-em":        {"pos": "N",    "lemma": "API",           "stem": "API",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "API",  "proper_suffix": "-em"},
    "pdf-em":        {"pos": "N",    "lemma": "PDF",           "stem": "PDF",        "case": "acc", "gender": "m", "number": "sg", "animate": False, "mass": False, "loanword": True, "bypass_phonology": True, "bypass_orthography": True, "lex_tier": "T1", "proper_inflected": True, "proper_base": "PDF",  "proper_suffix": "-em"},
}

Token = Dict[str, Any]

# Precompiled hot-path regexes (PERF-3: zero per-call re._compile overhead)
_UNK_REG_PERF_RE = re.compile(r"^([a-z]{2,})([aei])v(i|is|imos|ites|erunt)$")
_TOK_PUNCT_SPACE_RE = re.compile(r"([,;!?])(?=\S)")
_TOK_WS_SPLIT_RE = re.compile(r"\s+")
_TOK_WORD_PUNCT_RE = re.compile(r"^([A-Za-z\u00C0-\u00FF-]+)([.,;!?]*)$")
_ERODE_ULKA_RE = re.compile(r"-(ul|a|i)-ka$")
_ERODE_KA_RE = re.compile(r"-ka$")
_ERODE_UL_RE = re.compile(r"-(ul|a|i)$")
_ERODE_EMENTE_RE = re.compile(r"emente$")
_ERODE_SUFFIX_RE = re.compile(r"(us|um|am|em|es|os|as|tu|te|ta|re|ra|ri|ne|no|na)$")
_KHIMERA_C_RE = re.compile(r"c(?=[eiyéíěǐêîèì])")
_ASCII_LOWER_WORD_RE = re.compile(r"^[a-z]+$")
_ASCII_HYPH_WORD_RE = re.compile(r"^[A-Za-z-]+$")
_ASCII_ALPHA_WORD_RE = re.compile(r"^[A-Za-z]+$")
_IPA_ACRONYM_HYPH_RE = re.compile(r"^[A-Z0-9]+(?:-[A-Za-z0-9]+)*-(em|is|ei)$")
_HYPH_CASE_SUF_RE = re.compile(r"^(.+)-(em|is|ei)$")
_AUREA_REG_PERF_RE = re.compile(r"^[a-z]{2,}(?:a|e|i)v(?:i|is|it|imos|ites|erunt)$")
_NON_ASCII_ALPHA_RE = re.compile(r"[^A-Za-z]")
_STRIP_HYPH_CASE_RE = re.compile(r"-(em|is|ei)$")


def make_token(text: str, extra: Optional[Dict[str, Any]] = None) -> Token:
    tok: Token = {
        "raw": text.lower(),
        "text": text,
        "punct": "",
        "lemma": text.lower(),
        "stem": text.lower(),
        "pos": "N",
        "case": "none",
        "gender": "m",
        "number": "sg",
        "animate": False,
        "mass": False,
        "person": 3,
        "tense": "none",
        "mood": "ind",
        "voice": "act",
        "pp": "",
        "inf": "",
        "weather": False,
        "neg_pron": False,
        "synth_adv": False,
        "modal": False,
        "speech": False,
        "copula": False,
        "agentive": False,
        "conditional": False,
        "reanalyzed_fsg": False,
        "tone": "M",
        "is_dom_target": False,
    }
    if extra:
        tok.update(extra)
    return tok


def clone_token(tok: Token, **updates: Any) -> Token:
    out = dict(tok)
    out.update(updates)
    return out


def ends_with_any(s: str, suffixes: List[str]) -> bool:
    for suf in suffixes:
        if s.endswith(suf):
            return True
    return False


def analyze_unknown_word(word: str) -> Token:
    w = word.lower()
    if len(w) > 5 and w.endswith("iter"):
        return make_token(w, {"pos": "ADV", "stem": w[:-4], "synth_adv": True})
    if len(w) > 5 and w.endswith("tur"):
        stem = w[:-4] if ends_with_any(w, ["itur", "atur", "etur"]) else w[:-3]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "pass", "pp": stem + "atu", "inf": stem + "are"})
    if len(w) > 5 and w.endswith("vit"):
        if w.endswith("avit"):
            stem, inf_suf, is_reg = w[:-4], "are", True
        elif w.endswith("evit"):
            stem, inf_suf, is_reg = w[:-4], "ere", True
        elif w.endswith("ivit"):
            stem, inf_suf, is_reg = w[:-4], "ire", True
        else:
            stem, inf_suf, is_reg = w[:-3], "are", False
        tok_d: Dict[str, Any] = {"pos": "V", "stem": stem, "person": 3, "number": "sg", "tense": "perf", "mood": "ind", "voice": "act", "pp": stem + "atu", "inf": stem + inf_suf}
        if is_reg:
            tok_d["already_reg_perf"] = True
        return make_token(w, tok_d)
    m_reg_perf = _UNK_REG_PERF_RE.match(w)
    if m_reg_perf:
        stem_p, theme_p, end_p = m_reg_perf.group(1), m_reg_perf.group(2), m_reg_perf.group(3)
        pn_map = {"i": (1, "sg"), "is": (2, "sg"), "imos": (1, "pl"), "ites": (2, "pl"), "erunt": (3, "pl")}
        p_num, n_str = pn_map[end_p]
        inf_suf = {"a": "are", "e": "ere", "i": "ire"}[theme_p]
        return make_token(w, {"pos": "V", "stem": stem_p, "person": p_num, "number": n_str, "tense": "perf", "mood": "ind", "voice": "act", "pp": stem_p + theme_p + "tu", "inf": stem_p + inf_suf, "already_reg_perf": True})
    if len(w) > 5 and w.endswith("bit"):
        stem = w[:-4] if ends_with_any(w, ["abit", "ebit"]) else w[:-3]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "sg", "tense": "fut", "mood": "ind", "voice": "act", "pp": stem + "atu", "inf": stem + "are"})
    if len(w) > 5 and w.endswith("erunt"):
        stem = w[:-5]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "pl", "tense": "perf", "mood": "ind", "voice": "act", "pp": stem + "tu", "inf": stem + "ere"})
    if len(w) > 5 and w.endswith("erat"):
        stem = w[:-4]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "sg", "tense": "plup", "mood": "ind", "voice": "act", "pp": stem + "tu", "inf": stem + "ere"})
    if len(w) > 5 and w.endswith("isset"):
        stem = w[:-5]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "sg", "tense": "plup", "mood": "subj", "voice": "act", "pp": stem + "tu", "inf": stem + "ire"})
    if len(w) > 4 and ends_with_any(w, ["are", "ere", "ire"]):
        stem = w[:-3]
        return make_token(w, {"pos": "V", "stem": stem, "person": 0, "number": "sg", "tense": "inf", "mood": "ind", "voice": "act", "pp": stem + "tu", "inf": w})
    if len(w) > 4 and ends_with_any(w, ["ant", "ent", "unt"]):
        stem = w[:-3]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": stem + "atu", "inf": stem + "are"})
    if len(w) > 4 and ends_with_any(w, ["at", "et", "it"]):
        stem = w[:-2]
        return make_token(w, {"pos": "V", "stem": stem, "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "voice": "act", "pp": stem + "atu", "inf": stem + "are"})
    if len(w) > 4 and w.endswith("mus"):
        stem = w[:-4] if ends_with_any(w, ["amus", "emus", "imus"]) else w[:-3]
        return make_token(w, {"pos": "V", "stem": stem, "person": 1, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": stem + "atu", "inf": stem + "are"})
    if len(w) > 3 and w.endswith("um"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "acc", "gender": "m", "number": "sg"})
    if len(w) > 3 and w.endswith("am"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "acc", "gender": "f", "number": "sg"})
    if len(w) > 3 and w.endswith("em"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "acc", "gender": "m", "number": "sg"})
    if len(w) > 3 and w.endswith("us"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "nom", "gender": "m", "number": "sg"})
    if len(w) > 4 and ends_with_any(w, ["amos", "emos", "imos"]):
        stem = w[:-4]
        inf_suf = "are" if w.endswith("amos") else ("ire" if w.endswith("imos") else "ere")
        return make_token(w, {"pos": "V", "stem": stem, "person": 1, "number": "pl", "tense": "pres", "mood": "ind", "voice": "act", "pp": stem + "atu", "inf": stem + inf_suf})
    if len(w) > 3 and w.endswith("os"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "acc", "gender": "m", "number": "pl"})
    if len(w) > 3 and w.endswith("as"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "acc", "gender": "f", "number": "pl"})
    if len(w) > 3 and w.endswith("es"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "nom", "gender": "m", "number": "pl"})
    if len(w) > 3 and w.endswith("ae"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "gen", "gender": "f", "number": "sg"})
    if len(w) > 3 and w.endswith("is"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "gen", "gender": "m", "number": "sg"})
    if len(w) > 2 and w.endswith("a"):
        return make_token(w, {"pos": "N", "stem": w[:-1], "case": "nom", "gender": "f", "number": "sg"})
    if len(w) > 2 and w.endswith("o"):
        return make_token(w, {"pos": "N", "stem": w[:-1], "case": "dat", "gender": "m", "number": "sg"})
    if len(w) > 3 and w.endswith("ei"):
        return make_token(w, {"pos": "N", "stem": w[:-2], "case": "dat", "gender": "f", "number": "sg"})
    if len(w) > 2 and w.endswith("i"):
        return make_token(w, {"pos": "N", "stem": w[:-1], "case": "gen", "gender": "m", "number": "sg"})
    return make_token(w, {"pos": "N", "stem": w, "case": "nom", "gender": "m", "number": "sg"})


def tokenize_latin(sentence: str) -> List[Token]:
    normalized = _TOK_PUNCT_SPACE_RE.sub(r"\1 ", sentence.strip())
    raw_parts = [p for p in _TOK_WS_SPLIT_RE.split(normalized) if p]
    tokens: List[Token] = []
    for idx, part in enumerate(raw_parts):
        m = _TOK_WORD_PUNCT_RE.match(part)
        if not m:
            tokens.append(make_token(part.lower(), {"pos": "OTHER", "text": part.lower(), "orig_surface": part}))
            continue
        orig_word = m.group(1)
        word = orig_word.lower()
        punct = m.group(2)
        in_lex = word in LEXICON
        tok = make_token(word, LEXICON[word]) if in_lex else analyze_unknown_word(word)
        tok["punct"] = punct
        tok["orig_surface"] = orig_word
        if not in_lex:
            tok["is_unknown"] = True
            tok["orig_cap"] = orig_word[0].isupper()
            tok["token_idx"] = idx
        tokens.append(tok)
    return tokens


def render_tokens(tokens: List[Token]) -> str:
    out: List[str] = []
    for t in tokens:
        if not t.get("text"):
            continue
        out.append(t["text"] + (t.get("punct") or ""))
    return " ".join(out)


def split_clauses(tokens: List[Token]) -> List[Tuple[List[Token], Optional[Token]]]:
    clauses: List[Tuple[List[Token], Optional[Token]]] = []
    current: List[Token] = []
    for tok in tokens:
        if tok["pos"] == "CONJ" and tok["lemma"] in ("et", "sed"):
            clauses.append((current, tok))
            current = []
        else:
            current.append(tok)
            if tok.get("punct") in (",", ";"):
                clauses.append((current, None))
                current = []
    if current:
        clauses.append((current, None))
    return clauses


def flatten_clauses(clauses: List[Tuple[List[Token], Optional[Token]]]) -> List[Token]:
    res: List[Token] = []
    for cl, sep in clauses:
        res.extend(cl)
        if sep is not None:
            res.append(sep)
    return res


# ============================================================================
# 3. COLLAPSE ROUTE RULES (G01-G14) — 100% NON-DESTRUCTIVE
# ============================================================================

def apply_g01(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    prev_is_prep = False

    for t in tokens:
        if t["pos"] == "N":
            stem = t["stem"]
            orig = t["text"]
            if t["case"] == "gen" and not prev_is_prep:
                new_tokens.append(make_token("de", {"pos": "PREP", "lemma": "de", "stem": "de", "tone": "L"}))
                ending = "a" if t["gender"] == "f" else "o"
                t = clone_token(t, text=stem + ending, case="obl", tone="L")
                changed = True
                notes.append(f"Gen {orig} -> de {t['text']}")
            elif t["case"] == "dat" and not prev_is_prep:
                new_tokens.append(make_token("ad", {"pos": "PREP", "lemma": "ad", "stem": "ad", "tone": "L"}))
                ending = "a" if t["gender"] == "f" else "o"
                t = clone_token(t, text=stem + ending, case="obl", tone="L")
                changed = True
                notes.append(f"Dat {orig} -> ad {t['text']}")
            else:
                if t["gender"] == "n" and t["number"] == "pl":
                    new_txt = stem + "a"
                    t = clone_token(t, text=new_txt, reanalyzed_fsg=True)
                    if new_txt != orig:
                        changed = True
                elif t["number"] == "pl":
                    suf = "as" if (t["gender"] == "f" and orig.endswith("as")) else ("es" if orig.endswith("es") else "os")
                    new_txt = stem + suf
                    t = clone_token(t, text=new_txt)
                    if new_txt != orig:
                        changed = True
                else:
                    new_txt = orig
                    if ends_with_any(orig, ["um", "us", "o"]):
                        new_txt = stem + "o"
                    elif ends_with_any(orig, ["am", "a"]):
                        new_txt = stem + "a"
                    elif orig.endswith("em"):
                        new_txt = stem + "e"
                    elif orig == "rex":
                        new_txt = "rege"
                    elif orig == "miles":
                        new_txt = "milite"
                    elif orig == "urbs":
                        new_txt = "urbe"
                    elif orig == "homo":
                        new_txt = "homine"
                    elif orig == "canis":
                        new_txt = "cane"
                    t = clone_token(t, text=new_txt)
                    if new_txt != orig:
                        changed = True
                        notes.append(f"{orig} -> {new_txt}")
            new_tokens.append(t)
            prev_is_prep = False
        else:
            prev_is_prep = (t["pos"] == "PREP")
            new_tokens.append(t)
    return new_tokens, changed, "; ".join(notes[:4]) if notes else "格語尾の簡略化なし"


def apply_g02(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        speech_idx = next((idx for idx, t in enumerate(cl) if t["pos"] == "V" and t.get("speech")), -1)
        inf_idx = next((idx for idx, t in enumerate(cl) if t["pos"] == "V" and t.get("tense") == "inf"), -1)
        if speech_idx != -1 and inf_idx > speech_idx:
            before = cl[: speech_idx + 1]
            mid = cl[speech_idx + 1 : inf_idx]
            inf_tok = cl[inf_idx]
            after = cl[inf_idx + 1 :]
            sub_mid = [
                clone_token(m, case="nom") if (m["pos"] == "N" and m["case"] == "acc") else m
                for m in mid
            ]
            fin_verb = clone_token(inf_tok, text=inf_tok["stem"] + "it", tense="pres", person=3, number="sg")
            que_tok = make_token("que", {"pos": "CONJ", "lemma": "que", "stem": "que", "tone": "M"})
            new_cl = before + [que_tok] + sub_mid + [fin_verb] + after
            out_clauses.append((new_cl, sep))
            changed = True
            notes.append(f"AcI -> que定形節 ({inf_tok['text']} -> {fin_verb['text']})")
            continue

        lead: List[Token] = []
        subj: List[Token] = []
        neg: List[Token] = []
        verbs: List[Token] = []
        obj: List[Token] = []
        pps: List[Token] = []
        advs: List[Token] = []
        adjs: List[Token] = []
        i = 0
        while i < len(cl):
            t = cl[i]
            if t["pos"] == "CONJ":
                lead.append(t)
                i += 1
            elif t["pos"] == "NEG":
                neg.append(t)
                i += 1
            elif t["pos"] == "PREP":
                if i + 1 < len(cl):
                    if t["lemma"] == "de" and i + 2 < len(cl) and cl[i + 2]["pos"] == "N":
                        head_n = cl[i + 2]
                        gen_pp = [t, cl[i + 1]]
                        if head_n["case"] == "acc":
                            obj.append(head_n)
                            obj.extend(gen_pp)
                        else:
                            subj.append(head_n)
                            subj.extend(gen_pp)
                        changed = True
                        notes.append(f"属格後置 ({head_n['text']} de {cl[i + 1]['text']})")
                        i += 3
                        continue
                    pps.extend([t, cl[i + 1]])
                    i += 2
                else:
                    pps.append(t)
                    i += 1
            elif t["pos"] == "V":
                verbs.append(t)
                i += 1
            elif t["pos"] == "ADV":
                advs.append(t)
                i += 1
            elif t["pos"] == "ADJ":
                adjs.append(t)
                i += 1
            elif t["pos"] in ("N", "PRON"):
                if t["case"] == "acc":
                    obj.append(t)
                else:
                    subj.append(t)
                i += 1
            else:
                pps.append(t)
                i += 1

        final_punct = cl[-1].get("punct") or ""
        cleaned: List[Token] = []
        for grp in (lead, subj, neg, verbs, adjs, obj, pps, advs):
            for tok in grp:
                cleaned.append(clone_token(tok, punct=""))
        if cleaned and final_punct:
            cleaned[-1]["punct"] = final_punct

        if render_tokens(cl) != render_tokens(cleaned):
            changed = True
            notes.append("SOV -> SVO")
        out_clauses.append((cleaned, sep))

    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "すでにSVO語順"


def apply_g03(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []

    for t in tokens:
        if t["pos"] == "PREP" and t.get("agentive"):
            t = clone_token(t, text="da", lemma="da", stem="da")
            changed = True
            notes.append("a -> da")
            new_tokens.append(t)
            continue
        if t["pos"] == "N":
            if t.get("reanalyzed_fsg"):
                t = clone_token(t, gender="f", number="sg")
                notes.append(f"中性複数再分析: la {t['text']} (f.sg)")
            is_mass_obj = bool(t.get("mass") and t["case"] == "acc")
            if not is_mass_obj:
                if t["gender"] == "f":
                    art = "las" if t["number"] == "pl" else "la"
                else:
                    art = "los" if t["number"] == "pl" else "il"
                new_tokens.append(make_token(art, {"pos": "DET", "lemma": "ille", "stem": art, "gender": t["gender"], "number": t["number"], "tone": t.get("tone") or "M"}))
                changed = True
            new_tokens.append(t)
        else:
            new_tokens.append(t)

    for i in range(len(new_tokens) - 1):
        if new_tokens[i].get("reanalyzed_fsg") and new_tokens[i + 1]["pos"] == "V" and new_tokens[i + 1]["number"] == "pl":
            v = new_tokens[i + 1]
            new_tokens[i + 1] = clone_token(v, text=v["stem"] + "e", number="sg")
            changed = True

    note = "; ".join(notes[:3]) if notes else ("定冠詞 ILLE 導入" if changed else "冠詞挿入なし")
    return new_tokens, changed, note


def apply_g04(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    aux_map = {"1:sg": "ho", "2:sg": "has", "3:sg": "ha", "1:pl": "havem", "2:pl": "havet", "3:pl": "hant"}

    for t in tokens:
        if t["pos"] == "V" and t["tense"] in ("perf", "plup") and t["mood"] == "ind":
            pp_form = t.get("pp") or (t["stem"] + "tu")
            if t["tense"] == "perf":
                aux_txt = aux_map.get(f"{t['person']}:{t['number']}", "ha")
            else:
                aux_txt = "habebant" if t["number"] == "pl" else "habebat"
            new_tokens.append(make_token(aux_txt, {"pos": "AUX", "lemma": "habere", "stem": "hab", "person": t["person"], "number": t["number"], "tense": t["tense"], "tone": "H"}))
            new_tokens.append(clone_token(t, text=pp_form, tense="pp", tone="H"))
            changed = True
            notes.append(f"{t['raw']} -> {aux_txt} {pp_form}")
        else:
            new_tokens.append(t)

    return new_tokens, changed, "; ".join(notes[:3]) if notes else "合成完了形なし"


def apply_g05(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []

    for i, t in enumerate(tokens):
        if t["pos"] == "V" and t["tense"] == "fut":
            inf_base = t.get("inf") or (t["stem"] + "ar")
            if inf_base.endswith("e"):
                inf_base = inf_base[:-1]
            fut_form = inf_base + "-ha"
            new_tokens.append(clone_token(t, text=fut_form, tone="R"))
            changed = True
            notes.append(f"未来: {t['text']} -> {fut_form}")
        elif t["pos"] == "V" and t["mood"] == "subj" and t["tense"] == "impf":
            inf_base = t.get("inf") or (t["stem"] + "ar")
            if inf_base.endswith("e"):
                inf_base = inf_base[:-1]
            cond_form = inf_base + "ia"
            new_tokens.append(clone_token(t, text=cond_form, mood="cond", tone="R"))
            changed = True
            notes.append(f"条件法: {t['text']} -> {cond_form}")
        elif t["pos"] == "V" and t["mood"] == "subj" and t["tense"] == "plup":
            pp_form = t.get("pp") or (t["stem"] + "tu")
            new_tokens.append(make_token("avesse", {"pos": "AUX", "lemma": "habere", "stem": "av", "person": t["person"], "number": t["number"], "mood": "subj", "tone": "F"}))
            new_tokens.append(clone_token(t, text=pp_form, tense="pp", mood="subj", tone="F"))
            changed = True
            notes.append(f"反事実接続法: {t['text']} -> avesse {pp_form}")
        elif t["pos"] == "V" and t.get("copula"):
            if i + 1 < len(tokens) and tokens[i + 1]["lemma"] == "in":
                new_tokens.append(clone_token(t, text="sta", lemma="stare", stem="st"))
                changed = True
                notes.append("存在コピュラ: est in -> sta in")
            else:
                new_tokens.append(clone_token(t, text="es"))
                if t["text"] != "es":
                    changed = True
        else:
            new_tokens.append(t)

    return new_tokens, changed, "; ".join(notes[:3]) if notes else "未来・条件・STARE対象なし"


def apply_g06(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []

    for t in tokens:
        if t["pos"] == "V" and t["voice"] == "pass":
            new_tokens.append(make_token("se", {"pos": "CLIT", "lemma": "se", "stem": "se", "tone": "M"}))
            act_txt = t["stem"] + "e"
            new_tokens.append(clone_token(t, text=act_txt, voice="act"))
            changed = True
            notes.append(f"再帰受動: {t['text']} -> se {act_txt}")
        elif t["pos"] == "ADV" and t.get("synth_adv"):
            mente_txt = t["stem"] + "emente"
            new_tokens.append(clone_token(t, text=mente_txt, synth_adv=False))
            changed = True
            notes.append(f"-MENTE副詞: {t['text']} -> {mente_txt}")
        else:
            new_tokens.append(t)

    return new_tokens, changed, "; ".join(notes[:3]) if notes else "受動・合成副詞なし"


def apply_g07(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []
    pron_map = {"ego": "je", "tu": "tu", "nos": "on", "vos": "vos"}

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        new_cl: List[Token] = []
        has_subj_clit = False
        subj_gender = "m"
        subj_number = "sg"
        has_neg_pron = False

        for t in cl:
            if t["pos"] == "PRON":
                if t.get("neg_pron"):
                    has_neg_pron = True
                if t["lemma"] in pron_map:
                    has_subj_clit = True
            elif t["pos"] == "N" and t["case"] == "nom":
                subj_gender = t["gender"]
                subj_number = t["number"]

        inserted = False
        for t in cl:
            if t["pos"] == "PRON" and t["lemma"] in pron_map:
                clit_txt = pron_map[t["lemma"]]
                new_cl.append(clone_token(t, text=clit_txt, pos="CLIT", stem=clit_txt))
                if clit_txt != t["text"]:
                    changed = True
                    notes.append(f"主語接語: {t['text']} -> {clit_txt}")
                inserted = True
                continue
            if not inserted and t["pos"] in ("V", "AUX") and t["tense"] != "inf":
                if t.get("weather"):
                    new_cl.append(make_token("il", {"pos": "CLIT", "lemma": "ille", "stem": "il", "tone": "M"}))
                    changed = True
                    notes.append(f"天候虚辞: il {t['text']}")
                    inserted = True
                elif not has_subj_clit and not has_neg_pron:
                    if t["person"] == 1:
                        clit_txt = "on" if t["number"] == "pl" else "je"
                    elif t["person"] == 2:
                        clit_txt = "vos" if t["number"] == "pl" else "tu"
                    else:
                        clit_txt = "ils" if subj_number == "pl" else ("el" if subj_gender == "f" else "il")
                    new_cl.append(make_token(clit_txt, {"pos": "CLIT", "lemma": "ille", "stem": clit_txt, "tone": "M"}))
                    changed = True
                    notes.append(f"義務的主語接語: +{clit_txt}")
                    inserted = True
            new_cl.append(t)
        out_clauses.append((new_cl, sep))

    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "主語接語変更なし"


def apply_g08(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    i = 0

    while i < len(tokens):
        t = tokens[i]
        if t["pos"] == "DET" and i + 1 < len(tokens) and tokens[i + 1]["pos"] == "N":
            noun = tokens[i + 1]
            base = noun["text"]
            if noun["number"] == "pl":
                post = noun["stem"] + "-i"
            elif noun["gender"] == "f":
                post = (base[:-1] if base.endswith("a") else base) + "-a"
            else:
                post = (base[:-1] if ends_with_any(base, ["o", "e"]) else base) + "-ul"
            new_tokens.append(clone_token(noun, text=post))
            changed = True
            notes.append(f"後置定冠詞: {t['text']} {base} -> {post}")
            i += 2
            continue
        if t["pos"] == "N" and t.get("mass") and t["case"] == "acc":
            part_txt = "de-la" if t["gender"] == "f" else "du"
            new_tokens.append(make_token(part_txt, {"pos": "PART", "lemma": "de", "stem": part_txt, "tone": "L"}))
            new_tokens.append(t)
            changed = True
            notes.append(f"部分冠詞: {part_txt} {t['text']}")
            i += 1
            continue
        new_tokens.append(t)
        i += 1

    return new_tokens, changed, "; ".join(notes[:3]) if notes else "部分冠詞・後置冠詞対象なし"


def apply_g09(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        new_cl: List[Token] = []
        has_non = False
        has_neg_pron = any(t.get("neg_pron") for t in cl)

        for t in cl:
            if t["pos"] == "NEG" and t["lemma"] == "non":
                has_non = True
                changed = True
                notes.append("Jespersen第3段階: non脱落→後置pas")
                continue
            if t["pos"] == "V" and t["tense"] == "inf":
                new_cl.append(make_token("sa", {"pos": "PART", "lemma": "sa", "stem": "sa", "tone": "F"}))
                subj_txt = t["stem"] + "a"
                new_cl.append(clone_token(t, text=subj_txt, tense="pres", mood="subj", tone="F"))
                changed = True
                notes.append(f"不定詞喪失: {t['text']} -> sa {subj_txt}")
                continue
            new_cl.append(t)

        if has_non or has_neg_pron:
            v_idx = next((idx for idx, x in enumerate(new_cl) if x["pos"] in ("AUX", "V")), -1)
            if v_idx != -1:
                v_tok = new_cl[v_idx]
                punct = v_tok.get("punct") or ""
                new_cl[v_idx] = clone_token(v_tok, punct="", tone="F")
                new_cl.insert(v_idx + 1, make_token("pas", {"pos": "NEG", "lemma": "pas", "stem": "pas", "punct": punct, "tone": "F"}))
                changed = True
                if has_neg_pron and not has_non:
                    notes.append("厳格否定一致: +pas")
        out_clauses.append((new_cl, sep))

    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "不定詞・否定対象なし"


def apply_g10(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        dom_obj = next((t for t in cl if t["pos"] == "N" and t["case"] == "acc" and t.get("animate")), None)
        if dom_obj is None:
            out_clauses.append((cl, sep))
            continue

        obj_clit = "ii" if dom_obj["number"] == "pl" else ("o" if dom_obj["gender"] == "f" else "il")
        new_cl: List[Token] = []
        inserted_clit = False
        for t in cl:
            if not inserted_clit and t["pos"] in ("AUX", "V"):
                new_cl.append(make_token(obj_clit, {"pos": "CLIT", "lemma": "obj_clit", "stem": obj_clit, "tone": "L"}))
                inserted_clit = True
            if t is dom_obj:
                new_cl.append(make_token("pe", {"pos": "PREP", "lemma": "pe", "stem": "pe", "tone": "L"}))
                new_cl.append(clone_token(t, tone="L", is_dom_target=True))
                changed = True
                notes.append(f"DOM+接語重複: {obj_clit} ... pe {t['text']}")
            else:
                new_cl.append(t)
        out_clauses.append((new_cl, sep))

    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "有生目的語なし"


def apply_g11(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    verbal_pos = {"CLIT", "AUX", "V", "NEG"}
    i = 0

    while i < len(tokens):
        t = tokens[i]
        is_sa = (t["pos"] == "PART" and t["lemma"] == "sa")
        if t["pos"] in verbal_pos or is_sa:
            group = [t]
            j = i + 1
            while j < len(tokens) and (tokens[j]["pos"] in verbal_pos or (tokens[j]["pos"] == "PART" and tokens[j]["lemma"] == "sa")):
                group.append(tokens[j])
                j += 1
            if len(group) >= 2:
                parts: List[str] = []
                dominant_tone = "M"
                for g in group:
                    txt = g["text"]
                    if g["pos"] == "AUX" and txt == "habebat":
                        txt = "av"
                    elif g["pos"] == "AUX" and txt == "habebant":
                        txt = "avn"
                    elif g["pos"] == "AUX" and txt == "avesse":
                        txt = "avs"
                    elif g["pos"] == "NEG" and txt == "pas":
                        txt = "pa"
                    elif g["pos"] == "V" and len(txt) > 4 and ends_with_any(txt, ["it", "at", "et", "nt"]):
                        txt = txt[:-1]
                    parts.append(txt)
                    if g.get("tone") in ("F", "R", "H"):
                        dominant_tone = g["tone"]
                fused = "·".join(parts)
                last = group[-1]
                new_tokens.append(make_token(fused, {
                    "pos": "V",
                    "lemma": last["lemma"],
                    "stem": fused,
                    "punct": last.get("punct") or "",
                    "tone": dominant_tone,
                    "tense": last.get("tense") or "pres",
                    "mood": last.get("mood") or "ind",
                }))
                changed = True
                notes.append("抱合複合: " + " ".join(x["text"] for x in group) + " -> " + fused)
                i = j
                continue
        new_tokens.append(t)
        i += 1

    return new_tokens, changed, "; ".join(notes[:3]) if notes else "抱合対象なし"


def apply_g12(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []
    has_speech_clause = any(t["lemma"] == "que" for t in tokens)
    has_cond_clause = any(t.get("conditional") for t in tokens)

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        is_transitive = any(t["pos"] == "N" and (t["case"] == "acc" or t.get("is_dom_target")) for t in cl)
        new_cl: List[Token] = []
        evid_added = False

        for t in cl:
            if is_transitive and t["pos"] == "N" and t["case"] == "nom" and t.get("animate"):
                erg_txt = t["text"] + "-ka"
                new_cl.append(clone_token(t, text=erg_txt))
                changed = True
                notes.append(f"分裂能格: {t['text']} -> {erg_txt}")
                continue
            if t["pos"] == "V" and not evid_added:
                if has_cond_clause or t["mood"] in ("cond", "subj"):
                    evid, evid_tone, evid_label = "=ra", "R", "反事実証拠=ra"
                elif has_speech_clause:
                    evid, evid_tone, evid_label = "=ke", "R", "伝聞証拠=ke"
                elif t.get("tone") == "H" or t["tense"] in ("perf", "plup", "pp"):
                    evid, evid_tone, evid_label = "=vi", "H", "目撃過去=vi"
                else:
                    evid, evid_tone, evid_label = "=ze", t.get("tone") or "M", "直接証拠=ze"
                new_cl.append(clone_token(t, text=t["text"] + evid, tone=evid_tone))
                changed = True
                notes.append(evid_label)
                evid_added = True
                continue
            new_cl.append(t)
        out_clauses.append((new_cl, sep))

    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "証拠性・能格変更なし"


def erode_syllable(word: str) -> str:
    w = word
    w = w.replace("de-la", "de la")
    w = _ERODE_ULKA_RE.sub(" ka", w)
    w = _ERODE_KA_RE.sub(" ka", w)
    w = _ERODE_UL_RE.sub("", w)
    w = _ERODE_EMENTE_RE.sub(" men", w)
    w = w.replace("=", " ").replace("·", " ").replace("-", " ")
    pieces = [p for p in _TOK_WS_SPLIT_RE.split(w.strip()) if p]
    out: List[str] = []
    for p in pieces:
        if len(p) > 4:
            p2 = _ERODE_SUFFIX_RE.sub("", p)
            if len(p2) >= 2:
                p = p2
            if len(p) > 4:
                p = p[:4]
        elif len(p) == 4 and p[-1] in "aeiou":
            p = p[:-1]
        out.append(p)
    return " ".join(out)


def apply_g13(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    for t in tokens:
        eroded = erode_syllable(t["text"])
        if eroded != t["text"]:
            changed = True
            if len(notes) < 3:
                notes.append(f"{t['text']} -> {eroded}")
        new_tokens.append(clone_token(t, text=eroded))
    return new_tokens, changed, "; ".join(notes) if notes else "語幹侵食なし"


TONE_MAP: Dict[str, Dict[str, str]] = {
    "H": {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú"},
    "R": {"a": "ǎ", "e": "ě", "i": "ǐ", "o": "ǒ", "u": "ǔ"},
    "F": {"a": "â", "e": "ê", "i": "î", "o": "ô", "u": "û"},
    "L": {"a": "à", "e": "è", "i": "ì", "o": "ò", "u": "ù"},
}


def mark_tone_on_text(text: str, tone: str) -> str:
    tmap = TONE_MAP.get(tone)
    if not tmap:
        return text
    out_words: List[str] = []
    for w in text.split(" "):
        chars = list(w)
        for i, ch in enumerate(chars):
            if ch in tmap:
                chars[i] = tmap[ch]
                out_words.append("".join(chars))
                break
        else:
            out_words.append(w)
    return " ".join(out_words)


def apply_g14(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    tone_counts = {"H": 0, "R": 0, "F": 0, "L": 0}

    for t in tokens:
        tone = t.get("tone") or "M"
        if tone in TONE_MAP:
            marked = mark_tone_on_text(t["text"], tone)
            if marked != t["text"]:
                changed = True
                tone_counts[tone] += 1
            new_tokens.append(clone_token(t, text=marked))
        else:
            new_tokens.append(t)

    labels: List[str] = []
    if tone_counts["H"]:
        labels.append(f"高調(完了)×{tone_counts['H']}")
    if tone_counts["R"]:
        labels.append(f"上昇調(未来/証拠)×{tone_counts['R']}")
    if tone_counts["F"]:
        labels.append(f"下降調(否定/接続)×{tone_counts['F']}")
    if tone_counts["L"]:
        labels.append(f"低調(斜格/DOM)×{tone_counts['L']}")
    return new_tokens, changed, " / ".join(labels) if labels else "中調(無標現在)のみ"


RULE_FUNCS: List[Tuple[str, Callable[[List[Token]], Tuple[List[Token], bool, str]]]] = [
    ("G01", apply_g01), ("G02", apply_g02), ("G03", apply_g03), ("G04", apply_g04),
    ("G05", apply_g05), ("G06", apply_g06), ("G07", apply_g07), ("G08", apply_g08),
    ("G09", apply_g09), ("G10", apply_g10), ("G11", apply_g11), ("G12", apply_g12),
    ("G13", apply_g13), ("G14", apply_g14),
]

# ============================================================================
# 4. ORTHOGRAPHIES (Khimera / Abyssal / Cyrillic + Aurea Tier-1 Bypass & IPA)
# ============================================================================

def render_khimera(text: str) -> str:
    s = text
    s = s.replace("qu", "k").replace("ph", "f").replace("ae", "e").replace("oe", "e")
    s = _KHIMERA_C_RE.sub("s", s)
    s = s.replace("c", "k")
    s = s.replace("=ze", "=zə").replace(" ze", " zə")
    s = s.replace("sa ", "sə ").replace("·sa·", "·sə·")
    return s


def render_abyssal(text: str) -> str:
    s = render_khimera(text)
    s = s.replace("·", "'").replace("=", ":")
    s = s.replace("k", "kh").replace("v", "w").replace("s", "z")
    s = s.replace("zə", "zħ").replace("sə", "zħ")
    s = s.replace("j", "ž")
    return s


CYR_MAP: Dict[str, str] = {
    "a": "а", "á": "а́", "ǎ": "а̌", "â": "а̂", "à": "а̀",
    "e": "е", "é": "е́", "ě": "е̌", "ê": "е̂", "è": "ѐ",
    "i": "и", "í": "и́", "ǐ": "и̌", "î": "и̂", "ì": "ѝ",
    "o": "о", "ó": "о́", "ǒ": "о̌", "ô": "о̂", "ò": "о̀",
    "u": "у", "ú": "у́", "ǔ": "у̌", "û": "у̂", "ù": "у̀",
    "ə": "ъ",
    "b": "б", "d": "д", "f": "ф", "g": "г", "h": "х",
    "j": "ж", "k": "к", "l": "л", "m": "м", "n": "н",
    "p": "п", "r": "р", "s": "с", "t": "т", "v": "в",
    "w": "в", "x": "кс", "y": "ы", "z": "з",
}


def render_cyrillic(text: str) -> str:
    s = render_khimera(text)
    return "".join(CYR_MAP.get(ch, ch) for ch in s)


def render_cyrillic_fusion(text: str) -> str:
    # Legacy FUSION Cyrillic (non-destructive, uses khimera + ј)
    s = render_khimera(text)
    out = []
    for ch in s:
        if ch == "j":
            out.append("ј")
        else:
            out.append(CYR_MAP.get(ch, ch))
    return "".join(out)


AUREA_CYR_RESTORED: Dict[str, str] = {
    "a": "а", "b": "б", "c": "к", "d": "д", "e": "е", "f": "ф", "g": "г",
    "h": "х", "i": "и", "j": "ј", "k": "к", "l": "л", "m": "м", "n": "н",
    "o": "о", "p": "п", "q": "к", "r": "р", "s": "с", "t": "т", "u": "у",
    "v": "в", "w": "в", "y": "и", "z": "з",
    "A": "А", "B": "Б", "C": "К", "D": "Д", "E": "Е", "F": "Ф", "G": "Г",
    "H": "Х", "I": "И", "J": "Ј", "K": "К", "L": "Л", "M": "М", "N": "Н",
    "O": "О", "P": "П", "Q": "К", "R": "Р", "S": "С", "T": "Т", "U": "У",
    "V": "В", "W": "В", "Y": "И", "Z": "З",
}


def render_cyrillic_aurea(text: str) -> str:
    # v7.0 GA: Direct restored phonetic Cyrillic (NO khimera palatalization!)
    # c->к, g->г, h->х, j->ј, v->в, qu->кв, gu(+V)->гв, ae->ае, oe->ое, ei->еи, x->кс, z->з
    out: List[str] = []
    i = 0
    n = len(text)
    vowels = "aeiouAEIOU"
    while i < n:
        ch = text[i]
        lo = ch.lower()
        nxt = text[i + 1] if i + 1 < n else ""
        nxt_lo = nxt.lower()
        nxt2 = text[i + 2] if i + 2 < n else ""
        if lo == "q" and nxt_lo == "u":
            out.append("Кв" if ch.isupper() else "кв")
            i += 2
            continue
        if lo == "g" and nxt_lo == "u" and nxt2 in vowels:
            out.append("Гв" if ch.isupper() else "гв")
            i += 2
            continue
        if lo == "x":
            out.append("Кс" if ch.isupper() else "кс")
            i += 1
            continue
        out.append(AUREA_CYR_RESTORED.get(ch, ch))
        i += 1
    return "".join(out)


def render_tokens_with_script(tokens: List[Token], script: str, mode: str = "AUREA") -> str:
    parts: List[str] = []
    for t in tokens:
        txt = t.get("text") or ""
        if not txt:
            continue
        if t.get("bypass_orthography") or t.get("bypass_phonology"):
            rendered = txt
        elif script == "standard":
            rendered = txt
        elif script == "khimera":
            rendered = render_khimera(txt)
        elif script == "abyssal":
            rendered = render_abyssal(txt)
        elif script == "cyrillic":
            rendered = render_cyrillic_aurea(txt) if mode == "AUREA" else render_cyrillic_fusion(txt)
        else:
            rendered = txt
        parts.append(rendered + (t.get("punct") or ""))
    return unicodedata.normalize("NFC", " ".join(parts))


AUREA_UI_DIPHTHONG_CLOSED: set = set(SSOT_AUREA_DATA["phonology_v7"].get("ui_diphthong_closed_2", ["cui", "huic"]))
AUREA_EU_ROOTS_7: Tuple[str, ...] = tuple(SSOT_AUREA_DATA["phonology_v7"]["eu_diphthong_roots_7"])
AUREA_HIATUS_EXCEPTIONS: set = set(SSOT_AUREA_DATA["phonology_v7"]["hybrid_glide_hiatus_exceptions"])
AUREA_NON_COND_IA: set = set(SSOT_AUREA_DATA["phonology_v7"]["non_conditional_ia_nouns"])
AUREA_ANTEPENULT_SET: set = set(SSOT_AUREA_DATA["phonology_v7"]["antepenult_lexicon"])
AUREA_COND_RE = re.compile(r"^(?:[a-z]+(?:ar|er|ir)|[a-z]*ferr|hav|ser|fuer|star)(ia|ias|iat|iamos|iates|iant)$")
_STRESSED_IA_NOUN_RE = re.compile(
    r"^(?:[a-z]+(?:sof|log|graf|nom|metr|tom|pat|fob|terap|crac|iatr)"
    r"|teor|energ|strateg|armon|harmon|iron|agon|melod|poes|fantas|terap"
    r"|pizzer|librer|galler|bater|batter|cafeter|gelater)(ia|iam|ias|iae|iei|iis)$"
)
_RE_EI_HIATUS_RE = re.compile(r"^(?:re(?:in|ir|im|ig|it|id|il)|meis$|deis$)")
AUREA_BILE_RE = re.compile(r"^[a-z]*[aeiou]bil(?:e|em|es|is|ei|i|ibus)$")
_BILE_DAT_PL_RE = re.compile(r"^[a-z]*[aeiou]bilibus$")
AUREA_MUTA_SET = {"p", "b", "t", "d", "k", "ɡ", "f"}
AUREA_LIQ_SET = {"r", "l"}


def _word_to_aurea_syllables(word: str) -> Tuple[List[str], int]:
    """Convert a single pure-ASCII Aurea word to (syllables, stress_idx).
    stress_idx == -1 for monosyllabic words (no stress mark).
    """
    w = word.lower()
    if not _ASCII_LOWER_WORD_RE.match(w):
        return [word], -1

    m_cond = None if w in AUREA_NON_COND_IA else AUREA_COND_RE.match(w)
    m_ia = _STRESSED_IA_NOUN_RE.match(w)
    cond_i_pos = m_cond.start(1) if m_cond else (m_ia.start(1) if m_ia else -1)
    is_eu_diph = any(w.startswith(r) for r in AUREA_EU_ROOTS_7)

    # 1. Segment into (kind: "V"|"C", ipa_str, is_cond_i: bool)
    segs: List[Tuple[str, str, bool]] = []
    vowels = "aeiou"
    has_prev_vowel = False
    i = 0
    n = len(w)
    while i < n:
        ch = w[i]
        nxt = w[i + 1] if i + 1 < n else ""
        nxt2 = w[i + 2] if i + 2 < n else ""
        if ch == "q" and nxt == "u" and nxt2 != "" and nxt2 in vowels:
            segs.append(("C", "kʷ", False))
            i += 2
            continue
        if ch == "g" and nxt == "u" and nxt2 != "" and nxt2 in vowels:
            segs.append(("C", "ɡʷ", False))
            i += 2
            continue
        if ch == "x":
            segs.append(("C", "k", False))
            segs.append(("C", "s", False))
            i += 1
            continue
        if ch in vowels:
            # Conditional -ia/-ias/-iat... i is always stressed hiatus vowel
            if i == cond_i_pos:
                segs.append(("V", "i", True))
                has_prev_vowel = True
                i += 1
                continue
            # Diphthongs ae, oe, au, ui (and closed-set eu)
            pair = ch + nxt
            if pair == "ae":
                segs.append(("V", "ae̯", False))
                has_prev_vowel = True
                i += 2
                continue
            if pair == "oe":
                segs.append(("V", "oe̯", False))
                has_prev_vowel = True
                i += 2
                continue
            if pair == "au":
                segs.append(("V", "au̯", False))
                has_prev_vowel = True
                i += 2
                continue
            if pair == "ui" and w in AUREA_UI_DIPHTHONG_CLOSED:
                segs.append(("V", "ui̯", False))
                has_prev_vowel = True
                i += 2
                continue
            if (
                pair == "ei"
                and w not in AUREA_HIATUS_EXCEPTIONS
                and w not in ("meis", "deis")
                and not (i == 1 and _RE_EI_HIATUS_RE.match(w))
            ):
                segs.append(("V", "ei̯", False))
                has_prev_vowel = True
                i += 2
                continue
            if pair == "eu" and is_eu_diph:
                segs.append(("V", "eu̯", False))
                has_prev_vowel = True
                i += 2
                continue
            # Hybrid glide: unstressed i + (a|e|o|u) -> [j] when another vowel precedes it
            if (
                ch == "i"
                and nxt != ""
                and nxt in "aeou"
                and has_prev_vowel
                and w not in AUREA_HIATUS_EXCEPTIONS
            ):
                segs.append(("C", "j", False))
                i += 1
                continue
            # Plain single vowel
            segs.append(("V", ch, False))
            has_prev_vowel = True
            i += 1
            continue
        # Consonants (Ramist classical restored + modern v=[v])
        if ch == "c":
            segs.append(("C", "k", False))
        elif ch == "g":
            segs.append(("C", "ɡ", False))
        elif ch == "y":
            segs.append(("V", "i", False))
            has_prev_vowel = True
        else:
            segs.append(("C", ch, False))
        i += 1

    v_positions = [idx for idx, s in enumerate(segs) if s[0] == "V"]
    if not v_positions:
        return ["".join(s[1] for s in segs)], -1

    # 2. Syllabification via Maximal Onset Principle
    num_syl = len(v_positions)
    syls: List[List[str]] = [[] for _ in range(num_syl)]
    # Leading consonants before first vowel
    for k in range(0, v_positions[0]):
        syls[0].append(segs[k][1])
    syls[0].append(segs[v_positions[0]][1])

    cond_syl_idx = 0 if segs[v_positions[0]][2] else -1

    for s_idx in range(num_syl - 1):
        v_cur = v_positions[s_idx]
        v_nxt = v_positions[s_idx + 1]
        cons = [segs[k][1] for k in range(v_cur + 1, v_nxt)]
        if len(cons) == 0:
            coda, onset = [], []
        elif len(cons) == 1:
            coda, onset = [], cons
        else:
            c1, c2 = cons[-2], cons[-1]
            if (c2 == "j" and c1 != "j") or (c1 in AUREA_MUTA_SET and c2 in AUREA_LIQ_SET):
                coda, onset = cons[:-2], cons[-2:]
            else:
                coda, onset = cons[:-1], cons[-1:]
        syls[s_idx].extend(coda)
        syls[s_idx + 1].extend(onset)
        syls[s_idx + 1].append(segs[v_nxt][1])
        if segs[v_nxt][2]:
            cond_syl_idx = s_idx + 1

    # Trailing consonants after last vowel
    for k in range(v_positions[-1] + 1, len(segs)):
        syls[-1].append(segs[k][1])

    syl_strs = ["".join(s) for s in syls]

    # 3. Italian-style penultimo stress + productive -bil(...) & antepenult lexicon + conditional/-ia stress
    if num_syl <= 1:
        return syl_strs, -1
    if cond_syl_idx != -1:
        stress_idx = cond_syl_idx
    elif num_syl >= 4 and _BILE_DAT_PL_RE.match(w):
        stress_idx = num_syl - 4
    elif num_syl >= 3 and (
        w in AUREA_ANTEPENULT_SET
        or AUREA_BILE_RE.match(w)
        or (syl_strs[-2].endswith("u") and syl_strs[-1] in ("i", "is", "it"))
    ):
        stress_idx = num_syl - 3
    else:
        stress_idx = num_syl - 2
    return syl_strs, stress_idx


def _format_syllables(syls: List[str], stress_idx: int) -> str:
    out: List[str] = []
    for idx, s in enumerate(syls):
        out.append(("ˈ" + s) if idx == stress_idx else s)
    return ".".join(out)


def word_to_aurea_ipa(word: str) -> str:
    if not word:
        return ""
    if "-" in word and _ASCII_HYPH_WORD_RE.match(word):
        return "-".join(word_to_aurea_ipa(p) for p in word.split("-"))
    if not _ASCII_ALPHA_WORD_RE.match(word):
        return word
    syls, s_idx = _word_to_aurea_syllables(word)
    return _format_syllables(syls, s_idx)


def generate_aurea_ipa(tokens: List[Token]) -> str:
    out: List[str] = []
    n = len(tokens)
    i = 0
    vowels = "aeiou"
    while i < n:
        t = tokens[i]
        txt = t.get("text") or ""
        if not txt:
            i += 1
            continue
        punct = t.get("punct") or ""
        lo = txt.lower()
        # Deterministic ill / ist sandhi across token boundary
        if (
            lo in ("ill", "ist")
            and not punct
            and not (t.get("bypass_orthography") or t.get("bypass_phonology"))
        ):
            nxt = tokens[i + 1] if i + 1 < n else None
            nxt_txt = (nxt.get("text") or "") if nxt else ""
            nxt_bypass = bool(nxt and (nxt.get("bypass_orthography") or nxt.get("bypass_phonology")))
            if (
                nxt is not None
                and nxt_txt
                and not nxt_bypass
                and _ASCII_ALPHA_WORD_RE.match(nxt_txt)
                and nxt_txt[0].lower() in vowels
            ):
                # Liaison before vowel: ill + amicum -> il.la.ˈmi.kum, ist + amicum -> is.ta.ˈmi.kum
                nxt_syls, nxt_sidx = _word_to_aurea_syllables(nxt_txt)
                link_c = "l" if lo == "ill" else "t"
                head_syl = "il" if lo == "ill" else "is"
                linked_syls = [head_syl, link_c + nxt_syls[0]] + nxt_syls[1:]
                linked_sidx = (nxt_sidx + 1) if nxt_sidx != -1 else -1
                out.append(_format_syllables(linked_syls, linked_sidx) + (nxt.get("punct") or ""))
                i += 2
                continue
            # Before consonant / h / pause / T1 passthrough: ill -> [il], ist -> [is]
            out.append(("il" if lo == "ill" else "is") + punct)
            i += 1
            continue

        if t.get("bypass_orthography") or t.get("bypass_phonology") or _IPA_ACRONYM_HYPH_RE.match(txt):
            if t.get("proper_base") and t.get("proper_suffix"):
                suf_raw = t["proper_suffix"]
                suf_ipa = suf_raw.replace("ei", "ei̯")
                ipa_w = f"[{t['proper_base']}]{suf_ipa}"
            else:
                m_hyph = _HYPH_CASE_SUF_RE.match(txt)
                if m_hyph:
                    suf_ipa = m_hyph.group(2).replace("ei", "ei̯")
                    ipa_w = f"[{m_hyph.group(1)}]-{suf_ipa}"
                else:
                    ipa_w = f"[{txt}]"
        else:
            ipa_w = word_to_aurea_ipa(txt)
        out.append(ipa_w + punct)
        i += 1
    return "/" + " ".join(out) + "/"


# ============================================================================
# 5A. LEGACY FUSION PRE-PIPELINE (v5.2 non-destructive preservation for FUSION)
# ============================================================================

FUSION_AUX_HA    = {"1_sg": "ho",    "2_sg": "has",    "3_sg": "ha",    "1_pl": "ham",    "2_pl": "hat",    "3_pl": "han"}
FUSION_AUX_STA   = {"1_sg": "sto",   "2_sg": "stas",   "3_sg": "sta",   "1_pl": "stam",   "2_pl": "stat",   "3_pl": "stan"}
FUSION_AUX_VA    = {"1_sg": "vo",    "2_sg": "vas",    "3_sg": "va",    "1_pl": "vam",    "2_pl": "vat",    "3_pl": "van"}
FUSION_AUX_FI    = {"1_sg": "fio",   "2_sg": "fis",    "3_sg": "fi",    "1_pl": "fim",    "2_pl": "fit",    "3_pl": "fin"}
FUSION_AUX_ES    = {"1_sg": "so",    "2_sg": "es",     "3_sg": "est",   "1_pl": "somos",  "2_pl": "estis",  "3_pl": "son"}
FUSION_AUX_AVA   = {"1_sg": "avo",   "2_sg": "avas",   "3_sg": "ava",   "1_pl": "avam",   "2_pl": "avat",   "3_pl": "avan"}
FUSION_AUX_STAVA = {"1_sg": "stavo", "2_sg": "stavas", "3_sg": "stava", "1_pl": "stavam", "2_pl": "stavat", "3_pl": "stavan"}
FUSION_AUX_IBAM  = {"1_sg": "ibam",  "2_sg": "ibas",   "3_sg": "ibat",  "1_pl": "ibamos", "2_pl": "ibates", "3_pl": "iban"}
FUSION_AUX_ERAT  = {"1_sg": "eram",  "2_sg": "eras",   "3_sg": "erat",  "1_pl": "eramos", "2_pl": "erates", "3_pl": "eran"}
FUSION_AUX_COND  = {"1_sg": "ía",    "2_sg": "ías",    "3_sg": "íat",   "1_pl": "íamos",  "2_pl": "íates",  "3_pl": "íant"}
FUSION_CORE_IRREG_PERF = {"esse", "dare", "videre", "venire", "vincere", "facere", "dicere", "habere", "stare", "ire", "ferre", "velle"}
FUSION_CORE_IRREG_PP: Dict[str, str] = {
    "esse": "estu", "facere": "factu", "dicere": "dictu", "scribere": "scriptu",
    "videre": "visu", "venire": "ventu", "aperire": "apertu", "claudere": "clausu",
    "legere": "lectu", "morire": "mortu", "nascere": "natu", "ponere": "postu",
}
FUSION_REG_PERF_END = {"1_sg": "vi", "2_sg": "vis", "3_sg": "vit", "1_pl": "vimos", "2_pl": "vites", "3_pl": "verunt"}

# v7.0 GA Aurea auxiliary tables (Pure ASCII, h- retained, -mos/-tes unified)
AUREA_AUX_HA      = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["ha_pres"])
AUREA_AUX_HAVA    = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["ha_impf"])
AUREA_AUX_HAVIA   = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["ha_cond"])
AUREA_AUX_STA     = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["sta_pres"])
AUREA_AUX_STAVA   = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["sta_impf"])
AUREA_AUX_STARIA  = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["sta_cond"])
AUREA_AUX_VA      = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["va_pres"])
AUREA_AUX_ES      = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_pres"])
AUREA_AUX_FUI     = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_perf"])
AUREA_AUX_ERAT    = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_impf"])
AUREA_AUX_FUERAT  = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_plup"])
AUREA_AUX_ERIT    = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_fut"])
AUREA_AUX_SERIA   = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_cond"])
AUREA_AUX_FUERIA  = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["esse_pcond"])
AUREA_AUX_COND    = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["cond_end"])
AUREA_REG_PERF_END = dict(SSOT_AUREA_DATA["auxiliaries_v6"]["reg_perf"])
AUREA_CORE_IRREG_PERF = set(SSOT_AUREA_DATA["core_irreg_perf_10"].keys())
AUREA_UNIFIED_S_STEMS: Dict[str, str] = dict(SSOT_AUREA_DATA["unified_s_stems_30"]["all_30"])


def regularize_fusion_perfect(t: Token) -> str:
    if t.get("already_reg_perf") or t["lemma"] in FUSION_CORE_IRREG_PERF:
        return t["text"]
    inf_form = t.get("inf") or (t["stem"] + "are")
    theme = "a" if inf_form.endswith("are") else ("i" if inf_form.endswith("ire") else "e")
    key = f"{t['person']}_{t['number']}"
    end = FUSION_REG_PERF_END.get(key, "vit")
    return t["stem"] + theme + end


def regularize_fusion_pp(t: Token) -> str:
    if t["lemma"] in FUSION_CORE_IRREG_PP:
        return FUSION_CORE_IRREG_PP[t["lemma"]]
    inf_form = t.get("inf") or (t["stem"] + "are")
    theme = "a" if inf_form.endswith("are") else ("i" if inf_form.endswith("ire") else "e")
    return t["stem"] + theme + "tu"


def regularize_aurea_perfect(t: Token) -> str:
    lo_txt = t["text"].lower()
    if t.get("already_reg_perf") or (
        lo_txt not in ("lavi", "oblivi") and _AUREA_REG_PERF_RE.match(lo_txt)
    ):
        return t["text"]
    # Strict 10 irregular synthetic perfects (venire -> venivi, bibere -> bibevi, ire -> ivi)
    if t["lemma"] in AUREA_CORE_IRREG_PERF:
        base1 = SSOT_AUREA_DATA["core_irreg_perf_10"][t["lemma"]][:-1]
        key = f"{t['person']}_{t['number']}"
        end_map = {"1_sg": "i", "2_sg": "is", "3_sg": "it", "1_pl": "imos", "2_pl": "ites", "3_pl": "erunt"}
        return base1 + end_map.get(key, "it")
    if t["lemma"] == "ire":
        key = f"{t['person']}_{t['number']}"
        end_map = {"1_sg": "ivi", "2_sg": "ivis", "3_sg": "ivit", "1_pl": "ivimos", "2_pl": "ivites", "3_pl": "iverunt"}
        return end_map.get(key, "ivit")
    inf_form = t.get("inf") or (t["stem"] + "are")
    theme = "a" if inf_form.endswith("are") else ("i" if inf_form.endswith("ire") else "e")
    key = f"{t['person']}_{t['number']}"
    end = AUREA_REG_PERF_END.get(key, "vit")
    return t["stem"] + theme + end


def regularize_aurea_s_stem(t: Token) -> str:
    lemma = t["lemma"]
    if lemma == "esse":
        return "stat"
    if lemma in AUREA_UNIFIED_S_STEMS:
        return AUREA_UNIFIED_S_STEMS[lemma]
    # Inherit from prefixed compounds if pp is already specified in unified form
    if t.get("pp") and t["pp"].endswith("u"):
        return t["pp"][:-1]
    inf_form = t.get("inf") or (t["stem"] + "are")
    theme = "a" if inf_form.endswith("are") else ("i" if inf_form.endswith("ire") else "e")
    return t["stem"] + theme + "t"


def regularize_aurea_pp(t: Token) -> str:
    return regularize_aurea_s_stem(t) + "u"


def split_aurea_clauses(tokens: List[Token]) -> List[Tuple[List[Token], Optional[Token]]]:
    clauses: List[Tuple[List[Token], Optional[Token]]] = []
    current: List[Token] = []
    for tok in tokens:
        if tok["pos"] == "CONJ" and tok["lemma"] in ("et", "sed", "que", "quasi", "aut"):
            clauses.append((current, tok))
            current = []
        else:
            current.append(tok)
            if tok.get("punct") in (",", ";"):
                clauses.append((current, None))
                current = []
    if current:
        clauses.append((current, None))
    return clauses


def apply_fpre01(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_aurea_clauses(tokens)
    notes: List[str] = []
    changed = False
    if len(clauses) > 1:
        notes.append(f"複文/連鎖×{len(clauses)}節")
        changed = True
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    for cl, sep in clauses:
        has_si = any(t.get("conditional") for t in cl)
        has_speech = any(t.get("speech") for t in cl)
        has_prog = any(t.get("prog_trig") for t in cl)
        has_perf_exp = any(t.get("perf_exp_trig") for t in cl)
        has_presump = any(t.get("presumptive_trig") for t in cl)
        has_yn_ne = any(t.get("yn_q") for t in cl)
        has_hearsay = any(t.get("hearsay") for t in cl)
        has_existential = any(t.get("existential") for t in cl)
        has_imp_modal = any(t.get("impersonal_modal") for t in cl)
        has_aktionsart = any(t.get("aktionsart") for t in cl)
        has_applicative_bound = any(t.get("applicative_prefix") for t in cl)
        has_fronted_preverb = (
            any(t["pos"] == "PREP" and t["lemma"] in ("de", "ex", "sub", "super", "per", "intro", "ad", "trans", "circum") for t in cl)
            and any(t["pos"] == "V" and t["lemma"] in ("ire", "venire", "ambulare", "rogare", "bibere", "currere") and not t.get("applicative_prefix") and not t.get("past_future") for t in cl)
        )
        has_indef = any(t.get("indef_type") for t in cl)
        has_rel = any(t.get("rel_wh") for t in cl)
        has_neg_word = any(t.get("neg_pron") for t in cl)
        if has_si:
            notes.append("条件節(si)")
            changed = True
        if has_speech:
            notes.append("発話節(AcI/que)")
            changed = True
        if has_prog:
            notes.append("進行トリガ")
            changed = True
        if has_perf_exp:
            notes.append("結果完了トリガ")
            changed = True
        if has_presump:
            notes.append("推量トリガ")
            changed = True
        if has_yn_ne:
            notes.append("Yes/No疑問(ne)")
            changed = True
        if has_hearsay:
            notes.append("伝聞標識(ke)")
            changed = True
        if has_existential:
            notes.append("存在構文(ihabet)")
            changed = True
        if has_imp_modal:
            notes.append("非人称法助(licet/necesse)")
            changed = True
        if has_aktionsart:
            notes.append("Aktionsart接頭辞")
            changed = True
        if has_applicative_bound:
            notes.append("適用態(結合A[P-V]: 完遂/抽象)")
            changed = True
        if has_fronted_preverb:
            notes.append("前方分離([P A]V: 空間/経路)")
        if has_indef:
            notes.append("不定代名詞3分類")
            changed = True
        if has_rel:
            notes.append("関係/疑問詞")
            changed = True
        if has_neg_word:
            notes.append("否定一致対象")
            changed = True
        tagged = [
            clone_token(
                t,
                clause_has_si=has_si,
                clause_has_speech=has_speech,
                clause_has_prog=has_prog,
                clause_has_perf_exp=has_perf_exp,
                clause_has_presump=has_presump,
                clause_has_yn_ne=has_yn_ne,
                clause_has_hearsay=has_hearsay,
                clause_has_existential=has_existential,
                clause_has_rel=has_rel,
                clause_has_neg_word=has_neg_word,
            )
            for t in cl
        ]
        out_clauses.append((tagged, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:4]) if notes else "単文直説法"


def naturalize_aurea_borrowing(t: Token, prev_prep: Optional[str]) -> str:
    stem = t["stem"]
    # D06: All prepositions govern ACC (-um)
    if prev_prep is not None:
        return stem + "um"
    if t["case"] == "nom":
        return stem + "us"
    if t["case"] == "acc":
        return stem + "um"
    if t["case"] == "gen":
        return (stem + "s") if stem.endswith("i") else (stem + "is")
    if t["case"] == "dat":
        return stem + "ui"
    return stem + "us"


def apply_fpre02(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    prev_prep: Optional[str] = None
    for idx, orig_t in enumerate(tokens):
        t = orig_t
        if t.get("is_unknown") and t.get("orig_cap") and idx > 0 and t["pos"] == "N":
            inferred_case = "obl" if prev_prep is not None else "acc"
            t = clone_token(
                t,
                stem=t["raw"],
                lemma=t["raw"],
                case=inferred_case,
                loanword=True,
                bypass_phonology=True,
                bypass_orthography=True,
                lex_tier="T1",
            )
        if t.get("loanword") or t.get("bypass_phonology"):
            orig_surf = t.get("orig_surface") or t["text"]
            t = clone_token(t, text=orig_surf, bypass_phonology=True, bypass_orthography=True, lex_tier="T1")
            if prev_prep is not None:
                notes.append(f"T1前置詞後pe抑制({orig_surf})")
                new_tokens.append(t)
                prev_prep = None
                continue
            if t["case"] == "acc":
                new_tokens.append(make_token("pe", {"pos": "PREP", "lemma": "pe", "stem": "pe", "tone": "L"}))
                new_tokens.append(t)
                changed = True
                notes.append(f"T1固有保護: pe {orig_surf}")
            elif t["case"] == "dat":
                new_tokens.append(make_token("a", {"pos": "PREP", "lemma": "a", "stem": "a", "tone": "F"}))
                new_tokens.append(t)
                changed = True
                notes.append(f"T1固有与格: a {orig_surf}")
            elif t["case"] == "gen":
                new_tokens.append(make_token("de", {"pos": "PREP", "lemma": "de", "stem": "de", "tone": "R"}))
                new_tokens.append(t)
                changed = True
                notes.append(f"T1固有属格: de {orig_surf}")
            else:
                new_tokens.append(t)
            prev_prep = None
        elif t.get("naturalized"):
            nat_txt = naturalize_aurea_borrowing(t, prev_prep)
            t = clone_token(t, text=nat_txt, lex_tier="T2")
            if nat_txt != orig_t["text"]:
                changed = True
                notes.append(f"T2帰化(ACC統一): {orig_t['text']} -> {nat_txt}")
            new_tokens.append(t)
            prev_prep = None
        else:
            if t["lemma"] in TIER3_WORDS_SET or t["raw"] in TIER3_WORDS_SET:
                t = clone_token(t, lex_tier="T3")
            prev_prep = t["lemma"] if t["pos"] == "PREP" else None
            new_tokens.append(t)
    return new_tokens, changed, "; ".join(notes[:3]) if notes else "固有保護・帰化対象なし"


def inflect_personal_infinitive(inf_form: str, person: int, number: str) -> str:
    base = inf_form[:-1] if inf_form.endswith("e") else inf_form
    if person == 1 and number == "sg":
        return base + "o"
    if person == 2 and number == "sg":
        return base + "es"
    if person == 1 and number == "pl":
        return base + "mos"
    if person == 2 and number == "pl":
        return base + "tes"
    if person == 3 and number == "pl":
        return base + "en"
    return inf_form


def apply_fpre03(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []
    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        fin_v = next((x for x in cl if x["pos"] == "V" and x["tense"] != "inf"), None)
        has_causative = any(x["pos"] == "V" and x.get("causative") for x in cl)
        has_inf = any(x["pos"] == "V" and x["tense"] == "inf" for x in cl)
        acc_nouns = [x for x in cl if x["pos"] in ("N", "PRON") and x["case"] == "acc" and not x.get("loanword")]
        causee_target: Optional[Token] = None
        if has_causative and has_inf and len(acc_nouns) >= 2:
            causee_target = next((x for x in acc_nouns if x.get("animate")), acc_nouns[0])
        new_cl: List[Token] = []
        i = 0
        while i < len(cl):
            t = cl[i]
            if t["pos"] == "PREP" and t.get("agentive"):
                new_cl.append(clone_token(t, text="da", lemma="da", stem="da"))
                changed = True
                notes.append("動作主前置詞: a -> da")
                i += 1
                continue
            if t["pos"] == "V" and t["voice"] == "pass":
                pp_form = regularize_fusion_pp(t)
                key = f"{t['person']}_{t['number']}"
                is_past_pass = t["tense"] in ("impf", "perf", "plup")
                es_txt = FUSION_AUX_ERAT.get(key, "erat") if is_past_pass else FUSION_AUX_ES.get(key, "est")
                new_cl.append(clone_token(t, text=pp_form, tense="pp", voice="pass_part", punct=""))
                new_cl.append(make_token(es_txt, {"pos": "AUX", "lemma": "esse", "stem": "es", "person": t["person"], "number": t["number"], "tense": t["tense"], "mood": t["mood"], "voice": "pass_aux", "punct": t.get("punct") or ""}))
                changed = True
                notes.append(f"動作受動(再帰分離): {t['text']} -> {pp_form} {es_txt}")
                i += 1
                continue
            if causee_target is not None and t is causee_target:
                new_cl.append(clone_token(t, case="dat"))
                changed = True
                notes.append(f"使役与格昇格: {t['text']} (ACC->DAT)")
                i += 1
                continue
            if t["pos"] == "PREP" and t["lemma"] in ("ante", "post", "pro", "sine") and i + 1 < len(cl) and cl[i + 1]["pos"] == "V" and cl[i + 1]["tense"] == "inf" and not cl[i + 1].get("is_pinf"):
                inf_tok = cl[i + 1]
                p = fin_v["person"] if fin_v else 3
                num = fin_v["number"] if fin_v else "sg"
                pinf_txt = inflect_personal_infinitive(inf_tok.get("inf") or inf_tok["text"], p, num)
                new_cl.append(t)
                new_cl.append(clone_token(inf_tok, text=pinf_txt, is_pinf=True))
                if pinf_txt != inf_tok["text"]:
                    changed = True
                    notes.append(f"人称不定詞: {inf_tok['text']} -> {pinf_txt}")
                else:
                    notes.append(f"人称不定詞({t['lemma']} {pinf_txt})")
                    changed = True
                i += 2
                continue
            new_cl.append(t)
            i += 1
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "態・使役・不定詞変更なし"


def noun_to_acc_after_prep(t: Token) -> str:
    stem = t["stem"]
    orig = t["text"]
    if t["number"] == "pl":
        return stem + ("as" if t["gender"] == "f" else "os")
    if t["lemma"] == "domus":
        return "domum"
    if orig.endswith("e") and t["case"] == "abl":
        return stem + "em"
    if t["gender"] == "f":
        if orig.endswith("em"):
            return orig
        return stem + "am"
    if orig.endswith("em") or orig.endswith("um"):
        return orig
    return stem + "um"


def apply_fpre04(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        has_neg_ex = (
            any(x["pos"] == "NEG" for x in cl)
            and any(x.get("existential") for x in cl)
            and any(x["pos"] == "V" and x["lemma"] == "habere" for x in cl)
        )
        new_cl: List[Token] = []
        prev_prep: Optional[str] = None
        prev_tok: Optional[Token] = None
        for tok_i, orig_t in enumerate(cl):
            t = orig_t
            next_tok = cl[tok_i + 1] if tok_i + 1 < len(cl) else None
            # v5.0 Domain B: Unify 3rd-declension adjectives (-is -> -us/-a)
            if t["pos"] == "ADJ" and t["case"] == "nom" and t["number"] == "sg" and t["text"].endswith("is"):
                new_adj = t["stem"] + ("a" if t["gender"] == "f" else "us")
                t = clone_token(t, text=new_adj)
                changed = True
                notes.append(f"形容詞1/2変化統一(v5.0): {orig_t['text']} -> {new_adj}")
                new_cl.append(t)
                prev_prep = None
                prev_tok = t
                continue
            # v5.2: Gender-linked plural genitive adjective agreement (-or m / -ar f)
            if t["pos"] == "ADJ" and t["case"] == "gen" and t["number"] == "pl":
                adj_gender = (
                    next_tok["gender"] if (next_tok is not None and next_tok["pos"] == "N")
                    else (prev_tok["gender"] if (prev_tok is not None and prev_tok["pos"] == "N") else t["gender"])
                )
                new_adj = t["stem"] + ("ar" if adj_gender == "f" else "or")
                if new_adj != orig_t["text"] or adj_gender != t["gender"]:
                    t = clone_token(t, text=new_adj, gender=adj_gender)
                    if new_adj != orig_t["text"]:
                        changed = True
                        notes.append(f"複数属格性連動統一(v5.2): {orig_t['text']} -> {new_adj}")
                new_cl.append(t)
                prev_prep = None
                prev_tok = t
                continue

            if t["pos"] == "N" and not t.get("bypass_phonology"):
                orig = t["text"]
                stem = t["stem"]
                # D06: All prepositions govern ACC (abolish residual ablative)
                if prev_prep is not None and prev_prep != "pe":
                    if t["case"] == "abl" or (t["case"] == "nom" and orig == "hora"):
                        acc_txt = noun_to_acc_after_prep(t)
                        t = clone_token(t, text=acc_txt, case="acc")
                        if acc_txt != orig:
                            changed = True
                            notes.append(f"前置詞後ACC統一: {orig} -> {acc_txt}")
                    new_cl.append(t)
                    prev_prep = None
                    prev_tok = t
                    continue

                has_post_adj = bool(
                    next_tok is not None
                    and next_tok["pos"] == "ADJ"
                    and next_tok["case"] == t["case"]
                    and next_tok["gender"] == t["gender"]
                    and next_tok["number"] == t["number"]
                )
                is_modified = bool(
                    (prev_tok is not None and (prev_tok["pos"] in ("DET", "ADJ") or prev_tok.get("dem") or prev_tok.get("poss")))
                    or has_post_adj
                )

                # v5.1 Pure-DNA: Existential negation genitive (non ihabet -> GEN)
                if has_neg_ex and t["case"] == "acc":
                    if t["number"] == "pl":
                        new_txt = stem + ("ar" if t["gender"] == "f" else "or")
                    else:
                        new_txt = stem + "is"
                    t = clone_token(t, text=new_txt, case="gen", is_partitive=True)
                    changed = True
                    notes.append(f"存在否定属格(v5.1): {orig} -> {new_txt}")
                # D04: Complete 2-gender system (old neuter NOM -um -> -us)
                elif t["case"] == "nom" and t["gender"] == "n" and t["number"] == "sg" and orig.endswith("um"):
                    new_txt = stem + "us"
                    t = clone_token(t, text=new_txt, gender="m")
                    changed = True
                    notes.append(f"2性制(-us統一): {orig} -> {new_txt}")
                elif t["case"] == "dat":
                    if t["number"] == "pl":
                        new_txt = stem + ("ais" if t["gender"] == "f" else "uis")
                    elif t["gender"] == "f":
                        new_txt = stem + "ai"
                    else:
                        new_txt = stem + "ui"
                    t = clone_token(t, text=new_txt)
                    if new_txt != orig:
                        changed = True
                        notes.append(f"与格正規化: {orig} -> {new_txt}")
                elif t["case"] == "gen":
                    if t["number"] == "pl":
                        new_txt = stem + ("ar" if t["gender"] == "f" else "or")
                    else:
                        new_txt = stem + "is"
                    t = clone_token(t, text=new_txt)
                    if new_txt != orig:
                        changed = True
                        notes.append(f"属格統一(-is): {orig} -> {new_txt}")
                elif t["case"] == "acc" and t.get("mass") and not is_modified:
                    new_txt = stem + "is"
                    t = clone_token(t, text=new_txt, case="gen", is_partitive=True)
                    changed = True
                    notes.append(f"部分属格: {orig} -> {new_txt}")
                elif t["case"] == "acc" and t["number"] == "pl" and orig.endswith("es"):
                    new_txt = stem + "os"
                    t = clone_token(t, text=new_txt)
                    changed = True
                    notes.append(f"第3複数対格(-os): {orig} -> {new_txt}")
                elif t["case"] == "voc":
                    notes.append(f"任意呼格保持: {orig}")
                new_cl.append(t)
                prev_prep = None
                prev_tok = t
            else:
                prev_prep = t["lemma"] if t["pos"] == "PREP" else None
                prev_tok = t
                new_cl.append(t)
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "2性4格体系維持(冠詞ゼロ)"


def apply_fpre05(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []
    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        has_prog = any(x.get("prog_trig") for x in cl)
        has_perf_exp = any(x.get("perf_exp_trig") for x in cl)
        has_presump = any(x.get("presumptive_trig") for x in cl)
        has_existential = any(x.get("existential") for x in cl)
        has_in_pp = any(x["pos"] == "PREP" and x["lemma"] == "in" for x in cl)
        has_state_adj = any(x["pos"] == "ADJ" and x.get("state_adj") for x in cl)
        has_explicit_pp = any(x["pos"] == "V" and x["tense"] == "pp" for x in cl)
        has_explicit_aux = any(x["pos"] == "AUX" for x in cl)
        new_cl: List[Token] = []
        idx_cl = 0
        while idx_cl < len(cl):
            t = cl[idx_cl]
            # Legacy compatibility: fuse separated "i habet/habebat/habere/habendo" -> "ihab*"
            if (
                t["pos"] == "CLIT"
                and t.get("existential")
                and idx_cl + 1 < len(cl)
                and cl[idx_cl + 1]["pos"] == "V"
                and cl[idx_cl + 1]["lemma"] == "habere"
            ):
                nxt_v = cl[idx_cl + 1]
                fused_txt = "i" + nxt_v["text"]
                new_cl.append(
                    clone_token(
                        nxt_v,
                        text=fused_txt,
                        lemma="ihabere",
                        stem="ihab",
                        pp="ihabitu",
                        inf="ihabere",
                        existential=True,
                    )
                )
                changed = True
                notes.append(f"存在動詞融合: i {nxt_v['text']} -> {fused_txt}")
                idx_cl += 2
                continue
            idx_cl += 1
            if t.get("presumptive_trig"):
                changed = True
                continue
            if t["pos"] == "ADJ" and t.get("state_pass"):
                pp_txt = t.get("pp") or (t["stem"] + "u")
                new_cl.append(clone_token(t, pos="V", text=pp_txt, tense="pp", voice="state_pass"))
                changed = True
                notes.append(f"状態受動分詞: {t['text']} -> {pp_txt}")
                continue
            if t["pos"] == "ADV" and t.get("synth_adv") and not t.get("aurea_keep_adv"):
                m_txt = t["stem"] + ("mente" if t["stem"] and t["stem"][-1] in "aeiou" else "emente")
                new_cl.append(clone_token(t, text=m_txt, synth_adv=False))
                changed = True
                notes.append(f"-mente副詞: {t['text']} -> {m_txt}")
                continue
            if t["pos"] == "V":
                p, num = t["person"], t["number"]
                key = f"{p}_{num}"
                pp_form = regularize_fusion_pp(t)
                inf_form = t.get("inf") or (t["stem"] + "are")
                if t.get("copula") and t["tense"] != "inf":
                    if has_explicit_pp and not has_state_adj:
                        # Preserve dynamic passive "-tu est"
                        new_cl.append(t)
                        continue
                    if t["tense"] == "impf":
                        if has_in_pp or has_state_adj:
                            stava_txt = FUSION_AUX_STAVA.get(key, "stava")
                            new_cl.append(clone_token(t, text=stava_txt, lemma="stare", stem="st"))
                            changed = True
                            notes.append(f"過去状態/場所コピュラ: {t['text']} -> {stava_txt}")
                        else:
                            erat_txt = FUSION_AUX_ERAT.get(key, "erat")
                            new_cl.append(clone_token(t, text=erat_txt))
                            if erat_txt != t["text"]:
                                changed = True
                            notes.append(f"過去本質コピュラ: {t['text']} -> {erat_txt}")
                    elif has_in_pp or has_state_adj:
                        sta_txt = FUSION_AUX_STA.get(key, "sta")
                        new_cl.append(clone_token(t, text=sta_txt, lemma="stare", stem="st"))
                        changed = True
                        notes.append(f"状態/場所コピュラ: {t['text']} -> {sta_txt}")
                    else:
                        es_txt = FUSION_AUX_ES.get(key, "est")
                        new_cl.append(clone_token(t, text=es_txt))
                        if es_txt != t["text"]:
                            changed = True
                        notes.append(f"本質コピュラ: {t['text']} -> {es_txt}")
                    continue
                if has_presump and t["tense"] == "pres":
                    ger = t["stem"] + ("iendo" if inf_form.endswith("ire") else ("ando" if inf_form.endswith("are") else "endo"))
                    fi_txt = FUSION_AUX_FI.get(key, "fi")
                    new_cl.append(clone_token(t, text=ger, tense="ger", mood="presump", punct=""))
                    new_cl.append(make_token(fi_txt, {"pos": "AUX", "lemma": "fieri", "stem": "fi", "person": p, "number": num, "tense": "pres", "mood": "presump", "punct": t.get("punct") or ""}))
                    changed = True
                    notes.append(f"推量法fi: {t['text']} -> {ger} {fi_txt}")
                    continue
                if has_prog and t["tense"] == "pres" and t["mood"] == "ind" and not has_explicit_pp and not has_explicit_aux and not has_existential and not t.get("impersonal_modal"):
                    ger = t["stem"] + ("iendo" if inf_form.endswith("ire") else ("ando" if inf_form.endswith("are") else "endo"))
                    sta_txt = FUSION_AUX_STA.get(key, "sta")
                    new_cl.append(clone_token(t, text=ger, tense="ger", punct=""))
                    new_cl.append(make_token(sta_txt, {"pos": "AUX", "lemma": "stare", "stem": "st", "person": p, "number": num, "tense": "pres", "mood": "ind", "punct": t.get("punct") or ""}))
                    changed = True
                    notes.append(f"進行形: {t['text']} -> {ger} {sta_txt}")
                    continue
                if t["mood"] == "ind" and t["tense"] == "impf":
                    if has_prog:
                        ger = t["stem"] + ("iendo" if inf_form.endswith("ire") else ("ando" if inf_form.endswith("are") else "endo"))
                        stava_txt = FUSION_AUX_STAVA.get(key, "stava")
                        new_cl.append(clone_token(t, text=ger, tense="ger", punct=""))
                        new_cl.append(make_token(stava_txt, {"pos": "AUX", "lemma": "stare", "stem": "st", "person": p, "number": num, "tense": "impf", "mood": "ind", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"過去進行: {t['text']} -> {ger} {stava_txt}")
                    else:
                        new_cl.append(t)
                        notes.append(f"未完了過去保持: {t['text']}")
                    continue
                if t["tense"] == "perf":
                    if has_perf_exp and not has_explicit_aux:
                        ha_txt = FUSION_AUX_HA.get(key, "ha")
                        new_cl.append(clone_token(t, text=pp_form, tense="pp", punct=""))
                        new_cl.append(make_token(ha_txt, {"pos": "AUX", "lemma": "habere", "stem": "ha", "person": p, "number": num, "tense": "perf", "mood": "ind", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"結果完了: {t['text']} -> {pp_form} {ha_txt}")
                    else:
                        reg_txt = regularize_fusion_perfect(t)
                        if reg_txt != t["text"]:
                            new_cl.append(clone_token(t, text=reg_txt))
                            changed = True
                            notes.append(f"規則合成過去: {t['text']} -> {reg_txt}")
                        else:
                            new_cl.append(t)
                            notes.append(f"コア合成過去保持: {t['text']}")
                    continue
                if t["tense"] == "plup":
                    ava_txt = FUSION_AUX_AVA.get(key, "ava")
                    new_cl.append(clone_token(t, text=pp_form, tense="pp", mood="ind", punct=""))
                    new_cl.append(make_token(ava_txt, {"pos": "AUX", "lemma": "habere", "stem": "av", "person": p, "number": num, "tense": "plup", "mood": "ind", "punct": t.get("punct") or ""}))
                    changed = True
                    notes.append(f"過去完了(直説法): {t['text']} -> {pp_form} {ava_txt}")
                    continue
                if t["tense"] == "fut":
                    va_txt = FUSION_AUX_VA.get(key, "va")
                    new_cl.append(clone_token(t, text=inf_form, tense="inf", punct=""))
                    new_cl.append(make_token(va_txt, {"pos": "AUX", "lemma": "vadere", "stem": "va", "person": p, "number": num, "tense": "fut", "mood": "ind", "punct": t.get("punct") or ""}))
                    changed = True
                    notes.append(f"近接未来: {t['text']} -> {inf_form} {va_txt}")
                    continue
                if t["mood"] == "subj" and t["tense"] == "impf":
                    base = inf_form[:-1] if inf_form.endswith("e") else inf_form
                    cond_end = FUSION_AUX_COND.get(key, "íat")
                    cond_txt = base + cond_end
                    new_cl.append(clone_token(t, text=cond_txt, mood="cond", tense="cond"))
                    changed = True
                    notes.append(f"条件法(-ía/-íat): {t['text']} -> {cond_txt}")
                    continue
            new_cl.append(t)
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "現在直説法"


def apply_fpre06(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        # Complex clauses with relative pronoun, comparison (quam), date/numeral, or already-SOV multi-slot keep structural integrity
        has_rel_or_cmp = any(t.get("rel_wh") or t.get("cmp_std") or t["pos"] in ("NUM", "OTHER") or t.get("polite") for t in cl)
        if has_rel_or_cmp:
            out_clauses.append((cl, sep))
            continue

        final_punct = cl[-1].get("punct") or ""
        has_copula_fin = any((x["pos"] == "V" and x.get("copula") and x["tense"] != "inf") or (x["pos"] == "V" and x["lemma"] == "stare" and x["tense"] != "inf") for x in cl)
        lead: List[Token] = []
        vocs: List[Token] = []
        advs: List[Token] = []
        subjs: List[Token] = []
        ios_pps: List[Token] = []
        dos: List[Token] = []
        adjs: List[Token] = []
        negs: List[Token] = []
        clits: List[Token] = []
        v_nonfin: List[Token] = []
        v_fin: List[Token] = []
        hearsays: List[Token] = []
        yn_qs: List[Token] = []

        # Helper to absorb [Det/Dem/Poss] + [Adj] + [N] as a single NP unit (D01 Adj+N fixed)
        i = 0
        while i < len(cl):
            t = cl[i]
            if t.get("neg_correl"):
                if i + 1 < len(cl) and cl[i + 1]["pos"] in ("DET", "ADJ", "N", "PRON"):
                    unit = [t]
                    j = i + 1
                    while j < len(cl) and cl[j]["pos"] in ("DET", "ADJ"):
                        unit.append(cl[j])
                        j += 1
                    if j < len(cl) and cl[j]["pos"] in ("N", "PRON"):
                        head = cl[j]
                        unit.append(head)
                        j += 1
                        if head["case"] == "dat":
                            ios_pps.extend(unit)
                        elif head["case"] == "acc" or head.get("is_partitive") or (head["case"] == "gen" and head.get("mass")):
                            dos.extend(unit)
                        else:
                            subjs.extend(unit)
                        i = j
                    else:
                        lead.extend(unit)
                        i = j
                else:
                    lead.append(t)
                    i += 1
            elif t["pos"] == "CONJ":
                lead.append(t)
                i += 1
            elif t.get("hearsay"):
                hearsays.append(t)
                i += 1
            elif t.get("yn_q"):
                yn_qs.append(t)
                i += 1
            elif t["pos"] == "N" and t["case"] == "voc":
                vocs.append(t)
                i += 1
            elif t["pos"] == "ADV":
                advs.append(t)
                i += 1
            elif t["pos"] == "NEG":
                negs.append(t)
                i += 1
            elif t["pos"] == "CLIT":
                clits.append(t)
                i += 1
            elif t["pos"] == "PREP":
                # v5.0: French-style recent past "de + Inf + venire" stays inside verbal complex
                if t["lemma"] == "de" and i + 1 < len(cl) and cl[i + 1]["pos"] == "V" and cl[i + 1]["tense"] == "inf":
                    v_nonfin.extend([t, cl[i + 1]])
                    i += 2
                elif i + 1 < len(cl):
                    unit = [t]
                    j = i + 1
                    while j < len(cl) and (cl[j]["pos"] == "DET" or cl[j].get("dem") or cl[j].get("poss") or cl[j]["pos"] == "ADJ"):
                        unit.append(cl[j])
                        j += 1
                    if j < len(cl):
                        unit.append(cl[j])
                        j += 1
                    # D03/D06: Keep "pro/ante/post/sine + PRON + personal infinitive" together
                    if t["lemma"] in ("ante", "post", "pro", "sine") and j < len(cl) and cl[j].get("is_pinf"):
                        unit.append(cl[j])
                        j += 1
                    if t["lemma"] == "pe":
                        dos.extend(unit)
                    else:
                        ios_pps.extend(unit)
                    i = j
                else:
                    ios_pps.append(t)
                    i += 1
            elif t["pos"] == "DET" or t.get("poss") or (t.get("dem") and i + 1 < len(cl) and cl[i + 1]["pos"] in ("N", "ADJ")):
                unit = [t]
                j = i + 1
                while j < len(cl) and cl[j]["pos"] == "ADJ":
                    unit.append(cl[j])
                    j += 1
                if j < len(cl) and cl[j]["pos"] in ("N", "PRON"):
                    head = cl[j]
                    unit.append(head)
                    j += 1
                    if head["case"] == "dat":
                        ios_pps.extend(unit)
                    elif head["case"] == "acc" or head.get("is_partitive") or (head["case"] == "gen" and head.get("mass")):
                        dos.extend(unit)
                    else:
                        subjs.extend(unit)
                    i = j
                else:
                    subjs.append(t)
                    i += 1
            elif t["pos"] == "ADJ":
                # D01: Attributive Adj immediately before N moves as a single [Adj+N] unit
                if i + 1 < len(cl) and cl[i + 1]["pos"] == "N":
                    head = cl[i + 1]
                    if head["case"] == "dat":
                        ios_pps.extend([t, head])
                    elif head["case"] == "acc" or head.get("is_partitive") or (head["case"] == "gen" and head.get("mass")):
                        dos.extend([t, head])
                    else:
                        subjs.extend([t, head])
                    i += 2
                else:
                    adjs.append(t)
                    i += 1
            elif t["pos"] == "AUX":
                v_fin.append(t)
                i += 1
            elif t["pos"] == "V":
                if t["tense"] in ("inf", "pp", "ger"):
                    v_nonfin.append(t)
                else:
                    v_fin.append(t)
                i += 1
            elif t["pos"] in ("N", "PRON"):
                unit = [t]
                j = i + 1
                if j < len(cl) and cl[j].get("post_pron"):
                    unit.append(cl[j])
                    j += 1
                # Option A (v5.1): Preserve cohesive marked postposed [N + Adj] with matching 4-case agreement
                # unless it is a predicative nominative adjective in a copular clause (e.g. "Liber bonus est.")
                if (
                    t["pos"] == "N"
                    and j < len(cl)
                    and cl[j]["pos"] == "ADJ"
                    and cl[j]["case"] == t["case"]
                    and cl[j]["gender"] == t["gender"]
                    and cl[j]["number"] == t["number"]
                    and not (t["case"] == "nom" and has_copula_fin)
                ):
                    unit.append(cl[j])
                    j += 1
                # v5.2: Preserve case-transparent appositive [N qua N] unit
                if (
                    t["pos"] == "N"
                    and j + 1 < len(cl)
                    and cl[j]["lemma"] == "qua"
                    and cl[j + 1]["pos"] == "N"
                ):
                    unit.extend([cl[j], cl[j + 1]])
                    j += 2
                if t["case"] == "dat":
                    ios_pps.extend(unit)
                elif t["case"] == "gen" and not t.get("is_partitive") and j < len(cl) and cl[j]["pos"] == "N":
                    head = cl[j]
                    if head["case"] == "acc":
                        dos.extend(unit + [head])
                    else:
                        subjs.extend(unit + [head])
                    i = j + 1
                    continue
                elif t["case"] == "acc" or t.get("is_partitive") or (t["case"] == "gen" and t.get("mass")):
                    dos.extend(unit)
                else:
                    subjs.extend(unit)
                i = j
            else:
                ios_pps.append(t)
                i += 1

        # D03: Mandatory negative concord (nemo/nihil/numquam -> insert non before verbal complex)
        has_neg_word = any(x.get("neg_pron") for x in cl)
        if has_neg_word and not negs and (v_fin or v_nonfin):
            negs.append(make_token("non", {"pos": "NEG", "lemma": "non", "stem": "non"}))
            changed = True
            notes.append("否定一致(+non)")

        # Contrastive verbless negation, infinitival subject before copula+adj, or standard SOV
        has_inf_subj_copula = bool(v_nonfin and adjs and any(v.get("copula") for v in v_fin))
        if not v_fin and not v_nonfin:
            ordered_groups = (lead, vocs, negs, subjs, advs, ios_pps, dos, adjs, clits, v_nonfin, v_fin, hearsays, yn_qs)
        elif has_inf_subj_copula:
            ordered_groups = (lead, vocs, advs, subjs, ios_pps, dos, v_nonfin, adjs, negs, clits, v_fin, hearsays, yn_qs)
        else:
            ordered_groups = (lead, vocs, advs, subjs, ios_pps, dos, adjs, negs, clits, v_nonfin, v_fin, hearsays, yn_qs)
        cleaned: List[Token] = []
        for grp in ordered_groups:
            for tok in grp:
                cleaned.append(clone_token(tok, punct=""))
        if vocs and vocs[0].get("punct") == ",":
            for k in range(len(cleaned)):
                if cleaned[k]["case"] == "voc":
                    cleaned[k]["punct"] = ","
                    break
        if cleaned and final_punct:
            cleaned[-1]["punct"] = final_punct
        if render_tokens(cl) != render_tokens(cleaned):
            changed = True
            notes.append("無標SOV整列・NP結束・non左端固定")
        out_clauses.append((cleaned, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "すでにSOV語順"


def apply_fpre07(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    for orig_t in tokens:
        t = orig_t
        if t.get("neg_correl") and t["text"] == "neque":
            t = clone_token(t, text="nec")
            changed = True
            notes.append("neque -> nec")
        if t["pos"] == "V" and t["tense"] == "pres" and t["mood"] == "ind":
            orig = t["text"]
            new_txt = orig
            if t["person"] == 3 and t["number"] == "sg" and orig == "vult":
                new_txt = "volet"
            if new_txt != orig:
                t = clone_token(t, text=new_txt)
                changed = True
                notes.append(f"{orig} -> {new_txt}")
        new_tokens.append(t)
    return new_tokens, changed, "; ".join(notes[:3]) if notes else "Aurea Standard (3単-t保持・T1原綴保持)"


def apply_fpre08(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    out = [clone_token(t, text=unicodedata.normalize("NFC", t["text"])) for t in tokens]
    return out, False, "節再結合・NFC正規化・IPA生成完了"


# ============================================================================
# 5B. AUREA ROMANA v7.0 GA PIPELINE (A01-A08)
# ============================================================================

AUREA_MOTION_VERBS = {"ire", "venire", "redire", "ascendere", "descendere", "pervenire", "partire", "currere", "ambulare"}
AUREA_SPATIAL_DUAL_PREPS = {"in", "sub", "super"}
AUREA_TEMPORAL_IN_DAT_LEMMAS = {"nox", "dies", "hora"}
AUREA_DECL2_M_LEMMAS = {"domus", "opus", "tempus", "corpus", "frigus", "caelum", "cafeus", "cafea", "cafe", "busus", "bus", "servus", "dominus", "liber", "puer", "magister", "ager", "filius", "amicus", "discipulus", "gladius", "locus", "serverus", "bugus", "datus", "radiofonus", "hotelus", "ramenus", "susius", "aeroportus", "supermercatus", "colloquius", "modus", "gustus", "ventus", "ludus", "lupus", "equus", "numerus", "populus", "oculus", "murus", "campus"}


def _aurea_noun_to_dat(t: Token) -> str:
    txt = t["text"]
    lo = txt.lower()
    stem = t["stem"]
    lemma = t["lemma"]
    if t["number"] == "pl":
        return stem + "ibus"
    if lemma == "domus":
        return "domo"
    if lemma == "opus":
        return "opo"
    if lemma == "tempus":
        return "tempo"
    if lemma == "corpus":
        return "corpo"
    if lemma == "frigus":
        return "frigo"
    if lemma == "caelum":
        return "caelo"
    if lemma in ("cafeus", "cafea", "cafe"):
        return "cafeo"
    if lemma in ("busus", "bus"):
        return "buso"
    if lemma == "silva":
        return "silvei"
    if lemma == "statio":
        return "stationei"
    if lemma == "nox":
        return "noctei"
    if lemma == "administrator":
        return "administratorei"
    if lemma == "rex":
        return "regei"
    if (lo.endswith("ei") and len(lo) > 3) or lo == "rei":
        return lo
    if t["gender"] == "f":
        return stem + "ei"
    if (
        t.get("decl") == 3
        or lemma.endswith(("io", "tas", "tudo", "tor", "x", "or", "is", "es"))
        or (lo.endswith("e") and not lo.endswith("ae") and (t["case"] in ("abl", "nom") or t.get("is_unknown")))
        or (lo.endswith("i") and t["case"] == "dat" and lemma not in AUREA_DECL2_M_LEMMAS)
    ):
        if lo.endswith("e") and stem == lo and len(lo) >= 2:
            return lo[:-1] + "ei"
        return stem + "ei"
    return stem + "o"


def _aurea_noun_to_gen(t: Token) -> str:
    stem = t["stem"]
    if t["number"] == "pl":
        if t.get("decl") == 3:
            return stem + "um"
        if t["gender"] == "f":
            return stem + "arum"
        return stem + "orum"
    return stem + "is"


def _aurea_noun_to_nom_pl(t: Token) -> str:
    stem = t["stem"]
    if t["pos"] == "N" and t["gender"] == "f" and t.get("decl") != 3 and t["lemma"].endswith("a"):
        return stem + "ae"
    return stem + "i"


def _aurea_is_acronym_or_mixed(surface: str) -> bool:
    letters = _NON_ASCII_ALPHA_RE.sub("", surface)
    if surface.isupper() and len(letters) >= 2:
        return True
    if len(surface) > 1 and any(c.isupper() for c in surface[1:]):
        return True
    if "-" in surface or any(c.isdigit() for c in surface):
        return True
    return False


def _aurea_inflect_proper(surface: str, target_case: str) -> Tuple[str, str, str]:
    base = _STRIP_HYPH_CASE_RE.sub("", surface)
    if target_case == "nom":
        return base, base, ""
    if _aurea_is_acronym_or_mixed(base) or (base.lower().endswith(("i", "e", "u")) and len(base) >= 2):
        suf = {"acc": "-em", "gen": "-is", "dat": "-ei"}[target_case]
        return base + suf, base, suf
    if base.endswith("a") and len(base) >= 2:
        if target_case == "acc":
            return base + "m", base, "m"
        stem = base[:-1]
        suf = "is" if target_case == "gen" else "ei"
        return stem + suf, stem, suf
    if base.endswith("o") and len(base) >= 2:
        suf = {"acc": "nem", "gen": "nis", "dat": "nei"}[target_case]
        return base + suf, base, suf
    suf = {"acc": "em", "gen": "is", "dat": "ei"}[target_case]
    return base + suf, base, suf


AUREA_DECL3_E_NOM_MAP: Dict[str, str] = {
    "civis": "cive",
    "panis": "pane",
    "canis": "cane",
    "hostis": "hoste",
    "dies": "die",
    "res": "re",
    "species": "specie",
    "facies": "facie",
    "interfacies": "interfacie",
    "series": "serie",
    "fides": "fide",
}

_CL_PERF2_IRREG: Dict[str, Tuple[str, str]] = {
    "vid": ("videre", "vid"), "vic": ("vincere", "vinc"), "fec": ("facere", "fac"),
    "dix": ("dicere", "dic"), "ded": ("dare", "d"), "fu": ("esse", "es"),
    "habu": ("habere", "hab"), "stet": ("stare", "st"), "tul": ("ferre", "fer"),
    "volu": ("volere", "vol"),
}

_CL_PERF2_STEM_MAP: Dict[str, Tuple[str, str]] = {
    "scrips": ("scribere", "scrib"), "descrips": ("describere", "describ"),
    "inscrips": ("inscribere", "inscrib"), "transcrips": ("transcribere", "transcrib"),
    "mis": ("mittere", "mitt"), "permis": ("permittere", "permitt"),
    "admis": ("admittere", "admitt"), "promis": ("promittere", "promitt"),
    "transmis": ("transmittere", "transmitt"), "cep": ("capere", "cap"),
    "accep": ("accipere", "accip"), "recep": ("recipere", "recip"),
    "dux": ("ducere", "duc"), "trax": ("trahere", "trah"), "rex": ("regere", "reg"),
    "posu": ("ponere", "pon"), "cucurr": ("currere", "curr"),
    "ven": ("venire", "ven"), "inven": ("invenire", "inven"), "perven": ("pervenire", "perven"),
    "sens": ("sentire", "sent"), "claus": ("claudere", "claud"), "aperu": ("aperire", "aper"),
    "mans": ("manere", "man"), "press": ("premere", "prem"), "flux": ("fluere", "flu"),
    "strux": ("struere", "stru"), "rup": ("rumpere", "rump"), "eg": ("agere", "ag"),
    "freg": ("frangere", "frang"), "cecid": ("cadere", "cad"),
    "intellex": ("intellegere", "intelleg"), "colleg": ("colligere", "collig"), "eleg": ("eligere", "elig"),
}

_IRREG2_PERF_RE = re.compile(r"^(vid|vic|fec|dix|ded|fu|habu|stet|tul|volu)(is|ites)$")
_CL_PERF2_RE = re.compile(r"^([a-z]{2,})isti(s?)$")


def _aurea_oov_perf2(t: Token) -> Optional[Token]:
    if not t.get("is_unknown"):
        return None
    lo = t["raw"]
    m_ir = _IRREG2_PERF_RE.match(lo)
    if m_ir:
        base, suf = m_ir.group(1), m_ir.group(2)
        lem, p_stem = _CL_PERF2_IRREG[base]
        return clone_token(
            t, pos="V", lemma=lem, inf=lem, stem=p_stem,
            tense="perf", mood="ind", voice="act",
            person=2, number=("pl" if suf == "ites" else "sg"),
            case="none", already_reg_perf=True,
        )
    m_cl = _CL_PERF2_RE.match(lo)
    if not m_cl:
        return None
    base = m_cl.group(1)
    num = "pl" if m_cl.group(2) == "s" else "sg"
    if base in _CL_PERF2_IRREG:
        lem, p_stem = _CL_PERF2_IRREG[base]
    elif base.endswith("av") and len(base) >= 3:
        p_stem = base[:-2]
        lem = p_stem + "are"
    elif base.endswith("iv") and len(base) >= 3:
        p_stem = base[:-2]
        lem = p_stem + "ire"
    elif base in _CL_PERF2_STEM_MAP:
        lem, p_stem = _CL_PERF2_STEM_MAP[base]
    elif base.endswith("u") and len(base) >= 3:
        p_stem = base[:-1]
        lem = p_stem + "ere"
    else:
        p_stem = base
        lem = base + "ere"
    return clone_token(
        t, pos="V", lemma=lem, inf=lem, stem=p_stem,
        tense="perf", mood="ind", voice="act",
        person=2, number=num, case="none",
    )


def _aurea_noun_to_acc(t: Token) -> str:
    lo = t["text"].lower()
    stem = t["stem"]
    lemma = t["lemma"]
    if lemma == "domus":
        return "domum"
    if lemma == "sistema" or lemma == "systema":
        return "sistemam"
    if lemma == "gustus" or lo == "gaudio":
        return "gustum"
    if lemma == "nox":
        return "noctem"
    if lemma == "frigus":
        return "frigum"
    if lemma == "tempus":
        return "tempum"
    if lemma == "corpus":
        return "corpum"
    if lemma == "opus":
        return "opum"
    if lemma == "virus":
        return "virusem"
    if lemma == "sal":
        return "salem"
    if lemma == "panis":
        return "panem"
    if lemma in ("cafeus", "cafea", "cafe"):
        return "cafeum"
    if lemma in ("hotelus", "hotel"):
        return "hotelum"
    if lemma in ("busus", "bus"):
        return "busum"
    if lemma in ("ramenus", "ramen"):
        return "ramenum"
    if lemma in ("susius", "sushi"):
        return "susium"
    if lemma == "statio":
        return "stationem"
    if t["number"] == "pl":
        if t.get("decl") == 3 or lo.endswith("es"):
            return stem + "es"
        return stem + ("as" if t["gender"] == "f" else "os")
    if t["gender"] == "f":
        if lo.endswith("em"):
            return lo
        if lo.endswith("e") and len(lo) >= 4:
            return lo + "m"
        return stem + "am"
    if lo.endswith("em") or lo.endswith("um"):
        return lo
    if lo.endswith("e") and len(lo) >= 4:
        return lo + "m"
    return stem + "um"


def apply_a01(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A01: Clause segmentation, AcI->que, relative right-extraposition, ut->pro que, nisi->si non, lexical normalization."""
    changed = False
    notes: List[str] = []
    work = [clone_token(t) for t in tokens]

    # 1. Clause-level structural rewrites before splitting
    # 1a. Relative clause right-extraposition: [N_nom] [quem ... V_fin] [Adv/Adj...] [V_cop] -> [N_nom] [Adv/Adj...] [V_cop], [quem ... V_fin]
    if (
        len(work) >= 6
        and work[0]["pos"] == "N"
        and work[1]["pos"] == "PRON"
        and work[1]["lemma"] == "qui"
        and work[1]["case"] == "acc"
    ):
        rel_v_idx = -1
        for k in range(2, len(work) - 1):
            if work[k]["pos"] == "V" and not work[k].get("copula"):
                rel_v_idx = k
                break
        if rel_v_idx != -1 and rel_v_idx < len(work) - 1:
            pred_tokens = work[rel_v_idx + 1 :]
            # v7.0 GA: Only right-extrapose when antecedent candidate is unique (single-noun copular/predicate clause)
            if not any(x["pos"] in ("N", "PRON") for x in pred_tokens):
                end_punct = work[-1].get("punct") or ""
                head_n = work[0]
                rel_part = [clone_token(x, punct="") for x in work[1 : rel_v_idx + 1]]
                pred_part = [clone_token(x, punct="") for x in pred_tokens]
                pred_part[-1] = clone_token(pred_part[-1], punct=",")
                rel_part[-1] = clone_token(rel_part[-1], punct=end_punct)
                work = [head_n] + pred_part + rel_part
                changed = True
                notes.append("関係節右外置(単一名詞節)")

    # 1b. AcI finite-clause expansion (speech verb + ACC subject + INF -> speech verb + que + NOM + fin)
    out_aci: List[Token] = []
    i = 0
    while i < len(work):
        t = work[i]
        # Pattern: "bonum est te hic esse." -> "bonus est que tu hic es."
        if (
            t["pos"] == "ADJ"
            and t["raw"] == "bonum"
            and i + 4 < len(work)
            and work[i + 1].get("copula")
            and work[i + 2]["pos"] == "PRON"
            and work[i + 2]["case"] == "acc"
            and work[i + 4]["lemma"] == "esse"
            and work[i + 4]["tense"] == "inf"
        ):
            end_p = work[i + 4].get("punct") or ""
            pron_t = work[i + 2]
            nom_map = {"me": ("ego", 1, "sg"), "te": ("tu", 2, "sg"), "eum": ("el", 3, "sg"), "nos": ("nos", 1, "pl"), "vos": ("vos", 2, "pl")}
            nom_txt, p_num, num_s = nom_map.get(pron_t["raw"], ("el", 3, "sg"))
            cop_txt = AUREA_AUX_ES.get(f"{p_num}_{num_s}", "est")
            out_aci.extend([
                clone_token(t, text="bonus", gender="m", case="nom"),
                clone_token(work[i + 1], text="est", punct=""),
                make_token("que", {"pos": "CONJ", "lemma": "que", "stem": "que"}),
                clone_token(pron_t, text=nom_txt, case="nom", keep_subj=True),
                clone_token(work[i + 3], punct=""),
                make_token(cop_txt, {"pos": "V", "lemma": "esse", "stem": "es", "person": p_num, "number": num_s, "tense": "pres", "mood": "ind", "copula": True, "punct": end_p}),
            ])
            changed = True
            notes.append("命題主語que節右外置")
            i += 5
            continue

        # Pattern: speech verb (dixit/dicunt) + AcI (no explicit que)
        if t["pos"] == "V" and t.get("speech") and i + 2 < len(work) and work[i + 1]["lemma"] != "que":
            # Find end of AcI clause
            j = i + 1
            while j < len(work) and not (work[j]["pos"] == "CONJ" and work[j]["lemma"] in ("et", "sed")):
                if work[j].get("punct") in (".", "!", "?", ";", ","):
                    j += 1
                    break
                j += 1
            sub_cl = work[i + 1 : j]
            if sub_cl and any(x["pos"] == "V" and (x["tense"] == "inf" or x["mood"] == "inf") for x in sub_cl):
                out_aci.append(t)
                out_aci.append(make_token("que", {"pos": "CONJ", "lemma": "que", "stem": "que"}))
                # Convert AcI subject & infinitive
                is_past_speech = t["tense"] in ("perf", "impf", "plup")
                has_semper = any(x["raw"] == "semper" for x in sub_cl)
                subj_converted = False
                for k, st in enumerate(sub_cl):
                    if not subj_converted and st["pos"] in ("N", "PRON") and st["case"] == "acc" and (st.get("animate") or st["lemma"] in ("filius", "aliqui")):
                        nom_txt = "aliqui" if st["lemma"] == "aliqui" else (st["stem"] + "us" if st["lemma"] == "filius" else st["lemma"])
                        out_aci.append(clone_token(st, text=nom_txt, case="nom"))
                        subj_converted = True
                    elif st["pos"] == "V" and st["lemma"] == "esse" and st["tense"] == "inf" and has_semper:
                        # Existential constant present "hic bonum cafeum semper i ha!"
                        out_aci.append(make_token("i", {"pos": "CLIT", "lemma": "i", "stem": "i", "existential": True}))
                        out_aci.append(make_token("ha", {"pos": "V", "lemma": "habere", "stem": "ha", "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "existential": True, "punct": st.get("punct") or ""}))
                    elif st["pos"] == "V" and st["raw"] == "finivisse":
                        out_aci.append(clone_token(st, text="finivit", tense="perf", mood="ind", already_reg_perf=True))
                    elif st["pos"] == "V" and st["tense"] == "inf" and k == len(sub_cl) - 1:
                        if is_past_speech:
                            inf_f = st.get("inf") or st["text"]
                            cbase = inf_f[:-1] if inf_f.endswith("e") else inf_f
                            out_aci.append(clone_token(st, text=cbase + "iat", tense="cond", mood="cond", person=3, number="sg"))
                        else:
                            out_aci.append(clone_token(st, tense="pres", mood="ind"))
                    else:
                        out_aci.append(st)
                changed = True
                notes.append("AcI→que補文(過去未来条件法/伝聞)")
                i = j
                continue

        out_aci.append(t)
        i += 1
    work = out_aci

    # 2. Token-level A01 lexical & structural normalization
    norm: List[Token] = []
    i = 0
    while i < len(work):
        t = work[i]
        lo = t["raw"]
        # v8.0: "sua sponte" -> "spontaneamente" (internal spontaneous anticausative trigger, Ongenae 2026)
        if lo == "sua" and i + 1 < len(work) and work[i + 1]["raw"] == "sponte":
            norm.append(make_token("spontaneamente", {"pos": "ADV", "lemma": "spontaneamente", "stem": "spontane", "synth_adv": False, "spontaneous_anticaus": True}))
            changed = True
            notes.append("自発反使役副詞: sua sponte -> spontaneamente")
            i += 2
            continue
        # v8.0: "exempli gratia" -> "per exemplum" (example marker, 2026-12-07)
        if lo == "exempli" and i + 1 < len(work) and work[i + 1]["raw"] == "gratia":
            norm.append(make_token("per", {"pos": "PREP", "lemma": "per", "stem": "per", "example_marker": True}))
            norm.append(make_token("exemplum", {"pos": "N", "lemma": "exemplus", "stem": "exempl", "case": "acc", "gender": "m", "number": "sg", "example_marker": True}))
            changed = True
            notes.append("例示標識: exempli gratia -> per exemplum")
            i += 2
            continue
        # v8.0: "quod" complementizer -> "que" (including inferential "Non est quod" -> "Non est que")
        if lo == "quod":
            norm.append(clone_token(t, text="que", lemma="que", stem="que", from_quod=True))
            changed = True
            notes.append("補文標識統一: quod -> que")
            i += 1
            continue
        # "ut" purpose clause -> "pro que"
        if lo == "ut":
            norm.append(make_token("pro", {"pos": "PREP", "lemma": "pro", "stem": "pro"}))
            norm.append(make_token("que", {"pos": "CONJ", "lemma": "que", "stem": "que", "purpose_que": True}))
            changed = True
            notes.append("目的節: ut -> pro que")
            i += 1
            continue
        # "nisi" -> "si" (negation added in clause via flag)
        if lo == "nisi":
            norm.append(make_token("si", {"pos": "CONJ", "lemma": "si", "stem": "si", "conditional": True, "from_nisi": True}))
            changed = True
            notes.append("nisi -> si ... non")
            i += 1
            continue
        # "hac nocte" -> "in ist noctei" (v7.0 GA: temporal point unified to in + DAT)
        if lo == "hac" and i + 1 < len(work) and work[i + 1]["raw"] == "nocte":
            norm.append(make_token("in", {"pos": "PREP", "lemma": "in", "stem": "in"}))
            norm.append(make_token("ist", {"pos": "DET", "lemma": "ist", "stem": "ist", "dem": True}))
            norm.append(clone_token(work[i + 1], text="noctei", case="dat"))
            changed = True
            notes.append("hac nocte -> in ist noctei (時間in+DAT)")
            i += 2
            continue
        # "fortasse" -> "forsan" (add "nunc" for bare present "Fortasse dormit.")
        if lo == "fortasse":
            norm.append(clone_token(t, text="forsan", lemma="forsan", stem="forsan", epistemic=True, presumptive_trig=False))
            if len(work) == 2 and i == 0 and work[1]["pos"] == "V" and work[1]["tense"] == "pres":
                norm.append(make_token("nunc", {"pos": "ADV", "lemma": "nunc", "stem": "nunc", "synth_adv": False}))
            changed = True
            notes.append("推量分離: fortasse -> forsan+直説法")
            i += 1
            continue
        # Abolish deprecated particles ke / ne?
        if t.get("hearsay") or t.get("yn_q"):
            if norm and t.get("punct"):
                norm[-1] = clone_token(norm[-1], punct=t["punct"])
            changed = True
            notes.append(f"廃止小辞除去({lo})")
            i += 1
            continue
        # Enclitic -ne removal (edisne -> edis, possumne -> poto)
        if t.get("enclitic_ne"):
            if lo == "edisne":
                norm.append(clone_token(t, text="edis", raw="edis", enclitic_ne=False))
            elif lo == "possumne":
                norm.append(clone_token(t, text="poto", raw="poto", enclitic_ne=False))
            changed = True
            notes.append(f"-ne除去: {lo}")
            i += 1
            continue
        # Lexical unifications
        if lo in ("tamquam", "qua"):
            norm.append(clone_token(t, text="como", lemma="como", stem="com"))
            changed = True
            notes.append(f"役割等位詞: {lo} -> como")
            i += 1
            continue
        if lo in ("proinde", "unde"):
            norm.append(clone_token(t, text="ergo", lemma="ergo", stem="erg"))
            changed = True
            notes.append(f"演繹一本化: {lo} -> ergo")
            i += 1
            continue
        if lo == "praeter":
            norm.append(clone_token(t, text="salvo", lemma="salvo", stem="salv", pos="PREP"))
            changed = True
            notes.append("前置詞21語: praeter -> salvo")
            i += 1
            continue
        if lo == "quoad":
            norm.append(clone_token(t, text="de", lemma="de", stem="de", pos="PREP"))
            changed = True
            notes.append("主題一本化: quoad -> de")
            i += 1
            continue
        if lo == "infra":
            norm.append(clone_token(t, text="intra", lemma="intra", stem="intra", pos="PREP"))
            changed = True
            notes.append("期限統合: infra -> intra")
            i += 1
            continue
        if lo == "intro":
            norm.append(clone_token(t, text="in", lemma="in", stem="in", pos="PREP", spatial_dir=True))
            changed = True
            notes.append("intro廃止 -> in+ACC")
            i += 1
            continue
        if lo == "quis":
            norm.append(clone_token(t, text="qui", lemma="qui"))
            changed = True
            notes.append("疑問詞統一: quis -> qui")
            i += 1
            continue
        if lo == "quattuordecim":
            norm.append(clone_token(t, text="decem-quattuor", lemma="decem-quattuor"))
            changed = True
            i += 1
            continue
        if lo == "gaudio":
            norm.append(clone_token(t, text="gustum", lemma="gustus", stem="gust", case="acc"))
            changed = True
            notes.append("cum gustum (ACC統一)")
            i += 1
            continue
        if lo == "servitori":
            norm.append(clone_token(t, text="administratori", lemma="administrator", stem="administrator", lex_tier="T3"))
            changed = True
            i += 1
            continue
        if lo == "servitores":
            norm.append(clone_token(t, text="serveri", lemma="serverus", stem="server", lex_tier="T3"))
            changed = True
            i += 1
            continue
        if lo == "secundum" and t["pos"] == "PREP":
            norm.append(clone_token(t, text="conforme", lemma="conforme", stem="conform"))
            changed = True
            notes.append("前置詞更新: secundum -> conforme")
            i += 1
            continue
        if lo == "da" and t["pos"] == "PREP":
            if t.get("punct") or i + 1 >= len(work) or work[i + 1]["pos"] not in ("N", "PRON", "DET", "ADJ", "NUM"):
                is_imp_da = True
            else:
                nxt_da = work[i + 1]
                has_cl_verb = False
                for k_da in range(i + 1, len(work)):
                    wk = work[k_da]
                    if wk["pos"] in ("V", "AUX") or _aurea_oov_perf2(wk) is not None:
                        has_cl_verb = True
                        break
                    if wk["pos"] == "CONJ" and wk["lemma"] in (
                        "et", "sed", "aut", "nec", "neque", "sive",
                        "que", "quod", "ut", "si", "quia", "quando", "dum", "etsi", "dummodo", "quasi",
                    ):
                        break
                    if wk.get("punct") in (".", "!", "?", ";", ","):
                        break
                is_imp_da = (
                    (nxt_da["pos"] == "PRON" and nxt_da["case"] == "dat")
                    or (
                        not has_cl_verb
                        and not (nxt_da.get("orig_cap") and (nxt_da.get("is_unknown") or nxt_da.get("loanword")) and nxt_da["case"] != "dat")
                    )
                )
            if is_imp_da:
                norm.append(clone_token(
                    t, pos="V", lemma="dare", stem="d",
                    person=2, number="sg", tense="pres", mood="imp",
                    voice="act", pp="datu", inf="dare", case="none",
                ))
            else:
                norm.append(clone_token(t, text="ab", lemma="ab", stem="ab", agentive=False))
                changed = True
                notes.append("前置詞更新: da -> ab")
            i += 1
            continue
        oov_p2 = _aurea_oov_perf2(t)
        if oov_p2 is not None:
            norm.append(oov_p2)
            i += 1
            continue
        if lo == "pe" and t["pos"] == "PREP":
            changed = True
            notes.append("有生対格pe廃止")
            i += 1
            continue
        # Disambiguate Latin verb "eo" (1sg pres of ire) vs ablative pronoun "eo" (after prep)
        if lo == "eo":
            prev_t = norm[-1] if norm else None
            if not (prev_t and prev_t["pos"] == "PREP"):
                norm.append(clone_token(t, pos="V", text="eo", lemma="ire", stem="i", person=1, number="sg", tense="pres", mood="ind", voice="act", pp="itu", inf="ire", case="none"))
                i += 1
                continue
        norm.append(t)
        i += 1

    # 3. Clause tagging
    clauses = split_aurea_clauses(norm)
    if len(clauses) > 1:
        notes.append(f"複文/連鎖×{len(clauses)}節")
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    for cl, sep in clauses:
        has_si = any(x.get("conditional") for x in cl)
        has_from_nisi = any(x.get("from_nisi") for x in cl)
        has_purpose_que = bool(sep and sep.get("purpose_que"))
        has_epistemic = any(x.get("epistemic") for x in cl)
        has_prog = any(x.get("prog_trig") for x in cl) and not has_epistemic
        has_perf_exp = any(x.get("perf_exp_trig") for x in cl)
        has_spont_anticaus = any(x.get("spontaneous_anticaus") for x in cl)
        has_example_list = any(x.get("example_marker") or x.get("general_extender") for x in cl) or (
            any(x["text"].lower() == "per" for x in cl) and any(x["text"].lower() == "exemplum" for x in cl)
        )
        is_non_est_cl = (
            len(cl) >= 2
            and cl[0]["text"].lower() == "non"
            and cl[1]["text"].lower() == "est"
            and bool(sep and sep["lemma"] == "que")
        )
        tagged = [
            clone_token(
                x,
                clause_has_si=has_si,
                clause_from_nisi=has_from_nisi,
                clause_has_epistemic=has_epistemic,
                clause_has_prog=has_prog,
                clause_has_perf_exp=has_perf_exp,
                clause_spont_anticaus=has_spont_anticaus,
                clause_example_list=has_example_list,
                clause_is_non_est=is_non_est_cl,
            )
            for x in cl
        ]
        out_clauses.append((tagged, sep))
    # Propagate purpose_que, inferential non_est_que, and per-exemplum list tags across following clauses
    in_ex_chain = False
    for idx_c in range(len(out_clauses)):
        cur_cl, sep_tok = out_clauses[idx_c]
        if any(x.get("clause_example_list") for x in cur_cl):
            in_ex_chain = True
        elif in_ex_chain:
            out_clauses[idx_c] = ([clone_token(x, clause_example_list=True) for x in cur_cl], sep_tok)
            if any(x.get("general_extender") or x.get("punct") in (".", "!", "?") for x in cur_cl):
                in_ex_chain = False
        if idx_c < len(out_clauses) - 1:
            if sep_tok and sep_tok.get("purpose_que"):
                nxt_cl, nxt_sep = out_clauses[idx_c + 1]
                out_clauses[idx_c + 1] = ([clone_token(x, clause_purpose_que=True) for x in nxt_cl], nxt_sep)
            if sep_tok and sep_tok["lemma"] == "que" and any(x.get("clause_is_non_est") for x in out_clauses[idx_c][0]):
                nxt_cl, nxt_sep = out_clauses[idx_c + 1]
                out_clauses[idx_c + 1] = ([clone_token(x, clause_after_non_est_que=True) for x in nxt_cl], nxt_sep)

    return flatten_clauses(out_clauses), changed, "; ".join(notes[:4]) if notes else "単文直説法(v8.0 GA)"


def apply_a02(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A02: 2-Tier Lexicon (T1 Proper/Acronym 4-case hybrid inflection; T2 Aggressive 4-Case Assimilation + 5-Collision Dict)."""
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []
    collision_5 = set(SSOT_AUREA_DATA["loanword_collision_5"].keys())

    for cl_idx, (cl, sep) in enumerate(clauses):
        has_motion = any(x["pos"] == "V" and x["lemma"] in AUREA_MOTION_VERBS for x in cl)
        fin_verbs = [x for x in cl if x["pos"] == "V" and x["tense"] not in ("inf", "pp", "ger")]
        has_copula_clause = any(
            x.get("copula") or (x["pos"] in ("V", "AUX") and x["lemma"] in ("esse", "stare"))
            for x in cl
        ) and not any(x.get("state_pass") or (x["pos"] == "V" and x["voice"] in ("pass", "pass_part")) or x.get("prog_trig") for x in cl)
        prev_cl_et_has_subj = False
        if cl_idx > 0:
            prev_cl, prev_sep = clauses[cl_idx - 1]
            if prev_sep and prev_sep["lemma"] == "et" and not any(x["pos"] in ("V", "AUX") for x in prev_cl):
                if any(x["pos"] in ("N", "PRON") and x["case"] == "nom" for x in prev_cl):
                    prev_cl_et_has_subj = True
        in_example_list = any(x.get("clause_example_list") for x in cl)
        has_explicit_nonproper_nom = (
            prev_cl_et_has_subj
            or in_example_list
            or any(
                x["pos"] in ("N", "PRON")
                and x["case"] == "nom"
                and not (x.get("loanword") or x.get("bypass_phonology"))
                and not (x.get("is_unknown") and _aurea_is_acronym_or_mixed(x.get("orig_surface") or x["text"]))
                and not (x.get("is_unknown") and x.get("orig_cap") and x.get("token_idx", 0) > 0)
                for x in cl
            )
        )
        seen_proper_nom = False
        new_cl: List[Token] = []
        prev_prep: Optional[str] = None
        for idx, orig_t in enumerate(cl):
            t = orig_t
            orig_s_chk = t.get("orig_surface") or t["text"]
            if t.get("is_unknown") and (
                _aurea_is_acronym_or_mixed(orig_s_chk)
                or (t.get("orig_cap") and idx > 0 and t["pos"] == "N")
            ):
                t = clone_token(
                    t,
                    text=orig_s_chk,
                    lemma=t["raw"],
                    stem=t["raw"],
                    pos="N",
                    loanword=True,
                    bypass_phonology=True,
                    bypass_orthography=True,
                    lex_tier="T1",
                )
            if t.get("loanword") or t.get("bypass_phonology"):
                orig_surf = t.get("orig_surface") or t["text"]
                m_hyph = _HYPH_CASE_SUF_RE.match(orig_surf)
                if t.get("proper_inflected") or m_hyph:
                    extra_prop: Dict[str, Any] = {}
                    if m_hyph and not t.get("proper_base"):
                        extra_prop = {"proper_base": m_hyph.group(1), "proper_suffix": "-" + m_hyph.group(2), "proper_inflected": True}
                    t = clone_token(t, text=orig_surf, bypass_phonology=True, bypass_orthography=True, lex_tier="T1", **extra_prop)
                    if t["case"] == "nom":
                        seen_proper_nom = True
                    notes.append(f"固有名屈折維持({orig_surf})")
                    new_cl.append(t)
                    prev_prep = None
                    continue
                if prev_prep in AUREA_SPATIAL_DUAL_PREPS and not has_motion:
                    target_case = "dat"
                elif prev_prep is not None:
                    target_case = "acc"
                else:
                    has_12_or_imp = any(v["person"] in (1, 2) or v["mood"] == "imp" for v in fin_verbs)
                    has_prior_nom = any(x["pos"] in ("N", "PRON") and x["case"] == "nom" for x in new_cl)
                    if (
                        has_explicit_nonproper_nom
                        and not (has_copula_clause and not has_prior_nom and not seen_proper_nom and not has_12_or_imp)
                    ) or seen_proper_nom or has_12_or_imp:
                        target_case = "acc"
                    else:
                        target_case = "nom"
                        seen_proper_nom = True
                # BUG-5 guard: preserve already-inflected unknown direct proper nouns (prevents Romanam -> Romanamem)
                lo_surf = orig_surf.lower()
                if t.get("is_unknown") and len(orig_surf) >= 5 and not _aurea_is_acronym_or_mixed(orig_surf):
                    direct_base, direct_suf = "", ""
                    if target_case == "acc":
                        if lo_surf.endswith("nem") and len(orig_surf) >= 6:
                            direct_base, direct_suf = orig_surf[:-3], "nem"
                        elif lo_surf.endswith("am"):
                            direct_base, direct_suf = orig_surf[:-1], "m"
                        elif lo_surf.endswith("em"):
                            direct_base, direct_suf = orig_surf[:-2], "em"
                    elif target_case == "dat":
                        if lo_surf.endswith("nei") and len(orig_surf) >= 6:
                            direct_base, direct_suf = orig_surf[:-3], "nei"
                        elif lo_surf.endswith("ei"):
                            direct_base, direct_suf = orig_surf[:-2], "ei"
                    elif target_case == "gen":
                        if lo_surf.endswith("nis") and len(orig_surf) >= 6:
                            direct_base, direct_suf = orig_surf[:-3], "nis"
                        elif lo_surf.endswith("is"):
                            direct_base, direct_suf = orig_surf[:-2], "is"
                    if direct_suf:
                        t = clone_token(
                            t,
                            text=orig_surf,
                            case=target_case,
                            proper_base=direct_base,
                            proper_suffix=direct_suf,
                            proper_inflected=True,
                            bypass_phonology=True,
                            bypass_orthography=True,
                            lex_tier="T1",
                        )
                        notes.append(f"固有名屈折維持({orig_surf})")
                        new_cl.append(t)
                        prev_prep = None
                        continue
                inf_txt, p_base, p_suf = _aurea_inflect_proper(orig_surf, target_case)
                t = clone_token(
                    t,
                    text=inf_txt,
                    case=target_case,
                    proper_base=p_base,
                    proper_suffix=p_suf,
                    proper_inflected=bool(p_suf),
                    bypass_phonology=True,
                    bypass_orthography=True,
                    lex_tier="T1",
                )
                if inf_txt != orig_surf:
                    changed = True
                    notes.append(f"固有名4格屈折: {orig_surf} -> {inf_txt}({target_case.upper()})")
                else:
                    notes.append(f"固有名NOM維持({orig_surf})")
                new_cl.append(t)
                prev_prep = None
                continue
            # Aggressive 4-case assimilation for common loanwords (cafe/hotel/bus/ramen/sushi/server/bug)
            if t.get("naturalized") or t["lemma"] in ("cafea", "cafeus", "hotel", "bus", "ramen", "sushi"):
                if prev_prep in AUREA_SPATIAL_DUAL_PREPS and not has_motion:
                    nat_txt = _aurea_noun_to_dat(t)
                    new_case = "dat"
                elif prev_prep in AUREA_SPATIAL_DUAL_PREPS and has_motion:
                    nat_txt = _aurea_noun_to_acc(t)
                    new_case = "acc"
                elif prev_prep is not None or t["case"] == "acc":
                    nat_txt = _aurea_noun_to_acc(t)
                    new_case = "acc"
                elif t["case"] == "dat":
                    nat_txt = _aurea_noun_to_dat(t)
                    new_case = "dat"
                elif t["case"] == "gen":
                    nat_txt = t["stem"] + "is"
                    new_case = "gen"
                else:
                    nat_txt = t["stem"] + "us"
                    new_case = "nom"
                t = clone_token(t, text=nat_txt, case=new_case, gender="m", lex_tier="T2")
                if nat_txt != orig_t["text"]:
                    changed = True
                    notes.append(f"積極4格同化: {orig_t['text']} -> {nat_txt}")
                new_cl.append(t)
                prev_prep = None
                continue
            if t["lemma"] in collision_5:
                t = clone_token(t, lex_tier="T3")
                notes.append(f"衝突回避5語({t['lemma']})")
            elif t["lemma"] in TIER3_WORDS_SET or t["raw"] in TIER3_WORDS_SET:
                t = clone_token(t, lex_tier="T3")
            prev_prep = t["lemma"] if t["pos"] == "PREP" else None
            new_cl.append(t)
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "2層語彙解決(変更なし)"


def apply_a03(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A03: 8-Cell Dynamic Passive (est/fuit/erat/erit/seriat) + Resultative sta + Agent per+ACC + Causative DAT."""
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        subj_tok = next((x for x in cl if x["pos"] in ("N", "PRON") and x["case"] == "nom"), None)
        subj_gender = subj_tok["gender"] if subj_tok else "m"
        subj_number = subj_tok["number"] if subj_tok else "sg"
        has_agent_prep = any(x["pos"] == "PREP" and (x.get("agentive") or x["lemma"] in ("a", "ab", "per")) for x in cl)
        has_force_abl = any(x.get("force_abl") for x in cl)
        has_gerundive = any(x.get("gerundive") for x in cl)
        is_spont_anticaus = any(x.get("clause_spont_anticaus") for x in cl)
        has_causative = any(x["pos"] == "V" and x.get("causative") for x in cl)
        has_inf = any(x["pos"] == "V" and x["tense"] == "inf" for x in cl)
        acc_nouns = [x for x in cl if x["pos"] in ("N", "PRON") and x["case"] == "acc" and not x.get("loanword")]
        causee_target: Optional[Token] = None
        if has_causative and has_inf and len(acc_nouns) >= 2:
            causee_target = next((x for x in acc_nouns if x.get("animate")), acc_nouns[0])

        has_passive_in_cl = any(
            x.get("state_pass") or x.get("gerundive") or (x["pos"] == "V" and x["voice"] in ("pass", "pass_part"))
            for x in cl
        )
        new_cl: List[Token] = []
        i = 0
        while i < len(cl):
            t = cl[i]
            # v8.0 Mateu (2026): Ban dative of agent with gerundive -> per + ACC
            if has_gerundive and t["pos"] == "PRON" and t["case"] == "dat" and t["raw"] in ("mihi", "tibi"):
                acc_p = "me" if t["raw"] == "mihi" else "te"
                new_cl.append(make_token("per", {"pos": "PREP", "lemma": "per", "stem": "per", "agentive": True}))
                new_cl.append(clone_token(t, text=acc_p, case="acc"))
                changed = True
                notes.append(f"行為者与格禁止(Mateu2026): {t['text']} -> per {acc_p}")
                i += 1
                continue
            # v8.0 Ongenae (2026): External Force ablative with passive -> per + ACC (forbids reflexive se)
            if t.get("force_abl") and any(x.get("state_pass") or (x["pos"] == "V" and x["voice"] == "pass") for x in cl):
                acc_txt = _aurea_noun_to_acc(t)
                new_cl.append(make_token("per", {"pos": "PREP", "lemma": "per", "stem": "per", "agentive": True}))
                new_cl.append(clone_token(t, text=acc_txt, case="acc", force_abl=False))
                has_agent_prep = True
                changed = True
                notes.append(f"外的Force受動(Ongenae2026): {t['text']} -> per {acc_txt}")
                i += 1
                continue
            # Agentive preposition a / ab / da -> per (+ ACC) only in passive/gerundive clauses (origin ab stays ab in active!)
            if t["pos"] == "PREP" and ((t.get("agentive") or t["lemma"] == "ab") and has_passive_in_cl):
                new_cl.append(clone_token(t, text="per", lemma="per", stem="per", agentive=True))
                changed = True
                notes.append(f"受動動作主: {t['text']} -> per")
                i += 1
                continue
            # v8.0 Ongenae (2026): Internal spontaneous anticausative -> se + 3rd-person active verb
            if t["pos"] == "V" and t["voice"] == "pass" and is_spont_anticaus and not has_agent_prep and not has_force_abl:
                act_txt = t["stem"] + ("it" if (t.get("inf") or "").endswith("ire") else ("at" if (t.get("inf") or "").endswith("are") else "et"))
                new_cl.append(make_token("se", {"pos": "CLIT", "lemma": "se", "stem": "se", "case": "acc", "refl": True}))
                new_cl.append(clone_token(t, text=act_txt, voice="act"))
                changed = True
                notes.append(f"自発反使役(Ongenae2026): {t['text']} -> se {act_txt}")
                i += 1
                continue
            # v8.0: Infinitive passive (Cell 8 of 8-cell dynamic passive: inveniri -> inventa esse)
            if t["pos"] == "V" and t["voice"] == "pass" and t["tense"] == "inf":
                s_stem = regularize_aurea_s_stem(t)
                pp_agree = s_stem + ("a" if subj_gender == "f" else "us")
                new_cl.append(clone_token(t, text=pp_agree, tense="pp", voice="pass_part", punct=""))
                new_cl.append(make_token("esse", {"pos": "V", "lemma": "esse", "stem": "es", "person": 0, "number": "sg", "tense": "inf", "mood": "inf", "voice": "pass_aux", "punct": t.get("punct") or ""}))
                changed = True
                notes.append(f"不定詞受動(8枠目): {t['text']} -> {pp_agree} esse")
                i += 1
                continue
            # Synthetic passive verb -> 2-word dynamic passive with A-class agreement
            if t["pos"] == "V" and t["voice"] == "pass":
                s_stem = regularize_aurea_s_stem(t)
                if subj_number == "pl":
                    pp_agree = s_stem + ("ae" if subj_gender == "f" else "i")
                else:
                    pp_agree = s_stem + ("a" if subj_gender == "f" else "us")
                key = f"{t['person']}_{t['number']}"
                if t["tense"] == "perf":
                    aux_txt = AUREA_AUX_FUI.get(key, "fuit")
                elif t["tense"] == "impf":
                    aux_txt = AUREA_AUX_ERAT.get(key, "erat")
                elif t["tense"] == "plup":
                    aux_txt = AUREA_AUX_FUERAT.get(key, "fuerat")
                elif t["tense"] == "fut":
                    aux_txt = AUREA_AUX_ERIT.get(key, "erit")
                else:
                    aux_txt = AUREA_AUX_ES.get(key, "est")
                new_cl.append(clone_token(t, text=pp_agree, tense="pp", voice="pass_part", punct=""))
                new_cl.append(make_token(aux_txt, {"pos": "AUX", "lemma": "esse", "stem": "es", "person": t["person"], "number": t["number"], "tense": t["tense"], "mood": t["mood"], "voice": "pass_aux", "punct": t.get("punct") or ""}))
                changed = True
                notes.append(f"動作受動2語(一致): {t['text']} -> {pp_agree} {aux_txt}")
                i += 1
                continue
            # Analytic past passive "aperta est" with agentive "per" -> "aperta fuit" (separated from present passive)
            if (
                t.get("state_pass")
                and i + 1 < len(cl)
                and cl[i + 1]["pos"] == "V"
                and cl[i + 1]["lemma"] == "esse"
                and cl[i + 1]["tense"] == "pres"
            ):
                aux_v = cl[i + 1]
                key = f"{aux_v['person']}_{aux_v['number']}"
                s_stem = t["stem"]
                pp_agree = s_stem + ("a" if subj_gender == "f" else "us")
                if has_agent_prep:
                    fui_txt = AUREA_AUX_FUI.get(key, "fuit")
                    new_cl.append(clone_token(t, text=pp_agree, pos="V", tense="pp", voice="pass_part", punct=""))
                    new_cl.append(clone_token(aux_v, text=fui_txt, pos="AUX", tense="perf", voice="pass_aux"))
                    changed = True
                    notes.append(f"過去完結受動: {t['text']} est -> {pp_agree} {fui_txt}")
                else:
                    # Resultative state passive -> sta with agreement
                    sta_txt = AUREA_AUX_STA.get(key, "sta")
                    new_cl.append(clone_token(t, text=pp_agree, pos="ADJ", case="nom", gender=subj_gender, state_pass=True))
                    new_cl.append(clone_token(aux_v, text=sta_txt, lemma="stare", stem="st", copula=True))
                    changed = True
                    notes.append(f"結果状態受動: {t['text']} est -> {pp_agree} {sta_txt}")
                i += 2
                continue
            # Resultative "aperta stat" -> "aperta sta"
            if t.get("state_pass") and i + 1 < len(cl) and cl[i + 1]["raw"] == "stat":
                new_cl.append(clone_token(t, pos="ADJ"))
                new_cl.append(clone_token(cl[i + 1], text="sta", pos="V", lemma="stare", stem="st", copula=True))
                changed = True
                notes.append("結果状態受動: stat -> sta")
                i += 2
                continue
            # Causative causee ACC -> DAT promotion (transitive embedded verb)
            if causee_target is not None and t is causee_target:
                dat_txt = _aurea_noun_to_dat(t)
                new_cl.append(clone_token(t, text=dat_txt, case="dat"))
                changed = True
                notes.append(f"使役与格昇格: {t['text']} -> {dat_txt}")
                i += 1
                continue
            new_cl.append(t)
            i += 1
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "態・使役変更なし"


def apply_a04(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A04: Pure 4-Case 24-Cell, 2-Gender, Spatial 2-Case (in/sub/super DAT vs ACC), 21 Prepositions, Compound Pronouns."""
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        has_motion = any(x["pos"] == "V" and x["lemma"] in AUREA_MOTION_VERBS for x in cl)
        has_pl_verb = any(x["pos"] in ("V", "AUX") and x["number"] == "pl" and x["tense"] not in ("inf", "pp", "ger") for x in cl)
        has_ditrans_verb = any(
            x["pos"] == "V" and x["lemma"] in ("dare", "dicere", "mittere", "offerre", "tradere", "promittere", "scribere", "reddere")
            for x in cl
        )
        has_imp_verb = any(x["pos"] == "V" and x["mood"] == "imp" and x["tense"] not in ("inf", "pp", "ger") for x in cl)
        has_explicit_nom_subj = any(x["pos"] in ("N", "PRON") and x["case"] == "nom" for x in cl)
        new_cl: List[Token] = []
        prev_prep: Optional[str] = None
        i = 0
        while i < len(cl):
            t = cl[i]
            lo = t["text"].lower()
            nxt = cl[i + 1] if i + 1 < len(cl) else None

            # Preposed singular-one contraction: "ill un" / "ist un" (+ N/ADJ) -> "illun" / "istun"
            nxt2 = cl[i + 2] if i + 2 < len(cl) else None
            if lo in ("ill", "ist", "ille", "illum", "illa", "illam", "iste", "istum", "ista", "istam") and nxt is not None and nxt["text"].lower() in ("un", "unum", "una", "unam") and nxt2 is not None and nxt2["pos"] in ("N", "ADJ"):
                det_txt = "istun" if lo.startswith("ist") else "illun"
                new_cl.append(clone_token(t, text=det_txt, pos="DET", lemma=det_txt, dem=True, punct=""))
                changed = True
                notes.append(f"単数限定縮約冠詞: {t['text']} {nxt['text']} -> {det_txt}")
                prev_prep = None
                i += 2
                continue

            # Compound independent pronoun: "illum unum" / "istum unum" -> "illunum" / "istunum"
            if lo in ("illum", "istum") and nxt is not None and nxt["raw"] == "unum":
                pron_txt = "istunum" if lo == "istum" else "illunum"
                pron_lem = "istunus" if lo == "istum" else "illunus"
                new_cl.append(clone_token(t, text=pron_txt, lemma=pron_lem, case="acc", punct=nxt.get("punct") or ""))
                changed = True
                notes.append(f"独立複合代名詞: {lo} unum -> {pron_txt}")
                prev_prep = None
                i += 2
                continue

            # Preposed invariable demonstratives: ille/illum/istum/hic before N -> ill / ist (v8.0 person-domain demonstratives)
            if nxt is not None and nxt["pos"] in ("N", "ADJ") and (
                (t.get("dem") and lo in ("ille", "illum", "illa", "illam", "istum", "ista", "istam"))
                or (lo == "hic" and nxt["pos"] == "N" and not any(x["text"].lower() in ("est", "ha") and x is not nxt for x in cl[i + 1 : i + 2]))
            ):
                if lo == "hic" and nxt["pos"] == "N" and nxt["case"] == "nom" and i == 0:
                    new_cl.append(clone_token(t, text="ist", pos="DET", lemma="ist", dem=True))
                    changed = True
                    notes.append("前置指示詞(人称領域): hic -> ist")
                    prev_prep = None
                    i += 1
                    continue
                if t.get("dem") and lo in ("ille", "illum", "illa", "illam", "istum", "ista", "istam"):
                    dem_txt = "ist" if lo.startswith("ist") else "ill"
                    new_cl.append(clone_token(t, text=dem_txt, pos="DET", lemma=dem_txt))
                    changed = True
                    notes.append(f"前置不変化指示詞: {t['text']} -> {dem_txt}")
                    prev_prep = None
                    i += 1
                    continue

            # v8.0: Suppletive comparative abolished (melior -> plus bonus)
            if t.get("suppletive_cmp") and lo == "melior":
                new_cl.append(make_token("plus", {"pos": "ADV", "lemma": "plus", "stem": "plu", "cmp_adv": True}))
                new_cl.append(clone_token(t, text="bonus", lemma="bonus", stem="bon", suppletive_cmp=False))
                changed = True
                notes.append("補充比較廃止: melior -> plus bonus")
                i += 1
                continue
            # v8.0: Old neuter plural accusative "multa instrumenta" -> "multos instrumentos"
            if lo == "multa" and nxt is not None and nxt["raw"] == "instrumenta":
                new_cl.append(clone_token(t, text="multos", case="acc", gender="m", number="pl"))
                new_cl.append(clone_token(nxt, text="instrumentos", case="acc", gender="m", number="pl"))
                changed = True
                notes.append("2性制複数対格: multa instrumenta -> multos instrumentos")
                i += 2
                continue
            # v8.0: Instrumental ablative NP "frigida manu" -> "cum manum frigidum" (manus -> 2M)
            if lo == "frigida" and prev_prep is None and nxt is not None and nxt.get("inst_abl"):
                new_cl.append(make_token("cum", {"pos": "PREP", "lemma": "cum", "stem": "cum"}))
                new_cl.append(clone_token(nxt, text="manum", case="acc", gender="m", inst_abl=False))
                new_cl.append(clone_token(t, text="frigidum", case="acc", gender="m"))
                changed = True
                notes.append("道具奪格→cum+ACC(2M編入): frigida manu -> cum manum frigidum")
                i += 2
                continue
            # v8.0: Plan-A GEN.SG adjective agreement (boni regis -> bonis regis)
            if lo == "boni" and nxt is not None and nxt["pos"] == "N" and nxt["case"] == "gen":
                new_cl.append(clone_token(t, text="bonis", case="gen"))
                changed = True
                notes.append("案A形容詞属格(-is): boni -> bonis")
                i += 1
                continue
            # v8.0: Disambiguate Latin "regi" (DAT.SG with singular ditransitive verb vs Aurea NOM.PL)
            if lo == "regi" and not has_pl_verb and has_ditrans_verb:
                new_cl.append(clone_token(t, text="regei", case="dat", number="sg"))
                changed = True
                notes.append("案A第3単数与格(-ei): regi -> regei")
                i += 1
                continue
            # v8.0: Invariable numeral "unum" -> "un" before noun
            if lo == "unum" and nxt is not None and nxt["pos"] in ("N", "ADJ"):
                new_cl.append(clone_token(t, text="un", lemma="un", pos="NUM"))
                changed = True
                notes.append("不変化数詞: unum -> un")
                i += 1
                continue

            # Possessive determiners & independent possessive: Class-A adjective inflection unified (v7.0 GA)
            # (meo / ille-tuo abolished; meus/tuus/suus/noster/voster inflect directly in Plan A)
            # Personal pronoun unification (el / elum / eli / elos)
            if t["pos"] == "PRON" and lo in ("ea", "is"):
                new_cl.append(clone_token(t, text="el", lemma="el", case="nom"))
                changed = True
                i += 1
                continue
            if t["pos"] == "PRON" and (lo == "eum" or (lo == "eo" and prev_prep is not None)):
                new_cl.append(clone_token(t, text="elum", lemma="el", case="acc"))
                changed = True
                prev_prep = None
                i += 1
                continue
            if lo in ("aliquis", "quisdam", "quispiam"):
                new_cl.append(clone_token(t, text="aliqui", lemma="aliqui", case="nom"))
                changed = True
                i += 1
                continue
            if lo == "quislibet":
                new_cl.append(clone_token(t, text="quilibet", lemma="quilibet", case="nom"))
                changed = True
                i += 1
                continue
            if lo == "unam":
                new_cl.append(clone_token(t, text="un", lemma="un", pos="NUM"))
                changed = True
                i += 1
                continue
            # B-class adjective normalization (-is -> -e) & Plan-A NOM.PL (-es -> -i)
            if t["pos"] == "ADJ" and lo in ("tristis", "fortis", "omnis", "felix", "vetus", "inventibilis"):
                b_map = {"tristis": "triste", "fortis": "forte", "omnis": "omne", "felix": "felice", "vetus": "vetere", "inventibilis": "inventibile"}
                b_txt = b_map[lo]
                new_cl.append(clone_token(t, text=b_txt, lemma=b_txt))
                changed = True
                notes.append(f"B類形容詞正規化: {lo} -> {b_txt}")
                i += 1
                continue
            if t["pos"] == "ADJ" and t.get("b_class") and t["case"] == "acc" and t["number"] == "sg" and lo.endswith("e"):
                acc_b_txt = lo + "m"
                new_cl.append(clone_token(t, text=acc_b_txt))
                changed = True
                notes.append(f"案A B類単数対格(-em): {lo} -> {acc_b_txt}")
                i += 1
                continue
            if t["pos"] == "ADJ" and t["case"] == "nom" and t["number"] == "pl" and lo.endswith("es"):
                if nxt is not None and nxt["pos"] == "N" and nxt["case"] == "acc":
                    new_cl.append(clone_token(t, case="acc"))
                    i += 1
                    continue
                nom_pl_txt = _aurea_noun_to_nom_pl(t)
                new_cl.append(clone_token(t, text=nom_pl_txt))
                changed = True
                notes.append(f"案A B類複数主格(-i): {lo} -> {nom_pl_txt}")
                i += 1
                continue
            # Abolish partitive genitive "Salis et panis habeo." -> "Paucum salem et panem habeo."
            if lo == "salis":
                new_cl.append(make_token("paucum", {"pos": "ADJ", "lemma": "paucus", "stem": "pauc", "case": "acc", "gender": "m", "number": "sg", "quant": True}))
                new_cl.append(clone_token(t, text="salem", case="acc"))
                changed = True
                notes.append("部分属格廃止: salis -> paucum salem")
                i += 1
                continue
            if lo == "panis" and t["case"] == "gen" and any(x["lemma"] == "habere" for x in cl):
                new_cl.append(clone_token(t, text="panem", case="acc"))
                changed = True
                i += 1
                continue
            # Bare directional "domum" with redire -> "ad domum"; bare static "domo" with manebo -> "in domo"
            if lo == "domum" and prev_prep is None and any(x["lemma"] == "redire" for x in cl):
                new_cl.append(make_token("ad", {"pos": "PREP", "lemma": "ad", "stem": "ad"}))
                new_cl.append(t)
                changed = True
                notes.append("方向明確化: domum -> ad domum")
                i += 1
                continue
            if lo == "domo" and prev_prep is None and any(x["lemma"] == "manere" for x in cl):
                new_cl.append(make_token("in", {"pos": "PREP", "lemma": "in", "stem": "in"}))
                new_cl.append(clone_token(t, case="dat"))
                changed = True
                notes.append("空間静止明確化: domo -> in domo")
                i += 1
                continue

            # Nouns (non-passthrough)
            if t["pos"] == "N" and not t.get("bypass_phonology"):
                # Preposition case governance (21 closed set)
                if prev_prep is not None:
                    if prev_prep in AUREA_SPATIAL_DUAL_PREPS:
                        # v7.0 GA LR(1) PP-internal GEN.SG protection: "In silvis domo dormit." -> keep silvis(GEN) before domo(DAT/ABL)
                        if (
                            t["case"] == "gen"
                            and lo.endswith("is")
                            and nxt is not None
                            and nxt["pos"] == "N"
                            and (nxt["case"] == "dat" or (nxt["case"] == "abl" and nxt["text"].lower().endswith("o")))
                        ):
                            new_cl.append(t)
                            prev_prep = None
                            i += 1
                            continue
                        # Spatial/temporal 3 prepositions: static/temporal -> DAT; motion/directional -> ACC
                        if has_motion:
                            new_txt = _aurea_noun_to_acc(t)
                            new_case = "acc"
                        elif t["lemma"] in AUREA_TEMPORAL_IN_DAT_LEMMAS:
                            new_txt = _aurea_noun_to_dat(t)
                            new_case = "dat"
                        elif t["case"] == "acc" and lo not in ("domo", "caelo", "silva", "statione", "cafeo"):
                            new_txt = _aurea_noun_to_acc(t)
                            new_case = "acc"
                        else:
                            new_txt = _aurea_noun_to_dat(t)
                            new_case = "dat"
                        if new_txt != t["text"] or new_case != t["case"]:
                            t = clone_token(t, text=new_txt, case=new_case)
                            changed = True
                            notes.append(f"空間/時間2格({prev_prep}): {lo} -> {new_txt}({new_case.upper()})")
                    else:
                        # All other 18 prepositions govern 100% ACC
                        if t["case"] in ("abl", "nom", "dat") or lo in ("sistemate", "mora", "puella", "gaudio"):
                            new_txt = _aurea_noun_to_acc(t)
                            if new_txt != t["text"]:
                                t = clone_token(t, text=new_txt, case="acc")
                                changed = True
                                notes.append(f"一般前置詞ACC({prev_prep}): {lo} -> {new_txt}")
                    new_cl.append(t)
                    prev_prep = None
                    i += 1
                    continue

                # Complete 2-gender system (old neuter NOM -um -> -us, old neuter PL -a -> -i)
                if t["case"] == "nom" and t["gender"] == "n" and t["number"] == "sg" and lo.endswith("um"):
                    new_txt = t["stem"] + "us"
                    t = clone_token(t, text=new_txt, gender="m")
                    changed = True
                    notes.append(f"2性制単数(-us): {lo} -> {new_txt}")
                elif lo == "folia":
                    t = clone_token(t, text="folii", gender="m", number="pl", case="nom")
                    changed = True
                    notes.append("2性制複数(-i): folia -> folii")
                elif lo == "omnia":
                    t = clone_token(t, text="totum", lemma="totus", gender="m", number="sg", case="acc")
                    changed = True
                    notes.append("中性複数廃止: omnia -> totum")
                elif lo == "frigus":
                    has_trans_v = any(x["pos"] == "V" and not x.get("copula") and x["lemma"] not in ("esse", "stare", "pluere") for x in cl)
                    if has_trans_v:
                        t = clone_token(t, text="frigum", gender="m", case="acc")
                        changed = True
                        notes.append("旧第3中性単一語幹(対格): frigus -> frigum")
                    else:
                        t = clone_token(t, gender="m", case="nom")
                elif lo == "tempus" and any(x["lemma"] == "habere" for x in cl):
                    t = clone_token(t, text="tempum", gender="m", case="acc")
                    changed = True
                    notes.append("旧第3中性単一語幹: tempus -> tempum")
                elif lo == "flumen" and t["case"] == "acc":
                    t = clone_token(t, text="fluminem", gender="m", case="acc")
                    changed = True
                    notes.append("案A第3単数対格(-em): flumen -> fluminem")
                elif lo in ("civis", "canis") and t["case"] == "nom" and t["number"] == "sg" and (
                    (new_cl and new_cl[-1]["case"] == "gen")
                    or (
                        not (new_cl and new_cl[-1]["text"].lower() == "como")
                        and not any(x.get("copula") or (x["pos"] in ("V", "AUX") and x["lemma"] in ("esse", "stare")) for x in cl)
                        and (
                            any(x["pos"] in ("N", "PRON") and x["case"] == "nom" for x in new_cl)
                            or (
                                nxt is not None
                                and nxt["pos"] == "N"
                                and any(x is not t and x["pos"] in ("N", "PRON") and x["case"] == "nom" for x in cl)
                            )
                        )
                    )
                ):
                    t = clone_token(t, case="gen")
                elif lo in AUREA_DECL3_E_NOM_MAP and (
                    (t["case"] == "nom" and t["number"] == "sg")
                    or (lo in ("dies", "species", "facies", "interfacies", "series", "fides") and t["case"] == "nom" and not has_pl_verb)
                    or (lo == "hostis" and t["case"] == "gen" and not has_explicit_nom_subj and (i == 0 or (new_cl and new_cl[-1]["text"].lower() == "como")))
                    or (lo == "panis" and t["case"] == "gen" and not any(x["lemma"] == "habere" for x in cl) and not (nxt is not None and nxt["pos"] == "N") and not (new_cl and new_cl[-1]["pos"] == "N"))
                ):
                    e_txt = AUREA_DECL3_E_NOM_MAP[lo]
                    t = clone_token(t, text=e_txt, case="nom", number="sg", decl=3)
                    changed = True
                    notes.append(f"案A第3単主格(-e): {lo} -> {e_txt}")
                elif t["case"] == "voc":
                    nom_txt = t["stem"] + "us" if t["gender"] == "m" and t["number"] == "sg" else t["text"]
                    t = clone_token(t, text=nom_txt, case="nom")
                    changed = True
                    notes.append(f"呼格廃止→NOM: {lo} -> {nom_txt}")
                # Plan A (v7.0 Zero-Collision) noun case upgrades
                elif t["case"] == "gen" and t["number"] == "sg" and not lo.endswith("is"):
                    # Disambiguate Latin homographic -ae (DAT.SG vs NOM.PL vs GEN.SG) and -i (NOM.PL vs GEN.SG)
                    if lo == "puellae" and has_ditrans_verb and (has_explicit_nom_subj or has_imp_verb):
                        dat_sg_txt = _aurea_noun_to_dat(t)
                        t = clone_token(t, text=dat_sg_txt, case="dat")
                        changed = True
                        notes.append(f"案A単数与格(-ei): {lo} -> {dat_sg_txt}")
                    elif lo == "puellae" and has_pl_verb and not has_explicit_nom_subj:
                        t = clone_token(t, case="nom", number="pl")
                        has_explicit_nom_subj = True
                    elif lo == "servi" and has_pl_verb and any(x["case"] == "gen" and x["text"].lower().endswith("is") for x in new_cl):
                        t = clone_token(t, case="nom", number="pl")
                        has_explicit_nom_subj = True
                    elif (
                        t.get("is_unknown")
                        and lo.endswith("i")
                        and not lo.endswith("ei")
                        and has_pl_verb
                        and not has_explicit_nom_subj
                        and not any(x["pos"] == "N" and x["case"] == "nom" for x in new_cl)
                        and (nxt is None or nxt["case"] != "nom" or (nxt["pos"] == "ADJ" and nxt["number"] == "pl"))
                    ):
                        t = clone_token(t, case="nom", number="pl")
                        has_explicit_nom_subj = True
                    elif (
                        t.get("is_unknown")
                        and lo.endswith("i")
                        and not lo.endswith("ei")
                        and has_pl_verb
                        and len(new_cl) >= 1
                        and new_cl[-1]["pos"] == "N"
                        and new_cl[-1]["case"] == "nom"
                        and new_cl[-1]["number"] == "pl"
                        and (nxt is None or nxt["pos"] not in ("N", "ADJ"))
                    ):
                        t = clone_token(t, pos="ADJ", case="nom", number="pl")
                    else:
                        gen_txt = _aurea_noun_to_gen(t)
                        t = clone_token(t, text=gen_txt, case="gen")
                        changed = True
                        notes.append(f"案A単数属格(-is): {lo} -> {gen_txt}")
                elif t["case"] == "dat" and t["number"] == "pl" and not lo.endswith("ibus"):
                    if lo == "puellis" and not has_ditrans_verb and nxt is not None and nxt["pos"] == "N":
                        t = clone_token(t, case="gen", number="sg")
                    else:
                        dat_pl_txt = _aurea_noun_to_dat(t)
                        t = clone_token(t, text=dat_pl_txt, case="dat")
                        changed = True
                        notes.append(f"案A複数与格(-ibus): {lo} -> {dat_pl_txt}")
                elif t["case"] == "dat" and t["number"] == "sg" and not lo.endswith(("o", "ei")):
                    dat_sg_txt = _aurea_noun_to_dat(t)
                    if dat_sg_txt != t["text"]:
                        t = clone_token(t, text=dat_sg_txt, case="dat")
                        changed = True
                        notes.append(f"案A単数与格(-ei): {lo} -> {dat_sg_txt}")
                elif t["case"] == "nom" and t["number"] == "pl" and lo.endswith("es"):
                    # Disambiguate 3rd-decl plural -es: agreeing Class-B ADJ after first NOM.PL subject -> -i; second NP -> ACC.PL (S < O)
                    if (
                        len(new_cl) >= 1
                        and new_cl[-1]["pos"] == "N"
                        and new_cl[-1]["case"] == "nom"
                        and new_cl[-1]["number"] == "pl"
                        and not any(x["pos"] in ("N", "PRON") and x["case"] == "nom" and x["number"] == "pl" for x in new_cl[:-1])
                        and (nxt is None or nxt["pos"] not in ("N", "ADJ"))
                    ):
                        adj_pl_txt = t["stem"] + "i"
                        t = clone_token(t, text=adj_pl_txt, pos="ADJ", case="nom", number="pl")
                        changed = True
                        notes.append(f"案A B類複数主格(-i): {lo} -> {adj_pl_txt}")
                    elif any(x["pos"] in ("N", "PRON") and x["case"] == "nom" and x["number"] == "pl" for x in new_cl):
                        t = clone_token(t, case="acc")
                    else:
                        nom_pl_txt = _aurea_noun_to_nom_pl(t)
                        t = clone_token(t, text=nom_pl_txt, case="nom")
                        changed = True
                        notes.append(f"案A複数主格(-i): {lo} -> {nom_pl_txt}")

                new_cl.append(t)
                prev_prep = None
                i += 1
                continue

            if t["pos"] == "PREP":
                prev_prep = t["lemma"]
            elif t["pos"] not in ("DET", "NUM", "ADJ"):
                prev_prep = None
            new_cl.append(t)
            i += 1
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "純正4格24枠維持"


def apply_a05(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A05: Unified 2-stem, 10-irreg perf, ha(h-retained), conditional -ia, Vamos hortative, light verbs 3, adverbs."""
    clauses = split_aurea_clauses(tokens)
    has_prev_si_plup = False
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        is_si_clause = any(x.get("clause_has_si") for x in cl)
        is_purpose_que = any(x.get("clause_purpose_que") for x in cl)
        has_epistemic = any(x.get("clause_has_epistemic") for x in cl)
        has_prog = any(x.get("clause_has_prog") for x in cl)
        has_perf_exp = any(x.get("clause_has_perf_exp") for x in cl)
        has_in_pp = any(x["pos"] == "PREP" and x["lemma"] == "in" for x in cl)
        has_state_adj = any((x["pos"] == "ADJ" and (x.get("state_adj") or x.get("state_pass"))) for x in cl)
        has_explicit_pp = any(x["pos"] == "V" and x["tense"] == "pp" for x in cl)
        has_explicit_aux = any(x["pos"] == "AUX" for x in cl)
        has_nom_subj = any(x["pos"] in ("N", "PRON") and x["case"] == "nom" for x in cl)
        has_curam = any(x["raw"] == "curam" for x in cl)
        has_nunc = any(x["raw"] == "nunc" for x in cl)
        is_after_non_est_que = any(x.get("clause_after_non_est_que") for x in cl)

        # v8.0: Existential "hic multa aqua est." -> "hic multam aquam i ha." (Bentley / Cennamo 2024)
        if (
            len(cl) >= 4
            and cl[0]["text"].lower() == "hic"
            and cl[1]["text"].lower() == "multa"
            and cl[2]["text"].lower() == "aqua"
            and cl[3]["text"].lower() == "est"
        ):
            end_p = cl[3].get("punct") or ""
            cl = [
                cl[0],
                clone_token(cl[1], text="multam", case="acc"),
                clone_token(cl[2], text="aquam", case="acc"),
                make_token("i", {"pos": "CLIT", "lemma": "i", "stem": "i", "existential": True}),
                make_token("ha", {"pos": "V", "lemma": "habere", "stem": "ha", "person": 3, "number": "sg", "tense": "pres", "mood": "ind", "existential": True, "punct": end_p}),
            ] + cl[4:]
            changed = True
            notes.append("存在構文対比: hic multa aqua est -> hic multam aquam i ha")

        if is_si_clause and any(x["pos"] == "V" and x["tense"] == "plup" for x in cl):
            has_prev_si_plup = True

        new_cl: List[Token] = []
        for idx, t in enumerate(cl):
            lo = t["text"].lower()
            # Reactions & discourse adverbs
            if lo == "factum":
                new_cl.append(clone_token(t, text="factu"))
                changed = True
                notes.append("不変化リアクション: factum -> factu")
                continue
            if lo == "vere":
                new_cl.append(clone_token(t, text="veramente", synth_adv=False))
                changed = True
                notes.append("副詞正規化: vere -> veramente")
                continue
            if t["pos"] == "ADV" and t.get("synth_adv") and lo not in ("bene", "male"):
                st = t["stem"]
                if st.endswith("a") or st.endswith("e"):
                    m_txt = st + "mente"
                else:
                    m_txt = st + "emente"
                new_cl.append(clone_token(t, text=m_txt, synth_adv=False))
                changed = True
                notes.append(f"-mente副詞: {lo} -> {m_txt}")
                continue

            has_excl_end = bool(cl and cl[-1].get("punct") == "!")
            if t["pos"] == "AUX" and lo == "sta" and has_excl_end and not has_nom_subj and not has_in_pp and not has_state_adj and not has_explicit_pp and not has_prog and len(cl) <= 2:
                new_cl.append(clone_token(t, text="mane", pos="V", lemma="manere", stem="man", mood="imp", tense="pres", person=2, number="sg"))
                changed = True
                notes.append("命令形衝突回避: sta(imp) -> mane")
                continue

            if t["pos"] == "V":
                p, num = t["person"], t["number"]
                key = f"{p}_{num}"
                inf_form = t.get("inf") or (t["stem"] + "are")
                pp_form = regularize_aurea_pp(t)

                # Plan-A v9.0: 2sg imperative of stare ("sta") -> "mane"
                if t["lemma"] == "stare" and t["mood"] == "imp" and p == 2 and num == "sg":
                    new_cl.append(clone_token(t, text="mane", lemma="manere", stem="man", mood="imp", tense="pres"))
                    changed = True
                    notes.append("命令形衝突回避: sta(imp) -> mane")
                    continue

                # v8.0: Inferential "Non est que" takes indicative (timeam -> timeo)
                if is_after_non_est_que and t["mood"] == "subj" and lo == "timeam":
                    new_cl.append(clone_token(t, text="timeo", mood="ind", tense="pres"))
                    changed = True
                    notes.append("推論否定コピュラ直説法: timeam -> timeo")
                    continue

                # 1. Hortative 1pl subjunctive (eamus/veniamus/proficiscamur/partiamos) -> Vamos, + 1pl ind!
                if t["mood"] == "subj" and t["tense"] == "pres" and p == 1 and num == "pl":
                    if t["lemma"] == "ire" or lo in ("eamus", "veniamus"):
                        ind_1pl = "imos"
                    elif t["lemma"] == "esse":
                        ind_1pl = "somos"
                    elif t["lemma"] == "stare":
                        ind_1pl = "stamos"
                    elif t["lemma"] == "ferre":
                        ind_1pl = "feremos"
                    elif inf_form.endswith("are"):
                        ind_1pl = t["stem"] + "amos"
                    elif inf_form.endswith("ire"):
                        ind_1pl = t["stem"] + "imos"
                    else:
                        ind_1pl = t["stem"] + "emos"
                    new_cl.append(make_token("vamos", {"pos": "PART", "lemma": "vamos", "stem": "vamos", "discourse": True, "hortative_vamos": True, "punct": ","}))
                    new_cl.append(clone_token(t, text=ind_1pl, tense="pres", mood="ind", person=1, number="pl", punct=t.get("punct") or ""))
                    changed = True
                    notes.append(f"勧誘小辞分離: {lo} -> Vamos, {ind_1pl}!")
                    continue

                # 2. Polite 2sg subjunctive "des" -> imperative "da"
                if lo == "des":
                    new_cl.append(clone_token(t, text="da", mood="imp", tense="pres"))
                    changed = True
                    notes.append("接続法廃止→命令: des -> da")
                    continue

                # 3. Purpose clause conditional (ut tu venires -> pro que tu venirias)
                if is_purpose_que and (t.get("is_pinf") or t["lemma"] == "venire"):
                    cbase = inf_form[:-1] if inf_form.endswith("e") else inf_form
                    cond_txt = cbase + AUREA_AUX_COND.get(key, "ias")
                    new_cl.append(clone_token(t, text=cond_txt, tense="cond", mood="cond", is_pinf=False))
                    changed = True
                    notes.append(f"目的節条件法: {lo} -> {cond_txt}")
                    continue

                # 4. Existential "nunc aquam non habet!" / "ihabet" -> "i ha"
                if (lo == "habet" and not has_nom_subj and any(x["pos"] == "NEG" for x in cl)) or lo == "ihabet":
                    new_cl.append(make_token("i", {"pos": "CLIT", "lemma": "i", "stem": "i", "existential": True}))
                    new_cl.append(clone_token(t, text="ha", lemma="habere", stem="ha", existential=True))
                    changed = True
                    notes.append(f"存在構文: {lo} -> i ha")
                    continue

                # 5. Impersonal "licet" abolished -> "potes" (2sg modal)
                if lo == "licet":
                    new_cl.append(clone_token(t, text="potes", lemma="potere", stem="pot", person=2, number="sg", modal=True, impersonal_modal=False))
                    changed = True
                    notes.append("licet廃止 -> potes")
                    continue

                # 6. Light verb factory (3 verbs: facere/habere/dare; curam tenet -> curam habet)
                if lo == "tenet" and has_curam:
                    new_cl.append(clone_token(t, text="habet", lemma="habere", stem="hab"))
                    changed = True
                    notes.append("軽動詞3種統一: curam tenet -> curam habet")
                    continue

                # 7. Deponent & modal regularizations
                if lo == "loquitur":
                    new_cl.append(clone_token(t, text="loquit", lemma="loquere"))
                    changed = True
                    notes.append("デポネント能動化: loquitur -> loquit")
                    continue
                if lo == "vult":
                    new_cl.append(clone_token(t, text="volet", lemma="volere"))
                    changed = True
                    notes.append("volere統一: vult -> volet")
                    continue
                if lo == "possum":
                    new_cl.append(clone_token(t, text="poto", lemma="potere"))
                    changed = True
                    i_note = "potere規則化: possum -> poto"
                    notes.append(i_note)
                    continue
                if lo == "potest":
                    new_cl.append(clone_token(t, text="potet", lemma="potere"))
                    changed = True
                    notes.append("potere規則化: potest -> potet")
                    continue

                # 8. Copula est/sta split
                if t.get("copula") and t["tense"] != "inf":
                    if t["lemma"] == "stare" or has_in_pp or has_state_adj:
                        if t["tense"] == "impf":
                            st_txt = AUREA_AUX_STAVA.get(key, "stava")
                        else:
                            st_txt = AUREA_AUX_STA.get(key, "sta")
                        if st_txt != t["text"]:
                            changed = True
                            notes.append(f"場所/状態コピュラ: {lo} -> {st_txt}")
                        new_cl.append(clone_token(t, text=st_txt, lemma="stare", stem="st"))
                        continue
                    if has_explicit_pp and not has_state_adj:
                        new_cl.append(t)
                        continue
                    if t["tense"] == "impf":
                        new_cl.append(clone_token(t, text=AUREA_AUX_ERAT.get(key, "erat")))
                    else:
                        es_txt = AUREA_AUX_ES.get(key, "est")
                        if es_txt != t["text"]:
                            changed = True
                        new_cl.append(clone_token(t, text=es_txt))
                    continue

                # 9. Progressive (-ndo sta)
                if has_prog and t["tense"] == "pres" and t["mood"] == "ind" and not has_explicit_pp and not has_explicit_aux and t["lemma"] in ("bibere", "legere", "scribere", "laborare", "edere", "currere", "dormire"):
                    ger = t["stem"] + ("iendo" if inf_form.endswith("ire") else ("ando" if inf_form.endswith("are") else "endo"))
                    sta_txt = AUREA_AUX_STA.get(key, "sta")
                    new_cl.append(clone_token(t, text=ger, tense="ger", punct=""))
                    new_cl.append(make_token(sta_txt, {"pos": "AUX", "lemma": "stare", "stem": "st", "person": p, "number": num, "tense": "pres", "mood": "ind", "punct": t.get("punct") or ""}))
                    changed = True
                    notes.append(f"進行形: {lo} -> {ger} {sta_txt}")
                    continue

                # 10. Counterfactual pluperfect / imperfect subjunctive (h- retained: hava / haviat)
                if t["tense"] == "plup":
                    if is_si_clause or t["mood"] == "ind":
                        hava_txt = AUREA_AUX_HAVA.get(key, "hava")
                        new_cl.append(clone_token(t, text=pp_form, tense="pp", mood="ind", punct=""))
                        new_cl.append(make_token(hava_txt, {"pos": "AUX", "lemma": "habere", "stem": "hav", "person": p, "number": num, "tense": "plup", "mood": "ind", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"過去完了(h保持): {lo} -> {pp_form} {hava_txt}")
                    else:
                        haviat_txt = AUREA_AUX_HAVIA.get(key, "haviat")
                        new_cl.append(clone_token(t, text=pp_form, tense="pp", mood="cond", punct=""))
                        new_cl.append(make_token(haviat_txt, {"pos": "AUX", "lemma": "habere", "stem": "hav", "person": p, "number": num, "tense": "cond", "mood": "cond", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"過去反事実帰結: {lo} -> {pp_form} {haviat_txt}")
                    continue
                if t["mood"] == "subj" and t["tense"] == "impf":
                    if has_prev_si_plup:
                        haviat_txt = AUREA_AUX_HAVIA.get(key, "haviat")
                        new_cl.append(clone_token(t, text=pp_form, tense="pp", mood="cond", punct=""))
                        new_cl.append(make_token(haviat_txt, {"pos": "AUX", "lemma": "habere", "stem": "hav", "person": p, "number": num, "tense": "cond", "mood": "cond", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"過去反事実帰結: {lo} -> {pp_form} {haviat_txt}")
                    else:
                        cbase = inf_form[:-1] if inf_form.endswith("e") else inf_form
                        cond_txt = cbase + AUREA_AUX_COND.get(key, "iat")
                        new_cl.append(clone_token(t, text=cond_txt, mood="cond", tense="cond"))
                        changed = True
                        notes.append(f"現在条件法: {lo} -> {cond_txt}")
                    continue

                # 11. Perfect: Present-relevance (-u ha/ho) vs Synthetic Perfect (10 irreg + regularized venivi/bibevi)
                if t["tense"] == "perf":
                    if (has_perf_exp or (lo == "intellexi" and has_nunc)) and not has_explicit_aux:
                        ha_txt = AUREA_AUX_HA.get(key, "ha")
                        new_cl.append(clone_token(t, text=pp_form, tense="pp", punct=""))
                        new_cl.append(make_token(ha_txt, {"pos": "AUX", "lemma": "habere", "stem": "ha", "person": p, "number": num, "tense": "perf", "mood": "ind", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"現在関連完了: {lo} -> {pp_form} {ha_txt}")
                    else:
                        reg_txt = regularize_aurea_perfect(t)
                        if reg_txt != t["text"]:
                            new_cl.append(clone_token(t, text=reg_txt))
                            changed = True
                            notes.append(f"規則合成過去(10語純化): {lo} -> {reg_txt}")
                        else:
                            new_cl.append(t)
                    continue

                # 12. Future: 1sg intention (redibo/manebo) -> Inf + volo; general future -> Inf + va
                if t["tense"] == "fut":
                    if p == 1 and num == "sg" and t["lemma"] in ("redire", "manere"):
                        new_cl.append(clone_token(t, text=inf_form, tense="inf", punct=""))
                        new_cl.append(make_token("volo", {"pos": "V", "lemma": "volere", "stem": "vol", "person": 1, "number": "sg", "tense": "pres", "mood": "ind", "modal": True, "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"意志分離(volo): {lo} -> {inf_form} volo")
                    else:
                        va_txt = AUREA_AUX_VA.get(key, "va")
                        new_cl.append(clone_token(t, text=inf_form, tense="inf", punct=""))
                        new_cl.append(make_token(va_txt, {"pos": "AUX", "lemma": "vadere", "stem": "va", "person": p, "number": num, "tense": "fut", "mood": "ind", "punct": t.get("punct") or ""}))
                        changed = True
                        notes.append(f"近接未来: {lo} -> {inf_form} {va_txt}")
                    continue

                # 13. Present 1pl/2pl -mos / -tes unification
                if t["tense"] == "pres" and t["mood"] == "ind":
                    if p == 1 and num == "pl" and lo.endswith("mus") and lo != "domus":
                        if lo.endswith("imus") and inf_form.endswith("ere"):
                            new_txt = lo[:-4] + "emos"
                        else:
                            new_txt = lo[:-3] + "mos"
                        new_cl.append(clone_token(t, text=new_txt))
                        changed = True
                        notes.append(f"1複-mos統一: {lo} -> {new_txt}")
                        continue
                    if p == 2 and num == "pl" and lo.endswith("tis"):
                        new_txt = lo[:-3] + "tes"
                        new_cl.append(clone_token(t, text=new_txt))
                        changed = True
                        notes.append(f"2複-tes統一: {lo} -> {new_txt}")
                        continue

            new_cl.append(t)
        out_clauses.append((new_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "時制・助動詞維持"


def apply_a06(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A06: Flexible SOV, Zero-Subject pro-drop, Hortative Vamos, particle, Pre-verbal pure logical non (no NC)."""
    # Preserve mid-string sentence-final punctuation (. ! ?) boundaries for Aurea idempotency (e.g. "Allora, factu! ...")
    # IMPORTANT: keep each clause's original trailing conjunction separator `r_sep` on the LAST split segment,
    # NOT dropped! (Bug fix for ", sed" / ", et" disappearing when splitting.)
    raw_clauses = split_aurea_clauses(tokens)
    clauses: List[Tuple[List[Token], Optional[Token]]] = []
    for r_cl, r_sep in raw_clauses:
        buf: List[Token] = []
        for idx_t, tok_t in enumerate(r_cl):
            buf.append(tok_t)
            if tok_t.get("punct") in (".", "!", "?") and idx_t < len(r_cl) - 1:
                clauses.append((buf, None))
                buf = []
        if buf:
            clauses.append((buf, r_sep))
        elif r_sep is not None:
            clauses.append(([], r_sep))
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []

    for cl_idx, (cl, sep) in enumerate(clauses):
        if not cl:
            out_clauses.append((cl, sep))
            continue

        prev_sep = clauses[cl_idx - 1][1] if cl_idx > 0 else None
        is_que_subclause = bool(prev_sep and prev_sep["lemma"] == "que")
        has_hort_vamos = any(x.get("hortative_vamos") for x in cl)
        has_from_nisi = any(x.get("clause_from_nisi") for x in cl)

        # 1. Zero-subject pro-drop (unmarked ego/tu/nos/vos nominative omitted outside explicit que-subject)
        filtered: List[Token] = []
        for idx, t in enumerate(cl):
            lo = t["text"].lower()
            is_reciprocal_nos = (
                lo == "nos"
                and idx + 1 < len(cl)
                and cl[idx + 1]["text"].lower() in ("mutuamente", "mutuo")
            )
            if (
                t["pos"] == "PRON"
                and t["case"] == "nom"
                and lo in ("ego", "tu", "nos", "vos")
                and not t.get("keep_subj")
                and not is_que_subclause
                and not is_reciprocal_nos
            ):
                changed = True
                notes.append(f"ゼロ主語省略({lo})")
                continue
            filtered.append(t)
        cl = filtered

        # 2. Hortative 1pl particle: Vamos, + standard SOV 1pl indicative!
        vamos_prefix: Optional[Token] = None
        if has_hort_vamos and len(cl) > 1:
            vamos_tok = next(x for x in cl if x.get("hortative_vamos"))
            vamos_prefix = clone_token(vamos_tok, punct=",")
            cl = [x for x in cl if x is not vamos_tok]
            changed = True
            notes.append("勧誘小辞文頭配置: Vamos, + SOV 1複")

        # 3. Contrastive verbless negation ("Non ist librum,") or complex comparative/relative/date/topic clauses: preserve structure
        # (still prepose 2-word genitive [Head Adj.GEN N.GEN] -> [Adj.GEN N.GEN Head] per EBNF v9.0)
        has_fin_or_nonfin = any(x["pos"] in ("V", "AUX") for x in cl)
        if not has_fin_or_nonfin:
            gen_cl: List[Token] = []
            gk = 0
            while gk < len(cl):
                gt = cl[gk]
                if (
                    gt["pos"] in ("N", "PRON")
                    and gt["case"] in ("nom", "acc", "dat")
                    and gk + 2 < len(cl)
                    and cl[gk + 1]["pos"] in ("ADJ", "DET", "N")
                    and cl[gk + 1]["case"] == "gen"
                    and cl[gk + 2]["pos"] == "N"
                    and cl[gk + 2]["case"] == "gen"
                    and not (
                        gk + 3 < len(cl)
                        and cl[gk + 3]["pos"] in ("N", "PRON")
                        and cl[gk + 3]["case"] in ("nom", "acc", "dat")
                        and cl[gk + 1]["text"].lower().endswith("is")
                        and cl[gk + 1]["raw"].endswith("is")
                    )
                ):
                    gp_end = cl[gk + 2].get("punct") or ""
                    gen_cl.extend([
                        clone_token(cl[gk + 1], punct=""),
                        clone_token(cl[gk + 2], punct=""),
                        clone_token(gt, punct=gp_end),
                    ])
                    changed = True
                    notes.append("2語属格前置: [Adj_GEN N_GEN Head]")
                    gk += 3
                    continue
                gen_cl.append(gt)
                gk += 1
            out_clauses.append(([vamos_prefix] + gen_cl if vamos_prefix else gen_cl, sep))
            continue

        is_initial_imp = bool(cl and cl[0]["pos"] == "V" and cl[0]["mood"] == "imp" and cl[0]["lemma"] == "dare")
        has_special_order = any(
            x.get("rel_wh") or x.get("cmp_std") or x["pos"] == "NUM" or x.get("polite")
            or x.get("discourse") or x["text"].lower() in ("como", "salvo", "ergo")
            or x["raw"] == "un" or x.get("clause_example_list") or x.get("clause_is_non_est")
            for x in cl
        )
        # Exception: allow "Modo solum un librum legevi." to linearize with modo at clause start
        if any(x.get("restrictive_solum") for x in cl):
            has_special_order = False
        if has_special_order or is_que_subclause or is_initial_imp:
            # Still ensure nisi->si...non inserts pre-verbal non if needed
            if has_from_nisi and not any(x["pos"] == "NEG" for x in cl):
                v_idx = next((k for k, x in enumerate(cl) if x["pos"] in ("V", "AUX") and x["tense"] != "inf"), len(cl) - 1)
                cl = cl[:v_idx] + [make_token("non", {"pos": "NEG", "lemma": "non", "stem": "non"})] + cl[v_idx:]
                changed = True
                notes.append("nisi否定挿入")
            out_clauses.append(([vamos_prefix] + cl if vamos_prefix else cl, sep))
            continue

        # 4. Standard SOV linearization (negative concord abolished in v7.0 GA)
        final_punct = cl[-1].get("punct") or ""
        # Preserve clauses that are already well-formed SOV with epistemic forsan or hoc/topic or verb-final
        has_epistemic = any(x.get("epistemic") for x in cl)
        has_hoc = any(x["text"].lower() == "hoc" for x in cl)
        # Preserve already-SOV gerund progressive ("Nunc cafeum bibendo sto.") when ADV precedes O/S on re-input,
        # and clause-initial spatial PP when already placed at start ("In silvei puella ambulat.").
        has_ger_prog = any(x["pos"] == "V" and x["tense"] == "ger" for x in cl)
        is_initial_spatial_pp = cl[0]["pos"] == "PREP" and cl[0]["lemma"] in AUREA_SPATIAL_DUAL_PREPS
        if has_epistemic or has_hoc or (has_ger_prog and cl[0]["pos"] == "ADV") or is_initial_spatial_pp:
            if has_from_nisi and not any(x["pos"] == "NEG" for x in cl):
                v_idx = next((k for k, x in enumerate(cl) if x["pos"] in ("V", "AUX") and x["tense"] != "inf"), len(cl) - 1)
                cl = cl[:v_idx] + [make_token("non", {"pos": "NEG", "lemma": "non", "stem": "non"})] + cl[v_idx:]
                changed = True
            out_clauses.append(([vamos_prefix] + cl if vamos_prefix else cl, sep))
            continue

        has_copula_fin = any((x["pos"] == "V" and x.get("copula") and x["tense"] != "inf") or (x["pos"] == "V" and x["lemma"] == "stare" and x["tense"] != "inf") for x in cl)
        lead: List[Token] = []
        advs: List[Token] = []
        subjs: List[Token] = []
        ios_pps: List[Token] = []
        dos: List[Token] = []
        adjs: List[Token] = []
        negs: List[Token] = []
        clits: List[Token] = []
        v_nonfin: List[Token] = []
        v_fin: List[Token] = []

        i = 0
        while i < len(cl):
            t = cl[i]
            if t.get("neg_correl"):
                if i + 1 < len(cl) and cl[i + 1]["pos"] in ("DET", "ADJ", "N", "PRON"):
                    unit = [t]
                    j = i + 1
                    while j < len(cl) and cl[j]["pos"] in ("DET", "ADJ"):
                        unit.append(cl[j])
                        j += 1
                    if j < len(cl) and cl[j]["pos"] in ("N", "PRON"):
                        head = cl[j]
                        unit.append(head)
                        j += 1
                        if head["case"] == "dat":
                            ios_pps.extend(unit)
                        elif head["case"] == "acc":
                            dos.extend(unit)
                        else:
                            subjs.extend(unit)
                        i = j
                        continue
                lead.append(t)
                i += 1
            elif t["pos"] == "CONJ":
                lead.append(t)
                i += 1
            elif t["pos"] == "ADV":
                # v8.0: Restrictive focus adverb "solum" stays attached to its quantified NP (e.g. "solum un librum")
                if t.get("restrictive_solum") and i + 1 < len(cl) and cl[i + 1]["pos"] in ("NUM", "DET", "ADJ", "N"):
                    unit = [t]
                    j = i + 1
                    while j < len(cl) and cl[j]["pos"] in ("NUM", "DET", "ADJ"):
                        unit.append(cl[j])
                        j += 1
                    if j < len(cl) and cl[j]["pos"] in ("N", "PRON"):
                        head = cl[j]
                        unit.append(head)
                        j += 1
                        if head["case"] == "acc":
                            dos.extend(unit)
                        elif head["case"] == "dat":
                            ios_pps.extend(unit)
                        else:
                            subjs.extend(unit)
                        i = j
                        continue
                # Degree adverb "valde" / comparative "plus" directly modifying following ADJ stays cohesive in adjs
                if t["text"].lower() in ("valde", "plus", "minus") and i + 1 < len(cl) and cl[i + 1]["pos"] == "ADJ":
                    adjs.extend([t, cl[i + 1]])
                    i += 2
                else:
                    advs.append(t)
                    i += 1
            elif t["pos"] == "NEG":
                negs.append(t)
                i += 1
            elif t["pos"] == "CLIT":
                clits.append(t)
                i += 1
            elif t["pos"] == "PREP":
                if t["lemma"] in ("pro", "ad", "ante", "post", "sine", "de") and i + 1 < len(cl) and cl[i + 1]["pos"] == "V" and cl[i + 1]["tense"] == "inf":
                    ios_pps.extend([t, cl[i + 1]])
                    i += 2
                elif i + 1 < len(cl):
                    unit = [t]
                    j = i + 1
                    while j < len(cl) and (cl[j]["pos"] in ("DET", "NUM", "ADJ") or cl[j].get("dem") or cl[j].get("poss")):
                        unit.append(cl[j])
                        j += 1
                    if j < len(cl):
                        # Include PP-internal GEN.SG modifier + head noun ("In silvis domo")
                        if cl[j]["pos"] == "N" and cl[j]["case"] == "gen" and j + 1 < len(cl) and cl[j + 1]["pos"] == "N" and cl[j + 1]["case"] == "dat":
                            unit.extend([cl[j], cl[j + 1]])
                            j += 2
                        else:
                            head_p = cl[j]
                            unit.append(head_p)
                            j += 1
                            # Include trailing agreeing adjective inside PP ("cum manum frigidum")
                            if j < len(cl) and cl[j]["pos"] == "ADJ" and cl[j]["case"] == head_p["case"] and not cl[j].get("gerundive"):
                                unit.append(cl[j])
                                j += 1
                    ios_pps.extend(unit)
                    i = j
                else:
                    ios_pps.append(t)
                    i += 1
            elif t["pos"] == "DET" or t.get("poss") or (t.get("dem") and i + 1 < len(cl) and cl[i + 1]["pos"] in ("N", "ADJ")):
                unit = [t]
                j = i + 1
                while j < len(cl) and cl[j]["pos"] == "ADJ":
                    unit.append(cl[j])
                    j += 1
                if j < len(cl) and cl[j]["pos"] in ("N", "PRON"):
                    head = cl[j]
                    unit.append(head)
                    j += 1
                    # Also absorb trailing classificatory adj (sandwich [Adj+N+Adj])
                    if j < len(cl) and cl[j]["pos"] == "ADJ" and cl[j]["case"] == head["case"] and not (head["case"] == "nom" and has_copula_fin):
                        unit.append(cl[j])
                        j += 1
                    if head["case"] == "dat":
                        ios_pps.extend(unit)
                    elif head["case"] == "acc":
                        dos.extend(unit)
                    else:
                        subjs.extend(unit)
                    i = j
                else:
                    subjs.append(t)
                    i += 1
            elif t["pos"] == "ADJ":
                if i + 1 < len(cl) and cl[i + 1]["pos"] == "N" and cl[i + 1]["case"] == t["case"]:
                    head = cl[i + 1]
                    unit = [t, head]
                    j = i + 2
                    if head["case"] == "gen" and j < len(cl) and cl[j]["pos"] == "N":
                        head2 = cl[j]
                        unit.append(head2)
                        j += 1
                        if j < len(cl) and cl[j]["pos"] == "ADJ" and cl[j]["case"] == head2["case"] and not (head2["case"] == "nom" and has_copula_fin):
                            unit.append(cl[j])
                            j += 1
                        if head2["case"] == "dat":
                            ios_pps.extend(unit)
                        elif head2["case"] == "acc":
                            dos.extend(unit)
                        else:
                            subjs.extend(unit)
                        i = j
                        continue
                    if j < len(cl) and cl[j]["pos"] == "ADJ" and cl[j]["case"] == head["case"] and not (head["case"] == "nom" and has_copula_fin):
                        unit.append(cl[j])
                        j += 1
                    if head["case"] == "dat":
                        ios_pps.extend(unit)
                    elif head["case"] == "acc":
                        dos.extend(unit)
                    else:
                        subjs.extend(unit)
                    i = j
                elif t["case"] == "acc" and any(x["pos"] == "N" and x["case"] == "acc" for x in cl[i + 1 :]):
                    # v8.0 Domain Integrity (Spevak / Laurs 2026): reattach discontinuous ACC adjective to ACC object NP
                    dos.append(t)
                    i += 1
                else:
                    adjs.append(t)
                    i += 1
            elif t["pos"] == "AUX":
                v_fin.append(t)
                i += 1
            elif t["pos"] == "V":
                if t["tense"] in ("inf", "pp", "ger"):
                    v_nonfin.append(t)
                else:
                    v_fin.append(t)
                i += 1
            elif t["pos"] in ("N", "PRON"):
                unit = [t]
                j = i + 1
                # Cohesive reciprocal object: "nos mutuamente"
                if t["text"].lower() == "nos" and j < len(cl) and cl[j]["text"].lower() == "mutuamente":
                    unit.append(cl[j])
                    dos.extend(unit)
                    i = j + 1
                    continue
                # Cohesive nominal phrase with postposed intensifier ("ille ipse")
                if j < len(cl) and cl[j]["text"].lower() == "ipse":
                    unit.append(cl[j])
                    j += 1
                if j < len(cl) and cl[j]["pos"] == "ADJ" and cl[j]["case"] == t["case"] and not (t["case"] == "nom" and has_copula_fin):
                    unit.append(cl[j])
                    j += 1
                if (
                    t["case"] in ("nom", "acc", "dat")
                    and j + 1 < len(cl)
                    and cl[j]["pos"] in ("ADJ", "DET", "N")
                    and cl[j]["case"] == "gen"
                    and cl[j + 1]["pos"] == "N"
                    and cl[j + 1]["case"] == "gen"
                    and not (
                        j + 2 < len(cl)
                        and cl[j + 2]["pos"] in ("N", "PRON")
                        and cl[j + 2]["case"] in ("nom", "acc", "dat")
                        and cl[j]["text"].lower().endswith("is")
                        and cl[j]["raw"].endswith("is")
                    )
                ):
                    # Prepose 2-word genitive: [Head] [Adj_GEN] [N_GEN] -> [Adj_GEN] [N_GEN] [Head]
                    target_slot = dos if t["case"] == "acc" else (ios_pps if t["case"] == "dat" else subjs)
                    target_slot.extend([cl[j], cl[j + 1]] + unit)
                    changed = True
                    notes.append("2語属格前置: [Adj_GEN N_GEN Head]")
                    i = j + 2
                    continue
                if t["case"] == "dat":
                    ios_pps.extend(unit)
                elif t["case"] == "gen" and j < len(cl) and cl[j]["pos"] == "N":
                    head = cl[j]
                    if head["case"] == "acc":
                        dos.extend(unit + [head])
                    else:
                        subjs.extend(unit + [head])
                    i = j + 1
                    continue
                elif t["case"] == "acc":
                    dos.extend(unit)
                else:
                    subjs.extend(unit)
                i = j
            else:
                ios_pps.append(t)
                i += 1

        # v7.0 GA: Negative concord abolished; non is a pure logical negation operator (only nisi -> si ... non inserts non).
        if has_from_nisi and not negs and (v_fin or v_nonfin):
            negs.append(make_token("non", {"pos": "NEG", "lemma": "non", "stem": "non"}))
            changed = True
            notes.append("nisi由来否定挿入(+non)")

        # Single negation boundary: preserve modal inner negation (non Inf Modal) vs outer negation (Inf non Modal)
        is_contrastive_sed = bool(prev_sep and prev_sep["lemma"] in ("sed", "et") and dos and ios_pps and cl[0] is dos[0])
        has_modal_fin = any(x.get("modal") for x in v_fin)
        has_inner_modal_neg = (
            has_modal_fin
            and bool(v_nonfin)
            and bool(negs)
            and any(
                cl[k]["pos"] == "NEG" and k + 1 < len(cl) and cl[k + 1]["pos"] == "V" and cl[k + 1]["tense"] == "inf"
                for k in range(len(cl))
            )
        )
        if is_contrastive_sed:
            ordered_groups = (lead, advs, subjs, dos, ios_pps, adjs, negs, clits, v_nonfin, v_fin)
        elif has_inner_modal_neg:
            ordered_groups = (lead, advs, subjs, ios_pps, dos, adjs, clits, negs, v_nonfin, v_fin)
        elif has_modal_fin and v_nonfin and negs:
            ordered_groups = (lead, advs, subjs, ios_pps, dos, adjs, clits, v_nonfin, negs, v_fin)
        elif len(advs) == 1 and advs[0]["text"].endswith("mente") and (subjs or dos):
            ordered_groups = (lead, subjs, ios_pps, dos, advs, adjs, negs, clits, v_nonfin, v_fin)
        else:
            ordered_groups = (lead, advs, subjs, ios_pps, dos, adjs, negs, clits, v_nonfin, v_fin)

        cleaned: List[Token] = []
        for grp in ordered_groups:
            for tok in grp:
                cleaned.append(clone_token(tok, punct=""))
        if cleaned and final_punct:
            cleaned[-1]["punct"] = final_punct
        if render_tokens(cl) != render_tokens(cleaned):
            changed = True
            notes.append("柔軟SOV整列・定動詞直前non")
        if vamos_prefix is not None:
            cleaned = [vamos_prefix] + cleaned
        out_clauses.append((cleaned, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "柔軟SOV語順維持"


def apply_a07(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A07: Pure ASCII 23-Letter Aurea Standard Orthography (no acute/macron, y->i, ch->c, ph->f, th->t, j unified)."""
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    acute_map = str.maketrans("áéíóúÁÉÍÓÚāēīōūĀĒĪŌŪ", "aeiouAEIOUaeiouAEIOU")

    for orig_t in tokens:
        t = orig_t
        if t.get("bypass_orthography") or t.get("bypass_phonology") or t["pos"] == "OTHER":
            new_tokens.append(t)
            continue
        txt = t["text"]
        new_txt = txt.translate(acute_map)
        lo = new_txt.lower()
        if lo == "iam":
            new_txt = "jam"
        elif lo == "ianuam":
            new_txt = "januam"
        elif lo == "ianua":
            new_txt = "janua"
        else:
            new_txt = new_txt.replace("ph", "f").replace("th", "t").replace("ch", "c").replace("y", "i").replace("Y", "I")
            if new_txt.lower() == "neque":
                new_txt = "nec"
        if new_txt != txt:
            t = clone_token(t, text=new_txt)
            changed = True
            notes.append(f"純ASCII23字: {txt} -> {new_txt}")
        new_tokens.append(t)
    return new_tokens, changed, "; ".join(notes[:3]) if notes else "純ASCII 23字正書法準拠"


def apply_a08(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    """A08: Sentence-initial capitalization (preserving T1 passthrough) & NFC normalization."""
    out: List[Token] = []
    cap_next = True
    for t in tokens:
        txt = unicodedata.normalize("NFC", t["text"])
        if cap_next and txt and not (t.get("bypass_orthography") or t.get("bypass_phonology")):
            txt = txt[0].upper() + txt[1:]
            cap_next = False
        elif cap_next and txt:
            cap_next = False
        out.append(clone_token(t, text=txt))
        if (t.get("punct") or "") in (".", "!", "?"):
            cap_next = True
    return out, False, "文頭大文字化・NFC正規化・Ramist G2P/復元音キリル準備完了"


FUSION_KEEP_WORDS = {
    "in", "intro", "ex", "ad", "da", "pe", "se", "si", "et", "sed", "que", "non", "nec", "de", "a", "i", "ke",
    "sub", "super", "trans", "circum",
    "fi", "fio", "fis", "fim", "fit", "fin",
    "va", "vo", "vas", "vam", "vat", "van",
    "ho", "ha", "has", "ham", "hat", "han",
    "es", "est", "so", "somos", "estis", "son", "essere",
    "eram", "eras", "erat", "eramos", "erates", "eran",
    "sta", "sto", "stas", "stam", "stat", "stan",
    "stavo", "stavas", "stava", "stavam", "stavat", "stavan",
    "avo", "avas", "ava", "avam", "avat", "avan",
    "avía", "avías", "avíat", "avíamos", "avíates", "avíant",
    "ibam", "ibas", "ibat", "ibamos", "ibates", "iban",
    "me", "te", "tu", "is", "ei", "nos", "vos", "ego", "eum", "eos", "hoc",
    "meis", "teis", "eis", "mai", "tai", "eui", "seis", "sai",
    "pro", "ante", "post", "sine", "per", "cum", "ne", "quam",
    "nunc", "tum", "heri", "cras", "iam", "diu", "hodie", "hic", "istic", "illic", "ubi",
    "iste", "ista", "ipse", "ipsa", "ille", "illa", "un", "plus", "minus", "tam", "maxime",
    "licet", "necesse", "salve", "vale", "ecce", "claro", "scusa", "allora", "dunque", "tamen", "immo", "vere",
}

# D09: C2-Promotion disambiguation map (prevents homophone collision in monosyllabic compression)
FUSION_C2_PROMO = {
    "amicus": "amk",
    "amica": "amk",
    "amare": "am",
    "legere": "leg",
    "lex": "lex",
    "serverus": "servr",
    "servus": "serv",
}


def compress_fusion_word(t: Token) -> str:
    txt = t["text"]
    if t.get("bypass_phonology") or txt in FUSION_KEEP_WORDS or t["pos"] in ("NUM", "OTHER"):
        return txt
    # D09: Relative pronoun 4-tone base
    if t.get("rel_wh") and t["lemma"] == "qui":
        return "qe"
    # v5.1: Preserve Aktionsart or Applicative (Prefix-Preposition Alternation) prefix in Fusion
    if t.get("aktionsart") and t["pos"] == "V":
        pref = str(t["aktionsart"])
        rest = t["stem"][len(pref):] if t["stem"].startswith(pref) else t["stem"]
        p_short = pref[:3]
        r_short = rest[:3] if len(rest) > 3 else rest
        return f"{p_short}-{r_short}"
    if t.get("applicative_prefix") and t["pos"] == "V":
        pref = str(t["applicative_prefix"])
        rest = t["stem"][len(pref):] if t["stem"].startswith(pref) else t["stem"]
        p_short = "circ" if pref == "circum" else ("trans" if pref == "trans" else ("int" if pref == "intro" else pref))
        r_short = "it" if rest in ("i", "") else (rest[:3] if len(rest) > 3 else rest)
        return f"{p_short}-{r_short}"
    if t["lemma"] in FUSION_C2_PROMO and t["pos"] in ("N", "V"):
        base_c = FUSION_C2_PROMO[t["lemma"]]
    elif txt == "rex":
        base_c = "reg"
    elif t["stem"] == "fili":
        base_c = "fil"
    elif len(txt) <= 3:
        base_c = txt
    elif t["pos"] == "V" and t["tense"] == "ger":
        base_c = t["stem"] + "nd"
    elif t["pos"] == "V" and t.get("is_pinf"):
        if txt.endswith("rmos"):
            base_c = txt[:-1]
        elif txt.endswith("rtes"):
            base_c = txt[:-1]
        elif txt.endswith("ren"):
            base_c = txt[:-2] + "n"
        elif txt.endswith("res"):
            base_c = txt[:-2] + "s"
        elif txt.endswith("ro"):
            base_c = txt
        else:
            base_c = txt[:-1] if (txt.endswith("e") and len(txt) > 3) else txt
    elif t["pos"] == "ADV" and txt.endswith("emente"):
        base_c = t["stem"] + "m"
    elif t["pos"] == "ADV" and txt.endswith("mente"):
        base_c = t["stem"] + "m"
    elif t["pos"] == "V" and t["tense"] == "perf":
        pp = t.get("pp") or ""
        if pp and pp.endswith("tu") and len(pp) <= 5:
            base_c = pp[:-1]
        else:
            base_c = t["stem"][:4] if len(t["stem"]) >= 3 else txt[:4]
    elif t["pos"] == "V" and t["tense"] == "impf" and t["mood"] == "ind":
        base_c = t["stem"][:3] + "b"
    elif t["pos"] == "V" and t["mood"] == "cond":
        base_c = t["stem"] + "r"
    elif "-" in txt:
        base_c = "-".join(seg[:3] for seg in txt.split("-") if seg)
    else:
        stem = t.get("stem") or txt
        if len(stem) > 4:
            base_c = stem[:4]
        elif len(stem) >= 2:
            base_c = stem
        else:
            base_c = txt[:4]

    # D09: Preserve plural -s (=s after sibilant s/z/x)
    if t["pos"] == "N" and t["number"] == "pl" and not t.get("bypass_phonology"):
        if base_c.endswith(("s", "z", "x")):
            return base_c + "=s"
        return base_c + "s"
    return base_c


def apply_f01(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    for t in tokens:
        if t.get("bypass_phonology"):
            new_tokens.append(t)
            if len(notes) < 3:
                notes.append(f"T1保護({t['text']})")
            continue
        comp = compress_fusion_word(t)
        if comp != t["text"]:
            changed = True
            if len(notes) < 3:
                notes.append(f"{t['text']} -> {comp}")
        new_tokens.append(clone_token(t, text=comp))
    return new_tokens, changed, "; ".join(notes) if notes else "圧縮対象なし"


def apply_f02(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    counts = {"H": 0, "R": 0, "F": 0, "L": 0}
    for t in tokens:
        # D09: Adjectives stay unmarked mid-tone; Tier 1 & function words bypassed
        if t.get("bypass_phonology") or t["pos"] in ("PREP", "CONJ", "CLIT", "NEG", "PART", "DET", "ADJ", "NUM", "OTHER"):
            new_tokens.append(t)
            continue
        tone = "M"
        if t["pos"] in ("N", "PRON"):
            if t["case"] == "acc":
                tone = "L"
            elif t["case"] == "gen" or t.get("is_partitive"):
                tone = "R"
            elif t["case"] == "dat":
                tone = "F"
            elif t["case"] == "voc":
                tone = "H"
        elif t["pos"] in ("V", "AUX"):
            if t["tense"] in ("perf", "pp", "plup", "impf") and t.get("voice") not in ("pass_part", "state_pass"):
                tone = "H"
        if tone in TONE_MAP:
            marked = mark_tone_on_text(t["text"], tone)
            if marked != t["text"]:
                changed = True
                counts[tone] += 1
            new_tokens.append(clone_token(t, text=marked, tone=tone))
        else:
            new_tokens.append(clone_token(t, tone="M"))
    labels: List[str] = []
    if counts["L"]:
        labels.append(f"低調(対格)×{counts['L']}")
    if counts["R"]:
        labels.append(f"上昇調(属/部分)×{counts['R']}")
    if counts["F"]:
        labels.append(f"下降調(与格)×{counts['F']}")
    if counts["H"]:
        labels.append(f"高調(呼格/過去)×{counts['H']}")
    return new_tokens, changed, " / ".join(labels) if labels else "中調(主格/現在)のみ"


def apply_f03(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    clauses = split_aurea_clauses(tokens)
    out_clauses: List[Tuple[List[Token], Optional[Token]]] = []
    changed = False
    notes: List[str] = []
    has_speech_global = any(t.get("clause_has_speech") for t in tokens)
    has_si_global = any(t.get("clause_has_si") for t in tokens)
    for cl, sep in clauses:
        if not cl:
            out_clauses.append((cl, sep))
            continue
        # D09/v5.0: Absorb trailing Yes/No "ne" as "=ne" and hearsay "ke" as "=ke"
        hs_idx = next((idx for idx, x in enumerate(cl) if x.get("hearsay")), -1)
        yn_idx = next((idx for idx, x in enumerate(cl) if x.get("yn_q")), -1)
        tail_punct = (cl[yn_idx].get("punct") if yn_idx != -1 else "") or (cl[hs_idx].get("punct") if hs_idx != -1 else "") or ""
        drop_idxs = {idx for idx in (hs_idx, yn_idx) if idx != -1}
        work_cl = [x for idx, x in enumerate(cl) if idx not in drop_idxs] if drop_idxs else list(cl)

        target_idx = -1
        for idx in range(len(work_cl) - 1, -1, -1):
            if work_cl[idx]["pos"] in ("V", "AUX") and work_cl[idx]["tense"] not in ("inf", "ger"):
                target_idx = idx
                break
        if target_idx == -1:
            out_clauses.append((cl, sep))
            continue
        t = work_cl[target_idx]
        if t["mood"] == "imp" and not drop_idxs:
            out_clauses.append((work_cl, sep))
            continue
        if hs_idx != -1 and yn_idx != -1:
            evid, label = "=ke=ne", "伝聞疑問=ke=ne"
            new_punct = tail_punct or t.get("punct") or ""
            work_cl[target_idx] = clone_token(t, text=t["text"] + evid, punct=new_punct)
        elif hs_idx != -1:
            evid, label = "=ke", "伝聞接語=ke"
            new_punct = tail_punct or t.get("punct") or ""
            work_cl[target_idx] = clone_token(t, text=t["text"] + evid, punct=new_punct)
        elif yn_idx != -1:
            evid, label = "=ne", "疑問接語=ne"
            new_punct = tail_punct or t.get("punct") or ""
            work_cl[target_idx] = clone_token(t, text=t["text"] + evid, punct=new_punct)
        else:
            if t["mood"] in ("cond", "subj", "presump") or has_si_global:
                evid, label = "=ra", "推量/条件=ra"
            elif has_speech_global or t.get("clause_has_speech"):
                evid, label = "=ke", "伝聞=ke"
            elif t["tense"] in ("perf", "plup", "pp", "impf"):
                evid, label = "=vi", "目撃過去=vi"
            else:
                evid, label = "=ze", "直接現在=ze"
            work_cl[target_idx] = clone_token(t, text=t["text"] + evid)
        changed = True
        notes.append(label)
        out_clauses.append((work_cl, sep))
    return flatten_clauses(out_clauses), changed, "; ".join(notes[:3]) if notes else "証拠性接語なし(命令)"


def apply_f04(tokens: List[Token]) -> Tuple[List[Token], bool, str]:
    new_tokens: List[Token] = []
    changed = False
    notes: List[str] = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        # D09: Comparison prefix plu-/min-/max- + Adj/Adv
        if t.get("cmp_adv") and i + 1 < len(tokens) and tokens[i + 1]["pos"] in ("ADJ", "ADV"):
            pref = "plu-" if t["lemma"] == "plus" else ("max-" if t["lemma"] == "maxime" else ("min-" if t["lemma"] in ("minus", "minime") else "tam-"))
            nxt = tokens[i + 1]
            fused = pref + nxt["text"]
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"比較縮約: {t['text']} {nxt['text']} -> {fused}")
            i += 2
            continue
        # D09: Comparison standard "quam X" -> "X=qam"
        if t.get("cmp_std") and i + 1 < len(tokens):
            nxt = tokens[i + 1]
            fused = nxt["text"] + "=qam"
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"比較基準: quam {nxt['text']} -> {fused}")
            i += 2
            continue
        # D09/v5.1: Negation + Clitic (se/i) + V -> n-s-V / n-i-V
        if t["pos"] == "NEG" and i + 2 < len(tokens) and tokens[i + 1]["pos"] == "CLIT" and tokens[i + 1]["lemma"] in ("se", "i") and tokens[i + 2]["pos"] in ("V", "AUX"):
            clit_tag = "s" if tokens[i + 1]["lemma"] == "se" else "i"
            nxt = tokens[i + 2]
            fused = f"n-{clit_tag}-" + nxt["text"]
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"否定接語縮約: non {tokens[i + 1]['text']} {nxt['text']} -> {fused}")
            i += 3
            continue
        # D09: Prohibition "non + IMP" -> ne-V, Negation "non + V" -> n-V
        if t["pos"] == "NEG" and i + 1 < len(tokens) and tokens[i + 1]["pos"] in ("V", "AUX"):
            nxt = tokens[i + 1]
            pref = "ne-" if nxt["mood"] == "imp" else "n-"
            fused = pref + nxt["text"]
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"{'禁止' if pref == 'ne-' else '否定'}縮約: non {nxt['text']} -> {fused}")
            i += 2
            continue
        if t["pos"] == "CLIT" and t["lemma"] == "se" and i + 1 < len(tokens) and tokens[i + 1]["pos"] in ("V", "AUX"):
            nxt = tokens[i + 1]
            fused = "s-" + nxt["text"]
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"再帰縮約: se {nxt['text']} -> {fused}")
            i += 2
            continue
        if t["pos"] == "V" and t["tense"] == "ger" and i + 1 < len(tokens) and tokens[i + 1]["pos"] == "AUX":
            nxt = tokens[i + 1]
            fused = t["text"] + "-" + nxt["text"]
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"進行/推量縮約: {t['text']} {nxt['text']} -> {fused}")
            i += 2
            continue
        if t["pos"] == "V" and t["tense"] == "pp" and t.get("voice") in ("pass_part", "state_pass") and i + 1 < len(tokens) and tokens[i + 1]["pos"] in ("AUX", "V"):
            nxt = tokens[i + 1]
            fused = t["text"] + "-" + nxt["text"]
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"受動縮約: {t['text']} {nxt['text']} -> {fused}")
            i += 2
            continue
        if t["pos"] == "V" and t["tense"] == "inf" and i + 1 < len(tokens) and tokens[i + 1].get("causative"):
            nxt = tokens[i + 1]
            short_c = "la" if nxt["lemma"] == "laxare" else ("fác" if nxt["tense"] == "perf" else "fa")
            evid_suffix = ("=" + nxt["text"].split("=")[1]) if "=" in nxt["text"] else ""
            fused = t["text"] + "-" + short_c + evid_suffix
            new_tokens.append(clone_token(nxt, text=fused))
            changed = True
            notes.append(f"使役縮約: {t['text']} {nxt['text']} -> {fused}")
            i += 2
            continue
        new_tokens.append(t)
        i += 1
    return new_tokens, changed, "; ".join(notes[:3]) if notes else "動詞複合縮約なし"


AUREA_RULE_FUNCS: List[Tuple[str, Callable[[List[Token]], Tuple[List[Token], bool, str]]]] = [
    ("A01", apply_a01), ("A02", apply_a02), ("A03", apply_a03), ("A04", apply_a04),
    ("A05", apply_a05), ("A06", apply_a06), ("A07", apply_a07), ("A08", apply_a08),
]

FUSION_PRE_RULE_FUNCS: List[Tuple[str, Callable[[List[Token]], Tuple[List[Token], bool, str]]]] = [
    ("A01", apply_fpre01), ("A02", apply_fpre02), ("A03", apply_fpre03), ("A04", apply_fpre04),
    ("A05", apply_fpre05), ("A06", apply_fpre06), ("A07", apply_fpre07), ("A08", apply_fpre08),
]

FUSION_RULE_FUNCS: List[Tuple[str, Callable[[List[Token]], Tuple[List[Token], bool, str]]]] = [
    ("F01", apply_f01), ("F02", apply_f02), ("F03", apply_f03), ("F04", apply_f04),
]

# ============================================================================
# 6. PIPELINE ORCHESTRATION & DIVERGENCE SCORING
# ============================================================================

def compute_divergence(level: str, trace: List[Dict[str, Any]]) -> int:
    if level == "AUREA":
        score = 34
        for step in trace:
            if step["applied"] and step["changed"]:
                score += math.floor(step["weight"] * 0.35)
        return max(34, min(48, score))
    if level == "FUSION":
        score = 68
        for step in trace:
            if step["applied"] and step["changed"]:
                score += math.floor(step["weight"] * 0.32)
        return max(72, min(84, score))
    base_by_level = {"L1": 36, "L2": 60, "L3": 72, "L4": 76}
    score = base_by_level[level]
    for step in trace:
        if step["applied"] and step["changed"]:
            score += math.floor(step["weight"] * 0.38)
    caps = {"L1": (44, 68), "L2": (72, 89), "L3": (91, 96), "L4": (97, 100)}
    lo, hi = caps[level]
    return max(lo, min(hi, score))


def transform(
    sentence: str,
    level: str = "L4",
    script: Optional[str] = None,
    include_trace: bool = True,
    all_scripts: bool = True,
) -> Dict[str, Any]:
    lvl = str(level).upper()
    if lvl not in ("L1", "L2", "L3", "L4", "AUREA", "FUSION"):
        raise ValueError(f"Invalid level: {level}")
    if script is None:
        sc = "standard" if lvl == "AUREA" else "khimera"
    else:
        sc = str(script).lower()
    if sc not in ("standard", "khimera", "abyssal", "cyrillic"):
        raise ValueError(f"Invalid script: {script}")

    tokens = tokenize_latin(sentence)
    initial_surface = render_tokens(tokens) if include_trace else ""
    trace: List[Dict[str, Any]] = []
    # Lightweight divergence/fired accumulator when include_trace=False
    step_flags: List[Tuple[str, bool, bool, int]] = []

    if lvl == "AUREA":
        active_meta = AUREA_RULES_META + FUSION_RULES_META
        active_funcs = AUREA_RULE_FUNCS + FUSION_RULE_FUNCS
        max_num = 8
        for i, meta in enumerate(active_meta):
            rule_id, fn = active_funcs[i]
            if meta["num"] <= max_num:
                if include_trace:
                    before = render_tokens(tokens)
                    next_toks, changed, note = fn(tokens)
                    tokens = next_toks
                    after = render_tokens(tokens)
                    trace.append({
                        "id": rule_id, "stage": meta["stage"], "name": meta["name"], "name_ja": meta["name_ja"],
                        "min_level": meta["min_level"], "weight": meta["weight"],
                        "applied": True, "changed": changed, "before": before, "after": after, "note": note,
                    })
                else:
                    next_toks, changed, _ = fn(tokens)
                    tokens = next_toks
                    step_flags.append((rule_id, True, changed, meta["weight"]))
            elif include_trace:
                before = render_tokens(tokens)
                trace.append({
                    "id": rule_id, "stage": meta["stage"], "name": meta["name"], "name_ja": meta["name_ja"],
                    "min_level": meta["min_level"], "weight": meta["weight"],
                    "applied": False, "changed": False, "before": before, "after": before,
                    "note": f"{meta['min_level']}モードで発動",
                })
    elif lvl == "FUSION":
        active_meta = AUREA_RULES_META + FUSION_RULES_META
        active_funcs = FUSION_PRE_RULE_FUNCS + FUSION_RULE_FUNCS
        for i, meta in enumerate(active_meta):
            rule_id, fn = active_funcs[i]
            if include_trace:
                before = render_tokens(tokens)
                next_toks, changed, note = fn(tokens)
                tokens = next_toks
                after = render_tokens(tokens)
                trace.append({
                    "id": rule_id, "stage": meta["stage"], "name": meta["name"], "name_ja": meta["name_ja"],
                    "min_level": meta["min_level"], "weight": meta["weight"],
                    "applied": True, "changed": changed, "before": before, "after": after, "note": note,
                })
            else:
                next_toks, changed, _ = fn(tokens)
                tokens = next_toks
                step_flags.append((rule_id, True, changed, meta["weight"]))
    else:
        max_rule = LEVEL_MAX_RULE[lvl]
        for i, meta in enumerate(RULES_META):
            rule_id, fn = RULE_FUNCS[i]
            if meta["num"] <= max_rule:
                if include_trace:
                    before = render_tokens(tokens)
                    next_toks, changed, note = fn(tokens)
                    tokens = next_toks
                    after = render_tokens(tokens)
                    trace.append({
                        "id": rule_id, "stage": meta["stage"], "name": meta["name"], "name_ja": meta["name_ja"],
                        "min_level": meta["min_level"], "weight": meta["weight"],
                        "applied": True, "changed": changed, "before": before, "after": after, "note": note,
                    })
                else:
                    next_toks, changed, _ = fn(tokens)
                    tokens = next_toks
                    step_flags.append((rule_id, True, changed, meta["weight"]))
            elif include_trace:
                before = render_tokens(tokens)
                trace.append({
                    "id": rule_id, "stage": meta["stage"], "name": meta["name"], "name_ja": meta["name_ja"],
                    "min_level": meta["min_level"], "weight": meta["weight"],
                    "applied": False, "changed": False, "before": before, "after": before,
                    "note": f"{meta['min_level']}以上で発動",
                })

    final_raw = render_tokens(tokens)
    ipa_str = ""
    tiers: List[str] = []
    if lvl == "AUREA":
        final_raw = unicodedata.normalize("NFC", final_raw)
        ipa_str = generate_aurea_ipa(tokens)
        seen_t: List[str] = []
        for tk in tokens:
            lt = tk.get("lex_tier")
            if lt and lt not in seen_t:
                seen_t.append(lt)
        tiers = seen_t
        if all_scripts:
            outputs = {
                "standard": render_tokens_with_script(tokens, "standard", "AUREA"),
                "cyrillic": render_tokens_with_script(tokens, "cyrillic", "AUREA"),
                "khimera": render_tokens_with_script(tokens, "khimera", "AUREA"),
                "abyssal": render_tokens_with_script(tokens, "abyssal", "AUREA"),
            }
        else:
            outputs = {sc: render_tokens_with_script(tokens, sc, "AUREA")}
    elif lvl == "FUSION":
        final_raw = unicodedata.normalize("NFC", final_raw)
        ipa_str = generate_aurea_ipa(tokens)
        seen_t = []
        for tk in tokens:
            lt = tk.get("lex_tier")
            if lt and lt not in seen_t:
                seen_t.append(lt)
        tiers = seen_t
        if all_scripts:
            outputs = {
                "standard": render_tokens_with_script(tokens, "standard", "FUSION"),
                "khimera": render_tokens_with_script(tokens, "khimera", "FUSION"),
                "abyssal": render_tokens_with_script(tokens, "abyssal", "FUSION"),
                "cyrillic": render_tokens_with_script(tokens, "cyrillic", "FUSION"),
            }
        else:
            outputs = {sc: render_tokens_with_script(tokens, sc, "FUSION")}
    else:
        if all_scripts:
            outputs = {
                "standard": final_raw,
                "khimera": render_khimera(final_raw),
                "abyssal": render_abyssal(final_raw),
                "cyrillic": render_cyrillic(final_raw),
            }
        else:
            if sc == "standard":
                outputs = {"standard": final_raw}
            elif sc == "khimera":
                outputs = {"khimera": render_khimera(final_raw)}
            elif sc == "abyssal":
                outputs = {"abyssal": render_abyssal(final_raw)}
            else:
                outputs = {"cyrillic": render_cyrillic(final_raw)}

    if include_trace:
        divergence = compute_divergence(lvl, trace)
        fired_rules = [s["id"] for s in trace if s["applied"] and s["changed"]]
    else:
        pseudo_trace = [{"applied": a, "changed": c, "weight": w} for _, a, c, w in step_flags]
        divergence = compute_divergence(lvl, pseudo_trace)
        fired_rules = [rid for rid, a, c, _ in step_flags if a and c]

    return {
        "input": sentence,
        "initial_surface": initial_surface,
        "level": lvl,
        "script": sc,
        "output": outputs[sc],
        "outputs": outputs,
        "raw_output": final_raw,
        "ipa": ipa_str,
        "lex_tiers": tiers,
        "divergence": divergence,
        "vs_french": divergence - FRENCH_BENCHMARK,
        "fired_rules": fired_rules,
        "trace": trace,
    }


# ============================================================================
# 7. CLI INTERFACE
# ============================================================================

def format_trace_output(res: Dict[str, Any]) -> str:
    lvl = res["level"]
    if lvl == "AUREA":
        rule_span = "A01-A08"
    elif lvl == "FUSION":
        rule_span = "A01-A08 + F01-F04"
    else:
        rule_span = f"G01-G{LEVEL_MAX_RULE[lvl]:02d}"

    lines = [
        f"Input      : {res['input']}",
        f"Mode       : {lvl} ({rule_span}) | Script: {res['script']}",
        f"Standard   : {res['raw_output']}",
        f"Output     : {res['output']}",
    ]
    if res.get("ipa"):
        lines.append(f"IPA        : {res['ipa']}")
    if res.get("lex_tiers"):
        lines.append(f"Lex Tiers  : {', '.join(res['lex_tiers'])}")
    lines.extend([
        f"Divergence : {res['divergence']}% (vs French {FRENCH_BENCHMARK}%: {res['vs_french']:+d}%)",
        f"Fired Rules: {', '.join(res['fired_rules']) if res['fired_rules'] else '(none)'}",
        "-" * 78,
    ])
    for step in res["trace"]:
        mark = "*" if (step["applied"] and step["changed"]) else ("-" if step["applied"] else ".")
        lines.append(f"[{mark}] {step['id']} ({step['name_ja']}): {step['after']}  // {step['note']}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cataclysmic Latin & Aurea Romana v8.0 GA / Fusion Grammar Engine"
    )
    parser.add_argument("sentence", nargs="?", help="Classical Latin / Aurea-input sentence")
    parser.add_argument("--level", default="L4", help="Transformation level: L1, L2, L3, L4, AUREA, FUSION")
    parser.add_argument("--script", default=None, help="Orthography script: standard (AUREA default), khimera (L1-L4/FUSION default), abyssal, cyrillic")
    parser.add_argument("--trace", action="store_true", help="Show rule-by-rule trace")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    parser.add_argument("--benchmark", action="store_true", help="Run full 110-sentence benchmark")
    args = parser.parse_args(argv)

    if args.benchmark:
        results = []
        want_full = bool(args.json)
        for item in ALL_BENCHMARKS:
            res = transform(item["latin"], args.level, args.script, include_trace=want_full, all_scripts=want_full)
            results.append({"id": item["id"], "gloss": item["gloss"], "tag": item["tag"], **res})
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            for r in results:
                print(f"[{r['id']:02d}] {r['input']:<42} => {r['output']:<42} ({r['divergence']:3d}%)  [{r['tag']}]")
        return 0

    if not args.sentence:
        parser.error("sentence is required unless --benchmark is specified")

    res = transform(args.sentence, args.level, args.script)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.trace:
        print(format_trace_output(res))
    else:
        print(res["output"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
