# Gemini Task 投入用：Aurea Romana v6.0 本体 徹底レッドチーム監査パッケージ

## 指示プロンプト（このまま Gemini Task に渡してください）

あなたは、人工・新古典ロマンス語 **Aurea Romana v6.0（B案：Classical-Core Slim Edition）** の**「正式版（v6.0 GA）凍結＆エンジン実装前の最終レッドチーム監査官」**です。専門は歴史ロマンス言語学・古典ラテン語形態統語論・形式文法（パーサ無曖昧性）・音声学・実用人工語設計です。

以下は、v5.2 の100項目監査を経て大幅にスリム化・再構築された **Aurea Romana v6.0 の仕様書本体ドラフト（全文）**、**全90文ベンチマーク対照表（全文）**、**B案設計裁定サマリー**、および **動詞合成・連鎖派生システムの設計骨格** です。

### 監査の前提制約（重要）
- **褒め言葉・お世辞は一切不要**です。欠陥・穴・矛盾・違和感だけを容赦なく突いてください。
- 本プロジェクトは意図的に **B案の5大コア（冠詞ゼロ・ゼロ主語・柔軟SOV・純正4格［NOM/ACC/GEN/DAT］・古典復元音ベース透明正書法＆1語合成過去）** を保全する設計です。「格を全廃してSVOのInterlingua/現代ロマンス風にしろ」といった設計思想そのものの丸投げ否定ではなく、**「B案の骨格を維持したまま、どこに自己矛盾・曖昧性・破綻・過剰負荷・削りすぎがあるか」**を外科的に診断してください（ただし、B案の内部ルール同士が論理的に両立不能な場合は「設計原理レベルの致命衝突」として遠慮なく指摘してください）。

### 監査してほしい 7つの重点観点

1. **仕様書内部の自己矛盾・数え間違い・定義漏れ（Spec Integrity）**
   - 数値宣言と実リストの不一致（例：前置詞の語数・不規則動詞の個数・枠数カウント等）。
   - 本文規則では未定義なのに90文ベンチマークや動詞派生マスターで使われている形（例：不規則現在形、分詞語幹、前置詞、接辞、副詞など）。
   - セクション間の矛盾や、旧v5.2の残骸（ゾンビ規則・表記揺れ）の混入。
2. **純正4格（24枠）・形容詞2クラス一致・柔軟SOVの曖昧性＆衝突チェック（Morphosyntactic Ambiguity）**
   - 第1女性単数 GEN = DAT = NOM.PL (-ae)、第2男性 GEN.SG = NOM.PL (-i)、第3複数 NOM = ACC (-es) による構文解析の衝突・ガーデンパス文の発生ケース。
   - 「優先解釈2則（文頭 -ae/-i・授与文 -ae）」の抜け穴や、空間3前置詞 in/sub/super の静止DAT（例：in silvae, in stationi, in examini）が所有属格・間接目的語と衝突するエッジケース。
   - サンドイッチ構文・関係節外置・目的語付き不定詞句・左端トピック de + ACC, の境界破綻。
3. **最適化2性制（例外ゼロ）＆ 普通外来名詞 -a / -us 100%同化＆固有名パススルーの破綻テスト（Lexical Assimilation Stress Test）**
   - -a 末外来語（systema, pizza, data, schema 等）を例外ゼロで第1女性化すること、および -a 以外の普通外来名詞を -us 第2男性化すること（cafeus, serverus, busus, ramenus, sushius, videus, bugus 等）で生じる音韻・形態・語感の破綻。
   - 固有・国際語幹（-tor, -ale, -bile 等）との境界曖昧性、および無屈折固有名＋形容詞代理標示の実戦での限界。
4. **動詞・時制・法・態・分詞・合成動詞体系の穴と負荷（Verbal & Derivational Audit）**
   - 合成過去 vs 複合完了 -tu ha、条件法 -ía への3機能集約（仮定帰結・過去未来・現在/過去推量）の過負荷と意味衝突。
   - 接続法・人称不定詞・推量 i・ihabet の廃止で表現力に致命的な穴が空いていないか（特に願望・目的節・間接命令・丁寧表現・存在構文 
on i ha / i habere va の韻律と語順）。
   - 動詞複合体「最大2語上限」の破綻ケース（例：未来＋受動、未来＋進行、法助動詞＋完了/受動、使役＋未来/完了など）。
   - 能動完了の「不変化 -tu」vs 受動/状態/限定の「屈折 -tus/-ta」の学習・運用上の混同リスク、および動詞派生体系（20基本動詞×18接頭辞）における「規則過去分詞 -et-」vs「古典派生名詞/形容詞語幹（duct-, miss-, capt-, posit- 等）」の二重語幹問題。
5. **音韻・正書法・強勢・実際に話したときの自然さ（Phonology & Speakability）**
   - 古典復元音（c=[k], g=[ɡ], h=[h], ae=[ae̯], ti=[ti]）＋ ph/th/ch → f/t/c ＋ 長子音 ＋ 次末強勢・鋭アクセント規約の整合性。
   - 実際に声に出して読んだときの発音しづらさ・聞き取りづらさ・人工語臭（例：in silvae, in stationi, 
on i ha, pro que, ist librum, ill un, plus bonum, de salem et panem 等）。
6. **「削りすぎ」と「まだ削れる冗長性」のバランス査定（Over-Pruning vs Remaining Bloat）**
   - v5.2→v6.0 の外科切除で削りすぎて日常会話・技術文書で困る表現はあるか？
   - 逆に、まだ残っている過剰設計・重複・暗記コスト高の要素（削ればさらに美しく強くなる箇所）はどこか？
7. **全90文ベンチマークの厳密コンプライアンス監査 ＆ v6.0 GA前 優先修正リスト**
   - 添付の全90文（#01–#90）および仕様内例文について、**v6.0自身の規則に違反している文・不自然な文・誤記・曖昧な文を全件番号つきで摘出**し、修正案を示してください。
   - 最後に、**v6.0 GA（正式版凍結・Python/JS エンジン実装）前に必ず直すべき Top 10〜15 優先修正リスト**を、致命度（**S：仕様破綻/矛盾、A：実用/曖昧性重大、B：完成度/美観改善**）・該当箇所・Before / After 具体案つきで提示してください。

---

# 【添付本体 1】 AUREA_V6_SPECIFICATION_DRAFT.md（v6.0 仕様書本体・全文）

# Aurea Romana v6.0 仕様書ドラフト（B案：Classical-Core Slim Edition）

> **位置づけ**: 本書は v5.2 の 100×100 レッドチーム監査を受け、**B案（古典フレーバー維持 × 外科的スリム化）** に基づいて再構築した **Aurea Romana v6.0** の統合仕様書ドラフトである。  
> **v5.2 からの3大構造転換**:
> 1. **純正4格（主・対・属・与）の純化と奪格・呼格の全廃**：人工語尾（`-or/-ar/-ui/-ai/-uis/-ais`・`puelli`）を全廃し、厳密24枠・第3変化男女同型へ刷新。形容詞は名詞24枠を100%流用した**2クラス性・数・格一致**（新規語尾暗記ゼロ）とし、**例外ゼロの決定論2性制**へ最適化する。
> 2. **古雅な古典直系コア × 外来普通名詞の完全4格同化（固有名のみ無屈折）**：コア語彙・音韻・格・時制は古典ラテン語原典の切れ味を保持し、一般外来普通名詞は `-a` 末＝第1女性・それ以外＝`+ -us` 第2男性として100% 4格体系へ編入する（固有名詞・製品名 `Tanaka, Tokyo, Python, iPhone` のみ無屈折パススルー）。
> 3. **過剰機能・重複体系の外科切除 ＆ Fusion 分離**：48形指示詞・v5.1 スラブ系4モジュール・重複動詞5体系（`fi / Inf+ibam / 人称不定詞 / ihabet / 接続法`）・別冊の重複語彙と開発規約を全面削除し、`Fusion` と `L1–L4` ゼロ回帰負債から完全分離する。

---

## 0. 設計憲章（Identity & Design Guardrails）

### 0.1 保全する古典フレーバー（5大コア）
1. **冠詞ゼロ**（義務冠詞なし。特定時のみ不変化前置 `ill / ist / un`）
2. **ゼロ主語**（動詞人称語尾で主語明示。主格代名詞は対比・焦点専用）
3. **柔軟 SOV 基本語順**（中央骨格 `S (DAT) O V (Aux)` ＋ 重い成分の右外置）
4. **純正4格（NOM / ACC / GEN / DAT）**（奪格・呼格全廃。空間3前置詞 `in/sub/super` は静止DAT／方向ACC、他16前置詞は ACC 統一）
5. **古典復元音ベースの透明正書法 ＆ 1語合成過去の切れ味**（`c=[k], g=[ɡ], h=[h], ae=[ae̯], ti=[ti]`、完結過去と現在関連完了の厳密分業）

### 0.2 採否憲章（3大不変則・旧ランク C 基準の統一）
1. **機能重複ゼロ**：同一の文法・語用機能を2系統で並立させない（新規文法追加時は既存1機能削除：1-in-1-out）。
2. **固有ラテン・ロマンス語幹の強制改変禁止**：`-ale/-bile`（B類形容詞）や `-tor`（第3名詞 `computator, administrator`）等の固有・国際共通語幹を無理に `-alus/-bilus/-torus` へ改変しない（※一般外来普通名詞の `-us` 同化ルールは §7 で別途規定）。
3. **別冊隔離による重複温存禁止**：別冊（*Aurea Technica*）は純粋な専門語彙集に限定し、核文法への例外逆流や開発規約の混入を禁止する。

---

## 1. 名詞・4格（厳密24枠）・性・冠詞

### 1.1 完全2性制（男・女）＆ 純正4格（奪格・呼格全廃）

旧中性の主格 `-um` および中性複数 `-a` を全面廃止し、**男性・女性の完全2性制**とする。奪格と呼格を全廃し、**主格(NOM)・対格(ACC)・属格(GEN)・与格(DAT)** の4格のみを保持する。  
第3変化は**男女完全同型**とし、v5.2 の人工語尾（`-or/-ar/-ui/-ai/-uis/-ais`、`aetatos/regos`）を全廃して **3変化 × 4格 × 単複＝厳密24枠** を実現する。

| 格 | 第1女性 (`puella`) 単 / 複 | 第2男性 (`librus / puer`) 単 / 複 | 第3子音・男女共通 (`rex / aetas`) 単 / 複 | 主な機能 |
|---|---|---|---|---|
| **主格 (NOM)** | `puella` / `puellae` | `librus` (`puer`) / `libri` | `rex` / `reges` (`aetas` / `aetates`) | 主語・**呼びかけ**（呼格廃止） |
| **対格 (ACC)** | `puellam` / `puellas` | `librum` / `libros` | `regem` / `reges` (`aetatem` / `aetates`) | 直接目的語・一般前置詞の補語・**空間3前置詞の方向** |
| **属格 (GEN)** | `puellae` / `puellarum` | `libri` / `librorum` | `regis` / `regum` (`aetatis` / `aetatum`) | **所有・限定専用**（部分・否定属格廃止） |
| **与格 (DAT)** | `puellae` / `puellis` | `libro` / `libris` | `regi` / `regibus` (`aetati` / `aetatibus`) | 間接目的語・他動詞使役/放任・**空間3前置詞の静止** |

