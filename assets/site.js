// Coglass sales site: phone menu toggle. (The country suggestion bar was removed in Dec 2026: one worldwide site.)
(function () {
  document.documentElement.classList.remove('no-js');
  var head = document.querySelector('.site-head');
  var btn = document.querySelector('.menu-btn');
  if (!head || !btn) return;
  btn.addEventListener('click', function () {
    var open = head.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && head.classList.contains('open')) {
      head.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
      btn.setAttribute('aria-label', 'Open menu');
      btn.focus();
    }
  });
})();

// Price currency on /pricing/: pounds (the HTML default) or euro for the EU. NEVER redirects. The pick is
// remembered; otherwise ?cur=eur|gbp, then a guess from the browser time zone (an EU zone → euro).
// Outside the UK and the EU the pound price is charged in the buyer's own currency at checkout (Stripe).
(function () {
  var btns = document.querySelectorAll('[data-cur]');
  if (!btns.length) return;
  var KEY = 'coglass-currency';
  var EU = /^(Europe\/(Dublin|Paris|Berlin|Madrid|Rome|Amsterdam|Brussels|Vienna|Lisbon|Warsaw|Prague|Budapest|Stockholm|Copenhagen|Helsinki|Athens|Bucharest|Sofia|Zagreb|Ljubljana|Bratislava|Vilnius|Riga|Tallinn|Luxembourg|Malta|Nicosia|Busingen|Mariehamn)|Asia\/(Nicosia|Famagusta)|Atlantic\/(Madeira|Canary|Azores)|Africa\/Ceuta)$/;
  function get() { try { return window.localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { window.localStorage.setItem(KEY, v); } catch (e) { /* private mode */ } }
  function show(c) {
    var els = document.querySelectorAll('[data-cur-show]');
    for (var i = 0; i < els.length; i++) els[i].hidden = els[i].getAttribute('data-cur-show') !== c;
    for (var j = 0; j < btns.length; j++) btns[j].setAttribute('aria-pressed', btns[j].getAttribute('data-cur') === c ? 'true' : 'false');
  }
  var m = /[?&]cur=(gbp|eur)(?:&|$)/i.exec(location.search);
  var c = m ? m[1].toLowerCase() : get();
  if (c !== 'gbp' && c !== 'eur') {
    c = 'gbp';
    try { if (EU.test(Intl.DateTimeFormat().resolvedOptions().timeZone || '')) c = 'eur'; } catch (e) { /* old browser */ }
  }
  show(c);
  for (var k = 0; k < btns.length; k++) {
    btns[k].addEventListener('click', function () { var v = this.getAttribute('data-cur'); save(v); show(v); });
  }
})();
