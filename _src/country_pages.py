"""The local pages (/uk/, /ie/, /au/, /nz/, /za/) and the global home (/).

Each local page is one page (Dec 2026): its pricing and questions live on the shared /pricing/ and /faq/
(see pricing.py); /xx/pricing/ and /xx/faq/ are 301s in nginx.conf. The local homes and / carry the hreflang cluster.
Copy lives in countries.py. Every trial button goes straight to the sign-up form (countries.SELLING).
"""
import countries as CS
import local_guides as LG
import pages
from countries import C, ORDER, PLAN_NAMES

ORG_ID = 'https://coglass.net/#org'
SIGNUP_URL = 'https://accounts.coglass.co.uk/subscribe'

def cpath(c, kind='home'):
    return f'/{c["slug"]}/'


def pricing_href(c=None):
    """/pricing/, opened in euro for an EU local page (Ireland)."""
    return '/pricing/?cur=eur' if c and c.get('currency') == 'EUR' else '/pricing/'


def alternates(kind='home'):
    """The hreflang cluster: the global home (x-default + plain en) and the five local homes.
    /pricing/ and /faq/ are one page for everyone and carry none."""
    out = [('en', '/')]
    for k in ORDER:
        for h in C[k]['hreflang']:
            out.append((h, cpath(C[k])))
    out.append(('x-default', '/'))
    return out


def org(site):
    return {'@type': 'Organization', '@id': ORG_ID, 'name': 'Coglass', 'legalName': 'Halliday Morrow Ltd',
            'url': f'{site}/', 'logo': f'{site}/assets/img/coglass-icon-512.png',
            'email': 'contact@coglass.co.uk', 'telephone': '+44 121 517 0383',
            'address': {'@type': 'PostalAddress', 'streetAddress': '39a The Riddings', 'addressLocality': 'Sutton Coldfield',
                        'postalCode': 'B76 1RW', 'addressCountry': 'GB'}}


def offers(site, c):
    return [{'@type': 'Offer', 'name': f'Coglass {n}', 'price': str(c['num'][k]), 'priceCurrency': c['currency'],
             'url': f'{site}/pricing/#plans',
             'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': str(c['num'][k]), 'priceCurrency': c['currency'],
                                    'unitText': 'MONTH', 'valueAddedTaxIncluded': False}}
            for n, k, _ in PLAN_NAMES]


def software(site, url, offer_list):
    return {'@type': 'SoftwareApplication', 'name': 'Coglass', 'applicationCategory': 'BusinessApplication',
            'operatingSystem': 'iOS, Android, Web', 'url': url, 'publisher': {'@id': ORG_ID}, 'offers': offer_list}


def plan_cta(ctx, c, k, n):
    """(href, label, new_tab): the trial sign-up form with this plan (and this local page's country) picked."""
    return ctx['trial_href'](None if c['key'] == 'global' else c, k), f'Start free trial<span class="sr-only"> on {n}</span>', False


def plans_html(ctx, c, full=True):
    e = ctx['e']
    out = ''
    for n, k, pop in PLAN_NAMES:
        lines = CS.plan_lines(k) if full else CS.plan_lines(k)[:4]
        new_tab = False
        if full:
            href, label, new_tab = plan_cta(ctx, c, k, n)
        else:
            href, label = pricing_href(c) + '#plans', f'See the {n} plan'
        tgt = ' target="_blank" rel="noopener"' if new_tab else ''
        out += (f'<div class="plan{" pop" if pop else ""}">{f"<span class=tag>{CS.POP_TAG}</span>" if pop else ""}<h3>{n}</h3>'
                f'<p class="pr">{c["prices"][k]}</p><p class="per">{c["per"]}</p>'
                f'<ul>{"".join(f"<li>{e(x)}</li>" for x in lines)}</ul>'
                f'<a class="btn{" acc" if pop else ""} block" href="{href}"{tgt}>{label}</a></div>')
    return out


def plan_notes(ctx, c):
    """The lines under the plan cards: currency, SMS countries, WhatsApp, email (Dean, 3 Dec 2026)."""
    e = ctx['e']
    lines = []
    if c.get('adaptive'):
        lines.append(CS.CHARGE_NOTE.replace('your own currency', e(c['local_ccy'])))
    lines += [CS.SMS_NOTE, CS.wa_note(), CS.EMAIL_LINE]
    return ''.join(f'<p class="fine" style="margin:8px 0 0">{e(x)}</p>' for x in lines)


