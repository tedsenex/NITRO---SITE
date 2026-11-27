# NITRO 內容導購站（nitro-guide）

懶人車主的保養問題解答站。用 Astro 產生靜態網站，所有導購按鈕都導到 nitro5.cc 購物站，每顆都帶 UTM。

## 目錄

```
src/
  data/site.ts        品牌資料、常用連結、UTM 規則、新客折扣碼
  data/products.ts    14 支產品（售價、購買連結、用法、FAQ）← 改價只改這裡
  data/kits.ts        7 個組合（組合價、贈品、購買連結）
  data/areas.ts       5 個分區（玻璃／內裝／塑料飾條／輪胎輪圈／外觀漆面）
  data/schema.ts      JSON-LD 結構化資料
  content/articles/   問題文章（一篇一個 .md）
  pages/              頁面模板
public/robots.txt     放行 Google 與 AI 搜尋爬蟲
```

## 本機跑起來

```
npm install
npm run dev      # http://localhost:4321
npm run build    # 輸出到 dist/
```

## 上線

用 Claude Code + GitHub + Vercel 發布，步驟見 `發布說明.md`。

## 新增一篇文章

複製 `src/content/articles/` 裡任一篇，改檔名與 frontmatter。欄位都是必填，模板會自動排版、放導購卡、產生結構化資料：

| 欄位 | 寫什麼 |
| --- | --- |
| title | 車主會打的問句 |
| description | 120 字內的搜尋摘要 |
| area | glass / interior / trim / wheels / paint |
| slug | 網址用英文短代碼，發布後不要改 |
| code | UTM 用的文章代碼（拼音短碼即可） |
| answer | 答案框，40–60 字，第一句就是結論 |
| kit | 主推組合（data/kits.ts 的 slug） |
| products | 文中提到的產品代號 |
| why | 為什麼會這樣，2–3 段 |
| photos | 需要補拍的實拍照說明（最多兩張） |
| steps | 步驟，照清→護排 |
| mistakes | 最常做錯的 3–4 個地方 |
| compare | 幾種做法比較（選填，不要編數字） |
| faq | 4–6 題延伸問題 |

## 導購與追蹤

- UTM：`utm_source=nitro_guide&utm_medium=content&utm_campaign={分區}&utm_content={文章代碼}_{位置}`
- 位置：`top`（答案框下）、`mid`（步驟後）、`sticky`（手機底部）、`line`、`author`
- GA4 事件 `cta_click`、Meta 自訂事件 `CtaClick` 會帶位置，可以拿來建再行銷受眾。

## 價格顯示規則

組合卡只在「單買加總」大於組合價時才並列，不用刪除線（公平交易法 §21）。邏輯在 `kitSinglesTotal()`，資料改了會自動判斷。

## 上線前待確認

- [ ] 正式網域（目前假設 nitro.tw）
- [ ] nitro5.cc 短網址轉址會不會保留 UTM 參數；會吃掉的話，把連結改成 1shop 原始網址
- [ ] 實拍照：每篇兩張（說明寫在 frontmatter 的 photos）
- [ ] 新客折扣碼 N95 是否仍有效（data/site.ts）
- [ ] 進擊#10 水漬去除劑官網售價與連結確認後再加入產品

## 圖片

- 照片一律放 `public/images/`，放進去重新建置就會自動換掉「待補」色塊／框，不用改程式。
- 檔名對照表在 `photo-shotlist.csv`（每張圖：檔案位置＋拍什麼），共 840 個位置：
  - 文章封面：`images/<分區>/<slug>/cover.jpg`（列表縮圖、文章頂圖、社群分享圖都用它）
  - 文章內文：`images/<分區>/<slug>/01.jpg`、`02.jpg`…（編號對應文章裡「實拍待補【01】」）
  - 分區主圖：`images/areas/<分區>.jpg`；組合：`images/kits/<slug>.jpg`；產品：`images/products/<slug>.jpg`
- 副檔名可用 jpg / jpeg / png / webp。
- 內文還沒補的框，正式站（`SHOW_PHOTO_TODO=false`）會自動隱藏；封面沒補會顯示分區色塊。
- 改過文章內文後，重跑 `python3 scripts/add_photos.py` 會重新編號並更新拍攝清單（改了段落順序，編號可能會變，已放的照片要對一下）。

### 已放的品牌素材（暫用圖）

- 來源：Google Drive「NITRO」資料夾的產品去背圖、組合圖、前後對比圖，原檔放在 `assets-src/`。
- `python3 scripts/build_assets.py` 會用它們產生產品圖、組合圖、分區主圖、文章封面，以及文章內的「工具平拍」和主題吻合的「前後對比」。
- 產生過的檔案記在 `public/images/.generated.txt`。你自己放的實拍照不會被這支腳本覆蓋；加 `--force` 只會重產它自己產的那些。
- 拍攝清單 `photo-shotlist.csv` 的「狀態」欄會標：已放品牌現有素材／已放實拍／待補。
