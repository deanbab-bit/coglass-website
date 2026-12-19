#!/usr/bin/env python3
"""Builds the static Coglass sales site.

    python3 _src/build.py

Writes every page into the repo root (index.html, coglass-feature-*.html, pricing/index.html, …)
from one layout, so the header, footer, meta tags and styles can't drift between pages.

  _src/content/*.json   feature / audience page copy (one file per page)
  _src/pages.py         home, pricing, legal, support, signup.html redirect and 404 bodies
  assets/site.css       the shared stylesheet (all pages)

Edit those, re-run this script, commit the generated HTML with them. The output is plain
static HTML — nginx serves it as-is, nothing runs at request time.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')
sys.path.insert(0, SRC)
from icons import ICON  # noqa: E402
import pages  # noqa: E402
import countries as CS  # noqa: E402

# The main international site. coglass.co.uk forwards page-for-page to it (nginx.conf).
SITE = 'https://coglass.net'
CONTACT = 'contact@coglass.co.uk'
PHONE = '0121 517 0383'
# The only way to sign up is the 14-day trial (no card needed) on accounts.coglass.co.uk. Since Dec 2026 every
# "Start free trial" button goes straight to the sign-up form, from anywhere in the world (no country chooser first).
# (/signup.html used to be a "book a demo" lead form; it is now just a redirect.)
TRIAL = 'https://accounts.coglass.co.uk/subscribe'
TRIAL_TEXT = 'Start your free trial'
SIGN_IN = 'https://accounts.coglass.co.uk'
ASSET_V = '14'
# Website chat (assets/chat.js → accounts.coglass.co.uk /support/web/v1, answered in Coglass's support inbox).
# WEBCHAT_SITEKEY = the PUBLIC site key of the Cloudflare Turnstile widget made for the chat (hostnames coglass.net +
# www.coglass.net). Empty = the chat script isn't put on any page. Even with a key, the bubble only appears once
# accounts has the chat switched on (WEBCHAT=on there); accounts answering 404 = no bubble.
WEBCHAT_API = 'https://accounts.coglass.co.uk/support/web/v1'
WEBCHAT_SITEKEY = '0x4AAAAAAG3O2r4VxJq_N3Ui'  # public site key, widget "Coglass website chat" (19 Dec 2026)
WEBCHAT_PAGES = {'/', '/pricing/', '/uk/'}
CHAT_V = '2'
# App Store links must carry a storefront code: without one Apple sends visitors to the US store, where
# the app isn't listed (404). Live in these storefronts; the Isle of Man, Jersey, Guernsey and Gibraltar
# have no store of their own and use gb, as do the global pages.
APP_STORE_CC = {'gb', 'ie', 'au', 'nz', 'za', 'na', 'bw', 'mt'}


def app_store(cc='gb'):
    cc = (cc or 'gb').lower()
    cc = cc if cc in APP_STORE_CC else 'gb'
    return f'https://apps.apple.com/{cc}/app/coglass-glass-glazing-crm/id6761371345'
PHONE_INTL = '+44 121 517 0383'
e = html.escape

# The official window-frame mark, exactly brand/coglass-mark.svg in the app repo (rounded square outline split by a
# cross, #3fa9d6, 100-unit box, stroke 9, outer corner radius 22) — drawn straight onto the navy top bar and footer, as
# the app's login page draws it (CoglassMark). Never the four-separate-squares mark. favicon.svg is the same drawing
# on a navy tile.
LOGO_SVG = ('<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            '<rect x="4.5" y="4.5" width="91" height="91" rx="17.5" fill="none" stroke="#3fa9d6" stroke-width="9"/>'
            '<path d="M50 4.5V95.5M4.5 50H95.5" stroke="#3fa9d6" stroke-width="9"/></svg>')

NAV = [('Features', '/features/'), ('Who it\'s for', '/#who'), ('Pricing', '/pricing/'),
       ('Getting started', '/#start'), ('FAQ', '/faq/'), ('About', '/about/')]


def nav_for(country):
    if not country:
        return NAV
    if country.get('nav'):
        return country['nav']  # the US section has its own (countries.py C['us'])
    s = country['slug']
    return [('Features', f'/{s}/#features'), ('For merchants', '/coglass-for-merchants.html'),
            ('iPad', '/coglass-ipad.html'), ('Mobile app', '/coglass-feature-mobile.html'),
            ('Pricing', '/pricing/?cur=eur' if country.get('currency') == 'EUR' else '/pricing/'), ('FAQ', '/faq/'), ('Help', '/support/')]


def trial_href(country=None, plan=None):
    """The sign-up form on accounts.coglass.co.uk. A local page passes its country so the form starts on it;
    the form itself lets anyone pick any country."""
    q = []
    if plan:
        q.append(f'plan={plan}')
    if country and country['key'] != 'uk':
        q.append(f'country={country["slug"]}')
    return TRIAL + ('?' + '&amp;'.join(q) if q else '')


def trial_btn(country=None, cls='btn acc lg', short=False):
    """The main call to action: straight to the trial sign-up form (no country chooser, no "Get notified")."""
    if not CS.SELLING:
        return f'<a class="{cls}" href="/pricing/">See pricing</a>'
    return f'<a class="{cls}" href="{trial_href(country)}">{"Start free trial" if short else TRIAL_TEXT}</a>'


def header(current, country=None):
    links = ''.join(
        f'<a href="{href}"{" aria-current=page" if href == current else ""}>{e(t)}</a>' for t, href in nav_for(country))
    home = f'/{country["slug"]}/' if country else '/'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="logo" href="{home}" aria-label="Coglass home">{LOGO_SVG}<span>COGLASS</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
      <svg class="bars" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      <svg class="x" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
    </button>
    <nav class="nav" id="site-nav" aria-label="Main">{links}</nav>
    <div class="head-ctas">
      <a class="btn" href="{SIGN_IN}">Sign in</a>
      {trial_btn(country, 'btn pri', short=True)}
    </div>
  </div>
</header>'''


def footer(country=None):
    import countries as _cs
    import local_guides as _lg
    uk = (not country) or country['key'] == 'uk'
    phone_txt, phone_tel = (PHONE, '01215170383') if uk else (PHONE_INTL, '+441215170383')
    # The US section: no UK phone number, and pricing / questions point at the US pages (countries.py C['us']).
    phone_li = '' if (country and country.get('footer_no_phone')) else f'\n          <li><a href="tel:{phone_tel}">{phone_txt}</a></li>'
    faq_href = (country or {}).get('faq_path', '/faq/')
    clinks = ' · '.join(f'<a href="/{k}/"{" aria-current=page" if country and country["key"] == k else ""}>{_cs.C[k]["name"]}</a>'
                        for k in _cs.LOCAL_PAGES)
    pricing = (country or {}).get('pricing_path', '/pricing/')
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="logo" href="/" aria-label="Coglass home">{LOGO_SVG}<span>COGLASS</span></a>
        <p style="margin:12px 0 0;max-width:340px">Software for glass and glazing companies — quotes, surveys, production, fitting and invoicing in one system. Built in the UK, available worldwide.</p>
      </div>
      <div>
        <h2>Product</h2>
        <ul>
          <li><a href="/features/">All features</a></li>
          <li><a href="/glass-software/">What glass software does</a></li>
          <li><a href="{pricing}">Pricing</a></li>
          <li><a href="{faq_href}">Questions &amp; answers</a></li>
          <li><a href="/coglass-ipad.html">Coglass on the iPad</a></li>
          <li><a href="/coglass-feature-mobile.html">Mobile app</a></li>
          <li><a href="/coglass-feature-customer-portal.html">Customer portal</a></li>
          <li><a href="/coglass-feature-xero.html">Xero</a></li>
          <li><a href="/coglass-feature-webshop.html">Webshop</a></li>
          <li><a href="/coglass-for-merchants.html">For glass merchants</a></li>
          <li><a href="/coglass-for-sealed-units.html">For sealed unit makers</a></li>
        </ul>
      </div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="/about/">About us</a></li>
          <li><a href="mailto:{CONTACT}">{CONTACT}</a></li>{phone_li}
          <li><a href="/support/">Help &amp; support</a></li>
          <li><a href="{SIGN_IN}">Sign in to your account</a></li>
        </ul>
      </div>
      <div>
        <h2>Legal</h2>
        <ul>
          <li><a href="/terms/">Terms of Service</a></li>
          <li><a href="/privacy/">Privacy Policy</a></li>
          <li><a href="/refunds/">Cancellation &amp; refunds</a></li>
          <li><a href="/dpa/">Data Processing Agreement</a></li>
        </ul>
      </div>
    </div>
    <p class="countries"><span>Local pages:</span> {clinks}.</p>{_lg.footer_links(country)}
    <div class="legal">Coglass is a product of Halliday Morrow Ltd, registered in England &amp; Wales, company no. 17358542 · VAT no. 526 4805 84 · Registered office: 39a The Riddings, Sutton Coldfield, England, B76 1RW · ICO registration ZC294299. © 2026 Halliday Morrow Ltd.</div>
  </div>
</footer>'''


def chat_script(path):
    if not WEBCHAT_SITEKEY or path not in WEBCHAT_PAGES:
        return ''
    return f'<script src="/assets/chat.js?v={CHAT_V}" defer data-api="{e(WEBCHAT_API)}" data-sitekey="{e(WEBCHAT_SITEKEY)}"></script>\n'


def layout(*, path, title, description, body, current=None, og_title=None, jsonld=None, scripts='', head='', noindex=False,
           lang='en-GB', og_locale='en_GB', alternates=None, country=None):
    url = SITE + path
    alt = ''.join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{p}">\n' for h, p in (alternates or []))
    og_t = og_title or title
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n' if jsonld else ''
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    # Bing's geo signal: the country's language-region on country pages, plain 'en' on global pages.
    content_lang = country['lang'].lower() if country else 'en'
    canonical = '' if noindex else f'<link rel="canonical" href="{url}">\n'
    return f'''<!doctype html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="content-language" content="{content_lang}">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{robots}{canonical}{alt}<meta property="og:type" content="website">
<meta property="og:site_name" content="Coglass">
<meta property="og:title" content="{e(og_t)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{og_locale}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_t)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<meta name="theme-color" content="#123447">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
{ld}{head}</head>
<body>
{header(current, country)}
<main id="main">
{body}
</main>
{footer(country)}
<script src="/assets/site.js?v={ASSET_V}" defer></script>
{chat_script(path)}{scripts}</body>
</html>
'''


# ---------------------------------------------------------------- shared bits
def trust(items):
    tick = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>'
    return '<ul class="trust">' + ''.join(f'<li>{tick}{e(t)}</li>' for t in items) + '</ul>'


def shot(src, alt, w, h, bar=True):
    b = '<div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>' if bar else ''
    return f'<div class="shot">{b}<img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" decoding="async"></div>'


# "Try the live demo": demo.coglass.app runs in DEMO_MODE (coglass src/lib/demo-mode.ts) — the Example Glazing Ltd
# dataset, signed straight in by /login?try=1, with all sending switched off. The button beside "Start 14-day free trial".
TRY_DEMO = 'https://demo.coglass.app/login?try=1'
# Dean 17 Nov 2026: demo hidden from the website for a while, to see if more people start the trial.
# Set back to True to bring every demo button and mention back.
SHOW_DEMO = False
# The US section (/us/: home, pricing, guides, glass calculator). False = built but hidden: noindex, not linked from
# the nav, footer or country links, not in sitemap.xml, no hreflang. True (Dean, at the US launch) = linked, in the
# sitemap, indexable, with an en-US hreflang alternate in the home-page cluster.
# Flip ONLY when every one of these is true (PR #36 fact-check, Dec 2026):
#   [ ] QuickBooks Online import files are live in the app (the pages say "export ready-to-import files on every plan")
#   [ ] the Coglass app is listed in the US App Store and on Google Play in the US (the pages say iPhone · Android · web)
#   [ ] the trial sign-up creates US instances with US regions on (US_CA_REGIONS_LIVE) and checkout charges the USD prices
#   [ ] Stripe Connect onboarding of US accounts is confirmed (the pages say customers can pay by card once Stripe is connected)
#   [ ] Twilio US number registration works end to end (the pages say texting starts once the US number is registered)
US_LIVE = False
TRY_NOTE = 'no sign-up, nothing you do reaches anyone.'
TRIAL_NOTE = '14 days free · No card needed · Cancel any time.'


def try_demo(cls='btn lg'):
    if not SHOW_DEMO:
        return ''
    return (f'<a class="{cls}" href="{TRY_DEMO}" target="_blank" rel="noopener">Try the live demo'
            '<span class="sr-only"> (opens in a new tab)</span></a>')


def try_note(dark=False, trial=None):
    """The small print under the two buttons, one labelled line per button so the demo's "no sign-up" isn't read as
    the trial's. trial=None → global pages (a trial button whenever any country is on sale); country pages pass
    c['subscribe']."""
    trial = CS.SELLING if trial is None else trial
    attrs = ' style="margin:14px auto 0;font-size:14px"' if dark else ' class="fine"'
    label = '<strong>Free trial:</strong> ' if SHOW_DEMO else ''
    lines = ([f'{label}{e(TRIAL_NOTE)}'] if trial else []) + ([f'<strong>Live demo:</strong> {e(TRY_NOTE)}'] if SHOW_DEMO else [])
    if not lines:
        return ''
    return f'<p{attrs}>{"<br>".join(lines)}</p>'


def cta_band(h, p):
    return f'''<section class="cta-band">
  <div class="wrap">
    <h2>{e(h)}</h2>
    <p>{e(p)}</p>
    <div class="ctas">{trial_btn()}{try_demo('btn ghost-light lg')}</div>
    {try_note(dark=True)}
  </div>
</section>'''


def phone(title, rows):
    rs = ''.join(f'<div class="pc {c}"><b>{e(a)}</b>{e(b)}</div>' for c, a, b in rows)
    return f'<div class="phone" aria-hidden="true"><div class="scr"><p class="t">{e(title)}</p>{rs}</div></div>'


def panel(title, rows, note=''):
    """A drawn app panel in the app's style, for features with no real screenshot yet."""
    rs = ''.join(
        f'<div class="pc {c}" style="font-size:13px;padding:10px 12px;margin-bottom:8px"><b style="font-size:14px">{e(a)}</b>{e(b)}</div>'
        for c, a, b in rows)
    n = f'<p class="cap">{e(note)}</p>' if note else ''
    return (f'<div class="shot" role="img" aria-label="{e(title)}"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>'
            f'<div style="background:var(--bg);padding:18px 18px 10px"><p style="font-weight:800;color:var(--navy);margin:0 0 12px">{e(title)}</p>{rs}</div></div>{n}')


