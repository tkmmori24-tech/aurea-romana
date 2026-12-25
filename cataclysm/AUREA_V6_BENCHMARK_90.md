# Aurea Romana v9.0 GA 全110文ベンチマーク正本（Pan-Romance Dialectica・案A完全刷新・案A変化内8/8単射24枠・110/110冪等）

本書は、[AUREA_SPECIFICATION.md](AUREA_SPECIFICATION.md)（`v9.0.0-GA-PanRomanceDialectica`）および [grammar_engine.py](grammar_engine.py) / [cataclysmic_latin_grammar_lab.html](../docs/cataclysmic_latin_grammar_lab.html) と **100% 機械一致し、かつ全110文で `T(T(x)) == T(x)` 冪等性および [aurea_morph_analyzer.py](aurea_morph_analyzer.py) 100% LR(1) ラウンドトリップ解析を満たす全110文ベンチマーク正本** である。

- **文字表記**: 純ASCII 23字（鋭アクセント `´`・マクロン廃止、T1固有名/頭字語のみ原綴パススルー）。
- **発音・強勢**: Ramist 古典復元音 × 現代 `v=[v]` × ハイブリッド滑音（非強勢 `i+V=[jV]`）× 二重母音5種（`ae/oe/au/ui/ei=[ei̯]`）× `eu` 原則2音節 × `ill/ist` 決定論連音 × イタリア語方式 penultimo（辞書古典倒数第3強勢＆条件法 `-ia` 形態強勢保持）× 屈折固有名 `[Base]suf`。
- **継承と刷新**: パート 1〜4（`#01`–`#90`）は v7.0/v8.0 GA 基盤を継承しつつ v9.0 Plan A 完全刷新（`#22 Cane`, `#81 Conforme`, `#89 como cive`）を反映し、パート 5（`#91`–`#110`）に学術実証・統語精密化・PREMOVE 他動化 `-bile`・Aurea Technica 造語3ルート・前置2語属格（`#110 Bonis regis filius`）検証用の 20 文を収録する。
- **#31 古典慣用引用注記**: v7.0–v9.0 GA の不規則合成過去10語純化（現在＝過去衝突ゼロ）に従い規則形 `Venivi, vidi, vici.` を正式出力とする（カエサル古典慣用引用句としての `Veni, vidi, vici.` は別注記）。

---

## パート 1：基礎古典 30文（`#01`–`#30`）