- **第2男性 `-er` 語幹の扱い**: 第2男性単数主格は原則 `-us`（旧中性 `-um → -us`、`folius/folii`）。歴史的 `-er` 語（`puer, liber, magister` 等）は単数主格 `-er` をそのまま許容し、対格以降は規則変化（`puerum/pueri/puero`、`librum/libri/libro`）。
- **旧第3中性 `-us/-or-` の単一語幹統一**: `tempus, corpus, opus` はすべて第2男性単一語幹に統一する（`tempus / tempum / tempi / tempo`、`opus / opum / opi / opo`）。
- **呼格全廃**: 呼びかけは全名詞で主格（NOM）そのままを用いる（強調時のみ `O + NOM`）。例：`Salve, amicus!`、`Amicus, aquam bibis.`。
- **属格の語順固定（前置 `GEN + N`）＆ 機能純化 ＆ 優先解釈2則**:
  - 属格は所有・所属・限定専用（部分属格・存在否定属格は全廃：`Puella aquam bibit.`、`Hic aquam non i ha!`）。
  - **語順の厳格分業**: 屈折属格は常に **前置固定 `GEN + N`**（直後の名詞のみ修飾：`Dominus servi domum vidit.`＝主人が［奴隷の家］を見た）、分析属格は常に **後置固定 `N + de + ACC`**（`domum de servum`）とする。
  - **同形衝突の優先解釈2則（曖昧性ゼロ化）**:
    1. **文頭の複NOM vs 単GEN**: 文頭裸の `-ae / -i` ＋ 3人称複数動詞は、常に**複数主語（NOM.PL）**と解釈する（`Servi domum viderunt.`＝奴隷たちが家を見た）。ゼロ主語で単数属格にしたい場合は主語 `eli` を明示する（`Eli servi domum viderunt.`）か、後置 `de + ACC` を用いる。
    2. **授与・使役文での第1女単DAT vs GEN**: 授与・使役動詞の直前の `-ae` は常に**与格（DAT）**と解釈する（`Rex puellae librum dedit.`＝王は少女に本を与えた）。授与文の目的語に女性単数の所有を付ける場合は後置 `de + ACC`（`librum de puellam`）を用いる。
- **分析属格・与格の補助併用**: 無屈折語彙（固有名・近代国際語）および上記衝突回避時は、後置 **`de + ACC`**（属格相当）・**`ad + ACC`**（与格相当）を公式に使用できる。
- **最適化2性制（例外ゼロの100%決定論アルゴリズム）**: 第3変化の格語尾は男女完全同型。形容詞一致用の性判定から旧歴史女性例外リスト（`nox, lex, pax, urbs...`）を撤廃し、辞書暗記ゼロの3行規則へ最適化する：
  1. **自然性優先**（人・生物の自然な性：`mater, filia, soror, regina`＝女、`pater, filius, frater, rex, nauta`＝男。職業 `-ista` 等は指示対象に合わせて両用：`bonus / bona programmatista`）。
  2. **形態による自動女性**：第1変化（**`-a`** 末すべて）および第3変化の生産的抽象接尾辞（**`-tas / -tio / -tudo`** 末）は **100% 女性**。
  3. **無標デフォルト＝男性**：上記以外の第2変化（`-us` 同化外来名詞 `hotelus, busus, ramenus, sushius, cafeus, serverus` を含む）・第3変化・無屈折固有名は例外ゼロで **100% 男性**（なお `-a` 末の外来名詞 `systema, pizza, sauna` 等は規則2に従い例外ゼロで第1変化女性へ編入する）。
- **冠詞ゼロと任意特定**: 定・不定冠詞は義務化せず、特定が必要な場合のみ不変化の **`ill`**（定/遠）・**`ist`**（近）・**`un`**（不定）を名詞句先頭へ置く。

---

## 2. 形容詞・副詞・比較・数詞・評価/抽象接辞

### 2.1 形容詞 2クラス制 ＆ 性・数・格一致（名詞24枠の100%流用）

v5.2 の「全形容詞第1/2変化強制と `-alis/-bilis` 例外防壁の矛盾」および人工語尾の負担を解消しつつ、SOV・サンドイッチ構文・前置詞句の句境界を100%無曖昧にするため、**ロマンス標準の2クラス制（A類・B類）＋性・数・格一致**を採用する。  
変化語尾は**名詞24枠（第1女性・第2男性・第3男女同型）をそのまま流用**するため、形容詞固有の新規暗記語尾はゼロである。

| 格 | A類・男性（第2男性同型：`bonus`）単 / 複 | A類・女性（第1女性同型：`bona`）単 / 複 | B類・男女共通（第3同型：`forte / legale`）単 / 複 |
|---|---|---|---|
| **主格 (NOM)** | `bonus` / `boni` | `bona` / `bonae` | `forte` / `fortes` (`legale` / `legales`) |
| **対格 (ACC)** | `bonum` / `bonos` | `bonam` / `bonas` | `fortem` / `fortes` (`legalem` / `legales`) |
| **属格 (GEN)** | `boni` / `bonorum` | `bonae` / `bonarum` | `fortis` / `fortum` (`legalis` / `legalum`) |
| **与格 (DAT)** | `bono` / `bonis` | `bonae` / `bonis` | `forti` / `fortibus` (`legali` / `legalibus`) |

- **B類単数主格 `-e` の採用理由**: 旧中性廃止後の単一主格に `-e`（`forte, breve, grave, triste, celere, legale, possibile, sociale, omne`）を採ることで、①単数4格（`-e / -em / -is / -i`）が完全無衝突になり、②ロマンス共通語幹（`-ale/-bile`）を無改変で受容でき、③複数4枠が名詞第3変化（`-es/-es/-um/-ibus`）と100%一致し、④副詞派生 `-e + mente` と完全整合する。
- **句構造上の3大メリット（性・数・格一致の意義）**:
  1. **NP / PP 境界の完全確定**: SOV で名詞句同士や前置詞句と主語が隣接しても、`In silvam magnam puella currit.`（大きな森へ少女が走る）vs `In silvam magna puella currit.`（森へ大きな少女が走る）が一意に弁別される。
  2. **無屈折固有名の格の代理標示**: `Tanaka, Tokyo, Python, iPhone` 等の無屈折固有名に形容詞が付く場合、形容詞側が性・数・格を標示して名詞句全体の格を明示する（例：`novum iPhone`, `magnam Tokyo` ではなく無標男性 `magnum Tokyo`）。普通外来名詞はすべて `-a / -us` 屈折するため、名詞・形容詞双方で完全一致する（例：`Heri bonum cafeum frigidum bibi.`, `Filii multos serveros administrant.`）。
  3. **第3変化複数（NOM=ACC）の衝突緩和**: A類形容詞が NOM `-i/-ae` vs ACC `-os/-as` を明示することで、第3変化複数の同形（`reges / milites`）による曖昧性を補完する。
- **語順とサンドイッチ規約（隣接推奨・格一致により完全無曖昧）**:
  - **無標 `N + Adj`**: 分類・客観属性・一般描写（NOM: `norma tecnica`, ACC: `normam tecnicam`, `cafeum frigidum`）。
  - **前置 `Adj + N` 許容**: 高頻度評価語・量化語（`bonus, malus, magnus, parvus, novus, vetus, verus, clarus, multus, totus` 等）。
  - **サンドイッチ構文**: `[評価Adj] + N + [分類Adj]`（NOM: `bonus cafeus frigidus`, ACC: `bonum cafeum frigidum`, `claram normam tecnicam`）。不変化限定詞（`ill / ist / un / meo`）は格変化させないため、語末 `-um` の過剰連打は生じない。

### 2.2 副詞・比較・数詞・量化子・接辞
- **副詞派生（完全規則化）**: A類は**女性単数 `-a` + `mente`**（`veramente, quietamente, claramente`）、B類は **`-e` + `mente`**（`fortemente, celeremente, felicemente`）。不規則例外は **`bene / male`** の2語のみ（`Libenter / Optime / Cito` の混入禁止 → `cum gusto / valde bene / statim`）。
- **比較・最上級**: 比較級=`plus / minus / tam + Adj/Adv + quam`、最上級=`ill + plus / minus + Adj`、絶対最上級=`valde + Adj/Adv`（`maxime / minime` 廃止、`minus` 単独述語禁止）。
- **数詞**: **100% 不変化**（`zero, un, du, tres, quattuor, quinque, sex, septem, octo, novem, decem, viginti, tresginta, centum, mille`）。`un` を格・性変化させることは禁止（例：`salvo ill un`）。
- **量化子（5語へ整理・屈折明文化）**: **`omne`**（全・B類形容詞4格変化、`omnis` 残存表記廃止）、**`nullus`**（無・A類形容詞4格変化）、**`alique`**（ある・不変化前置限定詞）、**`ambo`**（双方・数詞と同じ完全不変化前置）、**`cata + N`**（各々・個別反復）。`uterque / quislibet / unusquisque` は廃止。
- **評価接辞**: `-in-`（縮小、`-in` 末幹のみ `-ell-`）、`-on-`（増大）、`-astr-`（軽蔑）。旧 `GEN.SG` 衝突パッチは撤廃。
- **抽象名詞接辞**: `-entia`（状態・能力）、`-tio`（動作・結果、`-ficatio` を吸収）、`-itas`（性質：**形容詞語幹限定で合法**、機能語接続のみ禁止）。

---

## 3. 代名詞・所有限定詞・指示詞・関係詞・不定代名詞

### 3.1 人称・再帰代名詞（純正4格・人工形全廃）＆ 不変化所有限定詞

人工異形（`nosem/vosem/nosuis/vosuis/mai/tai/sai/seis`）および弁別困難な3人称母音密集（`is/eum/eis/eui`）を全廃し、**子音核3人称 `el` 系列＋古典純正1/2/再帰4格** と **不変化前置所有限定詞6語** に分離する。

| 人称・数 | 主格 (NOM) | 対格 (ACC) | 属格 (GEN：独立・客観) | 与格 (DAT) | 前置所有限定詞（不変化・古典直系） |
|---|---|---|---|---|---|
| **1単** | `ego` | `me` | `mei` | `mihi` | `meo` |
| **2単** | `tu` | `te` | `tui` | `tibi` | `tuo` |
| **3単 (性中立)** | `el` | `elum` | `elius` | `elo` | `suo`（再帰）/ `elius`（非再帰） |
| **1複** | `nos` | `nos` | `nostri` | `nobis` | `nostre` |
| **2複** | `vos` | `vos` | `vostri` | `vobis` | `vostre` |
| **3複 (性中立)** | `eli` | `elos` | `elorum` | `elis` | `suo`（再帰）/ `lor`（非再帰） |
| **3再帰** | — | `se` | `sui` | `sibi` | `suo` |

