# -*- coding: utf-8 -*-
"""產生單一檔案的教學頁：python3 tools/build_html.py lotus-shoe"""
import base64, importlib, io, os, sys
from PIL import Image
from analytics import snippet, STEP_TRACKING_JS
from seo import head_tags

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = sys.argv[1] if len(sys.argv) > 1 else "lotus-shoe"
C = importlib.import_module("content_" + SLUG.replace("-", "_"))
GDIR = os.path.join(ROOT, "guides", SLUG)
EMBED_PX = 620  # 內嵌圖片邊長，控制檔案大小


def embed(path):
    im = Image.open(path).resize((EMBED_PX, EMBED_PX), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=76, optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def arrows_svg(i):
    if i not in C.ARROWS:
        return ""
    paths = "".join(f'<path d="M{p0[0]},{p0[1]} Q{p1[0]},{p1[1]} {p2[0]},{p2[1]}"/>'
                    for p0, p1, p2 in C.ARROWS[i])
    return f'''
          <svg class="ann" viewBox="0 0 100 100" aria-hidden="true">
            <defs><marker id="ah{i}" markerWidth="7" markerHeight="7" refX="4.4" refY="3" orient="auto">
              <path d="M0,0 L5,3 L0,6 Z" fill="#E23B2E"/></marker></defs>
            <g fill="none" stroke="#FFF" stroke-width="3.7" stroke-linecap="round" opacity=".75">{paths}</g>
            <g fill="none" stroke="#E23B2E" stroke-width="1.9" stroke-linecap="round" marker-end="url(#ah{i})">{paths}</g>
          </svg>'''


cards = []
for i, (title, desc) in enumerate(C.STEPS, 1):
    b64 = embed(os.path.join(GDIR, "images", f"step-{i:02d}.jpg"))
    tag = f'<span class="rep">{C.REPEAT_LABEL}</span>' if i in C.REPEAT else ""
    note = (f'<div class="note"><span>備註</span><p>{C.NOTES[i]}</p></div>') if i in C.NOTES else ""
    cards.append(f"""      <figure class="step" data-step="{i}" data-title="{title}">
        <div class="shot">
          <img src="data:image/jpeg;base64,{b64}" alt="步驟{i}：{title}">
          <span class="seal"><b>{i}</b></span>{arrows_svg(i)}
        </div>
        <figcaption>
          <h2>{title}{tag}</h2>
          <p>{desc}</p>{note}
        </figcaption>
      </figure>""")

html = f"""<!DOCTYPE html>
<html lang="zh-Hant" data-guide="{C.SLUG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_tags(C.META, f"guides/{C.SLUG}/", "article")}
{snippet("../../")}
<style>
  :root {{
    --ground:#EFEDE7; --card:#FFFFFF; --ink:#221E1A; --sub:#6E665C;
    --seal:#B7302B; --gold:#C89B33; --line:#DCD7CC;
    --serif:"Songti TC","Noto Serif TC","Source Han Serif TC","PingFang TC",serif;
    --sans:"PingFang TC","Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--ground); color:var(--ink); font-family:var(--sans); -webkit-font-smoothing:antialiased; }}
  .wrap {{ max-width:1240px; margin:0 auto; padding:48px 24px 72px; }}
  a {{ color:var(--seal); }}

  header {{ border-bottom:2px solid var(--ink); padding-bottom:20px; margin-bottom:40px; }}
  .eyebrow {{ font-size:14px; letter-spacing:.32em; color:var(--seal); font-weight:600; margin:0 0 14px; }}
  h1 {{ font-family:var(--serif); font-weight:700; margin:0; font-size:clamp(30px,5.2vw,46px); letter-spacing:.06em; line-height:1.15; }}
  h1 em {{ font-style:normal; color:var(--seal); }}
  .lede {{ margin:14px 0 0; font-size:17px; color:var(--sub); line-height:1.7; }}
  .key {{ margin:22px 0 0; padding:14px 18px; border-left:4px solid var(--gold); background:#FBF8F0;
          display:flex; gap:14px; align-items:baseline; flex-wrap:wrap; }}
  .key span {{ font-size:13px; letter-spacing:.2em; font-weight:700; color:var(--gold); flex:none; }}
  .key p {{ margin:0; font-size:16px; line-height:1.7; flex:1 1 260px; }}
  .key b {{ color:var(--seal); }}

  .grid {{ display:grid; gap:46px 30px; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); }}
  .step {{ margin:0; background:var(--card); border:1px solid var(--line); border-radius:4px; overflow:hidden;
           box-shadow:0 1px 2px rgba(34,30,26,.05); }}
  .shot {{ position:relative; background:#F7F6F2; border-bottom:1px solid var(--line); aspect-ratio:1/1; }}
  .shot img {{ width:100%; height:100%; object-fit:cover; display:block; }}
  .ann {{ position:absolute; inset:0; width:100%; height:100%; pointer-events:none; }}
  .seal {{ position:absolute; top:12px; left:12px; width:46px; height:46px; display:grid; place-items:center;
           background:var(--seal); color:#FFF6E8; border-radius:2px; transform:rotate(-3deg); box-shadow:0 2px 0 rgba(0,0,0,.12); }}
  .seal b {{ font-family:var(--sans); font-weight:700; font-size:24px; font-variant-numeric:tabular-nums; line-height:1; }}

  figcaption {{ padding:14px 18px 18px; }}
  figcaption h2 {{ font-family:var(--serif); font-size:21px; font-weight:700; margin:0 0 5px; letter-spacing:.04em; }}
  figcaption p {{ margin:0; font-size:16px; line-height:1.65; color:var(--sub); }}
  .rep {{ display:inline-block; margin-left:9px; padding:3px 10px 4px; font-family:var(--sans); font-size:13px;
          font-weight:600; letter-spacing:.04em; color:#8A6B14; background:#FBF3DE; border:1px solid #E7D6A6;
          border-radius:999px; vertical-align:3px; }}
  .note {{ margin:12px 0 0; padding:10px 12px; background:#FBF8F0; border-left:3px solid var(--gold);
           display:flex; gap:10px; align-items:baseline; }}
  .note span {{ flex:none; font-size:12px; letter-spacing:.16em; font-weight:700; color:var(--gold); }}
  .note p {{ margin:0; font-size:15px; line-height:1.6; color:var(--ink); }}
  .note b {{ color:var(--seal); font-weight:700; }}

  footer {{ margin-top:52px; padding-top:20px; border-top:1px solid var(--line); display:flex; gap:12px;
            align-items:baseline; flex-wrap:wrap; font-size:15px; color:var(--sub); line-height:1.7; }}
  footer span {{ color:var(--gold); font-weight:700; letter-spacing:.2em; font-size:13px; }}
  .copyright {{ margin:28px 0 0; font-size:13px; letter-spacing:.08em; color:var(--sub); }}

  @media print {{
    body {{ background:#fff; }}
    .wrap {{ padding:0; max-width:none; }}
    .grid {{ grid-template-columns:repeat(3,1fr); gap:20px; }}
    .step {{ break-inside:avoid; box-shadow:none; }}
  }}
</style>
</head>
<body>
  <div class="wrap">
    <header>
      <p class="eyebrow">{C.EYEBROW}</p>
      <h1>{C.TITLE}　<em>{C.TITLE_SUFFIX}</em></h1>
      <p class="lede">{C.LEDE}</p>
      <div class="key"><span>關鍵</span><p>{C.KEY}</p></div>
    </header>

    <div class="grid">
{chr(10).join(cards)}
    </div>

    <footer>
      <span>提醒</span>
      <p style="margin:0;">{C.FOOTER}</p>
    </footer>
    <p class="copyright">{C.COPYRIGHT}</p>
  </div>
{STEP_TRACKING_JS}
</body>
</html>
"""

out = os.path.join(GDIR, "index.html")
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB")
