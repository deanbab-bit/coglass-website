"""The US section (/us/): home, pricing, the glass weight & price calculator. Guides are in local_guides.py (GUIDES['us']).

Built hidden while build.US_LIVE is False (countries.set_us_live): every page is noindex (no canonical), not linked from
the nav, footer or country links, not in sitemap.xml and not in the hreflang cluster. With US_LIVE True the pages are
linked from the footer's country links, listed in the sitemap, indexable, and /us/ joins the home-page hreflang cluster
as en-US.

Copy rules (website-us-section brief, Dec 2026): only what a US company gets today — inches & fractions, square-foot
and linear-foot pricing, sales tax by state/area + exempt customers, US dates and words, US federal holidays and PTO,
a JHA for installation and delivery jobs (PDF), safety glass described to ANSI Z97.1 / CPSC 16 CFR 1201 in the
catalog and design checks (never "marks"), the installer phone app, $65 / $189 / $379 a month for the whole
shop, 14-day trial with no card, free data load, QuickBooks Online export files (one-click sync coming soon), Xero sync,
two-way texting included (50 / 300 / 750 texts a month) once the shop's US texting number is registered ($39 one-off
+ $10/month for the number). No reviews, customer counts, awards or "trusted by"; no competitor names; no WhatsApp
allowances; never name a customer. No App Store button: the iPhone app isn't listed in the US App Store yet (on the
US_LIVE flip checklist in build.py). /us/pricing/ must not link /pricing/billing/ (pounds, no US tax row).
Pictures are drawn panels in US words — the real screenshots show pounds, VAT and millimetres.
"""
import countries as CS
import local_guides as LG
import country_pages as CP
from countries import C, PLAN_NAMES

US = C['us']
HOME = '/us/'
PRICING = '/us/pricing/'
CALC = '/us/glass-weight-calculator/'

# Plan allowances are the same as everywhere (texts included, Dean 7 Dec 2026), in US words.
PLAN_LINES = {
    'starter': ['1 office login', '2 installers on the phone app', '150 orders a month', '1 email inbox', '1 shop-floor device', '50 texts a month*'],
    'professional': ['3 office logins', '8 installers on the phone app', '500 orders a month', '3 email inboxes', '2 shop-floor devices', '300 texts a month*'],
    'business': ['7 office logins', '12 installers on the phone app', '1,500 orders a month', '7 email inboxes', '4 shop-floor devices', '750 texts a month*'],
}
PLAN_FOR = {
    'starter': 'For a one-truck glazier or a small shop.',
    'professional': 'For a busy shop with a few install crews.',
    'business': 'For fabricators, distributors and larger shops.',
}
LOGINS = {'starter': (1, 2), 'professional': (3, 8), 'business': (7, 12)}

TRIAL_LINE = ('Free for 14 days, no card needed. Every feature is switched on during the trial. Pick a plan when you sign up '
              '— you can change plan any time. If you don\'t add a card by day 14, the trial simply ends.')
TEXTS_NOTE = ('*Two-way texting from your own US business number. Texting starts once your US texting number is registered '
              'with the carriers — usually a few days. Until then, quotes and updates go by email.')
SETUP_LINE = ('We\'ll load your price list and customers for you, free: send one price list (a spreadsheet or a supplier PDF) '
              'and one customer list.')

