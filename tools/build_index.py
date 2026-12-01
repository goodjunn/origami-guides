# -*- coding: utf-8 -*-
"""產生首頁索引：python3 tools/build_index.py　新增教學時只要在 GUIDES 追加一筆。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analytics import snippet, INDEX_TRACKING_JS
from seo import SITE, HOME_META, head_tags

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (資料夾, 標題, 步驟數；None 表示製作中, 封面圖, 佔位圖)
# 封面放在 guides/<資料夾>/cover.webp（透明背景、長邊 640px）；還沒有成品照的項目先用 ICON 的幾何佔位圖，
# 等 cover.webp 放進去就會自動換成真正的成品圖。卡片順序就是首頁順序。
GUIDES = [
    ("lotus-shoe", "蓮花鞋", 11, "lotus"),
    ("lotus-18", "蓮花 18 張", None, "lotus"),
    ("paper-shirt", "紙衣服", None, "shirt"),
    ("paper-pants", "紙褲子", None, "pants"),
    ("paper-skirt-long", "長裙", None, "skirt-long"),
    ("paper-skirt-short", "短裙", None, "skirt-short"),
]
COPYRIGHT = "© 2026 Jüniuz Lab"
DISCLAIMER = "圖解依宮廟朋友的經驗整理，實際請以所屬宮廟或師父為準。"
# Adobe Fonts（Typekit）套件 rku1ksv：source-han-serif-tc（思源宋體，400/500/600/700）與 fz-shu-song-gb18030。套件設為動態子集，必須用 JS 載入碼。
ADOBE_FONTS = """<script>
  (function(d) {
    var config = {
      kitId: 'rku1ksv',
      scriptTimeout: 3000,
      async: true
    },
    h=d.documentElement,t=setTimeout(function(){h.className=h.className.replace(/\\bwf-loading\\b/g,"")+" wf-inactive";},config.scriptTimeout),tk=d.createElement("script"),f=false,s=d.getElementsByTagName("script")[0],a;h.className+=" wf-loading";tk.src='https://use.typekit.net/'+config.kitId+'.js';tk.async=true;tk.onload=tk.onreadystatechange=function(){a=this.readyState;if(f||a&&a!="complete"&&a!="loaded")return;f=true;clearTimeout(t);try{Typekit.load(config)}catch(e){}};s.parentNode.insertBefore(tk,s)
  })(document);
</script>"""
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500&family=Noto+Serif+TC:wght@400&display=swap" rel="stylesheet">')
ARROW = '<span class="go" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg></span>'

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

CSS = open(os.path.join(ROOT, "tools", "home.css"), encoding="utf-8").read()


def card(i, slug, title, n, icon):
    cover = os.path.join(ROOT, "guides", slug, "cover.webp")
    art = (f'<img src="guides/{slug}/cover.webp" alt="{title}成品" width="320" loading="lazy">'
           if os.path.exists(cover) else ICON[icon])
    style = f'style="--d:{tone(i, 3)};--m:{tone(i, 2)}"'
    if n:
        return (f'\n      <a class="card" {style} href="guides/{slug}/index.html" data-guide="{slug}">\n'
                f'        <div class="row"><span class="tag">{n} 步</span>{ARROW}</div>\n'
                f'        <div class="art">{art}</div>\n        <h2>{title}</h2>\n      </a>')
    return (f'\n      <div class="card soon" {style} aria-disabled="true">\n'
            f'        <div class="row"><span class="tag soon">即將推出</span>{ARROW}</div>\n'
            f'        <div class="art">{art}</div>\n        <h2>{title}</h2>\n      </div>')


items = "".join(card(i, *g) for i, g in enumerate(GUIDES))
live = sum(1 for g in GUIDES if g[2])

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
    <div class="top"><b>往生折紙教學</b><span>已上線 {live} 項・製作中 {len(GUIDES) - live} 項</span></div>
    <header class="hero">
      <img class="wordmark" src="assets/wordmark.svg" alt="ORIGAMI">
      <h1>往生折紙教學</h1>
      <p>喪事期間家屬自己折的圖解。每一步一張照片、一句說明，看圖就能折。</p>
    </header>
    <main class="grid{" few" if len(GUIDES) < 3 else ""}">{items}
    </main>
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
urls = [SITE] + [f"{SITE}guides/{slug}/" for slug, _t, n, _i in GUIDES if n]
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
           + "</urlset>\n")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
print(os.path.join(ROOT, "sitemap.xml"), len(urls), "URLs")
