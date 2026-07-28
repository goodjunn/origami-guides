# -*- coding: utf-8 -*-
"""產生 A4 列印版：python3 tools/build_pdf.py lotus-shoe"""
import importlib, math, os, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
SLUG = sys.argv[1] if len(sys.argv) > 1 else "lotus-shoe"
C = importlib.import_module("content_" + SLUG.replace("-", "_"))
GDIR = os.path.join(ROOT, "guides", SLUG)

W, H, M = 1240, 1754, 90                      # A4 @150dpi
INK, SUB, SEAL, GOLD, LINE = (34, 30, 26), (110, 102, 92), (183, 48, 43), (200, 155, 51), (220, 215, 204)
TAG_BG, TAG_LINE, TAG_INK, NOTE_BG = (251, 243, 222), (231, 214, 166), (138, 107, 20), (251, 248, 240)
ARROW = (226, 59, 46)
FONTS = "/usr/share/fonts/opentype/noto/"
SERIF_B, SANS_R, SANS_B = FONTS + "NotoSerifCJK-Bold.ttc", FONTS + "NotoSansCJK-Regular.ttc", FONTS + "NotoSansCJK-Bold.ttc"
IDX = 2  # Traditional Chinese


def f(path, size):
    return ImageFont.truetype(path, size, index=IDX)


def plain(t):
    return re.sub(r"<[^>]+>", "", t)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for ch in text:
        if d.textlength(cur + ch, font=font) > maxw and cur:
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


COLW = (W - 2 * M - 2 * 30) // 3


def card_height(d, n):
    _, desc = C.STEPS[n - 1]
    h = COLW + 16 + 46 + 32 * len(wrap(d, desc, f(SANS_R, 23), COLW))
    if n in C.NOTES:
        h += 6 + 18 + 29 * len(wrap(d, plain(C.NOTES[n]), f(SANS_R, 21), COLW - 24))
    return h


def draw_row(page, d, nums, y):
    for k, n in enumerate(nums):
        draw_card(page, d, n, M + k * (COLW + 30), y)
    return y + max(card_height(d, n) for n in nums) + 26


def bezier(p0, p1, p2, n=48):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])
            for t in (i / n for i in range(n + 1))]


def draw_arrows(d, i, x, y):
    for p0, p1, p2 in C.ARROWS.get(i, []):
        pts = [(x + px / 100 * COLW, y + py / 100 * COLW) for px, py in bezier(p0, p1, p2)]
        d.line(pts, fill=(255, 255, 255), width=9, joint="curve")
        d.line(pts, fill=ARROW, width=5, joint="curve")
        (x1, y1), (x2, y2) = pts[-6], pts[-1]
        a = math.atan2(y2 - y1, x2 - x1); L, Wg = 26, 10
        d.polygon([(x2 + 5 * math.cos(a), y2 + 5 * math.sin(a)),
                   (x2 - L * math.cos(a) + Wg * math.sin(a), y2 - L * math.sin(a) - Wg * math.cos(a)),
                   (x2 - L * math.cos(a) - Wg * math.sin(a), y2 - L * math.sin(a) + Wg * math.cos(a))], fill=ARROW)


def draw_card(page, d, n, x, y):
    title, desc = C.STEPS[n - 1]
    im = Image.open(os.path.join(GDIR, "images", f"step-{n:02d}.jpg")).resize((COLW, COLW), Image.LANCZOS)
    page.paste(im, (x, y))
    draw_arrows(d, n, x, y)
    d.rectangle([x, y, x + COLW, y + COLW], outline=LINE, width=2)

    d.rectangle([x + 14, y + 14, x + 76, y + 76], fill=SEAL)                     # 序號
    fb = f(SANS_B, 36); d.text((x + 45 - d.textlength(str(n), font=fb) / 2, y + 26), str(n), font=fb, fill=(255, 246, 232))

    ty = y + COLW + 16
    ft = f(SERIF_B, 32); d.text((x, ty), title, font=ft, fill=INK)
    if n in C.REPEAT:                                                            # 前後各一次 標記
        tw = d.textlength(title, font=ft); fr = f(SANS_B, 19)
        lw = d.textlength(C.REPEAT_LABEL, font=fr)
        bx, by = x + tw + 12, ty + 6
        d.rounded_rectangle([bx, by, bx + lw + 22, by + 30], radius=15, fill=TAG_BG, outline=TAG_LINE, width=2)
        d.text((bx + 11, by + 4), C.REPEAT_LABEL, font=fr, fill=TAG_INK)
    ty += 46

    fc = f(SANS_R, 23)
    for ln in wrap(d, desc, fc, COLW):
        d.text((x, ty), ln, font=fc, fill=SUB); ty += 32

    if n in C.NOTES:
        fn_ = f(SANS_R, 21)
        lines = wrap(d, plain(C.NOTES[n]), fn_, COLW - 24)
        h = 18 + 29 * len(lines)
        d.rectangle([x, ty + 6, x + COLW, ty + 6 + h], fill=NOTE_BG)
        d.rectangle([x, ty + 6, x + 5, ty + 6 + h], fill=GOLD)
        yy = ty + 15
        for ln in lines:
            d.text((x + 18, yy), ln, font=fn_, fill=INK); yy += 29


def page():
    p = Image.new("RGB", (W, H), (255, 255, 255))
    return p, ImageDraw.Draw(p)


pages = []
p1, d1 = page()
y = M
d1.text((M, y), C.EYEBROW, font=f(SANS_B, 22), fill=SEAL); y += 44
d1.text((M, y), f"{C.TITLE}　{C.TITLE_SUFFIX}", font=f(SERIF_B, 62), fill=INK); y += 92
d1.line([M, y, W - M, y], fill=INK, width=3); y += 26
fl = f(SANS_R, 25)
for ln in wrap(d1, C.LEDE, fl, W - 2 * M):
    d1.text((M, y), ln, font=fl, fill=SUB); y += 36
y += 14
klines = wrap(d1, plain(C.KEY), fl, W - 2 * M - 150)
kh = 30 + 36 * len(klines)
d1.rectangle([M, y, W - M, y + kh], fill=NOTE_BG); d1.rectangle([M, y, M + 8, y + kh], fill=GOLD)
d1.text((M + 30, y + 18), "關鍵", font=f(SANS_B, 22), fill=GOLD)
ky = y + 15
for ln in klines:
    d1.text((M + 120, ky), ln, font=fl, fill=INK); ky += 36
y += kh + 44
y = draw_row(p1, d1, [1, 2, 3], y)
y = draw_row(p1, d1, [4, 5, 6], y)
print("page1 bottom", y, "limit", H - M)
pages.append(p1)

p2, d2 = page()
y = M
y = draw_row(p2, d2, [7, 8, 9], y)
y = draw_row(p2, d2, [10, 11], y)
fy = y - 20
d2.line([M, fy, W - M, fy], fill=LINE, width=2); fy += 24
d2.text((M, fy), "提醒", font=f(SANS_B, 22), fill=GOLD)
ty = fy - 3
for ln in wrap(d2, C.FOOTER, fl, W - 2 * M - 130):
    d2.text((M + 110, ty), ln, font=fl, fill=SUB); ty += 36
d2.text((M, ty + 18), C.COPYRIGHT, font=f(SANS_R, 21), fill=SUB)
pages.append(p2)

out = os.path.join(GDIR, "steps.pdf")
pages[0].save(out, save_all=True, append_images=pages[1:], resolution=150.0)
print(out, os.path.getsize(out) // 1024, "KB")
