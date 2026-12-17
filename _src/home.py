"""The home page (/) and /about/ — the Dec 2026 redesign (website review 3 Dec 2026, mockup
coglass-coord/reports/website-review-1203-mockup.html).

One worldwide home: no country chooser, local pages only in the footer. Centred hero with a big, readable
screenshot (the production board, cropped on phones), an honest proof strip instead of testimonials, who it's
for, three feature rows, the job flow, "Getting started" with the free data-load offer, the plans and the FAQ.
No founder photo yet (Dean, 3 Dec 2026) and no demo or video. Instead, "See it working" (17 Dec 2026, website review
fix #1): one job, start to finish, in six big readable screenshots, right under the hero — so a visitor can see the
product before signing up while the live demo stays hidden (build.SHOW_DEMO).
"""
import countries as CS
from countries import C
import country_pages as CP
import pricing

PROOF = [
    ('Made for glass', 'Not a general CRM with glass bolted on'),
    ('Office, phone & iPad', 'Web app, iPhone and Android apps'),
    ('Your data is safe', 'Hosted in Germany (EU), backed up every night'),
    ('Connects to Xero', 'Invoices, payments and supplier bills'),
    ('A UK company', 'Halliday Morrow Ltd, England'),
]

WHO = [
    ('Glaziers', 'Survey, quote, book the van, fit and get paid, with the office and the fitters looking at the same job.',
     '/coglass-feature-fitting.html'),
    ('Glass shops & merchants', 'Trade counter quotes, trade price lists, supplier orders and deliveries.',
     '/coglass-for-merchants.html'),
    ('Sealed unit makers', 'Double- and triple-glazed units priced by make-up and tracked pane by pane through production.',
     '/coglass-for-sealed-units.html'),
    ('Processors', 'Cutting, edgework, toughening and decorating on one board, made here or sent out.',
     '/coglass-feature-production.html'),
]

FLOW = [
    ('Enquiry', "Sizes read out of the customer's email for you"),
    ('Survey', 'Measured and drawn on the phone'),
    ('Quote', 'Priced from your list, accepted online'),
    ('Order', 'POs to suppliers with the drawing'),
    ('Make', 'Each pane through the workshop'),
    ('Fit', 'Booked, tracked, signed off'),
    ('Paid', 'Invoice sent, paid online, in Xero'),
]


# "See it working": (IMG key, step, caption, frame). frame: '' = landscape screen at full width,
# 't-doc' = a portrait PDF shown from the top, 't-phone' = a phone screen at phone size.
TOUR = [
    ('bench', 'Draw it', 'Each pane is drawn to size on its line — here an arched double-glazed top-light with Georgian '
     'bars — and the drawing prices the line.', ''),
    ('quote', 'Quote it', 'The customer gets a quote with the glass drawn on it, and accepts it online from the link or '
     'the QR code.', 't-doc'),
    ('production', 'Make it', 'Accepted jobs land on the production board. Outwork running late and units waiting for '
     'their panes are flagged.', ''),
    ('planning', 'Plan it', 'Surveys, fittings and deliveries booked across your teams, with the jobs ready to book '
     'listed beside them.', ''),
    ('tracking', 'Fit it', 'On the day, your customer gets an on-our-way text with a live tracking page.', 't-phone'),
    ('invoice', 'Get paid', 'Signed off on site, then invoiced — paid online and sent to Xero.', 't-doc'),
]


def tour(ctx):
    e = ctx['e']
    n = len(TOUR)
    chips, slides = '', ''
    for i, (key, step, cap, frame) in enumerate(TOUR, 1):
        src, alt, w, h = ctx['IMG'][key]
        cur = ' aria-current="step"' if i == 1 else ''
        pic = 'tour-pic ' + frame if frame else 'tour-pic'
        chips += f'<li><a href="#see-{i}"{cur}><span>{i}</span>{e(step)}</a></li>'
        slides += f'''<figure class="tour-slide" id="see-{i}" aria-label="Step {i} of {n}: {e(step)}">
        <div class="{pic}"><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" decoding="async"></div>
        <figcaption class="tour-cap"><p><b>{i}. {e(step)}.</b> {e(cap)}</p><a href="{src}" target="_blank" rel="noopener">Open full size<span class="sr-only"> (opens in a new tab)</span></a></figcaption>
      </figure>'''
    return f'''<section class="sect alt" id="see-it">
  <div class="wrap">
    <div class="sect-head c"><span class="kicker">See it working</span><h2>One job, start to finish</h2><p>Real Coglass screens, with a made-up customer. Swipe, or pick a step.</p></div>
    <div class="tour" data-tour>
      <ol class="tour-steps">{chips}</ol>
      <div class="tour-strip" tabindex="0" role="region" aria-label="Coglass screenshots, one job from start to finish">
      {slides}
      </div>
      <div class="tour-nav" hidden><button type="button" class="btn" data-tour-prev>← Previous</button><button type="button" class="btn" data-tour-next>Next →</button></div>
    </div>
  </div>
</section>'''


