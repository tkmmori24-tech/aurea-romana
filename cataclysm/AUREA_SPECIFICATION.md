# Aurea Romana v9.0 GA 統合仕様書（Pan-Romance Dialectica・案A完全刷新版）

> **版数**: `v9.0.0-GA-PanRomanceDialectica`（案A完全刷新・純ASCII 23字・変化内8/8単射・表現力補強8項目・形式EBNF・汎ロマンス9言語対照・Claude-Dialectica統合 正式版）  
> **位置づけ**: 本書は、v7.0/v8.0 の案A24枠・固有名4格ハイブリッド屈折・純ASCII 23字・学術実証基盤（Ongenae 2026 反使役3方略・Mateu 2026 行為者与格禁止・Kodner 2022 Tolerance Principle 誠実監査・Pellegrini 2026 派生エントロピー分離監査・Storme 情報理論的シンクレティズム・Farina 2026 PREMOVE 他動詞化・Danckaert & Schaden 2026 冠詞ゼロ完了3項対立・Bernstein/Dufour 指示詞人称領域・`etsi` ルーマニア型2法譲歩・Spevak/Laurs 2026 領域完全性＆750語可読性・Uban 2026 ロマンス安定語・GF/Backoff 汎用形態素解析器）を継承した上で、v9.0 **Plan A 完全刷新**（`-is/-es → -e` 主格正規化、`da → ab`・`secundum → conforme`・2単命令 `sta → mane`、前置2語属格固定、母音末 `-i/-e/-u` 固有名 DOOM3 屈折）、**表現力補強8項目**、および **形式文法 EBNF** を統合した **Aurea Romana v9.0 GA** の正本（Single Source of Truth）である。  
> **関連文書**:
> - 形式文法仕様（EBNF）: [aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf)
> - 全110文ベンチマーク正本（既存90文＋v8.0実証20文）: [AUREA_V6_BENCHMARK_90.md](AUREA_V6_BENCHMARK_90.md)
> - 462動詞・統一2語幹・PREMOVE 派生辞典: [AUREA_V6_VERB_DERIVATION_LEXICON.md](AUREA_V6_VERB_DERIVATION_LEXICON.md)
> - 専門レジスター別冊 (*Aurea Technica*): [AUREA_TECHNICA_APPENDIX.md](AUREA_TECHNICA_APPENDIX.md)
> - 双方向スマート・パラダイム ＆ 汎用形態素解析器: [aurea_morph_analyzer.py](aurea_morph_analyzer.py)
> - v8.0/v9.0 実証・数理監査ゲート: [verify_v8_empirical.py](verify_v8_empirical.py)
> - ドラフト→GA 監査パッチ対応表（歴史アーカイブ）: [archive/AUREA_V6_SPECIFICATION_DRAFT.md](archive/AUREA_V6_SPECIFICATION_DRAFT.md)

---

## 0. 設計憲章（Identity & Design Guardrails）

### 0.1 保全する5大古典コア（v7.0 ゼロ衝突刷新・v8.0 GA 継承）
1. **冠詞ゼロ**（義務冠詞なし。特定時のみ不変化前置 `ill / ist / un`、単数限定縮約 `illun / istun`）
2. **ゼロ主語**（動詞人称語尾で主語を明示。主格代名詞は対比・焦点・曖昧回避専用）
3. **柔軟 SOV 基本語順 ＆ 決定論的 LR(1) 語順・格解決**（中央骨格 `S (DAT) O [V (Aux)]` ＋ 関係節は原則先行詞直後、単一名詞節のみ右外置許可）
4. **純正4格（NOM / ACC / GEN / DAT）案A変化内8/8単射厳密24枠 ＆ 2性制**（奪格・呼格・中性全廃。空間・時間3前置詞 `in / sub / super` は静止/時点 `DAT`／方向 `ACC`、他18前置詞は 100% `ACC` 統一＝前置詞厳密21語閉集合）
5. **純ASCII 23字の Aurea Standard 正書法 ＆ Ramist 古典復元音 G2P**（鋭アクセント `´` 廃止・マクロン廃止、`c=[k], g=[ɡ], h=[h], v=[v], j=[j], ae=[ae̯], ei=[ei̯], ti=[ti]`、ハイブリッド滑音、イタリア語方式 penultimo 強勢＋辞書古典強勢＆条件法 `-ia` 形態強勢）

### 0.2 採否憲章（3大不変則）
1. **機能重複ゼロ**：同一の文法・語用機能を2系統で並立させない（廃止：`fi`, `ibam`, `ihabet`, 人称不定詞, 接続法, `ke`, `ne?`, `per que` 節, 軽動詞 `capere`, 存在否定属格, 部分属格, 呼格, 有生対格 `pe` / `ad`, `meo/tuo/suo` 不変化所有詞・`ille-tuo`, 節内否定一致, `Vamos` 枠構造, 人工語尾 `-ai/-ui/-or/-ar/-ais/-uis`）。
2. **固有語幹の保全 × 一般外来普通名詞・固有名の4格屈折**：B類形容詞 `-ale / -bile` や第3名詞 `-tor`（`computator, administrator`）を改変せず、一般外来普通名詞は100% 4格屈折へ同化し、衝突最小5語のみ回避辞書で処理する。固有名・頭字語（および `-i / -e / -u` 母音末固有名）は原綴のパススルー文字（`k / w / y`）を語幹に保持しつつ、ラテン語＋ルーマニア語 DOOM3 規範ハイブリッドで4格屈折する。
3. **非破壊ルート分離**：`AUREA` ルートを v9.0 GA へ正式昇格させつつ、Collapse Route (`L1–L4`) と `FUSION` ルートは既存動作を100%非破壊維持する。

---

## 1. 名詞・純正4格（厳密24枠）・2性制・LR(1) 格解決

### 1.1 純正4格 24枠（案A：東西ロマンス＋古ラテン語・完全対称型・変化内8/8単射）

3変化 × 4格 × 単複＝**厳密24枠**。案Aでは **各変化・各形容詞クラス内の8枠すべてが完全単射（8/8 変化内衝突 0件）** を達成する（一方、変化横断のメタシンクレティズムおよび語彙・品詞横断の明示的共有形は §1.3(B) に明記する）。第3変化は男女完全同型とし、旧中性主格 `-um`・中性複数 `-a`・人工語尾をすべて撤廃する。

| 格 | 第1女性 (`puell-`) 単 / 複 | 第2男性 (`serv-` / `libr-`) 単 / 複 | 第3子音・男女共通 (`reg-`) 単 / 複 | 主な機能 |
|---|---|---|---|---|
| **主格 (NOM)** | `puella` / `puellae` | `servus` (`liber`) / `servi` (`libri`) | `rex` / **`regi`** | 主語・呼びかけ（呼格全廃・東ロマンス複数主格） |
| **対格 (ACC)** | `puellam` / `puellas` | `servum` (`librum`) / `servos` (`libros`) | `regem` / `reges` | 直接目的語・一般前置詞18語の補語・空間3前置詞の方向（西ロマンス複数 `-s`） |
| **属格 (GEN)** | **`puellis`** / `puellarum` | **`servis`** (`libris`) / `servorum` (`librorum`) | `regis` / `regum` | 所有・所属・限定専用（単数全変化 `-is` 統一） |
| **与格 (DAT)** | **`puellei`** / **`puellibus`** | `servo` (`libro`) / **`servibus`** (`libribus`) | **`regei`** / `regibus` | 間接目的語・他動詞使役/放任・空間/時間3前置詞の静止（第1/3単 `-ei`・複全 `-ibus`） |