FAQ = [
    ('Is Coglass built for US glass shops?',
     'Yes. Sizes are typed in inches and fractions, glass is priced per square foot and edgework per linear foot, sales tax '
     'is set by state or local area, tax-exempt customers are marked with their certificate on file, and the app uses US words and dates — installer, tempered, '
     'grilles, ZIP code, MM/DD/YYYY. It is built for glass work, not a general CRM adapted to it.'),
    ('Is it really priced per shop, not per user?',
     'Yes. Starter is $65 a month with 1 office login and 2 installers on the phone app, Professional $189 with 3 and 8, '
     'Business $379 with 7 and 12. Need one more? An extra office login is $39 a month and an extra installer $8 a month.'),
    ('Does it work with QuickBooks Online?', CS.US_QBO.replace('Works with', 'Yes — Coglass works with')),
    ('Does it work with Xero?', 'Yes. Invoices, payments and supplier bills sync to Xero directly, coded to the accounts and '
     'tax rates you choose from your own Xero organization.'),
    ('How does the trial work?', 'Sign up with your work email and confirm it — no card needed. You get 14 days with every '
     'feature switched on. Add a card before day 14 to keep going; if you don\'t, the trial just stops and nothing is charged.'),
    ('Can I text my customers?', 'Yes. Every plan includes two-way texting from your own US business number — 50 texts a '
     'month on Starter, 300 on Professional and 750 on Business — and customers can text back. US carriers require each '
     'business texting number to be registered: your US texting number is $39 one-off + $10/month (carrier registration), '
     'and texting starts once it is registered, usually within a few days. Quotes, invoices and updates go by email from '
     'day one.'),
    ('Does the installer app work without signal?', 'Yes. Site measures — sizes, drawings, photos, access notes and GPS — and '
     'installation sign-offs are saved on the phone and sync when you are back in coverage. The shop-floor iPad keeps working '
     'if the shop Wi-Fi drops. The office web app needs an internet connection.'),
    ('Can you help us set it up?', 'Yes. ' + SETUP_LINE + ' Ask in the chat bubble inside Coglass or email us; we usually have '
     'them in within two working days. There is no setup fee.'),
    ('Will emails come from my own address?', CS.EMAIL_FAQ[1]),
    ('Where is my data kept?', 'On servers in Germany, in the EU, with nightly backups kept off-site. Each company has its own '
     'separate database.'),
    ('What hours is support?', 'Our team is in the UK, 5 to 8 hours ahead of US time zones (more for Alaska and '
     'Hawaii), so our working day is your morning. Email any time or use the chat inside Coglass; we usually reply within one UK working day. There is no extra '
     'charge.'),
]

WHY = [
    ('Inches, fractions and square feet', 'Type sizes the way you measure them — 36 1/2 × 48 3/4. Glass is priced per square '
     'foot, edgework and spacer per linear foot, and quotes read in inches.'),
    ('Sales tax done properly', 'Set sales tax by state or local area, and mark tax-exempt customers and keep their '
     'certificate on file, so their quotes and invoices leave it off.'),
    ('US words, dates and holidays', 'Installer, tempered, grilles, ZIP code, MM/DD/YYYY dates and 12-hour times — plus PTO '
     'and US federal holidays on the team calendar.'),
    ('Safety glass and JHA', 'Safety glass is described to ANSI Z97.1 / CPSC 16 CFR 1201 in your product catalog and '
     'design checks, and there is a Job Hazard Analysis (JHA) for installation and delivery jobs, as a PDF.'),
    ('QuickBooks Online and Xero', CS.US_QBO + ' Xero direct sync is live.'),
    ('Two-way texting included', 'Text customers from your own US business number, and they can text back — 50, 300 or 750 '
     'texts a month by plan. Your US texting number (carrier registration) is $39 one-off + $10/month.'),
]


def _plan_cards(ctx, full=True):
    e = ctx['e']
    out = ''
    for n, k, pop in PLAN_NAMES:
        lines = PLAN_LINES[k] if full else PLAN_LINES[k][:3] + [PLAN_LINES[k][-1].rstrip('*')]
        href, label = ((ctx['trial_href'](US, k), f'Start free trial<span class="sr-only"> on {n}</span>') if full
                       else (PRICING + '#plans', f'See the {n} plan'))
        for_line = f'<p class="for">{e(PLAN_FOR[k])}</p>' if full else ''
        out += (f'<div class="plan{" pop" if pop else ""}">{f"<span class=tag>{CS.POP_TAG}</span>" if pop else ""}<h3>{n}</h3>'
                f'{for_line}<p class="pr">{US["prices"][k]}</p><p class="per">{US["per"]}</p>'
                f'<ul>{"".join(f"<li>{e(x)}</li>" for x in lines)}</ul>'
                f'<a class="btn{" acc" if pop else ""} block" href="{href}">{label}</a></div>')
    return out


def _offers(site):
    return [{'@type': 'Offer', 'name': f'Coglass {n}', 'price': str(US['num'][k]), 'priceCurrency': 'USD',
             'url': f'{site}{PRICING}#plans',
             'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': str(US['num'][k]), 'priceCurrency': 'USD',
                                    'unitText': 'MONTH'}}
            for n, k, _ in PLAN_NAMES]


