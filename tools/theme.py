# -*- coding: utf-8 -*-
"""全站共用的字型載入碼與樣式。首頁（build_index.py）與教學頁（build_html.py）都從這裡取用。"""
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))


def css(*names):
    """依序讀入 tools/<名稱>.css，內嵌進頁面。"""
    return "\n".join(open(os.path.join(TOOLS, n + ".css"), encoding="utf-8").read() for n in names)


# Adobe Fonts（Typekit）套件 rku1ksv：source-han-serif-tc（思源宋體，400/500/600/700）與 fz-shu-song-gb18030。套件設為動態子集，必須用 JS 載入碼。
ADOBE_FONTS = """<script>
  (function(d) {
    var config = {
      kitId: 'rku1ksv',
      scriptTimeout: 3000,
      async: true
    },
    h=d.documentElement,t=setTimeout(function(){h.className=h.className.replace(/\\bwf-loading\\b/g,"")+" wf-inactive";},config.scriptTimeout),tk=d.createElement("script"),f=false,s=d.getElementsByTagName("script")[0],a;h.className+=" wf-loading";tk.src='https://use.typekit.net/'+config.kitId+'.js';tk.async=true;tk.onload=tk.onreadystatechange=function(){a=this.readyState;if(f||a&&a!="complete"&&a!="loaded")return;f=true;clearTimeout(t);try{Typekit.load(config)}catch(e){}};s.parentNode.insertBefore(tk,s)
  })(document);
</script>"""
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500&family=Noto+Serif+TC:wght@400&display=swap" rel="stylesheet">')