- **ゼロ主語 ＆ 3人称完全性中立（広東語 `佢` 型）**: 主格代名詞（`ego / tu / el / nos / vos / eli`）は対比・焦点・曖昧回避時のみ顕在化し、無標平叙文では省略する。3人称代名詞 `el / eli` は完全性中立を維持し、前置所有限定詞は古典原典直系の `meo / tuo / suo`（2人称主格 `tu` との衝突を完全解消）＋再帰単複共通 `suo`・非再帰 `elius / lor` とする。
- **命題代名詞 `hoc`**: 完全不変化・命題/事態専用（個体参照は `elum` 専用）。

### 3.2 指示詞（48形 → 前置2形＋単独16形）・場所副詞・不定代名詞・関係詞
- **指示詞 2系列化（`ipse` 分離）**:
  - **名詞前置（限定詞用法）**: **完全不変化 `ist`**（近：この）／**`ill`**（遠：あの・その）。例：`ist librum`, `ill puellae`, `ill un`。
  - **単独代名詞用法（性中立4格・`el` と完全平行）**:
    - 近称：`iste / istum / istius / isto`（複 `isti / istos / istorum / istis`）
    - 遠称：`ille / illum / illius / illo`（複 `illi / illos / illorum / illis`）
  - **強意専用**: `ipse`（不変化・強調専用。指示詞体系から分離）。
- **場所副詞（3語）**: **`hic`**（ここ）／**`illic`**（そこ・あそこ）／**`ubi`**（どこ）。距離ねじれを生む `istic` は廃止。
- **不定代名詞（2極化・`qui` 4格平行）**:
  - **存在（人）**：`aliqui` (NOM) / `aliquem` (ACC) / `alicuius` (GEN) / `alicui` (DAT)（物＝`aliquid` 不変化、名詞前置限定詞＝`alique` 不変化）
  - **任意（人）**：`quilibet` (NOM) / `quemlibet` (ACC) / `cuiuslibet` (GEN) / `cuilibet` (DAT)（物＝`quidlibet` 不変化）
  - 稀語 `-piam` と重複 `-dam` は廃止。
- **関係詞（性数不変化・純正4格）**: **`qui`**（NOM）／**`quem`**（ACC）／**`cuius`**（GEN）／**`cui`**（DAT）。前置詞随伴=`Prep + quem`。重い関係節は右外置。

---

## 4. 動詞・時制・法・態・存在構文

### 4.1 重複5体系の外科切除 ＆ コア助動詞4種（`-mos/-tes` 100%統一）

**廃止対象**：推量法 **`fi`**、過去未来 **`Inf + ibam`**、**人称不定詞**（`essero` 含む）、1語孤立存在動詞 **`ihabet`**、**1時制接続法（不規則5幹含む）**。

| 助動詞 | 現在 (6人称) | 未完了過去 (6人称) | 役割（完全非重複） |
|---|---|---|---|
| **`ha / ava`** | `ho / has / ha / hamos / hates / han` | `avo / avas / ava / avamos / avates / avan` | 現在関連完了 `-tu ha` / 過去完了 `-tu ava` |
| **`sta / stava`** | `sto / stas / sta / stamos / states / stan` | `stavo / stavas / stava / stavamos / stavates / stavan` | 進行 `-ndo sta`（不変化）・場所・一時状態・**結果状態受動 `-tus/-ta sta`** |
| **`va`** | `vo / vas / va / vamos / vates / van` | —（過去未来は条件法 `-ía` へ統合） | 近接未来 `Inf + va`・勧誘 `Inf + vamos` |
| **`est / erat`** | `so / es / est / somos / estes / son` | `eram / eras / erat / eramos / erates / eran` | 本質コピュラ・**動作受動 `-tus/-ta est`**（動作主 `per + ACC`） |

> **語尾100%統一則**: コピュラ2複 `estis` を廃止し **`estes`** へ統一。一般動詞・助動詞とも1複/2複は全時制 **`-mos / -tes`** に完全統一する（一般動詞現在/未完了3複は古典フレーバーとして `-nt` を維持、助動詞は軽快な `-n`）。

### 4.2 一般動詞の基本活用表（古典現在2系統 × ロマンス規則統一）

現在形の 2単・3単・3複のみ古典ラテン語原典の響き（長 `-ere` `videt/habent` vs 短 `-ere` `legit/cadunt`）を保全し、1/2複・未完了過去・規則合成過去・条件法・命令形・分詞は **3系統（`-a- / -e- / -i-`）へ完全規則統一**する。

| 活用 | 現在 (1単 / 2単 / 3単 / 1複 / 2複 / 3複) | 未完了過去 | 規則合成過去 | 命令 (2単 / 2複) |
|---|---|---|---|---|
| **第1 (`-are`: `amare`)** | `-o / -as / -at / -amos / -ates / -ant` | `-abam / -abas / -abat / -abamos / -abates / -abant` | `-avi / -avis / -avit / -avimos / -avites / -averunt` | `-a / -ate` |
| **第2長 (`-ēre`: `videre, habere, potere, volere`)** | `-o(eo) / -es / -et / -emos / -etes / -ent` | `-ebam / -ebas / -ebat / -ebamos / -ebates / -ebant` | `-evi / -evis / -evit / -evimos / -evites / -everunt` | `-e / -ete` |
| **第3短 (`-ere`: `legere, dicere, edere, currere`)** | `-o(io) / -is / -it / -emos / -etes / -unt` | （第2長と100%同一：`-ebam`） | （第2長と100%同一：`-evi`） | `-e / -ete` |
| **第4 (`-ire`: `audire, venire, dormire`)** | `-o(io) / -is / -it / -imos / -ites / -iunt(int)` | `-ibam / -ibas / -ibat / -ibamos / -ibates / -ibant` | `-ivi / -ivis / -ivit / -ivimos / -ivites / -iverunt` | `-i / -ite` |

※1単の古典 `-eo / -io`（`habeo, facio, scio, sentio`）は原典どおり許容し、法助動詞 `potere / volere` は規則化（`poto / potet`, `volo / volet`）。

### 4.3 時制・法・態・存在・使役の厳密運用規則
- **合成過去 vs 複合完了 `-tu ha` の厳密境界**:
  - **合成過去（物語・完結過去・アオリスト）**: 過去の完結事象・連続動作（`Veni, vidi, vici.`, `Heri bonum cafeum frigidum bibi.`）。規則語尾（`-avi / -evi / -ivi`）＋コア不規則13語（`esse:fui, dare:dedi, videre:vidi, venire:veni, vincere:vici, facere:feci, dicere:dixi, habere:habui, stare:steti, ire:ivi, ferre:tuli, velle:volui, bibere:bibi`）。
  - **複合完了 `-tu ha`（現在関連完了）**: 発話時点につながる完了・経験・結果（`Iam ianuam clausu ho.`, `Nunc intellectu ho!`）。
- **分詞の屈折原則（用法固定＝不変化 vs 用法自由＝形容詞屈折・新規語尾ゼロ）**:
  - **① 過去分詞（`-t-` 幹）の2分法**（古典原典×西・葡・伊・羅の黄金則）：
    - **用法固定（能動完了 `-tu ha / -tu ava / -tu avía` および省略リアクション `Factu!`）**：**不変化 `-tu`** を維持する（伊・仏のような目的語との一致地獄を導入しない：`Iam ianuam clausu ho.`, `Nunc intellectu ho!`）。コア不規則12語幹（`est-, fact-, dict-, script-, vis-, vent-, apert-, claus-, lect-, mort-, nat-, post-`＋`intellect-, pervent-` 等）以外は `-at- / -et- / -it-`。
    - **用法自由（動作受動 `est`・結果状態 `sta`・限定形容詞用法・名詞的用法）**：**A類形容詞（`-us / -a`・名詞第1/2変化24枠を100%流用）として性・数・格一致**させる（`-um` の旧中性主格混入のみ引き続き禁止）。
      - 例（動作受動・状態）：`Epistula per puellam scripta est.`、`Porta per elum aperta est, et nunc aperta sta.`、`Opus completus non sta.`
      - 例（限定・名詞化）：`Epistulam scriptam legi.`（書かれた手紙を読んだ）、`Mortui non loquunt.`（死者は語らない）
  - **② 現在分詞（`-nte`）vs 進行・付帯動副詞（`-ndo`）の2分法**:
    - **用法固定（進行 `-ndo sta`・付帯状況 `-ndo V`）**：**不変化 `-ndo`**（`cafeum bibendo sto`, `cantando ambulat`）。
    - **用法自由（限定形容詞用法・名詞的用法）**：**B類形容詞（`-nte / -ntem / -ntis / -nti`、複 `-ntes / -ntes / -ntum / -ntibus`・男女同型4格一致）**として屈折させる（例：`Puerum currentem vidi.`, `Serveros laborantes video.`）。
- **条件法 `-ía` ＆ 条件文の時制対応（古典原典×フランス語同型）**:
  - 活用：不定詞語幹（`-ar- / -er- / -ir-`）＋`-ía / -ías / -íat / -íamos / -íates / -ían`（過去条件法＝`-tu avía`）。
  - **条件文の3型**：①現実条件 `Si + 現在 → 現在 / 未来`、②現在反事実 `Si + 未完了過去 → 現在条件法 (-ía)`、③過去反事実 `Si + 過去完了 (-tu ava) → 過去条件法 (-tu avía)`（混合条件：過去条件→現在帰結のみ `Si + -tu ava → -ía` 許容）。
  - **3機能の境界**：仮定帰結（`si` 節対）、過去未来（過去主節＋`que` 節：`El dixit que veniría.`）、単独推量（現在推量＝時制副詞 `nunc` または古典副詞 `forsan` 併用推奨：`Nunc dormiría.` / `Forsan nunc dormit.`、過去推量＝`-tu avía`）。
