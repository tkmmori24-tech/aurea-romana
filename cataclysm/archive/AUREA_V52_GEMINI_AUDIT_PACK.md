# Gemini Task 投入用：Aurea Romana v5.2 冗長さ・過剰設計 徹底粗探しパッケージ

## 指示プロンプト（このまま Gemini Task に渡してください）

あなたは「オッカムの剃刀（最小主義）」と「現代ロマンス5言語と地続きの生きた新古典ロマンス語としての美しさ・話しやすさ」を最優先する、容赦のない言語設計レビュアー（レッドチーム監査官）です。

以下は人工・新古典ロマンス語 **Aurea Romana v5.2**（および派生極限圧縮ルート **Fusion**）の仕様書本体と別冊付録の全文です。
**褒め言葉は一切不要**です。以下の5観点で「冗長さ・重複・過剰設計・ロマンス的違和感・自己矛盾」を徹底的に粗探しし、**「ここを削れ／統合しろ」という具体的で辛辣な削減案**を優先度順に出してください。

1. **文法・語彙機能の重複（同じことを複数手段でやっている箇所）**
2. **学習コストに対してリターンが薄い過剰設計（削っても困らないルール・活用形・モジュール）**
3. **「ロマンス的」な軽快さ・自然さを損ねている人工語臭・スコラ臭・硬直ルール**
4. **仕様書内部の自己矛盾・例外の不整合・エッジケースの破綻**
5. **もし「20〜30%削って2倍美しく・話しやすくする」なら真っ先に切るべき Top 5〜7 削減リスト（Before / After 対比つき）**

---

# 【添付本体 1】 AUREA_SPECIFICATION.md (v5.2)
# Aurea Romana & Fusion — Complete Specification (`AUREA_SPECIFICATION.md`, v5.2 Romance-Preserving Edition)

**Aurea Romana（アウレア・ロマーナ）** は、古典ラテン語の美点（冠詞ゼロ・ゼロ主語・実用4格・SOV基本語順・1語合成過去の切れ味）を最大限に活かしつつ、日常会話での障壁を現代ロマンス諸語およびラテン純正DNAの最良機能で解消した「現代の日常で実際に話せる新古典ロマンス語」である。  
**Fusion（フュージョン）** は、`AUREA` の骨格（SOV・冠詞ゼロ・人称不定詞・推量法・固有名詞保護）を保ったまま、Cataclysmic Latin `L4` の単音節化・**5声調格変化**・**証拠性接語**・**複数 `-s/=s`**・**C2-Promotion** を重ねた極限進化ルートである。

> 本仕様は **D01–D100（10分野統合）＋ v5.0（7領域拡張）＋ v5.1（スラブ語20要素比較監査・純正DNA 4モジュール）＋ v5.2（中世・近世ラテン語100テーマ審査：ランク S/A/B 厳選採用・ランク C 却下）** を統合し、既存の崩壊ルート `Cataclysmic Latin L1–L4` および全80文ベースラインとの完全非破壊・無矛盾を確認した最新版である。  
> SSOT データ源 [aurea_spec_data.json](../aurea_spec_data.json) と [sync_engine_data.py](../sync_engine_data.py) により Python / HTML-JS へ自動同期される。  
> - **知的レジスター ＆ ドキュメント運用テンプレート別冊（ランク B 隔離）**: [AUREA_TECHNICA_APPENDIX.md](../AUREA_TECHNICA_APPENDIX.md)
> - **図解付き監査報告書・長文サンプル**: [aurea_romana_v5_1_report.html](../../docs/aurea_romana_v5_1_report.html)
> - **インタラクティブ文法実験室（90文・コメニウスSVG・5言語ラダリング）**: [cataclysmic_latin_grammar_lab.html](../../docs/cataclysmic_latin_grammar_lab.html)

---

## 1. 全11分野 意思決定サマリー（D01–D100 + v5.0 / v5.1 / v5.2 統合）