def _split(ctx, kicker, h2, p, items, visual, link=None, rev=False, alt=False):
    e = ctx['e']
    more = f'<a class="btn" href="{link[1]}">{e(link[0])}</a>' if link else ''
    checks = ''.join(f'<li>{e(x)}</li>' for x in items)
    return f'''<section class="sect{" alt" if alt else ""}">
  <div class="wrap split{" rev" if rev else ""}">
    <div class="split-text">
      <span class="kicker">{e(kicker)}</span>
      <h2>{e(h2)}</h2>
      <p>{e(p)}</p>
      <ul class="checks">{checks}</ul>
      {more}
    </div>
    <div>{visual}</div>
  </div>
</section>'''


def home(ctx):
    e, site = ctx['e'], ctx['SITE']
    hero_visual = ctx['panel']('Quote · kitchen window', [
        ('s', 'IGU 1/4" Clear / 1/4" Low-E · 1/2" Argon · Black spacer', '36 1/2" × 48 3/4" · 12.36 sq ft'),
        ('s', 'Tempered · flat polished edge', '14.2 linear ft of edgework'),
        ('f', 'Sales tax · Austin, TX · 8.25%', 'Tax-exempt customers skip it'),
    ], 'Drawn illustration of a quote line.') + ctx['phone']('Today · Mike', [
        ('f', '8:00 AM Installation', 'Elementary school · 1h 30m'), ('s', '10:30 AM Site measure', 'Kitchen + bay · 45m'),
        ('f', '1:00 PM Installation', 'Offices · 2h')])
    proof = ''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in [
        ('From $65', 'a month for the whole shop'), ('Every feature', 'on every plan'), ('14 days free', 'no card needed'),
        ('iPhone · Android · web', '')])
    why = ''.join(f'<li class="tile"><h3>{e(t)}</h3><p>{e(x)}</p></li>' for t, x in WHY)
    rows = ''.join(
        f'<tr><th scope="row">{n}</th><td>{o} office + {i} installers</td><td>{US["prices"][k]} a month</td>'
        f'<td>${(o + i) * 50:,} a month</td></tr>'
        for n, k, _ in PLAN_NAMES for o, i in [LOGINS[k]])
    bench = _split(ctx, 'The work bench', 'Draw it once. Quote it, order it, make it.',
                   'Each lite is drawn to size in inches with its shape, holes, notches and grilles. The same drawing prices the '
                   'line, goes on the quote, the supplier\'s purchase order and the shop\'s cutting sheet.',
                   ['IGU make-ups with the airspace, gas and spacer set per line', 'Edgework, tempering and laminating — in-house or sent out',
                    'Trade price lists and quantity breaks for contractor customers'],
                   ctx['panel']('Work bench · shower door', [
                       ('s', '3/8" Clear Tempered · 28" × 76"', '14.78 sq ft · flat polished edge, 17.3 linear ft'),
                       ('s', '2 hinge notches · 1 handle hole', 'Positions drawn in inches'),
                       ('d', 'Tempering · sent out', 'Purchase order to your fabricator, tracked until it\'s back'),
                   ], 'Drawn illustration of the work bench.'))
    installer = _split(ctx, 'For the crew on the road', 'An installer app that works with no signal',
                       'Today\'s jobs, site measures drawn on the phone, sign-off for every lite with photos and the customer\'s '
                       'signature, and clock in and out. It all keeps working in a basement or a new build with no signal.',
                       ['Sizes, drawings, photos, GPS and access notes per opening', 'Installed, partly done or not installed — with the reason',
                        'Re-orders flagged back to the office', 'A Job Hazard Analysis (JHA) for installation and delivery jobs, as a PDF'],
                       ctx['big_phone']('Installation · Oak Street School', [
                           ('f', 'Classroom 1 — left', 'Installed · 2 photos'), ('f', 'Classroom 1 — right', 'Installed'),
                           ('d', 'Corridor', 'Not installed · broken — re-order'), ('', 'Customer signature', 'Signed 11:42 AM')]),
                       rev=True, alt=True)
    shop = _split(ctx, 'The shop floor', 'The whole shop on one board',
                  'Every line lands on the production board when the job is ordered, with its own route through your shop. At '
                  'the bench, the shop-floor iPad shows the cut list and moves work on with a barcode scan.',
                  ['Steps set up from how your shop works', 'Glass out for tempering tracked until it\'s back',
                   'Barcode labels on every lite, scanned to move work on'],
                  ctx['panel']('Shop floor', [
                      ('s', '#0106 · 2 lites', 'Cut ✓ · Edgework ✓ · Out for tempering — back Thu'),
                      ('f', '#0107 · IGU', 'Waiting for lites — 1 of 2 in · then seal'),
                      ('d', '#0116 · 3/8" tempered shelves', 'Checked and labeled ✓ · Ready for Tue 12/15'),
                  ], 'Drawn illustration of the shop floor.'))
    schedule = _split(ctx, 'Scheduling', 'Book the week without the phone tag',
                      'Send customers a link and they pick the arrival windows that suit them. Coglass groups nearby jobs into '
                      'runs on the days they are free, and shows other ready jobs a few minutes from each crew\'s route.',
                      ['Customers pick their own arrival windows', 'Suggested runs by area', 'PTO and US federal holidays on the calendar',
                       'Installers see their day on the phone'],
                      ctx['panel']('Suggested runs · next 14 days', [
                          ('f', 'Run 1 · Tuesday', '4 jobs close together · 6h 30m · 3 of 4 customers free'),
                          ('s', 'Run 2 · Wednesday', '3 jobs · 5h · all 3 customers free'),
                          ('d', 'Nearby jobs for Mike · Thursday', '+8 min · Installation · Anytime')],
                                   'Drawn illustration of suggested runs.'), alt=True)
    body = f'''<section class="hero">
  <div class="wrap grid">
    <div class="copy">
      <span class="eyebrow">Built for US glass shops &amp; glaziers</span>
      <h1>Glass-shop software with real glass math.</h1>
      <p class="lead">Quotes priced per square foot with the glass drawn on every line, an installer phone app that works with no signal, purchase orders, scheduling and sales-tax invoices. From $65 a month for the whole shop — not per user.</p>
      <div class="ctas">{ctx['trial_btn'](US)}{ctx['try_demo']()}</div>
      {ctx['try_note'](trial=US['subscribe'])}
      {ctx['trust'](['14-day free trial, no card', 'Priced per shop, not per user', 'Works with QuickBooks Online'])}
    </div>
    <div class="visual">{hero_visual}</div>
  </div>
</section>
<section class="strip" aria-label="At a glance">
  <div class="wrap"><ul>{proof}</ul></div>
</section>
<section class="sect" id="features">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Coglass in the United States</span><h2>Why Coglass suits US glass shops</h2><p>Quotes, site measures, the shop floor, purchase orders, scheduling, installation and invoicing in one system — in inches, in US dollars and in American English.</p></div>
    <ul class="tiles why" style="list-style:none;padding:0;margin:0">{why}</ul>
  </div>
</section>
{bench}
{installer}
{shop}
{schedule}
<section class="sect" id="per-shop">
  <div class="wrap" style="max-width:900px">
    <div class="sect-head"><span class="kicker">One price for the whole shop</span><h2>Hire an installer without raising your software bill — up to your plan's crew size</h2><p>A lot of business software is priced per user, so the bill grows every time you hire. Coglass is priced per shop: each plan includes a set number of office logins and installers.</p></div>
    <div class="table-wrap"><table>
      <tr><th scope="col">Plan</th><th scope="col">Included</th><th scope="col">Coglass</th><th scope="col">The same team at $50 per user</th></tr>
      {rows}
    </table></div>
    <p class="fine">The last column is an example of per-user pricing at $50 per user a month, not any particular product. Need one more person? An extra office login is $39 a month and an extra installer $8 a month.</p>
  </div>
</section>
<section class="sect alt">
  <div class="wrap split">
    <div class="split-text">
      <span class="kicker">Free tool</span>
      <h2>Glass weight and price-per-square-foot calculator</h2>
      <p>Type a size in inches and fractions and get the square feet, the linear feet of edge, the weight in pounds and the price at your rate per square foot.</p>
      <a class="btn" href="{CALC}">Open the calculator</a>
    </div>
    {ctx['panel']('Calculator', [('s', '28" × 76" · 3/8" glass', '14.78 sq ft · 17.3 linear ft'), ('f', 'Weight', 'About 72 lb')], 'Drawn illustration of the calculator.')}
  </div>
</section>
<section class="sect">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Pricing</span><h2>Simple monthly plans, priced per shop</h2><p>Every feature on every plan, in US dollars. No setup fee, no contract. {CS.US_QBO}</p></div>
    <div class="plans">{_plan_cards(ctx, full=False)}</div>
    <p class="fine" style="margin:14px 0 0">{e(CS.US_TEXTING)}</p>
  </div>
</section>
{LG.guides_section(ctx, US)}<section class="sect alt" id="faq">
  <div class="wrap" style="max-width:860px">
    <div class="sect-head"><span class="kicker">Questions</span><h2>Coglass in the United States: common questions</h2></div>
    <div class="faq">{CP.faq_html(ctx, FAQ)}</div>
    <p style="margin-top:18px"><a href="{PRICING}">Pricing</a> · <a href="/support/">Help &amp; support</a></p>
  </div>
</section>
{CP.cta_band(ctx, US, 'See it on your own jobs', 'Start a 14-day free trial — no card needed — and quote your next job in Coglass. ' + SETUP_LINE)}'''
    url = site + HOME
    jsonld = {'@context': 'https://schema.org', '@graph': [CP.org(site), CP.software(site, url, _offers(site)), CP.faq_ld(FAQ)]}
    return ctx['layout'](path=HOME, title='Coglass US | Glass Shop Software for Glaziers — from $65/month per shop',
                         description='Glass shop software for US glaziers: quotes priced per square foot in inches and fractions, '
                                     'an installer app that works offline, purchase orders, scheduling, sales tax and QuickBooks '
                                     'Online export. From $65 a month for the whole shop.',
                         body=body, current=HOME, og_title='Coglass — glass-shop software with real glass math',
                         jsonld=jsonld, lang='en-US', og_locale='en_US',
                         alternates=CP.alternates() if CS.US_LIVE else None, country=US, noindex=US['noindex'])