- **接続法・人称不定詞の代替**: 勧誘1複=`Inf + vamos`、丁寧依頼=命令+`quaeso`（or `potes + Inf, quaeso?`）、同主語補文=不定詞、異主語補文=`que`＋直説法/条件法。
- **存在構文**: 孤立 `ihabet` と存在否定属格を廃止し、動詞吸着接語 `i`＋`ha` 系列＋**通常対格 (ACC)** で全時制を SOV 一貫生成する（`i ha`［ある］/ **`non i ha`**［ない］/ `i ava`［あった］/ **`i habere va`**［あるだろう］/ `i havía`［あるはずだ］）。
- **法助動詞**: `potere / debere / volere`（通常主語＋不定詞）。v5.1 の与格経験者＋`licet` は全廃（非人称必要のみ `est necesse + Inf`）。
- **使役（`facere`）・放任（`laxare`）の格交替（ロマンス共通則）**:
  - 埋め込み動詞が**自動詞** → 被使役者/被放任者は **ACC**（`Puerum currere feci.`, `Me ire laxa!`）。
  - 埋め込み動詞が**他動詞**（直接目的語 ACC あり）→ 二重 ACC 回避のため **DAT**（`Puero librum legere feci.`, `Mihi librum legere laxa!`）。

---

## 5. 統語・語順・否定・疑問・伝聞・前置詞・接続詞

- **柔軟 SOV 基本骨格**:
  1. **左端トピック枠**: `de + ACC,` のみ（`quoad`・再受容強制を廃止）。
  2. **中央骨格**: `S (DAT) O [V (Aux)]`（右枝の動詞複合体は**最大2語**まで厳守。未来＋法助動詞・未来＋受動など3要素が重なる場合は、条件法 `-ía`・時制副詞＋現在・再帰受動で2語に収める。例：`Cras telelaborem facere potería.`）。
  3. **右端外置**: 重い前置詞句・目的語付き不定詞句・関係節・`que` 補文・並列列挙は動詞群の右へ外置する。
  4. 口語では深い中央埋め込みを避け、並列接続と右外置を優先する（数値KPI上限は廃止）。
- **否定位置の3境界厳密定義 ＆ 一律否定一致**:
  - ① **動作複合体**: `non` は常に `[V (Aux)]` の直前（例：`Pausam non facio.`, `Elum non visu ho.`）。
  - ② **コピュラ・結果状態受動**: 古典原典どおり述語補語（形容詞・状態過去分詞 `-tus/-ta`）の後ろ、定動詞 `est / sta` の直前（例：`Liber bonus non est.`, `Opus completus non sta.`）。
  - ③ **存在構文**: 動詞吸着接語 `i` を含む塊の直前 **`non i ha`**（例：`Hic aquam non i ha!`）。
  - 相関否定 **`nec`**・否定代名詞（`nemo, nihil, numquam`）の位置を問わず、**常に上記否定位置へ `non` を置く一律否定一致**へ統一（位置依存切替を廃止）。
  - 直接禁止：`non + 命令`（`Non time!`）。
- **疑問・伝聞**:
  - **Yes/No 疑問**: 語順不変＋上昇調 **`?`** を無標とする（強調確認時のみ任意で文末 `ne?` 許容）。
  - **疑問詞疑問**: **文頭移動（WH-fronting）** へ統一（`Quid agis?`, `Qui ad hotelum de Tokyo ivit?`）。SOV 原位置規則は廃止。
  - **伝聞**: 文頭 **`dicunt que ...`** を標準とする（文末単独 `ke` は任意許容、**`... ke ne?` 同時連結は禁止**）。
- **前置詞（厳密19語・`intro` 完全廃止・Lv.1 空間2格対立）**:
  - **設計思想**: 前置詞句（PP）は廃止された奪格・場所格・具格を補助するモジュールであり、SOV 文中で補語領域を明示する。
  - **格支配（暗記コストゼロの2層則）**:
    - **空間3語（`in, sub, super`）＝静止 DAT ／ 方向 ACC**：場所・所在・状態（動かない位置）は **DAT**（`Homo in domo sta.`, `In buso iPhone oblivivi.`, `In progresso`）、移動・到達方向は **ACC**（`In domum it.`, `In busum ascendevit.`）。この2格対立により任意前置詞 `intro` は完全廃止する。
    - **その他16語＝100% ACC 統一**：格支配の丸暗記を廃し、例外なく `ACC` を取る。
  - 空間：`in`（静止DAT / 方向ACC）, `sub`（静止DAT / 方向ACC）, `super`（静止DAT / 方向ACC）, `ex`, `ad`, `da`（**起点専用**）, `juxta`, `inter`
  - 時間・経路：`ante`, `post`, `per`（経路・**受動動作主**）, `durante`, `usque`, `intra`（期間内・`infra` 期限用法を統合）
  - 関係・基準：`cum`, `sine`, `pro`, `de`, `contra`, `secundum`
  - **不定詞・`que` 節補語の公認（6前置詞限定）**: 時間・目的・除外の6前置詞（**`pro, ad, ante, post, sine, per`**）は、`ACC` 名詞句に加えて不定詞（同主語：`Ante cenare`, `Pro vincere`, `Ad verificare`）および `que + 節`（異主語：`pro que tu venis`）を取れる。目的語を伴う不定詞句・`que` 節は**左端コンマ分離（`Ante cenam parare, manum lavavi.`）または右外置**を義務化し、主節との句境界衝突を防ぐ。
  - ※`sine moram` は副詞 `statim`、`praeter` は `salvo`（例外・〜を除き）へ整理。
- **従属接続詞（コア6語）**: **`que`**（補文）, **`si`**（条件）, **`quia`**（理由）, **`quando`**（時）, **`dum`**（同時・〜の間）, **`etsi`**（譲歩）。`nisi → si non`、`dummodo → dum` へ統合。
- **廃止した構文**: `Aktionsart` 5接頭辞＋前方分離交替（反復 `re-` のみ非分離接頭辞として保持）、述語分裂強調、2倍重複（`-ndo + V` は付帯状況限定）。

---

## 6. 音韻・正書法・強勢（古典復元音ベース透明 G2P）

「例外ゼロ」の誇大宣言を撤回し、**古典復元音に準拠した透明規則 G2P（Aurea Standard）** として厳密定義する。

- **母音・二重母音**: 純粋5母音 `[a, e, i, o, u]`、下降二重母音 `ae=[ae̯], oe=[oe̯], au=[au̯], eu=[eu̯]`（1音節扱い）。中世3大変化（`ae→e`, `h` 脱落, `ti→[tsi]`）は引き続き封印し古典の明晰な響きを保持する。
- **子音**: `c=[k]`, `g=[ɡ]`, `sc=[sk]`, `gn=[ɡn]`, `h=[h]`, `v=[v]`, `j=[j]`。
- **明示的有標規則（3点）**:
  1. ギリシャ由来二重字 **`ph / th / ch` は綴りごと `f / t / c` へ完全統合**する（`filosofia, tema, tecnica, scola`）。
  2. **`qu=[kʷ], gu=[ɡʷ], x=[ks]`** を公認2文字/合字規則として定義する。
  3. **同子音重複は長子音 `[Cː]`** として明瞭に発音する（`puella, illic, allora, esse`）。
- **強勢・鋭アクセント規則**:
  - 無標強勢は**全語共通で次末音節**（`ámat, légit, páter, líbrus, amícus, laborámos`）。
  - 次末以外の強勢には鋭アクセント（`´`）を付す。意味弁別に必須な**条件法 `-ía` 系は常時義務表記**、倒数第3強勢（`fácere, légere, débitus` 等）は学習・TTS用として明示（日常チャットでは任意省略可）。
- **外来パススルー層**: 上記 G2P は**屈折語彙専用**とし、無屈折固有名詞（`Tokyo, Shinjuku, Python, iPhone`）は公式な原綴パススルー層として分離する。

---

## 7. 語彙2層モデル・軽動詞4種・日常会話修復層

- **2層語彙モデル（普通名詞100%屈折同化 × 固有名のみ無屈折パススルー）**:
  1. **屈折語彙（固有コア ＋ 一般外来普通名詞の完全編入）**:
     - **固有コア・現代造語**: 古典ラテン語原典の切れ味ある基礎語幹（`edere, bibere, loqui, pervenire, quaeso, forsan` 等）およびラテン語幹造語（`computator, administrator, interrete, telelabor, aeroportus, supermercatus` 等）。※`servitor` 衝突を解消し、管理者=`administrator`、サーバ=`serverus`。
     - **一般外来普通名詞の自動編入則（英語 `-s` 複数廃止・完全4格化）**:
       - **`-a` 終わりの普通外来語**（`systema, pizza, sauna, camera` 等）：`-us` を付けず、そのまま **第1変化女性**（`-a / -am / -ae / -ae`, 複 `-ae / -as / -arum / -is`）へ編入する（最適化2性制の例外ゼロ原則と完全整合）。
       - **`-a` 以外の普通外来語**（`hotel, bus, ramen, sushi, cafe, server` 等）：子音末・`-e/-i/-u` 末はそのまま **`+ -us`**（`hotelus, busus, ramenus, sushius, cafeus, serverus`）、`-o` 末は **`-o → -us`**（`radius, videus`）として **第2変化男性**（`-us / -um / -i / -o`, 複 `-i / -os / -orum / -is`）へ100%編入する。
     - **外来動詞の2ルート（全ロマンス共通則）**: 即席・未帰化語は軽動詞 `facere / dare`＋原形（`login facere, backup facere, click dare`）、定着技術動詞は **第1活用 `-are`** へ編入（`optimizare, clicare, formatare`）。
  2. **無屈折語彙（固有名詞・製品名専用パススルー層）**: 人名・地名・ブランド・製品名（`Tanaka, Tokyo, Shinjuku, Python, iPhone`）のみ原綴・無屈折で保持する。格は対格=無標（有生曖昧時のみ `ad` 任意）、属格=`de`、与格=`ad` とする（`pe` 廃止）。形容詞が付く場合は形容詞側が性・数・格を代理標示する（例：`novum iPhone`）。
- **軽動詞ファクトリー（4種へ圧縮）**: **`facere`**（実行：`pausam facere, login facere`）、**`habere`**（保有・維持：`licentiam habere, curam habere`）、**`dare`**（付与：`licentiam dare`）、**`capere`**（開始・受容：`initium capere`）。`tenere / ponere` は上記へ統合。
- **前置詞・接頭辞＋基本動詞の合成語彙体系**: コア基本動詞20語 × 接頭辞18種（単一162語＋2段複合300語＝全462語）および `-tio / -tor / -bile / -nte / -tus` 連鎖派生の一覧は [AUREA_V6_VERB_DERIVATION_LEXICON.md](../AUREA_V6_VERB_DERIVATION_LEXICON.md) を参照。
- **日常談話標識（13語・復元音整合）**: `salve, vale, ecce, claro, bene, quaeso, gratias, scusa, allora, dunque, tamen, veramente, immo`（`queso → quaeso`、`veremente → veramente`、`haha` 削除）。
- **エラスムス日常修復層（v6.0 完全正規化）**:
  - 挨拶：`Quid agis?`, `Quota hora est?`, `Ut vales?`, `Bene sto.`（`me habeo` 廃止）
  - 修復4スロット：①聴取確認 `Repete, quaeso.` / ②意味照会 `Quid hoc significat?`（`sibi volet` 廃止） / ③誤り訂正 `Immo, [...]` / ④換言 `id est`
  - 短文リアクション：`Intellectu ho.`（了解）, `Factu!`（対応済）, `Gratias!`（助かる）, `Cum gusto.`（喜んで）, `Nihil est.`（どういたしまして）, `Mane!`（待って）, `Bene!`（ナイス）, `Valde bene!`（最高）