| # | 日本語訳 | Latin 原入力 | v9.0 GA 確定出力（Plan A刷新・純ASCII 23字） | IPA（Ramist / penultimo） | 監査修正ポイント |
|---|---|---|---|---|---|
| **01** | 少年は本を読む | `Puer librum legit.` | `Puer librum legit.` | `/ˈpu.er ˈli.brum ˈle.ɡit./` | SOV・純正4格 |
| **02** | 少女は水を飲む | `Puella aquam bibit.` | `Puella aquam bibit.` | `/pu.ˈel.la ˈa.kʷam ˈbi.bit./` | 部分属格廃止・現在形3単 |
| **03** | 王は息子に剣を与えた | `Rex filio gladium dedit.` | `Rex filio gladium dedit.` | `/reks ˈfi.ljo ˈɡla.djum ˈde.dit./` | 純正DAT・滑音[jV] |
| **04** | 主人は奴隷の家を見た | `Dominus servi domum vidit.` | `Dominus servis domum vidit.` | `/ˈdo.mi.nus ˈser.vis ˈdo.mum ˈvi.dit./` | 案A第2男性GEN.SG -is・古典強勢 |
| **05** | 兵士たちは都市を占領した | `Milites urbem ceperunt.` | `Militi urbem capeverunt.` | `/ˈmi.li.ti ˈur.bem ka.pe.ˈve.runt./` | 案A第3NOM.PL -i・規則合成過去 |
| **06** | 狼は羊を貪るだろう | `Lupus ovem vorabit.` | `Lupus ovem vorare va.` | `/ˈlu.pus ˈo.vem vo.ˈra.re va./` | 近接未来 Inf+va |
| **07** | 母は娘を愛している | `Mater filiam amat.` | `Mater filiam amat.` | `/ˈma.ter ˈfi.ljam ˈa.mat./` | 自然性・滑音[jV] |
| **08** | 一枚の葉が落ち、葉群が落ちる | `Folium cadit et folia cadunt.` | `Folius cadit et folii cadunt.` | `/ˈfo.ljus ˈka.dit et ˈfo.li.i ˈka.dunt./` | 2性制(-us/-i) |
| **09** | 森に雨が降る | `Pluit in silva.` | `In silvei pluit.` | `/in ˈsil.vei̯ ˈplu.it./` | 案A第1DAT.SG -ei・空間静止 |
| **10** | 王は敵を見ない | `Rex non videt hostem.` | `Rex hostem non videt.` | `/reks ˈhos.tem non ˈvi.det./` | 定動詞直前否定 non |
| **11** | 誰も本を持っていない | `Nemo librum habet.` | `Nemo librum habet.` | `/ˈne.mo ˈli.brum ˈha.bet./` | 否定一致廃止・純粋論理否定 |
| **12** | 少年は本を読みたがる | `Puer vult legere librum.` | `Puer librum legere volet.` | `/ˈpu.er ˈli.brum ˈle.ɡe.re ˈvo.let./` | volere統一・第3短強勢 |
| **13** | 手紙は少女によって書かれる | `Epistula a puella scribitur.` | `Epistula per puellam scripta est.` | `/e.ˈpis.tu.la per pu.ˈel.lam ˈskrip.ta est./` | 現在動作受動 est・per+ACC |
| **14** | 兵士は勇敢に戦う | `Miles fortiter pugnat.` | `Miles fortemente pugnat.` | `/ˈmi.les for.te.ˈmen.te ˈpuɡ.nat./` | B類副詞 -emente |
| **15** | 少年は素早く走る | `Puer celeriter currit.` | `Puer celeremente currit.` | `/ˈpu.er ke.le.re.ˈmen.te ˈkur.rit./` | B類副詞 -emente |
| **16** | もし王が来ていたら都市は保った | `Si rex venisset, urbs duravisset.` | `Si rex ventu hava, urbs duratu haviat.` | `/si reks ˈven.tu ˈha.va, urbs du.ˈra.tu ha.ˈvi.at./` | 過去反事実・h保持・3単-t |
| **17** | 父は息子が来ると言った | `Pater dixit filium venire.` | `Pater dixit que filius veniriat.` | `/ˈpa.ter ˈdik.sit kʷe ˈfi.ljus ve.ni.ˈri.at./` | 過去未来条件法 -iat・右外置 |
| **18** | 私はパンを食べる | `Ego panem edo.` | `Panem edo.` | `/ˈpa.nem ˈe.do./` | ゼロ主語・部分属格廃止 |
| **19** | 君はワインを飲む | `Tu vinum bibis.` | `Vinum bibis.` | `/ˈvi.num ˈbi.bis./` | ゼロ主語・現在形2単 |
| **20** | 私たちは平和を求める | `Nos pacem quaerimus.` | `Pacem quaeremos.` | `/ˈpa.kem kʷae̯.ˈre.mos./` | ゼロ主語・1複-mos・復元音[k] |
| **21** | 君たちは王の声を聞く | `Vos regis vocem auditis.` | `Regis vocem audites.` | `/ˈre.ɡis ˈvo.kem au̯.ˈdi.tes./` | ゼロ主語・2複-tes・誤訳修正 |
| **22** | 犬は肉を食べる | `Canis carnem edit.` | `Cane carnem edit.` | `/ˈka.ne ˈkar.nem ˈe.dit./` | 案A第3単主格(-e)・部分属格廃止→ACC |
| **23** | 人は家の中にいる | `Homo est in domo.` | `Homo in domo sta.` | `/ˈho.mo in ˈdo.mo sta./` | 空間静止 in+DAT・第4→第2M |
| **24** | 少年は本を読み終えていた | `Puer librum legerat.` | `Puer librum lectu hava.` | `/ˈpu.er ˈli.brum ˈlek.tu ˈha.va./` | 過去完了 -u hava (h保持) |
| **25** | 少女は歌いそして踊る | `Puella cantat et saltat.` | `Puella cantat et saltat.` | `/pu.ˈel.la ˈkan.tat et ˈsal.tat./` | 等位接続 |
| **26** | 王は奴隷たちを解放した | `Rex servos liberavit.` | `Rex servos liberavit.` | `/reks ˈser.vos li.be.ˈra.vit./` | 規則合成過去 -avit |
| **27** | 師は弟子に真理を語る | `Magister discipulo veritatem dicit.` | `Magister discipulo veritatem dicit.` | `/ma.ˈɡis.ter dis.ˈki.pu.lo ve.ri.ˈta.tem ˈdi.kit./` | 純正DAT・古典強勢 |
| **28** | 鳥たちは空を飛ぶ | `Aves in caelo volant.` | `Avi in caelo volant.` | `/ˈa.vi in ˈkae̯.lo ˈvo.lant./` | 案A第3NOM.PL -i・空間静止 |
| **29** | 水は冷たい | `Aqua frigida est.` | `Aqua frigida est.` | `/ˈa.kʷa ˈfri.ɡi.da est./` | 本質コピュラ・古典強勢 |
| **30** | 愛はすべてを征服する | `Amor omnia vincit.` | `Amor totum vincit.` | `/ˈa.mor ˈto.tum ˈvin.kit./` | 中性複数廃止→totum |

