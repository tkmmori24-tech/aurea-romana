# Aurea Claude-Dialectica — 対話・推論・批判的思考レジスター公式スタイルガイド（v9.0 GA）

> **版数**: `v9.0.0-GA-PanRomanceDialectica`（案A完全刷新・純ASCII 23字・表現力補強8項目・形式EBNF準拠）  
> **位置づけ**: 本書は、[AUREA_SPECIFICATION.md](AUREA_SPECIFICATION.md) および形式文法 [aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf) を基盤に、AI対話・メタ認知的留保・様相論理・構造化推論・コードレビュー・文学的心理描写を担う **「Claude語」（*Aurea Dialectica / Dialogica*）** レジスターの公式文体・論理・統語ガイドである。  
> **関連文書・検証資産**:
> - 統合言語仕様正本: [AUREA_SPECIFICATION.md](AUREA_SPECIFICATION.md)
> - 形式文法仕様（ISO-14977 EBNF）: [aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf)
> - 専門レジスター語彙別冊: [AUREA_TECHNICA_APPENDIX.md](AUREA_TECHNICA_APPENDIX.md)
> - 全110文ベンチマーク正本: [AUREA_V6_BENCHMARK_90.md](AUREA_V6_BENCHMARK_90.md)
> - 双方向スマート・パラダイム ＆ 汎用形態素解析器: [aurea_morph_analyzer.py](aurea_morph_analyzer.py)
> - 汎ロマンス9言語対照行列 ＆ PRMI距離エンジン: [pan_romance_matrix.json](pan_romance_matrix.json) / [romance_intelligibility.py](romance_intelligibility.py)
> - Wave 3 連動資産: `aurea_claude_benchmarks.json`（35文ゴールド・ベンチマーク）／ `verify_opus_interpretability.py`（Opus 5.6 解釈性検証器）

---

## 0. レジスター設計憲章（v9.0 GA 不変則）

*Aurea Dialectica* は、技術仕様記述の別冊 [AUREA_TECHNICA_APPENDIX.md](AUREA_TECHNICA_APPENDIX.md) を補完し、**「不確実性を誠実に較正し、様相・否定スコープを曖昧さゼロで記述し、根拠と反証を構造化し、AI自己言及と人間的ニュアンスを両立させる」** ために設計された。すべての例文・運用文は以下の6つの v9.0 GA 憲章を厳守する。

1. **純ASCII 23字 ＋ T1 固有名パススルー**: 屈折語彙は純ASCII 23字（`a–z` から `k, w, y` を除いた文字、鋭アクセント・マクロン一切禁止）で記し、`k / w / y`・記号・大文字混在は T1 固有名・頭字語（`Claude`, `Suzuki`, `Kobe`, `Kyushu`, `API`, `JSON`, `CSV`, `AI`, `Python`, `Tokyo`）の語幹にのみ保持する。
2. **指示限定詞の厳密不変化**: 名詞に前置する指示限定詞は不変化の **`ist`**（発話参加者・近領域）および **`ill`**（非参加者・照応領域）のみを用いる（単数限定縮約 `istun / illun` 可）。名詞前に単体代名詞形（`iste / isto / illum` 等）を置くことは厳禁とする。
3. **Plan-A 第3変化 `-e` 主格正規化**: 旧 `-is / -es` 単数主格はすべて **`-e`** へ正規化する（`cive, cane, pane, hoste, die, re, specie, facie, interfacie, serie, fide`）。複数主格は `-i`（`civi, militi, regi`）、複数対格は `-s`（`cives, reges`）。
4. **Plan-A 前置詞21語刷新**: 起点は **`ab + ACC`**、準拠は **`conforme + ACC`** を用いる（命令 `da`・序数 `secundus` との同形衝突を根絶）。空間・時間静止は `in / sub / super + DAT`、方向は `+ ACC`、他18前置詞は 100% `ACC` 支配。
5. **前置2語属格固定 ＆ 領域完全性**: `Adj.GEN + N.GEN`（例：`Bonis regis filius`, `Magnis serveris defectus`）は主要部名詞の直前に前置固定し、後置修飾には必ず `de + NP_ACC` を用いる。分断 NP（ヒュペルバトン）は禁止。
6. **禁止ゾンビ語彙ゼロ**: `meo/tuo/suo` 不変化所有詞、節内否定一致、架空同化語や旧実験形などの廃止形式を一切混入させない。