---

## 8. 別冊 *Aurea Technica* スリム改訂方針（専門語彙集への純化）

旧 `AUREA_TECHNICA_APPENDIX.md` から文書規約・開発運用・重複標識・奪格凍結句を除去し、**純粋な専門レジスター語彙集**へ再編する。

| カテゴリ | v5.2（過剰・矛盾） | v6.0 スリム確定仕様 |
|---|---|---|
| **推論・帰結** | `dunque / ergo / unde / proinde` | **`dunque`**（汎用）／**`ergo`**（論理演繹）の2語のみ |
| **資格・役割** | `qua / ut / tanquam`（格透過特例） | **`como` + NOM（基本形）固定** へ統合（例：`Homo como civis ...`, `Elum como civis vidi.`） |
| **主題枠** | `de` / `quoad`（再受容強制） | **`de + ACC,`** へ一本化 |
| **換言・例示** | `i.e. / viz. / sc. / vulgo / sive` + `v./s.` | **`id est (i.e.)`**（同値）／**`sive`**（別名）／**`e.g.`**（例示） |
| **Issue 状態** | `Propositum / Completum / In progressu / In examine / In suspenso / Faciendum` | **`Propositus / Approbatus / Reiectus / Completus`**（状態述語＝男性無標単主格 `-tus`）、**`In progresso / In examini / In suspenso`**（静止状態 `in + DAT` 準拠）、**`Ad facere / Ad verificare`**（旧中性 `-um`・奪格禁止） |
| **学術凍結句** | 奪格のまま仕様内混入（`ceteris paribus`, `pro tempore` 等） | Aurea 内表現は ACC 正規化（`pro tempum`）。奪格原形を残す学術慣用句は**斜体の文法外外来引用**として隔離 |
| **文書/Git規約** | Disputatio ADR・幾何学8タグ・議会5見出し・3極ポインタ・Git/PR・欄外記号 | **言語仕様から完全除去**（プロジェクト運用テンプレート `templates/` へ外出し） |

---

## 9. Fusion 分離 ＆ L1–L4 ゼロ回帰負債からの独立ロードマップ

1. **SSOT・仕様書の完全分割**: `AUREA_SPECIFICATION.md` / `aurea_spec_data.json` から Fusion（F01–F04）を分離し、独立仕様 `FUSION_SPECIFICATION.md` ＆ `fusion_spec_data.json` として別管理する。
2. **L1–L4 ゼロ回帰制約の解除**: `Cataclysmic Latin L1–L4` の80文ゼロ回帰テストは崩壊ルート専用として維持し、Aurea Romana v6.0 は独立した90文ベンチマーク（[AUREA_V6_BENCHMARK_90.md](../AUREA_V6_BENCHMARK_90.md)）で独自検証する。
3. **分離先 Fusion v6.0 への同期提言**: 呼格廃止に連動した**4声調化**（主中/対低/属昇/与降）、基礎語幹限定単音節化（借用・派生2音節上限）、証拠性接語2極化、前置複数接語 `s=`、否定/禁止 `n-V` 統一、Aktionsart 接頭辞廃止、キリル/NFC の外部実装層隔離。

---

# 【添付本体 2】 AUREA_V6_BENCHMARK_90.md（全90文ベンチマーク・全文）

# Aurea Romana v6.0 全90文ベンチマーク改訂案（B案：純正4格制 × 外科的スリム化）

本書は、現行 `grammar_engine.py`（v5.2 `level='AUREA'` `raw_output`）による全90文ベースライン（**Before**）を、[AUREA_V6_SPECIFICATION_DRAFT.md](AUREA_V6_SPECIFICATION_DRAFT.md)（**B案：柔軟 SOV・純正4格［NOM/ACC/GEN/DAT］・奪格/呼格廃止・形容詞2クラス性数格一致［名詞24枠流用］・古典復元音維持**）の規則で100%整合改訂した完全対照表（**After**）である。

---

## パート 1：基礎古典 30文（`#01`–`#30`）

| # | 日本語訳 | Before（v5.2 実出力） | After（v6.0 B案・純正4格） | 主な改訂ポイント |
|---|---|---|---|---|
| **01** | 少年は本を読む | `puer librum legit.` | `Puer librum legit.` | 維持（SOV・2格弁別・`-er` 許容） |
| **02** | 少女は水を飲む | `puella aquis bibit.` | `Puella aquam bibit.` | 部分属格 `-is` 全廃 → 通常 ACC |
| **03** | 王は息子に剣を与えた | `rex filiui gladium dedit.` | `Rex filio gladium dedit.` | 人工与格 `-ui` 全廃 → 古典純正 DAT `filio` |
| **04** | 主人は奴隷の家を見た | `dominus servis domum vidit.` | `Dominus servi domum vidit.` | 第2単数純正 GEN `servi` へ刷新 |
| **05** | 兵士たちは都市を占領した | `milites urbem capeverunt.` | `Milites urbem capeverunt.` | 維持（規則合成過去 `-verunt`） |
| **06** | 狼は羊を貪るだろう | `lupus ovem vorare va.` | `Lupus ovem vorare va.` | 維持（近接未来 `Inf + va`） |
| **07** | 母は娘を愛している | `mater filiam amat.` | `Mater filiam amat.` | 維持 |
| **08** | 一枚の葉が落ち、葉群が落ちる | `folius cadit et folia cadunt.` | `Folius cadit et folii cadunt.` | 旧中性複数 `folia` 禁止 → 第2男性複数 `folii` |
| **09** | 森に雨が降る | `in silvam pluit.` | `In silvae pluit.` | Lv.1 空間静止 `in + DAT`（第1女性単数 DAT `silvae`） |
| **10** | 王は敵を見ない | `rex hostem non videt.` | `Rex hostem non videt.` | 維持（動詞直前否定 `non`） |
| **11** | 誰も本を持っていない | `nemo librum non habet.` | `Nemo librum non habet.` | 維持（一律否定一致） |
| **12** | 少年は本を読みたがる | `puer librum legere volet.` | `Puer librum legere volet.` | 維持 |
| **13** | 手紙は少女によって書かれる | `epistula da puella scriptu est.` | `Epistula per puellam scripta est.` | 受動動作主 `da → per`＋ACC `puellam`＋受動過去分詞性数格一致 `scripta` |
| **14** | 兵士は勇敢に戦う | `fortemente miles pugnat.` | `Miles fortemente pugnat.` | B類副詞 `forte + mente`・無標 SOV |
| **15** | 少年は素早く走る | `celeremente puer currit.` | `Puer celeremente currit.` | B類副詞 `celere + mente`・無標 SOV |
| **16** | もし王が来ていたら都市は保った | `si rex ventu ava, urbs staríat.` | `Si rex ventu ava, urbs statu avíat.` | 過去反事実の厳密整合（`Si + -tu ava → -tu avía`） |
| **17** | 父は息子が来ると言った | `pater filium venire dixit.` | `Pater dixit que filius venit.` | 異主語補文を `que` 節右外置へ統一 |
| **18** | 私はパンを食べる | `ego panis edo.` | `Panem edo.` | ゼロ主語徹底＋部分属格廃止 `panem` |
| **19** | 君はワインを飲む | `tu vinis bibis.` | `Vinum bibis.` | ゼロ主語徹底＋部分属格廃止 `vinum` |
| **20** | 私たちは平和を求める | `nos pacem quaerimus.` | `Pacem quaeremos.` | ゼロ主語徹底＋1複 `-mos` 統一 |
| **21** | 君たちは王の声を聞く | `vos regem auditis.` | `Regem audites.` | ゼロ主語徹底＋2複 `-tes` 統一 |
| **22** | 犬は肉を食べる | `canis carnis edit.` | `Canis carnem edit.` | 部分属格廃止 → 通常 ACC `carnem` |
| **23** | 人は家の中にいる | `homo in domum sta.` | `Homo in domo sta.` | Lv.1 空間静止 `in + DAT`（古典原典どおり `in domo`） |
| **24** | 少年は本を読み終えていた | `puer librum lectu ava.` | `Puer librum lectu ava.` | 維持 |
| **25** | 少女は歌いそして踊る | `puella cantat et saltat.` | `Puella cantat et saltat.` | 維持 |
| **26** | 王は奴隷たちを解放した | `rex servos liberavit.` | `Rex servos liberavit.` | 維持 |
| **27** | 師は弟子に真理を語る | `magister discipului veritatem dicit.` | `Magister discipulo veritatem dicit.` | 人工与格 `-ui` 全廃 → 古典純正 DAT `discipulo` |
| **28** | 鳥たちは空を飛ぶ | `aves in caelum volant.` | `Aves in caelo volant.` | Lv.1 空間内活動 `in + DAT`（古典原典どおり `in caelo`） |
| **29** | 水は冷たい | `aqua frigida est.` | `Aqua frigida est.` | 維持 |
| **30** | 愛はすべてを征服する | `amor omnia vincit.` | `Amor totum vincit.` | 中性複数 `omnia` 禁止 → 男性単数 ACC `totum` |

---

## パート 2：日常・名言 20文（`#31`–`#50`）

