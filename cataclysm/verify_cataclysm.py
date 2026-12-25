#!/usr/bin/env python3
"""
Cataclysmic Romance Engine 検証・ベンチマークスイート

検証項目:
1. 厳選コグネイト30語の変換＆衝突ゼロ（弁別本質保存）テスト
2. 形態音韻（名詞性数・動詞活用）の対立保存テスト
3. 有名ラテン語6名文の丸ごと魔改造出力
4. 破壊度レベル L1 -> L2 -> L3 -> L4 の段階的乖離度検証
"""

import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from engine import CataclysmicRomanceEngine, MACRON_LEXICON

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

COGNATES_30 = [
    ("PETRAM", "石"),
    ("TERRAM", "大地"),
    ("NOVUM", "新しい"),
    ("PORTAM", "門"),
    ("MARE", "海"),
    ("SITEM", "渇き"),
    ("FLŌREM", "花"),
    ("GULAM", "喉"),
    ("LŪNAM", "月"),
    ("AURUM", "金"),
    ("ROTAM", "車輪"),
    ("FOCUM", "火"),
    ("CAPRAM", "ヤギ"),
    ("CAELUM", "空"),
    ("GENTEM", "人々"),
    ("FĪLIUM", "息子"),
    ("FERRUM", "鉄"),
    ("VĪNEAM", "葡萄畑"),
    ("PUTEUM", "井戸"),
    ("CLĀVEM", "鍵"),
    ("OCULUM", "目"),
    ("NOCTEM", "夜"),
    ("LACTEM", "乳"),
    ("COXAM", "腿"),
    ("PUGNUM", "拳"),
    ("SEPTEM", "7"),
    ("SOMNUM", "眠り"),
    ("PĒNSĀRE", "量る"),
    ("HOMINEM", "人間"),
    ("MANUM", "手"),
]

FAMOUS_SENTENCES = [
    "Veni, vidi, vici.",
    "Alea iacta est.",
    "Cogito, ergo sum.",
    "Carpe diem, quam minimum credula postero.",
    "Gallia est omnis divisa in partes tres.",
    "Pater noster, qui es in caelis, nomen tuum.",
    "Amor omnia vincit, tempus fugit.",
]