def hero_ctas(ctx, c):
    return ctx['trial_btn'](c) + ctx['try_demo']()


def cta_band(ctx, c, h, p):
    e = ctx['e']
    ctas = ctx['trial_btn'](c) + ctx['try_demo']('btn ghost-light lg')
    return f'''<section class="cta-band">
  <div class="wrap">
    <h2>{e(h)}</h2>
    <p>{e(p)}</p>
    <div class="ctas">{ctas}</div>
    {ctx['try_note'](dark=True, trial=c['subscribe'])}
  </div>
</section>'''


def pricing_includes():
    """'orders and quoting, … the shop-floor iPad app and the customer portal.' — the portal only once
    it's live (countries.py PORTAL_LIVE); the coming-soon sentence after it covers the rest."""
    parts = ['orders and quoting', 'surveys', 'the work bench', 'production', 'supplier orders', 'scheduling', 'invoicing',
             'the phone app for fitters', 'the shop-floor iPad app']
    if CS.PORTAL_LIVE:
        parts.append('the customer portal')
    return ', '.join(parts[:-1]) + ' and ' + parts[-1] + '.'


def local_features(ctx, c):
    """The feature grid, minus things that only fit the UK today."""
    e, I = ctx['e'], ctx['ICON']
    out = ''
    for i, t, x, bs, l in pages.FEATURES:
        if c['key'] not in ('uk', 'global') and i in ('webshop', 'fleet'):
            continue  # webshop delivery coverage and MOT reminders are UK-only today
        if i == 'invoice':
            x = f'Deposit, proforma and final invoices with {c["tax"]}, payments recorded, and Xero.'
            bs = ['Overdue invoices flagged', f'{c["tax"]} on every invoice', 'Invoices and payments push to Xero']
        if i == 'chat':
            bs = (['Emails in your company name from day one', 'SMS under your company name', CS.wa('WhatsApp, with Messenger coming soon', 'WhatsApp coming soon')]
                  if c['key'] == 'uk' else ['Emails in your company name from day one', 'SMS and email updates', CS.wa('WhatsApp messages', 'WhatsApp coming soon')])
        # Customer portal / webshop: a "Coming soon" pill while they aren't live (countries.py).
        out += (f'<li class="fcard">{I[i]}<h3>{e(t)}{ctx["soon_badge"](i)}</h3><p>{e(x)}</p><ul>{"".join(f"<li>{e(b)}</li>" for b in bs)}</ul>'
                f'<a class="more" href="/{l}">{e(t)} in detail<span aria-hidden="true">&nbsp;→</span></a></li>')
    return out


def ai_note(ctx, c, pricing=False):
    """Coglass AI: a short note with a "Coming soon" pill (countries.AI_LIVE). UK pages only — the home
    page's feature section and the pricing page. Never added to a plan's included features."""
    if c['key'] != 'uk':
        return ''
    e = ctx['e']
    extra = CS.ai('', ' ' + CS.AI_SOON_TEXT + ((' ' + CS.AI_SOON_PRICING) if pricing else ''))
    return (f'<div class="note" id="coglass-ai"><strong>Coglass AI</strong>{ctx["soon_badge"]("ai")} '
            f'{e(CS.AI_TEXT + extra)}</div>')


def faq_html(ctx, items):
    e = ctx['e']
    return ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)


