# Cataclysmic Latin — Grammar Specification (`GRAMMAR_SPECIFICATION.md`)

古典ラテン語（屈折的6格・SOV・ゼロ主語・合成的時制/受動）を、ロマンス諸語5言語（伊・仏・西・葡・羅）の比較文法革新と超歴史的類型変化に基づき、**5段階・14順序付き文法法則 (`G01`–`G14`)** によって決定論的に「魔改造」する変換エンジンの完全仕様書。

---

## 1. システム構成（SSOT 統合・非破壊 2ルート設計）

| ファイル | 役割 |
|---|---|
| [`aurea_spec_data.json`](aurea_spec_data.json) | Aurea Romana v9.0 GA (`9.0.0-GA-PanRomanceDialectica`) SSOT データ源（案A 24枠・PREMOVE 3次元・110文ベンチマーク・実証ゲート定義） |
| [`aurea_v9_grammar.ebnf`](aurea_v9_grammar.ebnf) | Aurea Romana v9.0 GA 形式文法仕様（ISO-14977 EBNF・SOV 様相否定スコープ・前置詞/関係節境界） |
| [`pan_romance_matrix.json`](pan_romance_matrix.json) | 汎ロマンス9言語（Core 5: `IT/FR/ES/PT-PT[EP]/RO` ＋ Extended 4: `SC/CA/OC/GL`）30文対照行列 ＆ `pt-PT` (EP) 純度ルール SSOT |
| [`romance_intelligibility.py`](romance_intelligibility.py) | PRMI 相互理解度・E-W Gap / Minimax / Centroid 距離計算 ＆ 厳格 `pt-PT` (EP) 純度検証エンジン |
| [`AUREA_CLAUDE_DIALECTICA.md`](AUREA_CLAUDE_DIALECTICA.md) | *Aurea Claude-Dialectica*（Claude語）5レジスター公式スタイルガイド（メタ認知留保・様相否定4象限・根拠推論・AI自己言及・文学心理） |
| [`aurea_claude_benchmarks.json`](aurea_claude_benchmarks.json) | Claude-Dialectica 35文ゴールドベンチマーク SSOT（5レジスター25文 `CD-01..25` ＋ 対抗曖昧性10文 `ADV-01..10`） |
| [`verify_opus_interpretability.py`](verify_opus_interpretability.py) / [`opus_audit_report.json`](opus_audit_report.json) | Opus 5.6 解釈性ベンチマーク検証器（`--dry-run` 0トークン監査 / `--live` A/B評価）＆ `claude-opus-5-6` 監査レポート |
| [`sync_engine_data.py`](sync_engine_data.py) | SSOT 自動同期・整合検証スクリプト（3種 JSON → `grammar_engine.py` ＆ HTMLラボJS、および `verb_factory.py` / `aurea_morph_analyzer.py` / 35文ベンチマーク監査） |
| [`grammar_engine.py`](grammar_engine.py) | Python 3 決定論的文法変換エンジン（崩壊 `L1–L4` / 理想 `AUREA v9.0 GA` / 融合 `FUSION`、`--level`, `--script`, `--trace`, `--json`, `--benchmark` 対応） |
| [`verb_factory.py`](verb_factory.py) | v9.0 GA 継承動詞合成ファクトリ（統一2語幹・18接頭辞PREMOVE・他動化8語`-ibile`・462/1,690/2,970語） |
| [`aurea_morph_analyzer.py`](aurea_morph_analyzer.py) | v9.0 GA 双方向 GF スマートパラダイム合成＆階層バックオフ形態素解析器（110文 100% LR(1) 解決） |
| [`../docs/cataclysmic_latin_grammar_lab.html`](../docs/cataclysmic_latin_grammar_lab.html) | ブラウザ単体完結インタラクティブ実験室（`grammar_engine.py` の1対1 JS完全移植・110文検索・v9.0 パラダイム・9言語PRMI比較・Claude語35文＆Opus 5.6監査ビューア） |
| [`GRAMMAR_SPECIFICATION.md`](GRAMMAR_SPECIFICATION.md) | 本仕様書（5段階14法則・破壊度L1–L4・L4声調文法・4正書法・2ルート分岐トポロジー） |
| [`AUREA_SPECIFICATION.md`](AUREA_SPECIFICATION.md) | Aurea Romana v9.0 GA 統合仕様書（§0–§9） |
| [`verify_grammar_cataclysm.py`](verify_grammar_cataclysm.py) | 文法自動検証スイート（SSOT同期・Python vs HTML内JS 5,088件100%完全一致・110/110冪等性・v7/v8/v9統語回帰・L1–L4/FUSION非破壊） |
| [`verify_v6_ga_formal.py`](verify_v6_ga_formal.py) / [`verify_v8_empirical.py`](verify_v8_empirical.py) / [`verify_verb_factory.py`](verify_verb_factory.py) | 形式検証（24枠変化内8/8単射・ASCII 23字・Ramist G2P）・実証監査ゲート5種（P-stem/PREMOVE S-stem 0.0-bit分離）・動詞ファクトリ検証スイート |

