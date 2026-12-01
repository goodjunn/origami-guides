# -*- coding: utf-8 -*-
"""產生關於頁：python3 tools/build_about.py　輸出 about/index.html
文案集中在下方 SECTIONS，改字只要改這裡。注意：不寫宮廟名稱、地點，也不提資訊來源的個人。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analytics import snippet
from seo import ABOUT_META, head_tags
from theme import ADOBE_FONTS, FONTS, css, nav

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COPYRIGHT = "© 2026 Jüniuz Lab"

LEAD = "往生摺紙的圖解教學。每一步一張照片、一句說明，看圖就能折。"

# (小標, 段落們)
SECTIONS = [
    ("緣起", [
        "家裡辦喪事時，需要自己動手折蓮花、紙鞋子和紙衣服。網路上的教學很多，卻分散在各處，說法也不一致，關鍵的細節常常一筆帶過。",
        "當時一邊摸索一邊折，也把確認過的折法記錄下來。這個網站就是那些紀錄的整理。",
    ]),
    ("給誰用", [
        "給正在辦喪事、需要自己動手折的家屬，也給每年準備普渡的宮廟義工。不論是第一次折，還是要帶新加入的人一起折，都可以照著同一份圖解做。",
    ]),
    ("只教怎麼折", [
        "本網站僅示範摺紙的方法與步驟，不涉及宗教儀式或習俗說明。各地做法不同，請依家中習慣或所屬信仰安排。",
    ]),
    ("分享與使用", [
        "歡迎把網站連結分享給需要的人。網站上的照片、圖解與文字，著作權屬 Jüniuz Lab 所有，未經同意請勿轉載、重製或用於商業用途。",
    ]),
]

body = "".join(
    f'\n      <section><h2>{title}</h2><div>' + "".join(f"<p>{p}</p>" for p in paras) + "</div></section>"
    for title, paras in SECTIONS)

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_tags(ABOUT_META, "about/", "website", image="home")}
{FONTS}
{ADOBE_FONTS}
{snippet("../")}
<style>
{css("theme", "about")}</style>
</head>
<body>
  <div class="wrap about">
    {nav("../", "關於")}
    <header class="intro">
      <h1>關於紙引・手帖</h1>
      <p class="lead">{LEAD}</p>
    </header>
    <main>{body}
    </main>
    <footer class="site"><p>{COPYRIGHT}</p></footer>
  </div>
</body>
</html>
"""

out_dir = os.path.join(ROOT, "about")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "index.html")
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB")