---

## パート 2：日常・名言 20文（`#31`–`#50`）

| # | 日本語訳 | Latin 原入力 | v9.0 GA 確定出力（Plan A刷新・純ASCII 23字） | IPA（Ramist / penultimo） | 監査修正ポイント |
|---|---|---|---|---|---|
| **31** | 来た、見た、勝った | `Veni, vidi, vici.` | `Venivi, vidi, vici.` | `/ve.ˈni.vi, ˈvi.di, ˈvi.ki./` | 不規則過去10語純化(venivi)（※古典慣用引用: *Veni, vidi, vici.*） |
| **32** | 風立ちぬ | `Ventus se levat.` | `Ventus se levat.` | `/ˈven.tus se ˈle.vat./` | 再帰中動態 |
| **33** | 今コーヒーを飲んでいる | `Cafeam nunc bibo.` | `Nunc cafeum bibendo sto.` | `/nunk ka.ˈfe.um bi.ˈben.do sto./` | 積極4格同化・eu2音節・進行 |
| **34** | 昨日田中さんを見た | `Heri Tanaka vidi.` | `Heri Tanakam vidi.` | `/ˈhe.ri [Tanaka]m ˈvi.di./` | -a末固有名ACC屈折 |
| **35** | 今ごろ寝ているんだろうな | `Fortasse dormit.` | `Forsan nunc dormit.` | `/ˈfor.san nunk ˈdor.mit./` | 推量 forsan+直説法(fi廃止) |
| **36** | ドアをもう閉めてある | `Ianuam iam clausi.` | `Jam januam clausu ho.` | `/jam ˈja.nu.am ˈklau̯.su ho./` | j統一・現在関連完了 |
| **37** | 明日家へ帰るつもりだ | `Cras domum redibo.` | `Cras ad domum redire volo.` | `/kras ad ˈdo.mum re.ˈdi.re ˈvo.lo./` | 意志volo分離・方向ad+ACC |
| **38** | 少年に本を読ませた | `Puerum librum legere feci.` | `Puero librum legere feci.` | `/ˈpu.e.ro ˈli.brum ˈle.ɡe.re ˈfe.ki./` | 他動詞使役DAT昇格 |
| **39** | 私を行かせて！ | `Me ire laxa!` | `Me ire laxa!` | `/me ˈi.re ˈlak.sa!/` | 自動詞放任ACC |
| **40** | 夕食の前に手を洗った | `Ante cenare manum lavi.` | `Ante cenare manum lavavi.` | `/ˈan.te ke.ˈna.re ˈma.num la.ˈva.vi./` | 人称不定詞廃止・規則過去 |
| **41** | 友よ、水を飲んでいるね | `Amice, aquam bibis.` | `Amicus, aquam bibis.` | `/a.ˈmi.kus, ˈa.kʷam ˈbi.bis./` | 呼格全廃→NOM |
| **42** | 東京でPythonを学んでいる | `Python in Tokyo disco.` | `In Tokyonei Pythonem disco.` | `/in [Tokyo]nei̯ [Python]em ˈdis.ko./` | -o末固有名DAT(-onei)+子音末ACC(-em) |
| **43** | 今日は働かない | `Hodie non laboro.` | `Hodie non laboro.` | `/ˈho.dje non la.ˈbo.ro./` | 滑音[ˈho.dje]・否定non |
| **44** | その本は良い | `Ille liber bonus est.` | `Ill liber bonus est.` | `/il ˈli.ber ˈbo.nus est./` | 前置不変化ill・見出しliber |
| **45** | 少年は疲れている | `Puer fessus est.` | `Puer fessus sta.` | `/ˈpu.er ˈfes.sus sta./` | 一時状態sta |
| **46** | ホテルへ行こう！ | `Eamus ad hotel!` | `Vamos, ad hotelum imos!` | `/ˈva.mos, ad ho.ˈte.lum ˈi.mos!/` | 文頭勧誘小辞Vamos,+SOV 1複 |
| **47** | バスにiPhoneを忘れた！ | `iPhone in bus oblivi.` | `In buso iPhone-em oblivivi.` | `/in ˈbu.so [iPhone]-em o.bli.ˈvi.vi./` | 混在綴り固有名ハイフンACC |
| **48** | 勝つために私たちは戦う | `Pro vincere pugnamus.` | `Pro vincere pugnamos.` | `/pro ˈvin.ke.re puɡ.ˈna.mos./` | 人称不定詞廃止・1複-mos |
| **49** | もし雨が降ったら家にいるよ | `Si pluit, domo manebo.` | `Si pluit, in domo manere volo.` | `/si ˈplu.it, in ˈdo.mo ma.ˈne.re ˈvo.lo./` | 空間静止in+DAT・意志volo |
| **50** | 塩とパンが少しある | `Salis et panis habeo.` | `Paucum salem et panem habeo.` | `/ˈpau̯.kum ˈsa.lem et ˈpa.nem ˈha.be.o./` | 部分属格廃止→paucum+ACC |

