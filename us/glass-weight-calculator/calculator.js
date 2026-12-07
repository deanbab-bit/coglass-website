// Glass weight & price-per-square-foot calculator (/us/glass-weight-calculator/). Plain JS: no cookies, no storage,
// no network requests. Built by _src/us_pages.py — edit it there.
(function () {
  var form = document.getElementById('glass-calc');
  if (!form) return;
  var LB = 13.0058; // lb per square foot per inch of thickness
  function $(id) { return document.getElementById(id); }
  // "36", "36.5", "36 1/2", "36-1/2", "1/2" → inches (NaN if not a number)
  function inches(s) {
    s = String(s || '').trim().replace(/["”″]|in(ches)?\.?$/gi, '').trim();
    if (!s) return NaN;
    var m = s.match(/^(\d+(?:\.\d+)?)(?:[\s-]+(\d+)\s*\/\s*(\d+))?$/);
    if (m) {
      var v = parseFloat(m[1]);
      if (m[2]) { if (+m[3] === 0 || +m[2] >= +m[3]) return NaN; v += (+m[2]) / (+m[3]); } // proper fractions only
      return v;
    }
    m = s.match(/^(\d+)\s*\/\s*(\d+)$/);
    if (m && +m[2] !== 0 && +m[1] < +m[2]) return (+m[1]) / (+m[2]);
    return NaN;
  }
  function num(s) { s = String(s || '').trim().replace(/^\$/, ''); return s === '' ? null : (/^\d+(\.\d+)?$/.test(s) ? parseFloat(s) : NaN); }
  function fmt(n, d) { return n.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function clear() { ['gc-area', 'gc-edge', 'gc-wt', 'gc-tarea', 'gc-twt', 'gc-bill', 'gc-price'].forEach(function (id) { $(id).textContent = '–'; }); }
  function run() {
    var w = inches($('gc-w').value), h = inches($('gc-h').value);
    var t = parseFloat($('gc-t').value), lites = parseInt($('gc-l').value, 10);
    var q = num($('gc-q').value), p = num($('gc-p').value), min = num($('gc-m').value);
    var err = '';
    if (!(w > 0) || !(h > 0)) err = 'Enter the width and height in inches, for example 36 1/2 (fractions like 1/2 or 3/4, not 5/2).';
    else if (q === null || !(q >= 1) || Math.floor(q) !== q) err = 'Enter a whole-number quantity of 1 or more.';
    else if (p !== null && isNaN(p)) err = 'Enter the price per square foot as a number, for example 9.50.';
    else if (min !== null && isNaN(min)) err = 'Enter the minimum as a number of square feet, for example 3.';
    $('gc-err').textContent = err;
    if (err) { clear(); return; }
    var area = w * h / 144, edge = 2 * (w + h) / 12, wt = area * t * LB * lites;
    var bill = Math.max(area, min || 0) * q;
    $('gc-area').textContent = fmt(area, 2) + ' sq ft';
    $('gc-edge').textContent = fmt(edge, 2) + ' linear ft';
    $('gc-wt').textContent = 'about ' + fmt(wt, 1) + ' lb';
    $('gc-tarea').textContent = fmt(area * q, 2) + ' sq ft';
    $('gc-twt').textContent = 'about ' + fmt(wt * q, 1) + ' lb';
    $('gc-bill').textContent = fmt(bill, 2) + ' sq ft';
    $('gc-price').textContent = p !== null ? '$' + fmt(bill * p, 2) + (lites > 1 ? ' (at your IGU rate)' : '') : 'Add a price per sq ft';
  }
  form.addEventListener('input', run);
  form.addEventListener('change', run);
  form.addEventListener('submit', function (ev) { ev.preventDefault(); run(); });
  run();
})();