- **構造的対称性**：単数対格＝全 `-Vm`、単数属格＝全 **`-is`**、複数主格＝全母音（`-ae / -i / -i`）、複数対格＝全 **`-s`**（`-as / -os / -es`）、複数属格＝全 `-um`、複数与格＝全 **`-ibus`**、第1/第3単数与格＝**`-ei`**（古ラテン語 *REGEI*・第5変化 *DIEI*；なおルーマニア語 *fetei* は歴史的には後置定冠詞 `fată + -ei` の融合によって生じた語形であり、裸名詞の語源ではなく表層形態の類型論的並行例として参照する）。
- **第2男性 `-er` 許容閉集合（4語＋同型語）**：`puer:puer-`, `liber:libr-`（見出し語を `liber` に統一）, `magister:magistr-`, `ager:agr-`。
- **旧第4変化の編入**：`domus, manus, fructus, spiritus, aeroportus, mercatus, supermercatus, status, processus, fluxus, usus, casus, sensus` はすべて **第2男性単一語幹** へ編入する（例：`in domo`, `manum`, `in aeroportum`）。
- **旧第3中性 `-us` の単一語幹閉集合**：`tempus, corpus, opus, frigus` はすべて **第2男性単一語幹** に統一する（`tempus/tempum/tempis/tempo`, `corpus/corpum/corpis/corpo`, `opus/opum/opis/opo`, `frigus/frigum/frigis/frigo`）。
- **第3変化 `-is` 主格 ＆ 旧第5変化 `-es` 主格の `-e` 正規化（v9.0 案A完全刷新）**：単数主格 `-is`（GEN.SG `-is` との同形衝突源）および旧第5変化 `-es`（ACC.PL `-es` との同形衝突源）をすべて **`-e`** へ正規化し、第3単幹（`-e / -em / -is / -ei`, 複 `-i / -es / -um / -ibus`）へ統一する：`civis→cive, panis→pane, canis→cane, hostis→hoste, dies→die, res→re, species→specie, facies→facie, interfacies→interfacie, series→serie, fides→fide`（※曜日固定慣用句 `dies lunae .. dies solis` のみ古典暦名として例外保存し、規則分解形は `lunis die .. solis die` とする）。
- **語幹末 `-i-`（`-ia / -ius`）の案A格接続規則（語幹保存原則）**：第1変化 `-ia`（`filia, memoria, fotografia, metrovia`）および第2変化 `-ius`（`filius, folius, susius`）は、格語尾接続時に語幹末 `-i-` を脱落させずそのまま保持する（`-i + -is → -iis [i.is]`、`-i + -ei → -iei [jei̯]`［ルーマニア語 *memoriei / fotografiei* の表層並行型］、`-i + -i → -ii [i.i]`、`-i + -ibus → -iibus`）。例：`memoriei, fotografiis / fotografiei, metroviis / metroviei, filii / filiis, folii`。これにより `via`（道）vs `vis`（力）や `filia`（娘）vs `filus`（糸/ファイル）の語根衝突を根絶する（なお `filia` と `filius` のペア自体は `GEN.SG = filiis` / `DAT.PL = filiibus` を共有する、§1.3(B) 参照）。
- **呼格全廃**：呼びかけは主格そのまま（強調時のみ `O + NOM`）。例：`Amicus, aquam bibis.`, `Amicae, iPhone-em videte!`。

### 1.2 最適化2性制（4段階決定論優先順）

形容詞一致・代名詞参照の性は、以下の **4段階優先順** で例外ゼロ決定する：
1. **既知自然性優先**：人・高等生物の既知の自然な性（`mater, filia, soror, regina`＝女、`pater, filius, frater, rex, nauta`＝男）。人間通性語（`-ista`, `-tor`：`programmatista, administrator`）は指示対象の性別が既知なら自然性（`bona programmatista`, `bona administrator`）、不明・総称時は無標男性（`bonus programmatista`、`*-trix` 不使用）。
2. **4格屈折固有名・頭字語・命題主語＝無標男性**（`-a` 末一般固有名は既知の自然性または第1変化屈折に準ずる）：`magnus Tokyo`, `novus iPhone`, `AI-em`, `Bonus est que tu hic es.`（旧中性 `-um` 主格は絶対禁止）。
3. **形態による自動女性**：第1変化 **`-a`** 末すべて（外来名詞 `sistema, pizza, sauna` 含む）および第3変化の生産的抽象接尾辞 **`-tas / -tudo / -io`**（`-ionis` 全般：`-tio / -sio / -gio` すべて包含）は **100% 女性**。
4. **無標デフォルト＝男性**：上記以外の第2変化（`-us` 同化外来普通名詞 `cafeus, hotelus, busus, ramenus, susius, serverus, bugus` を含む）およびその他第3変化（`rex, miles, virus, urbs, pax, lex, nox`）は **100% 男性**。

### 1.3 固有名4格ハイブリッド屈折 ＆ 変化内8/8単射 LR(1) 決定論

v6.0 GA の「無屈折パススルー×ゼロ主語×3単」の曖昧性および旧24枠3箇所の変化内同形衝突（`-ae / -i / -es`）を、案A（v7.0〜v9.0）では以下の2柱で解決する（ただし「全語彙衝突ゼロ」といった過剰主張は排し、語彙・品詞横断の共有形を明示的に管理する）：

#### (A) 固有名・頭字語の4格屈折（ラテン語＋ルーマニア語 DOOM3 規範ハイブリッド）
原綴のパススルー文字（`k / w / y`）は語幹部にそのまま保持し、格語尾のみを付加する：
- **`-a` 末一般固有名**（第1変化直接）：`Tanaka / Tanakam / Tanakis / Tanakei`
- **子音末一般固有名**（第3変化直接）：`Python / Pythonem / Pythonis / Pythonei`
- **`-o` 末一般固有名**（古典第3 `-on-` 幹：`Plato/Platonem` 型）：`Tokyo / Tokyonem / Tokyonis / Tokyonei`、`Sato / Satonem / Satonis / Satonei`
- **頭字語・大文字混在・記号付き・`-i / -e / -u` 母音末固有名**（ルーマニア語 DOOM3 規範ハイフン第3接尾、表現力補強(6)）：
  - 頭字語・混在綴り・記号付き：`AI / AI-em / AI-is / AI-ei`、`iPhone / iPhone-em / iPhone-is / iPhone-ei`、`PDF / PDF-em`、`Wi-Fi / Wi-Fi-em`、`JSON / JSON-em`、`CSV / CSV-em`
  - `-i / -e / -u` 母音末固有名：`Suzuki / Suzuki-em / Suzuki-is / Suzuki-ei`、`Claude / Claude-em / Claude-is / Claude-ei`、`Kobe / Kobe-em / Kobe-is / Kobe-ei`、`Kyushu / Kyushu-em / Kyushu-is / Kyushu-ei`

#### (B) 真の 1 トークン先読み LR(1) 決定論 ＆ 語彙横断共有の明示管理
1. **変化内8/8完全単射**：第1 (`-a/-am/-is/-ei/-ae/-as/-arum/-ibus`)・第2 (`-us/-um/-is/-o/-i/-os/-orum/-ibus`)・第3 (`-e/-∅/-em/-is/-ei/-i/-es/-um/-ibus`) のいずれも **同一変化内での格衝突が 0 件**。
2. **明示的な語彙・品詞横断共有リスト（Cross-Lemma / Cross-POS Shared Forms）**：
   - 異変化同根共有：`filia` (1F) / `filius` (2M) → `filiis` (`GEN.SG`), `filiibus` (`DAT.PL`)（文脈・性別一致・名詞句位置で解決）。
   - 複数代名詞の格共有：`nos` (`NOM.PL == ACC.PL`), `vos` (`NOM.PL == ACC.PL`)（SOV の `S < O` 位置と一致で解決）。
   - 品詞横断共有：`mei / tui / sui / nostri / vostri`（人称・再帰代名詞 `GEN` vs 所有形容詞 A類男性 `NOM.PL`、主要部名詞の有無・構文位置で解決）。
   - 変化類横断メタシンクレティズム：`GEN.SG = -is`（全変化共通）、`DAT.PL = -ibus`（全変化共通）、`DAT.SG = -ei`（第1/第3共通）、`NOM.PL = -i`（第2/第3共通）。