def pricing(ctx):
    e, site, CONTACT = ctx['e'], ctx['SITE'], ctx['CONTACT']
    office, installer = US['seats']['office'], US['seats']['fitter']
    rows = ''.join(f'<tr><th scope="row">{n}</th><td>{o}</td><td>{i}</td></tr>' for n, k, _ in PLAN_NAMES for o, i in [LOGINS[k]])
    incl = ['Quotes priced per square foot, with the glass drawn on every line', 'Sizes in inches and fractions',
            'Site measures on the phone, even with no signal', 'IGU make-ups — lites, airspace, gas and spacer',
            'Production board and shop-floor iPad app', 'Supplier purchase orders and reminders when glass is late',
            'Scheduling with suggested runs', 'Installer sign-off with photos and signature',
            'Sales tax by state or local area, and tax-exempt customers with their certificate on file',
            'Two-way texting: 50, 300 or 750 texts a month by plan*', 'Invoices, and card payments online once you connect Stripe',
            'QuickBooks Online export files and Xero sync', 'A Job Hazard Analysis (JHA) for installation and delivery jobs, as a PDF',
            'Barcode glass labels', 'Quotes, invoices and updates by email in your company name',
            'Support by email and chat']
    soon = CS.portal_shop_soon_sentence()
    short = [FAQ[1], FAQ[4], FAQ[2], FAQ[5], FAQ[7]]
    body = f'''<section class="page-head center"><div class="wrap">
  <h1>Simple monthly plans, priced for the whole shop.</h1>
  <p>Every feature on every plan, in US dollars. Plans differ only by the size of your team and how much you put through Coglass — not by charging per user. No setup fee, no contract.</p>
</div></section>
<section class="sect" style="padding-top:44px">
  <div class="wrap">
    <h2 class="sr-only">Plans</h2>
    <div class="plans" id="plans">{_plan_cards(ctx)}</div>
    <div class="plan-notes">
      <p><strong>{e(TRIAL_LINE.split('. ')[0])}.</strong> {e('. '.join(TRIAL_LINE.split('. ')[1:]))}</p>
      <p><strong>QuickBooks Online export on every plan.</strong> {e(CS.US_QBO)} Xero direct sync is live.</p>
      <p>{e(TEXTS_NOTE)}</p>
      <p>{e(CS.EMAIL_LINE)}</p>
      <p>{e(SETUP_LINE)} No setup fee.</p>
    </div>
    <div class="allplans"><h3>Every plan includes</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in incl)}</ul></div>
    <h2 id="add-ons" style="margin-top:40px">Add-ons</h2>
    <div class="table-wrap"><table>
      <tr><th scope="col">Add-on</th><th scope="col">Price</th></tr>
      <tr><td>Extra office login (comes with its own email inbox)</td><td>{office} a month</td></tr>
      <tr><td>Extra installer login on the phone app</td><td>{installer} a month</td></tr>
      <tr><td>Additional shared email inbox</td><td>{US['inbox']} a month</td></tr>
      <tr><td>Your US texting number (carrier registration) — needed before your plan's texts can be sent</td><td>{US['texting']['setup']} one-off + {US['texting']['monthly']} a month</td></tr>
      <tr><td>The app in your own branding (iPhone/Android)</td><td>Ask us</td></tr>
    </table></div>
    <p class="fine">Email <a href="mailto:{CONTACT}">{CONTACT}</a> and we'll add any of them. Over 7 office logins or several locations? <a href="mailto:{CONTACT}">Talk to us</a>.{(' ' + e(soon)) if soon else ''}</p>
    <h3>Logins on each plan</h3>
    <div class="table-wrap"><table>
      <tr><th scope="col">Plan</th><th scope="col">Office logins included</th><th scope="col">Installers included</th></tr>
      {rows}
    </table></div>
    <p class="fine">During the free trial every login is unlimited.</p>
    <h3 id="billing">Billing</h3>
    <p>Plans are billed monthly in US dollars, by card, with no setup fee and no minimum term. We don't add US sales tax to your Coglass subscription — you account for any use tax yourself, so check with your accountant.</p>
  </div>
</section>
<section class="sect alt" id="faq">
  <div class="wrap" style="max-width:860px">
    <div class="sect-head"><span class="kicker">Questions</span><h2>Before you start</h2></div>
    <div class="faq">{CP.faq_html(ctx, short)}</div>
    <p style="margin-top:18px"><a href="{HOME}#faq">More questions →</a></p>
  </div>
</section>
{CP.cta_band(ctx, US, 'Not sure which plan fits?', 'Every plan has every feature, and you can move up a plan any time. Email us and we will help you pick.')}'''
    jsonld = {'@context': 'https://schema.org', '@graph': [CP.org(site), CP.software(site, site + PRICING, _offers(site))]}
    return ctx['layout'](path=PRICING, title='Coglass US Pricing — Glass Shop Software from $65 a month per shop',
                         description='Coglass plans for US glass shops: $65, $189 or $379 a month for the whole shop, not per user. '
                                     'Every feature on every plan, QuickBooks Online export, 14-day free trial with no card.',
                         body=body, current=PRICING, og_title='Coglass US pricing — from $65 a month per shop', jsonld=jsonld,
                         lang='en-US', og_locale='en_US', country=US, noindex=US['noindex'])