### 5レジスター × v9.0 表現力補強8項目 マッピング表

| 章 | レジスター領域 | 主な v9.0 補強・文法機構 | 中核マーカー |
|---|---|---|---|
| **§1** | メタ認知・ヘッジング・不確実性較正 | 補強(2) 丁寧・緩和条件法／推量分離／知識境界枠 | `proponeria, diceria, poteria, desideraria`, `forsan, probabiliter`, `in primo aspecto`, `quantum scio`, `salvo casos extremos`, `etsi ... tamen` |
| **§2** | 様相論理・法務セキュリティ否定 4象限 | SOV 否定スコープ分離／補強(8) 能力・許可分離／対比アンカー | `Inf non debere` (`¬□P`), `non Inf debere` (`□¬P`), `non Inf potere` (`◇¬P`), `Inf non potere` (`¬◇P`), `permisu habere` vs `potere` |
| **§3** | 根拠・反証・構造化推論 | 補強(1) 等位接続6語／推論否定／前接境界規則／前置2語属格 | `ergo`, `non est que ... sed`, `dummodo`, `conforme + ACC`, `ab + ACC`, `id est`, `sive`, `aut`, `pro que / ante que` |
| **§4** | 自己言及メタAI・コードレビュー・技術記述 | `como` 格透過一致／補強(6) 母音末 DOOM3／補強(7) 間接疑問 | `como AI`, `Claude / Claude-em / Claude-is / Claude-ei`, `Suzuki-ei`, `JSON-em`, `API-is`, `scio ubi / quid / quale` |
| **§5** | 文学・心理・口語皮肉 | 補強(3) `quasi`／補強(4) 無生 `quem/qui`／補強(5) `statu ha`／直接話法 | `quasi`, `-ebat/-abat` vs `-avit/-u ha/PP_A statu ha`, `vocem, quem ...`, `dixit: "..."`, `Valde bene, ... Claro! Vamos, ...` |

---

## §1 メタ認知・ヘッジング・不確実性較正（Metacognitive Hedging）

AI が断定を避けて代替案を提示し、証拠の確度と知識の境界を正確に伝えるための規範である。接続法を全廃した Aurea v9.0 では、**丁寧・緩和条件法（発話態度の緩和）** と **認識論的副詞＋直説法（命題確度の較正）** を役割分担させる。

### 1.1 丁寧・緩和条件法（Polite / Hedged Conditional, 表現力補強(2)）

提案・要望・確認・留保付きの意見表明には、純ASCII 条件法語尾 **`-ia / -ias / -iat / -iamos / -iates / -iant`**（3単 `-t` 保持・`-i-` 音節に固定強勢）を採る以下の4動詞を中核とする。

| 緩和条件法 | 語幹・強勢 IPA | 機能・ニュアンス | 直説法／命令法との対比 |
|---|---|---|---|
| **`proponeria`** | `pro.po.ne.ˈri.a` | 丁寧な提案（「〜を提案したいのですが」） | `propono`（断定提案）の緩和形 |
| **`diceria`** | `di.ke.ˈri.a` | 慎重な見解表明（「〜と申し上げたい」） | `dico`（断言）の緩和形 |
| **`poteria`** | `po.te.ˈri.a` | 可能性打診・丁寧依頼（「〜できそうでしょうか／〜し得るでしょう」） | `poto`（能力断定）の緩和形 |
| **`desideraria`** | `de.si.de.ra.ˈri.a` | 控えめな希望・確認要請（「〜を望みます・〜したく存じます」） | `volo`（強い意志）の緩和形 |

- **実装例**:
  - `Novam solutionem proponeria, id est, claram regulam pro cives.`  
    （新しい解決策、すなわち市民のための明快な規則を提案したいのですが。）
  - `Diceria que forsan nova via plus bona est.`  
    （おそらく新しい道の方がより良いと申し上げたい。）
  - `Poteria ist codicem iterum examinare?`  
    （このコードをもう一度検証していただけますか／検証できるでしょうか？）
  - `Desideraria novum modum videre.`  
    （新しい手法を見てみたいのですが。）

### 1.2 認識論的副詞による確度較正（Epistemic Adverbs）

Aurea では推量のために条件法を濫用せず、**`forsan` / `probabiliter` ＋ 直説法** によって命題の確信度（Epistemic Calibration）を明示する。

