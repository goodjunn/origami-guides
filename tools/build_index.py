# -*- coding: utf-8 -*-
"""產生首頁索引：python3 tools/build_index.py　新增教學時只要在 GUIDES 追加一筆。"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analytics import snippet, INDEX_TRACKING_JS
from seo import SITE, HOME_META, head_tags
from theme import ADOBE_FONTS, FONTS, css

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (資料夾, 標題, 步驟數；None 表示製作中, 封面圖, 佔位圖)
# 封面放在 guides/<資料夾>/cover.webp（透明背景、長邊 640px）；還沒有成品照的項目先用 ICON 的幾何佔位圖，
# 等 cover.webp 放進去就會自動換成真正的成品圖。卡片順序就是首頁順序。
GUIDES = [
    ("lotus-shoe", "蓮花鞋", 11, "lotus"),
    ("lotus-18", "蓮花", None, "lotus"),
    ("paper-shirt", "紙衣服", None, "shirt"),
    ("paper-pants", "紙褲子", None, "pants"),
    ("paper-skirt-long", "長裙", None, "skirt-long"),
    ("paper-skirt-short", "短裙", None, "skirt-short"),
]
COPYRIGHT = "© 2026 Jüniuz Lab"
# 前往箭頭：Lucide「arrow-up-right」（ISC 授權），尺寸由 home.css 的 .go svg 控制
ARROW = ('<span class="go" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
         'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
         'class="lucide lucide-arrow-up-right"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg></span>')

PETALS = "".join(f'<ellipse cx="0" cy="-30" rx="12" ry="27" transform="rotate({a})" fill="{c}"/>'
                 for a, c in zip(range(0, 360, 45), ["#6F8566", "#8DA183"] * 4))
ICON = {
    "lotus": f'<svg viewBox="0 0 120 120" aria-hidden="true"><g transform="translate(60,62)">{PETALS}<circle r="9" fill="#EDDFD3"/></g></svg>',
    "shirt": '<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M38 16 52 10Q60 22 68 10L82 16 110 38 97 58 84 49V108H36V49L23 58 10 38Z" fill="#B8735C"/><path d="M52 10Q60 22 68 10L64 8H56Z" fill="#8F4F3C"/></svg>',
    "pants": '<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M34 10H86L93 108H66L60 50 54 108H27Z" fill="#B8735C"/><path d="M34 10H86V22H34Z" fill="#8F4F3C"/></svg>',
    "skirt-long": '<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M46 8H74L96 112H24Z" fill="#B8735C"/><path d="M46 8H74L75.5 20H44.5Z" fill="#8F4F3C"/></svg>',
    "skirt-short": '<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M42 30H78L100 84H20Z" fill="#B8735C"/><path d="M42 30H78L79.5 42H40.5Z" fill="#8F4F3C"/></svg>',
}
# 卡片底色只用紙色的亮／基準／暗三階，相鄰卡片不同階。桌機三欄與手機兩欄各算一次。
TONES = ["var(--paper-lt)", "var(--paper)", "var(--paper-dk)"]
tone = lambda i, cols: TONES[(i % cols + i // cols) % 3]

CSS = css("theme", "home")


# 標題旁的小標籤（規格），例如蓮花的張數
BADGES = {}   # 目前不使用；例如 {"lotus-18": "18 張"}


def card(i, slug, title, n, icon):
    if n:  # 已上線：標題與步數以教學內容檔為準
        C = importlib.import_module("content_" + slug.replace("-", "_"))
        title, n = C.TITLE, len(C.STEPS)
    badge = f'<span class="badge">{BADGES[slug]}</span>' if slug in BADGES else ""
    cover = os.path.join(ROOT, "guides", slug, "cover.webp")
    art = (f'<img src="guides/{slug}/cover.webp" alt="{title}成品" width="320" loading="lazy">'
           if os.path.exists(cover) else ICON[icon])
    style = f'style="--d:{tone(i, 3)};--m:{tone(i, 2)}"'
    if n:
        return (f'\n      <a class="card" {style} href="guides/{slug}/index.html" data-guide="{slug}">\n'
                f'        <div class="row"><span class="tag">{n} 步</span>{ARROW}</div>\n'
                f'        <div class="art">{art}</div>\n        <h2>{title}{badge}</h2>\n      </a>')
    return (f'\n      <div class="card soon" {style} aria-disabled="true">\n'
            f'        <div class="row"><span class="tag soon">即將推出</span>{ARROW}</div>\n'
            f'        <div class="art">{art}</div>\n        <h2>{title}{badge}</h2>\n      </div>')


items = "".join(card(i, *g) for i, g in enumerate(GUIDES))

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_tags(HOME_META, "", "website")}
{FONTS}
{ADOBE_FONTS}
{snippet()}
<style>
{CSS}</style>
</head>
<body>
  <div class="wrap">
    <div class="top"><a class="brand" href="./">紙引・手帖</a></div>
    <header class="hero">
      <img class="wordmark" src="assets/wordmark.svg" alt="ORIGAMI">
      <h1>往生折紙教學</h1>
      <p>喪事期間家屬自己折的圖解。每一步一張照片、一句說明，看圖就能折。</p>
    </header>
    <main class="grid{" few" if len(GUIDES) < 3 else ""}">{items}
    </main>
    <footer class="site"><p>{COPYRIGHT}</p></footer>
  </div>
{INDEX_TRACKING_JS}
</body>
</html>
"""

out = os.path.join(ROOT, "index.html")
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB")

# sitemap.xml：首頁與每篇教學頁（不收錄 PDF）
urls = [SITE] + [f"{SITE}guides/{slug}/" for slug, _t, n, _i in GUIDES if n]
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
           + "</urlset>\n")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
print(os.path.join(ROOT, "sitemap.xml"), len(urls), "URLs")
