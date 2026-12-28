# 貼文預覽圖

- `scenes.html`：用 canvas 畫構圖示意，每個場景是 `S` 陣列的一個函式。字型用 npm 的 @fontsource/noto-sans-tc、noto-serif-tc，解壓到 /tmp/f。
- `shot.js`：`node shot.js 0,1,2` 把場景截成圖。路徑寫死在 /tmp/pv，先把檔案複製過去。
- `build_page.py`：把 posts/ 的 Markdown 和 posts/web/preview/ 的圖組成頁面。
- 商品只用官網照片：phone.png 是磁吸支架銀河色去背；q1_0、q2_0 是 S26 Ultra 殼、Z Fold 8 殼的官網第 1 張，從 products/<handle>.json 的 photo_urls 下載。
- 週稿（2027-01-18 起）：場景放 `scenes-<日期>.html`，頁面用 `build_week.py`（改開頭的 NAME、OUT、TITLE、DATES，篇號起點 17 也要改）。l_7 是 Z Fold 8 鏡頭保護貼官網第 8 張。