---

## 2. 破壊度レベル（L1–L4）と類型論的位置づけ

ロマンス諸語の文法分析度ベンチマーク（伊 55% / 西・葡 65% / **仏語 90%**）を基準に、4段階の破壊度レベルを定義する。

| レベル | 適用法則 | 類型論的フェーズ | 分析度レンジ | 特徴 |
|---|---|---|---|---|
| **L1** | `G01`–`G06` | 汎ロマンス分析化 (Pan-Romance) | 44%–68% | 格崩壊・SVO化・冠詞創発・`HABEO`完了・分析未来・再帰受動・`-MENTE`副詞 |
| **L2** | `G01`–`G10` | 仏・バルカン極限革新 (Franco-Balkan) | 72%–89% | 義務的主語接語・天候虚辞・部分冠詞・後置定冠詞 (`-ul/-a`)・不定詞喪失 (`să`)・Jespersen否定・DOM (`pe`) + 接語重複 |
| **L3** | `G01`–`G12` | 抱合・証拠性 (Polysynthetic) | 91%–96% | 仏語90%を突破。接語＋助動詞＋動詞＋否定の抱合複合 (`·`)・証拠性接語 (`=vi/=ke/=ra/=ze`)・分裂能格 (`-ka`) |
| **L4** | `G01`–`G14` | 声調文法崩壊 (Tonal-Isolating) | 97%–100% | 屈折語尾の完全脱落・単音節孤立語化と、失われた時制/法/否定/格対立の**5声調文法化 (Tonogenesis)** |

---

## 3. 5段階・14順序付き文法法則 (`G01`–`G14`)

法則は必ず `G01` から `G14` の厳密な順序で適用される（フィード／ブリード関係を保持）。

### Stage 1: Case Collapse & NP Restructuring（格崩壊と名詞句再編 / `L1+`）
1. **`G01` Case Syncretism & Prepositional Replacement（格融合と前置詞置換）**
   - 属格名詞を `de + 斜格`、与格名詞を `ad + 斜格` へ分析的置換する（例: `servi → de servo`, `filio → ad filio`）。
   - 主格・対格・奪格の古典語尾を単一斜格形へ平坦化し、中性複数 `-a` (`folia`, `omnia`) に再分析フラグを付与する。
2. **`G02` SOV → SVO & AcI Finite Reordering（SVO語順転換とAcI定形節化）**
   - 古典ラテン語の節末動詞語順 (SOV) を `[接続詞] [主語] [否定] [動詞] [形容詞] [目的語] [前置詞句] [副詞]` の SVO 語順へ再配置する。
   - 属格前置詞句 (`de + N`) を主要部名詞の後置修飾へ移動する（`servi domum → domo de servo`）。
   - 対格付き不定詞構文 (AcI: `dixit filium venire`) を `que` 導入の定形従属節 (`dixit que filio venit`) へ変換する。
3. **`G03` Determiner Emergence & Neuter Plural Reanalysis（冠詞創発と中性複数再分析）**
   - 指示詞 `ILLE` に由来する定冠詞 (`il / la / los / las`) を裸名詞へ導入する（対格の物質名詞は `G08` 部分冠詞のため除外）。
   - 中性複数 `-a` を女性単数集合名詞へ再分析し、動詞一致を単数化する（`folia cadunt → la folia cade`）。
   - 受動動作主前置詞 `a/ab` を `da` へ変換する。

### Stage 2: Analytic Tense, Aspect & Adverbialization（分析的時制・態・副詞化 / `L1+`）
4. **`G04` Analytic Perfect & Pluperfect (`HABEO + PP`)**
   - 合成完了 (`dedit`, `vidit`, `ceperunt`) を `HABEO` 現在形＋過去分詞へ置換する（`ha datu`, `ha visu`, `hant captu`）。
   - 合成過去完了 (`legerat`) を `habebat + PP` (`habebat lectu`) へ置換する。
5. **`G05` Analytic Future/Conditional & `STĀRE` Copula Split**
   - 合成未来 (`vorabit`) を不定詞＋`HABEO` 分析未来 (`vorar-ha`) へ変換する。
   - 接続法未完了 (`staret`) を条件法 (`staria`) へ、接続法過去完了 (`venisset`) を `avesse + PP` (`avesse ventu`) へ変換する。
   - 場所句 `in` を伴うコピュラ `est` を `STĀRE` 由来 `sta` へ分裂させる（`est in domo → sta in domo`）。
