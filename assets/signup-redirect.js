// /signup.html is no longer a form — it forwards old "Book a demo" / sign-up links straight to the trial
// sign-up form on accounts.coglass.co.uk. Loaded (not deferred) in <head> so it runs before the meta refresh
// fallback; the CSP allows no inline script, hence this file.
//   ?country=<two letters> → the form with that country picked (uk → gb, the form's default)
//   anything else / nothing → the form
(function () {
  var target = 'https://accounts.coglass.co.uk/subscribe';
  try {
    var m = /[?&]country=([a-z]{2})(?:&|$)/i.exec(window.location.search);
    var c = m ? m[1].toLowerCase() : '';
    if (c && c !== 'uk' && c !== 'gb') target += '?country=' + c;
  } catch (err) { /* plain form */ }
  window.location.replace(target);
})();
