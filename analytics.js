/* 共用追蹤腳本：Google Analytics + Microsoft Clarity + 滾動深度追蹤
   所有頁面共用同一份設定，之後只需要維護這一個檔案。 */
(function () {
  // 本機預覽與直接開檔不送任何追蹤資料
  if (location.protocol === 'file:' || /^(localhost|127\.|\[::1\])/.test(location.hostname)) return;

  var GA_ID = 'G-K96MZD53ZZ';
  var CLARITY_ID = 'xtlituu58e';

  // --- Google Analytics (gtag.js) ---
  var gaScript = document.createElement('script');
  gaScript.async = true;
  gaScript.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
  document.head.appendChild(gaScript);

  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', GA_ID);

  // --- Microsoft Clarity ---
  (function (c, l, a, r, i, t, y) {
    c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
    t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
    y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
  })(window, document, 'clarity', 'script', CLARITY_ID);

  // --- 滾動深度追蹤 (25% / 50% / 75% / 100%) ---
  var thresholds = [25, 50, 75, 100];
  var fired = {};
  function trackScroll() {
    var docHeight = document.documentElement.scrollHeight - window.innerHeight;
    if (docHeight <= 0) return;
    var scrollTop = window.scrollY || document.documentElement.scrollTop;
    var pct = Math.round((scrollTop / docHeight) * 100);
    thresholds.forEach(function (t) {
      if (pct >= t && !fired[t]) {
        fired[t] = true;
        var section = /\/(about|pudu)\/(index\.html)?$/.exec(location.pathname);
        var guide = document.documentElement.getAttribute('data-guide') || (section ? section[1] : 'home');
        if (typeof gtag === 'function') {
          gtag('event', 'scroll_depth', { guide: guide, percent: t });
        }
        if (typeof clarity === 'function') {
          clarity('event', 'scroll_' + t);
        }
      }
    });
  }
  window.addEventListener('scroll', trackScroll, { passive: true });
})();