---

## パート 3：高度構文 20文（`#51`–`#70`）

| # | 日本語訳 | Latin 原入力 | v9.0 GA 確定出力（Plan A刷新・純ASCII 23字） | IPA（Ramist / penultimo） | 監査修正ポイント |
|---|---|---|---|---|---|
| **51** | 私の新しいPCはあなたのより速い | `Meus novus computator plus rapidus quam tuus est.` | `Meus novus computator plus rapidus quam tuus est.` | `/ˈme.us ˈno.vus kom.pu.ˈta.tor plus ˈra.pi.dus kʷam ˈtu.us est./` | 所有詞A類屈折統一・ille-tuo廃止 |
| **52** | 彼女は静かに、そして上手に話す | `Ea quiete et bene loquitur.` | `El quietamente et bene loquit.` | `/el kʷi.e.ta.ˈmen.te et ˈbe.ne ˈlo.kʷit./` | 性中立el・デポネント能動化 |
| **53** | 昨日のカフェで私たちは互いを見た | `Heri in cafeo nos invicem vidimus.` | `Heri in cafeo nos mutuamente vidimos.` | `/ˈhe.ri in ka.ˈfe.o nos mu.tu.a.ˈmen.te vi.ˈdi.mos./` | 空間DAT cafeo・mutuamente |
| **54** | この本ではなく、あれを私にください | `Non istum librum, sed illum mihi des, quaeso.` | `Non ist librum, sed illum mihi da, quaeso.` | `/non is ˈli.brum, sed ˈil.lum ˈmi.hi da, ˈkʷae̯.so./` | 対比否定・ist連音・命令da |
| **55** | 会議は2026年12月15日14時30分だ | `Colloquium in 2026-12-15 ad horam quattuordecim et triginta minutas est.` | `Colloquius in 2026-12-15 ad horam decem-quattuor et triginta minutas est.` | `/kol.ˈlo.kʷjus in 2026-12-15 ad ˈho.ram ˈde.kem-ˈkʷat.tu.or et tri.ˈɡin.ta mi.ˈnu.tas est./` | triginta・minutas・ISO日付 |
| **56** | あなたは今夜ラーメンを食べますか？ | `Tu hac nocte ramenum edisne?` | `In ist noctei ramenum edis?` | `/in is ˈnok.tei̯ ra.ˈme.num ˈe.dis?/` | 時間時点in+DAT統一・ne廃止 |
| **57** | 誰が東京のホテルへ行ったのですか？ | `Quis ad hotel de Tokyo ivit?` | `Qui ad hotelum de Tokyonem ivit?` | `/kʷi ad ho.ˈte.lum de [Tokyo]nem ˈi.vit?/` | -o末固有名de+ACC(-onem) |
| **58** | 私が昨日買った本はとても面白い | `Liber quem ego heri emi valde bonus est.` | `Liber valde bonus est, quem heri comparavi.` | `/ˈli.ber ˈval.de ˈbo.nus est, kʷem ˈhe.ri kom.pa.ˈra.vi./` | 関係節右外置・ゼロ主語 |
| **59** | あなたが来るために私は駅で待った | `Ego in statione mansi, ut tu venires.` | `In stationei manevi, pro que tu venirias.` | `/in sta.ˈtjo.nei̯ ma.ˈne.vi, pro kʷe tu ve.ni.ˈri.as./` | 案A第3DAT.SG -ei・目的条件法 |
| **60** | 誰もその秘密を絶対に知らない | `Nemo illum secretum numquam scit.` | `Numquam nemo ill secretum scit.` | `/ˈnum.kʷam ˈne.mo il se.ˈkre.tum skit./` | 否定一致廃止・ill連音 |
| **61** | 恐れるな、今すぐ出発しよう！ | `Non time, statim proficiscamur!` | `Non time, vamos, statim partimos!` | `/non ˈti.me, ˈva.mos, ˈsta.tim par.ˈti.mos!/` | 直接禁止・勧誘小辞Vamos,+SOV 1複 |
| **62** | 彼は来ただろうに（もし時間があれば） | `Si is tempus habuisset, venisset.` | `Si el tempum habitu hava, ventu haviat.` | `/si el ˈtem.pum ˈha.bi.tu ˈha.va, ˈven.tu ha.ˈvi.at./` | habit-登録・h保持・3単-t |
| **63** | 彼女はもう空港に着いたのだろう | `Ea fortasse iam ad aeroportum pervenit.` | `El forsan jam ad aeroportum perventu ha.` | `/el ˈfor.san jam ad ae̯.ro.ˈpor.tum per.ˈven.tu ha./` | 推量 forsan+現在関連完了 |
| **64** | 扉は彼によって開けられ、今開いている | `Porta ab eo aperta est, et nunc aperta stat.` | `Porta per elum aperta fuit, et nunc aperta sta.` | `/ˈpor.ta per ˈe.lum a.ˈper.ta ˈfu.it, et nunk a.ˈper.ta sta./` | 過去完結受動 fuit vs 状態 sta |
| **65** | 私は明日リモートワークできるはずだ | `Ego cras telelaborem facere fortasse possum.` | `Cras telelaborem facere forsan poto.` | `/kras te.le.la.ˈbo.rem ˈfa.ke.re ˈfor.san ˈpo.to./` | 推量 forsan+直説法・2層上限 |
| **66** | 優秀な女性プログラマがAIを最適化した | `Bona programmatista AI optimizavit.` | `Bona programmatista AI-em optimizavit.` | `/ˈbo.na pro.ɡram.ma.ˈtis.ta [AI]-em op.ti.mi.ˈza.vit./` | 自然性・頭字語ハイフンACC |
| **67** | 友人たち（女）よ、iPhoneを見て！ | `Amicae, iPhone videte!` | `Amicae, iPhone-em videte!` | `/a.ˈmi.kae̯, [iPhone]-em vi.ˈde.te!/` | 呼格廃止・混在綴りハイフンACC |
| **68** | バスに乗って、スーパーのそばで降りた | `In busum ascendit et juxta supermercatum descendit.` | `In busum ascendevit et juxta supermercatum descendevit.` | `/in ˈbu.sum as.ken.ˈde.vit et ˈjuks.ta su.per.mer.ˈka.tum des.ken.ˈde.vit./` | 空間方向 in+ACC (busum) |
| **69** | 息子たちは複数台のサーバを管理する | `Filii multos serveros administrant.` | `Filii multos serveros administrant.` | `/ˈfi.li.i ˈmul.tos ser.ˈve.ros ad.mi.ˈnis.trant./` | 積極4格同化 serveros・一致 |
| **70** | 雨だったけれど、私たちは楽しく歩いた | `Etsi pluebat, nos feliciter ambulavimus.` | `Etsi pluebat, felicemente ambulavimos.` | `/ˈet.si plu.ˈe.bat, fe.li.ke.ˈmen.te am.bu.la.ˈvi.mos./` | B類felice副詞・ゼロ主語 |

