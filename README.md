# Romance Phonology & Latin Laws (`romance-phonology`)

古典・俗ラテン語から現代ロマンス諸語（Core 5：**イタリア語・フランス語・スペイン語・ヨーロッパポルトガル語 [`pt-PT` / EP]・ルーマニア語** ＋ Extended 4：**サルデーニャ語・カタルーニャ語・オック語・ガリシア語**）への音韻・正書法・形態音韻変化、破滅ロマンス語（Lăąy Rhămęy）、および新古典標準語 **Aurea Romana v9.0 GA (`9.0.0-GA-PanRomanceDialectica`)** を決定論的な法則体系として統合分析・検証するための **Antigravity 独立プラグインプロジェクト**（`plugin.json` v3.0.0）です。

## 収録構成

```text
romance-phonology/
├── .gitignore                                               # Pythonキャッシュ・OS一時ファイル除外
├── plugin.json                                              # Antigravity プラグインマニフェスト (v3.0.0)
├── README.md                                                # 本ドキュメント
├── assets/
│   └── logo.svg                                             # プラグインロゴ（SVG）
├── skills/
│   └── romance-phonology/
│       ├── SKILL.md                                         # メインスキル（導出・逆引き・比較手順）
│       └── references/
│           ├── romance_diachronic_phonology_laws.md         # 変換方程式・2不変量・6生成法則・8パラメータ行列・9言語拡張・EP規約
│           ├── orthography_and_doublets_reference.md        # 9言語ロードマップ・同一スペル異IPA表・二重語10大対照・EP純度規約
│           └── cognate_30_master_table.md                   # 厳選コグネイト30語＋IPA＋法則タグ完全対照表
├── cataclysm/
│   ├── engine.py                                            # 音韻変換エンジン（Cataclysmic Romance L1–L4）
│   ├── SPECIFICATION.md                                     # 音韻変換エンジン仕様書
│   ├── synthesize_cicero.py                                 # キケロ『アルキアス弁護論』3音声合成スクリプト（Gemini TTS・既定MP3）
│   ├── audio/                                               # キケロ聴き比べ音声（MP3 / WAV）
│   ├── verify_cataclysm.py                                  # 音韻変換検証スイート（コグネイト30語・形態対立・HTML-JS 628件一致）
│   ├── grammar_engine.py                                    # 文法変換エンジン（崩壊 L1–L4 G01–G14 / 理想 AUREA v9.0 GA・110/110冪等 / FUSION非破壊維持）
│   ├── aurea_spec_data.json                                 # Aurea Romana v9.0 GA SSOTデータ源（案A 24枠・PREMOVE・110文）
│   ├── aurea_v9_grammar.ebnf                                # Aurea Romana v9.0 GA 形式文法仕様（ISO-14977 EBNF・SOV否定スコープ）
│   ├── sync_engine_data.py                                  # SSOT自動同期・検証スクリプト（3種JSON → Python & HTML-JS）
│   ├── verb_factory.py                                      # v9.0 GA 継承動詞合成ファクトリ（18接頭辞PREMOVE 3次元・他動化8語-bile解放・462/1,690/2,970語）
│   ├── aurea_v6_verbs_generated.json                        # 動詞合成ファクトリ生成カタログ（1,690語 / 8,450派生形・PREMOVE付・Minify済）
│   ├── aurea_morph_analyzer.py                              # v9.0 GA 双方向GFスマートパラダイム合成＆階層バックオフ形態素解析器（110文100% LR(1)解決）
│   ├── pan_romance_matrix.json                              # 汎ロマンス9言語（IT/FR/ES/PT-PT[EP]/RO + SC/CA/OC/GL）30文対照行列＆EP純度ルール SSOT
│   ├── romance_intelligibility.py                           # PRMI相互理解度・E-W Gap / Minimax / Centroid計算＆厳格 pt-PT (EP) 純度検証エンジン
│   ├── AUREA_CLAUDE_DIALECTICA.md                           # Aurea Claude-Dialectica（Claude語）5レジスター公式スタイルガイド
│   ├── aurea_claude_benchmarks.json                         # Claude-Dialectica 35文ゴールドベンチマーク（25文5レジスター＋10文対抗テスト）
│   ├── verify_opus_interpretability.py                      # Opus 5.6 解釈性ベンチマーク検証器（--dry-run 0トークン監査 / --live A/B評価）
│   ├── opus_audit_report.json                               # claude-opus-5-6 ライブA/B監査レポート（ADV 8文通過率 87.5%[7/8]→Spec-Assisted 100.0%[8/8], CD 10/25文平均忠実度 92.1%[通過9/10]）
│   ├── GRAMMAR_SPECIFICATION.md                             # 文法変換エンジン仕様書（G01–G14・2ルート分岐トポロジー・v9.0 GA対応）
│   ├── AUREA_SPECIFICATION.md                               # Aurea Romana v9.0 GA 統合仕様書（§0–§9）
│   ├── AUREA_V6_BENCHMARK_90.md                             # Aurea Romana v9.0 GA 全110文ベンチマーク正本（純ASCII 23字・IPA[ei̯]付・110/110冪等）
│   ├── AUREA_V6_VERB_DERIVATION_LEXICON.md                  # 462動詞・統一2語幹 連鎖派生辞典（PREMOVE 3次元＆他動化-bile対応・100% verb_factory.py パリティ）
│   ├── AUREA_TECHNICA_APPENDIX.md                           # Aurea Technica v9.0 GA 専門レジスター語彙別冊（3ルート造語決定木・et cetera・偽友境界表）
│   ├── archive/                                             # 歴史アーカイブ（v5.2/v6.0 草案・設計行列・監査パック4文書＋案内README）
│   ├── verify_verb_factory.py                               # 動詞ファクトリ検証スイート（462語パリティ・PREMOVE 3次元・他動化8語-bile解放・10不規則過去衝突ゼロ）
│   ├── verify_grammar_cataclysm.py                          # 文法自動検証スイート（Python/JS 5,088件100%一致・110/110冪等性・v7/v8/v9統語回帰・L1–L4/FUSION非破壊）
│   ├── verify_v6_ga_formal.py                               # v9.0 GA 形式検証器（24枠変化内8/8単射・固有名4格・ei=[ei̯]・LR(1)・SSOT整合・461例文）
│   └── verify_v8_empirical.py                               # 実証監査ゲート（Kodner許容原理誠実監査・P-stem/PREMOVE S-stem 0.0-bit分離・反使役3分割・GF/Backoff 110文）
├── docs/
│   ├── cataclysmic_latin_grammar_lab.html                   # 文法変換インタラクティブ実験室（L1–L4 vs AUREA v9.0 GA [110文・9言語PRMI・Claude語35文・Opus監査] vs FUSION）
│   ├── cataclysmic_latin_lab.html                           # 音韻変換インタラクティブ実験室（L1–L4・キケロ音声聴き比べ付）
│   ├── romance_phonology_compendium.html                    # ブラウザ閲覧用・ロマンス諸語音韻・正書法 完全総覧HTML（SVG図表入り）
│   ├── romance_grammar_compendium.html                      # ブラウザ閲覧用・ロマンス諸語文法大転換 50主題横断リファレンスHTML（SVG図表入り）
│   └── aurea_romana_v5_1_report.html                        # 歴史アーカイブ：Aurea Romana v5.1 仕様・比較監査報告書
└── tests/
    └── test_v9_wave_gates.py                                # Wave 0–4 不変ゲート自動テストスイート
```

