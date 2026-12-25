# Aurea Technica — 専門レジスター語彙別冊 (`AUREA_TECHNICA_APPENDIX.md`, v9.0 GA)

> **版数**: `v9.0.0-GA-PanRomanceDialectica`  
> **位置づけ**: 本書は [AUREA_SPECIFICATION.md](AUREA_SPECIFICATION.md)（v9.0 GA 案A完全刷新・Pan-Romance Dialectica 正式版）の §8 に基づき、知的・技術レジスター語彙集、Neo-Latin 実証に基づく専門語彙創出 3経路プロトコル、および 750語コア可読性・ロマンス安定語指針を定めた公式付録である。

---

## 1. 知的・技術レジスター確定語彙（純ASCII 23字・純正4格準拠）

### 1.1 推論・帰結標識
| 標識 | 機能 | 用法例 |
|---|---|---|
| **`dunque`** | 日常・汎用の帰結（それゆえ・じゃあ） | `Pluit; dunque in domo manemos.` |
| **`ergo`** | 論理演繹・技術仕様の帰結（ゆえに）一本化 | `Clara norma tecnica valet; ergo bugum statim emendamos.` |

> ※旧 `unde / proinde` は機能重複のため完全廃止。

### 1.2 役割・資格等位詞 ＆ 主題枠
- **役割・資格等位詞 `como`（4格コントローラ一致・格透過）**：
  - コントローラ（修飾対象）と同一の格を採ることで、主語資格と目的語資格を100%弁別する。
  - 主語一致（NOM）：`Homo como cive legem observat; ergo pax manet.` / `Elum como cive vidi.`（私は市民として彼を見た）
  - 目的語一致（ACC）：`Elum como civem vidi.`（私は彼を市民として見た）
  - ※旧 `qua / ut / tanquam` は廃止。
- **左端主題枠 `de + (NP_ACC | V-inf),`**：
  - 名詞トピック（再開代名詞必須）：`De sistemam, elum intra un horam optimizavi.`
  - 動詞トピック：`De currere, veramente currevi!`
  - ※旧 `quoad` は廃止。

### 1.3 換言・別名・例示・一般拡張標識
| 標識 | 機能 | ルール |
|---|---|---|
| **`id est (i.e.)`** | 厳密同値（A ≡ B） | 定義・言い換え専用 |
| **`sive`** | 別名・同層エイリアス | 初出グロス用（`API, sive interfacie programmandi`） |
| **`per exemplum (p.e.)`** | 非網羅例示の導入（たとえば） | Aurea 純正前置詞 `per + ACC` に完全準拠 |
| **`et cetera (etc.)`** | 非網羅列挙の末尾拡張（など） | 不変化定型句。`per exemplum` と対称配置（例：`per exemplum Pythonem, SQL-em, et cetera.`） |

> ※旧 `viz. / sc. / vulgo / v. / s.` および奪格 `exempli gratia (e.g.)` の文法内混入は廃止。制限副詞は **`solum`**（数量・範囲限定）と **`modo`**（直近時間「たった今」）に完全分離する。

### 1.4 Issue 状態・時間限定・専門実務語彙
旧中性主格 `-um` および奪格残骸を撤廃し、v9.0 GA の案A 24枠・2性制・空間/時間静止 `in + DAT`・不定詞目的 `ad + Inf`・頭字語および母音末固有名の DOOM3 ハイフン屈折に100%準拠させる：

| カテゴリ | v9.0 GA 確定語彙 | 文法根拠 |
|---|---|---|
| **確定状態（状態述語）** | `Propositus`, `Approbatus`, `Rejectus`, `Completus`, `Obsolescente` | 無標男性単数主格 `-us` / B類 `-nte` |
| **進行中状態（静止）** | `In progresso`, **`In examinei`**, `In suspenso` | 空間静止 `in + DAT`（第2 `-o`・第3 **`-ei`**） |
| **未達・アクション** | `Ad facere`, `Ad verificare`, `Urgente`, `Ordinarius` | 目的 `ad + Inf`・B類 `-e` / A類 `-us` |
| **暫定・時間限定** | `temporarie` / `pro tempum` | 公認技術閉集合副詞 `temporarie` または前置詞 `pro + ACC` 単一語幹 |
| **頭字語・母音末固有名 (DOOM3)** | `API-em / API-is / API-ei`, `JSON-em`, `SQL-em`, `CSV-em`, `AI-em`, `Claude-em`, `Suzuki-em` | 大文字頭字語・混在綴り・記号付き・`-i/-e/-u` 末固有名はハイフン第3変化 |
| **QA / CI / 技術実務** | `probatio` (F), `examen` (M), `norma` (F), `opus probatus` (M), `acceptatio` (F), `emendatio` (F), `bugus / defectus` (M), `computator` (M), `administrator` (M), `serverus` (M), `interfacie` (M), `sistema` (F), `datus / datis` (M), `virus / virusem / virusis / virusei` (M) | 案A変化内8/8単射24枠・2性制・衝突回避5語辞書準拠 |

### 1.5 外来学術引用句の隔離原則
古典ラテン語由来の奪格慣用句（*ceteris paribus*, *mutatis mutandis*, *a priori*, *a posteriori*, *prima facie* 等）を Aurea 文書内で言及する場合は、Aurea の文法体系外の**斜体の外来引用**として明示隔離し、Aurea 自身の構文内には混入させない。Aurea 内で表現する場合は `pro tempum` や `in primo aspecto` のように純正4格規則へ完全適合させる。