# Real screenshots (from a local demo instance with made-up data) where we have one,
# otherwise a drawn panel in the app's style.
# ?v=2: the 27 Oct 2026 recapture — /assets/ is cached for 7 days and the sizes changed.
IMG = {
    'planning': ('/assets/img/planning.webp?v=2', 'The Coglass planning board for a Tuesday: 16 visits — fittings, surveys and a delivery — booked across five teams, with the jobs ready to book listed on the left', 1600, 867),
    'orders': ('/assets/img/orders.webp?v=2', 'The Orders list: each job’s customer, job type, status, glass progress and amount owed, with a Needs attention tab', 1600, 867),
    'bench': ('/assets/img/bench-drawing.webp?v=2', 'A line on the work bench: an arched DGU 4mm Clear / 4mm Clear hall top-light, 900 × 700 mm with a 16 mm air gap, its drawing thumbnail with Georgian bars, and the arch shaping and Georgian bar operations under it', 1400, 730),
    'vehicles': ('/assets/img/vehicles.webp?v=2', 'The Coglass vehicles page: five vans, each with its MOT due date and days left, reminder settings and who has the van', 1400, 714),
    'quote': ('/assets/img/quote-pdf.webp?v=2', 'Quotation 0101 for David Harris: an arched DGU top-light with Georgian bars drawn on its line, two Low-E side panels and a 10 mm toughened splashback with two holes drawn to size — £550.37 inc VAT, with a link and QR code to accept online', 1200, 1458),
    'invoice': ('/assets/img/invoice-pdf.webp?v=2', 'Invoice INV-0042 for David Harris’s job: an amount on every line, VAT at 20% and a balance due of £550.37', 1200, 991),
    'ipad-planner': ('/assets/img/ipad-planner.webp?v=2', 'The Coglass planner open in a browser at iPad width: the same Tuesday, with 16 visits across five teams and the jobs ready to book', 1600, 1112),
    'mirror': ('/assets/img/mirror-holes.webp?v=2', 'The operations editor for a 6mm silver mirror, 900 × 600 mm, with four Ø10 mm holes each set 50 mm in from the corners and every dimension shown', 1200, 840),
    'diamond': ('/assets/img/diamond-lead.webp?v=2', 'The operations editor for a 600 × 900 mm double-glazed unit with diamond lead: 100 × 140 mm diamonds and 6 mm self-colour came', 1200, 1227),
    'tracking': ('/assets/img/tracking-page.webp?v=2', 'A customer tracking page on a phone on a Tuesday: “Gary is heading to you next”, expected 10:15–11:00, stop 2 of 3, with buttons to message the office or Gary', 600, 1231),
    # Not shown yet: the production page, merchants hero and "The workshop" section belong to PR #16 (DECISIONS D23).
    'production': ('/assets/img/production.webp?v=2', 'The production board: 11 stages from To plan onwards, with a toughening job running late at the processor and a sealed unit waiting for its panes', 1600, 900),
    'quick-go': ('/assets/img/quick-go.webp?v=2', 'The Quick Go panel pricing a walk-in quote: one 10 mm toughened clear pane, 900 × 600 mm, £71.28 inc VAT, ready to create and send or save as a draft', 1600, 900),
}