def run_all() -> None:
    eng = CataclysmicRomanceEngine()

    print("=" * 96)
    print("1. 厳選コグネイト30語 変換テスト (Level 3: Cataclysmic Standard)")
    print("=" * 96)
    print(f"{'#':>2} {'Latin':<10} {'意味':<6} | {'IPA':<14} | {'Khimera':<12} | {'Abyssal':<14} | {'Cyrillic':<10} | {'乖離IPA/綴'}")
    print("-" * 96)

    ipas = []
    khimeras = []
    divs_ipa = []
    divs_ortho = []

    for idx, (lat, jp) in enumerate(COGNATES_30, 1):
        r = eng.transform_word(lat, level=3)
        ipas.append(r.ipa)
        khimeras.append(r.khimera)
        divs_ipa.append(r.divergence_pct)
        divs_ortho.append(r.orthographic_divergence_pct)
        print(
            f"{idx:02d} {lat:<10} {jp:<6} | [{r.ipa:<12}] | {r.khimera:<12} | {r.abyssal:<14} | {r.cyrillic:<10} | {r.divergence_pct:4.1f}% / {r.orthographic_divergence_pct:4.1f}%"
        )

    ipa_dups = [k for k, v in Counter(ipas).items() if v > 1]
    khi_dups = [k for k, v in Counter(khimeras).items() if v > 1]
    print("-" * 96)
    print(f"平均IPA乖離度: {sum(divs_ipa)/len(divs_ipa):.1f}% | 平均Khimera正書法乖離度: {sum(divs_ortho)/len(divs_ortho):.1f}%")
    print(f"ユニークIPA: {len(set(ipas))}/30 (衝突: {ipa_dups}) | ユニークKhimera: {len(set(khimeras))}/30 (衝突: {khi_dups})")

    print("\n" + "=" * 96)
    print("2. 形態音韻論（本質＝文法対立）保存テスト (Level 3)")
    print("=" * 96)
    paradigms = {
        "形容詞性数 (NOVUS)": ["NOVUM", "NOVAM", "NOVŌS", "NOVĀS", "NOVĪ"],
        "名詞性数 (LUPUS)": ["LUPUM", "LUPAM", "LUPĪ"],
        "動詞活用 (AMĀRE)": ["AMŌ", "AMĀS", "AMAT", "AMĀMUS", "AMĀTIS", "AMANT"],
        "動詞活用 (VENĪRE)": ["VENIŌ", "VENĪS", "VENIT", "VENĪMUS", "VENĪTIS", "VENIUNT"],
        "名詞単複 (FLŌS)": ["FLŌREM", "FLŌRĒS"],
        "名詞単複 (CABALLUS)": ["CABALLUM", "CABALLŌS"],
    }
    for title, forms in paradigms.items():
        outs = [eng.transform_word(f, level=3) for f in forms]
        uniq = len({o.ipa for o in outs})
        line = "  ".join(f"{o.input_word}→{o.khimera}[{o.ipa}]" for o in outs)
        print(f"[{title}] ユニーク {uniq}/{len(forms)}")
        print(f"  {line}")

    print("\n" + "=" * 96)
    print("3. 言語名＆追加テスト語 (Level 3)")
    print("=" * 96)
    extras = ["AQUAM", "LINGUAM", "PATREM", "MĀTREM", "VĪTAM", "AMĪCUM", "AMĪCĪ", "SEPTIMĀNAM", "LATĪNAM", "RŌMĀNAM", "VULGĀREM", "SCHOLAM", "STĒLLAM", "BELLUM", "BONUM", "BONAM", "CANEM", "SŌLEM"]
    for w in extras:
        r = eng.transform_word(w, level=3)
        print(f"  {w:<12} -> IPA:[{r.ipa:<12}] | Khimera:{r.khimera:<12} | Abyssal:{r.abyssal:<14} | Cyrillic:{r.cyrillic:<10} ({r.orthographic_divergence_pct}%)")

    print("\n" + "=" * 96)
    print("4. 有名ラテン語名文の丸ごと魔改造 (Level 3 & Level 4)")
    print("=" * 96)
    for sent in FAMOUS_SENTENCES:
        s3 = eng.transform_sentence(sent, level=3)
        s4 = eng.transform_sentence(sent, level=4)
        print(f"LAT: {sent}")
        print(f" L3 Khimera : {s3['khimera']}   (平均乖離 {s3['avg_orthographic_divergence_pct']}%)")
        print(f" L3 Abyssal : {s3['abyssal']}")
        print(f" L3 Cyrillic: {s3['cyrillic']}")
        print(f" L3 IPA     : [{s3['ipa']}]")
        print(f" L4 Tonogen : {s4['khimera']}   [{s4['ipa']}]")
        print("-" * 72)

    print("\n" + "=" * 96)
    print("5. 破壊度レベル L1 -> L2 -> L3 -> L4 比較 (代表8語)")
    print("=" * 96)
    for w in ["NOCTEM", "FOCUM", "AQUAM", "FĪLIUM", "TERRAM", "OCULUM", "CLĀVEM", "SEPTIMĀNAM"]:
        row = []
        for lv in (1, 2, 3, 4):
            r = eng.transform_word(w, level=lv)
            row.append(f"L{lv}:{r.khimera}[{r.ipa}]")
        print(f"  {w:<11}: " + "  →  ".join(row))


    print("\n" + "=" * 96)
    print("6. 自動アサーション（本質保存＆破壊度基準テスト）")
    print("=" * 96)
    assert len(set(ipas)) == 30, f"30語IPAに衝突あり: {ipa_dups}"
    assert len(set(khimeras)) == 30, f"30語Khimeraに衝突あり: {khi_dups}"
    assert sum(divs_ipa) / len(divs_ipa) >= 85.0, "平均IPA乖離度が85%未満"
    assert sum(divs_ortho) / len(divs_ortho) >= 80.0, "平均正書法乖離度が80%未満"
    for title, forms in paradigms.items():
        outs = [eng.transform_word(f, level=3) for f in forms]
        assert len({o.ipa for o in outs}) == len(forms), f"{title} で形態衝突が発生"
    # 決定論性テスト（同一入力は何度実行しても完全一致）
    r_a = eng.transform_word("NOCTEM", level=3)
    r_b = eng.transform_word("NOCTEM", level=3)
    assert r_a.to_dict() == r_b.to_dict(), "決定論性違反"
    # Phase 2 回帰チェック: 全4正書法・L1-L4 決定論性＆コンパイル済み写像一致
    for lv in (1, 2, 3, 4):
        ra = eng.transform_word("SEPTIMĀNAM", level=lv)
        rb = eng.transform_word("SEPTIMĀNAM", level=lv)
        assert ra.to_dict() == rb.to_dict(), f"L{lv} 決定論性違反"
        assert ra.compact and ra.khimera and ra.abyssal and ra.cyrillic
    # Phase 2 永続 HTML-JS パリティ検証: docs/cataclysmic_latin_lab.html vs engine.py (157語 × L1-L4 × 5出力 = 628ケース / 3,140項目)
    verify_html_js_parity(eng)
    print("ALL ASSERTIONS PASSED: 30/30 衝突ゼロ / 全形態パラダイム100%弁別 / 決定論性 / HTML-JS 628/628パリティ確認済み")