def _img(ctx, key, extra=''):
    e = ctx['e']
    src, alt, w, h = ctx['IMG'][key]
    return f'<img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" decoding="async"{extra}>'


def row(ctx, kicker, h2, p, items, pic, link, flip=False):
    e = ctx['e']
    lis = ''.join(f'<li>{e(x)}</li>' for x in items)
    return f'''<div class="hrow{' flip' if flip else ''}">
      <div class="txt">
        <span class="kicker">{e(kicker)}</span>
        <h2>{e(h2)}</h2>
        <p>{e(p)}</p>
        <ul class="checks">{lis}</ul>
        <a class="btn" href="{link[1]}">{e(link[0])}</a>
      </div>
      <div class="pic">{pic}</div>
    </div>'''


def support_card(ctx):
    return f'''<div class="founder">
      <h3>Talk to the people who build it</h3>
      <p>Coglass is built in England by a small UK team. Ring us, email us, or use the chat inside Coglass. We usually reply within one working day.</p>
      <p style="margin:0"><a href="mailto:{ctx['CONTACT']}">{ctx['CONTACT']}</a><br><a href="tel:+441215170383">{ctx['PHONE_INTL']}</a><br><span class="hours">Mon–Fri, UK office hours. Email any time.</span></p>
    </div>'''


def getting_started(ctx, alt=True):
    return f'''<section class="sect{' alt' if alt else ''}" id="start">
  <div class="wrap help">
    <div>
      <span class="kicker">Getting started</span>
      <h2>Switching is easier than you think</h2>
      <p class="sub">Most glass businesses come to us from spreadsheets, paper or old software. We'll help you move.</p>
      <ol class="steps3">
        <li><span>1</span><b>Start your trial.</b> Your own Coglass address is ready in minutes, with every feature switched on. No card needed.</li>
        <li><span>2</span><b>Send us your price list and customers.</b> One price list (a spreadsheet or a supplier PDF) and one customer list. We'll load them in for you, free — just ask in the chat bubble inside Coglass or email us.</li>
        <li><span>3</span><b>Book a free call.</b> Ring <a href="tel:+441215170383">{ctx['PHONE']}</a> or email <a href="mailto:{ctx['CONTACT']}?subject=Book%20a%20Coglass%20call">{ctx['CONTACT']}</a> and we'll set it up around how you work and show your team round.</li>
      </ol>
    </div>
    {support_card(ctx)}
  </div>
</section>'''


