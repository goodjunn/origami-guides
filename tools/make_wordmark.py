# -*- coding: utf-8 -*-
"""產生摺紙感的 ORIGAMI 字標（參考圖 1 的概念）：每個字母由折角直線組成，
相鄰線段交替三種明度，交疊處像紙帶折過去的深淺。輸出 assets/wordmark.svg。"""
import os
T = ["#8C7A6B", "#AC9F94", "#6D5F53"]   # 焙茶暖棕（色彩方案 A 主色）的三個明度：中、亮、暗
W = 11                                    # 紙帶寬
a, b = W / 2, 60 - W / 2                  # 字母中線的上下界
L = {  # 每個字母是一串折線（中線座標，字母寬 40）
 "O": [[(14,a),(26,a),(34,16),(34,b-10),(26,b),(14,b),(6,b-10),(6,16),(14,a)]],
 "R": [[(6,b),(6,a),(28,a),(35,14),(35,24),(28,32),(6,32)], [(20,32),(35,b)]],
 "I": [[(20,a),(20,b)]],
 "G": [[(34,16),(26,a),(14,a),(6,16),(6,b-10),(14,b),(26,b),(34,b-10),(34,34),(21,34)]],
 "A": [[(5,b),(20,a),(35,b)], [(12,40),(28,40)]],
 "M": [[(6,b),(6,a),(20,34),(34,a),(34,b)]],
}
word, x, gap, k, out = "ORIGAMI", 0, 20, 0, []
pt = lambda p, x: f"{x+p[0]:.1f},{p[1]:.1f}"
for ch in word:
    for line in L[ch]:
        # 先整條折線用同一色畫出（轉角接合乾淨），再把偶數段用另一個明度蓋上去；
        # 這些線段是平頭，轉角處會留下底色的小三角，看起來就像紙帶在轉角折過去。
        out.append(f'<polyline points="{" ".join(pt(p, x) for p in line)}" stroke="{T[0]}" stroke-linejoin="miter" stroke-miterlimit="10"/>')
        for i, (p, q) in enumerate(zip(line, line[1:])):
            if i % 2:
                out.append(f'<line x1="{x+p[0]:.1f}" y1="{p[1]:.1f}" x2="{x+q[0]:.1f}" y2="{q[1]:.1f}" stroke="{T[1 + (k % 2) * 1]}" stroke-linecap="butt"/>')
                k += 1
    x += 40 + gap
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 {x-gap+4} 64" role="img" aria-label="ORIGAMI">'
       f'<g stroke-width="{W}" stroke-linecap="butt" fill="none">' + "".join(out) + '</g></svg>')
open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "wordmark.svg"), "w", encoding="utf-8").write(svg); print(len(svg), "bytes")