def verify_html_js_parity(eng: CataclysmicRomanceEngine) -> None:
    """Verify 100% Python vs docs/cataclysmic_latin_lab.html JS parity across all 157 lexicon words x L1-L4 x 5 outputs."""
    html_path = Path(__file__).resolve().parent.parent / "docs" / "cataclysmic_latin_lab.html"
    assert html_path.exists(), f"Missing HTML lab: {html_path}"
    html_txt = html_path.read_text(encoding="utf-8")
    start_marker = "const MACRON_LEXICON = {"
    end_marker = "const COGNATES_30 = ["
    s_idx = html_txt.find(start_marker)
    e_idx = html_txt.find(end_marker)
    assert 0 < s_idx < e_idx, f"JS engine boundaries not found in {html_path}"
    js_engine_code = html_txt[s_idx:e_idx]

    words = sorted(MACRON_LEXICON.keys())
    cases = [{"word": w, "level": lv} for w in words for lv in (1, 2, 3, 4)]
    runner = (
        js_engine_code
        + "\n"
        + """
const fs = require('fs');
const payload = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const results = payload.map(c => {
  const r = transformWord(c.word, c.level, true);
  return { ipa: r.ipa, compact: r.compact, khimera: r.khimera, abyssal: r.abyssal, cyrillic: r.cyrillic };
});
process.stdout.write(JSON.stringify({ lexCount: Object.keys(MACRON_LEXICON).length, results }));
"""
    )
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        js_file = tmp / "latin_lab_runner.js"
        in_file = tmp / "latin_lab_cases.json"
        js_file.write_text(runner, encoding="utf-8")
        in_file.write_text(json.dumps(cases, ensure_ascii=False), encoding="utf-8")
        proc = subprocess.run(
            ["node", str(js_file), str(in_file)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        js_payload = json.loads(proc.stdout)

    assert js_payload["lexCount"] == len(MACRON_LEXICON), (
        f"MACRON_LEXICON count drift: JS={js_payload['lexCount']} != Python={len(MACRON_LEXICON)}"
    )
    js_results = js_payload["results"]
    assert len(js_results) == len(cases)

    fields = ("ipa", "compact", "khimera", "abyssal", "cyrillic")
    mismatches = []
    for case, js_r in zip(cases, js_results):
        py_r = eng.transform_word(case["word"], level=case["level"], euphony=True)
        for fld in fields:
            py_val = getattr(py_r, fld)
            js_val = js_r[fld]
            if py_val != js_val:
                mismatches.append((case["word"], case["level"], fld, py_val, js_val))
    assert not mismatches, f"HTML-JS parity mismatches ({len(mismatches)}): {mismatches[:5]}"
    print(
        f"[PASS] Python / docs/cataclysmic_latin_lab.html JS 100% parity verified: "
        f"{len(cases)} / {len(cases)} cases ({len(cases) * len(fields):,} fields, {len(MACRON_LEXICON)} lexicon words) identical."
    )


if __name__ == "__main__":
    run_all()
