# -*- coding: utf-8 -*-
"""產生 LINE / FB 分享預覽圖（1200×630）：python3 tools/build_og.py
首頁讀 build_index.META，每篇教學讀 content_<slug>.META，輸出到 og/<名稱>.jpg。
字放大、留在左半邊，LINE 的小縮圖也看得清楚。"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from seo import HOME_META, SITE_NAME

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "og")
W, H = 1200, 630
# 色彩方案 A「和紙茶韻」：底色雁皮紙白、內文濃墨灰、次要文字、重點色陶紅、主色焙茶暖棕、主色文字用
GROUND, INK, SUB, ACCENT, PRIMARY, PRIMARY_D = (247, 245, 240), (62, 58, 54), (92, 88, 84), (184, 107, 82), (140, 122, 107), (95, 84, 71)
SERIF = ("/System/Library/Fonts/Supplemental/Songti.ttc", 1)   # 宋體-繁 粗體
SANS = ("/System/Library/Fonts/STHeiti Medium.ttc", 0)


def font(spec, size):
    return ImageFont.truetype(spec[0], size, index=spec[1])


def fit(d, text, spec, size, maxw):
    """字太長時縮小到放得下。"""
    while size > 40 and d.textlength(text, font=font(spec, size)) > maxw:
        size -= 4
    return font(spec, size)


def dotted(d, x, y, text, f, fill, gap):
    """系統的宋體、黑體都沒有「・」字形，分隔點改用畫的。"""
    parts = text.split("・")
    top, bot = d.textbbox((0, y), parts[0], font=f)[1::2]
    cy = (top + bot) / 2  # 依實際字高置中
    for k, p in enumerate(parts):
        if k:
            d.ellipse([x + gap / 2 - 4, cy - 4, x + gap / 2 + 4, cy + 4], fill=PRIMARY)
            x += gap
        d.text((x, y), p, font=f, fill=fill)
        x += d.textlength(p, font=f)


def render(name, heading, sub, photo_path):
    im = Image.new("RGB", (W, H), GROUND)
    ph = Image.open(photo_path).convert("RGB").resize((H, H), Image.LANCZOS)
    im.paste(ph, (W - H, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 14, H], fill=ACCENT)
    x, maxw = 72, W - H - 72 - 40
    fh = fit(d, heading, SERIF, 84, maxw)
    d.text((x, 200), heading, font=fh, fill=INK)
    d.rectangle([x, 330, x + 72, 336], fill=PRIMARY)
    dotted(d, x, 370, sub, fit(d, sub.replace("・", "  "), SANS, 40, maxw), SUB, 44)
    dotted(d, x, H - 92, SITE_NAME, font(SERIF, 34), PRIMARY_D, 30)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, name + ".jpg")
    im.save(out, "JPEG", quality=86, optimize=True)
    print(out, os.path.getsize(out) // 1024, "KB")


# 首頁
gslug, gfn = HOME_META["og_photo"]
render("home", HOME_META["og_heading"], HOME_META["og_sub"], os.path.join(ROOT, "guides", gslug, "images", gfn))

# 每篇教學
for fn in sorted(os.listdir(os.path.join(ROOT, "tools"))):
    if fn.startswith("content_") and fn.endswith(".py"):
        C = importlib.import_module(fn[:-3])
        m = C.META
        render(C.SLUG, m["og_heading"], m["og_sub"], os.path.join(ROOT, "guides", C.SLUG, "images", m["og_photo"]))
