# -*- coding: utf-8 -*-
"""共用追蹤碼注入。GA4 / Clarity 的 ID 寫在網站根目錄的 analytics.js，換 ID 改那個檔案。"""

def snippet(prefix=""):
    """載入共用的 analytics.js（GA4 + Clarity + 滾動深度）。prefix 為頁面到網站根目錄的相對路徑。"""
    return (f'<!-- Analytics: Google Analytics + Microsoft Clarity + 滾動深度追蹤（共用檔案） -->\n'
            f'<script src="{prefix}analytics.js"></script>')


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