3. **`GEN.SG (-is)` の配置と修飾境界（v9.0 前置2語属格固定）**：案Aで単数属格が全変化 `-is` となったため、**裸 `GEN.SG (-is)` 1語は前置無標**（またはPP内部修飾：`In silvis domo`, `Medicus aegrotis antebracium examinat.`）とし、**形容詞修飾付き2語属格（`Adj.GEN + N.GEN`）は主名詞の直前へ前置固定**する（例：`Bonis regis filius ...`）。後置修飾を用いる場合は必ず **`de + NP_ACC`**（例：`filius de bonum regem`, `hotelum de Tokyonem`）を用いる。
4. **検証例（すべて1トークン先読みで100%一意）**：
   - `Rex puellei librum dedit.` → `puellei = DAT.SG`（`Puellae librum legunt.` の `NOM.PL` と語形分離）
   - `In silvis domo dormit.` → `silvis = GEN.SG`, `domo = DAT.SG`（`In silvei puella ambulat.` の `silvei = DAT.SG` と語形分離）
   - `Dominis servi domum viderunt.` → `Dominis = GEN.SG`, `servi = NOM.PL`（`servus` 属格は `servis` のため語形分離）
   - `Regi forti milites legales viderunt.` → `Regi forti = NOM.PL`, `milites legales = ACC.PL`（`NOM.PL=-i` vs `ACC.PL=-es` で完全分離）
   - `Tanaka Satonem vidit.` / `Suzuki Claude-em vidit.`（固有名の主格・対格を語形で完全弁別）

### 1.4 案A 24枠の情報理論的・類型論的裏付け（v8.0/v9.0 実証ゲート）
1. **通信効率 vs パラダイム規模（Storme 伝達バイアスモデル）**：同一変化内の格衝突を **0/8（0.0%）** に排除しつつ、変化類を横断するメタシンクレティズム（単数属格全 `-is`・複数与格全 `-ibus`・第1/3単数与格 `-ei`・第2/3複数主格 `-i`、LRFG 2026）および §1.3(B) の限定された語彙・品詞横断共有を明示管理することで、記憶コスト最小化と1トークン先読み解読精度を両立する。
2. **1接辞：1機能による格保存の頑健性（Ainsworth 2019, H004）**：イタリック語派・フィン語派比較の実証通り、機能対接辞が1対1（minimally-entropic）であるほど格体系は崩壊しにくい。旧第4変化→第2変化吸引も歴史的帰結と完全整合する。
3. **行為者与格（*dativus auctoris*）の明示禁止（Mateu 2026, Glossa 11(1)）**：与格は `[+human]` の受取手・受益者・事態保持者および空間/時間静止（`in/sub/super + DAT`）専用とし、動形容詞 `-ndus` や受動の文法的行為者は例外なく **`per + ACC`** に一本化する（例：`Liber per me legendus est.`）。

---

## 2. 形容詞・副詞・比較・数詞・量化子・暦法

### 2.1 形容詞 2クラス制（案A名詞24枠の100%流用）

| 格 | A類・男性 (`bonus`) 単 / 複 | A類・女性 (`bona`) 単 / 複 | B類・男女共通 (`forte / legale / felice / vetere`) 単 / 複 |
|---|---|---|---|
| **主格 (NOM)** | `bonus` / `boni` | `bona` / `bonae` | `forte` / **`forti`** |
| **対格 (ACC)** | `bonum` / `bonos` | `bonam` / `bonas` | `fortem` / `fortes` |
| **属格 (GEN)** | **`bonis`** / `bonorum` | **`bonis`** / `bonarum` | `fortis` / `fortum` |
| **与格 (DAT)** | `bono` / **`bonibus`** | **`bonei`** / **`bonibus`** | **`fortei`** / `fortibus` |

- 全B類形容詞の単数主格は **`-e`** に完全正規化する（`felix → felice`, `vetus → vetere`, `celer → celere`, `omnis → omne`、複数主格 `omni / forti`）。
- 語順：分類・客観属性は無標 `N + Adj`（`norma tecnica`, `cafeum frigidum`）、評価・量化は前置 `Adj + N` 許容（`bonum cafeum`）、サンドイッチ構文 `[評価Adj] + N + [分類Adj]`（`bonum cafeum frigidum`）。
- 固有名に形容詞が付く場合も、固有名本体・形容詞双方が無標男性4格を一致標示する（NOM `magnus Tokyo`, `novus iPhone` ／ ACC `magnum Tokyonem`, `novum iPhone-em`）。

### 2.2 副詞・比較・数詞・量化子・暦法
- **生産的副詞派生**：A類 `-a + mente`（`veramente, quietamente, mutuamente, claramente, raramente`）、B類 `-e + mente`（`fortemente, celeremente, felicemente`）。不規則派生は **`bene / male`** の2語のみ。時空・頻度・程度・態度の閉集合基本副詞は辞書登録語として別途公認する（`nunc, heri, cras, hodie, jam, statim, modo, tunc, semper, saepe, numquam, adhuc, hic, illic, ubi, ubique, etiam, valde, nimis, paulo, paene, solum, forsan, probabiliter`）。
- **比較・最上級**：補充形（`melius / peius / maior / minor`）を一切用いず、形容詞・副詞とも一律 **`plus / minus / tam + 原級 + quam`**、最上級 **`ill + plus / minus + Adj`**、絶対最上級 **`valde + Adj/Adv`** とする。
- **数詞（100% 不変化）**：`zero, un, du, tres, quattuor, quinque, sex, septem, octo, novem, decem, viginti, triginta, quadraginta, quinquaginta, sexaginta, septuaginta, octoginta, nonaginta, centum, mille`。11–99 の合成基数詞はハイフン連結による完全10進透明合成とする（`11–19 = decem-un .. decem-novem`、`21–99 = [十の位]-[一の位]`、例：`decem-quattuor`［14］、`viginti-un`［21］）。序数詞はA類形容詞（`primus, secundus, tertius, quartus, quintus, sextus, septimus, octavus, nonus, decimus`）。
- **暦法・時刻**：月名12語（`januarius, februarius, martius, aprilis, maius, junius, julius, augustus, september, october, november, december`）、曜日7語（古典由来の**慣用固定暦名・不変化複合表現**：`dies lunae, dies martis, dies mercurii, dies jovis, dies veneris, dies saturni, dies solis`。※案A完全規則屈折で分解表現する場合は `lunis die, martis die, mercuriis die, jovis die, veneris die, saturnis die, solis die`）、時刻 `ad horam [H] et [M] minutas`、日付 `in YYYY-MM-DD`（ISO 8601）。
- **量化子（7語）**：`omne`（B類4格）、`nullus`（A類4格）、`totus`（A類4格）、`paucus`（A類4格：`Paucum salem et panem habeo.`）、`alique`（不変化前置）、`ambo`（不変化前置）、`cata + N`。
- **評価・抽象接辞**：`-in-`（縮小、`-in`末のみ `-ell-`）、`-on-`（増大）、`-astr-`（軽蔑）；抽象名詞 `-entia`, `-io`（統一S幹接続）, `-itas`（形容詞幹限定）。

---

## 3. 代名詞・所有限定詞・独立複合代名詞・指示詞・関係詞・疑問詞

### 3.1 人称・再帰代名詞 ＆ 所有詞（A類形容詞屈折統一）＆ 数詞複合代名詞

| 人称・数 | 主格 (NOM) | 対格 (ACC) | 属格 (GEN) | 与格 (DAT) | 所有限定詞・単独所有詞（A類形容詞24枠） |
|---|---|---|---|---|---|
| **1単** | `ego` | `me` | `mei` | `mihi` | `meus / mea` |
| **2単** | `tu` | `te` | `tui` | `tibi` | `tuus / tua` |
| **3単 (性中立)** | `el` | `elum` | `elius` | `elo` | `suus / sua`（再帰）/ **`elius`**（非再帰・不変化） |
| **1複** | `nos` | `nos` | `nostri` | `nobis` | `noster / nostra` |
| **2複** | `vos` | `vos` | `vostri` | `vobis` | `voster / vostra` |
| **3複 (性中立)** | `eli` | `elos` | `elorum` | `elis` | `suus / sua`（再帰）/ **`lor`**（非再帰・不変化） |
| **3再帰** | — | `se` | `sui` | `sibi` | `suus / sua` |