# Extra real screenshots shown under "How it works" on a feature page: (IMG key, caption).
FEATURE_GALLERY = {
    'coglass-feature-glass-specs': [
        ('mirror', 'Holes are placed off the edges in mm — every hole shows its size and where it sits.'),
        ('diamond', 'Diamond lead: set the diamond size and came width, and drag the first full diamond into place.'),
    ],
    'coglass-feature-orders': [
        ('quick-go', 'Quick Go opens from any page: a walk-in quote for one 10 mm toughened pane, priced at £71.28 inc VAT.'),
    ],
    'coglass-for-sealed-units': [
        ('diamond', 'A leaded sealed unit drawn on the line — diamond size, came width and finish, ready for the workshop.'),
    ],
}


def gallery_html(slug):
    items = FEATURE_GALLERY.get(slug)
    if not items:
        return ''
    figs = ''
    for key, cap in items:
        src, alt, w, h = IMG[key]
        figs += (f'<figure style="margin:0"><div class="doc"><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" '
                 f'decoding="async"></div><figcaption class="cap">{e(cap)}</figcaption></figure>')
    if len(items) > 1:
        return f'\n    <div class="docs" style="margin-top:36px">{figs}</div>'
    return f'\n    <div class="docs" style="grid-template-columns:1fr;max-width:640px;margin:36px auto 0">{figs}</div>'


