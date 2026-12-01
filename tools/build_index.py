# -*- coding: utf-8 -*-
"""產生首頁索引：python3 tools/build_index.py　新增教學時只要在 GUIDES 追加一筆。"""
import base64, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from analytics import snippet, INDEX_TRACKING_JS
from seo import SITE, HOME_META, head_tags

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (資料夾, 標題, 一句說明, 步驟數, 封面圖檔名)
GUIDES = [
    ("lotus-shoe", "蓮花鞋", "用大悲咒蓮花紙摺出鞋頭蓮花朝外的蓮花鞋。", 11, "step-11.jpg"),
]
COPYRIGHT = "© 2026 Jüniuz Lab. All rights reserved."


def cover(slug, fn, px=460):
    im = Image.open(os.path.join(ROOT, "guides", slug, "images", fn)).resize((px, px), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=78, optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


items = "".join(f"""
      <a class="card" href="guides/{slug}/index.html" data-guide="{slug}">
        <img src="data:image/jpeg;base64,{cover(slug, fn)}" alt="{title}">
        <div class="meta">
          <h2>{title}</h2>
          <p>{desc}</p>
          <span class="badge">{n} 步</span>
        </div>
      </a>""" for slug, title, desc, n, fn in GUIDES)

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_tags(HOME_META, "", "website")}
{snippet()}
<style>
  :root {{
    --ground:#EFEDE7; --card:#FFF; --ink:#221E1A; --sub:#6E665C;
    --seal:#B7302B; --gold:#C89B33; --line:#DCD7CC;
    --serif:"Songti TC","Noto Serif TC","PingFang TC",serif;
    --sans:"PingFang TC","Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--ground); color:var(--ink); font-family:var(--sans); }}
  .wrap {{ max-width:980px; margin:0 auto; padding:56px 24px 72px; }}
  .eyebrow {{ font-size:14px; letter-spacing:.32em; color:var(--seal); font-weight:600; margin:0 0 14px; }}
  h1 {{ font-family:var(--serif); font-size:clamp(30px,5vw,44px); margin:0; letter-spacing:.06em; }}
  .lede {{ margin:14px 0 40px; font-size:17px; line-height:1.7; color:var(--sub); }}
  .list {{ display:grid; gap:24px; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); }}
  .card {{
    display:flex; gap:16px; align-items:center; text-decoration:none; color:inherit;
    background:var(--card); border:1px solid var(--line); border-radius:4px; padding:14px;
    transition:border-color .15s, transform .15s;
  }}
  .card:hover, .card:focus-visible {{ border-color:var(--seal); transform:translateY(-2px); }}
  .card img {{ width:104px; height:104px; object-fit:cover; border-radius:3px; flex:none; }}
  .meta h2 {{ font-family:var(--serif); font-size:22px; margin:0 0 6px; letter-spacing:.04em; }}
  .meta p {{ margin:0 0 8px; font-size:15px; line-height:1.6; color:var(--sub); }}
  .badge {{
    display:inline-block; padding:2px 10px; font-size:13px; font-weight:600; color:#8A6B14;
    background:#FBF3DE; border:1px solid #E7D6A6; border-radius:999px;
  }}
  footer {{ margin-top:48px; padding-top:20px; border-top:1px solid var(--line); font-size:13px;
            letter-spacing:.08em; color:var(--sub); }}
</style>
</head>
<body>
  <div class="wrap">
    <p class="eyebrow">Jüniuz Lab</p>
    <h1>摺紙教學</h1>
    <p class="lede">每一步一張照片、一句說明，看圖就能折。持續新增。</p>
    <div class="list">{items}
    </div>
    <footer>{COPYRIGHT}</footer>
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