---

## パート 4：モジュール改訂・レジスター 20文（`#71`–`#90`）

| # | 日本語訳 | Latin 原入力 | v9.0 GA 確定出力（Plan A刷新・純ASCII 23字） | IPA（Ramist / penultimo） | 監査修正ポイント |
|---|---|---|---|---|---|
| **71** | 今日は寒くて、なんだか眠くなってきた | `Hodie frigus sentio, et dormire volo.` | `Hodie frigum sentio, et dormire volo.` | `/ˈho.dje ˈfri.ɡum ˈsen.tjo, et dor.ˈmi.re ˈvo.lo./` | 旧第3中性 frigus→frigum |
| **72** | ごめん、いま水が一滴もないんだ！ | `Scusa, nunc aquam non habet!` | `Scusa, nunc aquam non i ha!` | `/ˈsku.sa, nunk ˈa.kʷam non i ha!/` | 存在 non i ha+ACC(ihabet廃止) |
| **73** | 誰かがたった今飲み干したばかりらしいよ | `Dicunt aliquem modo totum cafeum bibere finivisse.` | `Dicunt que aliqui modo totum cafeum bibere finivit.` | `/ˈdi.kunt kʷe ˈa.li.kʷi ˈmo.do ˈto.tum ka.ˈfe.um ˈbi.be.re fi.ˈni.vit./` | 文頭伝聞(ke廃止)・modo復元 |
| **74** | ある人がここには美味しいコーヒーがあると言った | `Aliquis mihi dixit hic bonum cafeum semper esse!` | `Aliqui mihi dixit que hic bonum cafeum semper i ha!` | `/ˈa.li.kʷi ˈmi.hi ˈdik.sit kʷe hik ˈbo.num ka.ˈfe.um ˈsem.per i ha!/` | 不定aliqui・存在i ha+ACC |
| **75** | じゃあ、ここでちょっとうたた寝してもいい？ | `Allora, hic paulo dormire possumne?` | `Allora, hic paulo dormire poto?` | `/al.ˈlo.ra, hik ˈpau̯.lo dor.ˈmi.re ˈpo.to?/` | 程度副詞paulo・licet/ne廃止 |
| **76** | ここで寝るのはダメだが、誰でも休憩できる | `Hic dormire non licet, sed quilibet pausam facere potest.` | `Hic dormire non potes, sed quilibet pausam facere potet.` | `/hik dor.ˈmi.re non ˈpo.tes, sed ˈkʷi.li.bet ˈpau̯.sam ˈfa.ke.re ˈpo.tet./` | licet廃止→potere・quilibet |
| **77** | 君、昨日働き過ぎたんだろうな！ | `Fortasse tu heri nimis laboravisti!` | `Forsan heri nimis laboravis!` | `/ˈfor.san ˈhe.ri ˈni.mis la.bo.ˈra.vis!/` | 推量 forsan+過去(fi廃止) |
| **78** | 彼女は空港へ行くつもりだった | `Ea ad aeroportum ire volebat.` | `El ad aeroportum ire volebat.` | `/el ad ae̯.ro.ˈpor.tum ˈi.re vo.ˈle.bat./` | 過去意図 ire volebat(ibam廃止) |
| **79** | 私はそれをもう知っている、君がここにいるのは良いことだ | `Ego hoc iam scio, et bonum est te hic esse.` | `Hoc jam scio, et bonus est que tu hic es.` | `/hok jam ˈski.o, et ˈbo.nus est kʷe tu hik es./` | 命題主語男性単数bonus・j統一 |
| **80** | 走ることにかけては、私は本当に走ったんだ！ | `De currere, vere ego cucurri!` | `De currere, veramente currevi!` | `/de ˈkur.re.re, ve.ra.ˈmen.te kur.ˈre.vi!/` | 左端de+Inf・veramente正規化 |
| **81** | 新しい基準に従って私たちは働く | `Secundum normam novam nos laboramus.` | `Conforme normam novam laboramos.` | `/kon.ˈfor.me ˈnor.mam ˈno.vam la.bo.ˈra.mos./` | 前置詞21語(conforme)・ゼロ主語・一致 |
| **82** | 王は管理者に許可を与え、気を配り続ける | `Rex administratori licentiam dat et curam tenet.` | `Rex administratorei licentiam dat et curam habet.` | `/reks ad.mi.nis.tra.ˈto.rei̯ li.ˈken.tjam dat et ˈku.ram ˈha.bet./` | 案A第3DAT.SG -ei・軽動詞3種 |
| **83** | 昨日、私は美味しい冷たいコーヒーを飲んだ | `Heri ego bonum cafeum frigidum bibi.` | `Heri bonum cafeum frigidum bibevi.` | `/ˈhe.ri ˈbo.num ka.ˈfe.um ˈfri.ɡi.dum bi.ˈbe.vi./` | 規則過去bibevi・eu2音節 |
| **84** | ごめん、もう一度言って；今わかった、助かる！ | `Scusa, repete, quaeso; nunc intellexi, gratias!` | `Scusa, repete, quaeso; nunc intellectu ho, gratias!` | `/ˈsku.sa, ˈre.pe.te, ˈkʷae̯.so; nunk in.tel.ˈlek.tu ho, ˈɡra.tjas!/` | 修復層・現在関連完了 |
| **85** | システムに関しては、私はそれを1時間以内に最適化した | `De sistemate, ego eum intra unam horam optimizavi.` | `De sistemam, elum intra un horam optimizavi.` | `/de sis.ˈte.mam, ˈe.lum ˈin.tra un ˈho.ram op.ti.mi.ˈza.vi./` | y→i正規化・de+ACC・不変化un |
| **86** | 明快な技術基準が有効だ；ゆえにバグを遅滞なく修正する | `Clara norma technica valet; ergo bugum statim emendamus.` | `Clara norma tecnica valet; ergo bugum statim emendamos.` | `/ˈkla.ra ˈnor.ma ˈtek.ni.ka ˈva.let; ˈer.ɡo ˈbu.ɡum ˈsta.tim e.men.ˈda.mos./` | ch→c・ergo一本化・積極同化bugum |
| **87** | あの1台を除いて、すべてのサーバが稼働している | `Omnes serveri laborant, praeter illum unum.` | `Omni serveri laborant, salvo illunum.` | `/ˈom.ni ser.ˈve.ri la.ˈbo.rant, ˈsal.vo il.ˈlu.num./` | B類形容詞NOM.PL -i・salvo illunum |
| **88** | 作業が完了しない限り、私は休憩を取らない | `Ego pausam non facio, nisi opus completum est.` | `Pausam non facio, si opus completus non sta.` | `/ˈpau̯.sam non ˈfa.kjo, si ˈo.pus kom.ˈple.tus non sta./` | nisi→si..non・状態受動sta |
| **89** | 人間は市民としての資格において法を守る；したがって平和が保たれる | `Homo tamquam civis legem observat; proinde pax manet.` | `Homo como cive legem observat; ergo pax manet.` | `/ˈho.mo ˈko.mo ˈki.ve ˈle.ɡem ob.ˈser.vat; ˈer.ɡo paks ˈma.net./` | 役割como一致・第3単主格(-e)・ergo一本化 |
| **90** | じゃあ、対応済みだよ！喜んで君を手伝うつもりだ | `Allora, factum! Cum gaudio te adjuvare volo.` | `Allora, factu! Cum gustum te adjuvare volo.` | `/al.ˈlo.ra, ˈfak.tu! kum ˈɡus.tum te a.dju.ˈva.re ˈvo.lo./` | 不変化factu!・cum gustum(ACC) |