| # | 日本語訳 | Before（v5.2 実出力） | After（v6.0 B案・純正4格） | 主な改訂ポイント |
|---|---|---|---|---|
| **31** | 来た、見た、勝った | `veni, vidi, vici.` | `Veni, vidi, vici.` | 維持（合成過去・完結物語連鎖） |
| **32** | 風立ちぬ | `ventus se levat.` | `Ventus se levat.` | 維持 |
| **33** | 今コーヒーを飲んでいる | `nunc cafeam bibendo sto.` | `Nunc cafeum bibendo sto.` | `cafea` 廃止 → `-a` 以外外来名詞 `-us` 同化（第2男性 ACC `cafeum`） |
| **34** | 昨日田中さんを見た | `heri pe Tanaka vidi.` | `Heri Tanaka vidi.` | 専用マーカー `pe` 廃止 |
| **35** | 今ごろ寝ているんだろうな | `dormiendo fi.` | `Nunc dormiría.` | 推量法 `fi` 廃止 → 条件法現在推量（時制副詞 `nunc` 併用で推量明確化） |
| **36** | ドアをもう閉めてある | `iam ianuam clausu ho.` | `Iam ianuam clausu ho.` | 維持（現在関連完了 `-tu ha`） |
| **37** | 明日家へ帰るつもりだ | `cras domum redire vo.` | `Cras ad domum redire vo.` | 方向 `ad + ACC` 明確化 |
| **38** | 少年に本を読ませた | `puerui librum legere feci.` | `Puero librum legere feci.` | 人工 `-ui` 全廃 → 古典純正使役与格 `puero` |
| **39** | 私を行かせて！ | `me ire laxa!` | `Me ire laxa!` | 維持 |
| **40** | 夕食の前に手を洗った | `ante cenaro manum lavavi.` | `Ante cenare manum lavavi.` | 人称不定詞 `cenaro` 廃止 → 同主語不定詞 `cenare` |
| **41** | 友よ、水を飲んでいるね | `amice, aquis bibis.` | `Amicus, aquam bibis.` | 任意呼格 `-e` 全廃 → NOM `Amicus`、部分属格廃止 |
| **42** | 東京でPythonを学んでいる | `in Tokyo pe Python disco.` | `In Tokyo Python disco.` | `pe` 廃止（無屈折語彙は語順で処理） |
| **43** | 今日は働かない | `hodie non laboro.` | `Hodie non laboro.` | 維持 |
| **44** | その本は良い | `liber bonus est.` | `Liber bonus est.` | 維持（`-er` 第2男性・`N + Adj`） |
| **45** | 少年は疲れている | `puer fessus sta.` | `Puer fessus sta.` | 維持（一時状態 `sta`） |
| **46** | ホテルへ行こう！ | `ad hotelum veniamus!` | `Ad hotelum venire vamos!` | 接続法廃止 → 勧誘 `Inf + vamos`、普通外来名詞 `hotelus` ACC `hotelum` |
| **47** | バスにiPhoneを忘れた！ | `in busum pe iPhone oblivivi.` | `In buso iPhone oblivivi.` | Lv.1 空間静止 `in + DAT`（`busus → buso`、移動 `#68 in busum` と対比）、固有名 `iPhone` 無屈折 |
| **48** | 勝つために私たちは戦う | `pro vincermos pugnamus.` | `Pro vincere pugnamos.` | 人称不定詞廃止、`pugnamus → pugnamos` |
| **49** | もし雨が降ったら家にいるよ | `si pluit, domo manere vo.` | `Si pluit, in domo manere vo.` | Lv.1 空間静止 `in + DAT`（`in domo` で古典原典と一致） |
| **50** | 塩とパンが少しある | `salis et panis habeo.` | `De salem et panem habeo.` | 部分属格 `-is` 全廃 → 部分強調 `de + ACC` |

---

## パート 3：高度構文 20文（`#51`–`#70`）

| # | 日本語訳 | Before（v5.2 実出力） | After（v6.0 B案・純正4格） | 主な改訂ポイント |
|---|---|---|---|---|
| **51** | 私の新しいPCはあなたのより速い | `meis novus computatrus plus rapidus quam teis est.` | `Meo novus computator plus rapidus quam tui est.` | 古典直系所有限定詞 `meo`＋独立属格 `tui`、`computatrus → computator` |
| **52** | 彼女は静かに、そして上手に話す | `is quietemente et bene parlat.` | `El quietamente et bene loquit.` | 性中立3単 `el`、古典直系 `loquit`、A類女性副詞 `quietamente` |
| **53** | 昨日のカフェで私たちは互いを見た | `heri nos in cafearium nosem mutuo vidimos.` | `Heri in cafeario nos mutuo vidimos.` | ゼロ主語、Lv.1 空間静止 `in + DAT`（`cafeario`）、人工 `nosem → nos` |
| **54** | この本ではなく、あれを私にください | `non istum librum, sed mai illum des, queso.` | `Non ist librum, sed illum mihi da, quaeso.` | 前置不変化 `ist`、古典与格 `mihi`、接続法 `des → da`、`quaeso` |
| **55** | 会議は2026年12月15日14時30分だ | `videocolloquius in 2026-12-15 ad horam decem-quattuor et tresginta est.` | `Videocolloquius in 2026-12-15 ad horam decem-quattuor et tresginta est.` | 維持（ISO日付・不変化数詞） |
| **56** | あなたは今夜ラーメンを食べますか？ | `hodie-nox tu ramenum manducas ne?` | `Hodie-nox ramenum edis?` | ゼロ主語、古典直系 `edis`、普通外来名詞 `ramenus` ACC `ramenum`、疑問 `?` 基本 |
| **57** | 誰が東京のホテルへ行ったのですか？ | `qui ad hotelum de Tokyo ivit?` | `Qui ad hotelum de Tokyo ivit?` | 普通外来名詞 `hotelum`（ACC）＋無屈折固有名 `de Tokyo`、疑問詞文頭移動 |
| **58** | 私が昨日買った本はとても面白い | `liber quem ego heri comparavi valde bonus est.` | `Liber valde bonus est, quem heri comparavi.` | ゼロ主語＋関係節の右外置 |
| **59** | あなたが来るために私は駅で待った | `ego pro te venires in stationem mansevi.` | `In stationi manevi, pro que tu venis.` | Lv.1 空間静止 `in + DAT`（`stationi`）、規則合成過去 `manevi`、`pro que` 節右外置 |
| **60** | 誰もその秘密を絶対に知らない | `numquam nemo illum secretum non scit.` | `Numquam nemo ill secretum non scit.` | 名詞前置不変化 `ill`、一律否定一致 |
| **61** | 恐れるな、今すぐ出発しよう！ | `non time, nunc partiamos!` | `Non time, nunc partire vamos!` | 接続法 `partiamos` 廃止 → 勧誘 `Inf + vamos` |
| **62** | 彼は来ただろうに（もし時間があれば） | `si is tempum habebat, is ventu avíat.` | `Si el tempum habitu ava, ventu avíat.` | 性中立 `el`、過去反事実統一（`habitu ava → ventu avíat`）、単一語幹 `tempum` |
| **63** | 彼女はもう空港に着いたのだろう | `iam is ad aeroportum arrivatu fi.` | `El iam ad aeroportum perventu avía.` | 性中立 `el`、古典直系 `perventu`、過去推量 `fi → -tu avía` |
| **64** | 扉は彼によって開けられ、今開いている | `porta da eum apertu est, et nunc apertu sta.` | `Porta per elum aperta est, et nunc aperta sta.` | 受動動作主 `da → per`、`eum → elum`、動作/状態受動分離＋過去分詞性数格一致 `aperta` |
| **65** | 私は明日リモートワークできるはずだ | `cras ego telelaborem facere potere vo.` | `Cras telelaborem facere potería.` | ゼロ主語、条件法推量で動詞複合体を**最大2語**に収束（`potere vo` 3語解消） |
| **66** | 優秀な女性プログラマがAIを最適化した | `bona programmatista intellectrum optimizavit.` | `Bona programmatista intellectrum optimizavit.` | 維持（自然性・評価前置 `bona`） |
| **67** | 友人たち（女）よ、iPhoneを見て！ | `amicae, pe iPhone videte!` | `Amicae, iPhone videte!` | `pe` 廃止、NOM 複数そのまま呼びかけ |
| **68** | バスに乗って、スーパーのそばで降りた | `intro busum ascendevit et juxta supermercatum descendevit.` | `In busum ascendevit et juxta supermercatum descendevit.` | `intro` 完全廃止 → Lv.1 空間方向 `in + ACC`（`busum`、`#47 in buso` と対比） |
| **69** | 息子たちは複数台のサーバを管理する | `filii multos serveros administrant.` | `Filii multos serveros administrant.` | 普通外来名詞 `serverus` 複数 ACC `serveros`＋形容詞性数格一致 `multos` |
| **70** | 雨だったけれど、私たちは楽しく歩いた | `etsi pluebat, felicemente nos ambulavimos.` | `Etsi pluebat, felicemente ambulavimos.` | ゼロ主語、B類副詞 `felicemente` |

---

## パート 4：旧 v5.0 / v5.1 モジュール改訂 10文（`#71`–`#80`）

| # | 日本語訳 | Before（v5.2 実出力） | After（v6.0 B案・純正4格） | 主な改訂ポイント（スラブ4モジュール＆重複法切除） |
|---|---|---|---|---|
| **71** | 今日は寒くて、なんだか眠くなってきた | `hodie mai frigidus est, et se dormire volet.` | `Hodie frigus sentio, et dormire volo.` | 与格経験者 `mai`・反射 `se volet` 廃止 → 通常主語 |
| **72** | ごめん、いま水が一滴もないんだ！ | `scusa, nunc aquis non ihabet!` | `Scusa, nunc aquam non i ha!` | 存在否定属格 `-is`・`ihabet` 廃止 → `non i ha`＋ACC |
| **73** | 誰かがたった今飲み干したばかりらしいよ | `quispiam totum cafeum de perbibere venit ke.` | `Dicunt que aliqui totum cafeum bibere finivit.` | `-piam → aliqui`、`per-` 廃止→`finivit`、形容詞＋外来名詞 ACC 一致 `totum cafeum`、文頭伝聞 |
| **74** | ある人がここには美味しいコーヒーがあると言った | `quisdam mai dixit que hic semper bonus cafeus ihabet!` | `Aliqui mihi dixit que hic bonum cafeum semper i ha!` | `quisdam → aliqui`、`mai → mihi`、`ihabet → i ha`＋ACC `bonum cafeum` |
| **75** | じゃあ、ここでちょっとうたた寝してもいい？ | `allora, hic subdormire licet ne?` | `Allora, hic paululum dormire poto?` | `sub-` 廃止→`paululum`、`licet` 廃止→`potere`、疑問 `?` |
| **76** | ここで寝るのはダメだが、誰でも休憩できる | `hic non dormire licet, sed quislibet pausam facere potet.` | `Hic dormire non potes, sed quilibet pausam facere potet.` | `licet` 廃止→`potere`、`quislibet → quilibet`、否定位置修正 |
| **77** | 君、昨日働き過ぎたんだろうな！ | `heri tu superlaboratu fi!` | `Heri nimis laboratu avías!` | ゼロ主語、`super-` 廃止→`nimis`、過去推量 `fi → -tu avías` |
| **78** | 彼女は空港へ行くつもりだった | `illa ad aeroportum ire ibat.` | `El ad aeroportum iría.` | 過去未来 `Inf + ibam` 廃止 → 条件法 `-ía`、性中立 `el` |
| **79** | 私はそれをもう知っている、君がここにいるのは良いことだ | `iam ego hoc scio, et hic te essere bonus est.` | `Hoc iam scio, et bonus est que tu hic es.` | ゼロ主語、人称不定詞 `essere` 廃止 → 異主語 `que` 節右外置 |
| **80** | 走ることにかけては、私は本当に走ったんだ！ | `currere, vere ego currevi!` | `Valde vere currevi!` | 述語分裂廃止 → `valde` 強調、ゼロ主語 |

---

## パート 5：v5.2 ロマンス拡張 ＆ レジスター改訂 10文（`#81`–`#90`）