def faq_ld(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def smart_scheduling_html(ctx, alt=True):
    """The "Smart scheduling" split section on every home page (country homes and the global home)."""
    return f'''<section class="sect{' alt' if alt else ''}" id="smart-scheduling">
  <div class="wrap split">
    <div class="split-text">
      <span class="kicker">Smart scheduling</span>
      <h2>Book the week without ringing round</h2>
      <p>Send customers a link and they tick the arrival times that suit them. Coglass groups nearby jobs into runs on the days they are free, and when you book someone it shows other ready jobs a few minutes from their route.</p>
      <ul class="checks"><li>Customers pick their own arrival windows</li><li>Suggested runs by area, on the days customers are free</li><li>Nearby jobs, with the extra driving for each</li><li>Schools and offices marked anytime, so you don't have to ask</li></ul>
      <a class="btn" href="/coglass-feature-scheduling.html#smart-scheduling">See smart scheduling</a>
    </div>
    <div>{ctx['panel']('Suggested runs · next 14 days', [('f', 'Run 1 · Tuesday', '4 jobs close together · 6h 30m · 3 of 4 customers free'), ('s', 'Run 2 · Wednesday', '3 jobs · 5h · all 3 customers free'), ('d', 'Nearby jobs for Gary · Thursday', '+8 min · Fitting · Fernbrook Primary · Anytime')], 'Drawn illustration of suggested runs and nearby jobs.')}</div>
  </div>
</section>'''


# ---------------------------------------------------------------------------- country home
def country_home(ctx, c):
    e, site = ctx['e'], ctx['SITE']
    src, alt, w, h = ctx['IMG']['planning']
    hero_img = f'<div class="shot"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" fetchpriority="high"></div>'
    img = lambda k: f'<div class="framed"><img src="{ctx["IMG"][k][0]}" alt="{e(ctx["IMG"][k][1])}" width="{ctx["IMG"][k][2]}" height="{ctx["IMG"][k][3]}" decoding="async"></div>'
    proof = ''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in c['proof'])
    why = ''.join(f'<li class="tile"><h3>{e(t)}</h3><p>{e(x)}</p></li>' for t, x in c['why'])
    trust_items = ['Phone, iPad & web apps', 'Xero connected', 'No setup fee'] if c['key'] == 'uk' else \
        ['Phone, iPad & web apps', 'Pay in your own currency' if c.get('adaptive') else f'Priced in {c["currency"]}',
         f'UK-based team supporting {c["in_name"]}']
    crown = ''
    if c.get('crown'):
        crown = ('<p class="fine" style="margin-top:14px">Also covers the Isle of Man, Jersey, Guernsey and Gibraltar — '
                 f'<a href="/pricing/billing/#crown">how VAT works there</a>.</p>')
    faq_items = c['faq']
    body = f'''<section class="hero">
  <div class="wrap grid">
    <div class="copy">
      <span class="eyebrow">{c['eyebrow']}</span>
      <h1>{e(c['h1'])}</h1>
      <p class="lead">{e(c['lead'])}</p>
      <div class="ctas">{hero_ctas(ctx, c)}</div>
      {ctx['try_note'](trial=c['subscribe'])}
      {ctx['trust'](trust_items)}{crown}
    </div>
    <div class="visual">{hero_img}{ctx['phone']('Today · Gary', [('f', '08:00 Fitting', 'School · 1h 30m'), ('s', '10:30 Survey', 'Kitchen + bay · 45m'), ('f', '13:00 Fitting', 'Offices · 2h')])}</div>
  </div>
</section>
<section class="strip" aria-label="At a glance">
  <div class="wrap"><ul>{proof}</ul></div>
</section>
<section class="sect">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Coglass in {e(c['in_name'])}</span><h2>{e(c['why_h2'])}</h2><p>{e(c['support'])}</p></div>
    <ul class="tiles why" style="list-style:none;padding:0;margin:0">{why}</ul>
  </div>
</section>
<section class="sect alt">
  <div class="wrap split">
    <div class="split-text">
      <span class="kicker">The work bench</span>
      <h2>Draw it once. Quote it, order it, make it.</h2>
      <p>Each pane is drawn to size in mm with its shape, holes, cut-outs, Georgian bars or leaded lights. The same drawing prices the line, goes on the quote, the supplier's purchase order and the workshop's cutting sheet.</p>
      <ul class="checks"><li>Full double- and triple-glazed unit make-ups, cavity set per line</li><li>Edgework, toughening, laminating — in-house or bought in</li><li>Trade price lists and quantity breaks applied automatically</li></ul>
      <a class="btn" href="/coglass-feature-glass-specs.html">See glass specs</a>
    </div>
    {img('bench')}
  </div>
</section>
<section class="sect">
  <div class="wrap split rev">
    <div class="split-text">
      <span class="kicker">The workshop</span>
      <h2>The whole shop floor on one board</h2>
      <p>Every line lands on the production board when the job is ordered, with its own route through your workshop — built from what you make yourself and what you buy in or send out. Tick each step as it's done; at the bench, the shop-floor iPad shows the cut list and moves work on with a barcode scan.</p>
      <ul class="checks"><li>Stations and steps set up from how you work</li><li>Outwork and toughening tracked until it's back</li><li>Sealed units checked pane by pane</li></ul>
      <a class="btn" href="/coglass-feature-production.html">See production</a>
    </div>
    <div>{ctx['visual_html']('coglass-feature-production')}</div>
  </div>
</section>
<section class="sect alt">
  <div class="wrap split">
    <div class="split-text">
      <span class="kicker">Coglass on the iPad</span>
      <h2>Run the whole business from an iPad</h2>
      <p>The office CRM in Safari, the production board at the bench, a trade counter with live pricing, and surveys and fittings on site — all on the same jobs.</p>
      <ul class="checks"><li>Quotes, the planner and invoices in the browser</li><li>Cut list, scan to advance and sealed-unit steps in the workshop</li><li>Counter sales signed for on screen</li></ul>
      <a class="btn" href="/coglass-ipad.html">Coglass on the iPad</a>
    </div>
    <div class="ipad-frame"><img src="{ctx['IMG']['ipad-planner'][0]}" alt="{e(ctx['IMG']['ipad-planner'][1])}" width="1600" height="1112" decoding="async"></div>
  </div>
</section>
<section class="sect alt" id="features">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Everything in Coglass</span><h2>From the first enquiry to the final payment</h2><p>Every plan includes all of it. Plans differ by how many people use Coglass and how much you put through it.</p></div>
    <ul class="fgrid" style="list-style:none;padding:0;margin:0">{local_features(ctx, c)}</ul>
    {pages.more_features_html(ctx)}
  </div>
</section>
{pages.flow_html(ctx)}
{smart_scheduling_html(ctx)}
<section class="sect">
  <div class="wrap split">
    <div class="split-text">
      <span class="kicker">For the team on the road</span>
      <h2>A phone app made for fitters</h2>
      <p>Today's jobs, surveys drawn on the phone, per-pane sign-off with photos and a signature, clock in and out — and it keeps working with no signal.</p>
      <div class="ctas">
        <a class="btn acc" href="{ctx['app_store'](c['code'])}" rel="noopener">Download for iPhone &amp; iPad</a>
        <a class="btn" href="https://play.google.com/store/apps/details?id=com.coglass.app" rel="noopener">Get it on Google Play</a>
      </div>
      <p class="fine">Staff sign in with the login their company gives them. <a href="/coglass-feature-mobile.html">More about the app</a>.</p>
    </div>
    {ctx['big_phone']('Fitting · Northgate School', [('f', 'Classroom 1 — left', 'Fitted · 2 photos'), ('f', 'Classroom 1 — right', 'Fitted'), ('d', 'Corridor', 'Not fitted · broken — re-order'), ('', 'Customer signature', 'Signed 11:42')])}
  </div>
</section>
<section class="sect alt">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Pricing in {e(c['in_name'])}</span><h2>Simple monthly plans</h2><p>Every plan includes the web app, the phone app for fitters and the shop-floor iPad app. {e(c['price_basis'])} {e(CS.CHARGE_NOTE.replace('your own currency', c['local_ccy'])) + ' ' if c.get('adaptive') else ''}No setup fee, no minimum term.</p></div>
    <div class="plans">{plans_html(ctx, c, full=False)}</div>
  </div>
</section>
{LG.guides_section(ctx, c)}<section class="sect">
  <div class="wrap" style="max-width:860px">
    <div class="sect-head"><span class="kicker">Questions</span><h2>Coglass in {e(c['in_name'])}: common questions</h2></div>
    <div class="faq">{faq_html(ctx, faq_items)}</div>
    <p style="margin-top:18px"><a href="/faq/">More questions and answers →</a> · <a href="{pricing_href(c)}">Pricing</a> · <a href="/pricing/billing/">Tax and billing details</a></p>
  </div>
</section>
{cta_band(ctx, c, 'See it on your own kind of jobs', ('Start a 14-day trial and set Coglass up with the glass you sell — or try the live demo first, no sign-up needed.' if c['subscribe'] else "Try the live demo to see a glazing company's day in Coglass — no sign-up needed."))}'''
    url = site + cpath(c, 'home')
    jsonld = {'@context': 'https://schema.org', '@graph': [org(site), software(site, url, offers(site, c)), faq_ld(faq_items)]}
    return ctx['layout'](path=cpath(c, 'home'), title=c['title'], description=c['description'], body=body,
                         current=cpath(c, 'home'), og_title=c['title'].split(' | ')[0] + ' — every glass job, from enquiry to paid',
                         jsonld=jsonld, lang=c['lang'], og_locale=c['og_locale'], alternates=alternates('home'), country=c)