# TODO(DECISIONS D23): re-add the production board screenshot (production.webp) after board v2 is live.
# Until then the production pages and "The workshop" section use this drawn panel.
PRODUCTION_PANEL = ('panel', 'Shop floor', [
    ('s', '#0106 Ashgrove Dental · 2 panes', 'Cut ✓ · Edges & holes ✓ · Out for toughening — back Thu'),
    ('f', '#0107 Fernbrook Primary · TGU', 'Waiting for panes — 2 of 3 in · then Assemble & seal'),
    ('d', '#0116 Calder Shopfitting · 10mm toughened shelves', 'Check & label ✓ · Ready to go for Tue 3 Nov'),
], 'Drawn illustration of the shop floor.')


FEATURE_VISUAL = {
    'coglass-feature-orders': ('img', 'orders'),
    'coglass-feature-quoting': ('img', 'quote'),
    'coglass-feature-invoicing': ('img', 'invoice'),
    'coglass-feature-scheduling': ('img', 'planning'),
    'coglass-feature-production': PRODUCTION_PANEL,
    'coglass-feature-glass-specs': ('img', 'bench'),
    'coglass-feature-fleet': ('img', 'vehicles'),
    'coglass-for-merchants': PRODUCTION_PANEL,
    'coglass-for-sealed-units': ('img', 'quote'),
    'coglass-feature-communication': ('panel', 'Inbox', [
        ('s', 'Mrs A. Patel · Email', '“Could you quote for the two misted units in the bay?” — linked to order #0002'),
        ('f', 'Order #0001 · SMS sent', 'Booking confirmed for Monday 8am — sent from your company name.'),
        ('d', 'D. Harris · Quote page chat', '“Is the arched top-light toughened?”'),
    ], 'Drawn illustration of the inbox.'),
    'coglass-feature-suppliers': ('panel', 'Supplier orders', [
        ('s', '0008-1 · Purchase order', 'DGU 4mm Clear / 4mm Clear · 16mm · arched, Georgian 3×2 · Expected Thu'),
        ('d', '0009-1 · Overdue — chased once', '12 × DGU 4mm Clear / 4mm Low-E · 20mm Argon'),
        ('f', '0005-1 · Received', '2 × DGU obscure · into Glass in'),
    ], 'Drawn illustration of the supplier orders list.'),
    'coglass-feature-webshop': ('panel', 'Your webshop', [
        ('s', 'DGU 4mm Clear / 4mm Clear', 'Enter your sizes · price updates as you type'),
        ('f', '6mm Toughened Clear', 'Trade price applied for logged-in accounts'),
        ('d', 'Checkout', 'Pay by card, PayPal, or send as an enquiry'),
    ], 'Drawn illustration of a webshop.'),
    'coglass-feature-surveys': ('phone', 'Survey · Mr K. Khan', [
        ('s', 'Front bedroom — left', '1200 × 900 · DGU · 2 photos'),
        ('s', 'Kitchen', '600 × 400 · toughened · cut-out'),
        ('s', 'Access', 'Ladder · first floor'),
        ('', 'Offline — will sync', '3 openings saved'),
    ]),
    'coglass-feature-fitting': ('phone', 'Fitting · Northgate School', [
        ('f', 'Classroom 1 — left', 'Fitted · 2 photos'),
        ('f', 'Classroom 1 — right', 'Fitted'),
        ('d', 'Corridor', 'Not fitted · broken — re-order'),
        ('', 'Customer signature', 'Signed 11:42'),
    ]),
    'coglass-feature-tracking': ('phoneimg', 'tracking'),
    'coglass-feature-ai-glass-scan': ('panel', 'Glass found in this email', [
        ('s', '2 × 1200 × 900 · DGU 4mm Clear / 4mm Clear', 'Matched · £68.00/m²'),
        ('s', '1 × 600 × 400 · 6mm Toughened Clear', 'Matched · £75.00/m²'),
        ('d', '1 × 450 × 900 · “frosted”', 'Pick a product'),
        ('f', 'Create order from this email', '3 lines ready to add'),
    ], 'Drawn illustration of the glass scan in the inbox.'),
    'coglass-feature-customer-portal': ('phone', 'Your jobs · J. Smith', [
        ('f', 'Next visit · Tue 8:00–10:00', 'Fitting · add to calendar'),
        ('s', 'Quote #0002 · £688.00', 'Approve or decline'),
        ('d', 'Deposit due · £206.40', 'Pay by card'),
        ('', 'Message the office', 'About job #0002'),
    ]),
    'coglass-feature-glass-labels': ('panel', 'Glass label · 100 × 50 mm', [
        ('s', 'EXAMPLE GLAZING LTD · Job 0001', 'J. Smith · 12 Acacia Avenue'),
        ('f', 'FRONT BEDROOM LEFT · pane 1 of 2', '1200 × 900 mm · DGU 4mm Clear / 4mm Clear · 16mm'),
        ('', '|| ||| | |||| || ||| |', 'Barcode — scan at goods-in'),
    ], 'Drawn illustration of a pane label.'),
    'coglass-feature-paperwork': ('img', 'quote'),
    'coglass-feature-xero': ('panel', 'Xero · accounts & tax', [
        ('s', 'Sales account', '200 Sales · glazing jobs'),
        ('s', 'Payments into', '090 Business bank account'),
        ('s', 'Supplier bills', '310 Cost of goods sold'),
        ('f', 'Invoice #1042 sent', 'Pushed to Xero · payment recorded'),
    ], 'Drawn illustration of the Xero settings.'),
    'coglass-feature-mobile': ('phone', 'Today · Gary', [
        ('f', '08:00 Northgate School', 'Fitting · 1h 30m'),
        ('s', '10:30 Patel', 'Survey · 45m'),
        ('f', '13:00 Riverside Offices', 'Fitting · 2h'),
        ('', 'Clocked in 07:42', 'Van 1 · Transit'),
    ]),
}