| 分野 | 確定仕様（最終結論） | 衝突ゼロ・ロマンス整合ポイント |
|---|---|---|
| **1. 形容詞・副詞・語順（v5.0–v5.2 統一）** | **無標 `Adj + N`（主観・評価）／有標 `N + Adj`（分類・種別・対比）＋共起サンドイッチ `[主観Adj] + N + [分類Adj]`**。節語順は**3層柔軟 SOV**（左端トピック枠＋中央骨格 `S O V Aux`＋右端重い `PP/関係節/que補文` 外置）。全形容詞第1/2変化16形統一、比較級 `plus/minus/tam/maxime`、副詞 `-emente/-mente` | `bonum cafeum frigidum`、`clara norma technica`。4格フル一致により分離修飾のみ禁止でロマンス標準の語感を完全再現 |
| **2. 代名詞・指示詞・数詞（v5.0）** | 強形1系統・3人称性中立24形＋再帰3形＋命題代名詞 **`hoc`**＋**3系列指示詞 `iste/ipse/ille` × 2性4格＝48形**、場所副詞 `hic/istic/illic/ubi`、所有詞＝属格一本化 | `hoc` は 1単完了 `ho` と非衝突。`seis`（再帰）≠ `eis`（非再帰）。古典 `eam/id` は復活させない |
| **3. 疑問・関係・否定・伝聞** | Yes/No＝文末 `ne`、**伝聞小辞＝文末 `ke`**（`... ke ne?`）、疑問詞 SOV 原位置、4格関係詞 `qui/quem/cuis/cui`、従属接続詞6語（補文 `que` 厳守）、**相関否定 `nec`（`neque → nec` 1音節統一・伊西葡型位置依存：動詞前 `non` 不要／右外置 `non V nec`）**、否定代名詞 `non` 否定一致、禁止 `non + 命令` | `ke`（伝聞）≠ `que`（補文、`quod` 回帰却下）。`nec` は古典純正かつ重複ゼロで伊*né*/西*ni*/葡*nem* と完全同型 |
| **4. 名詞の性・中性** | **完全2性制（男・女）**、旧中性主格 `-um → -us` 統一（`-um` は対格専用）、命題述語は男性単数 `-us`、過去分詞 **`-tu` 完全不変化** | 主格 `-us` ≠ 対格 `-um` を全名詞で保証。過去分詞一致は却下済み |
| **5. 動詞・過去未来・コピュラ（v5.0）** | 1時制接続法（3単 `-t` 保持＋不規則5幹）、過去分詞コア12語以外 `-atu/-etu/-itu`、**過去未来 `Inf + ibam` 系**、**`essere` 人称不定詞**、**1語融合存在動詞 `ihabet`**、推量法 **`fi`**（受動転用厳禁） | 動作受動 `-tu est`・状態受動 `-tu sta`・推量 `-ndo/-tu fi` の3極を厳守 |
| **6. 前置詞と後続格（v5.2 20語）** | **全前置詞の後続格を対格（ACC）に100%統一**、静止 `in` vs 方向 `intro` 分離、**主要20語（20語目に `secundum` 追加）**＋実務期限 `infra / ultra / sine moram` | 伊 *secondo*/西 *según*/仏 *selon* に直結する `secundum` は元来 ACC 支配で統合コストゼロ |
| **7. 語彙・日常・軽動詞（v5.0–v5.2）** | Tier 1 固有保護 / Tier 2 帰化 / Tier 3 現代造語40語（3語以上迂言禁止・Dog Latin 3層ゲート）、**軽動詞ファクトリー6種（`facere/habere/tenere/capere/dare/ponere`）**、評価接辞 **`-in-/-on-/-astr-`** 死守、**現行ロマンス談話標識14語＋エラスムス日常修復層共存** | `pausam facere / licentiam dare / curam tenere`。現行の `allora / dunque / scusa / queso` を絶対に置換しない |
| **8. 音韻・発音・正書法** | **完全1文字1音（例外ゼロ・黙字ゼロ）の Aurea Standard**：`c=[k]`, `g=[ɡ]`, `sc=[sk]`, `gn=[ɡn]`, `h=[h]`、次末強勢（`-ía` と倒数第3のみ鋭アクセント）、中世3大音韻衝突（`ae→e`, `h`脱落, `ti→[tsi]`）を完全封印 | `amicae [amikae̯]` ≠ `amice [amike]`。エラスムス復元音韻論により G2P・TTS 分岐ゼロ |
| **9. Fusion 衝突解消** | **ベースライン5声調厳守**（主中/対低/属昇/与降/呼完高）＋証拠性 `=vi/=ke/=ra/=ze` ＆ `=ne`、複数 `-s/=s`、C2-Promotion、否定 `n-V` / 禁止 `ne-V`、Aktionsart 接頭辞保持 | 音声言語ルートとしての純度を保持（ASCII子音速記への `Fusion` 命名流用は却下） |
| **10. v5.1 純正DNA 4モジュール** | **①与格経験者＋非人称法助 (`licet/necesse`) ②不定代名詞3分類 (`-dam/-piam/-libet`) ③Aktionsart 5接頭辞 (`sub/ex/per/re/super`)＋前方分離交替 (`A [P-V] ⇄ [P A] V`) ④存在否定属格 (`non ihabet → -is`)** | スラブ語20要素監査で10項目を却下し純粋ラテン系DNAを維持 |
| **11. v5.2 レジスター隔離 ＆ コメニウス学習層** | **ランク S コア**（20語目 `secundum`・軽動詞6種・形容詞サンドイッチ・エラスムス日常修復・3層SOV・実用憲章）、**ランク A UI**（コメニウスSVG・5言語ラダリング3層アコーディオン）、**ランク B 隔離付録**（[AUREA_TECHNICA_APPENDIX.md](../AUREA_TECHNICA_APPENDIX.md)）、**90文ベンチマーク（2,160ケース100%パリティ）** | 日常口語（*Aurea Cotidiana*）と知的仕様書（*Aurea Technica*）を層別分離し、ロマンス的魅力と論理的精密性を両立 |

---

## 2. 名詞・格・性・前置詞（20語）・3層語彙・形容詞・代名詞仕様

### 2.1 完全2性制・実用4格＋任意呼格（24形完全無衝突）