### クイックリンク（ブラウザ実験室・仕様正本）

- **実験室**: [文法ラボ (Aurea v9.0 GA / 9言語PRMI / Claude語 / L1–L4 / FUSION)](docs/cataclysmic_latin_grammar_lab.html) ｜ [音韻ラボ (Lăąy Rhămęy)](docs/cataclysmic_latin_lab.html)
- **ロマンス諸語比較総覧**: [音韻・正書法総覧](docs/romance_phonology_compendium.html) ｜ [文法50主題リファレンス](docs/romance_grammar_compendium.html)
- **Aurea v9.0 GA 仕様・言語資産**: [統合仕様書](cataclysm/AUREA_SPECIFICATION.md) ｜ [形式EBNF](cataclysm/aurea_v9_grammar.ebnf) ｜ [110文ベンチマーク](cataclysm/AUREA_V6_BENCHMARK_90.md) ｜ [462動詞辞典](cataclysm/AUREA_V6_VERB_DERIVATION_LEXICON.md) ｜ [Technica別冊](cataclysm/AUREA_TECHNICA_APPENDIX.md)
- **汎ロマンス9言語 ＆ Claude語**: [9言語PRMI行列](cataclysm/pan_romance_matrix.json) ｜ [PRMIエンジン](cataclysm/romance_intelligibility.py) ｜ [Claude-Dialecticaガイド](cataclysm/AUREA_CLAUDE_DIALECTICA.md) ｜ [35文ベンチマーク](cataclysm/aurea_claude_benchmarks.json) ｜ [Opus 5.6監査結果](cataclysm/opus_audit_report.json)
- **崩壊エンジン仕様・履歴**: [音韻仕様](cataclysm/SPECIFICATION.md) ｜ [文法仕様](cataclysm/GRAMMAR_SPECIFICATION.md) ｜ [v5.1 歴史アーカイブ](docs/aurea_romana_v5_1_report.html) ｜ [過去監査アーカイブ](cataclysm/archive/README.md)