def soon_badge(key):
    """The small "Coming soon" pill after a portal / webshop mention while it isn't live (countries.py)."""
    return '' if CS.feature_live(key) else ' <span class="soon">Coming soon</span>'


def related_html(exclude=None):
    # No "Coming soon" pills here: the portal and webshop pages say so themselves (one place, not every page).
    return ''.join(f'<li><a href="/{s}.html">{e(n)}</a></li>' for s, n in RELATED if s != exclude)


RELATED = [
    ('coglass-feature-orders', 'Jobs & orders'), ('coglass-feature-quoting', 'Quoting'),
    ('coglass-feature-surveys', 'Surveys'), ('coglass-feature-glass-specs', 'Glass specs'),
    ('coglass-feature-production', 'Production'), ('coglass-feature-suppliers', 'Suppliers'),
    ('coglass-feature-scheduling', 'Scheduling'), ('coglass-feature-fitting', 'Fitting & delivery'),
    ('coglass-feature-invoicing', 'Invoicing'), ('coglass-feature-communication', 'Customer messages'),
    ('coglass-feature-webshop', 'Webshop'), ('coglass-feature-fleet', 'Fleet'),
    ('coglass-feature-mobile', 'Mobile app'), ('coglass-ipad', 'iPad'),
    ('coglass-feature-ai-glass-scan', 'AI glass scan'), ('coglass-feature-customer-portal', 'Customer portal'),
    ('coglass-feature-tracking', 'Live tracking'), ('coglass-feature-glass-labels', 'Glass labels'),
    ('coglass-feature-paperwork', 'Paperwork'), ('coglass-feature-xero', 'Xero'),
]