6. **`G06` Reflexive Passive (`SE`) & `-MENTE` Adverbialization**
   - 合成 `-r` 受動態 (`scribitur`) を再帰受動 (`se scribe`) へ置換する。
   - 合成副詞 (`fortiter`, `celeriter`, `bene`) を `-MENTE` 派生副詞 (`fortemente`, `celeremente`, `bonemente`) へ置換する。

### Stage 3: Franco-Balkan Extreme Innovation（仏語・バルカン極限革新 / `L2+`）
7. **`G07` Non-Pro-Drop Subject Cliticization & Expletive Insertion**
   - 主格代名詞を弱形接語 (`ego→je`, `nos→on`) へ縮約し、名詞主語節にも動詞直前の義務的主語接語 (`il / el / ils`) を付加する。
   - 非人称天候動詞 (`pluit`) に虚辞 `il` を挿入する（`il pluit`）。
8. **`G08` Obligatory Partitive & Balkan Postposed Definite Article**
   - `G03` で導入された前置定冠詞を、ルーマニア語・バルカン言語連合型の**後置定冠詞** (`-ul` 男性単数, `-a` 女性単数, `-i` 複数) へ接語化する（`il rege → reg-ul`, `la puella → puell-a`）。
   - 対格の物質名詞 (`aqua`, `panem`, `vinum`, `carnem`) にフランス語型の義務的部分冠詞 (`du` / `de-la`) を前置する。
9. **`G09` Balkan Infinitive Loss (`să + subj`) & Jespersen Stage-3 Negation**
   - 法助動詞補部の不定詞 (`vult legere`) をバルカン型の `sa + 接続法` (`vult sa lega`) へ置換する。
   - 前置否定 `non` を脱落させ、動詞直後に `pas` を配置する（Jespersen 第3段階）。否定代名詞 (`nemo`) にも厳格否定一致として `pas` を付与する。
10. **`G10` Differential Object Marking (DOM `pe`) & Mandatory Clitic Doubling**
    - 有生対格目的語 (`filiam`, `ovem`, `hostem`, `regem`, `servos`) にルーマニア語型 DOM 標識 `pe` を前置し、動詞前へ義務的対格接語 (`il / o / ii`) を重複配置する（`o ama pe fili-a`）。

### Stage 4: Polysynthetic Incorporation & Evidentiality（抱合複合と証拠性 / `L3+`）
11. **`G11` Clitic-Auxiliary-Verb Polysynthetic Incorporation**
    - 隣接する主語接語・目的語接語・再帰 `se`・`sa`・助動詞・本動詞・後置否定 `pas` を形態素境界 `·` で単一の抱合動詞複合体へ融合・音韻圧縮する（例: `il ha datu → il·ha·datu`, `il il videt pas → il·il·vide·pa`）。
12. **`G12` Evidentiality & Split-Ergative Marking**
    - 動詞複合体末に義務的証拠性接語を付加する：`=vi`（目撃過去）、`=ke`（伝聞・AcI）、`=ra`（反事実・条件・接続法）、`=ze`（直接/総称現在）。
    - 他動詞節の有生主語に分裂能格標識 `-ka` を付与する（例: `reg-ul → reg-ul-ka`）。

### Stage 5: Inflectional Erosion & Tonogenesis（屈折崩壊と声調文法化 / `L4`）
13. **`G13` Inflectional Erosion & Radical Isolation**
    - 後置冠詞 `-ul/-a/-i`、残存屈折語尾、形態素境界記号を脱落・分離し、1〜2音節の孤立語幹へ侵食する（例: `reg-ul-ka il·ha·datu=vi → reg ka il ha dat vi`）。
14. **`G14` Grammatical Tonogenesis（5声調文法体系）**
    - 屈折脱落で失われた文法対立を語幹母音の声調へ転写する：
      - **高調 (`á é í ó ú`)**: 完了・過去（Perfective / Past）
      - **上昇調 (`ǎ ě ǐ ǒ ǔ`)**: 未来・条件・伝聞/反事実証拠性（Future / Irrealis / Evidential）
      - **下降調 (`â ê î ô û`)**: 否定・接続法（Negation / Subjunctive）
      - **低調 (`à è ì ò ù`)**: 属格・与格・斜格・DOM・部分冠詞（Oblique / DOM）
      - **中調 (無標 `a e i o u`)**: 無標現在・絶対格

---

## 4. 4系統の出力正書法（Orthographies）