## Aurea Romana v9.0 GA (`9.0.0-GA-PanRomanceDialectica`) 統合アーキテクチャ ＆ 実測指標

v7.0/v8.0 の実証基盤（案A24枠・純ASCII 23字・Ramist古典復元音G2P・反使役3分割・行為者与格禁止・3ルート造語・GF双方向形態素解析）を非破壊継承しつつ、v9.0 では **Plan A 完全刷新・形式EBNF・汎ロマンス9言語 PRMI 計測・Claude-Dialectica（35文5レジスター）** を統合しました。

1. **Plan A 完全刷新 ＆ 形式EBNF（[`aurea_v9_grammar.ebnf`](cataclysm/aurea_v9_grammar.ebnf)）**:
   - **変化内 8/8 単射（0衝突）**: 1F/2M/3MF 各パラダイム内の8枠すべてが完全単射（変化横断のメタシンクレティズム `-is/-ei/-i/-ibus` および `filia/filius`・`mei/tui/sui/nostri/vostri` の語彙/品詞横断共有は仕様上で明示管理）。第3変化 `-is/-es` 単数主格は `-e` へ正規化し（`cive, cane, pane, die, re`）、前置詞は `da → ab`・`secundum → conforme`（21語閉集合）、前置2語属格固定、母音末 `-i/-e/-u` 固有名 DOOM3 屈折（`Suzuki-em`, `Claude-is`, `in Kobe-ei`）を導入。
   - **ISO-14977 EBNF**: SOV 様相否定スコープ（`Inf non Modal` vs `non Inf Modal`）と前置詞補部境界を形式化。
2. **誠実な数理・派生エントロピー監査（[`verify_v8_empirical.py`](cataclysm/verify_v8_empirical.py)）**:
   - **P-stem / PREMOVE S-stem 分離 0.000-bit 派生エントロピー**: 2,970拡張動詞全体で `H(-or/-io | S-stem) = 0.000/0.000 bits`、一般他動詞の `H(-bile | P-stem, conj_rule) = 0.000 bits`、PREMOVE 他動化移動複合8語の `H(-bile | S-stem, PREMOVE) = 0.000 bits`（例外語彙 `visibile / stabile` を明示計上・架空 WFL `-bile` 0件）。
   - **Kodner (2022) 許容原理の同一粒度監査**: 閉じた記憶語根群の超過（20-core `e_S=17 > theta_20=6.68`, 30-core `e_S=23 > theta_30=8.82`）を隠さず報告しつつ、開放語彙・経験動詞では `e_irreg = 0/78`、接頭辞合成サンドヒ例外 `25 << theta_462 = 75.30` を検証。
3. **汎ロマンス9言語 PRMI ＆ 厳格ヨーロッパポルトガル語（`pt-PT` / EP）純度（[`pan_romance_matrix.json`](cataclysm/pan_romance_matrix.json) / [`romance_intelligibility.py`](cataclysm/romance_intelligibility.py)）**:
   - **9言語30文並列対照**: Core 5（`it / fr / es / pt-PT / ro`）＋ Extended 4（`sc / ca / oc / gl`）＋ 古典ラテン語 `la` を収録（`AureaMorphAnalyzer` 276トークン 0未解決・EP純度違反 `0件`）。
   - **PRMI 実測指標**: Aurea Romana v9.0 は **East-West Gap = 0.78**（East `51.72%` vs West `50.94%`, South `54.98%`, Cross-Avg `51.56%`, Core 5 `51.05%`, Ext 4 `52.20%`, Minimax worst-case `ro` 距離 `53.86`）を達成し、全自然ロマンス9言語の中で最小の東西非対称性を示す（一方、Minimax最小距離ではオック語 `52.86` が1位、全体平均PRMIではガリシア語 `59.68%` が1位であることも非粉飾で報告）。
   - **厳格 `pt-PT` (EP) 純度**: 進行相 `estar a + Inf`、`tu` 保持、平叙主節の標準的 enclisis、EP語彙（`telemóvel / ecrã / ficheiro / autocarro / comboio / utilizador / eliminar / pequeno-almoço`）を自動検証。