- **命題代名詞 `hoc`**：完全不変化・命題/事態専用。
- **所有詞の A 類屈折統一（旧 `meo / tuo / suo` ＆ `ille-tuo` 廃止）**：単独用法でもそのまま `tuus / tuum / tua` で格標示する。3人称非再帰のみ古典 `eius/eorum`・伊 `loro` と同じ不変化属格 **`elius` / `lor`** を維持。
  - 例：`Meus novus computator plus rapidus quam tuus est.`
  - 例：`Tuam epistulam accepevi.`, `Meum nominem inscribevi.`
- **数詞独立複合代名詞（`illunum / istunum`）**：数詞の単独名詞化（「あの1つ／この1つ」）はハイフンなしの単数4格（第2男性型 `illunus / illunum / illunis / illuno`、`istunus / istunum / istunis / istuno`）とする。
  - 例：`Omni serveri laborant, salvo illunum.`

### 3.2 指示詞（人称領域定義）・場所副詞・不定代名詞・関係詞・疑問詞
- **指示詞（人称・談話領域による2項対立＋単数限定2形＋単独16形＋強意 `ipse` 完全分離）**：
  - Bernstein, Ordóñez & Roca (2025) および Dufour (2026, *JoLL* 25(2)) の概念タイプ実証に基づき、Aurea の指示詞は単なる物理距離ではなく **発話参加者領域（`ist`＝話し手・聞き手の直接領域）** vs **非参加者・照応領域（`ill`＝遠称・既出照応）** で組織し、定冠詞への文法化を禁止する。
  - 名詞前置限定詞（不変化）：**`ist`**（近・参加者領域）／**`ill`**（遠・非参加者領域）、および単数名詞限定の縮約形 **`istun`**（この1つの）／**`illun`**（その・あの1つの）。
  - 例：`illun liber`, `istun serverum`（`ill un` / `ist un` の2語並びは不使用）。
  - 単独代名詞（性中立4格）：近 `iste / istum / istius / isto`（複 `isti / istos / istorum / istis`）、遠 `ille / illum / illius / illo`（複 `illi / illos / illorum / illis`）。
  - 強意専用：**`ipse`**（不変化。`ILLE`＝直示 vs `IPSE`＝強意の非同型性に基づき、冠詞・限定詞としての使用は禁止。例：`Ist liber bonus est, sed ille ipse plus bonus est.`）。
- **場所副詞（3語）**：`hic`（ここ）／`illic`（そこ・あそこ）／`ubi`（どこ）。
- **不定代名詞**：存在（人）`aliqui / aliquem / alicuius / alicui`（物 `aliquid`）、任意（人）`quilibet / quemlibet / cuiuslibet / cuilibet`（物 `quidlibet`）。
- **関係詞 ＆ 疑問詞（純正4格、表現力補強(4)・(7)）**：
  - 関係詞・疑問代名詞（性・有生性中立）：`qui` (NOM) / `quem` (ACC) / `cuius` (GEN) / `cui` (DAT)。**有生先行詞だけでなく無生先行詞も明示的にカバーする**（例：`vocem, quem audivi`、`librum, quem legevi`、`sistema, quem optimizavi`）。
  - 空間静止3前置詞随伴：**`in / sub / super + cui`**（または `ubi`）；一般前置詞随伴：**`Prep + quem`**。
  - 疑問詞表：`qui`（誰）, `quid`（何）, `ubi`（どこ）, `quando`（いつ）, `como`（どうやって）, `cur`（なぜ）, `quante`（いくつ/いくら）, `quale`（どの・いかなる）。直接疑問文では **文頭移動（WH-fronting）** で統一し、**`quale` は B類形容詞4格（`quale / qualem / qualis / qualei`、複 `quali / quales / qualum / qualibus`）** を取る。
  - **間接疑問文（表現力補強(7)）**：`scio / rogo / video + ubi / quid / qui / quando / como / cur / quante / quale ...` により直接語順（直説法または条件法）で埋め込む（例：`Scio ubi habitat.`, `Scio quid fecit.`, `Scio qualem solutionem proponis.`）。

---

## 4. 動詞・統一2語幹・時制・法・態・モダリティ

### 4.1 コア助動詞体系（`h-` 100%保持・純ASCII・`-mos / -tes` 統一）

| 助動詞 | 現在 | 未完了過去 | 過去完結 / 過完 / 未来 | 条件法 | 役割 |
|---|---|---|---|---|---|
| **`ha`** | `ho / has / ha / hamos / hates / han` | `havo / havas / hava / havamos / havates / havan` | — | `havia / havias / haviat / haviamos / haviates / haviant` | 現在関連完了 `-u ha`・過完 `-u hava`・過去条件法 `-u haviat`・存在 `i ha` |
| **`sta`** | `sto / stas / sta / stamos / states / stan` | `stavo / stavas / stava / stavamos / stavates / stavan` | — | `staria / starias / stariat / stariamos / stariates / stariant` | 進行 `-ndo sta`・場所・一時状態・結果状態受動 `-us/-a sta` |
| **`va`** | `vo / vas / va / vamos / vates / van` | — | — | — | 近接・一般未来統一 `Inf + va`・文頭勧誘小辞 **`Vamos, [通常SOV 1複]!`** |
| **`esse`** | `so / es / est / somos / estes / son` | `eram / eras / erat / eramos / erates / eran` | 過去完結 **`fui / fuis / fuit / fuimos / fuites / fuerunt`**<br>過完 `fueram .. fueran`<br>未来 `ero / eris / erit / erimos / erites / erunt` | 現在 `seria / serias / seriat / seriamos / seriates / seriant`<br>過去 `fueria .. fueriant` | 本質コピュラ・**動作受動全8枠厳密2語** |

### 4.2 一般動詞活用（純ASCII・現在不規則4語明文化・デポネント能動化）

| 活用 | 現在 (1単 / 2単 / 3単 / 1複 / 2複 / 3複) | 未完了過去 | 規則合成過去 | 条件法（純ASCII・3単 `-t` 保持） | 命令 |
|---|---|---|---|---|---|
| **第1 (`-are`)** | `-o / -as / -at / -amos / -ates / -ant` | `-abam .. -abant` | `-avi / -avis / -avit / -avimos / -avites / -averunt` | `-aria / -arias / -ariat / -ariamos / -ariates / -ariant` | `-a / -ate` |
| **第2長 (`-ere`)** | `-o(eo) / -es / -et / -emos / -etes / -ent` | `-ebam .. -ebant` | `-evi / -evis / -evit / -evimos / -evites / -everunt` | `-eria / -erias / -eriat / -eriamos / -eriates / -eriant` | `-e / -ete` |
| **第3短 (`-ere`)** | `-o(io) / -is / -it / -emos / -etes / -unt` | `-ebam .. -ebant` | `-evi / -evis / -evit / -evimos / -evites / -everunt` | `-eria / -erias / -eriat / -eriamos / -eriates / -eriant` | `-e / -ete` |
| **第4 (`-ire`)** | `-o(io) / -is / -it / -imos / -ites / -iunt` | `-ibam .. -ibant` | `-ivi / -ivis / -ivit / -ivimos / -ivites / -iverunt` | `-iria / -irias / -iriat / -iriamos / -iriates / -iriant` | `-i / -ite` |

- **現在不規則4語**：`esse`（上表）、`stare`（`sto / stas / sta / stamos / states / stan`、複合動詞は規則 `-at/-ant`）、`ire`（`eo / is / it / imos / ites / eunt`）、`ferre`（`fero / fers / fert / feremos / feretes / ferunt`）。
- **命令形の完全規則化 ＆ `stare` 2単命令の `mane` 刷新**：古典不規則単数命令（`dic / duc / fac / fer`）を全廃し、全動詞で規則命令語尾 `-a / -e / -i`（2複 `-ate / -ete / -ite`）に統一する（例：`dice / redice, duce, face, fere`）。ただし `stare` の2人称単数命令は3人称単数現在 `sta` との同形衝突を根絶するため **`mane`**（2複 `manete`、`manere` 命令形と統一）へ置換する。
- **法助動詞・見出し語統一**：`volere`（`volo / voles / volet / volemos / voletes / volent`、`velle` 廃止）、`potere`（`poto / potes / potet / potemos / potetes / potent`）、`debere`。意志は常に `volo`、近接未来は `Inf + vo` で完全分離する。
- **古典デポネントの規則能動化**：`loqui → loquere`（`loquo / loquis / loquit / loquevi`）、`oblivisci → oblivire`（`oblivio / oblivis / oblivit / oblivivi`）、`sequi → sequere`、`uti → utere`。