def visual_html(slug):
    v = FEATURE_VISUAL[slug]
    if v[0] == 'img':
        src, alt, w, h = IMG[v[1]]
        return shot(src, alt, w, h)
    if v[0] == 'panel':
        return panel(v[1], v[2], v[3])
    if v[0] == 'phoneimg':
        return phone_img(v[1])
    return big_phone(v[1], v[2])


def phone_img(key):
    """A real phone-sized screenshot inside the same phone frame as big_phone."""
    src, alt, w, h = IMG[key]
    return (f'<div style="max-width:300px;margin:0 auto 40px;border-radius:36px;background:#0d1b22;padding:10px;box-shadow:0 18px 40px rgba(0,0,0,.25)">'
            f'<img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" decoding="async" '
            f'style="display:block;width:100%;height:auto;border-radius:28px"></div>')


def big_phone(title, rows_data):
    rows = ''.join(f'<div class="pc {c}" style="font-size:13px;padding:10px 12px;margin-bottom:8px"><b style="font-size:14px">{e(a)}</b>{e(b)}</div>' for c, a, b in rows_data)
    return (f'<div role="img" aria-label="{e(title)} on the Coglass phone app (drawn illustration)" style="max-width:300px;margin:0 auto 40px;border-radius:36px;background:#0d1b22;padding:10px;box-shadow:0 18px 40px rgba(0,0,0,.25)">'
            f'<div style="background:var(--bg);border-radius:28px;padding:22px 14px 26px"><p style="font-weight:800;color:var(--navy);margin:0 0 12px">{e(title)}</p>{rows}</div></div>')