| 確信度帯 | 構文・標識 | 用法と解釈 |
|---|---|---|
| **高確信（観測・演繹確定）** | 直説法単独 / `certe` | 検証済みの事実・コード挙動の報告 |
| **中〜高蓋然性（統計・経験的推論）** | **`probabiliter`** ＋ 直説法 | 「おそらく・高い確率で」（技術的・論理的見通し） |
| **中〜低蓋然性（仮説・保留推量）** | **`forsan`** ＋ 直説法 | 「ひょっとすると・おそらく」（証拠不十分時の推量） |
| **反事実仮定（現実と反対）** | `si + IMPF / -u hava, ... -ia / -u haviat` | 現在の反事実・過去の反事実帰結専用 |

- **実装例**:
  - `Forsan nunc serverus bene laborat.`（おそらく今サーバは順調に稼働しているだろう。）
  - `Quantum scio, ist argumentus probabiliter valet, si omni dati veri son.`（私が知る限り、すべてのデータが真であれば、この論証はおそらく成り立つ。）

### 1.3 フレーミング定型句 ＆ 譲歩相関（Framing Formulas）

推論の前提条件・視野・例外範囲を文頭で明示し、過度の一般化（Overclaiming）を防ぐ。

1. **`In primo aspecto,`**（一見したところでは／初期評価としては）  
   - 古典奪格慣用句の混入を排し、Aurea 純正の空間/観点静止 **`in + DAT`**（2M `aspecto`）で表現する。
   - 例：`In primo aspecto, ist problema difficile est, tamen solutio existit.`
2. **`Quantum scio,`**（私が知る限りでは）  
   - 観測範囲・知識カットオフの自己限定を明示する導入節。
   - 例：`Quantum scio, ill error in versionei novei non existit.`
3. **`Salvo casos extremos,`**（極端なケースを除けば）  
   - 前置詞 `salvo + ACC` による例外境界の切り分け。なお命題代名詞 `hoc` を主語に取るコピュラ述語は、旧中性 `-um` を廃した無標男性単数（例：`verus est` / `bonus est`）で一致させる。
   - 例：`Salvo casos extremos, hoc verus est.`
4. **`Etsi ... tamen ...`**（〜ではあるけれども、それでもなお）  
   - ルーマニア語型2法譲歩に基づき、**事実譲歩は `etsi + 直説法`**、**仮定・反事実譲歩は `etsi + 条件法`** で厳密弁別し、主節に談話標識 `tamen` を置いて対比を鮮明にする。
   - 事実譲歩：`Etsi pluit, tamen eximos.`（雨が降っているけれども、それでも私たちは出かける。）
   - 仮定譲歩：`Etsi plueriat, tamen exiriamos.`（たとえ雨が降るとしても、それでも私たちは出かけるだろう。）

---

## §2 様相論理・法務セキュリティ否定 4象限（Modal Negation 4-Quadrant Matrix）

現代ロマンス諸語（伊 *non devi*, 西 *no debes*, 仏 *tu ne dois pas*, 葡 *não deves*）および英語（*must not* vs *need not*）は、法助動詞の前に否定を置く SVO 語順のため、**「義務の否定（`¬□P`）」と「禁止（`□¬P`）」が表層で衝突・曖昧化** する。Aurea v9.0 は **SOV 語順での `non` 配置規則**（[aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf) `Ambiguity Boundary 3`）によって、4象限の真理値とスコープを 1対1 で完全分離する。

### 2.1 様相否定 4象限 真理値表 ＆ 語順規則

SOV の動詞複合体 `[V_inf] + [Modal_fin]` に対し、論理否定演算子 `non`（`¬`）が **定形法助動詞の直前（外否定）** に置かれるか、**不定詞の直前（内否定）** に置かれるかでスコープが一意に決定する。