### 4.3 不規則合成過去（変化内衝突なし厳密10語閉集合）

マクロン廃止下での現在＝過去完全同形崩壊を防ぐため、不規則合成過去は **現在語幹と完全分離した厳密10語閉集合** に限定する：
> **`esse:fui`, `dare:dedi`, `videre:vidi`, `vincere:vici`, `facere:feci`, `dicere:dixi`, `habere:habui`, `stare:steti`, `ferre:tuli`, `volere:volui`**

- 活用語尾は `-i / -is / -it / -imos / -ites / -erunt`（全10語で現在語幹と異なり同形衝突ゼロ）。
- **`venire → venivi`**、**`bibere → bibevi`**、**`ire → ivi`** は完全規則合成過去とする（#31 は規則 `Venivi, vidi, vici.`、古典引用慣用句として `Veni, vidi, vici.` を別注記）。

### 4.4 統一2語幹（P幹＋統一S幹）＆ 30不規則S幹閉集合

全動詞は **現在幹（P幹）** と **統一分詞/派生幹（S幹）** の最大2語幹のみで記述する（旧ドラフトの人工 `-et-` 分詞幹による3語幹分裂を撤廃）。
- **規則S幹**：第1 `-at-`、第2/3 `-et-`、第4 `-it-`。
- **厳密30不規則S幹閉集合**：
  - コア17語：`facere:fact- (-fect-)`, `dicere:dict-`, `scribere:script-`, `videre:vis-`, `venire:vent-`, `legere:lect-`, `ponere:posit-`, `ferre:lat-`, `ducere:duct-`, `mittere:miss-`, `capere:capt- (-cept-)`, `tenere:tent-`, `trahere:tract-`, `cedere:cess-`, `currere:curs-`, `vertere:vers-`, `agere:act-`
  - 拡張13語：`habere:habit-`, `vincere:vict-`, `aperire:apert-`, `claudere:claus- (-clus-)`, `morire:mort-`, `nascere:nat-`, `tendere:tens-`, `premere:press-`, `fluere:flux-`, `struere:struct-`, `movere:mot-`, `solvere:solut-`, `rumpere:rupt-`
  - ※旧幽霊語幹 `est-` は廃止（`esse` 完了分詞は `statu` に一本化）。
  - ※**PREMOVE 準拠の自動詞 `-bile` ガード（v8.0 精緻化）**：純粋自動詞5コア（`ire, venire, stare, currere, fluere`）は原則 `-bile` を `—` でガードし WFL 型架空中間形（古典では17%）を 0% に排除する。ただし Farina et al. (2026) *PREMOVE* の実証通り、前接辞によって他動詞化が確立した **厳密8ベース**（`adire, inire, subire, transire, invenire, contravenire, praevenire, percurrere` およびその2段合成）のみ統一S幹＋`-ibile`（`inventibile, transitibile, percursibile` 等）を解禁する（語彙化例外：`videre → visibile`、単体 `stare → stabile`）。
  - ※**数理監査ゲート（v8.0/v9.0 誠実粒度監査）**：
    - **Kodner (2022) Tolerance Principle ($\theta_N = N / \ln N$)**：基本語根テーブル単体（20コア／30拡張）では、不規則S幹（$17/20 > \theta_{20} \approx 6.68$、$23/30 > \theta_{30} \approx 8.82$）は閾値を超える**暗記閉集合（memorized closed set）**であり、不規則過去10語も語根表内では $6/30 < \theta_{30} \approx 8.82$ だが全体10語は語根単体では閾値を超える（全非接頭辞ベース動詞では不規則過去 $N \ge 36$、不規則S幹 $N \ge 151$ で損益分岐）。一方、**開集合の規則一般動詞（不規則例外 0語）** および **接頭辞合成の音韻同化則（例外数 $\ll \theta_{462} \approx 75.3 < \theta_{1690}$）** は Tolerance Principle を余裕で通過する。
    - **Pellegrini et al. (2026) 派生条件付きエントロピー（P幹 vs PREMOVE S幹分離）**：行為者 `-or` と動作 `-io` は統一S幹から決定的（$H(\text{-or} \mid \text{S-stem}) = 0.000\text{ bits}$、$H(\text{-io} \mid \text{S-stem}) = 0.000\text{ bits}$）。可能形容詞 `-bile` は、**一般他動詞（P幹＋活用型規則：$H(\text{-bile} \mid \text{P-stem, conj\_rule}) = 0.000\text{ bits}$、語彙化例外 `videre→visibile, stare→stabile`）** と **PREMOVE 他動化8ベース（統一S幹＋`-ibile`：$H(\text{-bile} \mid \text{S-stem, PREMOVE}) = 0.000\text{ bits}$）** に系統分離して `verify_v8_empirical.py` で常時機械検証する。
- **分詞の2分法 ＆ 冠詞ゼロ×`-u ha` 3項対立（Danckaert & Schaden 2026 応答）**：
  - 用法固定（能動完了 `-u ha / hava / haviat`・リアクション `Factu!`・進行/付帯 `-ndo`）は **不変化**。
  - 用法自由（動作受動・結果状態・限定形容詞・名詞化）は過去分詞＝**A類4格一致**（`-us / -a`）、現在分詞＝**B類4格一致**（`-nte`）。
  - **冠詞ゼロ下での3項弁別**：定冠詞を置かない Aurea では、①**能動完了** `Epistulam longam jam scriptu ho.`（不変化 `-u`＋動詞複合体隣接）、②**所有＋形容詞修飾** `Epistulam scriptam habeo.`（一致形容詞＋本動詞 `habeo`）、③**結果状態受動** `Epistula scripta sta.`（主格一致＋`sta`）の3構文を形態的に100%分離する。

### 4.5 動作受動8枠・反使役化3方略（v8.0 厳密境界）・モダリティ・譲歩法・語法
- **動作受動（全8枠厳密2語・外的動作主/外的Force `per + ACC` 一元化）＆ 現在完了受動（表現力補強(5)）**：
  1. 現在受動：`scripta est`
  2. 過去完結受動：**`aperta fuit`**（現在受動と完全分離）
  3. 未完了受動：`scripta erat`
  4. 過去完了受動：`scripta fuerat`
  5. 未来受動：`scripta erit`
  6. 現在条件法受動：`scripta seriat`
  7. 過去条件法受動：`scripta fueriat`
  8. 不定詞受動：`scripta esse`
  - **現在完了受動（Present Perfect Passive, 表現力補強(5)）**：結果状態維持（`PP_A + sta`）や過去の動作完了（`PP_A + fuit`）に加え、「現在まで関連して〜されたことがある／〜されてしまった」を表す **`PP_A(-us/-a) + statu ha`**（例：`Epistula jam scripta statu ha.`, `Bugus emendatus statu ha.`）を公式採用する（3語構成のため §5.1 の動詞複合体長制限では法助動詞複合体と同様 **最大3語まで例外許容**）。
- **反使役化 3方略の意味役割境界（Ongenae 2026, *JoLL* 25(1) / *Studies in Language*）**：
  1. **外的動作主・道具・自然力（Agent / Instrument / Force）あり** → 必ず **動作受動＋`per + ACC`**（例：`Porta per ventum aperta fuit.`）。`se` は外的 Force との共起を厳禁とする。
  2. **内的・自発的な有界状態変化（無生物・Effector＝Patient）** → **再帰反使役 `se + 3人称能動動詞`**（例：`Porta spontaneamente se aperit.`, `Liber hic se vendit.`）。
  3. **結果状態の維持** → **結果状態受動 `-us / -a + sta / stava / stariat`**（例：`Porta per elum aperta fuit, et nunc aperta sta.`）。
- **譲歩節 `etsi` の 2法規約（v8.0 ルーマニア型採用）**：
  - 接続法を廃した Aurea において、**事実譲歩**は **`etsi + 直説法`**（`Etsi pluit, eximos.`）、**仮定・反事実譲歩**は **`etsi + 条件法`**（`Etsi plueriat, exiriamos.`）で完全弁別する。
