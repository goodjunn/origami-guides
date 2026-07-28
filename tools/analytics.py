# -*- coding: utf-8 -*-
"""共用追蹤碼。首頁與各教學頁都由這裡注入，換 ID 只需改這一個檔案。"""

GA_ID = "G-K96MZD53ZZ"
CLARITY_ID = "xtlituu58e"

SNIPPET = f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_ID}');
</script>
<!-- Microsoft Clarity -->
<script type="text/javascript">
  (function(c,l,a,r,i,t,y){{
    c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};
    t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
    y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
  }})(window, document, "clarity", "script", "{CLARITY_ID}");
</script>"""


# 步驟卡片追蹤：進入視窗滿 1 秒送出 step_view，點擊送出 step_click。
# GA4 與 Clarity 都在載入失敗時安靜跳過，不影響頁面。
STEP_TRACKING_JS = """<script>
(function () {
  var GUIDE = document.documentElement.getAttribute('data-guide') || 'unknown';
  var DWELL = 1000, seen = {};

  function ga(name, params) {
    if (typeof gtag === 'function') gtag('event', name, params);
    if (typeof clarity === 'function') clarity('event', name + '_' + params.step);
  }

  var cards = [].slice.call(document.querySelectorAll('.step[data-step]'));

  cards.forEach(function (card) {
    card.addEventListener('click', function () {
      ga('step_click', {
        guide: GUIDE,
        step: Number(card.dataset.step),
        step_title: card.dataset.title
      });
    });
  });

  if (!('IntersectionObserver' in window)) return;
  var timers = {};
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var n = e.target.dataset.step;
      if (e.isIntersecting && !seen[n]) {
        timers[n] = setTimeout(function () {
          seen[n] = 1;
          ga('step_view', {
            guide: GUIDE,
            step: Number(n),
            step_title: e.target.dataset.title
          });
        }, DWELL);
      } else {
        clearTimeout(timers[n]);
      }
    });
  }, { threshold: 0.5 });
  cards.forEach(function (c) { io.observe(c); });
})();
</script>"""

# 首頁：點擊教學卡片
INDEX_TRACKING_JS = """<script>
(function () {
  [].slice.call(document.querySelectorAll('.card[data-guide]')).forEach(function (a) {
    a.addEventListener('click', function () {
      if (typeof gtag === 'function') gtag('event', 'guide_open', { guide: a.dataset.guide });
      if (typeof clarity === 'function') clarity('event', 'guide_open_' + a.dataset.guide);
    });
  });
})();
</script>"""
