(function () {
  if (location.protocol === 'file:' || /^(localhost|127\.|\[::1\])/.test(location.hostname)) return;
  var GA_ID = 'G-K96MZD53ZZ';
  var CLARITY_ID = 'xtlituu58e';
  var gaScript = document.createElement('script');
  gaScript.async = true;
  gaScript.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
  document.head.appendChild(gaScript);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', GA_ID);
  (function (c, l, a, r, i, t, y) {
    c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
    t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
    y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
  })(window, document, 'clarity', 'script', CLARITY_ID);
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