def page(ctx):
    e, site = ctx['e'], ctx['SITE']
    prod = _img(ctx, 'production', ' fetchpriority="high"')
    track = _img(ctx, 'tracking')
    proof = ''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in PROOF)
    who = ''.join(f'<li class="tile"><h3>{e(t)}</h3><p>{e(x)}</p><a href="{l}">More<span class="sr-only"> for {e(t.lower())}</span> →</a></li>'
                  for t, x, l in WHO)
    flow = ''.join(f'<li><b>{e(t)}</b>{e(x)}</li>' for t, x in FLOW)
    quote_pic = f'<div class="framed crop">{_img(ctx, "quote")}</div>'
    bench_pic = f'<div class="framed crop">{_img(ctx, "diamond")}</div>'
    plan_pic = f'<div class="framed">{_img(ctx, "planning")}</div>'
    rows = (row(ctx, 'Quotes', 'Draw it once. Quote it, order it, make it.',
                'Each pane is drawn to size in millimetres, with its shape, holes, cut-outs, Georgian bars or lead. The same '
                'drawing prices the line and goes on the quote, the purchase order and the cutting sheet.',
                ['Double- and triple-glazed make-ups, cavity and spacer on the line',
                 'Your own price lists, with trade prices and quantity breaks', 'The customer accepts the quote online'],
                quote_pic, ('See quoting', '/coglass-feature-quoting.html'))
            + row(ctx, 'Workshop', 'Every pane, tracked through the shop floor',
                  'When a job is ordered, each line lands on the production board with its own steps: what you make yourself and '
                  'what you buy in or send out. The shop-floor iPad shows the cut list and moves work on with a barcode scan.',
                  ['Late outwork and supplier glass flagged', 'Sealed units checked pane by pane', 'A barcode label on every pane'],
                  bench_pic, ('See production', '/coglass-feature-production.html'), flip=True)
            + row(ctx, 'Fitting', "Fitters who know where they're going",
                  'Customers pick the arrival times that suit them. Coglass suggests runs of nearby jobs. Fitters see their day on '
                  'the phone, sign off each pane with photos and a signature, and it keeps working with no signal.',
                  ['An on-our-way text with a live tracking link', 'Partial fits and re-orders flagged to the office',
                   'A draft invoice the moment the job is signed off'],
                  plan_pic, ('See planning and fitting', '/coglass-feature-scheduling.html')))
    faq_items = list(pricing.FAQ_START) + [pricing.FAQ_TEXT, CS.OFFLINE_FAQ, pricing.FAQ_TAX]
    body = f'''<section class="hero hero-c">
  <div class="wrap">
    <div class="copy">
      <span class="eyebrow">Software for glass &amp; glazing companies</span>
      <h1>Run your whole glass business in one system.</h1>
      <p class="lead">Quote with the glass drawn on every line, order from suppliers, track every pane through the workshop, book the fitting and get paid. For the office, the van and the shop floor.</p>
      <div class="ctas">{ctx['trial_btn']()}<a class="btn lg" href="#see-it">See it working</a></div>
      <ul class="ticks"><li>14 days free</li><li>No card needed</li><li>Cancel any time</li></ul>
    </div>
    <div class="hero-shot">
      <div class="shot"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div><div class="crop-phone">{prod}</div></div>
      <div class="hphone">{track}</div>
    </div>
  </div>
</section>
<section class="proof" aria-label="About Coglass">
  <div class="wrap"><ul>{proof}</ul></div>
</section>
{tour(ctx)}
<section class="sect" id="who">
  <div class="wrap">
    <div class="sect-head c"><span class="kicker">Who it's for</span><h2>Built for every kind of glass business</h2><p>Use as much or as little as you need. Every plan has every feature.</p></div>
    <ul class="tiles who" style="list-style:none;padding:0;margin:0">{who}</ul>
  </div>
</section>
<section class="sect alt" id="features">
  <div class="wrap">
    {rows}
    <p class="more-all"><a class="btn" href="/features/">See every feature</a> <a class="btn" href="/coglass-ipad.html">Coglass on the iPad</a> <a class="btn" href="/coglass-feature-mobile.html">The phone app</a></p>
  </div>
</section>
<section class="sect" id="how-a-job-flows">
  <div class="wrap">
    <div class="sect-head c"><span class="kicker">How a job flows</span><h2>From the first email to money in the bank</h2></div>
    <ol class="flow7">{flow}</ol>
  </div>
</section>
{getting_started(ctx)}
<section class="sect" id="pricing">
  <div class="wrap">
    <div class="sect-head c">
      <span class="kicker">Pricing</span>
      <h2>Simple monthly plans. Every feature on every plan.</h2>
      <p>Plans differ only by the size of your team and how much you put through Coglass. No setup fee, no contract.</p>
      {pricing.cur_switch()}
    </div>
    <div class="plans">{pricing.plan_cards(ctx)}</div>
    <div class="plan-notes">
      <p><strong>Free for 14 days, no card needed.</strong> Everything is switched on during the trial, with 50 SMS to try texting.</p>
      <p>{e(CS.EMAIL_LINE)}</p>
      <p>{e(CS.SMS_NOTE)} {e(CS.wa_note())}</p>
      <p>{pricing.two(e(pricing.TAX_GBP), e(pricing.TAX_EUR))}</p>
      <p><a href="/pricing/">Full pricing and what every plan includes →</a></p>
    </div>
  </div>
</section>
<section class="sect alt" id="faq">
  <div class="wrap" style="max-width:860px">
    <div class="sect-head c"><span class="kicker">Questions</span><h2>Before you start</h2></div>
    <div class="faq">{CP.faq_html(ctx, faq_items)}</div>
    <p style="margin-top:18px;text-align:center"><a href="/faq/">All questions and answers →</a></p>
  </div>
</section>
<section class="cta-band">
  <div class="wrap">
    <h2>See it on your own jobs</h2>
    <p>Set up in minutes. Every feature for 14 days.</p>
    <div class="ctas">{ctx['trial_btn']()}</div>
    <p style="margin:14px auto 0;font-size:14px">No card needed · Cancel any time · Questions? <a href="tel:+441215170383" style="color:inherit">{ctx['PHONE_INTL']}</a></p>
  </div>
</section>'''
    jsonld = {'@context': 'https://schema.org', '@graph': [
        CP.org(site),
        {'@type': 'WebSite', '@id': f'{site}/#website', 'url': f'{site}/', 'name': 'Coglass', 'publisher': {'@id': CP.ORG_ID}},
        dict(CP.software(site, f'{site}/', pricing.offers(site)), applicationSubCategory='Glass software',
             description='Software for glass and glazing companies — glaziers, glass shops, merchants, processors and sealed '
                         'unit makers: quoting, production, supplier orders, fitting and invoicing in one system.'),
    ]}  # FAQPage markup lives on /faq/ only.
    return ctx['layout'](path='/', title='Coglass — Software for Glass & Glazing Companies | Quotes, Production, Fitting, Invoicing',
                         description='Glazing software for glaziers, glass shops, merchants and sealed unit makers: quotes with the glass '
                                     'drawn, production, fitting and invoicing in one system. Free 14-day trial, no card needed.',
                         body=body, current='/', og_title='Coglass — run your whole glass business in one system', jsonld=jsonld,
                         lang='en', og_locale='en_GB', alternates=CP.alternates())