---

## パート 5：学術実証・v8.0/v9.0 拡張 20文（`#91`–`#110`）

| # | 日本語訳 | Latin 原入力 | v9.0 GA 確定出力（学術実証・Plan A刷新・純ASCII 23字） | IPA（Ramist / penultimo） | 学術根拠・監査ポイント |
|---|---|---|---|---|---|
| **91** | 扉はひとりでに開く | `Porta sua sponte aperitur.` | `Porta spontaneamente se aperit.` | `/ˈpor.ta spon.ta.ne.a.ˈmen.te se a.ˈpe.rit./` | 反使役se(内的自発・Ongenae2026) |
| **92** | 扉は風によって開けられた | `Porta vento aperta est.` | `Porta per ventum aperta fuit.` | `/ˈpor.ta per ˈven.tum a.ˈper.ta ˈfu.it./` | 外的Force受動per+ACC(Ongenae2026) |
| **93** | その本は私によって読まれるべきだ | `Liber mihi legendus est.` | `Liber per me legendus est.` | `/ˈli.ber per me le.ˈɡen.dus est./` | 行為者与格禁止→per+ACC(Mateu2026) |
| **94** | 私は長い手紙をもう書いてしまった | `Epistulam longam iam scripsi.` | `Jam epistulam longam scriptu ho.` | `/jam e.ˈpis.tu.lam ˈlon.ɡam ˈskrip.tu ho./` | 冠詞ゼロ×不変化-u ha完了(Danckaert2026) |
| **95** | 私は書かれた手紙を持っている | `Epistulam scriptam habeo.` | `Epistulam scriptam habeo.` | `/e.ˈpis.tu.lam ˈskrip.tam ˈha.be.o./` | 所有+一致形容詞vs-u ha最小対 |
| **96** | 雨が降っているけれども、私たちは出かける | `Etsi pluit, nos eximus.` | `Etsi pluit, eximos.` | `/ˈet.si ˈplu.it, ek.ˈsi.mos./` | 事実譲歩etsi+直説法 |
| **97** | たとえ雨が降るとしても、私たちは出かけるだろう | `Etsi plueret, nos exiremus.` | `Etsi plueriat, exiriamos.` | `/ˈet.si plu.e.ˈri.at, ek.si.ˈri.a.mos./` | 仮定譲歩etsi+条件法(ルーマニア型) |
| **98** | この本は良いが、あれ自身はもっと良い | `Hic liber bonus est, sed ille ipse melior est.` | `Ist liber bonus est, sed ille ipse plus bonus est.` | `/is ˈli.ber ˈbo.nus est, sed ˈil.le ˈip.se plus ˈbo.nus est./` | 指示詞人称領域ist/ill＆ipse強意 |
| **99** | 私は王に宛てて都へ手紙を送った | `Regi epistulam ad urbem misi.` | `Regei ad urbem epistulam mittevi.` | `/ˈre.ɡei̯ ad ˈur.bem e.ˈpis.tu.lam mit.ˈte.vi./` | 与格[+human]到達vs ad+ACC方向 |
| **100** | 王は大きな都を見た | `Magnam rex urbem vidit.` | `Rex magnam urbem vidit.` | `/reks ˈmaɡ.nam ˈur.bem ˈvi.dit./` | 領域完全性:ヒュペルバトン解消(Spevak2026) |
| **101** | 私はたった今1冊だけ本を読んだ | `Solum unum librum modo legi.` | `Modo solum un librum legevi.` | `/ˈmo.do ˈso.lum un ˈli.brum le.ˈɡe.vi./` | 制限副詞solum(限定)vs modo(直近時間) |
| **102** | 私たちは多くの道具を持っている、例えばPython、SQLなど | `Multa instrumenta habemus, exempli gratia Python, SQL, et cetera.` | `Multos instrumentos habemos, per exemplum Pythonem, SQL-em, et cetera.` | `/ˈmul.tos ins.tru.ˈmen.tos ha.ˈbe.mos, per ek.ˈsem.plum [Python]em, [SQL]-em, et ˈke.te.ra./` | per exemplum+DOOM3+一般拡張et cetera |
| **103** | 新しい解決策は見つけられうる；発見可能だ | `Solutio nova inveniri potest; inventibilis est.` | `Solutio nova inventa esse potet; inventibile est.` | `/so.ˈlu.tjo ˈno.va in.ˈven.ta ˈes.se ˈpo.tet; in.ven.ˈti.bi.le est./` | PREMOVE他動詞化invenire→inventibile |
| **104** | 私たちは渡れる川を速やかに渡り切った | `Flumen transitibile celeriter transivimus.` | `Fluminem transitibilem celeremente transivimos.` | `/ˈflu.mi.nem tran.si.ˈti.bi.lem ke.le.re.ˈmen.te tran.si.ˈvi.mos./` | PREMOVE他動化transitibilem・案A第3ACC -em統一 |
| **105** | 医師は患者の前腕を診察する | `Medicus antebrachium aegroti examinat.` | `Medicus aegrotis antebracium examinat.` | `/ˈme.di.kus ae̯.ˈɡro.tis an.te.ˈbra.kjum ek.ˈsa.mi.nat./` | Technica Route2構造カルク(ch→c)・GEN -is |
| **106** | 管理者はAPI経由でJSONとCSVを検証する | `Administrator JSON et CSV per API verificat.` | `Administrator JSON-em et CSV-em per API-em verificat.` | `/ad.mi.nis.ˈtra.tor [JSON]-em et [CSV]-em per [API]-em ve.ˈri.fi.kat./` | Technica Route3回帰借用＋DOOM3頭字語4格 |
| **107** | 恐れているというわけではなく、迅速に作業しているのだ | `Non est quod timeam, sed celeriter laboro.` | `Non est que timeo, sed celeremente laboro.` | `/non est kʷe ˈti.me.o, sed ke.le.re.ˈmen.te la.ˈbo.ro./` | 推論否定コピュラ non est que+直説法 |
| **108** | 机の上に本が置かれており、ここには多くの水がある | `In mensa liber est, et hic multa aqua est.` | `In mensei liber sta, et hic multam aquam i ha.` | `/in ˈmen.sei̯ ˈli.ber sta, et hik ˈmul.tam ˈa.kʷam i ha./` | 場所文sta vs 存在文i ha+ACC最小対 |
| **109** | 少年は今まさに手紙を書いている | `Puer nunc epistulam scribit.` | `Nunc puer epistulam scribendo sta.` | `/nunk ˈpu.er e.ˈpis.tu.lam skri.ˈben.do sta./` | 進行相 -ndo sta純粋進行(Vangaever2019) |
| **110** | 善良な王の息子は冷たい手で水を飲む | `Filius boni regis aquam frigida manu bibit.` | `Bonis regis filius cum manum frigidum aquam bibit.` | `/ˈbo.nis ˈre.ɡis ˈfi.ljus kum ˈma.num ˈfri.ɡi.dum ˈa.kʷam ˈbi.bit./` | ロマンス安定コア語＋2語属格前置＋案A4格総合(Uban2026) |