奪格を廃止し、**旧中性名詞の主格 `-um` を `-us` へ統一**（`-um` は対格専用）することで完全2性制（男・女）を実現する。単数属格は全変化統一 **`-is`**、**複数属格は全変化で性連動統一（男 `-or` / 女 `-ar`）**、**与格も全変化で性連動統一（男 `-ui/-uis` / 女 `-ai/-ais`）**、第3複数対格は **`-os`**（女は `-as` / `-es` 互換）とし、衝突ゼロかつ形容詞との完全韻律一致（`omnar aetatar`, `omnor locor`）を保証する。

| 格 | 第1女性 (`puella`) 単 / 複 | 第2男性 (`librus / tempus`) 単 / 複 | 第3子音・男 (`rex / reg-`) 単 / 複 | 第3子音・女 (`aetas / aetat-`) 単 / 複 | 主な機能 |
|---|---|---|---|---|---|
| **主格 (NOM)** | `puella` / `puellae` | `librus` / `libri` | `rex` / `reges` | `aetas` / `aetates` | 主語（〜が・〜は） |
| **対格 (ACC)** | `puellam` / `puellas` | `librum` / `libros` | `regem` / `regos` | `aetatem` / `aetatos` | 直接目的語・**全前置詞の補語** |
| **属格 (GEN)** | `puellis` / `puellar` | `libris` / `libror` | `regis` / `regor` | `aetatis` / **`aetatar`** | 所有（〜の）・**部分属格**（複数は全変化 **男`-or`/女`-ar`**） |
| **与格 (DAT)** | `puellai` / `puellais` | `librui` / `libruis` | `regui` / `reguis` | **`aetatai` / `aetatais`** | 間接目的語（〜に）・使役被使役者（全変化 **男`-ui`/女`-ai`**） |
| **呼格 (VOC / 任意)** | `puella` / `puellae` | `amice` (`-e`) / `amici` | `rex` / `reges` | `aetas` / `aetates` | 呼びかけ・感嘆 |

- **旧第3変化 `-us/-or-` 中性名詞のロマンス語幹統一（v5.2）**: 古典の `tempus/tempor-`, `corpus/corpor-` のように語幹が割れる名詞は、現代ロマンス諸語（伊 *tempo/corpo*, 西 *tiempo/cuerpo*）と同じ第2変化単一語幹へ統一する（`tempus / tempum / tempis / tempor`、`corpus / corpum / corpis / corpor`）。単数 `tempum` と複数 `tempor` の語幹割れを根絶。

- **冠詞ゼロと任意指示詞**: 定・不定冠詞は義務化せず、特定が必要な場合のみ `iste` / `ille` / `un` を名詞句先頭へ任意配置する。
- **部分属格**: 物質名詞（`aqua, cafea, panis, vinus, caro, sal`）が無冠詞直接目的語になるとき `-is` を取る。

### 2.2 全前置詞の後続格統一（主要20語・100% ACC 支配・v5.2 `secundum` 追加）

旧奪格残存（`in domo / in caelo / in silva / in buso / sine mora`）を全廃し、**すべての前置詞の後続名詞・代名詞を対格（ACC）へ統一**する（`in domum, in caelum, in silvam, in busum, ad hotelum, ad horam, da eum, secundum normam, sine moram`）。

- **空間**: `in`（静止・中で）, `intro`（方向・中へ・古典ラテン純正）, `ex`（中から）, `ad`（〜へ・時刻）, `da`（〜から・**受動動作主**）, `super`, `sub`, `juxta`, `inter`
- **時間・経路**: `ante`, `post`, `per`, `durante`, `usque`（実務期限拡張：`infra`［≤期間内］, `ultra`［>超過］, `sine moram`［即時］）
- **関係・手段・基準**: `cum`, `sine`, `pro`, `de`, `contra`, **`secundum`**（**20語目・v5.2追加**：根拠・基準・観点・比例「〜によれば／〜に従って」、伊 *secondo* / 西 *según* / 仏 *selon* 直結）
  - *知的レジスター拡張（別冊）*: `praeter`（〜を除き）, `quoad`（〜に関しては）も100% ACC 支配。

### 2.3 形容詞サンドイッチ規約・副詞・3層柔軟 SOV（v5.1 + v5.2）

- **全形容詞の第1/2変化統一（16形・新規暗記ゼロ）**: 旧第3変化基本形容詞（`fortis → fortus/forta`, `tristis → tristus/trista`, `brevis → brevus/breva`, `gravis → gravus/grava`）を第1/2変化へ統一し、名詞第1/2変化と完全同一の4格語尾でフル一致させる。
  - *v5.2 ロマンス防壁*: 国際ロマンス共通語幹（`-alis / -bilis` 等）を不自然な `-alus / -bilus` へ機械変換することは禁止する。
