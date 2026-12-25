# Aurea Romana v6.0 ドラフト終了通知 ＆ GA 監査パッチトレーサビリティ台帳

> **ステータス**: **FROZEN / HISTORICAL ARCHIVE（SUPERSEDED BY v7.0 GA → v8.0 GA）**  
> 本ドラフト（B案）は2つの独立レッドチーム監査（100項目精査・18パッチ案および GA 統合仕様・15パッチ・統一2語幹案）と設計合意を経て正式凍結され、現在は歴史アーカイブ（`cataclysm/archive/`）に保管されている。  
> **現行の正式仕様書正本は [../AUREA_SPECIFICATION.md](../AUREA_SPECIFICATION.md)（`v8.0.0-GA-EmpiricalFoundations`）を参照すること。**

---

## v6.0 Draft → v6.0 GA 統合監査パッチ トレーサビリティ表

| パッチID | 対象領域 | ドラフト時の課題 | v6.0 GA 確定仕様（[../AUREA_SPECIFICATION.md](../AUREA_SPECIFICATION.md) 反映済・後に v7.0/v8.0 へ発展） |
|---|---|---|---|
| **GA-01** | 文字表記・出力スクリプト | `AUREA` 出力が `khimera` 既定で復元音破壊・鋭アクセント負荷・`y/z` 未定義 | **純ASCII 23字（`standard`）を主表記化**、鋭アクセント・マクロン全廃、`y→i`（`sistema`）、`j` 統一、副表記キリルは **復元音直結**（`khimera` 非経由） |
| **GA-02** | G2P・強勢規則 | 次末強勢誤記・`i+V` 滑音欠落・`eu` 誤発火（`cafeum`）・`ill/ist` 3子音衝突 | Ramist 古典復元音×現代 `v=[v]`×ハイブリッド滑音（非強勢 `i+V=[jV]`）×`eu` 原則2音節（閉集合7語根のみ `[eu̯]`）×`ill/ist` 決定論連音×**イタリア語方式 penultimo**＋辞書古典強勢＆条件法 `-ia` 形態強勢 |
| **GA-03** | 不規則合成過去 | マクロン廃止×`-is/-ites` 化で `venire`/`bibere` の現在＝過去完全同形崩壊（R-052） | **衝突ゼロ厳密10語閉集合**へ純化（`esse, dare, videre, vincere, facere, dicere, habere, stare, ferre, volere`）。`venire → venivi`・`bibere → bibevi`・`ire → ivi` を完全規則化 |
| **GA-04** | 統一2語幹 ＆ 30不規則S幹 | 人工 `-et-` 分詞と派生語幹の3語幹分裂、`habitu`/`vict-` 漏れ、幽霊語幹 `est-` | **P幹＋統一S幹の最大2語幹**へ一本化（コア17＋拡張13＝厳密30不規則S幹、`est-` 削除）、自動詞5語（`ire, venire, stare, currere, fluere`）の `-bile` ガード（`—`）、`pre- → prae-` 統一 |
| **GA-05** | 純正4格24枠 ＆ 2性制 | 旧第4/第5・`frigus` 漏れ、`-sio/-gio` 男性化、固有名中性 `-um` バグ | 第2 `-er` 閉集合、旧第4・旧第3中性 `-us`（`tempus/corpus/opus/frigus`）→第2男性、旧第5→第3単幹。2性制4段階優先順固定、第3女性 `-tas / -tudo / -io`（`-ionis` 全般） |
| **GA-06** | 前置詞21語 ＆ `como` | 19語宣言と実数の矛盾、`salvo` 未登録、`cum` 奪格残骸、`como` 格固定衝突 | **前置詞厳密21語閉集合**（空間2格3語 `in/sub/super`＋ACC統一18語［`salvo` 追加］）、`cum gustum` 徹底、役割等位詞 **`como`**（4格コントローラ一致） |
| **GA-07** | 外来語2層境界 | 古典語衝突・頭字語破綻・有生対格 `ad` 衝突 | **積極4格同化**（一般普通名詞100% 4格屈折）＋**衝突回避5語辞書**（`virus/virusem`, `radiofonus`, `fotografia`, `metrovia`, `datus/dati`）。固有名・頭字語・コードのみ無屈折パススルー。有生対格 `pe/ad` 廃止 |
| **GA-08** | LR(1) 格解決 ＆ 複合代名詞 | 優先解釈2則の自己矛盾、`quam tui` 格崩壊、`salvo ill un` 破綻 | LR(1) 4則（前置 `GEN_bare` 1語制限＋後置 `de+ACC`、空間PP右結合閉包、主語スロット保存＆項価連動 `DAT`、同形2項 `S < O`）＋独立複合代名詞 `ille-tuo / illum-un` |
| **GA-09** | 動詞複合体2層上限 | 2語上限デッドロック | 純TMA＝最大2語、法助動詞・使役埋め込み＝最大3語の2層上限へ精密化 |
| **GA-10** | 助動詞・受動・モダリティ | `ha/ava` `h` 脱落、`-iat/-ia` 分裂、現在受動＝過去受動衝突、勧誘＝未来衝突、推量＝反事実衝突 | `ha` 系 `h-` 100%保持（`havo..havan`, `havia..haviant`）、条件法全動詞 `-ia..-iant`（3単 `-t` 保持）、動作受動全8枠厳密2語（現在 `est` vs 過去完結 **`fuit`**）＋`sta`＋無生物再帰受動 `se + V`。勧誘 **`Vamos + Inf!`**, 推量 **`forsan + 直説法`**, 制限条件 **`dummodo`**, 好悪 **`diligere / probare + ACC`**, 状態変化 **`devenire`** |
| **GA-11** | 重複機能・ゾンビ語完全切除 | `ke`・`ne?`・`per que`・軽動詞 `capere`・旧v5.2残骸語の混入 | すべて完全廃止。軽動詞3種（`facere, habere, dare`）、談話標識12語、従属接続詞7語へ確定。全90文ベンチマークと462動詞・JSON・Python/JS エンジンを100%同期 |
| **GA-12** | 非破壊ルート分離 | エンジン・実験室が v5.2.0 止まりで仕様と乖離 | `AUREA` ルートを v6.0 GA へ全面昇格させつつ、Collapse Route (`L1–L4`) および `FUSION` ルートは非破壊維持 |
