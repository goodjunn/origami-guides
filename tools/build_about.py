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

# 聯絡管道：有 LINE 官方帳號連結就用 LINE，否則退回 GitHub Issues（都不公開個人信箱）。
LINE_URL = "https://line.me/R/ti/p/%40002upmok"   # LINE 官方帳號的加入好友連結（例如 https://lin.ee/xxxx）；填入後優先使用
CONTACT_URL, CONTACT_LABEL = (LINE_URL, "加入 LINE 官方帳號") if LINE_URL else (
    "https://github.com/goodjunn/origami-guides/issues/new", "透過 GitHub 留言聯繫")

# (小標, 段落們)
SECTIONS = [
    ("緣起", [
        "家中辦理喪事期間，需要親手折蓮花、紙鞋子與紙衣服。網路上的教學雖然不少，卻分散各處、說法不一，許多關鍵細節也常被略過。",
        "當時一面摸索、一面動手，也把反覆確認過的折法逐一記錄下來。後來將這些紀錄整理成圖文步驟，分享給同樣需要的人，就成了現在的網站。",
    ]),
    ("適用對象", [
        "適合正在辦理喪事、需要親手折紙的家屬，也適合每年籌備普渡的宮廟義工。無論是第一次動手，或是要帶著新夥伴一起完成，都能依循同一份圖解，一步一步慢慢折。",
    ]),
    ("內容範圍", [
        "本網站僅示範摺紙的方法與步驟，不涉及宗教儀式或習俗說明。各地做法不同，請依家中習慣或所屬信仰安排。",
    ]),
    ("使用說明", [
        "若這些圖解對您有幫助，歡迎將網站連結分享給需要的人。網站上的照片、圖解與文字，著作權屬 Jüniuz Lab 所有；如需轉載、重製或其他用途，請先與我聯繫。",
    ]),
    ("合作與聯繫", [
        "如果您經營相關的網站或社群，希望合作、引用內容，或對圖解有任何建議，都很歡迎與我聯繫。",
        f'<a class="contact" href="{CONTACT_URL}" rel="noopener">{CONTACT_LABEL} →</a>',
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