- **形容詞の意味分業 ＆ サンドイッチ規約（v5.2）**:
  - **前置 `Adj + N`（無標）**: 主観・評価・日常描写（`bonus librus`, `clara norma`, `meis novus computatrus`）。
  - **後置 `N + Adj`（有標・合法）**: 分類・種別・客観属性・慣用（`cafeum frigidum`, `norma technica`, `Aurea Romana`, `lingua Latina`）。
  - **共起サンドイッチ**: **`[主観Adj] + N + [分類Adj]`**（例：`bonum cafeum frigidum`＝美味しい冷たいコーヒー、`clara norma technica`＝明快な技術基準）。
  - **禁止事項**: 名詞と形容詞の間に無関係な語を挟む古典詩的な分離修飾（超バトン）のみ禁止。
- **3層柔軟 SOV 配置規約（v5.2 体系化）**:
  1. **左端トピック枠**: 重い主題は `de + ACC`（日常）または `quoad + ACC`（対比・文書）で文頭へ切り出しコンマで区切る。主節の必須項を兼ねる場合は性中立 **`eum`** または命題 **`hoc`** で再受容する。
  2. **中央骨格**: `S O V Aux`（中央埋め込み禁止）。
  3. **右端外置（Extraposition）**: 重い前置詞句（`PP`）・長大関係節・`que` 補文は `V Aux` の右へ外置する。
- **比較・最上級**: `plus / minus / tam + Adj/Adv + quam`、`maxime / minime`、`valde`（`magis` 回帰却下）。
- **副詞派生**: 子音末語幹＋`-emente`、母音末語幹＋`-mente`（基本語 `bene / male` 保持）。

### 2.4 代名詞・命題代名詞 `hoc`・3系列指示詞・不定代名詞3分類・数詞

| 人称・数 | 主格 (NOM) | 対格 (ACC) | 属格 (GEN＝所有詞) | 与格 (DAT) |
|---|---|---|---|---|
| **1単 / 2単 / 3単(中立)** | `ego` / `tu` / `is` | `me` / `te` / `eum` | `meis` / `teis` / `eis` | `mai` / `tai` / `eui` |
| **1複 / 2複 / 3複(中立)** | `nos` / `vos` / `ei` | `nosem` / `vosem` / `eos` | `nosor` / `vosor` / `eor` | `nosuis` / `vosuis` / `euis` |
| **3人称再帰** | — | `se` | `seis`（自分の） | `sai` |

- **命題代名詞 `hoc`**、**3系列指示詞 48形（`iste / ipse / ille`）**、**場所副詞4語（`hic / istic / illic / ubi`）**、**不定代名詞3分類（`-dam / -piam / -libet`）**、**不変化数詞（`zero, un, du, tres...`）** は v5.0/v5.1 と完全同一。

### 2.5 3層語彙モデル・軽動詞ファクトリー6種・エラスムス的実用憲章（v5.2）

- **エラスムス的実用憲章（v5.2）**: 古典的「文法 OS の純度」と「語彙 UI の開放性」を分離する。3語以上の冗長なバチカン式迂言造語を禁止し、Dog Latin 防止3層ゲート（①意味透明性 → ②SOV・全前置詞ACC統語 → ③実証済イディオム・軽動詞ファクトリー）を適用する。
- **3層語彙モデル（Tier 番号は v5.0/v5.1 を厳守）**:
  1. **Tier 1（固有保護）**: `Tanaka`, `Kenji`, `Tokyo`, `Shinjuku`, `Python`, `iPhone`, `Visa` 等。大文字原綴を全正書法で保持し、対格 `pe`・与格 `a`・属格 `de` を前置。
  2. **Tier 2（帰化借用）**: `hotelus/hotelum`, `busus/busum`, `serverus/serverum`, `croissantus`, `ramenus`, `sushius`, `cafea`。外来動詞は第1変化 `-are`（不自然な `-are` 化を避ける場合は軽動詞ファクトリーを使用）。
  3. **Tier 3（現代造語コア40語・主格 `-us` 統一）**: IT 12語・仕事経済 10語・移動生活 10語・SNS感情 8語（[aurea_spec_data.json](../aurea_spec_data.json) を SSOT とする）。
- **軽動詞ファクトリー 6種（v5.2 ランク S 追加・現代ロマンス共通心臓部）**:
  - **`facere`**（実行・動作生成：`pausam facere`, `telelaborem facere`, `login facere`）
  - **`habere`**（状態・保有：`licentiam habere`, `tempum habere`）
  - **`tenere`**（継続・維持：`curam tenere`, `ordinem tenere`）
  - **`capere`**（開始・受容：`licentiam capere`, `initium capere`）
  - **`dare`**（授受・付与：`licentiam dare`, `veniam dare`）
  - **`ponere`**（設定・確立：`normam ponere`, `finem ponere`）
  - *二重対格回避*: 軽動詞句にさらに対象が付く場合は属格または `de / in / ad + ACC` を用いる。

---

## 3. 動詞・時制・法・態・日常会話層・v5.1 純正DNA 4モジュール

### 3.1 コア助動詞・コピュラ（6/6無衝突・機能厳守）

