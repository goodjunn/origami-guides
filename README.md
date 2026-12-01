# Origami Guides — 圖文摺紙教學

每一步一張照片、一句說明，看圖就能折。由 Jüniuz Lab 製作，持續新增教學。

線上瀏覽（GitHub Pages 啟用後）：`https://<帳號>.github.io/origami-guides/`

## 目前的教學

| 教學 | 步驟 | 檔案 |
|---|---|---|
| 蓮花鞋（大悲咒蓮花紙） | 11 步 | [`guides/lotus-shoe/index.html`](guides/lotus-shoe/index.html) ・ [列印版 PDF](guides/lotus-shoe/steps.pdf) |

## 目錄結構

```
├── index.html                  # 教學索引首頁（由 tools/build_index.py 產生）
├── guides/
│   └── lotus-shoe/
│       ├── index.html          # 教學頁，單一檔案、圖片內嵌
│       ├── steps.pdf           # A4 兩頁列印版
│       └── images/step-01.jpg… # 步驟照片（820px 方形）
└── tools/
    ├── content_lotus_shoe.py   # 文案、備註、箭頭座標
    ├── build_html.py           # 產生教學頁
    ├── build_pdf.py            # 產生列印版 PDF
    ├── build_index.py          # 產生首頁索引與 sitemap.xml
    ├── build_og.py             # 產生分享預覽圖 og/*.jpg
    ├── theme.py / theme.css    # 全站共用：字型載入碼、色票（方案 A 和紙茶韻）、紙紋、品牌列、頁尾
    ├── home.css                # 首頁樣式（主視覺、卡片牆）
    ├── guide.css               # 教學頁樣式（步驟卡片、提醒、備註）
    ├── cutout.py               # 成品照去背成透明圖（示意用，正式版建議手動去背）
    ├── make_wordmark.py        # 產生 assets/wordmark.svg（ORIGAMI 折紙字標）
    └── seo.py                  # 網址、首頁 META、<head> 的 SEO / OG 標籤
```

文案與圖片是分離的：所有文字、步驟備註、疊在照片上的箭頭座標都寫在 `tools/content_<slug>.py`，HTML 與 PDF 共用同一份，改一次兩邊同步。

## 新增一份教學

```bash
# 1. 建資料夾，放入依序命名的方形照片
mkdir -p guides/<slug>/images        # step-01.jpg, step-02.jpg, …

# 2. 複製一份內容檔並改寫文案
cp tools/content_lotus_shoe.py tools/content_<slug>.py

# 3. 產生教學頁與 PDF
python3 tools/build_html.py <slug>
python3 tools/build_pdf.py <slug>

# 4. 準備去背封面 guides/<slug>/cover.webp（透明背景、長邊 640px），再在 tools/build_index.py 的 GUIDES 追加一筆，重建首頁（同時更新 sitemap.xml）
python3 tools/build_index.py

# 5. 產生分享預覽圖
python3 tools/build_og.py
```

每份 `content_<slug>.py` 都要有 `META`（搜尋結果的 title、description，以及 LINE / FB 分享用的 og 文案與預覽圖文字），首頁的 META 在 `tools/seo.py`。標題以「往生」開頭、用「折」字，不放品牌名。

需求：Python 3 與 Pillow（`pip install pillow`）。襯線字用 Adobe Fonts 套件 `rku1ksv`（fz-shu-song-gb18030），載入碼在 `tools/build_index.py`；套件的網域清單要包含 `goodjunn.github.io`。PDF 使用系統的 Noto CJK 字型。

## 分析追蹤

所有頁面載入網站根目錄的 `analytics.js`（GA4、Microsoft Clarity、滾動深度），由 `tools/analytics.py` 在重新產生頁面時注入。更換 ID 改 `analytics.js` 即可，不必重跑產生指令。

自訂事件：

| 事件 | 觸發時機 | 參數 |
|---|---|---|
| `step_view` | 步驟卡片進入畫面 50% 且停留滿 1 秒（每次載入每步只送一次） | `guide` `step` `step_title` |
| `step_click` | 點擊／點按步驟卡片 | `guide` `step` `step_title` |
| `guide_open` | 首頁點擊教學卡片 | `guide` |

Clarity 會收到同名事件（例如 `step_view_7`），可用來篩選錄影片段。GA4 若要在報表中用 `step`、`step_title` 拆分，需先到「管理 → 自訂定義」建立同名的自訂維度。

## 製作原則

- 圖片為主，文字只講一個動作，避免搶掉照片的資訊量。
- 重複性動作用標記（例如「前後各一次」）標示，說明只寫一次。
- 需要判斷位置的地方用箭頭疊圖，而不是加長文字。

© 2026 Jüniuz Lab. All rights reserved.
