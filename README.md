# Romance Phonology & Latin Laws (`romance-phonology`)

古典・俗ラテン語から現代ロマンス5言語（**イタリア語・フランス語・スペイン語・ポルトガル語・ルーマニア語**）への音韻・正書法・形態音韻変化を、決定論的な法則体系として分析・導出・同時学習するための **Antigravity 独立プラグインプロジェクト** です。

## 収録構成

```text
romance-phonology/
├── .gitignore                                               # Pythonキャッシュ・OS一時ファイル除外
├── plugin.json                                              # Antigravity プラグインマニフェスト (v2.0.0)
├── README.md                                                # 本ドキュメント
├── assets/
│   └── logo.svg                                             # プラグインロゴ（SVG）
├── skills/
│   └── romance-phonology/
│       ├── SKILL.md                                         # メインスキル（導出・逆引き・比較手順）
│       └── references/
│           ├── romance_diachronic_phonology_laws.md         # 変換方程式・2不変量・6生成法則・8パラメータ行列・Aureaブリッジ
│           ├── orthography_and_doublets_reference.md        # 5言語ロードマップ・同一スペル異IPA表・二重語10大対照
│           └── cognate_30_master_table.md                   # 厳選コグネイト30語＋IPA＋法則タグ完全対照表
├── cataclysm/
│   ├── engine.py                                            # 音韻変換エンジン（Cataclysmic Romance L1–L4）
│   ├── SPECIFICATION.md                                     # 音韻変換エンジン仕様書
│   ├── synthesize_cicero.py                                 # キケロ『アルキアス弁護論』3音声合成スクリプト（Gemini TTS・既定MP3）
│   ├── audio/                                               # キケロ聴き比べ音声（MP3 / WAV）
│   ├── verify_cataclysm.py                                  # 音韻変換検証スイート（コグネイト30語・形態対立）
│   ├── grammar_engine.py                                    # 文法変換エンジン（崩壊 L1–L4 G01–G14 / 理想 AUREA v8.0 GA・110/110冪等 / FUSION非破壊維持）
│   ├── aurea_spec_data.json                                 # Aurea Romana v8.0 GA SSOTデータ源（学術実証基盤・案Aゼロ衝突24枠・PREMOVE・110文）
│   ├── sync_engine_data.py                                  # SSOT自動同期・検証スクリプト（JSON → Python & HTML-JS）
│   ├── verb_factory.py                                      # v8.0 GA 継承動詞合成ファクトリ（18接頭辞PREMOVE 3次元メタデータ・他動化8語-bile解放・462/1,690/2,970語）
│   ├── aurea_v6_verbs_generated.json                        # 動詞合成ファクトリ生成カタログ（1,690語 / 8,450派生形・PREMOVE付・Minify済）
│   ├── aurea_morph_analyzer.py                              # v8.0 GA 双方向GFスマートパラダイム合成＆階層バックオフ形態素解析器（110文100% LR(1)解決）
│   ├── GRAMMAR_SPECIFICATION.md                             # 文法変換エンジン仕様書（G01–G14・2ルート分岐トポロジー・v8.0 GA対応）
│   ├── AUREA_SPECIFICATION.md                               # Aurea Romana v8.0 GA 学術実証基盤 統合仕様書（§0–§9）
│   ├── AUREA_V6_BENCHMARK_90.md                             # Aurea Romana v8.0 GA 全110文ベンチマーク正本（純ASCII 23字・IPA[ei̯]付・110/110冪等）
│   ├── AUREA_V6_VERB_DERIVATION_LEXICON.md                  # 462動詞・統一2語幹 連鎖派生辞典（PREMOVE 3次元＆他動化-bile対応・100% verb_factory.py パリティ）
│   ├── AUREA_TECHNICA_APPENDIX.md                           # Aurea Technica v8.0 GA 専門レジスター語彙別冊（3ルート造語決定木・et cetera・偽友境界表）
│   ├── archive/                                             # 歴史アーカイブ（v5.2/v6.0 草案・設計行列・監査パック4文書＋案内README）
│   ├── verify_verb_factory.py                               # 動詞ファクトリ検証スイート（462語パリティ・PREMOVE 3次元・他動化8語-bile解放・10不規則過去衝突ゼロ）
│   ├── verify_grammar_cataclysm.py                          # 文法自動検証スイート（Python/JS 100%パリティ・110/110冪等性・v7.0/v8.0統語回帰・L1–L4/FUSION非破壊）
│   ├── verify_v6_ga_formal.py                               # v8.0 GA 形式検証器（24枠8/8単射・固有名4格・ei=[ei̯]・LR(1)・SSOT整合・461例文）
│   └── verify_v8_empirical.py                               # v8.0 GA 学術実証監査ゲート（Kodner許容原理・Pellegrini 0.0-bitエントロピー・反使役3分割・領域完全性・GF/Backoff 110文）
└── docs/
    ├── cataclysmic_latin_grammar_lab.html                   # 文法変換インタラクティブ実験室（L1–L4 vs AUREA v8.0 GA [110文検索＆パラダイムエクスプローラー付] vs FUSION）
    ├── cataclysmic_latin_lab.html                           # 音韻変換インタラクティブ実験室（L1–L4・キケロ音声聴き比べ付）
    ├── romance_phonology_compendium.html                    # ブラウザ閲覧用・5言語音韻・正書法 完全総覧HTML（SVG図表入り）
    ├── romance_grammar_compendium.html                      # ブラウザ閲覧用・5言語文法大転換 50主題横断リファレンスHTML（SVG図表入り）
    └── aurea_romana_v5_1_report.html                        # 歴史アーカイブ：Aurea Romana v5.1 仕様・比較監査報告書
```