| 助動詞 | 現在 (6人称) | 過去・未完了 (6人称) | 役割（衝突厳禁） |
|---|---|---|---|
| **`ha` / `ava`** | `ho / has / ha / ham / hat / han` | `avo / avas / ava / avam / avat / avan` | 完了 `-tu ha` / 過去完了 `-tu ava` |
| **`sta` / `stava`** | `sto / stas / sta / stam / stat / stan` | `stavo / stavas / stava / stavam / stavat / stavan` | 進行 `-ndo sta/stava`・状態・場所・状態受動 `-tu sta/stava` |
| **`va` / `ibam`** | `vo / vas / va / vam / vat / van` | `ibam / ibas / ibat / ibamos / ibates / iban` | 近接未来 `Inf + va` / 過去未来 `Inf + ibam` |
| **`est` / `erat`** | `so / es / est / somos / estis / son` | `eram / eras / erat / eramos / erates / eran` | 本質コピュラ・動作受動 `-tu est/erat`・人称不定詞 `essero...` |
| **`ihabet`** | `ihabet` / `ihabebat` | `ihabere va` / `ihabendo fi` | 1語融合存在動詞（否定時目的語は **存在否定属格 `-is`**） |
| **`fi` (推量専用)** | `fio / fis / fi / fim / fit / fin` | （`-ndo fi` 現在推量 / `-tu fi` 過去推量） | **ルーマニア語型推量法専用**（受動転用禁止） |

- 現在3単 `-t` 保持、1語合成過去（コア12語不規則＋規則 `-vi/-vis/-vit/-vimos/-vites/-verunt`）、不変化過去分詞 `-tu`（コア12語不規則＋規則 `-atu/-etu/-itu`）、1時制接続法、条件法 `-ía / -íat`、人称不定詞 `-ro/-res/-re/-rmos/-rtes/-ren`、法助動詞 `potere/debere/volere` は v5.1 を完全維持。

### 3.2 日常会話層（ロマンス談話標識14語 ＆ エラスムス修復層共存・v5.2）

- **現行ロマンス談話標識14語（完全保持・置換禁止）**: `salve, vale, ecce, claro, bene, queso, gratias, scusa, allora, dunque, tamen, veremente, haha, immo`。
- **評価接辞（ロマンス直結・保持）**: `-in-`（縮小）/ `-on-`（増大）/ `-astr-`（軽蔑、`GEN.SG` 衝突時は `-ell-`）。`-ul-` への全面統一は不採用。
- **エラスムス流 生きた日常会話・修復4スロット・短文リアクション（v5.2 追加）**:
  - **挨拶・時間**: `Quid agis?`, `Quota hora est?`, `Ut vales?`, `Bene me habeo.`
  - **会話修復 4スロット**: ①聴取確認 `Itera, queso.` / ②意味照会 `Hoc quid sibi volet?` / ③誤り上書き `Immo, [訂正句]` / ④即座の言い換え `id est / scilicet`
  - **チャット・日常リアクション**: `Intellexi.`（了解）, `Factum.`（対応済）, `Gratum!`（助かる）, `Libenter.`（喜んで）, `Nihil est.`（どういたしまして）, `Mane!`（待って）, `Euge!`（ナイス）, `Optime!`（最高）
  - **口語リズム上限**: 日常会話・チャットは **1文12語以内・従属節1階層まで** を目安とし、書き言葉・仕様書レジスター（[AUREA_TECHNICA_APPENDIX.md](../AUREA_TECHNICA_APPENDIX.md)）と明確に分離する。

### 3.3 疑問・伝聞・否定・v5.1 純正DNA 4モジュール（完全保持）
- 文末 `ne`（Yes/No）・文末 `ke`（伝聞）、関係詞 `qui/quem/cuis/cui`、**相関否定 `nec`（`neque → nec` 1音節統一・伊西葡型位置依存：動詞前は `non` 不要 `puer nec librum habet.`、動詞右外置時のみ `non son nec A, nec B`）**、否定代名詞の否定一致 `non`、直接禁止 `non + 命令`。
- TMA 右枝分岐スタック（最大3語）、述語分裂強調、動詞連続 `-ndo + V`、2倍重複。
- v5.1 純正DNA 4モジュール：①与格経験者＋`licet/necesse` ②不定代名詞3分類 `-dam/-piam/-libet` ③Aktionsart 5接頭辞 `sub/ex/per/re/super`＋前方分離交替 `A [P-V] ⇄ [P A] V` ④存在否定属格 `non ihabet → -is`。

---

## 4. Aurea Standard 音韻・IPA および Fusion (F01–F04) 仕様

### 4.1 Aurea Standard 完全1文字1音規則（例外ゼロ・黙字ゼロ）
- 純粋5母音 `[a, e, i, o, u]`、下降二重母音（`ae, oe, ai, ui, au, eu`）は1音節扱い。
- `c=[k]`, `g=[ɡ]`, `sc=[sk]`, `gn=[ɡn]`, `h=[h]`, `qu/gu=[kʷ/ɡʷ]`, `v=[v]`, `x=[ks]`, `ph/th=[f/t]`。
- 中世3大音韻衝突（`ae/oe→e`, `h`脱落, `ti→[tsi]`口蓋化）を構造的に封印し、単一標準音韻で口頭疎通と1対1 G2P を保証。

