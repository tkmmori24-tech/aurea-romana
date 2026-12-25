#!/usr/bin/env python3
"""
Cataclysmic Romance Phonology Engine (Lạy Rhămęy / 破滅ロマンス語 変換エンジン)

古典・俗ラテン語から「本質（語源・強勢・形態対立・無例外音韻対応）は100%保存しつつ、
ガワ（発音IPA・綴り正書法）だけを規則的・破壊的・破滅的に魔改造する」決定論的音韻変換パイプライン。

5段階変換方程式:
    W_Cat = O_Cat ∘ E_Cat ∘ C_Cat ∘ V_Cat ∘ N_Cat(W_Lat)

破壊度レベル:
    L1: Proto-Western Romance (乖離度 ~25%: 伊・西相当)
    L2: Pan-Romance Fusion    (乖離度 ~55%: 仏・葡・羅の最凶法則を全合体)
    L3: Cataclysmic Standard  (乖離度 ~85%: +引き込み連鎖 +大母音回転 +メタフォニー +極限語末脱落)
    L4: Abyssal Singularity   (乖離度 ~95%: +声調発生 Tonogenesis + 終末子音圧縮)

正書法プロファイル (O_Cat):
    - khimera  : 異界ウラル＝スラヴ表音正書法 (高透明だがラテン語と完全に断絶した見た目)
    - abyssal  : 深淵ガロ＝ケルト歴史正書法 (脱落した子音・母音が黙字化石として堆積)
    - cyrillic : 旧ルーマニア＝スラヴ異文字転記 (歴史的実在性100%の完全異文字化)
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import re
import sys
import unicodedata
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# 内蔵古典ラテン語マクロン補完辞書（厳選30語＋名文・活用語彙）
# ユーザー入力にマクロンが無い場合でも正確な古典長短・強勢を復元する
# ---------------------------------------------------------------------------
MACRON_LEXICON: Dict[str, str] = {
    # 厳選コグネイト30語
    "petram": "petram",
    "terram": "terram",
    "novum": "novum",
    "novam": "novam",
    "novos": "novōs",
    "novas": "novās",
    "novi": "novī",
    "portam": "portam",
    "mare": "mare",
    "sitem": "sitem",
    "florem": "flōrem",
    "flores": "flōrēs",
    "gulam": "gulam",
    "lunam": "lūnam",
    "aurum": "aurum",
    "rotam": "rotam",
    "focum": "focum",
    "capram": "capram",
    "caelum": "caelum",
    "caelis": "caelīs",
    "gentem": "gentem",
    "filium": "fīlium",
    "ferrum": "ferrum",
    "vineam": "vīneam",
    "puteum": "puteum",
    "clavem": "clāvem",
    "oculum": "oculum",
    "noctem": "noctem",
    "lactem": "lactem",
    "coxam": "coxam",
    "pugnum": "pugnum",
    "septem": "septem",
    "somnum": "somnum",
    "pensare": "pēnsāre",
    "hominem": "hominem",
    "manum": "manum",
    # 追加基本語・テスト語・名文語彙
    "aquam": "aquam",
    "linguam": "linguam",
    "patrem": "patrem",
    "pater": "pater",
    "matrem": "mātrem",
    "fratrem": "frātrem",
    "vitam": "vītam",
    "amicum": "amīcum",
    "amici": "amīcī",
    "lupum": "lupum",
    "lupi": "lupī",
    "lupam": "lupam",
    "septimanam": "septimānam",
    "latinam": "latīnam",
    "romanam": "rōmānam",
    "vulgarem": "vulgārem",
    "bellum": "bellum",
    "bonum": "bonum",
    "bonam": "bonam",
    "boni": "bonī",
    "canem": "canem",
    "solem": "sōlem",
    "scholam": "scholam",
    "stellam": "stēllam",
    "telam": "tēlam",
    "caballum": "caballum",
    "caballos": "caballōs",
    "annum": "annum",
    "arborem": "arborem",
    "causam": "causam",
    "directum": "dīrēctum",
    "strictum": "strictum",
    "hospitalem": "hospitālem",
    "integrum": "integrum",
    "legalem": "lēgālem",
    "operam": "operam",
    "radium": "radium",
    "mutare": "mūtāre",
    "cantare": "cantāre",
    "dormire": "dormīre",
    "amare": "amāre",
    "amo": "amō",
    "amas": "amās",
    "amat": "amat",
    "amamus": "amāmus",
    "amatis": "amātis",
    "amant": "amant",
    "venio": "veniō",
    "venis": "venīs",
    "venit": "venit",
    "venimus": "venīmus",
    "venitis": "venītis",
    "veniunt": "veniunt",
    "possum": "possum",
    "potes": "potes",
    "potest": "potest",
    "possumus": "possumus",
    "potestis": "potestis",
    "possunt": "possunt",
    # 名文語彙
    "veni": "vēnī",
    "vidi": "vīdī",
    "vici": "vīcī",
    "alea": "ālea",
    "iacta": "iacta",
    "jacta": "iacta",
    "est": "est",
    "cogito": "cōgitō",
    "ergo": "ergō",
    "sum": "sum",
    "carpe": "carpe",
    "diem": "diem",
    "quam": "quam",
    "minimum": "minimum",
    "credula": "crēdula",
    "postero": "posterō",
    "gallia": "gallia",
    "omnis": "omnis",
    "divisa": "dīvīsa",
    "in": "in",
    "partes": "partēs",
    "tres": "trēs",
    "noster": "noster",
    "qui": "quī",
    "es": "es",
    "sanctificetur": "sānctificētur",
    "nomen": "nōmen",
    "tuum": "tuum",
    "adveniat": "adveniat",
    "regnum": "rēgnum",
    "fiat": "fīat",
    "voluntas": "voluntās",
    "tua": "tua",
    "sicut": "sīcut",
    "caelo": "caelō",
    "et": "et",
    "terra": "terra",
    "panem": "pānem",
    "nostrum": "nostrum",
    "cotidianum": "cotīdiānum",
    "da": "dā",
    "nobis": "nōbīs",
    "hodie": "hodiē",
    "amor": "amor",
    "omnia": "omnia",
    "vincit": "vincit",
    "tempus": "tempus",
    "fugit": "fugit",
    "memento": "mementō",
    "mori": "morī",
    "veritas": "vēritās",
    "lux": "lūx",
    "mundi": "mundī",
    "deus": "deus",
    "rex": "rēx",
    "regem": "rēgem",
    "corpus": "corpus",
    "cor": "cor",
    "ignis": "ignis",
    "ventus": "ventus",
    "sanguinem": "sanguinem",
    "gladium": "gladium",
}

VOWELS_RAW = set("aeiouāēīōūăĕĭŏŭ")
LONG_VOWELS = set("āēīōū")
SHORT_VOWELS = set("aeiouăĕĭŏŭ")
OBSTRUENTS = {"p", "b", "t", "d", "k", "g", "f"}
LIQUIDS = {"r", "l"}


@dataclasses.dataclass
class TraceStep:
    rule_id: str
    phase: str
    name: str
    before: str
    after: str
    note: str


@dataclasses.dataclass
class Syllable:
    onset: str
    nucleus: str
    coda: str
    stressed: bool = False
    is_open: bool = True
    orig_nucleus: str = ""
    yod_blocked: bool = False
    nasal: bool = False
    metaphony: str = ""  # "", "i", "u", "a"
    tone: str = ""       # "", "H", "F", "R", "L" (L4 only)

    def render(self) -> str:
        mark = "ˈ" if self.stressed else ""
        return f"{mark}{self.onset}{self.nucleus}{self.coda}"


@dataclasses.dataclass
class TransformResult:
    input_word: str
    normalized_latin: str
    level: int
    ipa: str
    compact: str
    khimera: str
    abyssal: str
    cyrillic: str
    divergence_pct: float
    orthographic_divergence_pct: float
    traces: List[TraceStep]
    fossil_skeleton: str
    metaphony_tag: str
    tone_tag: str

    def to_dict(self) -> dict:
        return {
            "input": self.input_word,
            "latin": self.normalized_latin,
            "level": self.level,
            "ipa": self.ipa,
            "compact": self.compact,
            "khimera": self.khimera,
            "abyssal": self.abyssal,
            "cyrillic": self.cyrillic,
            "divergence_pct": self.divergence_pct,
            "orthographic_divergence_pct": self.orthographic_divergence_pct,
            "fossil_skeleton": self.fossil_skeleton,
            "metaphony_tag": self.metaphony_tag,
            "tone_tag": self.tone_tag,
            "traces": [dataclasses.asdict(t) for t in self.traces],
        }


def strip_diacritics(s: str) -> str:
    nfd = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")


def levenshtein(a: str, b: str) -> int:
    if len(a) < len(b):
        return levenshtein(b, a)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr.append(min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


_NON_ALPHA_RE = re.compile(r"[^a-zA-Z\u00C0-\u024F\u0250-\u02AF\u0370-\u04FF]")
_AUTO_MACRON_SUFFIX_RULES: Tuple[Tuple[re.Pattern, str], ...] = tuple(
    (re.compile(pat), repl)
    for pat, repl in (
        (r"ationem$", "ātiōnem"),
        (r"tionem$", "tiōnem"),
        (r"tatem$", "tātem"),
        (r"arium$", "ārium"),
        (r"osum$", "ōsum"),
        (r"osam$", "ōsam"),
        (r"orem$", "ōrem"),
        (r"ores$", "ōrēs"),
        (r"orum$", "ōrum"),
        (r"arum$", "ārum"),
        (r"are$", "āre"),
        (r"ire$", "īre"),
        (r"imus$", "īmus"),
        (r"amus$", "āmus"),
        (r"atis$", "ātis"),
        (r"itis$", "ītis"),
        (r"anam$", "ānam"),
        (r"anum$", "ānum"),
        (r"inam$", "īnam"),
        (r"inum$", "īnum"),
        (r"alem$", "ālem"),
    )
)
_EUPHONY_FINAL_OBS_LIQ_RE = re.compile(r"([pkbtdfvɡx])[ʁɾrl]$")
_EUPHONY_FINAL_DL_RE = re.compile(r"([d])[l]$")
_EUPHONY_INIT_XR_RE = re.compile(r"^([ˈ]?)x[ʁɾr]")
_EUPHONY_INIT_SR_RE = re.compile(r"^([ˈ]?)s[ʁɾr]")
_EUPHONY_DUP_FRIC_RE = re.compile(r"([ʃʒθðxçfw])\1+")
_IPA_DUP_FRIC_RE = re.compile(r"([ʃʒθðxʁçfw])\1+")
_VOWEL_RUN_RE = re.compile(r"[aeiouāēīōūăĕĭŏŭ]+")
_SENT_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿĀ-ž]+|[^A-Za-zÀ-ÖØ-öø-ÿĀ-ž]+")
_WORD_ONLY_RE = re.compile(r"^[A-Za-zÀ-ÖØ-öø-ÿĀ-ž]+$")

_EUPHONY_CLUSTER_FIXES: Tuple[Tuple[str, str], ...] = (
    ("ðʃ", "ʃ"), ("fʃ", "ʃ"), ("dʒʃ", "ʃ"), ("ʃθ", "ʃ"), ("sθ", "ʃ"),
    ("ɡd", "d"), ("ɡt", "t"), ("ft", "f"), ("nm", "m"), ("ɲŋ", "ŋ"), ("mŋ", "ŋ"),
    ("ʁt", "t"), ("ʁb", "b"), ("ʁɡ", "ɡ"), ("ʁp", "p"), ("ʁd", "d"), ("ʁk", "k"),
    ("ʁm", "m"), ("ʁn", "n"), ("ʁv", "v"), ("ʁf", "f"), ("ʁs", "s"), ("ʁʃ", "ʃ"),
    ("wʁ", "w"), ("wɾ", "w"), ("dʒj", "dʒ"), ("ʃtʁ", "ʃt"),
    ("ʁ", "ɾ"),
    ("ʎɥ", "ʎ"), ("ʎw", "ʎ"),
    ("ø̃w", "ø̃"), ("ɨ̃w", "ɨ̃"), ("əw", "o"), ("øw", "ø"),
)

_TONE_SYM_PAIRS: Tuple[Tuple[str, str], ...] = (
    ("˥˩", "F"), ("˧˥", "R"), ("˩˥", "R"), ("˥", "H"), ("˨", "L"), ("˩", "L"),
)

_NASAL_MAP: Dict[str, str] = {
    "a": "ã",
    "ɔ": "ɔ̃",
    "e": "ẽ",
    "ɛ": "ɛ̃",
    "i": "ĩ",
    "ɨ": "ɨ̃",
    "o": "ɔ̃",
    "u": "ũ",
    "ø": "ø̃",
    "ej": "ẽj",
    "aj": "ãj",
    "wa": "wã",
    "ja": "jã",
    "ji": "jĩ",
    "ɥi": "ɥĩ",
    "øw": "ø̃w",
    "əw": "ɨ̃w",
    "wœ": "wø̃",
}

_DRAG_MAP: Dict[str, str] = {
    "p": "f",
    "t": "s",
    "k": "x",
    "b": "p",
    "d": "t",
    "ɡ": "k",
    "v": "b",
    "r": "ʁ",
}


def compute_divergence(src: str, dst: str) -> float:
    s1 = _NON_ALPHA_RE.sub("", strip_diacritics(src.lower()))
    s2 = _NON_ALPHA_RE.sub("", strip_diacritics(dst.lower()))
    if not s1 and not s2:
        return 0.0
    dist = levenshtein(s1, s2)
    denom = max(len(s1), len(s2), 1)
    return round(min(100.0, (dist / denom) * 100.0), 1)


def _auto_macron(word: str) -> str:
    w = word.lower().strip()
    if any(c in LONG_VOWELS or c in "ăĕĭŏŭ" for c in w):
        return w
    if w in MACRON_LEXICON:
        return MACRON_LEXICON[w]
    # 規則的接尾辞の長母音補完
    for rx, repl in _AUTO_MACRON_SUFFIX_RULES:
        new_w, cnt = rx.subn(repl, w)
        if cnt:
            return new_w
    return w


def _tokenize_latin(word: str) -> List[Tuple[str, str]]:
    """
    ラテン語文字列を (type, token) リストへ分解。type ∈ {"V", "C"}。
    二重母音 (ae, oe, au) や唇音化軟口蓋音 (qu, gu+V), x(ks) を正確に扱う。
    """
    w = word.lower()
    w = w.replace("ph", "f").replace("th", "t").replace("ch", "k").replace("y", "i")
    # 語頭 h- と語中 h 脱落（古典ラテン語末期）
    w = w.replace("h", "")
    tokens: List[Tuple[str, str]] = []
    i = 0
    n = len(w)
    while i < n:
        ch = w[i]
        # 二重母音
        if i + 1 < n and w[i : i + 2] in ("ae", "oe", "au"):
            tokens.append(("V", w[i : i + 2]))
            i += 2
            continue
        # qu / gu + V
        if i + 2 < n and w[i : i + 2] == "qu" and w[i + 2] in VOWELS_RAW:
            tokens.append(("C", "kʷ"))
            i += 2
            continue
        if i + 2 < n and w[i : i + 2] == "gu" and w[i + 2] in VOWELS_RAW:
            tokens.append(("C", "ɡʷ"))
            i += 2
            continue
        # x -> k + s
        if ch == "x":
            tokens.append(("C", "k"))
            tokens.append(("C", "s"))
            i += 1
            continue
        # j or 語頭/母音間 i + V -> j
        if ch == "j":
            tokens.append(("C", "j"))
            i += 1
            continue
        if ch == "i" and i + 1 < n and w[i + 1] in VOWELS_RAW:
            prev_is_v = bool(tokens) and tokens[-1][0] == "V"
            if i == 0 or prev_is_v:
                tokens.append(("C", "j"))
                i += 1
                continue
        if ch in VOWELS_RAW:
            tokens.append(("V", ch))
            i += 1
            continue
        if ch == "c":
            tokens.append(("C", "k"))
        elif ch == "g":
            tokens.append(("C", "ɡ"))
        elif ch == "v":
            tokens.append(("C", "v"))  # 語頭旧 v- と滑音 w を区別するため v を保持
        elif ch == "q":
            tokens.append(("C", "k"))
        elif ch.isalpha():
            tokens.append(("C", ch))
        i += 1
    return tokens


def _syllabify_and_stress(tokens: List[Tuple[str, str]]) -> List[Syllable]:
    """古典ラテン語の音節分割と次末音節の法則による強勢確定。"""
    vowel_indices = [idx for idx, (t, _) in enumerate(tokens) if t == "V"]
    if not vowel_indices:
        c_str = "".join(tok for _, tok in tokens)
        return [Syllable(onset=c_str, nucleus="", coda="", stressed=True, is_open=True)]

    sylls: List[Syllable] = []
    # 最初のオンセット
    first_v = vowel_indices[0]
    onset0 = "".join(tok for _, tok in tokens[:first_v])

    onsets = [onset0]
    codas: List[str] = []

    for vi in range(len(vowel_indices) - 1):
        start = vowel_indices[vi] + 1
        end = vowel_indices[vi + 1]
        cluster = [tok for _, tok in tokens[start:end]]
        if len(cluster) == 0:
            codas.append("")
            onsets.append("")
        elif len(cluster) == 1:
            codas.append("")
            onsets.append(cluster[0])
        elif len(cluster) == 2:
            c1, c2 = cluster
            if c1 in OBSTRUENTS and c2 in LIQUIDS:
                # muta cum liquida: 開音節維持 (pe.tram, ca.pram)
                codas.append("")
                onsets.append(c1 + c2)
            else:
                codas.append(c1)
                onsets.append(c2)
        else:
            # 3子音以上: 末尾2子が阻害音+流音ならそこをオンセットへ
            if cluster[-2] in OBSTRUENTS and cluster[-1] in LIQUIDS:
                codas.append("".join(cluster[:-2]))
                onsets.append(cluster[-2] + cluster[-1])
            else:
                codas.append("".join(cluster[:-1]))
                onsets.append(cluster[-1])

    # 最後のコーダ
    last_coda = "".join(tok for _, tok in tokens[vowel_indices[-1] + 1 :])
    codas.append(last_coda)

    for idx, v_pos in enumerate(vowel_indices):
        nuc = tokens[v_pos][1]
        is_open = (codas[idx] == "")
        sylls.append(
            Syllable(
                onset=onsets[idx],
                nucleus=nuc,
                coda=codas[idx],
                stressed=False,
                is_open=is_open,
                orig_nucleus=nuc,
            )
        )

    # 次末音節の法則 (Penultimate Law)
    n_syl = len(sylls)
    if n_syl == 1:
        sylls[0].stressed = True
    elif n_syl == 2:
        sylls[0].stressed = True
    else:
        penult = sylls[-2]
        is_heavy = (
            (not penult.is_open)
            or (penult.nucleus in LONG_VOWELS)
            or (len(penult.nucleus) == 2)
        )
        if is_heavy:
            sylls[-2].stressed = True
        else:
            sylls[-3].stressed = True

    return sylls


def _render_sylls(sylls: List[Syllable]) -> str:
    return ".".join(s.render() for s in sylls if s.onset or s.nucleus or s.coda)


def _apply_tonogenesis_l4(ipa: str, orig_final_marker: str) -> Tuple[str, str]:
    """
    R13b (Level 4): 本格的 Tonogenesis（語頭有声性レジスター × 語末阻害音脱落）
    中国語・ベトナム語と同じ原理で4声調を生成する：
      - 語末無声摩擦音 (-ʃ, -s, -θ, -f) 脱落 → 上昇調 ˧˥ (35) [NOVUM(低) vs NOVŌS(上昇) を声調弁別!]
      - 語末閉鎖音・軟口蓋音 (-p, -t, -k, -x, -d, -ɡ) 脱落 → 下降調 ˥˩ (51)
      - 残存：無声語頭 かつ 非女性 → 高平調 ˥ (55)
      - 残存：有声/共鳴/母音語頭 または 元女性語末 -a → 低平調 ˨ (22)
    """
    s = ipa
    core = s.split("ˈ")[-1] if "ˈ" in s else s
    voiceless_initials = ("p", "t", "k", "f", "s", "ʃ", "θ", "x", "ç", "h")
    is_voiceless_onset = core.startswith(voiceless_initials)

    if len(s) >= 2 and s[-1] in ("ʃ", "s", "θ", "f"):
        return s[:-1] + "˧˥", "上昇調˧˥（語末摩擦音脱落：35）"
    if len(s) >= 2 and s[-1] in ("p", "t", "k", "x", "d", "ɡ"):
        return s[:-1] + "˥˩", "下降調˥˩（語末阻害音脱落：51）"
    if is_voiceless_onset and orig_final_marker != "a":
        return s + "˥", "高平調˥（無声語頭レジスター：55）"
    return s + "˨", "低平調˨（有声語頭/女性残響レジスター：22）"


def _apply_euphony_repair(ipa: str) -> str:
    """
    口語流麗化フィルター (Phonotactic / Euphony Repair)
    仏口語・ハイチ語式の語末阻害音+流音脱落 (-kʁ→-k 等)、異質摩擦/閉鎖子音群の同化、
    喉奥Rの弾き音化 (ʁ→ɾ) により、CVC/CV基調の人間がスラスラ発音できる音節構造へ最適化する。
    """
    # L4 声調記号を一時退避
    tone = ""
    s = ipa
    for t_sym in ("˥˩", "˩˥", "˥", "˩"):
        if s.endswith(t_sym):
            tone = t_sym
            s = s[: -len(t_sym)]
            break

    # 1. 語末の阻害音+流音脱落 (仏口語 vaincre[vɛ̃k] / quatre[kat] / ハイチ語 viv 式)
    s = _EUPHONY_FINAL_OBS_LIQ_RE.sub(r"\1", s)
    s = _EUPHONY_FINAL_DL_RE.sub(r"\1", s)
    # 2. 語頭の重い摩擦音+流音簡略化
    s = _EUPHONY_INIT_XR_RE.sub(r"\1x", s)
    s = _EUPHONY_INIT_SR_RE.sub(r"\1s", s)
    # 3. 異質摩擦音・閉鎖音クラスターの同化/簡略化
    for src, dst in _EUPHONY_CLUSTER_FIXES:
        if src in s:
            s = s.replace(src, dst)
    s = _EUPHONY_FINAL_OBS_LIQ_RE.sub(r"\1", s)
    s = _EUPHONY_DUP_FRIC_RE.sub(r"\1", s)
    return s + tone


def _format_ipa(sylls: List[Syllable], level: int) -> str:
    raw = ""
    has_multi_v = sum(1 for x in sylls if x.nucleus) > 1
    tone_map = {"H": "˥", "F": "˥˩", "R": "˩˥", "L": "˩"}
    for s in sylls:
        if not (s.onset or s.nucleus or s.coda):
            continue
        mark = "ˈ" if (s.stressed and has_multi_v) else ""
        tone_ch = tone_map.get(s.tone, "") if (level >= 4 and s.stressed and s.tone) else ""
        raw += f"{mark}{s.onset}{s.nucleus}{s.coda}{tone_ch}"
    # 音韻的クリーンアップ（重複同音の整理）
    raw = _IPA_DUP_FRIC_RE.sub(r"\1", raw)
    raw = raw.replace("jj", "j").replace("ww", "w")
    return raw


def _single_pass_map(text: str, mapping: List[Tuple[str, str]]) -> str:
    """二次誤置換を防ぐ単一パス最長一致スキャナ。"""
    ordered = sorted(mapping, key=lambda kv: len(kv[0]), reverse=True)
    out: List[str] = []
    i = 0
    n = len(text)
    while i < n:
        matched = False
        for src, dst in ordered:
            if text.startswith(src, i):
                out.append(dst)
                i += len(src)
                matched = True
                break
        if not matched:
            out.append(text[i])
            i += 1
    return "".join(out)


def _compile_ortho_map(mapping: List[Tuple[str, str]]) -> Tuple[re.Pattern, Dict[str, str]]:
    """Compile a longest-match single-pass regex + dict once at module load time."""
    ordered = sorted(mapping, key=lambda kv: len(kv[0]), reverse=True)
    lookup: Dict[str, str] = {}
    keys: List[str] = []
    for src, dst in ordered:
        if src not in lookup:
            lookup[src] = dst
            keys.append(re.escape(src))
    return re.compile("|".join(keys)), lookup


# ---------------------------------------------------------------------------
# Phase 5: 3つの破滅的正書法写像 (O_Cat) — 起動時1回コンパイル済み
# ---------------------------------------------------------------------------
_COMPACT_RE, _COMPACT_MAP = _compile_ortho_map([
    ("dʒ", "ǧ"),
    ("tʃ", "č"),
    ("ts", "c"),
    ("dz", "ʒ"),
    ("kʷ", "q"),
    ("ɡʷ", "ğ"),
    ("ɥĩ", "wį"),
    ("ɥi", "wy"),
    ("wœ", "wö"),
    ("wø̃", "wő"),
    ("ø̃w", "őw"),
    ("øw", "øw"),
    ("ɨ̃w", "îw"),
    ("əw", "ăw"),
    ("ẽj", "ęy"),
    ("ãj", "ąy"),
    ("ej", "ey"),
    ("aj", "ay"),
    ("wã", "wą"),
    ("jã", "yą"),
    ("jĩ", "yį"),
    ("wa", "wa"),
    ("ja", "ya"),
    ("ji", "yi"),
    ("ã", "ą"),
    ("ɔ̃", "ǫ"),
    ("ẽ", "ę"),
    ("ɛ̃", "ę"),
    ("ĩ", "į"),
    ("ɨ̃", "ŷ"),
    ("ũ", "ų"),
    ("ø̃", "ő"),
    ("ʃ", "š"),
    ("ʒ", "ž"),
    ("θ", "þ"),
    ("ð", "ð"),
    ("x", "x"),
    ("ʁ", "ř"),
    ("ɾ", "r"),
    ("ç", "ć"),
    ("ʎ", "ĺ"),
    ("ɲ", "ń"),
    ("ŋ", "ŋ"),
    ("ɡ", "g"),
    ("ø", "ø"),
    ("œ", "ö"),
    ("y", "ü"),
    ("ɨ", "â"),
    ("ə", "ă"),
    ("ɛ", "ä"),
    ("ɔ", "å"),
    ("ɥ", "w"),
    ("j", "y"),
    ("ʲ", "’"),
    ("ː", ""),
])

_KHIMERA_RE, _KHIMERA_MAP = _compile_ortho_map([
    ("dʒ", "dzs"),
    ("tʃ", "cz"),
    ("ts", "c"),
    ("dz", "dz"),
    ("kʷ", "qw"),
    ("ɡʷ", "gw"),
    ("ɥĩ", "űį"),
    ("ɥi", "űy"),
    ("wœ", "wö"),
    ("wø̃", "wőñ"),
    ("ø̃w", "őñw"),
    ("øw", "őw"),
    ("ɨ̃w", "îñw"),
    ("əw", "ăw"),
    ("ẽj", "ęy"),
    ("ãj", "ąy"),
    ("ej", "ey"),
    ("aj", "ay"),
    ("wã", "wą"),
    ("jã", "yą"),
    ("jĩ", "yį"),
    ("wa", "wa"),
    ("ja", "ya"),
    ("ji", "yi"),
    ("ã", "ą"),
    ("ɔ̃", "ǫ"),
    ("ẽ", "ę"),
    ("ɛ̃", "ę"),
    ("ĩ", "į"),
    ("ɨ̃", "îñ"),
    ("ũ", "ų"),
    ("ø̃", "őñ"),
    ("ʃ", "sz"),
    ("ʒ", "zs"),
    ("θ", "th"),
    ("ð", "dh"),
    ("x", "kh"),
    ("ʁ", "rh"),
    ("ɾ", "r"),
    ("ç", "hj"),
    ("ʎ", "lh"),
    ("ɲ", "ń"),
    ("ŋ", "ng"),
    ("ɡ", "g"),
    ("ø", "ő"),
    ("œ", "ö"),
    ("y", "ű"),
    ("ɨ", "â"),
    ("ə", "ă"),
    ("ɛ", "ä"),
    ("ɔ", "å"),
    ("ɥ", "w"),
    ("j", "y"),
    ("ʲ", "’"),
    ("ː", ""),
])

_ABYSSAL_RE, _ABYSSAL_MAP = _compile_ortho_map([
    ("dʒ", "dgh"),
    ("tʃ", "tch"),
    ("ts", "tz"),
    ("ɥĩ", "uighn"),
    ("ɥi", "uigh"),
    ("wœ", "oueu"),
    ("wø̃", "oueun"),
    ("ø̃w", "oeunw"),
    ("øw", "oeugh"),
    ("ɨ̃w", "ymhw"),
    ("əw", "eogh"),
    ("ẽj", "einh"),
    ("ãj", "aenh"),
    ("ej", "aei"),
    ("aj", "aigh"),
    ("wã", "oian"),
    ("jã", "iean"),
    ("jĩ", "ieighn"),
    ("wa", "oia"),
    ("ja", "iea"),
    ("ji", "iei"),
    ("ã", "aen"),
    ("ɔ̃", "aon"),
    ("ẽ", "ein"),
    ("ɛ̃", "einh"),
    ("ĩ", "ighn"),
    ("ɨ̃", "ymh"),
    ("ũ", "oum"),
    ("ø̃", "oeun"),
    ("ʃ", "ch"),
    ("ʒ", "jh"),
    ("θ", "th"),
    ("ð", "dh"),
    ("x", "qh"),
    ("ʁ", "rh"),
    ("ɾ", "r"),
    ("ç", "clh"),
    ("ʎ", "llh"),
    ("ɲ", "nh"),
    ("ɡ", "g"),
    ("f", "ph"),
    ("ø", "oeu"),
    ("œ", "eu"),
    ("y", "uy"),
    ("ɨ", "y"),
    ("ə", "e"),
    ("ɛ", "ae"),
    ("ɔ", "ao"),
    ("ɥ", "u"),
    ("j", "y"),
    ("ʲ", "i"),
    ("ː", "h"),
])

_CYRILLIC_RE, _CYRILLIC_MAP = _compile_ortho_map([
    ("dʒ", "џ"),
    ("tʃ", "ч"),
    ("ts", "ц"),
    ("dz", "ѕ"),
    ("ɥĩ", "юи̃"),
    ("ɥi", "юи"),
    ("wœ", "ўө"),
    ("wø̃", "ўө̃"),
    ("ø̃w", "ө̃ў"),
    ("øw", "өў"),
    ("ɨ̃w", "ы̃ў"),
    ("əw", "ъў"),
    ("ẽj", "ѧй"),
    ("ãj", "ѫй"),
    ("ej", "ей"),
    ("aj", "ай"),
    ("wã", "ўѫ"),
    ("jã", "я̃"),
    ("jĩ", "ї̃"),
    ("wa", "ўа"),
    ("ja", "я"),
    ("ji", "ї"),
    ("ã", "ѫ"),
    ("ɔ̃", "ѫ"),
    ("ẽ", "ѧ"),
    ("ɛ̃", "ѧ"),
    ("ĩ", "и̃"),
    ("ɨ̃", "ы̃"),
    ("ũ", "у̃"),
    ("ø̃", "ө̃"),
    ("ʃ", "ш"),
    ("ʒ", "ж"),
    ("θ", "ѳ"),
    ("ð", "ҙ"),
    ("x", "х"),
    ("ʁ", "ғ"),
    ("ɾ", "р"),
    ("r", "р"),
    ("ç", "щ"),
    ("ʎ", "љ"),
    ("ɲ", "њ"),
    ("ŋ", "ң"),
    ("ɡ", "г"),
    ("g", "г"),
    ("k", "к"),
    ("p", "п"),
    ("b", "б"),
    ("t", "т"),
    ("d", "д"),
    ("f", "ф"),
    ("v", "в"),
    ("s", "с"),
    ("z", "з"),
    ("h", "һ"),
    ("m", "м"),
    ("n", "н"),
    ("l", "л"),
    ("w", "ў"),
    ("ɥ", "ў"),
    ("j", "й"),
    ("ø", "ө"),
    ("œ", "ө"),
    ("y", "ү"),
    ("ɨ", "ы"),
    ("ə", "ъ"),
    ("ɛ", "є"),
    ("ɔ", "о"),
    ("a", "а"),
    ("e", "е"),
    ("i", "и"),
    ("o", "о"),
    ("u", "у"),
    ("ʲ", "ь"),
    ("ː", ""),
])


def _extract_tone(ipa: str) -> Tuple[str, str]:
    s = ipa.replace("ˈ", "")
    for t_sym, t_key in _TONE_SYM_PAIRS:
        if t_sym in s:
            return s.replace(t_sym, ""), t_key
    return s, ""


def _to_compact_ortho(ipa: str) -> str:
    """
    Style 0: 1音素1文字・極限圧縮正書法 (Compact / Mono-Glyph)
    多重字(sz, kh, rh, th, dzs等)を完全廃止し、全音素を1文字へ圧縮。
    音の短さ・鋭さと視覚的文字数を1対1で一致させる。
    """
    s, tone = _extract_tone(ipa)
    s = _COMPACT_RE.sub(lambda m: _COMPACT_MAP[m.group(0)], s)
    if s.startswith("â"):
        s = "î" + s[1:]
    if s.endswith("â"):
        s = s[:-1] + "î"
    if tone:
        # 低平調(L)は無標にして記号の煩雑さを抑える（高=ˊ, 上昇=ˇ, 下降=ˋ）
        s += {"H": "ˊ", "R": "ˇ", "F": "ˋ", "L": ""}[tone]
    return s


def _to_khimera_ortho(ipa: str) -> str:
    """Style A: 異界ウラル＝スラヴ表音正書法（単一パス写像・高透明・見た目完全断絶）"""
    s, tone = _extract_tone(ipa)
    s = _KHIMERA_RE.sub(lambda m: _KHIMERA_MAP[m.group(0)], s)

    # 語頭・語末の â -> î（ルーマニア正書法規則の継承）
    if s.startswith("â"):
        s = "î" + s[1:]
    if s.endswith("â"):
        s = s[:-1] + "î"

    if tone:
        tone_tag_map = {"H": "ʼ", "F": "ˉ", "R": "ˇ", "L": "ˍ"}
        s = s + tone_tag_map[tone]

    return s


def _to_abyssal_ortho(ipa: str, fossil_skeleton: str, orig_final: str, metaphony: str) -> str:
    """
    Style B: 深淵ガロ＝ケルト歴史正書法（単一パス写像）
    発音から消えた母音間閉鎖音や語末母音を「黙字化石（gh, dh, bh, mh, -e, -x）」として堆積させ、
    見た目を古アイルランド語×中世フランス語×クトゥルフ神話風にする。
    """
    s, tone = _extract_tone(ipa)
    s = _ABYSSAL_RE.sub(lambda m: _ABYSSAL_MAP[m.group(0)], s)

    if "T_DROP" in fossil_skeleton and "dh" not in s:
        s = s + "dh"
    elif "K_DROP" in fossil_skeleton and "gh" not in s:
        s = s + "gh"
    elif "N_DROP" in fossil_skeleton and not s.endswith(("n", "m", "nh", "mh")):
        s = s + "mh"

    if orig_final == "a" and not s.endswith("e"):
        s = s + "e"
    elif metaphony == "i" and not s.endswith("i"):
        s = s + "y"
    elif orig_final == "s" and not s.endswith(("s", "x")):
        s = s + "x"

    if tone == "H":
        s = s + "’"
    elif tone == "F":
        s = s + "h"

    return s


def _to_cyrillic_ortho(ipa: str) -> str:
    """Style C: 旧ルーマニア＝スラヴ異文字転記（単一パス完全異文字化）"""
    s, tone = _extract_tone(ipa)
    s = _CYRILLIC_RE.sub(lambda m: _CYRILLIC_MAP[m.group(0)], s)

    if tone:
        tone_map = {"H": "́", "F": "̀", "R": "̌", "L": "̄"}
        s = s + tone_map[tone]
    return s


# ---------------------------------------------------------------------------
# メイン変換エンジン: 5段階14法則パイプライン
# ---------------------------------------------------------------------------
class CataclysmicRomanceEngine:
    """
    ラテン語 → 破滅ロマンス語 決定論的変換エンジン。
    """

    def transform_word(self, word: str, level: int = 3, euphony: bool = True) -> TransformResult:
        if level not in (1, 2, 3, 4):
            raise ValueError("level must be 1, 2, 3, or 4")

        traces: List[TraceStep] = []
        fossils: List[str] = []

        # 入力の記号を分離せず単語本体を処理
        clean = word.strip()
        lat_macron = _auto_macron(clean)

        # ------------------------------------------------------------------
        # Phase 1: N_Cat (俗ラテン語正規化・音節・強勢・極限Syncope)
        # ------------------------------------------------------------------
        raw_w = lat_macron.lower()
        orig_final_marker = ""
        if raw_w.endswith("s"):
            orig_final_marker = "s"
        elif raw_w.endswith(("a", "am")):
            orig_final_marker = "a"
        elif raw_w.endswith(("i", "ī")):
            orig_final_marker = "i"
        elif raw_w.endswith(("um", "o", "ō", "us")):
            orig_final_marker = "u"

        # R01: 対格単数 -m 脱落（単音節語 sum/rem/quam は -n 保存）
        before_r01 = raw_w
        vowel_count_est = len(_VOWEL_RUN_RE.findall(raw_w))
        if raw_w.endswith("m"):
            if vowel_count_est <= 1:
                raw_w = raw_w[:-1] + "n"
            else:
                raw_w = raw_w[:-1]
        # 語末 -t (3人称単数動詞) の初期弱化記録（複数 -nt は -n 保存）
        had_final_t = False
        if raw_w.endswith("nt"):
            raw_w = raw_w[:-1]
        elif raw_w.endswith("t") and vowel_count_est >= 2:
            had_final_t = True
            raw_w = raw_w[:-1]

        tokens = _tokenize_latin(raw_w)
        sylls = _syllabify_and_stress(tokens)
        after_r01 = _render_sylls(sylls)
        traces.append(
            TraceStep(
                "R01",
                "N_Cat",
                "俗ラテン語正規化・音節分割・強勢確定",
                before_r01,
                after_r01,
                "対格-m脱落、h消失、次末音節の法則で強勢アンカー固定",
            )
        )

        # R02: 古典10母音 → 俗ラテン語母音合流（L2+は羅式ŭ保存×仏式ū→yハイブリッド）
        before_r02 = _render_sylls(sylls)
        # 後続の仏第2次口蓋化 (ca/ga -> ʃ/ʒ) のため、元の母音が 'a' 系だったか記録
        orig_was_a = [s.nucleus in ("a", "ā", "ă") for s in sylls]
        orig_was_front = [s.nucleus in ("e", "ē", "ĕ", "i", "ī", "ĭ", "ae", "oe") for s in sylls]
        for s in sylls:
            n = s.nucleus
            if n in ("ī",):
                s.nucleus = "i"
            elif n in ("i", "ĭ", "ē", "oe"):
                s.nucleus = "e"
            elif n in ("e", "ĕ", "ae"):
                s.nucleus = "ɛ"
            elif n in ("a", "ā", "ă"):
                s.nucleus = "a"
            elif n in ("o", "ŏ"):
                s.nucleus = "ɔ"
            elif n == "au":
                s.nucleus = "ɔ" if level >= 2 else "o"
            elif n == "ō":
                s.nucleus = "o"
            elif n in ("u", "ŭ"):
                s.nucleus = "u" if level >= 2 else "o"  # L2+は羅式ŭ保存
            elif n == "ū":
                s.nucleus = "y" if level >= 2 else "u"  # L2+は仏式ū→y無条件前舌化
        # 語頭 sC 母音添加 (Prothesis)
        if sylls and len(sylls[0].onset) >= 2 and sylls[0].onset.startswith("s") and sylls[0].onset[1] in "ptkf":
            c_rest = sylls[0].onset[1:]
            sylls[0].onset = c_rest
            proth = Syllable(onset="", nucleus="e", coda="s", stressed=False, is_open=False, orig_nucleus="e")
            sylls.insert(0, proth)
            orig_was_a.insert(0, False)
            orig_was_front.insert(0, True)

        after_r02 = _render_sylls(sylls)
        if after_r02 != before_r02:
            traces.append(
                TraceStep(
                    "R02",
                    "N_Cat",
                    "母音体系再編（羅式ŭ保存×仏式ū→y）＆語頭sC添加",
                    before_r02,
                    after_r02,
                    "古典音長崩壊＋L2以上で羅仏ハイブリッド8母音へ",
                )
            )

        # R03: 極限語中音脱落 (Hyper-Syncope) ＆ ヨッド生成 (Feeding)
        before_r03 = _render_sylls(sylls)
        # 1) 母音直前の非強勢 e/i をヨッド j 化 (FĪ.LI.U -> FĪ.LJU, VĪ.NE.A -> VĪ.NJA)
        i = 0
        while i < len(sylls) - 1:
            cur = sylls[i]
            nxt = sylls[i + 1]
            if (not cur.stressed) and cur.coda == "" and cur.nucleus in ("e", "i", "ɛ") and nxt.onset == "":
                nxt.onset = cur.onset + "j"
                sylls.pop(i)
                orig_was_a.pop(i)
                orig_was_front.pop(i)
                continue
            i += 1

        # 2) 強勢後および強勢前の弱い非強勢中間音節の脱落 (OC.U.LUM -> OK.LU, HO.MI.NEM -> OM.NE, SEP.TI.MĀ.NAM -> SET.MĀ.NA)
        if len(sylls) >= 3:
            stressed_idx = next((idx for idx, s in enumerate(sylls) if s.stressed), 0)
            i = 1
            while i < len(sylls) - 1:
                cur = sylls[i]
                prev = sylls[i - 1]
                nxt = sylls[i + 1]
                # 強勢直後の弱い中間母音（u, e, i, ɛ, o）は脱落して前音節コーダ＋次音節オンセットへ
                drop_post = (i == stressed_idx + 1) and cur.coda == "" and cur.nucleus in ("u", "e", "i", "ɛ", "o")
                # L2+ では強勢直前の弱い中間母音 (i, e, u) も脱落 (SEPTIMĀNAM)
                drop_pre = (
                    level >= 2
                    and (i == stressed_idx - 1)
                    and cur.coda == ""
                    and cur.nucleus in ("i", "e", "ɛ", "u")
                )
                if drop_post or drop_pre:
                    if prev.coda == "":
                        prev.coda = cur.onset
                        prev.is_open = (prev.coda == "")
                    else:
                        # すでにコーダがある場合は簡略化して連結 (sep.ti.ma -> set.ma)
                        prev.coda = (prev.coda[-1] + cur.onset)[-1:] if cur.onset else prev.coda
                    sylls.pop(i)
                    orig_was_a.pop(i)
                    orig_was_front.pop(i)
                    if i < stressed_idx:
                        stressed_idx -= 1
                    continue
                i += 1

        after_r03 = _render_sylls(sylls)
        if after_r03 != before_r03:
            traces.append(
                TraceStep(
                    "R03",
                    "N_Cat",
                    "極限語中音脱落（Hyper-Syncope）＆ヨッド生成",
                    before_r03,
                    after_r03,
                    "二次子音群 (-kl-, -mn-, -lj-, -nj-, -tj-) を供給（Feeding）",
                )
            )

        # ------------------------------------------------------------------
        # Phase 2: V_Cat (メタフォニー憑依・早期子音群/ヨッド阻止・大母音回転・鼻音化)
        # ------------------------------------------------------------------
        # R04: メタフォニー憑依（語末母音の幽霊を強勢母音に事前転写）
        metaphony_tag = "none"
        before_r04 = _render_sylls(sylls)
        stressed_idx = next((idx for idx, s in enumerate(sylls) if s.stressed), 0)
        if level >= 2 and len(sylls) >= 2 and stressed_idx < len(sylls) - 1:
            final_s = sylls[-1]
            st = sylls[stressed_idx]
            if final_s.nucleus == "i" and final_s.coda == "":
                st.metaphony = "i"
                metaphony_tag = "-i前舌口蓋化憑依"
            elif final_s.nucleus == "a" and final_s.coda in ("", "s"):
                st.metaphony = "a"
                metaphony_tag = "-a羅式開音憑依"
            elif final_s.nucleus in ("u", "o") and final_s.coda in ("", "s"):
                st.metaphony = "u"
                metaphony_tag = "-u葡式円唇憑依"
        if metaphony_tag != "none":
            traces.append(
                TraceStep(
                    "R04",
                    "V_Cat",
                    "メタフォニー憑依（語尾情報の語幹転写）",
                    before_r04,
                    f"{before_r04}  [{metaphony_tag}]",
                    "語末脱落後も性・数・人称の区別を語幹母音交替として保存",
                )
            )

        # R05: 早期子音群分岐（-ct-口蓋化＋ヨッド阻止 Bleeding / 羅式両唇音化 qu→p, x→ps, gn→mn）
        before_r05 = _render_sylls(sylls)
        for i in range(len(sylls)):
            cur = sylls[i]
            nxt = sylls[i + 1] if i + 1 < len(sylls) else None
            # 羅式両唇音化 (L2+): kʷ -> p, ɡʷ -> b
            if level >= 2:
                if "kʷ" in cur.onset:
                    cur.onset = cur.onset.replace("kʷ", "p")
                if "ɡʷ" in cur.onset:
                    cur.onset = cur.onset.replace("ɡʷ", "b")
            # 音節境界子音群
            if nxt is not None:
                # -k.t- -> -j.t- (西仏葡口蓋化 + 直前母音へのヨッド阻止 Bleeding)
                if cur.coda == "k" and nxt.onset.startswith("t"):
                    cur.coda = "j"
                    cur.yod_blocked = True
                    # 西ロマンス a+j -> e, ɔ+j -> ø 融合
                    if cur.nucleus == "a":
                        cur.nucleus = "e"
                    elif cur.nucleus in ("ɔ", "o"):
                        cur.nucleus = "ø" if level >= 2 else "o"
                # -k.s- -> -p.s- (L2+ 羅式両唇音化)
                elif cur.coda == "k" and nxt.onset.startswith("s") and level >= 2:
                    cur.coda = "p"
                    cur.yod_blocked = True
                # -ɡ.n- -> -m.n- (L2+ 羅式両唇音化)
                elif cur.coda == "ɡ" and nxt.onset.startswith("n") and level >= 2:
                    cur.coda = "m"
                # -k.l- / -t.l- / -l.j- は直前母音の二重母音化をヨッド阻止
                elif (cur.coda in ("k", "t") and nxt.onset == "l") or ("j" in nxt.onset):
                    cur.yod_blocked = True
            else:
                # 語末 -ks (REX, LUX) -> -ps (L2+)
                if cur.coda == "ks" and level >= 2:
                    cur.coda = "ps"

        after_r05 = _render_sylls(sylls)
        if after_r05 != before_r05:
            traces.append(
                TraceStep(
                    "R05",
                    "V_Cat",
                    "子音群ハイブリッド分化（-ct-ヨッド阻止 × 羅式両唇音化）",
                    before_r05,
                    after_r05,
                    "qu/gu→p/b、-x-→-ps-、-gn-→-mn-（羅）＆ -ct-→-jt-（ヨッド阻止 Bleeding）",
                )
            )

        # R06: 強勢母音の大循環推移 (Great Cataclysmic Vowel Shift)
        before_r06 = _render_sylls(sylls)
        for idx, s in enumerate(sylls):
            if not s.nucleus:
                continue
            if s.stressed:
                n = s.nucleus
                is_op = s.is_open
                yb = s.yod_blocked
                mp = s.metaphony

                if level == 1:
                    # L1: 標準西ロマンス二重母音化
                    if n == "ɛ" and not yb:
                        s.nucleus = "je"
                    elif n == "ɔ" and not yb:
                        s.nucleus = "we"
                elif level == 2:
                    # L2: 仏・西・羅ハイブリッド母音推移
                    if n == "ɛ" and not yb:
                        s.nucleus = "je"
                    elif n == "ɔ" and not yb:
                        s.nucleus = "ø" if is_op else "we"
                    elif n == "a" and is_op:
                        s.nucleus = "ɛ"
                    elif n == "e" and is_op:
                        s.nucleus = "wa"
                    elif n == "o" and is_op:
                        s.nucleus = "ø"
                    elif n == "e" and mp == "a":
                        s.nucleus = "ja"
                    elif n == "o" and mp == "a":
                        s.nucleus = "wa"
                else:
                    # L3 / L4: 破滅的大母音回転（1対1循環シフト＋開・閉メタフォニー交替）
                    if n == "i":
                        # 先行退避: ī -> aj (ただし -i 憑依時は ej で対立保存)
                        s.nucleus = "ej" if mp == "i" else "aj"
                    elif n == "y":
                        # 仏ū→y → 英語/破滅二重母音化 ɥi
                        s.nucleus = "ɥi"
                    elif n == "ɛ":
                        if yb:
                            s.nucleus = "i"
                        elif mp == "i":
                            s.nucleus = "i"
                        else:
                            s.nucleus = "ji" if is_op else "ja"
                    elif n == "ɔ":
                        if yb:
                            s.nucleus = "ø"
                        elif mp == "i":
                            s.nucleus = "y"
                        elif mp == "a":
                            # 羅式メタフォニー（開閉問わず -a が ɔ→wa を引き起こす：NOVUM[ɲøw] vs NOVAM[nwaw]）
                            s.nucleus = "wa"
                        else:
                            s.nucleus = "ø" if is_op else "wœ"
                    elif n == "a":
                        if mp == "i":
                            s.nucleus = "ɛ"
                        elif mp == "u" and is_op and orig_final_marker == "u":
                            # -ō/-u 憑依による円唇化（AMŌ vs AMAT の語幹弁別）
                            s.nucleus = "øw"
                        elif is_op:
                            s.nucleus = "ej"
                        else:
                            s.nucleus = "ɔ"
                    elif n == "e":
                        if mp == "i":
                            s.nucleus = "ji"
                        elif mp == "a" and not is_op:
                            s.nucleus = "ja"
                        else:
                            s.nucleus = "wa" if is_op else "ɨ"
                    elif n == "o":
                        if mp == "i":
                            s.nucleus = "y"
                        elif mp == "a":
                            s.nucleus = "wa"
                        else:
                            s.nucleus = "øw" if is_op else "u"
                    elif n == "u":
                        if mp == "i":
                            s.nucleus = "y"
                        elif mp == "a" and is_op:
                            # LUPUM [ləw] vs LUPAM [lwa] の性対立保存
                            s.nucleus = "wa"
                        else:
                            s.nucleus = "əw" if is_op else "ɨ"
                    elif n == "ø":
                        # R05のヨッド融合 (NOCTEM) から供給
                        s.nucleus = "ø"
            else:
                # 非強勢母音（語末以外）の弱化（EP/仏/羅式中央化）
                if idx < len(sylls) - 1 and level >= 2:
                    if s.nucleus in ("a", "e", "ɛ", "o", "ɔ"):
                        s.nucleus = "ə" if level >= 3 else "e"
                    elif s.nucleus in ("i", "u", "y"):
                        s.nucleus = "ɨ" if level >= 3 else "i"

        after_r06 = _render_sylls(sylls)
        if after_r06 != before_r06:
            traces.append(
                TraceStep(
                    "R06",
                    "V_Cat",
                    "強勢母音の大循環推移（Great Cataclysmic Vowel Shift）",
                    before_r06,
                    after_r06,
                    "ī→aj先行退避、ū→ɥi、ĕ→ji/ja、ŏ→ø/wœ、a→ej/ɔ、ē/ĭ→wa/ɨ、ō→øw/u、ŭ→əw/ɨ",
                )
            )

        # R07: 鼻音連鎖（仏・葡・羅ハイブリッド：コーダ鼻音吸収 ＋ 母音間 -n- 脱落）
        before_r07 = _render_sylls(sylls)
        nasal_map = _NASAL_MAP
        if level >= 2:
            for i, s in enumerate(sylls):
                nxt = sylls[i + 1] if i + 1 < len(sylls) else None
                # 1) 音節末 n/m (閉音節鼻母音化: GENTEM, PUGNUM, MANUM 等)
                if s.coda in ("n", "m") and not (nxt and nxt.onset in ("n", "m")):
                    # ただし -m.n- は次段階で -ɲ- にするため m を保持
                    if not (s.coda == "m" and nxt and nxt.onset == "n"):
                        if s.nucleus in nasal_map:
                            s.nucleus = nasal_map[s.nucleus]
                            s.nasal = True
                            s.coda = ""
                # 2) 母音間単子音 -n- の脱落（葡式引き込み: LŪNAM, MANUM, SEPTIMĀNAM）
                if s.coda == "" and nxt is not None and nxt.onset == "n" and s.stressed:
                    if s.nucleus in nasal_map:
                        s.nucleus = nasal_map[s.nucleus]
                        s.nasal = True
                        nxt.onset = ""
                        fossils.append("N_DROP")
                # 3) 語末 -n（単音節 sum/in 等）
                if nxt is None and s.coda == "n":
                    if s.nucleus in nasal_map:
                        s.nucleus = nasal_map[s.nucleus]
                        s.nasal = True
                        s.coda = ""

        after_r07 = _render_sylls(sylls)
        if after_r07 != before_r07:
            traces.append(
                TraceStep(
                    "R07",
                    "V_Cat",
                    "鼻音連鎖（閉音節鼻母音化＋葡式母音間-n-脱落）",
                    before_r07,
                    after_r07,
                    "音節末N吸収＆母音間-n-脱落による鼻母音/鼻二重母音化",
                )
            )

        # ------------------------------------------------------------------
        # Phase 3: C_Cat (子音全方位崩壊・先行退避・引き込み連鎖・軟化)
        # ------------------------------------------------------------------
        # R08: Wave 1 先行退避（口蓋化・語頭pl/cl/fl・ca/ga・f-脱落・s-退避）
        before_r08 = _render_sylls(sylls)
        # 語頭子音がすでに Wave 1 で移動したかどうかを記録（Wave 2 との衝突防止！）
        wave1_shifted_initial = False
        for i, s in enumerate(sylls):
            on = s.onset
            is_init = (i == 0)
            was_a = orig_was_a[i] if i < len(orig_was_a) else False
            was_front = orig_was_front[i] if i < len(orig_was_front) else False
            cur_front = s.nucleus.startswith(("i", "e", "ɛ", "y", "ɥ", "j", "ø", "ĩ", "ẽ", "ɛ̃", "ø̃"))

            # 1) 語頭 pl-, kl-, fl- (葡 ch- -> L3+ ç-)
            if is_init and on in ("pl", "kl", "fl"):
                s.onset = "ç" if level >= 3 else ("ʃ" if level == 2 else "ʎ")
                wave1_shifted_initial = True
                continue

            # 2) 第1次口蓋化 c/g + e/i (元の前母音)
            if on == "k" and was_front:
                s.onset = "θ" if level >= 3 else "s"
                if is_init:
                    wave1_shifted_initial = True
                continue
            if on == "ɡ" and was_front:
                s.onset = "ð" if level >= 3 else "ʒ"
                if is_init:
                    wave1_shifted_initial = True
                continue

            # 3) 第2次口蓋化 ca-/ga- (仏式: L2+)
            if level >= 2 and on == "k" and was_a:
                s.onset = "ʃ"
                if is_init:
                    wave1_shifted_initial = True
                continue
            if level >= 2 and on == "ɡ" and was_a:
                s.onset = "ʒ"
                if is_init:
                    wave1_shifted_initial = True
                continue

            # 4) 語頭 f- 退避（西語式 h-/∅、ただし w/r/ø 前は方言式 x-）
            if is_init and on.startswith("f"):
                if len(on) > 1 and on[1] == "r":
                    s.onset = "x" + on[1:] if level >= 3 else on
                elif s.nucleus.startswith(("w", "ø", "œ")):
                    s.onset = "x" if level >= 3 else "f"
                else:
                    s.onset = "" if level >= 2 else "h"
                wave1_shifted_initial = True
                continue

            # 5) 語頭 s- 退避 (L3+: 母音前 s- -> h-；これで t- -> s- の枠が空く！)
            if is_init and on == "s" and level >= 3:
                s.onset = "h"
                wave1_shifted_initial = True
                continue

            # 6) 語頭添加 esC- -> ɨʃC- (L3+)
            if is_init and s.coda == "s" and level >= 3 and i + 1 < len(sylls) and sylls[i + 1].onset in ("p", "t", "k"):
                s.coda = "ʃ"
                s.nucleus = "ɨ"

        after_r08 = _render_sylls(sylls)
        if after_r08 != before_r08:
            traces.append(
                TraceStep(
                    "R08",
                    "C_Cat",
                    "子音先行退避（Wave 1: 口蓋化・pl/cl/fl・ca/ga・f-→∅/x・s-→h）",
                    before_r08,
                    after_r08,
                    "語頭スロットを空け、次の引き込み連鎖（Drag Chain）の受け皿を作る",
                )
            )

        # R09: Wave 2 引き込み連鎖（Hyper-Grimm Drag Chain — L3+ の核心！）
        before_r09 = _render_sylls(sylls)
        if level >= 3 and sylls and not wave1_shifted_initial:
            s0 = sylls[0]
            on = s0.onset
            if on:
                head = on[0]
                rest = on[1:]
                # 1対1 引き込み・押し出し連鎖 (p→f, t→s, k→x | b→p, d→t, ɡ→k | v→b | r→ʁ)
                drag_map = _DRAG_MAP
                if head in drag_map:
                    new_head = drag_map[head]
                    # s + j -> ʃ の口蓋融合 (TERRAM: t -> s + ja -> ʃa)
                    if new_head == "s" and rest == "" and s0.nucleus.startswith("j"):
                        s0.onset = "ʃ"
                        s0.nucleus = s0.nucleus[1:] or "i"
                    else:
                        s0.onset = new_head + rest
                elif head == "l" and s0.nucleus.startswith(("j", "ɥ", "i", "ĩ")):
                    s0.onset = "ʎ" + rest
                elif head == "n" and s0.nucleus.startswith(("j", "ɥ", "ø", "ø̃", "i", "ĩ")):
                    s0.onset = "ɲ" + rest
        elif level <= 2 and sylls and sylls[0].onset.startswith("v"):
            # L1/L2 では語頭 v は v 維持
            pass

        after_r09 = _render_sylls(sylls)
        if after_r09 != before_r09:
            traces.append(
                TraceStep(
                    "R09",
                    "C_Cat",
                    "語頭閉鎖音の引き込み連鎖（Wave 2: Hyper-Grimm Drag Chain）",
                    before_r09,
                    after_r09,
                    "p→f, t→s, k→x / b→p, d→t, ɡ→k / v→b / r→ʁ の1対1循環シフト（衝突回避）",
                )
            )

        # R10: 語中ヨッド・子音群の極限変換
        before_r10 = _render_sylls(sylls)
        for i in range(len(sylls) - 1):
            cur = sylls[i]
            nxt = sylls[i + 1]
            # -j.t- (旧 -ct-) -> -ʃ- (L3+) / -tʃ- (L2)
            if cur.coda == "j" and nxt.onset == "t":
                cur.coda = ""
                nxt.onset = "ʃ" if level >= 3 else "tʃ"
            # -p.s- (旧 -x-) -> -fʃ- (L3+) / -ps- (L2)
            elif cur.coda == "p" and nxt.onset == "s":
                if level >= 3:
                    cur.coda = "f"
                    nxt.onset = "ʃ"
            # -p.t- -> -ft- (L3+)
            elif cur.coda == "p" and nxt.onset == "t":
                if level >= 3:
                    cur.coda = "f"
                elif level == 1:
                    cur.coda = ""
            # -m.n- (旧 -mn- / -gn-) -> -ɲ-
            elif cur.coda == "m" and nxt.onset == "n":
                cur.coda = ""
                nxt.onset = "ɲ"
            # -k.l- / -t.l- (OCULUM) -> -x- (L3+) / -ʎ- (L2)
            elif cur.coda in ("k", "t") and nxt.onset == "l":
                cur.coda = ""
                nxt.onset = "x" if level >= 3 else "ʎ"
            # -lj- (FĪLIUM) -> -x- (L3+, 西語路線) / -ʎ- (L1-2)
            elif cur.coda == "" and nxt.onset == "lj":
                nxt.onset = "x" if level >= 3 else "ʎ"
            # -nj- (VĪNEAM) -> -ɲ-
            elif cur.coda == "" and nxt.onset == "nj":
                nxt.onset = "ɲ"
            # -tj- / -kj- (PUTEUM) -> -θ- (L3+) / -ts- (L1-2)
            elif cur.coda == "" and nxt.onset in ("tj", "kj"):
                nxt.onset = "θ" if level >= 3 else "ts"
            # -dj- / -ɡj- (RADIUM) -> -ʒ- (L3+) / -dʒ-
            elif cur.coda == "" and nxt.onset in ("dj", "ɡj"):
                nxt.onset = "ʒ" if level >= 3 else "dʒ"
            # -pj- / -bj- / -vj- (仏式両唇+ヨッド口蓋化: SAPIAM->sache, RABIAM->rage, ABEŌ->øž)
            elif cur.coda == "" and nxt.onset == "pj" and level >= 2:
                nxt.onset = "ʃ"
            elif cur.coda == "" and nxt.onset in ("bj", "vj") and level >= 2:
                nxt.onset = "ʒ"
            # -n.s- -> -z- (汎ロマンス)
            elif cur.coda == "n" and nxt.onset == "s":
                cur.coda = ""
                nxt.onset = "z"
            # -t.m- (Syncope 産物 SEPTIMĀNAM) -> 脱落簡略化
            elif cur.coda == "t" and nxt.onset == "m" and level >= 3:
                cur.coda = ""
                fossils.append("T_DROP")

        # 語末 -ps (旧 -x)
        if sylls and sylls[-1].coda == "ps" and level >= 3:
            sylls[-1].coda = "fʃ"

        after_r10 = _render_sylls(sylls)
        if after_r10 != before_r10:
            traces.append(
                TraceStep(
                    "R10",
                    "C_Cat",
                    "語中子音群・ヨッドの極限変換",
                    before_r10,
                    after_r10,
                    "-ct-→ʃ, -x-→fʃ, -pt-→ft, -mn-/-gn-/-nj-→ɲ, -c'l-/-lj-→x, -tj-→θ",
                )
            )

        # R11: 母音間軟化（仏式極限軟化）＆長子音単子音化＆流音連鎖（羅×仏）
        # 注意: 長子音処理 (-ll- -> dʒ 等) を音節末 L->w より先に実行する（Bleeding順序）
        before_r11 = _render_sylls(sylls)
        for i in range(1, len(sylls)):
            cur = sylls[i]
            prev = sylls[i - 1]
            if prev.coda and cur.onset and prev.coda == cur.onset[0]:
                gem = prev.coda
                prev.coda = ""
                if gem == "l":
                    cur.onset = ("dʒ" if level >= 3 else "ʎ") + cur.onset[1:]
                elif gem == "n":
                    cur.onset = "ɲ" + cur.onset[1:]
                elif gem == "r":
                    cur.onset = ("ʁ" if level >= 2 else "r") + cur.onset[1:]
                else:
                    # -pp-, -tt-, -kk- 等は単子音化（軟化から保護＝Bleeding）
                    pass
                cur.yod_blocked = True  # 単子音化済み保護フラグとして流用

        for i in range(len(sylls)):
            cur = sylls[i]
            prev = sylls[i - 1] if i > 0 else None

            # 音節末 L -> w (仏・BP式 L母音化)
            if cur.coda == "l" and level >= 2:
                cur.coda = "w"
            # 音節末 r -> ʁ (L3+)
            if cur.coda == "r" and level >= 3:
                cur.coda = "ʁ"
            # 音節末 s -> ʃ (L3+, EP式)
            if cur.coda == "s" and level >= 3:
                cur.coda = "ʃ"

            if prev is None:
                continue

            # 直前で長子音単子音化されたオンセットは軟化スキップ (Bleeding)
            if cur.yod_blocked and cur.onset in ("p", "t", "k", "dʒ", "ʎ", "ɲ", "ʁ", "r"):
                continue

            # 母音間単子音（前音節が開音節）の軟化
            if prev.coda == "":
                on = cur.onset
                if on == "p":
                    cur.onset = "w" if level >= 3 else ("v" if level == 2 else "b")
                elif on == "pr":
                    cur.onset = "wʁ" if level >= 3 else ("vʁ" if level == 2 else "bɾ")
                elif on == "t":
                    if level >= 2:
                        cur.onset = ""
                        fossils.append("T_DROP")
                    else:
                        cur.onset = "d"
                elif on == "tr":
                    cur.onset = "ʁ" if level >= 2 else "dɾ"
                    if level >= 2:
                        fossils.append("T_DROP")
                elif on == "k":
                    if level >= 2:
                        cur.onset = ""
                        fossils.append("K_DROP")
                    else:
                        cur.onset = "ɡ"
                elif on == "kr":
                    cur.onset = "ʁ" if level >= 2 else "ɡɾ"
                elif on in ("b", "v"):
                    cur.onset = "w" if level >= 3 else "v"
                elif on in ("d", "ɡ"):
                    if level >= 3:
                        cur.onset = ""
                elif on == "l":
                    # 羅式ロータシズム (-l- -> -ɾ-)
                    cur.onset = "ɾ" if level >= 2 else "l"
                elif on == "r":
                    cur.onset = "ʁ" if level >= 3 else "ɾ"
                elif on == "s":
                    cur.onset = "z"
            else:
                # 閉音節直後の r -> ʁ (L3+)
                if cur.onset == "r" and level >= 3:
                    cur.onset = "ʁ"

        after_r11 = _render_sylls(sylls)
        if after_r11 != before_r11:
            traces.append(
                TraceStep(
                    "R11",
                    "C_Cat",
                    "母音間極限軟化（仏）×流音ロータシズム（羅）×L母音化（仏）",
                    before_r11,
                    after_r11,
                    "-p-→w, -t-/-k-→∅, -ll-→dʒ, -l-→ɾ, 末L→w, r→ʁ",
                )
            )

        # ------------------------------------------------------------------
        # Phase 4: E_Cat (語末削減 ＋ 口蓋化幽霊 ＋ L4声調発生)
        # ------------------------------------------------------------------
        before_r12 = _render_sylls(sylls)
        if len(sylls) >= 2:
            last = sylls[-1]
            prev = sylls[-2]
            if not last.stressed:
                # 語末 -i は口蓋化マーカー ʲ を残して脱落 (羅式)
                if last.nucleus == "i" and last.coda == "" and level >= 2:
                    if last.onset:
                        prev.coda += last.onset + "ʲ"
                    else:
                        prev.coda += "ʲ"
                    sylls.pop()
                # 語末 -a: L1保持、L2は -ə、L3+は完全脱落（子音だけ前音節コーダへ吸収）
                elif last.nucleus in ("a", "ã") and last.coda in ("", "ʃ", "s"):
                    if level == 2:
                        last.nucleus = "ə" if last.nucleus == "a" else "ə̃"
                    elif level >= 3:
                        # 3人称複数 -ant由来の鼻音語末 (-ã) は語幹末の鼻音マーカー ̃ / -n として保存（AMAT vs AMANT弁別）
                        if last.nucleus == "ã":
                            prev.coda += last.onset + "ŋ"
                        else:
                            prev.coda += last.onset + last.coda
                        sylls.pop()
                # その他非強勢語末母音 (-e, -o, -u, -ɛ, -ɔ, -ə, -ɨ, 鼻母音)
                elif level >= 2:
                    # 3人称複数 -unt / -ent 由来の語末鼻音は -ŋ として保存（VENIŌ vs VENIUNT 弁別）
                    if level >= 3 and last.nucleus in ("ũ", "ẽ", "ɛ̃", "ɨ̃", "ɔ̃"):
                        prev.coda += last.onset + "ŋ"
                    else:
                        # 語末母音脱落し、残ったオンセットとコーダを前音節コーダへ圧縮
                        prev.coda += last.onset + last.coda
                    sylls.pop()

        # 母音連続の簡略化（脱落により生まれた不自然な二重コーダ整理）
        for s in sylls:
            if s.coda.endswith("ʲʲ"):
                s.coda = s.coda[:-1]
            # 強勢母音が w で終わり直後に w コーダが来た場合は統合
            if s.nucleus.endswith("w") and s.coda.startswith("w"):
                s.coda = s.coda[1:]
            if s.nucleus.endswith("j") and s.coda.startswith("j"):
                s.coda = s.coda[1:]

        after_r12 = _render_sylls(sylls)
        if after_r12 != before_r12:
            traces.append(
                TraceStep(
                    "R12",
                    "E_Cat",
                    "語末削減＆口蓋化幽霊定着（仏×羅式Apocope）",
                    before_r12,
                    after_r12,
                    "非強勢語末母音を完全消去（-iは口蓋化[ʲ]、性数はR04メタフォニーで保存）",
                )
            )

        # R13 は Euphony(R13a) の後に実行し、修復済み語末阻害音を確実に声調へ変換する (Feeding)
        tone_tag = "none"

        # ------------------------------------------------------------------
        # Phase 5: O_Cat (4種の破滅的正書法写像)
        # ------------------------------------------------------------------
        ipa = _format_ipa(sylls, level)
        if euphony and level >= 2:
            repaired = _apply_euphony_repair(ipa)
            if repaired != ipa:
                traces.append(
                    TraceStep(
                        "R13a",
                        "E_Cat",
                        "口語流麗化・音節修復（Euphony Repair）",
                        f"[{ipa}]",
                        f"[{repaired}]",
                        "仏口語・ハイチ語式の語末阻害+流音脱落＆異質子音群同化で発音可能化",
                    )
                )
                ipa = repaired

        if level >= 4 and ipa:
            before_tone = ipa
            ipa, tone_tag = _apply_tonogenesis_l4(ipa, orig_final_marker)
            traces.append(
                TraceStep(
                    "R13b",
                    "E_Cat(L4)",
                    "声調発生（Tonogenesis: 語頭レジスター×語末阻害音脱落）",
                    f"[{before_tone}]",
                    f"[{ipa}]",
                    f"{tone_tag} — 消えた語末子音と語頭有声性の情報を4声調へ転換",
                )
            )

        fossil_str = ",".join(sorted(set(fossils))) if fossils else "NONE"
        compact = _to_compact_ortho(ipa)
        khimera = _to_khimera_ortho(ipa)
        abyssal = _to_abyssal_ortho(ipa, fossil_str, orig_final_marker, sylls[0].metaphony if sylls else "")
        cyrillic = _to_cyrillic_ortho(ipa)

        traces.append(
            TraceStep(
                "R14",
                "O_Cat",
                "4系統の破滅的正書法写像",
                f"[{ipa}]",
                f"Compact: {compact} / Khimera: {khimera} / Abyssal: {abyssal} / Cyrillic: {cyrillic}",
                "1音素1文字圧縮・表音異化・歴史黙字化石・異文字転記を同時適用",
            )
        )

        # 乖離度スコア算出
        div_ipa = compute_divergence(lat_macron, ipa)
        div_ortho = compute_divergence(lat_macron, khimera)

        return TransformResult(
            input_word=clean,
            normalized_latin=lat_macron,
            level=level,
            ipa=ipa,
            compact=compact,
            khimera=khimera,
            abyssal=abyssal,
            cyrillic=cyrillic,
            divergence_pct=div_ipa,
            orthographic_divergence_pct=div_ortho,
            traces=traces,
            fossil_skeleton=fossil_str,
            metaphony_tag=metaphony_tag,
            tone_tag=tone_tag,
        )

    def transform_sentence(self, text: str, level: int = 3, euphony: bool = True) -> dict:
        """ラテン語の文を句読点・大文字位置を保ったまま1語ずつ決定論的に魔改造する。"""
        tokens = _SENT_TOKEN_RE.findall(text)
        word_results: List[TransformResult] = []
        out_ipa: List[str] = []
        out_compact: List[str] = []
        out_khimera: List[str] = []
        out_abyssal: List[str] = []
        out_cyrillic: List[str] = []

        for tok in tokens:
            if _WORD_ONLY_RE.match(tok):
                is_cap = tok[0].isupper()
                res = self.transform_word(tok, level=level, euphony=euphony)
                word_results.append(res)
                cp = res.compact.capitalize() if is_cap else res.compact
                k = res.khimera.capitalize() if is_cap else res.khimera
                a = res.abyssal.capitalize() if is_cap else res.abyssal
                c = res.cyrillic.capitalize() if is_cap else res.cyrillic
                out_ipa.append(res.ipa)
                out_compact.append(cp)
                out_khimera.append(k)
                out_abyssal.append(a)
                out_cyrillic.append(c)
            else:
                out_ipa.append(tok)
                out_compact.append(tok)
                out_khimera.append(tok)
                out_abyssal.append(tok)
                out_cyrillic.append(tok)

        avg_div = (
            round(sum(r.divergence_pct for r in word_results) / len(word_results), 1)
            if word_results
            else 0.0
        )
        avg_odiv = (
            round(sum(r.orthographic_divergence_pct for r in word_results) / len(word_results), 1)
            if word_results
            else 0.0
        )

        return {
            "input": text,
            "level": level,
            "ipa": "".join(out_ipa),
            "compact": "".join(out_compact),
            "khimera": "".join(out_khimera),
            "abyssal": "".join(out_abyssal),
            "cyrillic": "".join(out_cyrillic),
            "avg_divergence_pct": avg_div,
            "avg_orthographic_divergence_pct": avg_odiv,
            "words": [r.to_dict() for r in word_results],
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Cataclysmic Romance Phonology Engine CLI")
    parser.add_argument("text", help="変換するラテン語単語または文章")
    parser.add_argument("--level", type=int, default=3, choices=[1, 2, 3, 4], help="破壊度レベル (1-4)")
    parser.add_argument("--raw-clusters", action="store_true", help="口語流麗化フィルター(Euphony)を無効化して重い子音群をそのまま出力")
    parser.add_argument("--trace", action="store_true", help="1ステップごとの法則トレースを表示")
    parser.add_argument("--json", action="store_true", help="JSON形式で出力")
    args = parser.parse_args()

    engine = CataclysmicRomanceEngine()
    euphony = not args.raw_clusters
    if " " in args.text.strip():
        out = engine.transform_sentence(args.text, level=args.level, euphony=euphony)
        if args.json:
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return
        print(f"Input   : {out['input']}")
        print(f"Level   : L{out['level']} (平均IPA乖離度 {out['avg_divergence_pct']}% / 正書法乖離度 {out['avg_orthographic_divergence_pct']}%)")
        print(f"IPA     : [{out['ipa']}]")
        print(f"Compact : {out['compact']}")
        print(f"Khimera : {out['khimera']}")
        print(f"Abyssal : {out['abyssal']}")
        print(f"Cyrillic: {out['cyrillic']}")
    else:
        res = engine.transform_word(args.text, level=args.level, euphony=euphony)
        if args.json:
            print(json.dumps(res.to_dict(), ensure_ascii=False, indent=2))
            return
        print(f"Input   : {res.input_word} (正規化: {res.normalized_latin})")
        print(f"Level   : L{res.level} (IPA乖離度 {res.divergence_pct}% / 正書法乖離度 {res.orthographic_divergence_pct}%)")
        print(f"IPA     : [{res.ipa}]")
        print(f"Compact : {res.compact}")
        print(f"Khimera : {res.khimera}")
        print(f"Abyssal : {res.abyssal}")
        print(f"Cyrillic: {res.cyrillic}")
        if args.trace:
            print("\n--- Derivation Trace ---")
            for t in res.traces:
                print(f"  [{t.rule_id} | {t.phase}] {t.name}: {t.before} -> {t.after}  ({t.note})")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