### 1.6 専門語彙創出 3経路プロトコル（Coinage Decision Tree — v8.0 新設）
Neo-Latin 専門語彙形成研究（H308 医療機器用語の回帰借用、H310 新語論、H050 近世科学命名、Dowson 2020 哲学語彙革新、および *antebrachium* 2026-12-17）に基づき、Aurea で新概念を命名する際は以下の優先順（Route 1 → 2 → 3）を適用する：

| 優先順 | 経路 | 構造規則 | 実例（すべて純ASCII 23字＋案A 4格） |
|---|---|---|---|
| **Route 1（最優先）** | **固有2語幹派生** | 統一P幹/S幹＋18接頭辞＋生産接尾辞（`-io` [F] / `-tor` [M] / `-bile` [B] / `-arius` [2M]）。PREMOVE 他動詞化8ベースは `-ibile` 解禁。 | `inventibile`, `transitibile`, `percursibile`, `reconstructio`, `computator` |
| **Route 2（次選）** | **構造カルク（翻訳借用）** | 国際・俗語複合構造をラテン語幹で透明再構成し、正書法正規化（`ch→c`, `ph→f`, `th→t`, `y→i`）を徹底。 | `antebracius`（2M主格／対格 `antebracium`、前腕：`ante+bracium`）, `telelabor`, `interrete`, `metrovia`, `ferrovia` |
| **Route 3（国際標準）** | **回帰借用・4格同化 / DOOM3** | ラテン語源の現代国際語・外来普通名詞は `-a` (1F) / `-us` (2M) へ積極同化（衝突5語辞書準拠）。頭字語・混在綴りは DOOM3 ハイフン第3変化。 | `serverus`, `bugus`, `sistema`, `datus`, `virus/virusem`, `JSON-em`, `CSV-em`, `API-em`, `SQL-em` |

### 1.7 可読性 750語コア規律 ＆ ロマンス安定語優先指針（v8.0 新設）
1. **750語コア可読性規律（Laurs 2026, *JoLL* 25(2)）**：ラテン語テキストの知覚難易度を最も強く規定するのは統語的複雑さよりも **「上位750語外の語彙割合（$r=0.47\text{–}0.55$）」** と **「絡み合ったヒュペルバトン（$r=0.54$）」** である。Aurea の技術文書・教材では、まず上位750語コア＋18接頭辞の透明合成で記述し、不要な低頻度古典語・不連続NPを排除する。
2. **ロマンス安定語優先 ＆ 偽友回避（Uban et al. 2026, *LChange'26* / P015）**：5大ロマンス諸語（伊・西・仏・葡・羅）間で意味ドリフトが最小な安定アンカー語（`manus, oculus, filius, dormire, bibere, aqua, rex, liber, pater, mater, nox, die` 等）を基本義そのまま維持し、意味分岐が大きい要注意語を専門定義に使う際は初出で `id est` / `sive` グロスを付す。

#### Pan-Romance 意味境界・偽友回避対照表（最小10組）
| Aurea 確定語 | Aurea 確定義 | 混同しやすい対語（確定義） | ラテン語原義 × 5ロマンス分岐メモ |
|---|---|---|---|
| **`comparare`** | 買う（日常商業：`#58`） | **`conferre`**（比較する・`cf.`） | 西*comprar*・伊*comprare*・葡*comprar* 継承義 vs 教養義「比較」を2語で完全分離 |
| **`re`** | 物事・事象（3M単幹、`re/rem/ris/rei`） | **`causa`**（原因・理由） | 仏*chose*・西伊*cosa*・葡*coisa*（`causa`→物）と原義「原因」の混同を防止 |
| **`urbs`** | 都市・市街（物理都市） | **`civitas`**（市民共同体・都市国家） | 古典 `urbs` vs 5ロマンス *città/cité/ciudad/cidade/cetate* の意味拡張境界を明確化 |
| **`bucca`** | 口（身体部位） | **`ossus`**（骨・2M） | 古典 `os`（口）vs `os`（骨）の同形衝突を汎ロマンス *bocca/bouche/boca* 採用で根絶 |
| **`tempus`** | 時間（2M単幹） | **`clima`**（気候・1F）／`tempestas`（天候） | 5ロマンス *tempo/temps/tiempo/timp* の「時間/天気」多義を技術文書で分離 |
| **`virtus`** | 美徳・特性・長所 | **`vis`**（物理力・強制力） | 古典「男らしさ/勇気」→汎ロマンス「美徳/性質」へ定着させ、物理力は `vis` へ分離 |
| **`specie`** | 種別・型（3M単幹、`specie/speciem`） | **`aspectus`**（外観・側面） | 哲学・型分類は `specie`、UI/視覚的外観は `aspectus` に整理 |
| **`liber`** | 書物・本（2M `libr-`） | **`libere`**（自由な・B類） | 古典 `liber`（本/自由）の同形を品詞・語幹（`libr-` vs `liber-`）とB類 `-e` 化で弁別 |
| **`computus`** | 口座・アカウント・計算（2M） | **`computator`**（計算機・PC・3M） | 英語借用 `*accountum` を廃し、5ロマンス *conto/compte/cuenta/conta/cont* 直結語へ統一 |
| **`rete`** | 網・ローカルネットワーク（3M） | **`interrete`**（インターネット・3M） | 西葡 *red/rede* の生混入を廃し、ラテン直系 `rete / retes` と合成語 `interrete` を一貫化 |

---

## 2. 言語仕様外（Out-of-Scope）事項の分離

旧 v5.2 別冊に混在していたプロジェクト運用テンプレート（Disputatio ADR、幾何学8タグ、議会見出し、Git/PR コミット規約、欄外記号）は、自然言語/人工言語の文法仕様ではないため **Aurea Romana v9.0 GA の言語仕様から完全分離** した。