- **勧誘1複（`Vamos` 枠構造廃止 → 文頭勧誘小辞）**：平叙近接未来 `Inf + vamos.` に対し、勧誘1複は独立した文頭勧誘小辞 **`Vamos,`** ＋通常 SOV 1複直説法（例：`Vamos, ad hotelum imos!`, `Non time, vamos, statim partimos!`）とし、動詞複合体の100%主要部後置を維持しつつ二重「行く」重複を解消する。
- **一般未来の統一（表現力補強(5)）**：近接未来と一般・予測未来の双方を **`Inf + va`**（例：`Cras plovere va.`, `Sistema bene laborare va.`）に統一する（コピュラ `esse` のみ語彙的 `ero .. erunt` を補助保持）。
- **推量・反事実・仮想様態・丁寧条件法（表現力補強(2)・(3)）**：
  - 条件法（`-ia / -ias / -iat`・`-u haviat`）は **反事実帰結** および **過去主節下の過去未来/目的節**（`Pater dixit que filius veniriat.`, `In stationei manevi, pro que tu venirias.`）専用とし、**反事実条件節（protasis）** は現在反事実 **`si + 未完了過去`**（例：`Si nunc tempum habebam, librum legeria.`）・過去反事実 **`si + -u hava`**（例：`Si heri venitu havas, me viditu havias.`）で表現する。
  - **仮想様態 `quasi`（表現力補強(3)）**："as if" に相当する比喩・仮想様態節は専用接続詞 **`quasi`**（§5.4）＋条件法／直説法で表す（例：`Loquit quasi omnia sciriat.`）。
  - **丁寧・緩和条件法（表現力補強(2)）**：対話・提案・技術助言における丁寧な緩和表現として **`proponeria`**（提案したいのですが）, **`desideraria`**（望みます）, **`poteria`**（可能でしょうか）, **`diceria`**（申し上げたいのですが）を用いる（例：`Novam solutionem proponeria.`, `Hoc videre desideraria.`）。
  - 推量は **`forsan + 直説法`**（または `probabiliter + 直説法`）へ分離する（`Forsan nunc dormit.`, `El forsan jam ad aeroportum perventu ha.`, `Cras telelaborem facere forsan poto.`, `Forsan heri nimis laboravis!`）。
  - 過去の意図・予定は `Inf + volebat`（`El ad aeroportum ire volebat.`）。
- **能力と許可の分離（表現力補強(8)）**：一般的な能力・可能性は **`potere`**（`Hoc facere poto.`）を用いるが、法的・規程的・技術的な「明示的許可を得ている」状態を表す場合は、軽動詞 `habere` を用いた **`permisu habere`**（例：`Ad serverum accedere permisu habeo.` / `Permisu habes hoc facere.`）で明確に区別する。
- **存在構文**：`i ha` / `non i ha` / `i hava` / `i habere va`＋通常 `ACC`（`ihabet`・存在否定属格は完全廃止）。
- **使役・放任・間接要求**：自動詞埋め込み→被使役者 `ACC`（`Puerum currere feci.`, `Me ire laxa!`）、他動詞埋め込み→二重 `ACC` 回避で `DAT`（`Puero librum legere feci.`）。異主語間接要求は `DAT/ACC + Inf`（`Tibi venire dixi.`, `Te venire volo.`）。
- **好悪表現・状態変化**：好悪は通常他動詞 **`diligere / probare + ACC`**（与格主語例外ゼロ）、状態変化は **`devenire + NOM/Adj`**（`Administrator devenit.`）。

---

## 5. 統語・語順・否定・疑問・伝聞・前置詞21語・接続詞7語

### 5.1 柔軟 SOV 骨格 ＆ 領域完全性（Domain Integrity）ハード制約 ＆ 動詞複合体2層上限
1. **左端トピック枠**：`de + NP_ACC,`（再開代名詞必須：`De sistemam, elum intra un horam optimizavi.`）および左端動詞トピック `de + Inf,`（`De currere, veramente currevi!`）。
2. **中央骨格 ＆ 領域完全性（Spevak 2026 / Laurs 2026）**：`S (DAT) O [V_complex]`。
   - **ヒュペルバトン（不連続 NP / 分断 PP）禁止**：Laurs (2026, *JoLL* 25(2)) で「絡み合ったヒュペルバトン」がテキスト難易度を最も押し上げる統語要因（$r=0.54$）と実証されたことを踏まえ、Aurea では **NP・PP の領域完全性（連続性）をハード制約** とし、分断入力（`Magnam rex urbem vidit.`）は連続 NP（`Rex magnam urbem vidit.`）へ正規化する。
   - **動詞複合体2層上限**：純TMA（時制・相・態）＝**最大2語**、ただし現在完了受動 **`PP_A(-us/-a) + statu ha`** および法助動詞・使役埋め込み＝**最大3語**を例外許容する。
3. **関係節の配置規則 ＆ 右端外置**：
   - **関係節は原則「先行詞の直後」配置**とする（2名詞以上の節：`Rex, quem heri laudavi, servum vidit.` / `Rex servum, quem heri laudavi, vidit.`）。
   - 関係節の右外置は、先行詞候補が一意な「**単一名詞節・述語コピュラ節**」（例：`Liber valde bonus est, quem heri comparavi.`）のみ許可する。
   - 重い前置詞句・`que` 補文・目的節・並列列挙は右外置する。

### 5.2 否定（純粋論理否定 `non`・推論否定 `non est que`）・制限副詞分離・疑問・伝聞
- **文否定 `non` 単一規則 ＆ 法助動詞スコープ弁別**：`non` は 100% 純粋な論理否定演算子 `¬` とする。SOV 語順での配置位置により、現代ロマンス5言語では曖昧になりやすい法助動詞の外否定（定動詞直前）と内否定（不定詞直前）を衝突ゼロで厳密弁別する：
  | 法助動詞 | 外否定（`V non Modal`） | 内否定（`non V Modal`） |
  |---|---|---|
  | **`potere`** | `Hic dormire non potes.`（`¬◇P`：寝てはいけない／できない） | `Hic non dormire potes.`（`◇¬P`：寝なくてもよい） |
  | **`debere`** | `Rotam reinvenire non debemos.`（`¬□P`：再発明する必要はない） | `Rotam non reinvenire debemos.`（`□¬P`：再発明してはならない） |
  | **`volere`** | `Hoc facere non volo.`（`¬W(P)`：する気はない） | `Hoc non facere volo.`（`W(¬P)`：しないことを望む） |
- **推論否定コピュラ `non est que`（ロマンス推論構文）**：想定理由を否定するメタ言語構文は **`Non est que + 直説法`**（例：`Non est que timeo, sed celeremente laboro.`）とする。
- **制限副詞の機能重複ゼロ分離**：数量・範囲の限定は **`solum`**、時間「たった今」は **`modo`** に完全分離する（`Solum un librum modo legevi.` / `Modo solum un librum legevi.`）。
- **節内否定一致（`non` 義務挿入）の完全廃止**：SOV では否定語（`nemo, nihil, numquam, nec`）が常に動詞の前に来るため、動詞直前への `non` 義務挿入を廃止する（`Nemo librum habet.`）。なお、否定語同士の共起（`Numquam nemo ill secretum scit.`）はロマンス型強調単一否定として公認し、純粋な二重否定は **`否定語 + non + V`**（`Nemo librum non habet.`＝全員が本を持つ）で厳密弁別する。
- **構成素対比否定**：`non X, sed Y`（`Non ist librum, sed illum mihi da, quaeso.`）。
- **Yes/No 疑問**：語順不変＋上昇調 **`?`**（文末 `ne?` は完全廃止）。
- **間接疑問 ＆ 直接話法引用（表現力補強(7)）**：
  - **間接疑問文**：`Scio / Rogo / Video + ubi / quid / qui / quando / como / cur / quante / quale ...`（`quale` は B類4格屈折：`Scio qualem solutionem proponis.`）。
  - **直接話法引用**：発言動詞の後にコロン＋半角二重引用符 `"..."` を置く（例：`Rex dixit: "Pax manet."`, `Claude dixit: "Hoc verificare potemos."`）。