def stories_html(d):
    """Optional "problem → how Coglass fixes it → what you see" cards on a feature page, from the
    content JSON's `stories` block: {id, label, h2, sub, items: [{title, problem, fix, see: [..]}]}."""
    st = d.get('stories')
    if not st:
        return ''
    cards = ''
    for it in st['items']:
        see = ''.join(f'<li>{e(x)}</li>' for x in it['see'])
        cards += (f'<li class="fcard"><h3>{e(it["title"])}</h3>'
                  f'<p><strong>The problem.</strong> {e(it["problem"])}</p>'
                  f'<p><strong>How Coglass fixes it.</strong> {e(it["fix"])}</p>'
                  f'<p style="margin:0 0 4px;font-weight:700;color:var(--ink);font-size:14.5px">What you see</p><ul>{see}</ul></li>')
    return f'''<section class="sect alt" id="{e(st['id'])}">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">{e(st['label'])}</span><h2>{e(st['h2'])}</h2><p>{e(st['sub'])}</p></div>
    <ul class="fgrid" style="list-style:none;padding:0;margin:0">{cards}</ul>
  </div>
</section>
'''


# One "glass software" link back to the /glass-software/ pillar, on the pages that answer the same searches.
# Kept to a few pages on purpose (the footer already links it everywhere).
PILLAR_LINK = {
    'coglass-feature-orders': 'what glass software should do for a glass shop',
    'coglass-feature-quoting': 'how to choose glass software for quoting and pricing',
    'coglass-feature-suppliers': 'what to look for in glass software',
    'coglass-feature-invoicing': 'what glass software should cover, from quote to invoice',
    'coglass-for-merchants': 'glass software for merchants, shops and processors',
    'coglass-for-sealed-units': 'what glass software should do for sealed unit makers',
}


def pillar_html(slug):
    t = PILLAR_LINK.get(slug)
    return f'\n    <p style="margin:18px 0 0">New to this? Read <a href="/glass-software/">{e(t)}</a>.</p>' if t else ''


def feature_page(slug, d):
    d = CS.launch_data(d)
    live = CS.feature_live(slug)
    eyebrow = d['eyebrow'].replace('Feature — ', '')
    h1 = e(d['h1']) + (f' <span style="color:var(--accent)">{e(d["h1_accent"])}</span>' if d['h1_accent'] else '')
    if slug == 'coglass-feature-mobile':
        ctas = (f'<a class="btn acc lg" href="{app_store()}" rel="noopener">Download for iPhone &amp; iPad</a>'
                '<a class="btn lg" href="https://play.google.com/store/apps/details?id=com.coglass.app" rel="noopener">Get it on Google Play</a>')
        note = '<p class="fine">The app is for staff of companies that use Coglass — you sign in with the login your company gives you.</p>'
    else:
        ctas = trial_btn() + try_demo()
        note = try_note()
    steps = ''.join(f'<li><h3>{e(t)}</h3><p>{e(x)}</p></li>' for t, x in d['steps'])
    incl = ''
    for t, x in d['included']:
        if '— coming soon' in t:
            t = e(t.replace(' — coming soon', '')) + ' <span class="soon">Coming soon</span>'
        else:
            t = e(t)
        incl += f'<li><strong>{t}</strong>{e(x)}</li>'
    rel = related_html(exclude=slug)
    stories = stories_html(d)
    banner = '' if live else (
        '<div class="wrap"><p class="note" role="note" style="margin:18px auto 0"><strong>Coming soon.</strong> '
        f'{e(d.get("soon_note") or "This part of Coglass is on its way — it will be included in your plan when it launches. Everything else on this site works today.")}</p></div>')
    body = f'''{banner}<section class="hero">
  <div class="wrap grid">
    <div class="copy">
      <span class="eyebrow">{e(eyebrow)}{soon_badge(slug)}</span>
      <h1>{h1}</h1>
      <p class="lead">{e(d['lead'])}</p>
      <div class="ctas">{ctas}</div>
      {note}
      {trust(['14-day free trial' if CS.SELLING else 'No setup fee', 'iPhone, Android & web', 'Every feature on every plan'])}
    </div>
    <div class="visual">{visual_html(slug)}</div>
  </div>
</section>
{stories}<section class="sect">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">{e(d['steps_label'])}</span><h2>{e(d['steps_h2'])}</h2><p>{e(d['steps_sub'])}</p></div>
    <ol class="steps">{steps}</ol>{gallery_html(slug)}
  </div>
</section>
<section class="sect alt">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">{e(d['inc_label'])}</span><h2>{e(d['inc_h2'])}</h2><p>{e(d['inc_sub'])}</p></div>
    <ul class="incl">{incl}</ul>
  </div>
</section>
<section class="sect">
  <div class="wrap">
    <h2 style="font-size:22px">More of Coglass</h2>
    <ul class="related">{rel}</ul>{pillar_html(slug)}
  </div>
</section>
{cta_band(d['cta_h2'], d['cta_p'])}'''
    title = d['title']
    return layout(path=f'/{slug}.html', title=title, description=d['description'], body=body,
                  current=f'/{slug}.html', og_title=title.split(' | ')[0])