# ---------------------------------------------------------------------------- calculator
# Soda-lime glass ~2,500 kg/m³ = 156.07 lb/ft³ → 13.006 lb per square foot per inch of thickness.
LB_PER_SQFT_PER_IN = 156.07 / 12
THICKNESSES = [('1/8"', 0.125), ('5/32"', 0.15625), ('3/16"', 0.1875), ('1/4"', 0.25), ('5/16"', 0.3125), ('3/8"', 0.375),
               ('1/2"', 0.5), ('5/8"', 0.625), ('3/4"', 0.75), ('1"', 1.0)]

CALC_CSS = '''<style>
.calc{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.calc .field{margin-bottom:16px}
.calc select{width:100%;min-height:48px;padding:12px 14px;border:1px solid #c9d3da;border-radius:10px;font:16px var(--font);color:var(--ink);background:#fff}
.calc .hint{font-size:13.5px;color:var(--muted);margin:6px 0 0}
.calc-out{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:22px 24px}
.calc-out dl{display:grid;grid-template-columns:auto 1fr;gap:10px 18px;margin:0}
.calc-out dt{color:var(--muted);font-size:14.5px}
.calc-out dd{margin:0;font-weight:800;color:var(--navy);text-align:right}
.calc-err{color:#b42318;font-size:14px;min-height:20px;margin:10px 0 0}
@media (max-width:760px){.calc{grid-template-columns:1fr}}
</style>
'''