- **伝聞**：文頭 **`dicunt que ...`** に一本化（文末 `ke` は完全廃止）。

### 5.3 前置詞（厳密21語閉集合）＋ 役割等位詞 `como`
- **空間・時間2格3語（静止/時間時点 `DAT` ／ 方向 `ACC`）**：`in`, `sub`, `super`
  - 時間時点も `in + DAT` に統一する（例：`In ist noctei ramenum edis?`）。`in + ACC` は純粋に方向専用。
  - 固有名の方向は `ad + 対格固有名`（`ad Tokyonem`）、静止は `in + 与格固有名`（`in Tokyonei`）で完全弁別する。
- **一般 `ACC` 統一18語（v9.0 案A更新）**：`ex`, `ad`, **`ab`**（起点専用：命令形 `da` との同形衝突を根絶するため `da` を置換）, `juxta`, `inter`, `ante`, `post`, `per`（経路・動作主）, `durante`, `usque`, `intra`, `cum`（`cum gustum` 4格ACC徹底）, `sine`, `pro`, `de`, `contra`, **`conforme`**（準拠専用：序数詞 `secundus` との同形衝突を根絶するため `secundum` を置換）, `salvo`（例外・〜を除き）。
- **不定詞/`que` 節補語（5前置詞限定）**：`pro, ad, ante, post, sine` は不定詞補語を、`pro, ante, post, sine` は `que + 節`（過去主節下は条件法）を取れる（`per que` 節は廃止）。
- **役割・比較等位詞 `como`（前置詞外・格透過）**：4格コントローラ一致（`Homo como cive legem observat.`, `Elum como cive vidi.`［主語一致］ vs `Elum como civem vidi.`［目的語一致］）。

### 5.4 等位接続詞（6語）・基本従属接続詞（厳密7語閉集合）・仮想様態 `quasi`
- **等位接続詞（閉集合6語、表現力補強(1)）**：**`et`**（および）, **`sed`**（しかし）, **`aut`**（または・排他/選択）, **`nec`**（〜もまた〜ない）, **`neque`**（および〜ない）, **`sive`**（すなわち・別名）。
- **基本従属接続詞（厳密7語閉集合 `subordinators_7`）**：
  > **`que`**（補文）, **`si`**（条件・`si ... non`・反事実条件節）, **`quia`**（理由）, **`quando`**（時）, **`dum`**（同時・〜の間）, **`etsi`**（譲歩）, **`dummodo`**（制限条件・〜する限りにおいて）
- **仮想様態接続詞 `quasi`（表現力補強(3)）**：上記の基本従属接続詞7語（`subordinators_7`）の外側に位置する専用の比喩・仮想様態接続詞（"as if"）として **`quasi`** を公認する（例：`Loquit quasi omnia sciriat.`, `Agis quasi magister serias.`）。

---

## 6. 音韻・正書法・強勢（純ASCII 23字 × Ramist 古典復元音 × penultimo）

### 6.1 文字表記（Aurea Standard — 純ASCII 23字）
- **屈折語彙に用いる文字（厳密23字）**：`a b c d e f g h i j l m n o p q r s t u v x z`
- **鋭アクセント `´` 廃止・マクロン `ā ē ī ō ū` 廃止**（イタリア語・標準ラテン語と同様の純ASCII入力性）。
- **パススルー専用3字**：`k, w, y` は固有名・頭字語・コード（`Tokyo, Python, Wi-Fi, New York, AI, PDF, CPU`）のみ原綴保持。屈折語彙編入時は `y→i`（`sistema`）、`w→v`、`ph→f`、`th→t`、`ch→c`、`sh→s` へ正規化する。
- **半母音 `/j/` は `j` 統一**：`jam, januam, juxta, adjuvare, jucundus`。
- **副表記：復元音キリル転写（`cyrillic`）**：`khimera` を経由せず Aurea Standard から直接変換する（`c→к, g→г, h→х, j→ј, v→в, qu→кв, gu→гв, ae→ае, oe→ое, au→ау, ui→уи, ei→еи, x→кс, z→з, s→с`）。

### 6.2 G2P 音価表（Ramist 古典復元音 × 現代 `v=[v]` × ハイブリッド滑音）

| 区分 | 表記 | IPA | 規則と実例 |
|---|---|---|---|
| **単母音** | `a e i o u` | `[a e i o u]` | 純5母音（弱化 `[ə]` なし） |
| **二重母音（常時4種＋`ui`閉集合）** | `ae / oe / au / ei`；`ui`（閉集合） | `[ae̯ / oe̯ / au̯ / ei̯]`；`[ui̯]` | `ae/oe/au/ei` は常時1音節（`puellae [pu.ˈel.lae̯]`, `silvei [ˈsil.vei̯]`, `stationei [sta.ˈtjo.nei̯]`, `noctei [ˈnok.tei̯]`；`diei` 等はハイアータス例外）。`ui` は原則2音節 `[u.i]`（`fuit [ˈfu.it]`, `pluit [ˈplu.it]`, `habui, volui`）とし、閉集合（`cui [kui̯]`, `huic [hui̯k]`）のみ1音節 `[ui̯]` |
| **屈折固有名 G2P** | `[Base]suf` / `[Base]-suf` | 語幹保持＋語尾IPA | `Tanakam [Tanaka]m`, `Tokyonei [Tokyo]nei̯`, `Pythonem [Python]em`, `AI-em [AI]-em`, `iPhone-em [iPhone]-em`, `Suzuki-em [Suzuki]-em`, `Claude-em [Claude]-em` |
| **`eu` 2音節則** | `eu` | 原則2音節 `[e.u]` | `cafeus [ka.ˈfe.us]`, `cafeum [ka.ˈfe.um]`。閉集合7語根（`europa, neutr, eureka, pseud, heu, seu, neu`）のみ `[eu̯]` |
| **ハイブリッド滑音** | 非強勢 `i+V`（`V∈{a,e,o,u}`） | **`[jV]`**（1音節） | `filius [ˈfi.ljus]`, `hodie [ˈho.dje]`, `gratias [ˈɡra.tjas]`, `solutio [so.ˈlu.tjo]`。`i+i` は `[i.i]` 保持（`filii [ˈfi.li.i]`, `folii [ˈfo.li.i]`）、強勢 `i`（`via [ˈvi.a]`, `die [ˈdi.e]`, `scio [ˈski.o]`, 条件法 `-ia..`）は `[i]` 保持。接頭辞＋`j`（`adjuvare [a.dju.ˈva.re]`）は最大頭子音音節化を採用 |
| **子音（口蓋化ゼロ）** | `c / g / ti` | **`[k] / [ɡ] / [ti]`** | 全環境硬音（`pacem [ˈpa.kem]`, `vici [ˈvi.ki]`, `regem [ˈre.ɡem]`） |
| **その他子音** | `h / v / j / s / z / x` | `[h] / [v] / [j] / [s] / [z] / [ks]` | `h` 常時発音、`v=[v]`、`s=[s]` 無声固定 |
| **唇音化・長子音** | `qu / gu (+V)`, `CC` | `[kʷ / ɡʷ]`, `[C.C]` | `aqua [ˈa.kʷa]`, `puella [pu.ˈel.la]`（子音前 `gustum [ˈɡus.tum]`） |
| **`ill / ist` 連音** | `ill / ist` | 子音/`h`/休止前 `[il]/[is]`<br>母音前 `[il.l]/[is.t]` | `ist librum [is ˈli.brum]` / `ist amicum [is.ta.ˈmi.kum]` / `ill secretum [il se.ˈkre.tum]` |