| 正書法 (`--script`) | 対象ルート / 設計コンセプト | 主な変換規則 | 出力例 (`Rex filio gladium dedit.`) |
|---|---|---|---|
| **Standard** (`standard`) | **AUREA v9.0 GA 既定**：純ASCII 23字・Ramist古典復元音正書法（`k/w/y` は固有名原綴のみ） | 案A 24枠屈折・補助記号なし・`ei=[ei̯]` | `Rex filio gladium dedit.` (AUREA) |
| **Khimera** (`khimera`) | **L1–L4 / FUSION 既定**：音素主義ネオ・ロマンス正書法 | `qu→k`, `ph→f`, `ae/oe→e`, `c→s` (前舌母音前) / `k` (その他), `ze/sa→zə/sə` | `reg ka íl há dát ví glad àd fìl.` (L4) |
| **Abyssal** (`abyssal`) | 深淵ゴート・ロマンス異化正書法（L1–L4 / FUSION） | Khimera基底 + `·→'`, `=→:`, `k→kh`, `v→w`, `s→z`, `zə/sə→zħ`, `j→ž` | `reg kha íl há dát wí glad àd fìl.` (L4) |
| **Cyrillic** (`cyrillic`) | AUREA: 復元音キリル転記 ／ L1–L4・FUSION: バルカン・ワラキア・キリル正書法 | AUREA は発音忠実キリル（`ei→еи` 等）、崩壊ルートは合成声調記号＋`ə→ъ` 保持 | `рег ка и́л ха́ да́т ви́ глад а̀д фѝл.` (L4) |

---

## 5. CLI リファレンス

```bash
# 単文変換（デフォルト: L4 / khimera、AUREA 既定は standard）
python3 grammar_engine.py "Rex filio gladium dedit."
python3 grammar_engine.py "Rex filio gladium dedit." --level AUREA --script standard

# 破壊度・正書法指定 + 1ステップ解剖トレース
python3 grammar_engine.py "Si rex venisset, urbs staret." --level L4 --script abyssal --trace

# JSON 出力
python3 grammar_engine.py "Puer vult legere librum." --level L3 --json

# 110文ベンチマーク一括実行（古典30 + 日常20 + 高度20 + モジュール改訂20 + 学術実証20）
python3 grammar_engine.py --benchmark --level AUREA --script standard
python3 grammar_engine.py --benchmark --level L4 --script cyrillic

# SSOT同期・Python/JS 5,088件100%一致・v9.0 検証スイート一式実行（オフライン8種 ＋ ライブ1種）
python3 sync_engine_data.py --check
python3 verify_grammar_cataclysm.py
python3 verify_v6_ga_formal.py
python3 verify_v8_empirical.py
python3 verify_verb_factory.py
python3 romance_intelligibility.py --check
python3 verify_opus_interpretability.py --dry-run
python3 verify_opus_interpretability.py --live
```

---

## 6. 2ルート分岐トポロジー（Cataclysmic `L1–L4` vs Ideal `AUREA v9.0 GA / FUSION`）

既存の崩壊ルート (`L1`–`L4` / `G01`–`G14`) を非破壊で維持したまま、対極となる理想進化ルート (`AUREA v9.0 GA`: `A01`–`A08` / `FUSION`: `A01`–`A08` + `F01`–`F04`) を同一エンジン (`grammar_engine.py`)・同一ラボ (`docs/cataclysmic_latin_grammar_lab.html`)・同一検証スイート (`verify_grammar_cataclysm.py`) に統合している。

```text
Classical Latin (6格・SOV・冠詞ゼロ)
 ├── [崩壊ルート]   S1–S5 (G01–G14) → L1 → L2 → L3 → L4 (97–100%, SVO・声調孤立)
 └── [理想進化ルート] A1–A4 (A01–A08) → AUREA v9.0 GA (9.0.0-GA-PanRomanceDialectica: 34–48%, 柔軟SOV・案A変化内8/8単射24枠・純ASCII 23字・統一2語幹・EBNF・110/110冪等)
                       ├── [汎ロマンス計測] 9言語30文 PRMI (E-W Gap 0.78・厳格 pt-PT [EP] 純度)
                       ├── [対話推論レジスター] Aurea Dialectica 35文5レジスター (Opus 5.6 A/B検証)
                       └── F1–F2 (F01–F04) → FUSION (72–84%, SOV・声調5格・証拠性)
```

- **共通 CLI / JSON 契約**: `--level` に `L1 | L2 | L3 | L4 | AUREA | FUSION`、`--script` に `standard | khimera | abyssal | cyrillic` を指定可能。`--benchmark` は全110文（古典30文 `#01–#30` + 日常20文 `#31–#50` + 高度20文 `#51–#70` + モジュール改訂20文 `#71–#90` + 実証20文 `#91–#110`）を一括実行する。
- **Aurea Romana v9.0 GA & Fusion・EBNF・Claude-Dialectica 詳細仕様**: [AUREA_SPECIFICATION.md](AUREA_SPECIFICATION.md) / [aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf) / [AUREA_CLAUDE_DIALECTICA.md](AUREA_CLAUDE_DIALECTICA.md) / [pan_romance_matrix.json](pan_romance_matrix.json) / [romance_intelligibility.py](romance_intelligibility.py) を参照。