| # | 日本語訳 | Before（v5.2 実出力） | After（v6.0 B案・純正4格） | 主な改訂ポイント（自己矛盾一掃） |
|---|---|---|---|---|
| **81** | 新しい基準に従って私たちは働く | `nos secundum normam novam laboramos.` | `Secundum normam novam laboramos.` | ゼロ主語、前置詞 ACC＋形容詞性数格一致 `normam novam`（PP 境界確定） |
| **82** | 王は管理者に許可を与え、気を配り続ける | `rex servitorui licentiam dat et curam tenet.` | `Rex administratori licentiam dat et curam habet.` | `servitor → administrator`、古典純正与格 `-i`、軽動詞 `tenere → habere` |
| **83** | 昨日、私は美味しい冷たいコーヒーを飲んだ | `heri ego bonum cafeum frigidum bibevi.` | `Heri bonum cafeum frigidum bibi.` | ゼロ主語、サンドイッチ `bonum cafeum frigidum`（外来第2男性 `cafeus` ACC 一致）、`bibevi → bibi` |
| **84** | ごめん、もう一度言って；今わかった、助かる！ | `scusa, itera, queso; nunc intellexi, gratum!` | `Scusa, repete, quaeso; nunc intellectu ho, gratias!` | `itera → repete`、`queso → quaeso`、現在関連完了 `-tu ha`、`-um` 違反 `gratum! → gratias!` |
| **85** | システムに関しては、私はそれを1時間以内に最適化した | `quoad systemam, ego infra horam eum optimizavi.` | `De systemam, elum intra un horam optimizavi.` | `quoad → de`、`-a` 末外来名詞第1女性 ACC `systemam`、ゼロ主語、`eum → elum`、`infra → intra`、不変化 `un` |
| **86** | 明快な技術基準が有効だ；ゆえにバグを遅滞なく修正する | `clara norma technica valet; ergo sine moram errorem emendamos.` | `Clara norma tecnica valet; ergo errorem statim emendamos.` | `ch → c` `tecnica`、演繹 `ergo` 保持、`sine moram → statim` |
| **87** | あの1台を除いて、すべてのサーバが稼働している | `omnes servitores laborant, praeter illum unum.` | `Omnes serveri laborant, salvo ill un.` | サーバ=`serverus`（複数 NOM `serveri`）、`praeter → salvo`、前置不変化 `ill`、不変化 `un` |
| **88** | 作業が完了しない限り、私は休憩を取らない | `ego pausam non facio, nisi opus completu est.` | `Pausam non facio, si opus completus non sta.` | ゼロ主語、`nisi → si ... non`、結果状態受動 `est → sta`＋分詞性数格一致 `completus`、単一語幹 `opus` |
| **89** | 人間は市民としての資格において法を守る；したがって平和が保たれる | `homo qua civis legem observat; proinde pax stat.` | `Homo como civis legem observat; ergo pax manet.` | `qua → como`、`proinde → ergo`、誤用 `stat → manet` |
| **90** | じゃあ、対応済みだよ！喜んで君を手伝うつもりだ | `allora, factum libenter te adjuvare vo.` | `Allora, factu! Cum gusto te adjuvare vo.` | `-um` 違反 `factum → factu!`、規則外副詞 `Libenter → cum gusto` |

---

# 【添付本体 3】 AUREA_V6_DESIGN_MATRIX.md 抜粋（B案 5大衝突裁定 ＆ Top 7 削減方針）

# Aurea Romana v6.0（B案：古典フレーバー維持 × 純正4格制）採否判定 ＆ Phase 2 矛盾解消マトリクス

本書は、**Aurea Romana v5.2 100×100 レッドチーム監査レポート**の全100修正案に対し、**B案（古典フレーバー維持：柔軟 SOV 基本・純正4格［主格 NOM / 対格 ACC / 属格 GEN / 与格 DAT、奪格・呼格のみ廃止］・古典復元音維持・1語合成過去維持、人工語尾・48形指示詞・スラブ系4モジュール・重複時制・自己矛盾を外科切除）** の設計方針に基づいて **採否判定** と **Phase 2 クラスタ間矛盾の最終裁定** を行った統合設計記録である。

---

## 1. Phase 2 内部矛盾（5大衝突）の最終裁定

10クラスタ並列生成に起因する Phase 2 修正案同士の5つの矛盾を、B案（純正4格制）の憲法に従って以下の通り100%一本化した。

| # | 衝突内容（Phase 2 監査案の分裂） | v6.0 B案 最終裁定 | 採用理由（B案・純正4格制の整合性） |
|---|---|---|---|
| **C1** | **格体系**：クラスタ1（#01/#02）は「2格 NOM/OBL（`ad servitorem`）」 vs クラスタ10（#91–#100）は「無格分析化（`a servitor`, `observat lege`）」 | **純正4格制（NOM / ACC / GEN / DAT）を保持し、奪格・呼格のみ全廃**。空間3前置詞（`in/sub/super`）は静止DAT／方向ACC、他16前置詞は ACC 統一。属格は所有・限定専用（前置固定）。人工語尾 `-or/-ar/-ui/-ai/-uis/-ais`・`puelli` を廃止し古典純正24枠へ刷新。無屈折固有名のみ `de/ad + 原形`。 | SOV 基本語順で主語・直接目的語・所有・間接目的語・空間静止/方向を1語形態で切れ味良く表現する古典ラテン語の美点を保全しつつ、v5.2 の人工語尾と第3変化性丸暗記・枠数矛盾を一掃できる。 |
| **C2** | **任意呼格 `-e` と口蓋化**：クラスタ1（#09）は呼格全廃（`Salve, amicus!`） vs クラスタ6（#51）は口蓋化例に `amice [amitʃe]` を使用 | **任意呼格 `-e` を全廃（全名詞 NOM そのまま）**。さらに B案は**古典復元音維持**のため `c=[k], g=[ɡ]` を保持し口蓋化は導入しない。 | 8枠中1枠のみの呼格を切ることで形容詞一致・音韻・Fusion声調の連鎖コストを根絶。復元音維持により古典の響きを保全。 |
| **C3** | **2人称複数語尾**：クラスタ4（#31）は `-mos / -tis` vs クラスタ6（#59）は `-mos / -tes`（`estes`） | **全動詞・全助動詞で `-mos / -tes` に100%統一**（`somos/estes`, `hamos/hates`, `stamos/states`, `vamos/vates`, `laboramos/laborates`, `audimos/audites`）。 | v5.2 の既存大部分（`erates/ibates/vites`）と完全連続。孤立残存していた古典 `estis`・`-tis`・`-mus` を一掃して暗記コストを最小化。 |
| **C4** | **合成過去 `-vi` vs 複合完了 `-tu ha`**：クラスタ4（#32）は `-tu ha` 一本化・`-vi` 文語格下げ vs クラスタ10（#93–#95）は `bibevi/capivi/optimizavi` を継続使用 | **両者を保持し機能境界を厳密定義**：**合成過去**＝過去の完結事象・物語連鎖（アオリスト：`Veni, vidi, vici.` / `Heri ... bibi.`）、**複合完了 `-tu ha`**＝現在関連完了・結果状態（`Nunc intellectu ho!` / `Iam ianuam clausu ho.`）。 | B案の中核アイデンティティである「1語合成過去の切れ味」を守りつつ、v5.2 の最大の重複曖昧性（#84 `nunc intellexi` 等）を完全に解消。 |
| **C5** | **二重母音 `ae/oe` の扱い**：クラスタ6（#52/#53）は `ae/oe→e` 統合 vs クラスタ6（#60）・クラスタ7（#65）は `queso → quaeso` へ回帰 | **古典復元音維持により `ae=[ae̯], oe=[oe̯]` を保持**。封印違反の談話標識 `queso` は **`quaeso`** へ正規化（`h=[h]`, `ti=[ti]` も保持）。 | B案は古典の明晰な響きと透明 G2P を守る方針。ただし「例外ゼロ」宣言は撤回し、`ph/th/ch → f/t/c` 統合・`qu/gu/x` 有標公認・長子音 `[Cː]` 明文化・Tier 1 パススルーで自己矛盾を根絶。 |

---

## 2. Top 7 削減・統合リストの B案（純正4格制）適用結果

| 優先度 | v5.2 の課題 | v6.0 B案（純正4格制）での処置 | 削減・軽量化インパクト |
|---|---|---|---|
| **1** | 指示詞 3系列48形（`iste/ipse/ille`） | **完全外科切除**：`ipse` を不変化強意専用へ分離、近 `iste` / 遠 `ille` の2系列へ圧縮。名詞前置時は不変化 **`ist / ill`**、単独代名詞のみ性中立4格（第2変化平行16形）。 | **48形 → 前置2形＋単独16形**（約63%削減・新規暗記ゼロ） |
| **2** | 名詞4格＋呼格（40枠）＋人工語尾＋形容詞1/2強制矛盾 | **純正4格24枠化＋奪格/呼格全廃＋形容詞2クラス性数格一致**：人工語尾 `-or/-ar/-ui/-ai/-uis/-ais` と任意呼格 `-e` を全廃。第3変化を男女完全同型化し厳密24枠へ統一。形容詞は名詞24枠をそのまま流用する2クラス（A類第1/2・B類第3男女同型）の**性・数・格一致**へ刷新し、NP/PP境界と無屈折語彙の格標示を確立。 | 名詞 **40枠 → 厳密24枠（人工語尾ゼロ）**、形容詞 **新規語尾ゼロで2クラス完全4格一致** |
| **3** | v5.1 スラブ系4モジュール | **全4モジュール完全廃止**：与格経験者/`licet`（与格は授与・使役専用へ純化）、`-piam` 等3分類（2極へ圧縮）、`Aktionsart` 5接頭辞＆前方分離交替、存在否定属格 `-is`（および部分属格）を全廃。 | 例外構文・特殊格規則 **100%削減** |
| **4** | 動詞・モダリティ過剰分立 | **重複5体系を廃止**：推量 `fi`・過去未来 `Inf+ibam`・人称不定詞・1語 `ihabet`・1時制接続法を全廃。過去未来と推量は条件法 `-ía`、存在は `i + ha/ava/va`、異主語は `que` 節へ一本化。 | コア助動詞 **6種 → 4種**、不規則5幹廃止 |
| **5** | SOV硬直＋右枝TMA3語＋`... ke ne?` | **B案最適化**：**柔軟 SOV は維持**しつつ、TMA 右枝を最大2語へ制限、否定 `non` は動詞群直前固定＆一律否定一致、疑問詞は文頭移動、Yes/No は `?` 基本、伝聞 `... ke ne?` 連結禁止。 | 発話時の末尾過密と位置依存切替を解消 |
| **6** | 別冊 Technica の重複語彙・奪格・開発規約 | **純粋専門語彙集へスリム化**：`unde/proinde/quoad/qua/viz./sc./vulgo` と Disputatio/幾何学8タグ/議会見出し/Git規約を言語仕様から完全除去。Issue ステータスも ACC/`-tu` 正規化。 | 別冊ボリューム **約70%削減**、奪格漏出ゼロ |
| **7** | Fusion 併存 ＆ L1–L4 ゼロ回帰負債 | **完全分離**：Fusion（F01–F04）を別仕様・別 JSON へ分離し、L1–L4 ゼロ回帰制約から Aurea Romana を解放。 | 破壊的簡素化と将来の保守性を確保 |

