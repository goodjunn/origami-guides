(function () {
  [].slice.call(document.querySelectorAll('.card[data-guide]')).forEach(function (a) {
    a.addEventListener('click', function () {
      if (typeof gtag === 'function') gtag('event', 'guide_open', { guide: a.dataset.guide });
      if (typeof clarity === 'function') clarity('event', 'guide_open_' + a.dataset.guide);
    });
  });
})();
