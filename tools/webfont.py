# -*- coding: utf-8 -*-
"""把「凝書體 creamfont」裁成只含頁面用字的 woff2。
字型原檔不在 repo 裡，預設讀 ~/Library/Fonts/creamfont-3.4.otf，可用環境變數 CREAMFONT 指定。
找不到原檔、或沒安裝 fonttools / brotli 時只印出提示，頁面會退回系統襯線字。"""
import os, re

SRC = os.environ.get("CREAMFONT", os.path.expanduser("~/Library/Fonts/creamfont-3.4.otf"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "fonts", "creamfont-subset.woff2")


def page_chars(html):
    body = re.sub(r"<(script|style)\b.*?</\1>", "", html, flags=re.S)
    text = re.sub(r"<[^>]+>", "", body)
    return "".join(sorted(set(text) | {chr(c) for c in range(0x20, 0x7F)}))


def subset_for(html):
    try:
        from fontTools import subset
    except ImportError:
        print("略過字型裁切：請先 pip install fonttools brotli"); return
    if not os.path.exists(SRC):
        print("略過字型裁切：找不到", SRC); return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]; opts.name_IDs = ["*"]
    font = subset.load_font(SRC, opts)
    sub = subset.Subsetter(opts); sub.populate(text=page_chars(html)); sub.subset(font)
    subset.save_font(font, OUT, opts)
    print(OUT, os.path.getsize(OUT) // 1024, "KB")