---

---

# 【添付本体 4】 AUREA_V6_VERB_DERIVATION_LEXICON.md 設計骨格抜粋（§0–§2 ＆ §5）

# Aurea Romana v6.0 基本動詞 × 前置詞・接頭辞 語彙リファレンス

本書は、[AUREA_V6_SPECIFICATION_DRAFT.md](AUREA_V6_SPECIFICATION_DRAFT.md)（純正4格・Lv.1 空間2格対立・最適化2性制・古典復元音）に完全準拠した、**「基本動詞 × 前置詞・接頭辞」による合成動詞・連鎖派生語彙リファレンス**である。  
少数の基本動詞（20語）と前置詞・接頭辞（18種、および2段複合接頭辞）の掛け算により、日常会話・IT・ビジネス・学術の核となる **全462語（単一接頭辞162語＋複合接頭辞300語）** の動詞と、さらに **約2,310語の名詞・形容詞** を丸暗記ゼロで透明に生成・理解できる。

---

## 0. 合成動詞の4大運用ルール（v6.0 準拠）

1. **100% 非分離動詞**：接頭辞は常に動詞と1語で結合し、ドイツ語や旧 v5.1 `Aktionsart` のような前方分離は一切行わない。
2. **活用・不規則形の完全継承**：合成動詞は基本動詞の現在型（`-are / -ēre長 / -ere短 / -ire`）・コア不規則合成過去（13語）・コア不規則過去分詞幹（12語幹）をそのまま引き継ぐ。それ以外は完全規則（`-avi/-evi/-ivi`・`-at-/-et-/-it-`）。
3. **格支配の透明化**：直接対象は原則 **ACC**、相手・間接対象は **DAT**、空間3前置詞（`in/sub/super`）を伴う補語は **静止 DAT ／ 方向 ACC**（Lv.1 則）、その他前置詞は **ACC** とする。
4. **音韻同化**：古典ラテン語・ロマンス諸語で完全定着した子音同化・母音弱化（`in+ponere → imponere`, `ad+capere → accipere`, `ex+facere → efficere`, `cum+ferre → conferre`）をそのまま採り、新造合成では透明直結（`supervidere, intervenire, contradicere`）を優先する。

---

## 1. 接頭辞（前置詞由来 13種 ＋ 動詞専用非分離 5種 ＝ 計18種）

### 1.1 前置詞由来の接頭辞（13種）

| 接頭辞 | 音韻異形 | 対応前置詞 | コア意味（空間・比喩） | 代表例 |
|---|---|---|---|---|
| **`ad-`** | `ac- / af- / ap- / as-` | `ad` | 〜へ、接近、付加、受理 | `advenire, accipere, afferre, apponere` |
| **`in-`** | `im-` (`p/b/m`前) | `in` | 中へ、導入、設定、開始 | `invenire, imponere, incipere, inscribere` |
| **`ex-`** | `e- / ef-` | `ex` | 外へ、出力、抽出、実現 | `exire, emittere, exponere, efficere` |
| **`de-`** | — | `de` | 下へ、離脱、控除、徹底 | `descendere, deducere, describere, deponere` |
| **`per-`** | — | `per` | 貫通、到達、完遂、許可 | `pervenire, perficere, permittere, percipere` |
| **`pro-`** | `prod-` (母音前) | `pro` | 前へ、提示、生産、前進 | `proponere, producere, providere, prodire` |
| **`sub-`** | `sup- / suf-` | `sub` | 下から、従属、提出、仮定 | `submittere, supponere, subscribere, subvenire` |
| **`super-`** | — | `super` | 上から、超過、監視、残存 | `supervidere, superponere, supervenire` |
| **`inter-`** | — | `inter` | 間へ、介入、仲介、中断 | `intervenire, interdicere, interponere` |
| **`con-`** | `com- / co- / col-` | `cum` | 共に、統合、合意、完結 | `convenire, componere, committere, conferre` |
| **`contra-`** | — | `contra` | 反対、対抗、矛盾、違反 | `contradicere, contravenire, contraponere` |
| **`ante-`** | — | `ante` | 前に、優先、先行 | `anteponere, antecedere` |
| **`post-`** | — | `post` | 後に、延期、追記 | `postponere, postscribere` |

### 1.2 動詞専用の非分離接頭辞（5種・国際語幹コア）

| 接頭辞 | 音韻異形 | コア意味 | 代表例 |
|---|---|---|---|
| **`re-`** | `red-` (母音前) | 再び、戻る、反復、修復 | `redire, reducere, referre, reficere, revidere` |
| **`trans-`** | `tra-` | 横断、移行、転送、変換 | `transire, transferre, transmittere, transcribere` |
| **`dis-`** | `di- / dif-` | 分離、拡散、反転、解除 | `discedere, disponere, distribuere, distrahere` |
| **`pre-`** | —（古典 `prae-` 簡略） | 前もって、予測、優先 | `prevenire, previdere, predicare, preferre` |
| **`ob-`** | `oc- / op- / of-` | 対向、直面、提示、阻害 | `opponere, offerre, occurrere, obtinere` |

---

## 2. コア基本動詞 20語（活用・不規則形マスター）

太字は v6.0 コア不規則形（合成過去13語・過去分詞12語幹）。それ以外は 100% 規則活用。

| # | 不定詞 | 活用型 | 現在3単 / 3複 | 合成過去 (1単) | 過去分詞幹 (`-t-`) | 基本意味 |
|---|---|---|---|---|---|---|
| **01** | **`ire`** | 第4 | `it / eunt` | **`ivi`** | `it-` | 行く |
| **02** | **`venire`** | 第4 | `venit / veniunt` | **`veni`** | **`vent-`** | 来る |
| **03** | **`ferre`** | 第3短 | `fert / ferunt` | **`tuli`** | `feret-` (`lat-`*) | 運ぶ・もたらす |
| **04** | **`ducere`** | 第3短 | `ducit / ducunt` | `ducevi` | `ducet-` (`duct-`*) | 導く・引く |
| **05** | **`mittere`** | 第3短 | `mittit / mittunt` | `mittevi` | `mittet-` (`miss-`*) | 送る・放つ |
| **06** | **`ponere`** | 第3短 | `ponit / ponunt` | `ponevi` | **`post-`** | 置く |
| **07** | **`facere`** | 第3短 | `facit / faciunt` | **`feci`** | **`fact-`** | 作る・する |
| **08** | **`capere`** | 第3短 | `capit / capiunt` | `capevi` | `capet-` (`capt-`*) | 掴む・取る |
| **09** | **`stare`** | 第1 | `sta / stan` | **`steti`** | `stat-` | 立つ・ある・留まる |
| **10** | **`videre`** | 第2長 | `videt / vident` | **`vidi`** | **`vis-`** | 見る |
| **11** | **`dicere`** | 第3短 | `dicit / dicunt` | **`dixi`** | **`dict-`** | 言う |
| **12** | **`scribere`** | 第3短 | `scribit / scribunt` | `scribevi` | **`script-`** | 書く |
| **13** | **`dare`** | 第1 | `dat / dant` | **`dedi`** | `dat-` | 与える |
| **14** | **`tenere`** | 第2長 | `tenet / tenent` | `tenevi` | `tenet-` (`tent-`*) | 保つ・握る |
| **15** | **`trahere`** | 第3短 | `trahit / trahunt` | `trahevi` | `trahet-` (`tract-`*) | 引く・抽出する |
| **16** | **`cedere`** | 第3短 | `cedit / cedunt` | `cedevi` | `cedet-` (`cess-`*) | 進む・譲る |
| **17** | **`currere`** | 第3短 | `currit / currunt` | `currevi` | `curret-` (`curs-`*) | 走る・流れる |
| **18** | **`vertere`** | 第3短 | `vertit / vertunt` | `vertevi` | `vertet-` (`vers-`*) | 回す・変える |
| **19** | **`legere`** | 第3短 | `legit / legunt` | `legevi` | **`lect-`** | 読む・選ぶ |
| **20** | **`agere`** | 第3短 | `agit / agunt` | `agevi` | `aget-` (`act-`*) | 動かす・行う |

> ※`*` 印の古典語幹（`lat-, duct-, miss-, capt-, tent-, tract-, cess-, curs-, vers-, act-`）は、派生名詞（`productio, transmissio, perceptio, extractio, conversio, actio`）や形容詞語幹の形成基盤として活用し、動詞の完了・受動分詞自体は v6.0 規則 `-et-` で完全に統一運用できる。

---

（中略：§3 単一接頭辞162語・§4 2段複合接頭辞300語の全462語一覧は別ファイル AUREA_V6_VERB_DERIVATION_LEXICON.md 収録）

## 5. 1語から5語へ広がる自動連鎖派生（名詞・形容詞ファクトリー）

Aurea v6.0 の最適化2性制および形容詞・分詞規則により、上記 **全462語** の合成動詞（単一162語＋複合300語）から **丸暗記ゼロで名詞・形容詞を自動派生**できる。

| 派生カテゴリ | 接尾辞 | クラス・性（v6.0 自動決定） | 例：`proponere`（提案する） | 例：`presupponere`（前提とする） | 例：`reproducere`（再現する） |
|---|---|---|---|---|---|
| **動作・結果名詞** | **`-tio`** | 第3変化・**自動女性** | `propositio`（提案） | `presuppositio`（前提） | `reproductio`（再現） |
| **行為者名詞** | **`-tor`** | 第3変化・**自動男性** | `propositor`（提案者） | `presuppositor`（前提者） | `reproductor`（再現装置/者） |
| **可能形容詞** | **`-bile`** | B類形容詞（男女同型4格） | `proponibile`（提案可能な） | `presupponibile`（前提可能な） | `reproducibile`（再現可能な） |
| **現在分詞（自由）** | **`-nte`** | B類形容詞（男女同型4格） | `proponente`（提案している） | `presupponente`（前提としている） | `reproducente`（再現している） |
| **過去分詞（自由）** | **`-tus / -ta`** | A類形容詞（2性4格） | `propostus / proposta` | `presuppostus / presupposta` | `reproducetus / reproduceta` |

> **計算**：20基本動詞 × 接頭辞18種（単一162語＋2段複合300語＝462合成動詞）× 5派生枠 ＝ **約 2,310語の中核語彙ネットワーク**が、ゼロ例外の規則だけで手に入る。