def calculator(ctx):
    e = ctx['e']
    opts = ''.join(f'<option value="{v}"{" selected" if v == 0.25 else ""}>{e(t)}</option>' for t, v in THICKNESSES)
    table = ''.join(f'<tr><td>{e(t)}</td><td>{v * LB_PER_SQFT_PER_IN:.2f} lb</td></tr>' for t, v in THICKNESSES)
    body = f'''<section class="page-head"><div class="wrap">
  <nav aria-label="Breadcrumb" class="fine" style="margin:0 0 12px"><a href="{HOME}">Coglass in the United States</a> <span aria-hidden="true">›</span> Free tools</nav>
  <h1>Glass weight and price-per-square-foot calculator</h1>
  <p>Type the size in inches — fractions are fine, like 36 1/2 — and get the area in square feet, the linear feet of edge, the weight in pounds and the price at your rate per square foot.</p>
</div></section>
<section class="sect" style="padding-top:40px">
  <div class="wrap" style="max-width:1000px">
    <noscript><p class="note">The calculator needs JavaScript. The weights per square foot are in the table below.</p></noscript>
    <form class="calc" id="glass-calc" novalidate>
      <div>
        <div class="field"><label for="gc-w">Width (inches)</label><input id="gc-w" name="w" inputmode="decimal" autocomplete="off" value="36 1/2"><p class="hint">Whole inches, decimals or fractions: 36, 36.5, 36 1/2 or 36-1/2.</p></div>
        <div class="field"><label for="gc-h">Height (inches)</label><input id="gc-h" name="h" inputmode="decimal" autocomplete="off" value="48 3/4"></div>
        <div class="field"><label for="gc-t">Glass thickness</label><select id="gc-t" name="t">{opts}</select></div>
        <div class="field"><label for="gc-l">Lites per piece</label><select id="gc-l" name="l"><option value="1" selected>1 — single lite</option><option value="2">2 — dual-pane IGU</option><option value="3">3 — triple-pane IGU</option></select><p class="hint">For an IGU, each lite is taken as the thickness above; the spacer and sealant are not counted.</p></div>
        <div class="field"><label for="gc-q">Quantity</label><input id="gc-q" name="q" inputmode="numeric" autocomplete="off" value="1"></div>
        <div class="field"><label for="gc-p">Price per sq ft ($, optional)</label><input id="gc-p" name="p" inputmode="decimal" autocomplete="off" placeholder="e.g. 9.50"></div>
        <div class="field"><label for="gc-m">Minimum sq ft per piece (optional)</label><input id="gc-m" name="m" inputmode="decimal" autocomplete="off" placeholder="e.g. 3"></div>
      </div>
      <div class="calc-out" aria-live="polite">
        <h2 style="font-size:18px;margin:0 0 14px">Result</h2>
        <dl>
          <dt>Area per piece</dt><dd id="gc-area">–</dd>
          <dt>Edge per piece</dt><dd id="gc-edge">–</dd>
          <dt>Weight per piece</dt><dd id="gc-wt">–</dd>
          <dt>Total area</dt><dd id="gc-tarea">–</dd>
          <dt>Total weight</dt><dd id="gc-twt">–</dd>
          <dt>Billable area</dt><dd id="gc-bill">–</dd>
          <dt>Glass price</dt><dd id="gc-price">–</dd>
        </dl>
        <p class="calc-err" id="gc-err" role="alert"></p>
        <p class="fine" style="margin:6px 0 0">Nothing you type leaves this page: no cookies, no tracking, nothing saved.</p>
      </div>
    </form>
  </div>
</section>
<section class="sect alt">
  <article class="prose" style="padding-top:0;padding-bottom:0">
    <h2>How it works</h2>
    <ul>
      <li><strong>Area:</strong> width × height in inches ÷ 144 = square feet.</li>
      <li><strong>Edge:</strong> 2 × (width + height) ÷ 12 = linear feet — the length you price edgework on.</li>
      <li><strong>Weight:</strong> square feet × thickness in inches × 13.0 lb. Flat glass weighs about 156 lb per cubic foot (2,500 kg/m³), which is about 13 lb per square foot for every inch of thickness.</li>
      <li><strong>Price:</strong> billable square feet × your price per square foot. With a minimum, each piece is charged at least that area.</li>
    </ul>
    <p>Weights use the nominal thickness and are approximate — real glass varies with the maker's tolerance, and laminated glass and IGUs differ slightly. Check the supplier's data when weight matters, for example for shower door hinges or lifting.</p>
    <h2>Glass weight per square foot</h2>
    <div class="table-wrap"><table>
      <tr><th scope="col">Thickness</th><th scope="col">Approx. weight per sq ft</th></tr>
      {table}
    </table></div>
    <h2>Price glass like this on every job</h2>
    <p>Coglass prices every line per square foot from your own catalog, adds edgework per linear foot, holes and tempering, and puts sales tax on the invoice. Read <a href="/us/price-glass-per-square-foot/">how to price glass per square foot</a>, or <a href="{ctx['trial_href'](US)}">start a 14-day free trial</a> — no card needed.</p>
  </article>
</section>
{CP.cta_band(ctx, US, 'Quote the whole job, not just the glass', 'Coglass works out the square feet, edgework, processing and sales tax on every line — and sends the quote.')}'''
    jsonld = {'@context': 'https://schema.org', '@graph': [CP.org(ctx['SITE']), {
        '@type': 'WebApplication', 'name': 'Glass weight and price-per-square-foot calculator', 'url': ctx['SITE'] + CALC,
        'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any', 'isAccessibleForFree': True,
        'publisher': {'@id': CP.ORG_ID}}]}
    return ctx['layout'](path=CALC, title='Glass Weight Calculator & Price per Square Foot (Inches, lb) | Coglass',
                         description='Free glass weight and price-per-square-foot calculator: enter the size in inches and '
                                     'fractions to get square feet, linear feet of edge, weight in pounds and price. No sign-up.',
                         body=body, current=CALC, og_title='Glass weight and price-per-square-foot calculator', jsonld=jsonld,
                         lang='en-US', og_locale='en_US', country=US, noindex=US['noindex'],
                         head=CALC_CSS, scripts=f'<script src="{CALC}calculator.js?v=1" defer></script>\n')