| 象限 | 論理学表記 | 意味役割 | SOV 語順規則 | 義務的統語パターン | 標準例文（v9.0 GA） |
|---|---|---|---|---|---|
| **Q1** | **`¬□P`** | **義務の否定**（Non-obligation：しなくてよい） | 外否定：`non` が `debere` を直接否定 | `[Obj] V_inf non debere` | `Secretum revelare non debes.`<br>（秘密を明かす必要はない。） |
| **Q2** | **`□¬P`** | **禁止**（Prohibition：してはならない） | 内否定：`non` が `V_inf` を直接否定 | `[Obj] non V_inf debere` | `Secretum alienum non revelare debemos.`<br>（他人の秘密を明かしてはならない。） |
| **Q3** | **`◇¬P`** | **省略の許容**（Permission to omit：しなくてもよい） | 内否定：`non` が `V_inf` を直接否定 | `[Obj] non V_inf potere` | `Hic non dormire potes.`<br>（ここでは寝なくてもよい。） |
| **Q4** | **`¬◇P`** | **不可能・禁止**（Impossibility / Ban：できない／してはならない） | 外否定：`non` が `potere` を直接否定 | `[Obj] V_inf non potere` | `Hic dormire non potes.`<br>（ここで寝てはいけない／寝られない。） |

> **論理的雙対性（Duality）の保存**:  
> Deontic（義務様相）においては `□¬P ≡ ¬◇_perm P`（Q2「〜してはならない」≡「許可されない」）、`¬□P ≡ ◇_perm ¬P`（Q1「〜する必要はない」≡ Q3「〜しなくてもよい」）が成立し、Aurea の語順対称性がそのまま形式論理の対称性を反映する。意志動詞 `volere` も同様に `Hoc facere non volo.`（`¬W(P)`：する気はない）vs `Hoc non facere volo.`（`W(¬P)`：しないことを望む）を厳密分離する。

### 2.2 能力 `potere` vs 明示的許可 `permisu habere`（表現力補強(8)）

セキュリティ方針やアクセス制御（RBAC/ポリシー記述）では、「技術的に実行可能であること（`potere`）」と「規程・法務上明示的に許可されていること（`permisu habere`）」の混同が致命的欠陥となる。Aurea v9.0 は軽動詞 `habere` を用いた **`permisu habere`** によって明示認可を分離する。

| 動詞述語 | 様相種別 | 意味と適用場面 | 例文 |
|---|---|---|---|
| **`potere`** | 力動的・状況的可能性（Ability / Epistemic） | 物理的・技術的能力、一般状況としての可能性 | `Tu hoc facere potes.`（君にはこれを行う能力がある。） |
| **`permisu habere`** | 規範的・法的認可（Deontic Permission） | 規約・権限・セキュリティポリシーに基づく明示許可 | `Ad serverum accedere permisu habeo.`（私はサーバへアクセスする許可を持っている。） |

- **対比最小対**:
  - `Tu hoc facere potes, sed in domum intrare permisu non habes.`  
    （君はこれを行う能力があるが、家の中に入る許可を持っていない。）
  - `Datos legere potes, sed elos mutare permisu non habes.`  
    （データを読み取ることはできるが、それらを変更する許可は持っていない。）

### 2.3 孤立単文での負の転移を防ぐ明示対比・文脈アンカー設計指針

Aurea の語順規則上 `Rotam reinvenire non debemos.`（`¬□P`：再発明する必要はない）は 100% 一意に解析される。しかし、自然ロマンス諸語話者や多言語 LLM が **孤立した単文** を単独で読む場合、母語（IT *non dobbiamo*, ES *no debemos*, FR *nous ne devons pas*, 英語 *must not*）の強い **負の転移（Negative Transfer）** により、外否定 `V_inf non debere` を誤って禁止 `□¬P` と誤読するリスクが残る。これを防ぐため、*Aurea Claude-Dialectica* では以下の **3つの文脈アンカー設計指針** を規定する。

1. **原則1（`¬□P` 孤立単文の回避と許容アンカー併置）**:  
   法務・セキュリティ・指示文書で「義務ではない（`¬□P`）」を示す際は、`V_inf non debere` の単文だけで終わらせず、同文または隣接節に **代替許容アンカー（`sed si voles ... potes` / `codicem veterem utere potemos`）** を併置して禁止読みを構造的にブロックする。
   - 推奨例：`Rotam reinvenire non debemos; codicem veterem utere potemos.`（車輪を再発明する必要はない；既存コードを使えるのだから。）
2. **原則2（`□¬P` 禁止における目的句・認可否定アンカー併置）**:  
   「禁止（`□¬P`）」を伝える際は、`non V_inf debere` に加えて **能力と認可の対比** または **明確な禁止帰結（`pro hoc, ... prohibemos` / `permisu non habes`）** を結びつけ、単なる不要（`¬□P`）と読み誤る余地を断つ。
   - 推奨例：`Rotam non reinvenire debemos; pro hoc, novum modum prohibemos.`（車輪を再発明してはならない；ゆえに新規方式を禁止する。）
