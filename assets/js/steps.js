(function () {
  var GUIDE = document.documentElement.getAttribute('data-guide') || 'unknown';
  var DWELL = 1000, DONE_DWELL = 3000, seen = {}, finished = false;
  function ga(name, params) {
    if (typeof gtag === 'function') gtag('event', name, params);
    if (typeof clarity === 'function') clarity('event', params.step ? name + '_' + params.step : name);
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
  var rail = document.querySelector('.rail');
  if (rail) {
    var ticks = [].slice.call(rail.children);
    new IntersectionObserver(function (es) { rail.classList.toggle('on', es[0].isIntersecting); })
      .observe(document.querySelector('.steps'));
    var queued = false, shown = 0;
    function mark() {
      queued = false;
      var now = 0, y = window.innerHeight * 0.4;
      cards.forEach(function (c, i) { if (c.getBoundingClientRect().top <= y) now = i + 1; });
      if (now === shown) return;
      shown = now;
      ticks.forEach(function (t, i) { t.className = i + 1 < now ? 'done' : (i + 1 === now ? 'now' : ''); });
    }
    window.addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(mark); } }, { passive: true });
    mark();
  }
  var timers = {}, done;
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
      if (Number(n) === cards.length && !finished) {
        if (e.isIntersecting) {
          done = setTimeout(function () { finished = true; ga('guide_complete', { guide: GUIDE }); }, DONE_DWELL);
        } else {
          clearTimeout(done);
        }
      }
    });
  }, { threshold: 0.5 });
  cards.forEach(function (c) { io.observe(c); });
})();
