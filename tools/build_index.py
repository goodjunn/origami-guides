# -*- coding: utf-8 -*-
"""產生首頁索引：python3 tools/build_index.py　新增教學時只要在 GUIDES 追加一筆。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analytics import snippet, INDEX_TRACKING_JS
from seo import SITE, HOME_META, head_tags

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (資料夾, 標題, 步驟數, 去背封面圖檔名)　封面放在 guides/<資料夾>/ 底下，透明 WebP
GUIDES = [
    ("lotus-shoe", "蓮花鞋", 11, "cover.webp"),
]
COMING = "蓮花 18 張、紙衣服等教學製作中，陸續新增。"
COPYRIGHT = "© 2026 Jüniuz Lab"
DISCLAIMER = "圖解依宮廟朋友的經驗整理，實際請以所屬宮廟或師父為準。"
TONES = ["leaf", "clay", ""]  # 卡片底色輪流：葉綠淡染、陶土淡染、紙影
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500&family=Noto+Serif+TC:wght@600&display=swap" rel="stylesheet">')
ARROW = '<span class="go" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg></span>'

CSS = open(os.path.join(ROOT, "tools", "home.css"), encoding="utf-8").read()

items = "".join(f"""
      <a class="card {TONES[i % 3]}" href="guides/{slug}/index.html" data-guide="{slug}">
        {ARROW}
        <div class="art"><img src="guides/{slug}/{fn}" alt="{title}成品" width="320" loading="lazy"></div>
        <h2>{title}</h2>
        <p class="sub">{n} 步</p>
      </a>""" for i, (slug, title, n, fn) in enumerate(GUIDES))

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_tags(HOME_META, "", "website")}
{FONTS}
{snippet()}
<style>
{CSS}</style>
</head>
<body>
  <div class="wrap">
    <div class="top"><b>往生折紙教學</b><span>{len(GUIDES)} 項教學</span></div>
    <header class="hero">
      <img class="wordmark" src="assets/wordmark.svg" alt="ORIGAMI">
      <h1>往生折紙教學</h1>
      <p>喪事期間家屬自己折的圖解。每一步一張照片、一句說明，看圖就能折。</p>
    </header>
    <main class="grid{" few" if len(GUIDES) < 3 else ""}">{items}
    </main>
    <p class="coming">{COMING}</p>
    <footer class="site"><p>{DISCLAIMER}</p><p>{COPYRIGHT}</p></footer>
  </div>
{INDEX_TRACKING_JS}
</body>
</html>
"""

out = os.path.join(ROOT, "index.html")
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB")

# sitemap.xml：首頁與每篇教學頁（不收錄 PDF）
urls = [SITE] + [f"{SITE}guides/{slug}/" for slug, *_ in GUIDES]
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
           + "</urlset>\n")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
print(os.path.join(ROOT, "sitemap.xml"), len(urls), "URLs")