3. **原則3（否定語と `non` の非共起規律）**:  
   Aurea は節内否定一致を廃止しているため、`Nemo` / `Numquam` / `Nihil` の文に `non` を機械的に挿入しない（`Nemo ill secretum scit.`＝誰もその秘密を知らない）。二重否定が文字通り全称肯定を意図する場合を除き、不要な多重否定を避けて論理スコープを平明に保つ。

---

## §3 根拠・反証・構造化推論（Structured Reasoning & Refutation）

論証の連鎖、誤った前提の棄却、必要十分条件の限定、および NP/節境界の曖昧性回避を規定する。

### 3.1 推論・反証・制限・準拠の論理接続詞

| 標識 | 文法分類・支配 | 論理機能 | 実装例 |
|---|---|---|---|
| **`ergo`** | 推論談話標識 | 仕様・前提からの必然的演繹帰結（`proinde / unde` は廃止） | `Clara norma tecnica valet; ergo bugum statim emendamos.` |
| **`non est que ... sed ...`** | 推論否定コピュラ＋対比等位 | 想定理由・誤認の否定と真因の提示（直説法接続） | `Non est que timeo, sed celeremente laboro.` |
| **`dummodo`** | 制限条件従属接続詞 | 必要十分条件・制約（「〜である限りにおいて」） | `Sistema bene laborare va, dummodo datos validos mittis.` |
| **`conforme + ACC`** | 前置詞（`acc_18`） | 規範・仕様・証拠への準拠（v9.0 で `secundum` を置換） | `Conforme normam novam laboramos; ergo opus manet.` |
| **`ab + ACC`** | 前置詞（`acc_18`） | 時点・論理的起点・範囲の始端（v9.0 で `da` を置換） | `Ab initium usque ad finem, regula clara manet.` |

### 3.2 換言・エイリアス・選言・否定連言（表現力補強(1)）

等位接続詞閉集合6語（`et, sed, aut, nec, neque, sive`）と厳密同値表現 `id est` を厳格に使い分ける。

- **`id est (i.e.)`**（厳密同値 `A ≡ B`）：定義・換言専用。  
  `Novam solutionem proponeria, id est, claram regulam pro cives.`
- **`sive`**（同層エイリアス・別名）：同一概念の別称・技術的グロス導入。  
  `API, sive interfacie programmandi, JSON-em recipit.`
- **`aut`**（選択・分岐選言 `A ∨ B`）：代替選択肢の提示。  
  `Scio qualem viam eligere debemos, aut hic manere potemos.`
- **`nec ... neque ...`**（否定連言 `¬A ∧ ¬B`）：両条件の不成立。  
  `Nec serverus laborat, neque copia prompta sta.`

### 3.3 前置2語属格固定 ＆ 後置 `de + NP_ACC` の対比

v9.0 Plan A では全変化で単数属格が `-is` に統一されたため、修飾関係と主要部境界を LR(1) 先読み 100% 一意に保つべく **「2語属格（`Adj.GEN + N.GEN`）は必ず主要部名詞の直前に前置固定する」** 規則を課す。

- **前置2語属格（義務的語順）**:
  - `Bonis regis filius cum manum frigidum aquam bibit.`（善良な王の息子は冷たい手で水を飲む。）
  - `Magnis serveris defectus celeremente emendatus fuit.`（大型サーバの不具合は迅速に修正された。）
- **後置修飾（`de + NP_ACC` へ切替）**:  
  属格名詞句を主要部の後ろに置きたい場合は、属格 `-is` を後置せず必ず **`de + NP_ACC`** を用いる。
  - `Liber de bonum regem valde bonus est.`（善良な王についての／王の書物はとても良い。）

### 3.4 曖昧性回避のドラフティング境界規則（Anti-Ambiguity Rules）

[aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf) に定められた2つの形式境界を遵守することで、構文解析器の誤結合を 0 件に抑える。