4. ***Aurea Claude-Dialectica* 35文5レジスター ＆ `claude-opus-5-6` A/B 実測監査（[`AUREA_CLAUDE_DIALECTICA.md`](cataclysm/AUREA_CLAUDE_DIALECTICA.md) / [`verify_opus_interpretability.py`](cataclysm/verify_opus_interpretability.py)）**:
   - 5レジスター25文（`CD-01..CD-25`: メタ認知的留保・法務様相否定・文学心理・口語皮肉・AI自己言及）＋対抗曖昧性10文（`ADV-01..ADV-10`）の計35文を収録。
   - **オフライン乾燥検証（`--dry-run`）**: 35文・342形態素トークン（0未解決）・133件の `gold_morph_checks`・0件のEP違反を機械検証。
   - **ライブ `claude-opus-5-6` A/B 評価（[`opus_audit_report.json`](cataclysm/opus_audit_report.json)）**: 仕様非提示の **Blind ADV（8文 `ADV-01..08`）通過率 87.5%**（`7/8 = 0.875`）→ 仕様圧縮ダイジェスト提示の **Spec-Assisted ADV（8文）通過率 100.0%**（`8/8 = 1.0`）、**Blind 5-Register CD（25文中10文サンプル）平均忠実度 92.1%**（`0.921`、厳格合否通過率 `9/10 = 90.0%`）。

### 検証コマンド一覧（オフライン 8 スイート ＋ ライブ Opus 5.6 監査 1 スイート）

```powershell
# オフライン検証 8 スイート（すべて EXIT=0）
python cataclysm\sync_engine_data.py --check
python cataclysm\verify_verb_factory.py
python cataclysm\verify_grammar_cataclysm.py
python cataclysm\verify_v6_ga_formal.py
python cataclysm\verify_v8_empirical.py
python cataclysm\verify_cataclysm.py
python cataclysm\romance_intelligibility.py --check
python cataclysm\verify_opus_interpretability.py --dry-run

# ライブ Opus 5.6 解釈性 A/B 監査（API 実行・opus_audit_report.json 更新）
python cataclysm\verify_opus_interpretability.py --live
```

## Antigravity への導入方法

### 方法1：グローバルプラグインとして配置（推奨・全ワークスペースで利用）
Windows 環境の Antigravity プラグインローダーはジャンクション（ReparsePoint）をスキップするため、実ディレクトリとして `~/.gemini/config/plugins/romance-phonology` へコピー配置します（編集後の再同期にも同じコマンドを使えます）。

```powershell
# PowerShell（実ディレクトリとしてクリーン配置・更新同期：__pycache__ / 無圧縮 .wav を除外）
robocopy "C:\Users\tkm-m\Projects\romance-phonology" `
  "$env:USERPROFILE\.gemini\config\plugins\romance-phonology" `
  /MIR /XD __pycache__ .git /XF *.pyc *.wav
```

### 方法2：特定ワークスペースのみで利用
対象リポジトリの `.agents/plugins/romance-phonology` に配置するか、`.agents/plugins.json` でパスを登録します。

## 含まれるスキルと主なユースケース

- **`romance-phonology` スキル**（オンデマンド読み込み / Progressive Disclosure）
  1. **順方向導出**：ラテン語語根から9言語（Core 5 ＋ Extended 4）の綴り・IPAを5ステップ方程式で予測
  2. **化石シグナル逆算**：現代1言語の綴り（仏の `^`・`ch-`、西の無音 `h-`、羅の `-pt-`、`pt-PT` EP の鼻母音・`estar a + Inf` 等）から原形と他言語コグネイトを復元
  3. **二重語（Doublets）判別**：民衆継承語と教養語を6つの音韻試験紙で仕分け
  4. **形態音韻論の解説**：ブーツ動詞・不規則複数・性交替・EP接語位置の背後にある歴史音韻・統語法則を解明
  5. **多言語同時学習（ラダリング）＆ Aurea v9.0 運用**：伊・西をアンカーに9言語差分と *Aurea Dialectica* による精密推論を支援
