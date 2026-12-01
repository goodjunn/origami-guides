# -*- coding: utf-8 -*-
"""產生單一檔案的教學頁：python3 tools/build_html.py lotus-shoe"""
import base64, importlib, io, os, sys
from PIL import Image
from analytics import snippet, STEP_TRACKING_JS
from seo import head_tags
from theme import ADOBE_FONTS, FONTS, css

ACCENT = "#B86B52"  # 色彩方案 A 重點色・枯山水陶紅：照片上的箭頭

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
              <path d="M0,0 L5,3 L0,6 Z" fill="{ACCENT}"/></marker></defs>
            <g fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".8">{paths}</g>
            <g fill="none" stroke="{ACCENT}" stroke-width="2.1" stroke-linecap="round" marker-end="url(#ah{i})">{paths}</g>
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

lede = f'<p class="lede">{C.LEDE}</p>' if C.LEDE else ""
# 全站固定的閱讀說明：每篇教學都一樣，放在步驟區塊的標題列，不寫進各教學的內容檔
STEPS_NOTE = "照片是每一步完成後的樣子。"
# 概要：步數與準備材料放在同一張規格表，格式一致。短的項目並排，長的項目（如紙張說明）獨占一列
facts = [("步驟", f"共 {len(C.STEPS)} 步")] + [(k, v) for k, v in getattr(C, "MATERIALS", []) if v]
facts.sort(key=lambda kv: len(kv[1]) > 20)
wide = lambda v: ' class="wide"' if len(v) > 20 else ""
rows = "".join(f"<div{wide(v)}><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
specs = f'\n      <dl class="specs" aria-label="概要與準備材料">{rows}</dl>'

html = f"""<!DOCTYPE html>
<html lang="zh-Hant" data-guide="{C.SLUG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_tags(C.META, f"guides/{C.SLUG}/", "article")}
{FONTS}
{ADOBE_FONTS}
{snippet("../../")}
<style>
{css("theme", "guide")}</style>
</head>
<body>
  <div class="wrap guide">
    <div class="top"><a class="brand" href="../../">紙引・手帖</a><a class="back" href="../../">← 全部教學</a></div>
    <header class="intro">
      <h1>{C.TITLE}</h1>
      {lede}{specs}
      <div class="key"><span>關鍵</span><p>{C.KEY}</p></div>
    </header>

    <div class="steps-head"><h2>開始折</h2><p>{STEPS_NOTE}</p></div>
    <main class="steps">
{chr(10).join(cards)}
    </main>

    <footer class="remind"><span>提醒</span><p>{C.FOOTER}</p></footer>
    <footer class="site"><p>{C.COPYRIGHT}</p></footer>
  </div>
{STEP_TRACKING_JS}
</body>
</html>
"""

out = os.path.join(GDIR, "index.html")
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB")