### 4.2 Fusion 追加レイヤー（F01–F04：音声進化ルート純度保持）
- **F01** 単音節抽出・C2-Promotion・複数 `-s/=s`、**F02** ベースライン5声調格変化（中・低・昇・降・高）、**F03** 証拠性接語（`=vi/=ke/=ra/=ze`）＆疑問 `=ne`、**F04** 複合縮約（`s-V, n-V, ne-V`、Cyrillic `/j/→ј`、全出力 NFC）。

---

## 5. 90文ベンチマークコーパス構成（80文ゼロ回帰 ＋ v5.2 新規10文）

| 区分 | ID | 内容 |
|---|---|---|
| **基礎古典 30文** | `#01`–`#30` | 古典ラテン語基本構文（L1–L4 ゼロ回帰保証） |
| **日常・名言 20文** | `#31`–`#50` | 合成過去連鎖・進行・推量 `fi`・使役与格・人称不定詞・部分属格・T1/T2 |
| **高度構文 D01–D100 20文** | `#51`–`#70` | 比較級 `plus`・所有属格・指示詞4格・日時数詞・`ne`・関係節・否定一致・条件法過去・態3分離・全前置詞 ACC・Fusion |
| **v5.0/v5.1 純正DNA 10文** | `#71`–`#80` | 与格経験者・存在否定属格・不定代名詞3分類・Aktionsart・伝聞 `ke`・`licet`・過去未来 `ibam`・`hoc`・`essere`・述語分裂 |
| **v5.2 ロマンス拡張 10文** | `#81`–`#90` | 20語目 `secundum`・軽動詞6種・形容詞サンドイッチ・エラスムス修復・3層SOV＋`infra`・知的レジスター `ergo/proinde/qua`・`praeter/nisi`・ロマンス談話標識共存 |

### v5.2 ロマンス拡張 ＆ レジスター分離ベンチマーク10文（`#81`–`#90`）

| # | 入力（Aurea / Latin） | 日本語訳 | 主な検証観点 |
|---|---|---|---|
| **81** | `Secundum normam novam nos laboramos.` | 新しい基準に従って私たちは働く | v5.2:Prep20-Secundum |
| **82** | `Rex servitori licentiam dat et curam tenet.` | 王は管理者に許可を与え、気を配り続ける | v5.2:LVC-Factory |
| **83** | `Heri ego bonum cafeum frigidum bibevi.` | 昨日、私は美味しい冷たいコーヒーを飲んだ | v5.2:AdjSandwich |
| **84** | `Scusa, itera, queso; nunc intellexi, gratum!` | ごめん、もう一度言って；今わかった、助かる！ | v5.2:ErasmianRepair |
| **85** | `Quoad systemam, ego eum infra horam optimizavi.` | システムに関しては、私はそれを1時間以内に最適化した | v5.2:3LayerSOV+Infra |
| **86** | `Clara norma technica valet; ergo errorem sine moram emendamos.` | 明快な技術基準が有効だ；ゆえにバグを遅滞なく修正する | v5.2:TechReg-Ergo |
| **87** | `Omnes servitores laborant, praeter illum unum.` | あの1台を除いて、すべてのサーバが稼働している | v5.2:Quant+Praeter |
| **88** | `Ego pausam non facio, nisi opus completu est.` | 作業が完了しない限り、私は休憩を取らない | v5.2:LVC+Nisi |
| **89** | `Homo qua civis legem observat; proinde pax stat.` | 人間は市民としての資格において法を守る；したがって平和が保たれる | v5.2:Qua+Proinde |
| **90** | `Allora, factum! Libenter te adjuvare vo.` | じゃあ、対応済みだよ！喜んで君を手伝うつもりだ | v5.2:RomDisc+Erasmian |

---

# 【添付本体 2】 AUREA_TECHNICA_APPENDIX.md (v5.2 別冊)

# Aurea Technica — 知的レジスター ＆ ドキュメント運用テンプレート別冊 (`AUREA_TECHNICA_APPENDIX.md`, v5.2)

本書は **Aurea Romana v5.2** の**日常ロマンス語コア**（[AUREA_SPECIFICATION.md](../AUREA_SPECIFICATION.md)）の軽快さ・親しみやすさ・ロマンス連続性を一切損なわないよう、**ランク B（書き言葉・技術仕様・学術議論・開発運用テンプレート）** を独立レイヤーとして隔離定義した公式付録である。

> **基本分離原則**:
> 1. 日常会話（*Aurea Cotidiana*）では現行ロマンス談話標識14語（`allora, dunque, scusa, queso, veremente` 等）と軽動詞ファクトリーを優先する。
> 2. 仕様書・ADR・論文・コードレビュー（*Aurea Technica*）でのみ、本付録の論理標識・資格標識・構造タグを重ねて使用する。
> 3. **禁止事項（ランク C ガードレール）**: 本付録でも v5.1/v5.2 核文法（`fi`＝推量専用・`plus`＝比較・`que`＝補文・`-tu`＝不変化・全前置詞 ACC・性中立 `eum`/命題 `hoc`・`-in-/-on-/-astr-`）への違反、および `ly` / 強制 `-itas` / `-alus/-bilus` 機械置換 / `Fusion` 名義の ASCII 速記流用は禁止する。

---

