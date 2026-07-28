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
    └── build_index.py          # 產生首頁索引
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

# 4. 在 tools/build_index.py 的 GUIDES 追加一筆，重建首頁
python3 tools/build_index.py
```

需求：Python 3 與 Pillow（`pip install pillow`）。PDF 使用系統的 Noto CJK 字型。

## 製作原則

- 圖片為主，文字只講一個動作，避免搶掉照片的資訊量。
- 重複性動作用標記（例如「前後各一次」）標示，說明只寫一次。
- 需要判斷位置的地方用箭頭疊圖，而不是加長文字。

© 2026 Jüniuz Lab. All rights reserved.
