// Coglass website chat: a small "Chat with us" bubble that talks to accounts.coglass.co.uk
// (/support/web/v1, accounts' support-web.js) and lands in Coglass's own support inbox.
//
// - Loaded with `defer` on a few pages only (build.py WEBCHAT_PAGES); does nothing until the
//   browser is idle, then asks accounts whether the chat is on. Off (404), unreachable, or no
//   site key in the build = no bubble, nothing else happens.
// - No third-party scripts except Cloudflare Turnstile, and that only once someone opens the form.
// - The visitor's chat code (a random token from accounts) is kept in localStorage and sent as a
//   header to accounts only. No cookies.
// - Everything from the server is shown with textContent — never as HTML.
(function () {
  'use strict';
  var me = document.currentScript;
  if (!me || !window.fetch || !window.JSON) return;
  var API = me.getAttribute('data-api') || '';
  var SITEKEY = me.getAttribute('data-sitekey') || '';
  if (!/^(https:\/\/[a-z0-9.-]+(:\d+)?|http:\/\/(localhost|127\.0\.0\.1):\d+)\/support\/web\/v1$/.test(API) || !/^[0-9A-Za-z_-]{10,100}$/.test(SITEKEY)) return;
  var KEY = 'coglass-chat';
  var MAXLEN = 2000;
  var state = { online: false, token: null, conv: null, status: null, lastId: 0, msgs: [], open: false, timer: null, busy: false, tsReady: false, tsId: null, tsToken: null, supportName: 'Coglass', unread: 0 };

  function load() { try { var v = JSON.parse(localStorage.getItem(KEY) || 'null'); return v && /^cwv_[A-Za-z0-9_-]{43}$/.test(v.token) ? v : null; } catch (e) { return null; } }
  function save() { try { if (state.token) localStorage.setItem(KEY, JSON.stringify({ token: state.token })); else localStorage.removeItem(KEY); } catch (e) { /* private mode: the chat lasts this page */ } }
  function rid() { var a = new Uint8Array(12); (window.crypto || window.msCrypto).getRandomValues(a); return Array.prototype.map.call(a, function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); }

  function api(method, path, body) {
    var h = {};
    if (body) h['Content-Type'] = 'application/json';
    if (state.token && path !== '/status' && path !== '/start') h.Authorization = 'Bearer ' + state.token;
    return fetch(API + path, { method: method, headers: h, body: body ? JSON.stringify(body) : undefined, mode: 'cors', credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer' })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { j = j || {}; j._status = r.status; return j; }); });
  }

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) if (Object.prototype.hasOwnProperty.call(attrs, k)) n.setAttribute(k, attrs[k]);
    if (text != null) n.textContent = text;
    return n;
  }

  // ── the bubble + panel ──
  var ui = {};
  function build() {
    var root = el('div', { class: 'cg-chat', 'data-chat': '' });
    ui.btn = el('button', { type: 'button', class: 'cg-chat-btn', 'aria-expanded': 'false', 'aria-controls': 'cg-chat-panel' });
    ui.dot = el('span', { class: 'cg-chat-dot', 'aria-hidden': 'true' });
    ui.btnLabel = el('span', null, 'Chat with us');
    ui.badge = el('span', { class: 'cg-chat-badge', hidden: '' });
    ui.btn.appendChild(ui.dot); ui.btn.appendChild(ui.btnLabel); ui.btn.appendChild(ui.badge);
    ui.panel = el('section', { id: 'cg-chat-panel', class: 'cg-chat-panel', role: 'dialog', 'aria-modal': 'false', 'aria-labelledby': 'cg-chat-title', hidden: '' });
    var head = el('div', { class: 'cg-chat-head' });
    var ht = el('div');
    ht.appendChild(el('h2', { id: 'cg-chat-title' }, 'Chat with Coglass'));
    ui.sub = el('p', { class: 'cg-chat-sub' });
    ht.appendChild(ui.sub);
    ui.close = el('button', { type: 'button', class: 'cg-chat-x', 'aria-label': 'Close chat' }, '×');
    head.appendChild(ht); head.appendChild(ui.close);
    ui.body = el('div', { class: 'cg-chat-body' });
    ui.panel.appendChild(head); ui.panel.appendChild(ui.body);
    root.appendChild(ui.panel); root.appendChild(ui.btn);
    document.body.appendChild(root);
    ui.btn.addEventListener('click', function () { state.open ? hide() : show(); });
    ui.close.addEventListener('click', function () { hide(); });
    ui.panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') { e.stopPropagation(); hide(); } });
    paintStatus();
  }
  function paintStatus() {
    ui.dot.className = 'cg-chat-dot' + (state.online ? ' on' : '');
    ui.sub.textContent = state.online ? "We're online now — usually reply within minutes." : "We're away right now — leave your details and we'll get back to you.";
    ui.btn.setAttribute('aria-label', 'Chat with us' + (state.online ? ' (online now)' : '') + (state.unread ? ', ' + state.unread + ' new' : ''));
    ui.badge.hidden = !state.unread; ui.badge.textContent = state.unread ? String(state.unread) : '';
  }

  function show() {
    state.open = true; state.unread = 0; paintStatus();
    ui.panel.hidden = false; ui.btn.setAttribute('aria-expanded', 'true');
    render();
    var f = ui.body.querySelector('input, textarea');
    if (f) f.focus();
    if (state.token) poll();
  }
  function hide() {
    state.open = false; ui.panel.hidden = true; ui.btn.setAttribute('aria-expanded', 'false'); ui.btn.focus();
    schedule();
  }

  function render() { state.token ? renderChat() : renderForm(); }

  // ── first contact: name + email/mobile + message, Turnstile ──
  function field(id, label, input) {
    var w = el('div', { class: 'cg-f' });
    w.appendChild(el('label', { for: id }, label));
    w.appendChild(input);
    return w;
  }
  function renderForm() {
    ui.body.textContent = '';
    var form = el('form', { class: 'cg-chat-form', novalidate: '' });
    var name = el('input', { id: 'cg-name', name: 'name', autocomplete: 'name', maxlength: '80', required: '' });
    var email = el('input', { id: 'cg-email', name: 'email', type: 'email', autocomplete: 'email', maxlength: '200', inputmode: 'email' });
    var phone = el('input', { id: 'cg-phone', name: 'phone', type: 'tel', autocomplete: 'tel', maxlength: '30', inputmode: 'tel' });
    var msg = el('textarea', { id: 'cg-msg', name: 'text', rows: '3', maxlength: String(MAXLEN), required: '' });
    form.appendChild(field('cg-name', 'Your name', name));
    form.appendChild(field('cg-email', 'Email', email));
    form.appendChild(field('cg-phone', 'or mobile', phone));
    form.appendChild(field('cg-msg', 'How can we help?', msg));
    var ts = el('div', { class: 'cg-ts' });
    form.appendChild(ts);
    var err = el('p', { class: 'cg-err', role: 'alert' });
    form.appendChild(err);
    var send = el('button', { type: 'submit', class: 'btn acc block' }, 'Send');
    form.appendChild(send);
    var note = el('p', { class: 'cg-note' });
    note.appendChild(document.createTextNode('We only use these details to reply to you. '));
    note.appendChild(el('a', { href: '/privacy/' }, 'Privacy policy'));
    form.appendChild(note);
    ui.body.appendChild(form);
    turnstile(ts);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (state.busy) return;
      err.textContent = '';
      var b = { name: name.value.trim(), email: email.value.trim(), phone: phone.value.trim(), text: msg.value.trim(), turnstileToken: state.tsToken, clientMsgId: rid() };
      if (!b.name) { err.textContent = 'Please add your name.'; name.focus(); return; }
      if (!b.email && !b.phone) { err.textContent = 'Please add an email address or a mobile number so we can reply.'; email.focus(); return; }
      if (!b.text) { err.textContent = 'Write a message first.'; msg.focus(); return; }
      if (!b.turnstileToken) { err.textContent = 'One moment — the spam check is still loading.'; return; }
      state.busy = true; send.disabled = true; send.textContent = 'Sending…';
      api('POST', '/start', b).then(function (r) {
        state.busy = false; send.disabled = false; send.textContent = 'Send';
        if (r._status === 201 && r.token) {
          state.token = r.token; save();
          state.conv = r.conversation; state.status = r.status; state.msgs = []; state.lastId = 0;
          take(r.messages || []);
          render(); schedule();
          var t = ui.body.querySelector('textarea'); if (t) t.focus();
          return;
        }
        err.textContent = r.message || (r._status === 429 ? 'Too many tries — please try again later.' : "Sorry, that didn't send. Please try again, or email contact@coglass.co.uk.");
        resetTurnstile();
      }, function () {
        state.busy = false; send.disabled = false; send.textContent = 'Send';
        err.textContent = "Sorry, that didn't send. Please check your connection and try again.";
        resetTurnstile();
      });
    });
  }

  function turnstile(box) {
    function go() {
      if (!window.turnstile) return;
      try {
        state.tsToken = null;
        state.tsId = window.turnstile.render(box, {
          sitekey: SITEKEY, action: 'webchat', size: 'flexible', appearance: 'interaction-only',
          callback: function (t) { state.tsToken = t; },
          'expired-callback': function () { state.tsToken = null; },
          'error-callback': function () { state.tsToken = null; },
        });
      } catch (e) { /* shown as "still loading" on send */ }
    }
    if (window.turnstile) return go();
    if (state.tsReady) return;
    state.tsReady = true;
    window.cgChatTs = function () { go(); };
    var s = el('script', { src: 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=cgChatTs', async: '', defer: '' });
    document.head.appendChild(s);
  }
  function resetTurnstile() { state.tsToken = null; try { if (window.turnstile && state.tsId != null) window.turnstile.reset(state.tsId); } catch (e) { /* fine */ } }

  // ── the conversation ──
  function renderChat() {
    ui.body.textContent = '';
    ui.list = el('ol', { class: 'cg-msgs', 'aria-live': 'polite', 'aria-label': 'Messages' });
    ui.body.appendChild(ui.list);
    ui.state = el('p', { class: 'cg-note', 'aria-live': 'polite' });
    ui.body.appendChild(ui.state);
    var form = el('form', { class: 'cg-reply' });
    var ta = el('textarea', { rows: '2', maxlength: String(MAXLEN), 'aria-label': 'Your message', placeholder: 'Write a message…' });
    var send = el('button', { type: 'submit', class: 'btn acc' }, 'Send');
    ui.err = el('p', { class: 'cg-err', role: 'alert' });
    form.appendChild(ta); form.appendChild(send);
    ui.body.appendChild(form); ui.body.appendChild(ui.err);
    var end = el('button', { type: 'button', class: 'cg-link' }, 'Start again (forget this chat on this device)');
    ui.body.appendChild(end);
    end.addEventListener('click', function () { forget(true); });
    ta.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit', { cancelable: true })); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var text = ta.value.trim();
      if (!text || state.busy) return;
      state.busy = true; send.disabled = true; ui.err.textContent = '';
      api('POST', '/messages', { text: text, clientMsgId: rid() }).then(function (r) {
        state.busy = false; send.disabled = false;
        if (r._status === 401) return forget();
        if (r._status === 201 || r._status === 200) { ta.value = ''; if (r.conversation !== state.conv) { state.conv = r.conversation; state.msgs = []; state.lastId = 0; } poll(); return; }
        ui.err.textContent = r.message || "Sorry, that didn't send. Please try again.";
      }, function () { state.busy = false; send.disabled = false; ui.err.textContent = "Sorry, that didn't send. Please check your connection."; });
    });
    paintMsgs();
  }
  function paintMsgs() {
    if (!ui.list) return;
    ui.list.textContent = '';
    for (var i = 0; i < state.msgs.length; i++) {
      var m = state.msgs[i];
      var li = el('li', { class: 'cg-m ' + (m.from === 'support' ? 'them' : 'me') });
      li.appendChild(el('span', { class: 'cg-who' }, m.from === 'support' ? state.supportName : 'You'));
      li.appendChild(el('span', { class: 'cg-txt' }, m.text));
      ui.list.appendChild(li);
    }
    ui.list.scrollTop = ui.list.scrollHeight;
    if (ui.state) {
      ui.state.textContent = state.status === 'resolved' ? 'This conversation was marked as resolved. Send a message to start a new one.'
        : state.typing ? state.supportName + ' is typing…'
        : state.msgs.length && state.msgs[state.msgs.length - 1].from === 'visitor' ? (state.online ? "Thanks — we'll reply here shortly." : "Thanks — we'll get back to you" + ' as soon as we can (by email if you leave the site).') : '';
    }
  }
  function take(list) {
    var fresh = 0;
    for (var i = 0; i < list.length; i++) {
      var m = list[i];
      if (!m || typeof m.id !== 'number' || m.id <= state.lastId) continue;
      state.msgs.push({ id: m.id, from: m.from === 'support' ? 'support' : 'visitor', text: String(m.text || '') });
      state.lastId = m.id;
      if (m.from === 'support') fresh++;
    }
    if (state.msgs.length > 300) state.msgs = state.msgs.slice(-300);
    return fresh;
  }
  // revoke = "Start again": the chat code is also cancelled on the server (it stops working everywhere).
  function forget(revoke) {
    if (revoke && state.token) api('POST', '/forget', {}).then(function () {}, function () {});
    state.token = null; save();
    state.msgs = []; state.lastId = 0; state.conv = null; state.status = null; ui.list = null;
    if (state.open) render();
  }

  // ── polling: every 5 s while open, every 30 s while closed (for the badge), never while the tab is hidden ──
  function poll() {
    if (!state.token) return;
    clearTimeout(state.timer);
    api('GET', '/messages?after=' + (state.conv ? state.lastId : 0)).then(function (r) {
      if (r._status === 401) { forget(); return; }
      if (r._status === 404) { teardown(); return; }
      if (r._status === 200) {
        // A new conversation (Dean resolved the last one): message numbers start again at 1, so fetch it from the start.
        if (r.conversation !== state.conv) { var had = state.conv; state.conv = r.conversation; state.msgs = []; state.lastId = 0; if (had) { poll(); return; } }
        if (typeof r.supportName === 'string' && r.supportName) state.supportName = r.supportName.slice(0, 40);
        state.status = r.status; state.typing = !!r.supportTyping; state.online = !!r.online;
        var fresh = take(r.messages || []);
        if (!state.open && fresh) state.unread += fresh;
        paintStatus(); paintMsgs();
      }
      schedule();
    }, function () { schedule(); });
  }
  function schedule() {
    clearTimeout(state.timer);
    if (!state.token || document.visibilityState === 'hidden') return;
    state.timer = setTimeout(poll, state.open ? 5000 : 30000);
  }
  function teardown() { clearTimeout(state.timer); var r = document.querySelector('[data-chat]'); if (r) r.parentNode.removeChild(r); }

  function begin() {
    api('GET', '/status').then(function (r) {
      if (r._status !== 200 || !r.ok) return; // off or not reachable: no bubble
      state.online = !!r.online;
      var saved = load();
      if (saved) state.token = saved.token;
      build();
      document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') { if (state.token) poll(); } else clearTimeout(state.timer); });
      if (state.token) poll();
      if (location.hash === '#chat') show();
    }, function () { /* accounts unreachable: no bubble */ });
  }
  // Idle, after the page has loaded: never competes with the page itself.
  function later() { if ('requestIdleCallback' in window) window.requestIdleCallback(begin, { timeout: 4000 }); else setTimeout(begin, 1500); }
  if (document.readyState === 'complete') later(); else window.addEventListener('load', later);
  window.addEventListener('hashchange', function () { if (location.hash === '#chat' && ui.panel && !state.open) show(); });
})();