### クイックリンク（ブラウザ実験室・仕様正本）

- **実験室**: [文法ラボ (Aurea v8.0 GA / L1–L4 / FUSION)](docs/cataclysmic_latin_grammar_lab.html) ｜ [音韻ラボ (Lăąy Rhămęy)](docs/cataclysmic_latin_lab.html)
- **5言語比較総覧**: [音韻・正書法総覧](docs/romance_phonology_compendium.html) ｜ [文法50主題リファレンス](docs/romance_grammar_compendium.html)
- **Aurea v8.0 GA 仕様正本**: [統合仕様書](cataclysm/AUREA_SPECIFICATION.md) ｜ [110文ベンチマーク](cataclysm/AUREA_V6_BENCHMARK_90.md) ｜ [462動詞辞典](cataclysm/AUREA_V6_VERB_DERIVATION_LEXICON.md) ｜ [Technica別冊](cataclysm/AUREA_TECHNICA_APPENDIX.md)
- **崩壊エンジン仕様・履歴**: [音韻仕様](cataclysm/SPECIFICATION.md) ｜ [文法仕様](cataclysm/GRAMMAR_SPECIFICATION.md) ｜ [v5.1 歴史アーカイブ](docs/aurea_romana_v5_1_report.html) ｜ [過去監査アーカイブ](cataclysm/archive/README.md)

## Aurea Romana v8.0 GA (`8.0.0-GA-EmpiricalFoundations`) の6大実証アップグレード ＆ 検証コマンド

v7.0 GA の全基盤（案Aゼロ衝突24枠・固有名4格ハイブリッド屈折・純ASCII 23字・`Vamos,` 勧誘・時間 `in+DAT`・所有詞A類屈折・純粋論理否定 `non`・`ei=[ei̯]`・`#01–#90`）を 100% 非破壊継承しつつ、2025–2026年のラテン語・ロマンス語理論言語学・計算言語学の一次論文知見を 6 つの柱として統合した。

1. **反使役3分割＆行為者与格の完全禁止（Ongenae 2026 / Mateu 2026）**: 外的動作主・道具・自然力（Force）は `per + ACC` 動作受動（再帰 `se` 禁止）、内的自発変化は `se + 3人称能動`、結果状態は `PP_A + sta`、動形容詞行為者与格（`mihi legendus est`）も `per me legendus est` へ統一。
2. **数理・実証監査ゲート（`verify_v8_empirical.py`）**: Kodner (2022) 許容原理（$\theta_N = N/\ln N$: 10不規則過去・30不規則S幹 $\ll \theta_{462} \approx 75.3$）、Pellegrini et al. (2026) 派生条件付きエントロピー $H(\text{Deriv}\mid\text{S-stem}) = 0.000\text{ bits}$＆WFL架空 `-bile` ゼロ、Storme/Ainsworth/LRFG 24枠ゼロ衝突、Spevak/Laurs (2026) 領域完全性（超転位0件）。
3. **PREMOVE 3次元接頭辞メタデータ＆他動化 `-bile` ホワイトリスト（Farina et al. 2026）**: 18接頭辞に `spatial_vector / telicity_shift / valency_effect` を付与し、他動化移動複合動詞8語（`adire / inire / subire / transire / invenire / contravenire / praevenire / percurrere`）に統一S幹＋`-ibile`（`inventibile / transitibile`）を解放（純粋自動詞ガードは厳格維持）。
4. **統語・語用精密化**: 冠詞ゼロ×完了3項対立（Danckaert & Schaden 2026: `-u ha` vs 一致形容詞 `habeo` vs `sta`）、人称領域指示詞（`ist / ill`＋`ipse`）、ルーマニア型2法 `etsi` 譲歩節（事実＝直説法／仮定＝条件法）、推論否定コピュラ `Non est que + 直説法`、制限副詞 `solum` vs `modo`。
5. **語彙科学 ＆ *Aurea Technica* v8.0**: 3ルート造語決定木（固有語幹 `antebracium` ＞ 統一S幹派生 `inventibile` ＞ T1ハイフン屈折 `SQL-em`）、一般拡張子 `et cetera (etc.)`、750語コア可読性＆Uban (2026) ロマンス安定語彙指針。
6. **双方向 GF スマートパラダイム合成 ＆ 階層バックオフ形態素解析器（`aurea_morph_analyzer.py`）**: 110文ベンチマーク全トークンの決定論的レンマ復元・形態素分割・LR(1) 格確定（100% ラウンドトリップ）。

```powershell
python cataclysm\sync_engine_data.py --check
python cataclysm\verify_verb_factory.py
python cataclysm\verify_grammar_cataclysm.py
python cataclysm\verify_v6_ga_formal.py
python cataclysm\verify_v8_empirical.py
python cataclysm\verify_cataclysm.py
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
  1. **順方向導出**：ラテン語語根から5言語の綴り・IPAを5ステップ方程式で予測
  2. **化石シグナル逆算**：現代1言語の綴り（仏の `^`・`ch-`、西の無音 `h-`、羅の `-pt-` 等）から原形と他4言語を復元
  3. **二重語（Doublets）判別**：民衆継承語と教養語を6つの音韻試験紙で仕分け
  4. **形態音韻論の解説**：ブーツ動詞・不規則複数・性交替の背後にある歴史音韻法則を解明
  5. **5言語同時学習（ラダリング）**：伊・西をアンカーに仏・葡・羅の差分フィルターで定着支援