1. **境界規則A（`Prep + NP_ACC + Inf` vs `pro que / ante que / post que / sine que + 定形節`）**:  
   不定詞句を支配できる前置詞は **`pro, ad, ante, post, sine`** の5語のみ、有限 `que` 節を支配できるのは **`pro, ante, post, sine`** の4語のみである（`ad que` や旧 `per que` は禁止）。  
   不定詞補部 `[Prep NP_ACC V_inf]` 内で `NP_ACC` が主節目的語と競合する恐れがある場合、または **埋め込み節の主語が主節と異なる場合・過去未来条件法 `-ia` を明示したい場合** は、不定詞句ではなく必ず **`pro que / ante que + 定形節`** を選択する。
   - 明確な定形節分離例：`In stationei manevi, pro que tu venirias.`（あなたが来るために私は駅で待った。）
   - 主語分離例：`Ante que serverus cadit, copias facere debemos.`（サーバが落ちる前に、私たちはバックアップを取るべきだ。）
2. **境界規則B（`PP[ACC] + O[ACC]` 境界の即時閉鎖とコンマ保護）**:  
   前置詞句 `[Prep + Head_N (+ Post_Adj)]` の完了で PP 領域は即座に閉じ、直後の `NP_ACC` は主節目的語 `O[ACC]` として解析される（例：`Cum manum frigidum aquam bibit.`）。修飾が長い場合や名詞が連続する場合は、文頭の状況 PP 末尾にコンマ `,` を置いて境界を可視化することを推奨する。
   - 推奨例：`Cum manum, frigidum aquam bibit.` / `Ab initium usque ad finem, regula clara manet.`

---

## §4 自己言及メタAI・コードレビュー・技術記述（Self-Referential Meta-AI & Code Review）

AI が自身の役割・制約・技術対象（API, JSON, CSV, 固有プロジェクト名・人名）に言及し、コードレビューや障害分析を行うための規範である。

### 4.1 `como AI` のコントローラ格一致（Case-Transparent Role Agreement）

資格・役割等位詞 **`como`** は前置詞21語の外側にあり、格を強制せず **コントローラ（被修飾名詞・代名詞）の4格をそのまま透過一致** させる。

| コントローラ格 | 構文例 | 解析と意味 |
|---|---|---|
| **主格 (`NOM`)** | `Ego como AI ist codicem examino.` | 私は AI としてこのコードを検査する（`ego` NOM に一致）。 |
| **対格 (`ACC`)** | `Civi Claude-em como adjutorem utunt.` | 市民たちは助け手として Claude を使う（`Claude-em` ACC に一致）。 |
| **与格 (`DAT`)** | `Claude-ei como adjutorei gratias damos.` | 私たちは助け手としての Claude に感謝する（`Claude-ei` DAT に一致）。 |

### 4.2 頭字語・混在綴り・母音末固有名の DOOM3 4格屈折（表現力補強(6)）

v9.0 では、大文字頭字語・記号混在名に加え、**`-i / -e / -u` で終わる母音末固有名**（`Claude`, `Suzuki`, `Kobe`, `Kyushu` 等）もルーマニア語 DOOM3 規範のハイフン第3変化（`-∅ / -em / -is / -ei`）で統一屈折させる。

| 語彙タイプ | 主格 (`NOM.SG`) | 対格 (`ACC.SG`) | 属格 (`GEN.SG`) | 与格 (`DAT.SG`) | IPA 表記規則 |
|---|---|---|---|---|---|
| **母音末 `-e/-i/-u`** | `Claude` | `Claude-em` | `Claude-is` | `Claude-ei` | `ˈklau̯.de-em`, `ˈklau̯.de-is`, `ˈklau̯.de-ei̯`（無屈折 `[claude]`） |
| **母音末人名・地名** | `Suzuki` / `Kobe` / `Kyushu` | `Suzuki-em` / `Kobe-em` / `Kyushu-em` | `Suzuki-is` / `Kobe-is` / `Kyushu-is` | `Suzuki-ei` / `Kobe-ei` / `Kyushu-ei` | `su.ˈzu.ki-ei̯`, `ˈko.be-is`, `ki.ˈus.hu-ei̯`（無屈折 `[suzuki]` 等） |
| **技術頭字語** | `JSON` / `API` / `CSV` / `AI` | `JSON-em` / `API-em` / `CSV-em` / `AI-em` | `JSON-is` / `API-is` / `CSV-is` / `AI-is` | `JSON-ei` / `API-ei` / `CSV-ei` / `AI-ei` | `[JSON]-em`, `ˈa.pi-is`, `[CSV]-em`, `[AI]-em` |
| **`-o` 末（古典 `-on-` 幹）** | `Tokyo` / `Sato` | `Tokyonem` / `Satonem` | `Tokyonis` / `Satonis` | `Tokyonei` / `Satonei` | `[Tokyo]nei̯`, `[Sato]nem` |
| **`-a` 末 / 子音末** | `Tanaka` / `Python` | `Tanakam` / `Pythonem` | `Tanakis` / `Pythonis` | `Tanakei` / `Pythonei` | `[Tanaka]m`, `[Python]em` |