## 1. 知的・技術レジスター語彙（Aurea Technica Lexicon）

### 1.1 推論・帰結標識 3語（日常 `dunque` と分離）
| 標識 | 機能 | 用法例 |
|---|---|---|
| **`ergo`** | 形式演繹・論理断定（ゆえに） | `Clara norma technica valet; ergo errorem sine moram emendamos.` |
| **`unde`** | 派生的含意・波及影響（ここから〜が導かれる） | `Unde latencia minus est.` |
| **`proinde`** | 実践的アクション・提言（したがって〜せよ） | `Homo qua civis legem observat; proinde pax stat.` |

### 1.2 観点・主題・限定標識（全前置詞 ACC ＆ 同格格透過）
- **資格・視点標識 `qua`（格透過・非支配）**: `[先行詞_α] qua [資格名詞_α]`。修飾対象の直後に密着させる（`Homo qua civis legem observat.`）。役割全般=`ut`、比喩=`tanquam`、厳密視点=`qua` に分離。
- **対比主題前置詞 `quoad (+ ACC)`**: 文頭トピック枠＋コンマ（`Quoad systemam, ego eum infra horam optimizavi.`）。日常の話題は `de + ACC` を用い、`quoad` は文書・議論の対比フレームに限定する。再受容代名詞は必ず v5.1 性中立 **`eum`** または命題 **`hoc`** を使う（古典の `eam / id` は不使用）。

### 1.3 定義・換言・異層ブリッジ標識
| 標識 | 意味演算 | ルール |
|---|---|---|
| **`id est (i.e.)`** | 厳密同値（A ≡ B） | 例示転用禁止 |
| **`videlicet (viz.)`** | 網羅列挙（A = {x, y, z}） | 非網羅例示 **`e.g.`** と峻別（`e.g.` と `etc.` の併用禁止） |
| **`scilicet (sc.)`** | 条件限定・省略補完（A \| C） | 挿入句として隔離し SOV や文末 `ne/ke` と干渉させない |
| **`vulgo`** | 異層ブリッジ（Tier 3 ↔ 通称・俗称） | 初出グロス用（`memoria temporaria, vulgo cache` / チャット短縮 `v.`） |
| **`sive`** | 同層エイリアス（正式名 ↔ 別名） | 初出グロス用（`API, sive interfacies programmandi` / チャット短縮 `s.`） |

### 1.4 条件・例外・量化子・抽象派生接辞
- **条件・排他4語**: `nisi`（〜でない限り / unless）、`praeter (+ ACC)`（〜を除いて / EXCEPT）、`dummodo`（〜である限り / provided that）、`nonobstante (+ ACC)`（〜にもかかわらず / override）。
- **量化子6語**: `omnis`（∀ ALL）、`nullus`（NONE）、`quidam`（∃ EXISTS）、`uterque`（二者双方）、`quislibet`（任意1つ / v5.1 不定代名詞と統一）、`unusquisque`（個別反復 FOR EACH）。
- **生産的抽象名詞接辞（3系統・ロマンス共通幹）**:
  - **`-entia`**（持続状態・内在能力：`existentia, potentia, intelligentia, persistentia`）
  - **`-tio`**（動作プロセス・結果：`definitio, probatio, acceptatio, emendatio`）
  - **`-ficatio`**（使役・変換プロセス：`verificatio, specificatio`）
  - *注意*: 機能語への強制 `-itas`（`me-itas` 等）や `-alis/-bilis` の機械的 `-alus/-bilus` 書き換えは採用しない。

### 1.5 無屈折凍結ブロック（前提・留保・法務・会計フレーズ）
文頭トピック枠（S の前＋コンマ）または動詞直前枠（O と V の間）に配置し、文末 TMA 助動詞・`ne/ke` の後ろには置かない。

- **前提・評価**: `ceteris paribus`（他条件同一で）、`a priori` / `a posteriori`、`ex ante` / `ex post`、`prima facie`（一応のところ）
- **適用条件・留保**: `mutatis mutandis`（必要な変更を加えて）、`sine qua non`（不可欠条件）、`rebus sic stantibus`（事情不変の限り）、`salvo iure`（権利留保）、`pro tempore`（暫定）、`vis maior`（不可抗力）
- **会計・実務**: `debitum`（借方/支出）、`creditum`（貸方/収入）、`summa`（合計）、`pro rata`（按分/日割り）、`residuum`（残高）
- **QA / CI 語彙**: `probatio`（テスト）、`examen`（レビュー/監査）、`norma`（基準/Lint）、`opus probatum`（検収済ビルド）、`acceptatio`（受入）、`emendatio`（Hotfix）、`defectus`（バグ）、`ordo operandi`（Runbook）

---

## 2. ドキュメント ＆ 開発運用テンプレート集（Language-External Recipes）

### 2.1 中世討論プロトコル型 ADR / RFC（Disputatio 5段構造）
```markdown
[Quaestio]    ... ne?（単一の二値命題に固定）
[Videtur 1]   ...（最強の反論・リスクを先出し）
[Videtur 2]   ...
[Sed contra]  ...（上位原則・SLA・不変条件を1行で提示）
[Respondeo]   ...（評価軸と最終決定）
[Ad 1]        Concedo / Nego / Distinguo: ...（各異議を1対1で回収）
[Ad 2]        Concedo / Nego / Distinguo: ...
```

