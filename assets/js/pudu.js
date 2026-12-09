window.PUDU = {"dates": "https://docs.google.com/spreadsheets/d/e/2PACX-1vQeiThYtfk4p_kj4gUsKGKhkOp9hWZ6xKpP-dmhwdNplOCEUTqz92Af0TGK43Ag4im5BFTE2M0HW2-t/pub?single=true&output=csv&gid=0", "counts": "https://docs.google.com/spreadsheets/d/e/2PACX-1vQeiThYtfk4p_kj4gUsKGKhkOp9hWZ6xKpP-dmhwdNplOCEUTqz92Af0TGK43Ag4im5BFTE2M0HW2-t/pub?single=true&output=csv&gid=3"};
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var stage = $('stage'), CACHE = 'pudu-cache-v1', STALE = 5 * 60 * 1000;
  var data = null, loadedAt = 0, okAt = 0, view = '', clock = null, failed = false;
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function parseCSV(text) {
    var rows = [], row = [], cell = '', q = false;
    for (var i = 0; i < text.length; i++) {
      var c = text[i];
      if (q) {
        if (c !== '"') cell += c;
        else if (text[i + 1] === '"') { cell += '"'; i++; }
        else q = false;
      } else if (c === '"') q = true;
      else if (c === ',') { row.push(cell); cell = ''; }
      else if (c === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
      else if (c !== '\r') cell += c;
    }
    if (cell || row.length) { row.push(cell); rows.push(row); }
    return rows;
  }
  function records(text, fields) {
    var rows = parseCSV(text), head = (rows.shift() || []).map(function (h) { return h.trim(); });
    var at = {};
    Object.keys(fields).forEach(function (k) {
      at[k] = -1;
      head.forEach(function (h, i) { if (at[k] < 0 && h.indexOf(fields[k]) === 0) at[k] = i; });
    });
    if (at.year < 0) throw new Error('unexpected sheet');
    return rows.map(function (r) {
      var o = {};
      Object.keys(at).forEach(function (k) { o[k] = at[k] < 0 ? '' : (r[at[k]] || '').trim(); });
      return o;
    }).filter(function (o) { return /^\d{4}$/.test(o.year); });
  }
  function tallies(text) {
    var rows = parseCSV(text), head = (rows.shift() || []).map(function (h) { return h.trim(); });
    var yearAt = head.indexOf('年度'), kindAt = head.indexOf('內容'), dateAt = head.indexOf('更新日期');
    if (yearAt < 0 || kindAt < 0) throw new Error('unexpected sheet');
    var cols = [], by = {}, list = [];
    head.forEach(function (h, i) {
      var m = /^(.+?)\s*[（(](.+?)[）)]$/.exec(h);
      if (m) cols.push({ at: i, item: m[1], unit: m[2] });
    });
    rows.forEach(function (r) {
      var year = (r[yearAt] || '').trim(), kind = (r[kindAt] || '').trim();
      var field = kind === '目標' ? 'goal' : kind === '已完成' ? 'done' : '';
      if (!field || !/^\d{4}$/.test(year)) return;
      cols.forEach(function (c) {
        var key = year + '|' + c.item, o = by[key];
        if (!o) list.push(o = by[key] = { year: year, item: c.item, unit: c.unit, done: '', goal: '', updated: '' });
        o[field] = (r[c.at] || '').trim();
        if (field === 'done' && dateAt >= 0) o.updated = (r[dateAt] || '').trim();
      });
    });
    return list;
  }
  function get(url) {
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 8000);
    return fetch(url, { cache: 'no-store', signal: ctl ? ctl.signal : undefined }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).finally(function () { clearTimeout(timer); });
  }
  function load() {
    return Promise.all([get(window.PUDU.dates), get(window.PUDU.counts)]).then(function (t) {
      data = {
        dates: records(t[0], { year: '年度', date: '國曆', lunar: '農曆', end: '結束時間' }),
        counts: tallies(t[1])
      };
      loadedAt = okAt = Date.now(); failed = false;
      try { localStorage.setItem(CACHE, JSON.stringify({ at: okAt, data: data })); } catch (e) {}
      notice('');
      render();
    }).catch(function () {
      loadedAt = Date.now(); failed = true;
      if (data) { setTimeout(load, 60000); renderItems(); return; }
      var old = null;
      try { old = JSON.parse(localStorage.getItem(CACHE)); } catch (e) {}
      if (old && old.data) {
        data = old.data;
        okAt = old.at;
        setTimeout(load, 60000);
        render();
      } else {
        setTimeout(load, 60000);
        $('label').textContent = '暫時讀不到';
        notice('目前讀不到資料，稍後會自動重試。');
      }
    });
  }
  function notice(text) { $('notice').textContent = text; $('notice').hidden = !text; }
  function parseDate(s) {
    var m = /^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})/.exec(s || '');
    if (!m) return null;
    var pad = function (n) { return (n.length < 2 ? '0' : '') + n; };
    var iso = m[1] + '-' + pad(m[2]) + '-' + pad(m[3]);
    var start = Date.parse(iso + 'T00:00:00+08:00');
    return isNaN(start) ? null : { y: +m[1], m: +m[2], d: +m[3], start: start };
  }
  function parseEnd(s, date) {
    var m = /(\d{1,2})[:：](\d{2})/.exec(s || '');
    if (!m) return null;
    var h = +m[1], min = +m[2];
    if (/下午|PM/i.test(s) && h < 12) h += 12;
    if (/上午|AM/i.test(s) && h === 12) h = 0;
    return h < 24 && min < 60 ? { at: date.start + (h * 60 + min) * 60000, label: h + ':' + m[2] } : null;
  }
  var CN = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二'];
  function lunarDay(n) {
    if (n <= 10) return '初' + CN[n];
    if (n < 20) return '十' + CN[n - 10];
    if (n === 20) return '二十';
    if (n < 30) return '廿' + CN[n - 20];
    return '三十';
  }
  function autoLunar(date) {
    try {
      var f = new Intl.DateTimeFormat('zh-TW-u-ca-chinese', { month: 'numeric', day: 'numeric', timeZone: 'Asia/Taipei' });
      if (f.resolvedOptions().calendar !== 'chinese') return '';
      var month = '', day = 0;
      f.formatToParts(new Date(date.start + 12 * 3600000)).forEach(function (p) {
        if (p.type === 'month') month = p.value;
        if (p.type === 'day') day = parseInt(p.value, 10);
      });
      var n = parseInt(month.replace(/\D/g, ''), 10), leap = /閏|闰|bis/.test(month);
      if (!(n >= 1 && n <= 12) || !(day >= 1 && day <= 30)) return '';
      return '農曆' + (leap ? '閏' : '') + (n === 1 ? '正' : CN[n]) + '月' + lunarDay(day);
    } catch (e) { return ''; }
  }
  function digit(v) {
    var n = el('span', 'flip');
    n.dataset.v = v;
    return n;
  }
  function flipTo(n, v) { if (n.dataset.v !== v) n.dataset.v = v; }
  var BURN_DAYS = 100;
  var hero = $('hero');
  var two = function (n) { return (n < 10 ? '0' : '') + n; };
  function group(text) {
    var d = el('div', 'digits');
    text.split('').forEach(function (c) { d.appendChild(digit(c)); });
    d.set = function (v) {
      while (d.children.length < v.length) d.insertBefore(digit('0'), d.firstChild);
      while (d.children.length > v.length) d.removeChild(d.firstChild);
      v.split('').forEach(function (c, i) { flipTo(d.children[i], c); });
    };
    return d;
  }
  function makeClock(target, withDays) {
    function parts() {
      var s = Math.max(0, Math.ceil((target - Date.now()) / 1000));
      var days = withDays ? Math.floor(s / 86400) : 0;
      s -= days * 86400;
      return [two(days), two(Math.floor(s / 3600)), two(Math.floor(s / 60) % 60), two(s % 60)];
    }
    var p = parts(), box = el('div', withDays ? 'count' : 'count today'), hms = el('div', 'hms'), say = el('p', 'vh');
    var groups = [null], dayRow;
    if (withDays) {
      dayRow = el('div', 'days'); groups[0] = group(p[0]);
      dayRow.appendChild(groups[0]); dayRow.appendChild(el('span', '', '天'));
      dayRow.setAttribute('aria-hidden', 'true'); box.appendChild(dayRow);
    }
    ['時', '分', '秒'].forEach(function (label, i) {
      var u = el('div', 'unit'), g = el('div', 'digits');
      g.appendChild(digit(p[i + 1]));
      u.appendChild(g); u.appendChild(el('span', '', label));
      g.set = function (v) { flipTo(g.firstChild, v); }; hms.appendChild(u); groups.push(g);
    });
    hms.setAttribute('aria-hidden', 'true'); box.appendChild(hms); box.appendChild(say);
    box.tick = function () {
      var v = parts();
      groups.forEach(function (g, i) { if (g) g.set(v[i]); });
      if (dayRow) dayRow.classList.toggle('three', v[0].length > 2);
      var text = '剩下 ' + (withDays ? +v[0] + ' 天 ' : '') + +v[1] + ' 小時 ' + +v[2] + ' 分';
      if (say.textContent !== text) say.textContent = text;
    };
    box.tick();
    return box;
  }
  function show(key, nodes, label) {
    view = key; clock = null;
    hero.setAttribute('data-state', key.split('|')[0]);
    stage.textContent = '';
    nodes.forEach(function (n) { stage.appendChild(n); if (n.tick) clock = n; });
    $('label').textContent = label;
  }
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var tipY = 86, burning = false;
  function plume(scale, time) {
    var H = Math.max(60, tipY - 22), N = 40, left = [], right = [];
    for (var i = 0; i <= N; i++) {
      var t = i / N;
      var x = Math.pow(t, 1.25) * (7 * Math.sin(3.4 * t - time * .9) + 2.2 * Math.sin(7.5 * t - time * 1.4));
      var w = scale * (1.9 * Math.min(1, Math.sqrt(t * 14)) + 15 * Math.pow(t, 1.8));
      var y = (-t * H).toFixed(1);
      left.push((x - w).toFixed(2) + ' ' + y); right.unshift((x + w).toFixed(2) + ' ' + y);
    }
    var end = right[0].split(' ')[1];
    return 'M0 2.2 Q' + (-1.4 * scale) + ' 1.6 ' + left.join(' L') + ' Q0 ' + (+end - 12) + ' ' + right.join(' L') + ' Q' + (1.4 * scale) + ' 1.6 0 2.2Z';
  }
  function drawSmoke(time) {
    var d = plume(1, time);
    $('haze').setAttribute('d', d); $('mist').setAttribute('d', d);
    $('core').setAttribute('d', plume(.38, time));
  }
  function incense(length, mode) {
    var base = 266, h = Math.max(8, 180 * length);
    tipY = base - h;
    ['incense', 'grain'].forEach(function (id) { $(id).setAttribute('y', tipY); $(id).setAttribute('height', h); });
    $('tip').setAttribute('transform', 'translate(180 ' + tipY + ')');
    hero.setAttribute('data-incense', mode);
    burning = mode === 'burn';
    if (burning) drawSmoke(performance.now() / 1000);
  }
  var painted = 0;
  (function drift(ms) {
    if (burning && !still && ms - painted > 33) { painted = ms; drawSmoke(ms / 1000); }
    requestAnimationFrame(drift);
  })(0);
  function currentYear() {
    return data.dates.concat(data.counts).reduce(function (max, r) { return Math.max(max, +r.year); }, 0);
  }
  var GAN = '甲乙丙丁戊己庚辛壬癸', ZHI = '子丑寅卯辰巳午未申酉戌亥';
  function showDate(year, date) {
    $('yr').textContent = year || 'Year';
    var seal = document.querySelectorAll('.strip .seal text');
    var gz = year && date ? [GAN[(year - 4) % 10], ZHI[(year - 4) % 12]] : ['歲', '次'];
    seal[0].textContent = gz[0]; seal[1].textContent = gz[1];
    $('mm').textContent = date ? two(date.m) : '月';
    $('dd').textContent = date ? two(date.d) : '日';
    var week = document.querySelector('.s-wk');
    week.textContent = date ? '星期' + '日一二三四五六'[new Date(Date.UTC(date.y, date.m - 1, date.d)).getUTCDay()] : '';
    week.hidden = !date;
  }
  var viewSent = false;
  function renderStage() {
    var year = currentYear();
    var row = data.dates.filter(function (r) { return +r.year === year; }).pop();
    var date = row && parseDate(row.date);
    var now = Date.now(), end = date && parseEnd(row.end, date), state;
    if (!date) state = 'soon';
    else if (now < date.start) state = 'before';
    else if (now >= date.start + 86400000 || (end && now >= end.at)) state = 'over';
    else state = 'today';
    if (!viewSent) {
      viewSent = true;
      var info = { state: state };
      if (state === 'before') info.days_to_event = Math.ceil((date.start - now) / 86400000);
      if (typeof gtag === 'function') gtag('event', 'pudu_view', info);
      if (typeof clarity === 'function') clarity('event', 'pudu_view_' + state);
    }
    if (state === 'soon') incense(1, 'new');
    else if (state === 'before') incense(.3 + .58 * Math.min(1, (date.start - now) / (BURN_DAYS * 86400000)), 'burn');
    else if (state === 'today') {
      var close = end ? end.at : date.start + 86400000;
      incense(.1 + .2 * (close - now) / (close - date.start), 'burn');
    } else incense(0, 'out');
    var key = [state, date && date.start, row && row.lunar, end && end.at, year].join('|');
    if (key === view) { if (clock) clock.tick(); return; }
    showDate(year, date);
    var lunar = date ? (row.lunar ? (row.lunar.indexOf('農曆') === 0 ? row.lunar : '農曆' + row.lunar) : autoLunar(date)) : '農曆日期未定';
    $('lunar').textContent = lunar; $('lunar').hidden = !lunar;
    if (state === 'soon') {
      var soon = el('p', 'big'); soon.appendChild(document.createTextNode('日期未定'));
      show(key, [soon, el('p', 'small', '日期公布後更新')], '下次普渡');
    } else if (state === 'before') show(key, [makeClock(date.start, true)], '離普渡還有');
    else if (state === 'today') {
      var nodes = end ? [el('p', 'big', '普渡中'), makeClock(end.at, false), el('p', 'small', '活動至 ' + end.label + ' 結束')] : [el('p', 'big', '普渡中'), el('p', 'small', '歡迎前來祭祀')];
      show(key, nodes, '');
    } else show(key, [el('p', 'big', '已圓滿結束')], '本年度');
  }
  function count(s) { s = (s || '').replace(/,/g, ''); return /^\d+$/.test(s) ? +s : null; }
  var fmt = function (n) { return n.toLocaleString('zh-TW'); };
  var dash = function (ratio) { return ratio >= 1 ? 284.4 : 10.8 + ratio * 262.8; };
  function renderItems() {
    var year = currentYear();
    var rows = data.counts.filter(function (r) { return +r.year === year; });
    var any = false, latest = null;
    $('items').querySelectorAll('li[data-item]').forEach(function (li) {
      var r = rows.filter(function (x) { return x.item === li.dataset.item; }).pop() || {};
      var done = count(r.done), goal = count(r.goal), unit = r.unit || li.dataset.unit;
      var cap = li.querySelector('.cap'), under = li.querySelector('.under'), arc = li.querySelector('.arc');
      cap.textContent = ''; under.textContent = '';
      var opt = li.classList.contains('opt');
      var n = done || 0, met = !!goal && n >= goal;
      if (goal && !met) {
        cap.appendChild(document.createTextNode(fmt(n)));
        cap.appendChild(el('small', '', '/ ' + fmt(goal) + ' ' + unit));
        under.appendChild(el('span', 'note', '還需 ' + fmt(goal - n) + ' ' + unit));
      } else if (met) {
        cap.appendChild(document.createTextNode(n > goal ? '超額圓滿' : '圓滿完成'));
        under.appendChild(el('span', 'note', '完成 ' + fmt(n) + ' ' + unit));
      } else {
        if (done === null) cap.appendChild(document.createTextNode('N/A'));
        else {
          cap.appendChild(el('small', 'pre', '累計'));
          cap.appendChild(document.createTextNode(fmt(done)));
          cap.appendChild(el('small', '', unit));
        }
        if (opt) under.appendChild(el('span', 'note', done ? '積少成多' : '歡迎隨喜'));
      }
      cap.classList.toggle('na', !goal && !done);
      cap.classList.toggle('goaled', goal ? !met : !!done);
      cap.classList.toggle('full', met);
      cap.classList.toggle('long', Math.max(goal || 0, n) >= 10000);
      li.classList.toggle('free', opt && !goal && done > 0);
      li.querySelector('.track').classList.toggle('empty', !goal);
      var ratio = goal && done ? Math.min(1, done / goal) : 0;
      arc.classList.toggle('empty', !ratio);
      arc.style.strokeDasharray = dash(ratio) + ' 300';
      if (done !== null) any = true;
      var u = parseDate(r.updated);
      if (u && (!latest || u.start > latest.start)) latest = u;
    });
    $('updated').textContent = failed && okAt ? '當前為' + day(okAt) + '的資料' : latest ? '最後更新時間\u3000' + latest.y + '/' + two(latest.m) + '/' + two(latest.d) : (any ? '' : '尚未有記錄');
  }
  function day(at) {
    var d = new Date(at + 8 * 3600000);
    return d.getUTCFullYear() + '/' + two(d.getUTCMonth() + 1) + '/' + two(d.getUTCDate());
  }
  function renderHistory() {
    var year = currentYear(), by = {};
    data.counts.forEach(function (r) {
      var n = count(r.done);
      if (+r.year < year && n !== null) (by[r.year] = by[r.year] || []).push([r.item, fmt(n) + ' ' + r.unit]);
    });
    var years = Object.keys(by).sort().reverse(), box = $('history').querySelector('div');
    box.textContent = '';
    years.forEach(function (y) {
      var table = el('table');
      by[y].forEach(function (pair) { var tr = table.insertRow(); pair.forEach(function (v) { tr.insertCell().textContent = v; }); });
      box.appendChild(el('h3', '', y + ' 年度')); box.appendChild(table);
    });
    $('history').hidden = !years.length;
  }
  function render() { renderStage(); renderItems(); renderHistory(); }
  (function loop() {
    if (data) renderStage();
    setTimeout(loop, 1000 - (Date.now() % 1000) + 10);
  })();
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden && (failed || Date.now() - loadedAt > STALE)) load();
  });
  setInterval(function () { if (!document.hidden) load(); }, STALE);
  load();
})();