- **実装例**:
  - `Claude in ist diei cum Suzuki-em loquere poteriat et consilium dare.`  
    （この日に Claude は鈴木さんと話し合い、助言を与えることができるだろう。）
  - `Administrator JSON-em et CSV-em per API-em verificat.`  
    （管理者は API 経由で JSON と CSV を検証する。）
  - `In Tokyonei Suzuki cum Claude-em de Kobe-is serverum loquevit.`  
    （東京で鈴木さんは Claude と神戸のサーバについて話し合った。）
  - `In Kyushu-ei nova norma valida est, conforme API-is documentum.`  
    （九州では API の仕様書に準拠して新しい基準が有効である。）

### 4.3 能力限界の明示（Capability Boundaries）

AI が実行不能・権限外の操作を誠実に報告する際は、§2 の **`permisu habere`** と **`conforme + ACC`** を組み合わせて原因（技術的不能か、権限欠如か、データ不足か）を明確化する。

- `Ad interrete directe accedere permisu non habeo.`（私はインターネットへ直接アクセスする許可を持っていない。）
- `Non totum scio, sed conforme datos visibiles respondemos.`（すべてを知っているわけではないが、私たちは可視データに従って応答する。）

### 4.4 間接疑問文（Indirect Questions, 表現力補強(7)）

コード調査や原因特定において、`scio / video / volo scire` の補部に疑問詞（`ubi, quid, qui, quando, como, cur, quante` および B類4格屈折 **`quale / qualem / qualis / qualei`**）を前置きして間接疑問を構成する。接続法は使わず、直説法（または必要に応じ条件法）の通常語順を保つ。

- `Scio ubi bugus sta, et video quid facit.`（バグがどこにあるか私は知っており、それが何をするかを見ている。）
- `Scio qualem solutionem proponis.`（あなたがどのような解決策を提案しているか私は知っている。）
- `Volo scire cur ill error accidit.`（なぜそのエラーが発生するのか私は知りたい。）

---

## §5 文学・心理・口語皮肉（Literary Psychology & Colloquial Irony）

技術的正確さだけでなく、比喩・心理描写・アスペクトの陰影・会話の皮肉までを単一文法上で破綻なく表現するための規範である。

### 5.1 仮想様態 `quasi`（Hypothetical Manner "as if", 表現力補強(3)）

基本従属接続詞7語（`que, si, quia, quando, dum, etsi, dummodo`）の外に独立配置された専用接続詞 **`quasi`** を用い、通常は **条件法**（反事実的な比喩）、あるいは事実に近い比喩では直説法を取って「あたかも〜であるかのように」を表す。

- `Loquit quasi totum sciriat.`（彼はまるで全てを知っているかのように話す。）
- `Serverus tacet quasi nullus bugus in codicei seriat.`（サーバはまるでコードの中にバグが一切ないかのように沈黙している。）

### 5.2 アスペクトの前景・背景対比（Imperfect vs Perfective / `-u ha` / `statu ha`）

物語・障害タイムライン・心理描写では、以下の5相を明確に対比させる。

| 相・形式 | 構造 | 談話機能 | 例文 |
|---|---|---|---|
| **背景未完了** | `-ebat / -abat / -ibat` | 持続していた状況・環境・内的心理の背景描画 | `Pluebat, et puer in domo triste sedebat;` |
| **前景完結** | `-avit / -evit / -ivit` / 10不規則過去 | 物語・事態を前進させる単発の出来事 | `; subitamente pater intravit.` |
| **現在関連能動完了** | `-u ha`（不変化 `-u`） | 完了した行為が現在の発話時点に効力を持つ | `Jam epistulam longam scriptu ho.` |
| **結果状態受動** | `PP_A + sta` | 行為の結果として今維持されている状態 | `Nunc sistema stabile sta.` |
| **現在完了受動（補強(5)）** | **`PP_A(-us/-a) + statu ha`** | 現在までの累積的受動完了（「〜されてしまった／されたことがある」、3語例外許容） | `Epistula jam scripta statu ha.`<br>`Bugus jam emendatus statu ha.` |