CALC_JS = r'''// Glass weight & price-per-square-foot calculator (/us/glass-weight-calculator/). Plain JS: no cookies, no storage,
// no network requests. Built by _src/us_pages.py — edit it there.
(function () {
  var form = document.getElementById('glass-calc');
  if (!form) return;
  var LB = %LB%; // lb per square foot per inch of thickness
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
'''


def build(ctx):
    out = {'us/index.html': home(ctx), 'us/pricing/index.html': pricing(ctx),
           'us/glass-weight-calculator/index.html': calculator(ctx),
           'us/glass-weight-calculator/calculator.js': CALC_JS.replace('%LB%', f'{LB_PER_SQFT_PER_IN:.4f}')}
    for g in LG.guides_for(US):
        out[f'us/{g["slug"]}/index.html'] = LG.guide_page(ctx, US, g, CP.org, CP.cta_band)
    return out


def sitemap_entries(home_alternates):
    """Only called when US_LIVE is on (country_pages.sitemap_entries)."""
    lm = LG.US_DATE_MODIFIED  # one date for the whole section, matching the guides' dateModified
    return ([(HOME, '0.8', 'weekly', home_alternates, lm), (PRICING, '0.8', 'monthly', None, lm), (CALC, '0.7', 'monthly', None, lm)]
            + [(LG.gpath(US, g), '0.7', 'monthly', None, lm) for g in LG.guides_for(US)])