def about(ctx):
    e, site, CONTACT = ctx['e'], ctx['SITE'], ctx['CONTACT']
    body = f'''<section class="page-head"><div class="wrap"><h1>About Coglass</h1><p>Software for glass and glazing companies. Built in the UK, available worldwide.</p></div></section>
<article class="prose">
<h2>Who we are</h2>
<p>Coglass is made by Halliday Morrow Ltd, a small company in England. We build one thing: software that runs a glass business — the quote with the glass drawn on it, the supplier order, the workshop, the fitting and the invoice — so the office, the van and the shop floor all look at the same job.</p>
<p>It is made for glass from the ground up: sealed-unit make-ups, shapes, holes, cut-outs, Georgian bars and leaded lights are part of the system, not added on. Coglass is in English and measures in millimetres.</p>
<h2>Where your data lives</h2>
<ul>
  <li>Hosted on servers in Germany, in the EU, and backed up every night to a separate location.</li>
  <li>Each company has its own separate database.</li>
  <li>Your account stays readable after you cancel, and we only delete it when you ask. See our <a href="/privacy/">privacy policy</a> and <a href="/dpa/">data processing agreement</a>.</li>
</ul>
<h2>How support works</h2>
<p>Our team is in the UK. Email any time, call us Monday to Friday in UK office hours, or use the chat inside Coglass. We usually reply within one working day. When you start, we'll load your price list and customers for you and show your team round — no charge.</p>
<h2>Contact</h2>
<p><a href="mailto:{CONTACT}">{CONTACT}</a> · <a href="tel:+441215170383">{ctx['PHONE_INTL']}</a></p>
<p class="fine">Halliday Morrow Ltd, registered in England &amp; Wales, company no. 17358542 · VAT no. 526 4805 84 · Registered office: 39a The Riddings, Sutton Coldfield, B76 1RW, United Kingdom.</p>
</article>
{ctx['cta_band']('Try it on your own jobs', 'Every feature for 14 days, no card needed.')}'''
    jsonld = {'@context': 'https://schema.org', '@graph': [CP.org(site),
                                                          {'@type': 'AboutPage', 'url': f'{site}/about/', 'about': {'@id': CP.ORG_ID}}]}
    return ctx['layout'](path='/about/', title='About Coglass — software for glass & glazing companies',
                         description='Coglass is made by Halliday Morrow Ltd in England: software for glass and glazing companies, '
                                     'hosted in the EU, sold worldwide, with UK support.',
                         body=body, current='/about/', og_title='About Coglass', jsonld=jsonld)
