# -*- coding: utf-8 -*-
"""共用的 SEO / 社群分享標籤。首頁與每篇教學的文案寫在各自的 META，這裡只負責組成 <head> 標籤。"""
from html import escape

SITE = "https://goodjunn.github.io/origami-guides/"
SITE_NAME = "紙引・手帖"  # 網站品牌名：LINE / FB 分享預覽與分享圖都用這個
THEME = "#F7F5F0"  # 手機瀏覽器網址列顏色：色彩方案 A 底色

# 首頁的搜尋結果與分享預覽文案；新增教學上線後記得更新 description 的「目前收錄」
HOME_META = {
    "title": "往生折紙教學｜蓮花紙折法一步一圖",
    "description": "喪事期間家屬自己折的往生摺紙圖解，每步一張照片、一句說明，看圖就能折。目前收錄蓮花鞋，持續新增蓮花 18 張與紙衣服。",
    "og_title": "往生折紙教學｜蓮花紙折法一步一圖",
    "og_description": "每步一張照片、一句說明，看圖就能折。",
    "og_image_alt": "往生折紙教學：蓮花紙折法一步一圖",
    # OG 分享圖上的文字與照片（guides/<slug>/images/<檔名>）
    "og_heading": "往生折紙教學",
    "og_sub": "蓮花紙折法・一步一圖",
    "og_photo": ("lotus-shoe", "step-11.jpg"),
}


GSC_VERIFY = "3aVAuhxIKJBMMQ7MqWW7q2LMn6Ofbdxq_z2Zfqei2CI"  # Search Console 擁有權驗證，只放首頁


def head_tags(m, path, og_type, image=None):
    """m：含 title / description / og_title / og_description / og_image_alt 的 dict。
    path：相對於網站根目錄的路徑，首頁為 ""，教學頁為 "guides/<slug>/"。"""
    url = SITE + path
    img = SITE + "og/" + (image or (path.strip("/").split("/")[-1] if path else "home")) + ".jpg"
    e = lambda s: escape(s, quote=True)
    verify = f'\n<meta name="google-site-verification" content="{GSC_VERIFY}">' if not path else ""
    return f"""<title>{e(m["title"])}</title>
<meta name="description" content="{e(m["description"])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="{THEME}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{e(m["og_title"])}">
<meta property="og:description" content="{e(m["og_description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(m["og_image_alt"])}">
<meta name="twitter:card" content="summary_large_image">{verify}"""


# 關於頁：分享圖沿用首頁的 og/home.jpg
ABOUT_META = {
    "title": "關於紙引・手帖｜往生折紙教學的緣起",
    "description": "紙引・手帖整理往生摺紙的圖解教學，每一步一張照片、一句說明，給需要自己動手折的家屬與宮廟義工。",
    "og_title": "關於紙引・手帖",
    "og_description": "往生摺紙圖解教學的緣起與使用說明。",
    "og_image_alt": "往生折紙教學：蓮花紙折法一步一圖",
}