- **前景・背景統合例**:
  - `Pluebat, et puer in domo triste sedebat; subitamente pater intravit.`  
    （雨が降っており、少年は家の中で悲しそうに座っていた；突然、父が入ってきた。）
  - `Bugus jam emendatus statu ha, et nunc sistema stabile sta.`  
    （バグはすでに修正されてしまっており、いまやシステムは安定した状態にある。）

### 5.3 無生先行詞を取る関係詞 `quem / qui`（表現力補強(4)）

関係代名詞 `qui / quem / cuius / cui` は有生・無生を問わない性・有生性中立形式であり、声・本・コード・システム等の無生名詞を自然に受ける。2名詞以上の節では原則として先行詞の直後に配置し、領域完全性を保つ。

- `Vocem, quem audivi, non oblivio.`（私が聞いたその声を、私は忘れない。）
- `Codicem, quem Claude scribevit, jam probavimos.`（Claude が書いたそのコードを、私たちはすでに検証した。）

### 5.4 直接話法引用（Direct Speech Quotes）

[aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf) の `direct_speech = [ subject_np ] , speech_verb , ":" , '"' , sentence , '"' ;` に従い、発言動詞の直後にコロンと半角二重引用符を置く。

- `Claude dixit: "Hoc verificare potemos."`（Claude は「私たちはこれを検証できる」と言った。）

### 5.5 口語皮肉・談話標識の結合（Colloquial Irony & Discourse Combinations）

日常談話標識12語（`salve, vale, ecce, claro, bene, quaeso, gratias, scusa, allora, dunque, tamen, immo`）および文頭勧誘小辞 **`Vamos,`**（後ろは必ず通常 SOV 1複直説法）を組み合わせることで、簡潔かつ自然な口語的皮肉・ツッコミ・再起動の掛け声を表現する。

- `Valde bene, iterum serverus cadevit!`（いやはや結構なことだ、またサーバが落ちたよ！）
- `Claro! Vamos, totum ab initium reconstruemos!`（もちろんだとも！ さあ、最初から全部作り直そうじゃないか！）
- `Cane panem edit, dum pane calidus in mensei sta.`（犬がパンを食べている、そのあいだ温かいパンはテーブルの上にある。— `-e` 主格の単複・格対比例）
- `Re difficile est, et die breve manet.`（事柄は難しく、一日は短いままだ。— Plan-A `-e` 主格 `re / die` と B類 `-e` 一致）

---

## §6 執筆チェックリスト ＆ 自動検証プロトコル

*Aurea Claude-Dialectica* の新規テキストやベンチマークを作成する際は、必ず以下を機械検証する。

1. **Pre-nominal `ist / ill` 検査**: 名詞の直前に `iste / isto / illum` 等の単独代名詞形が置かれていないか。
2. **Plan-A `-e` 主格 ＆ 前置詞刷新検査**: `cive, cane, pane, die, re` が旧 `-is/-es` に戻っていないか；`ab` と `conforme` が使われているか（`da` は動詞 `dare` 命令専用）。
3. **SOV 様相否定スコープ検査**: `¬□P` が `V_inf non debere`、`□¬P` が `non V_inf debere` になっており、孤立単文での誤読防止アンカーがあるか。
4. **純ASCII 23字 ＋ T1 固有名パススルー検査**: `k / w / y` やハイフン DOOM3 語尾（`-em / -is / -ei`）が許可された固有名・頭字語のみに限定されているか。
5. **汎用形態素解析器による全トークン検証**: [aurea_morph_analyzer.py](aurea_morph_analyzer.py) の `AureaMorphAnalyzer().analyze_sentence(...)` を実行し、全トークンが欠落なく `resolved_role` を得ることを確認する。

```bash
python cataclysm/aurea_morph_analyzer.py "Novam solutionem proponeria, id est, claram regulam pro cives."
python cataclysm/aurea_morph_analyzer.py "Claude in ist diei cum Suzuki-em loquere poteriat et consilium dare."
```