### 2.2 幾何学的秩序型 技術仕様書（Geometric Spec 8タグ）
| タグ | 仕様書での役割 | Aurea 文法連動 |
|---|---|---|
| **`Definitio`** | 用語・型定義 | `[被定義項] [規定句] est.` |
| **`Axioma`** | システム不変条件（MUST） | 演繹命題は無標 |
| **`Postulatum`** | 外部環境前提・制約 | — |
| **`Lemma`** | 再利用される共通ロジック | — |
| **`Theorema`** | 必須要件・契約保証 | `per Axiomam N` で根拠参照 |
| **`Corollarium`** | 波及仕様・自動帰結 | `unde` と連動 |
| **`Scholium`** | 設計意図・代替案・警告（隔離ブロック） | 推測・仮説には文末 **`ke`** 併用可 |
| **`Q.E.D.`** | 受入検証完了（テスト通過） | — |

### 2.3 議会・文書ライフサイクル ＆ 参照ポインタ
- **ライフサイクル見出し**: `Proemium`（序言）→ `Agenda`（未処理議題）→ `Status`（現況）→ `Acta`（確定記録）→ `Epilogus`（総括）
- **変更履歴3分類**: `Addendum`（追記） / `Corrigendum`（仕様・論理訂正） / `Errata`（単純誤植） / `Memorandum`（備忘）
- **3極参照ポインタ**: `praefatus`（直前参照）、`supradictus`（上位節参照）、`infrascriptus`（後続節・別表参照）
- **構造箇条書き**: `IMPRIMIS`（最優先）→ `SECUNDO / TERTIO`（順序依存）→ `ITEM`（並列項目）→ `TANDEM`（フォールバック）→ `FINIS`（終端）。日付・版数は必ず ISO 8601 (`YYYY-MM-DD`) と SemVer (`v5.2.0`) を使用。

### 2.4 Issue ステータス・Git / PR レビュー・欄外注記・Loci Communes
- **Issue ワークフロー**:
  - 確定状態（`-tum`）：`Propositum`, `Approbatum`, `Reiectum`, `Completum`, `Obsolescens`
  - 継続状態（`in 〜`）：`In progressu`, `In examine`, `In suspenso`
  - 優先度・未達（`-ndum`）：`Urgens` (P0), `Cito` (P1), `Ordinarium` (P2), `Differendum` (Backlog), `Faciendum` (TODO), `Verificandum` (要検証)
- **Git コミット / Changelog / PR**:
  - Commit: `[ADD|CORR|MUT|DEL|OPT|DOC](<scope>): [対象-ACC] [動詞]`（SOV）
  - Changelog (*Tabula Mutationum*): `ADDITA` / `CORRECTA` / `DELETA`
  - PR Review: `Q.`（質問）、`EM.`（修正提案）、`NB.`（注意）、`PROBO`（承認・LGTM）
- **欄外注記プレフィクス（Glossa Ordinaria）**:
  - `☞`（必読・ブロッカー）、`※`（仕様/テスト欠落追記）、`†`（削除・非推奨提案）、`§`（条項参照）、`¶`（論点切替）
- **知識ノート / AI プロンプト（Loci Communes 5属性）**:
  - `LOCUS:`（主題・領域）、`EXCERPTUM:`（原子要約）、`FONS:`（一次出典）、`CF:`（関連リンク）、`CONTRA:`（反証・禁止事項）
- **印刷情報設計 5原則**: 冒頭 `TABULA`（TOC）＋末尾 `INDEX`（逆引き）、`RUBRICATIO`（色は構造タグ限定）、`INCIPIT`（1行目的宣言）〜 `EXPLICIT`（結論・版数署名）。

---

## 3. 採用見送り事項（ランク C 却下ログ）

本プロジェクトの「生きた新古典ロマンス語」および「5声調音声 Fusion」の純度を守るため、以下は正式に不採用とした：

1. **`fi` の受動助動詞転用・`Inf + ha` 義務迂言・`-re + sta`**（v5.1 推量法 `fi`・完了 `ha`・進行 `-ndo sta` と直接衝突）
2. **比較級 `magis` 回帰・補文 `quod` 回帰・過去分詞 `-tu` 性数一致・性表現代名詞 `eam/id`**（v5.1 確定核仕様の破壊）
3. **現行ロマンス談話標識14語（`allora / dunque / scusa / queso / veremente`）の古典置換、および `-in-/-on-/-astr-` の `-ul-` 置換**（ロマンス性の生命線を毀損）
4. **機能語・3語句への強制 `-itas`（`me-itas` 等）、メタ言語標識 `ly`、`-alis/-bilis → -alus/-bilus` 機械置換、Dog Latin 寄り造語30語**（過剰な人工語臭・SSOT 重複）
5. **ASCII 子音略記メモへの `Fusion Shorthand` 命名**（5声調音声ルート `Fusion` の概念汚染を防止）