### 6.3 強勢規則（イタリア語方式 penultimo × 生産的形態強勢則）
1. **デフォルト＝penultimo（次末音節）**：2音節以上の無標語はすべて次末音節に主強勢 `ˈ` を置く（`amat [ˈa.mat]`, `puella [pu.ˈel.la]`, `amicus [a.ˈmi.kus]`, `cafeus [ka.ˈfe.us]`, `filius [ˈfi.ljus]`, `hodie [ˈho.dje]`）。
2. **生産的形態強勢則（2大自動規則・暗記ゼロ）**：
   - **条件法 `-ia` 強勢則**：条件法語尾 `-ia / -ias / -iat / -iamos / -iates / -iant`（`veniriat [ve.ni.ˈri.at]`, `haviat [ha.ˈvi.at]`, `seriat [se.ˈri.at]`）は常に `i` に強勢を置く（ハイアータス保持）。
   - **可能形容詞 `-bile` 強勢則**：全462動詞派生に適用される `-abile / -ibile`（および全4格屈折形 `-bil(e|em|es|is|ei|ibus)`）は、ラテン語・現代ロマンス5言語と共通で常に `-bi-` の直前母音に強勢を置く（`inventibile [in.ven.ˈti.bi.le]`, `transitibilem [tran.si.ˈti.bi.lem]`, `reproducibile [re.pro.du.ˈki.bi.le]`）。
3. **辞書古典倒数第3強勢（`antepenult_lexicon`・主要接尾辞ファミリー）**：第3短活用不定詞（`legere [ˈle.ɡe.re]`, `facere [ˈfa.ke.re]`, `vincere [ˈvin.ke.re]`, `bibere [ˈbi.be.re]`）および古典／イタリア語型の主要倒数第3接尾辞ファミリー——`ˈ…-i.cus/-a`（`medicus [ˈme.di.kus], tecnica [ˈtek.ni.ka]`）、`ˈ…-i.dus/-a`（`frigida [ˈfri.ɡi.da], rapidus [ˈra.pi.dus]`）、`ˈ…-u.lus/-a`（`epistula [e.ˈpis.tu.la], discipulo [dis.ˈki.pu.lo]`）、`ˈ…-i.fi.cat`（`verificat [ve.ˈri.fi.kat]`）、第3 `-men/-min-`（`fluminem [ˈflu.mi.nem]`）——と高頻度古典語（`Dominus [ˈdo.mi.nus]`, `milites [ˈmi.li.tes]`, `aliqui [ˈa.li.kʷi]`, `quilibet [ˈkʷi.li.bet]`, `dummodo [ˈdum.mo.do]` 等）は SSOT 辞書が自然な古典強勢を保持する。

---

## 7. 語彙2層境界・軽動詞3種・談話標識12語・日常修復層

### 7.1 2層語彙モデル（積極4格同化 × 衝突5語辞書 × 固有名パススルー）
1. **屈折語彙（固有コア ＋ 一般外来普通名詞の100% 4格同化）**：
   - `-a` 末外来普通名詞（`sistema, pizza, sauna, camera`）→ 第1変化女性（`sistema / sistemam / sistemis / sistemei`）。
   - その他外来普通名詞（`cafeus, hotelus, busus, ramenus, susius, serverus, bugus, videus`）→ 第2変化男性（`-us / -um / -is / -o`, 複 `-i / -os / -orum / -ibus`）。
   - **衝突回避5語辞書（案A）**：古典語との同形・音韻衝突を避ける最小5語を公式登録する：
     1. `virus / virusem / virusis / virusei`（第3男性、`virum`［男］と衝突回避）
     2. `radiofonus / radiofonum / radiofonis / radiofono`（第2男性、`radius`［光線/半径］と衝突回避）
     3. `fotografia / fotografiam / fotografiis / fotografiei`（第1女性、語幹末 `-i-` 保持）
     4. `metrovia / metroviam / metroviis / metroviei`（第1女性、`metrum` と衝突回避・語幹末 `-i-` 保持）
     5. `datus / datum / datis / dato`（第2男性、`datum` 旧中性混入回避）
   - 外来動詞：未定着句は **`facere` 一本**（`login facere, backup facere, click facere`）、定着語幹は第1活用 `-are`（`optimizare, clicare, formatare`）。
2. **固有名・頭字語・コード4格ハイブリッド屈折層**：
   - `Tokyo/Tokyonem/Tokyonei`, `Sato/Satonem`, `Tanaka/Tanakam`, `Python/Pythonem`, `iPhone/iPhone-em`, `AI/AI-em`, `API/API-em`, `PDF/PDF-em`, `JSON/JSON-em`, `CSV/CSV-em`, `Wi-Fi/Wi-Fi-em`、および母音末 `-i / -e / -u` 固有名 `Suzuki/Suzuki-em/Suzuki-is/Suzuki-ei`, `Claude/Claude-em`, `Kobe/Kobe-ei`, `Kyushu/Kyushu-ei` は原綴パススルー文字（`k / w / y`）を保持しつつ4格屈折する（有生対格 `pe / ad` は不使用）。

### 7.2 軽動詞3種・談話標識12語・日常修復層
- **軽動詞ファクトリー（3種）**：`facere`（実行：`pausam facere, login facere`）、`habere`（保有・維持・許可状態：`licentiam habere, curam habere, permisu habere`）、`dare`（付与：`licentiam dare`）。
- **日常談話標識（厳密12語）＋ 一般拡張表現 `et cetera (etc.)`**：`salve, vale, ecce, claro, bene, quaeso, gratias, scusa, allora, dunque, tamen, immo` に加え、非網羅列挙の末尾専用一般拡張表現として **`et cetera (etc.)`**（不変化定型句、`per exemplum` の先頭導入と対称配置）を公式認定する。
- **エラスムス日常修復層（純ASCII 23字）**：
  - 挨拶：`Quid agis?`, `Quota hora est?`, `Ut vales?`, `Bene sto.`
  - 修復4スロット：`Repete, quaeso.` / `Quid hoc significat?` / `Immo, [...]` / `id est`
  - 短文リアクション：`Intellectu ho.` / `Factu!` / `Gratias!` / `Cum gustum.` / `Nihil est.` / `Mane!` / `Bene!` / `Valde bene!`

---

## 8. 別冊 *Aurea Technica* ＆ 9. アーキテクチャ統合（v9.0 双方向・形式EBNF・数理監査基盤）

- 専門レジスター（推論 `ergo` 一本化、役割 `como` 4格一致、主題 `de + (NP_ACC | V-inf),`、例示 `per exemplum (p.e.)`・末尾一般拡張 `et cetera (etc.)`、専門語彙創出 3経路プロトコル、750語コア可読性＆ロマンス安定語指針、Issue状態 `Propositus / Approbatus / Rejectus / Completus`・`In progresso / In examinei / In suspenso`・`Ad facere / Ad verificare`、暫定 `temporarie / pro tempum`）の詳細は [AUREA_TECHNICA_APPENDIX.md](AUREA_TECHNICA_APPENDIX.md) を参照。
- 実行エンジン（[grammar_engine.py](grammar_engine.py)・[cataclysmic_latin_grammar_lab.html](../docs/cataclysmic_latin_grammar_lab.html)）は [aurea_spec_data.json](aurea_spec_data.json)（`version: 9.0.0-GA-PanRomanceDialectica`）および形式文法 [aurea_v9_grammar.ebnf](aurea_v9_grammar.ebnf) を単一正本とし、`AUREA` ルートに本仕様（および **110/110 再入力冪等性**）を100%実装しつつ、`L1–L4` および `FUSION` ルートを非破壊維持する。
- **双方向スマート・パラダイム ＆ 汎用形態素解析器（[aurea_morph_analyzer.py](aurea_morph_analyzer.py)）**：Grammatical Framework (GF)・Collatinus・Backoff Lemmatization・Morph-guided Tokenization の設計に基づき、任意の Aurea v9.0 文の形態素境界分割・レマ化・LR(1) 格解決と、見出し語からの全屈折自動生成を双方向提供する。
- **v8.0/v9.0 実証・数理監査ゲート（[verify_v8_empirical.py](verify_v8_empirical.py)）**：Tolerance Principle 誠実粒度監査（Kodner 2022）、P幹 vs PREMOVE S幹分離の派生条件付きエントロピー 0.000 bits（Pellegrini 2026）、案A変化内8/8単射（Storme / LRFG / Ainsworth）、領域完全性（ヒュペルバトン 0件、Laurs / Spevak 2026）、全110文汎用形態素解析 100% 解読を毎回機械検証する。