# ---------------------------------------------------------------------------- choosers
GLOBAL_FAQ = [
    CS.LANGUAGE_FAQ,
    ('Is Coglass built for glass and glazing companies?', 'Yes. It holds full sealed-unit make-ups (double and triple glazed, cavity, '
     'spacer, gas), every edge and shape, and a drawing canvas for holes, Georgian bars, lead and diamond — plus a 1:1 lay-under '
     'template the factory copies onto the glass. It is not a general CRM adapted to glass.'),
    CS.OFFLINE_FAQ,
    ('Does it work on iPhone, Android and the web?', 'Yes — the office uses the web app in a browser, fitters use the iPhone or '
     'Android app, and the workshop uses the shop-floor app on an iPad.'),
    CS.XERO_FAQ,
    CS.SETUP_FAQ,
    CS.EMAIL_FAQ,
    CS.TEXT_FAQ,
    ('Who makes Coglass?', 'Halliday Morrow Ltd, a company registered in England & Wales. Our team is in the UK and supports '
     'customers wherever they are, in UK office hours.'),
]


def global_home(ctx):
    e, I, site = ctx['e'], ctx['ICON'], ctx['SITE']
    tiles = [
        ('shaped', 'Shaped glass', 'Arches, gables, holes and cut-outs drawn to size and priced.', 'coglass-feature-glass-specs.html'),
        ('georgian', 'Georgian & lead', 'Georgian bars, square and diamond leaded lights, drawn on the pane.', 'coglass-feature-glass-specs.html'),
        ('igu', 'Sealed-unit make-ups', 'Glass per leaf, cavity, spacer and gas on every line.', 'coglass-for-sealed-units.html'),
        ('po', 'Supplier POs', 'Order glass in a click, with the drawing on the PO.', 'coglass-feature-suppliers.html'),
        ('ipad', 'Runs on an iPad', 'Office, shop floor, trade counter and site — the whole business on one device.', 'coglass-ipad.html'),
    ]
    tiles_html = ''.join(f'<li class="tile">{I[i]}<h3>{e(t)}</h3><p>{e(x)}</p><a href="/{l}">More<span class="sr-only"> about {e(t.lower())}</span> →</a></li>' for i, t, x, l in tiles)
    aud = [
        ('glazier', 'Glaziers', 'Survey, quote, book the van, fit and get paid — office, site and workshop in step.', 'coglass-feature-fitting.html', 'How fitting works'),
        ('merchant', 'Glass merchants', 'Trade counter, trade price lists, stock and deliveries.', 'coglass-for-merchants.html', 'Coglass for merchants'),
        ('igu', 'Sealed unit makers', 'Take and price double- and triple-glazed units by make-up, then track them through production.', 'coglass-for-sealed-units.html', 'Coglass for unit makers'),
        ('processor', 'Processors', 'Cutting, edgework, toughening and unit sealing on one board — in-house or bought-in.', 'coglass-feature-production.html', 'The production board'),
    ]
    aud_html = ''.join(f'<li class="tile">{I[i]}<h3>{e(t)}</h3><p>{e(x)}</p><a href="/{l}">{e(lt)} →</a></li>' for i, t, x, l, lt in aud)
    src, alt, w, h = ctx['IMG']['planning']
    hero_img = f'<div class="shot"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" fetchpriority="high"></div>'
    body = f'''<section class="hero">
  <div class="wrap grid">
    <div class="copy">
      <span class="eyebrow">Software for glass &amp; glazing companies</span>
      <h1>Glass software that runs every job, from enquiry to paid.</h1>
      <p class="lead">Coglass is glass software for glass shops, glaziers, merchants, processors and sealed unit makers. Quote with the glass drawn on every line, order from your suppliers, track every pane through the workshop, book the fitting and send the invoice — one system for the office, the van and the workshop.</p>
      <div class="ctas">{ctx['trial_btn']()}{ctx['try_demo']()}</div>
      {ctx['try_note']()}
      {ctx['trust'](['Phone, iPad & web apps', 'Xero connected', 'Pay in your own currency'])}
    </div>
    <div class="visual">{hero_img}{ctx['phone']('Today · Gary', [('f', '08:00 Fitting', 'School · 1h 30m'), ('s', '10:30 Survey', 'Kitchen + bay · 45m'), ('f', '13:00 Fitting', 'Offices · 2h')])}</div>
  </div>
</section>
<section class="sect">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Made for glass</span><h2>Made for glass, not bolted on</h2><p>The things a general CRM can't do — drawn, priced and sent to the supplier properly.</p></div>
    <ul class="tiles" style="list-style:none;padding:0;margin:0">{tiles_html}</ul>
    <p style="margin:22px 0 0">Choosing a system? Read <a href="/glass-software/">what glass software should do for a glass business</a> — and the questions to ask before you buy.</p>
  </div>
</section>
<section class="sect alt">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">What your customers receive</span><h2>Quotes and invoices that look the part</h2><p>Your logo and details, the drawing on every line, and a link to accept the quote online.</p></div>
    <div class="docs">
      <figure style="margin:0"><div class="doc"><img src="{ctx['IMG']['quote'][0]}" alt="{e(ctx['IMG']['quote'][1])}" width="{ctx['IMG']['quote'][2]}" height="{ctx['IMG']['quote'][3]}" decoding="async"></div><figcaption class="cap">Quotation 0101 from the demo company Example Glazing Ltd (made-up details): an arched top-light with Georgian bars, two side panels and a splashback with two holes, £550.37 inc VAT.</figcaption></figure>
      <figure style="margin:0"><div class="doc"><img src="{ctx['IMG']['invoice'][0]}" alt="{e(ctx['IMG']['invoice'][1])}" width="{ctx['IMG']['invoice'][2]}" height="{ctx['IMG']['invoice'][3]}" decoding="async"></div><figcaption class="cap">The matching invoice, INV-0042, for the same job: £550.37.</figcaption></figure>
    </div>
  </div>
</section>
<section class="sect">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Who it's for</span><h2>One system for every kind of glass business</h2></div>
    <ul class="tiles" style="list-style:none;padding:0;margin:0">{aud_html}</ul>
  </div>
</section>
<section class="sect alt" id="features">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Everything in Coglass</span><h2>From the first enquiry to the final payment</h2><p>Every plan includes all of it. Plans differ by how many people use Coglass and how much you put through it.</p></div>
    <ul class="fgrid" style="list-style:none;padding:0;margin:0">{local_features(ctx, dict(key='global', tax='VAT or GST'))}</ul>
    {pages.more_features_html(ctx)}
  </div>
</section>
{pages.flow_html(ctx)}
{smart_scheduling_html(ctx)}
<section class="sect">
  <div class="wrap" style="max-width:860px">
    <div class="sect-head"><span class="kicker">Questions</span><h2>Frequently asked questions</h2></div>
    <div class="faq">{faq_html(ctx, GLOBAL_FAQ)}</div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap">
    <h2>See it on your own kind of jobs</h2>
    <p>Start a 14-day free trial with every feature switched on. No card needed.</p>
    <div class="ctas">{ctx['trial_btn']()}{ctx['try_demo']('btn ghost-light lg')}</div>
    {ctx['try_note'](dark=True)}
  </div>
</section>'''
    all_offers = offers(site, C['uk']) + offers(site, C['ie'])
    jsonld = {'@context': 'https://schema.org', '@graph': [
        org(site),
        {'@type': 'WebSite', '@id': f'{site}/#website', 'url': f'{site}/', 'name': 'Coglass', 'publisher': {'@id': ORG_ID}},
        dict(software(site, f'{site}/', all_offers), applicationSubCategory='Glass software',
             description='Glass software for glaziers, glass shops, merchants, processors and sealed unit makers: quoting, '
                         'production, supplier orders, fitting and invoicing in one system.'),
        faq_ld(GLOBAL_FAQ),
    ]}
    return ctx['layout'](path='/', title='Glass Software for Glaziers & Glass Shops | Coglass',
                         description='Glass software for glaziers, glass shops, merchants and sealed unit makers: quotes with the glass '
                                     'drawn, production, fitting and invoicing in one system.',
                         body=body, current='/', og_title='Coglass — every glass job, from enquiry to paid', jsonld=jsonld,
                         lang='en', og_locale='en_GB', alternates=alternates('home'))


def build(ctx):
    import pricing
    out = {'index.html': global_home(ctx)}
    out.update(pricing.build(ctx))
    for k in ORDER:
        c = C[k]
        out[f'{c["slug"]}/index.html'] = country_home(ctx, c)
        for g in LG.guides_for(c):
            out[f'{c["slug"]}/{g["slug"]}/index.html'] = LG.guide_page(ctx, c, g, org, cta_band)
    return out


def sitemap_entries():
    """(path, priority, changefreq, alternates or None)"""
    out = [('/', '1.0', 'weekly', alternates()), ('/pricing/', '0.9', 'monthly', None),
           ('/pricing/billing/', '0.5', 'monthly', None), ('/faq/', '0.7', 'monthly', None)]
    for k in ORDER:
        c = C[k]
        out.append((cpath(c), '0.8', 'weekly', alternates()))
        # Local guides have no equivalent in other countries: no hreflang alternates.
        out += [(LG.gpath(c, g), '0.7', 'monthly', None) for g in LG.guides_for(c)]
    return out
