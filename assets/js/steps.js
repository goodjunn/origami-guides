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