# While SHOW_DEMO is off, every sentence that offers the demo is reworded or dropped as the page is written, so no copy
# file needs editing and turning it back on restores them all. write() refuses to finish if any mention is left.
_DEMO_LINK = r'<a href="https://demo\.coglass\.app/login\?try=1" target="_blank" rel="noopener">'
_DEMO_SCRUB = [
    (r'<p>Want to look around first\? ' + _DEMO_LINK + r'Try the live demo</a>[^<]*</p>', ''),
    (r'<p>Want to see it working\? ' + _DEMO_LINK + r'Try the live demo</a> or (<a [^>]*>)([^<]*)</a>\.</p>',
     lambda m: f'<p>{"Want to see it working? " if m.group(2).startswith("start") else ""}'
               f'{m.group(1)}{m.group(2)[:1].upper()}{m.group(2)[1:]}</a>.</p>'),
    (r' To look around on your own first, ' + _DEMO_LINK + r'try the live demo</a>[^<]*', ''),
    (r', or ' + _DEMO_LINK + r'try the live demo</a> — no sign-up needed\.', '.'),
    (r', or ' + _DEMO_LINK + r'try the live demo</a>\.', '.'),
    (r' — or try the live demo first, no sign-up needed\.', '.'),
    (r', or try the live demo first — no sign-up needed\.', '.'),
    (r' — or try the live demo first\.', '.'),
    (r', or try the live demo\.', '.'),
    (r', and the live demo is open whenever suits you\.', '.'),
    (r'; the live demo is open whenever suits you, early morning or evening\.', '.'),
    (r' If you would rather look around first, try the live demo — no sign-up needed\.', ''),
    (r'Try the live demo, or email us and we will help you pick\.', 'Email us and we will help you pick.'),
    (r' Try the live demo first if you like\.', ''),
    (r'Try the live demo whenever you like — no sign-up and nothing to book\. ', ''),
    (r'Try the live demo to see it on a demo company(&#x27;|\')s jobs — no sign-up needed\.', 'Email us and we will show you round.'),
    (r'Try the live demo to see how it works on a demo company(&#x27;|\')s jobs; when', 'When'),
    (r'Try the live demo — a demo glazing company with every part of Coglass switched on, and no sign-up needed\.',
     'Email us and we will show you round — every part of Coglass is on every plan.'),
    (r'Try the live demo to see (.*?) — no sign-up needed\.', r'Email us and we will show you \1.'),
    (r'Try the live demo to see ', 'Email us and we will show you '),
]
_DEMO_LEFT = re.compile(r'live demo|demo\.coglass\.app', re.I)
DEMO_LEFTOVERS = []


def scrub_demo(rel, content):
    if SHOW_DEMO or not rel.endswith(('.html', '.json', '.txt', '.xml')):
        return content
    for pat, rep in _DEMO_SCRUB:
        content = re.sub(pat, rep, content)
    if _DEMO_LEFT.search(content):
        DEMO_LEFTOVERS.append(rel)
    return content


def write(rel, content):
    content = scrub_demo(rel, content)
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as fh:
        fh.write(content)
    print('wrote', rel)


def main():
    CS.set_us_live(US_LIVE)
    import country_pages
    ctx = dict(pricing_href=country_pages.pricing_href, related_html=related_html, soon_badge=soon_badge, big_phone=big_phone, phone_img=phone_img, visual_html=visual_html, RELATED=RELATED, layout=layout, e=e, trust=trust, shot=shot, cta_band=cta_band, phone=phone, panel=panel, IMG=IMG,
               ICON=ICON, TRIAL=TRIAL, TRIAL_TEXT=TRIAL_TEXT, SIGN_IN=SIGN_IN, CONTACT=CONTACT, PHONE=PHONE, PHONE_INTL=PHONE_INTL, SITE=SITE,
               trial_href=trial_href, trial_btn=trial_btn, app_store=app_store, try_demo=try_demo, try_note=try_note, TRY_DEMO=TRY_DEMO)
    cdir = os.path.join(SRC, 'content')
    for f in sorted(os.listdir(cdir)):
        slug = f[:-5]
        write(f'{slug}.html', feature_page(slug, json.load(open(os.path.join(cdir, f)))))
    for rel, html_ in pages.build(ctx).items():
        write(rel, html_)
    if DEMO_LEFTOVERS:
        sys.exit('SHOW_DEMO is off but the demo is still mentioned in: ' + ', '.join(DEMO_LEFTOVERS)
                 + ' — add a rewording to _DEMO_SCRUB in build.py.')


if __name__ == '__main__':
    main()
