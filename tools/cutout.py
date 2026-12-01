# -*- coding: utf-8 -*-
"""示意用去背：依色彩範圍從成品照片切出主體，輸出透明 PNG。正式版建議用修圖軟體手動去背。"""
import cv2, numpy as np, sys
src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src); h, w = im.shape[:2]
# 成品是黃／紅色紙、背景是低彩度的灰紫色 → 用色彩範圍取主體，比 GrabCut 乾淨
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
hh, ss, vv = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
warm = ((hh <= 38) | (hh >= 165)) & (ss >= 55) & (vv >= 70)
mk = (warm.astype(np.uint8)) * 255
mk = cv2.morphologyEx(mk, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(mk)
if n > 1:
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); mk = np.where(lab == big, 255, 0).astype(np.uint8)
ff = mk.copy(); cv2.floodFill(ff, None, (0, 0), 255); mk = mk | cv2.bitwise_not(ff)  # 填補內部破洞
mk = cv2.morphologyEx(mk, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
# 邊緣先大幅模糊再用 S 形曲線收緊：去掉鋸齒，保留 2px 左右的柔邊
mk = cv2.GaussianBlur(mk, (0, 0), 4).astype(np.float32) / 255
mk = np.clip((mk - .5) * 4 + .5, 0, 1)
mk = (cv2.GaussianBlur(mk, (0, 0), .8) * 255).astype(np.uint8)
ys, xs = np.where(mk > 10); pad = 12
y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
rgba = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); rgba[:, :, 3] = mk
crop = rgba[y0:y1, x0:x1]
if crop.shape[1] > 640: crop = cv2.resize(crop, (640, round(crop.shape[0] * 640 / crop.shape[1])), interpolation=cv2.INTER_AREA)
cv2.imwrite(out, crop); print(out, crop.shape)
