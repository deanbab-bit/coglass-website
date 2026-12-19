"""One pricing page, one billing-details page and one FAQ for everyone (Dec 2026, Dean: sell worldwide).

  /pricing/          the three plans with a £ / € switch (assets/site.js), what every plan includes, the trial
  /pricing/billing/  extras, logins, limits, billing, tax by region (incl. the Isle of Man, Jersey, Guernsey, Gibraltar)
  /faq/              questions for everyone

Currency (Dean, 3 Dec 2026): pounds in the UK, the Isle of Man, Jersey, Guernsey and Gibraltar; a fixed euro price in
the EU; everywhere else the pound price, which Stripe charges in the buyer's own currency at the day's rate (Adaptive
Pricing, accounts PR #57) — the buyer can pay in pounds instead. The HTML shows pounds; the euro prices are in the page
too (hidden until picked), so nothing is hidden from search engines.

The old /xx/pricing/ and /xx/faq/ pages are 301s to these (nginx.conf).
"""
import countries as CS
from countries import C, PLAN_NAMES
import country_pages as CP

EUR = {'starter': '€59', 'professional': '€179', 'business': '€349'}
EUR_NUM = {'starter': 59, 'professional': 179, 'business': 349}
EUR_INBOX = '€9.00'
PLAN_FOR = {
    'starter': 'For a one-van glazier or a small shop.',
    'professional': 'For a busy office with a few fitting teams.',
    'business': 'For workshops, merchants and larger firms.',
}
# AI glass scans are on every plan: listed once under "Every plan includes", not on each card.
CARD_SKIP = ('Unlimited AI glass scans',)

TAX_GBP = ('Prices exclude VAT. UK VAT is added in the UK and the Isle of Man; not for businesses in Jersey, Guernsey or '
           'Gibraltar. Outside the UK and the EU we don\'t add tax, and Stripe charges the pound price in your own '
           'currency at the day\'s rate — or you can pay in pounds.')
TAX_EUR = ('Euro prices are for VAT-registered businesses in the EU. Give your VAT number when you sign up: no VAT is '
           'added (reverse charge).')

# (question, answer) — the questions a glazier really asks before starting (website review, 3 Dec 2026).
FAQ_START = [
    ('Do I need a card to start the trial?', 'No. Sign up with your work email and you get 14 days with every feature '
     'switched on. Pick a plan when you sign up — you can change plan any time. To keep going, add a card before day 14. '
     'If you don\'t, the trial simply ends and nothing is charged.'),
    CS.LANGUAGE_FAQ,
    ('We use spreadsheets or other software. How hard is it to switch?', 'Start with quotes and the planner; the rest can '
     'follow. We\'ll load your price list and customers for you — just ask in the chat bubble inside Coglass or email us. '
     'Supplier price-list PDFs are read by AI, and customers can come straight from Xero.'),
    ('Is there a contract?', 'No. Plans run month to month, with no setup fee. Cancel from your billing page whenever you '
     'like and you won\'t be charged again.'),
    ('Can I get my data out if I leave?', 'Yes. Your account stays readable after you cancel, so you can look things up and '
     'export your customers. We only delete it when you ask us to.'),
    ('Where is my data kept?', 'On servers in Germany, in the EU, with nightly backups kept off-site. Each company has its '
     'own separate database.'),
    CS.EMAIL_FAQ,
]
FAQ_TEXT = CS.TEXT_FAQ
FAQ_TAX = ('What about tax on my subscription?', 'In the UK and the Isle of Man we add UK VAT. In the EU, prices are in euro '
           'for VAT-registered businesses and no VAT is added (reverse charge). Everywhere else we don\'t add tax to your '
           'subscription; if your country taxes services bought from abroad, you account for it yourself. Your accountant '
           'can tell you how. The details are on the billing page.')
FAQ_SUPPORT = ('What support do I get?', 'Our team is in the UK. Email any time, call us Monday to Friday in UK office '
               'hours, or use the chat inside Coglass. We usually reply within one working day. There is no extra charge.')
FAQ_ISLANDS = ('Do you cover the Isle of Man, Jersey, Guernsey and Gibraltar?', 'Yes, priced in pounds. The Isle of Man is '
               'in the UK VAT area, so UK VAT is added; for businesses in Jersey, Guernsey and Gibraltar no UK VAT is added. '
               'Choose your island or Gibraltar as the country when you sign up.')
# "Works where you work" (Dean, 5 Dec 2026): facts only — no flags, no country lists. Inches are typed on a desktop
# order line and converted; Coglass is NOT fully imperial, so never claim it is.
WORKS_WHERE = [
    'Prices in pounds or euro. Anywhere else, checkout shows the price in your own currency at the day\'s rate.',
    'In English, with measurements in millimetres. On a desktop order line you can type a size in inches and it '
    'converts to millimetres.',
    'Set your own tax rate on your quotes and invoices.',
    'Works with Xero.',
    'Apps for iPhone and Android, and the web app in your browser.',
    CS.wa('Text messages (SMS) in some countries only. Email and WhatsApp work everywhere.',
          'Text messages (SMS) in some countries only. Email works everywhere, and WhatsApp will once it switches on.'),
]
FAQ_WHERE = ('Will Coglass work in my country?',
             'Very likely. Prices are in pounds or euro, and anywhere else checkout shows the price in your own currency at '
             'the day\'s rate. Coglass is in English and measures in millimetres — on a desktop order line you can type a '
             'size in inches and it converts to millimetres. You set your own tax rate on quotes and invoices, it works with '
             'Xero, and there are iPhone, Android and web apps. Text messages (SMS) are available in some countries only; '
             + CS.wa('email and WhatsApp work everywhere. ', 'email works everywhere, and WhatsApp will once it switches on. ')
             + CS.NOT_YET_AVAILABLE)
FAQ_TRAINING = ('Do we need training?', 'Most of it is plain to pick up. When you start, we\'ll set it up around how you work '
                'and show your team round on a call — no charge.')


def all_faq():
    out = list(FAQ_START) + [FAQ_WHERE, FAQ_TEXT, CS._wa_faq('your country'), CS.OFFLINE_FAQ, CS.XERO_FAQ, FAQ_TAX, FAQ_ISLANDS,
                             FAQ_SUPPORT, FAQ_TRAINING,
                             ('Is Coglass built for glass and glazing companies?', 'Yes. It holds full sealed-unit make-ups '
                              '(double and triple glazed, cavity, spacer, gas), every edge and shape, and a drawing canvas for '
                              'holes, Georgian bars, lead and diamond — plus a 1:1 lay-under template the factory copies onto '
                              'the glass. It is not a general CRM adapted to glass.'),
                             ('Who makes Coglass?', 'Halliday Morrow Ltd, a company registered in England & Wales. Our team is '
                              'in the UK and supports customers wherever they are, in UK office hours.')]
    return out


def works_where(e):
    return ('<div class="allplans" id="works-where"><h3>Works where you work</h3><ul>'
            + ''.join(f'<li>{e(x)}</li>' for x in WORKS_WHERE) + '</ul>'
            f'<p class="fine" style="margin:10px 0 0">{e(CS.NOT_YET_AVAILABLE)}</p></div>')


def includes(e):
    items = ['Quotes with the glass drawn on every line', 'Surveys on the phone, even with no signal', 'Sealed-unit make-ups',
             'Production board and shop-floor iPad app', 'Supplier purchase orders and chasers', 'Planner with suggested runs',
             'Fitting sign-off with photos and signature', 'Invoices, online payment and Xero', 'AI that reads sizes out of emails',
             CS.wa('Quotes, invoices and updates by email (in your company name), WhatsApp and SMS*',
                   'Quotes, invoices and updates by email (in your company name) and SMS*'),
             'Glass labels and barcode scanning', 'Support by email, phone and chat']
    return '<div class="allplans"><h3>Every plan includes</h3><ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul></div>'


def cur_switch():
    return ('<div class="cur-switch" role="group" aria-label="Show prices in">'
            '<button type="button" data-cur="gbp" aria-pressed="true">£ Pounds</button>'
            '<button type="button" data-cur="eur" aria-pressed="false">€ Euro (EU)</button></div>')


def two(gbp, eur, tag='span'):
    """The same slot in both currencies; site.js shows the picked one. Pounds show without JavaScript."""
    return f'<{tag} data-cur-show="gbp">{gbp}</{tag}><{tag} data-cur-show="eur" hidden>{eur}</{tag}>'


def plan_cards(ctx):
    e, uk = ctx['e'], C['uk']
    out = ''
    for n, k, pop in PLAN_NAMES:
        lines = [x for x in CS.plan_lines(k) if x not in CARD_SKIP]
        out += (f'<div class="plan{" pop" if pop else ""}">{f"<span class=tag>{CS.POP_TAG}</span>" if pop else ""}<h3>{n}</h3>'
                f'<p class="for">{e(PLAN_FOR[k])}</p>'
                f'<p class="pr">{two(uk["prices"][k], EUR[k])}</p>'
                f'<p class="per">{two("per month", "per month, no VAT added")}</p>'
                f'<ul>{"".join(f"<li>{e(x)}</li>" for x in lines)}</ul>'
                f'<a class="btn{" acc" if pop else ""} block" href="{ctx["trial_href"](None, k)}">Start free trial'
                f'<span class="sr-only"> on {n}</span></a></div>')
    return out


def offers(site):
    out = []
    for cur, prices in (('GBP', C['uk']['num']), ('EUR', EUR_NUM)):
        for n, k, _ in PLAN_NAMES:
            out.append({'@type': 'Offer', 'name': f'Coglass {n}', 'price': str(prices[k]), 'priceCurrency': cur,
                        'url': f'{site}/pricing/#plans',
                        'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': str(prices[k]),
                                               'priceCurrency': cur, 'unitText': 'MONTH', 'valueAddedTaxIncluded': False}})
    return out


def pricing_page(ctx):
    e, site, CONTACT = ctx['e'], ctx['SITE'], ctx['CONTACT']
    soon = CS.portal_shop_soon_sentence()
    short_faq = FAQ_START[:1] + [FAQ_WHERE, FAQ_TEXT, FAQ_TAX, FAQ_START[3], FAQ_START[2], CS.EMAIL_FAQ]
    body = f'''<section class="page-head center"><div class="wrap">
  <h1>Simple monthly plans. Every feature on every plan.</h1>
  <p>Plans differ only by the size of your team and how much you put through Coglass. No setup fee, no contract.</p>
  {cur_switch()}
</div></section>
<section class="sect" style="padding-top:44px">
  <div class="wrap">
    <h2 class="sr-only">Plans</h2>
    <div class="plans" id="plans">{plan_cards(ctx)}</div>
    <div class="plan-notes">
      <p><strong>Free for 14 days, no card needed.</strong> Everything is switched on during the trial, with 50 SMS to try texting. Pick a plan when you sign up — you can change plan any time. If you don't add a card, the trial simply ends.</p>
      <p>{e(CS.EMAIL_LINE)}</p>
      <p>{e(CS.SMS_NOTE)} {e(CS.wa_note())}</p>
      <p data-tax>{two(e(TAX_GBP), e(TAX_EUR))}</p>
    </div>
    {includes(e)}
    {works_where(e)}
    <p class="taxline">Need more logins? {two("Add them any time: £29 a month per office login, £6 per fitter.", "Email us and we&#x27;ll add them.")} Over 7 office logins or several branches? <a href="mailto:{CONTACT}">Talk to us</a>.{(' ' + e(soon)) if soon else ''}</p>
    <p class="taxline"><a href="/pricing/billing/">Extras, limits, billing and tax by country →</a></p>
    {CP.ai_note(ctx, C['uk'], pricing=True)}
  </div>
</section>
<section class="sect alt" id="faq">
  <div class="wrap" style="max-width:860px">
    <div class="sect-head"><span class="kicker">Questions</span><h2>Before you start</h2></div>
    <div class="faq">{CP.faq_html(ctx, short_faq)}</div>
    <p style="margin-top:18px"><a href="/faq/">All questions and answers →</a></p>
  </div>
</section>
{ctx['cta_band']('Not sure which plan fits?', 'Every plan has every feature, and you can move up a plan any time. Email us and we will help you pick.')}'''
    # FAQPage markup lives on /faq/ only, so the same questions aren't marked up on several pages.
    jsonld = {'@context': 'https://schema.org', '@graph': [CP.org(site, same_as=True), CP.software(site, f'{site}/pricing/', offers(site))]}
    return ctx['layout'](path='/pricing/', title='Coglass Pricing — Glazing Software from £49 a month',
                         description='Coglass plans from £49 a month, every feature on every plan. Pounds in the UK, euro in the EU, '
                                     'and your own currency everywhere else. 14-day free trial, no card needed.',
                         body=body, current='/pricing/', og_title='Coglass pricing — from £49 a month', jsonld=jsonld,
                         lang='en', og_locale='en_GB')


def billing_page(ctx):
    e, CONTACT = ctx['e'], ctx['CONTACT']
    ACC = 'https://accounts.coglass.co.uk'
    uk = C['uk']
    office, fitter = uk['seats']['office'], uk['seats']['fitter']
    rows = ''.join(f'<tr><th scope="row">{n}</th><td>{o}</td><td>{f}</td></tr>'
                   for n, o, f in [('Starter', '1', '2'), ('Professional', '3', '8'), ('Business', '7', '12'),
                                   ('Enterprise', 'Unlimited', 'Unlimited')])
    crown = ''.join(f'<tr><th scope="row">{e(n)}</th><td>{e(t)}</td></tr>' for n, _, t in uk['crown'])
    local_tax = ''.join(
        f'<tr><th scope="row">{e(C[k]["name"])}</th><td>{e(" ".join(C[k]["tax_notes"]))}</td></tr>' for k in ('au', 'nz', 'za'))
    body = f'''<section class="page-head"><div class="wrap"><h1>Billing details</h1><p>Extras, limits, how billing works and how tax is handled where you are. For the plans themselves, see <a href="/pricing/">pricing</a>.</p></div></section>
<section class="sect" style="padding-top:44px">
  <div class="wrap" style="max-width:900px">
    <h2 id="extras">Extras</h2>
    <p>Need more people on Coglass? On a plan billed in pounds, add or remove extra office logins and fitter logins yourself: sign in at <a href="{ACC}">accounts.coglass.co.uk</a> and open <strong>Billing → Extra logins</strong>. For anything else — or extra logins on a plan billed in euro — email <a href="mailto:{CONTACT}">{CONTACT}</a> and we'll add it.</p>
    <div class="table-wrap"><table>
      <tr><th scope="col">Extra</th><th scope="col">Price</th></tr>
      <tr><td>Extra office login (comes with its own inbox)</td><td>{office} a month — add it yourself (euro plans: ask us)</td></tr>
      <tr><td>Extra fitter login on the phone app</td><td>{fitter} a month — add it yourself (euro plans: ask us)</td></tr>
      <tr><td>Additional shared email inbox</td><td>{uk['inbox']} a month ({EUR_INBOX} on euro plans)</td></tr>
      <tr><td>More SMS credit</td><td>Ask us — bought in advance, never billed in arrears</td></tr>
      <tr><td>Coglass WhatsApp number — a mobile number for your business WhatsApp</td><td>Coming soon</td></tr>
      <tr><td>The app in your own branding (iPhone/Android)</td><td>Ask us</td></tr>
    </table></div>
    <p class="fine">Prices exclude VAT; UK VAT is added where it applies (see <a href="#tax">tax</a>).</p>
    <h3>Logins on each plan</h3>
    <div class="table-wrap"><table>
      <tr><th scope="col">Plan</th><th scope="col">Office logins included</th><th scope="col">Fitter logins included</th></tr>
      {rows}
    </table></div>
    <p class="fine">Enterprise is for larger and multi-branch companies — <a href="mailto:{CONTACT}">email us</a>.</p>
    <h3>How extra logins are billed</h3>
    <ul>
      <li>An extra login you add is charged straight away for the rest of your current billing month (a part-month, pro rata), then monthly with your plan.</li>
      <li>Removing extra logins credits the difference on your next invoice.</li>
      <li>You can't remove extras below the number of logins in use. Remove a login in Coglass first, then lower the number.</li>
      <li>During the free trial every login is unlimited, so there's nothing to add until your plan has started.</li>
    </ul>
    <h2>If you reach a limit</h2>
    <div class="table-wrap"><table>
      <tr><th scope="col">When you reach…</th><th scope="col">What happens</th></tr>
      <tr><td>Your monthly orders</td><td>Nothing stops. You keep working, we let you know you are close, and you can move up a plan whenever it works out cheaper.</td></tr>
      <tr><td>Your office logins or fitters</td><td>The next person can't be added until a place is free, or until you add an extra login.</td></tr>
      <tr><td>Your SMS allowance</td><td>Texts pause until the next month's allowance or until more credit is added. Email us and we'll add it.</td></tr>
      <tr><td>WhatsApp</td><td>There is no monthly limit. Meta bills message charges to you directly.</td></tr>
      <tr><td>AI glass scans</td><td>There is no limit on any plan.</td></tr>
    </table></div>
    <p class="fine">{e(CS.SMS_NOTE.lstrip('*'))}</p>
    <h2>Billing</h2>
    <p>Plans are billed monthly in advance, and you pay by card. In the UK, the Isle of Man, Jersey, Guernsey and Gibraltar you pay in pounds; in the EU, in euro. Everywhere else the pound price is charged in your own currency at the day's rate — Stripe shows its conversion fee before you pay, or you can choose to pay in pounds. Plans roll on month to month — no minimum term and no setup fee. {e(CS.NOT_YET_AVAILABLE)} Change plan, update your card or cancel from <strong>Manage billing</strong> at <a href="{ACC}">accounts.coglass.co.uk</a>. See our <a href="/refunds/">cancellation and refund policy</a>.</p>
    <h2 id="tax">Tax</h2>
    <p>Coglass is sold to businesses by Halliday Morrow Ltd, a UK company. How tax is handled on your subscription:</p>
    <div class="table-wrap"><table>
      <tr><th scope="col">Where your business is</th><th scope="col">Tax on your Coglass subscription</th></tr>
      <tr><th scope="row">United Kingdom</th><td>{e(" ".join(uk["tax_notes"]))}</td></tr>
      <tr><th scope="row">The EU (including Ireland and Malta)</th><td>Sold to VAT-registered businesses. Give your VAT number when you sign up (we check it on the EU VIES register): no VAT is added and you account for it under the reverse charge.</td></tr>
      {local_tax}
      <tr><th scope="row">Everywhere else</th><td>We don't add tax. When you sign up you confirm your company is a business buying for its trade. If your country taxes services bought from abroad, you account for it yourself (usually a "reverse charge").</td></tr>
    </table></div>
    <h3 id="crown">Isle of Man, Jersey, Guernsey and Gibraltar</h3>
    <p>Businesses in the Crown Dependencies and Gibraltar pay the UK prices in pounds. Choose your island or Gibraltar as the country when you sign up, so the right tax is applied.</p>
    <div class="table-wrap"><table>
      <tr><th scope="col">Where</th><th scope="col">VAT on your Coglass subscription</th></tr>
      {crown}
    </table></div>
    <p class="fine">This is how we bill you, not tax advice for your own business.</p>
    <h2>Support</h2>
    <p>Our team is in the UK. Email any time, call Monday to Friday in UK office hours, or use the chat inside Coglass. We usually reply within one working day.</p>
    <h2>Anything bigger</h2>
    <p>Several branches, more than the Business plan allows, or the app under your own name? Email <a href="mailto:{CONTACT}">{CONTACT}</a> and we'll work out what suits.</p>
    <p class="fine">Prices may change; we give existing customers at least 30 days' notice by email first.</p>
  </div>
</section>
{ctx['cta_band']('Ready to try it?', 'Every feature for 14 days, no card needed.')}'''
    return ctx['layout'](path='/pricing/billing/', title='Billing details — extras, limits and tax | Coglass',
                         description='Coglass extras, login limits, how billing works and how tax is handled in the UK, the EU, '
                                     'the Isle of Man, Jersey, Guernsey, Gibraltar and everywhere else.',
                         body=body, current='/pricing/', og_title='Coglass billing details')


def faq_page(ctx):
    e, site = ctx['e'], ctx['SITE']
    items = all_faq()
    local = ' · '.join(f'<a href="/{k}/">{e(C[k]["name"])}</a>' for k in CS.LOCAL_PAGES)
    body = f'''<section class="page-head"><div class="wrap"><h1>Questions and answers</h1><p>The trial, switching over, your data, messaging customers, tax and support.</p></div></section>
<section class="sect" style="padding-top:44px">
  <div class="wrap" style="max-width:860px">
    <div class="faq">{CP.faq_html(ctx, items)}</div>
    <p style="margin-top:22px">Something else? Email <a href="mailto:{ctx['CONTACT']}">{ctx['CONTACT']}</a>, see <a href="/support/">help &amp; support</a>, or <a href="/pricing/">compare plans</a>.</p>
    <p class="fine">Local questions (VAT rates, standards, time zones): {local}.</p>
  </div>
</section>
{ctx['cta_band']('Ready to try it?', 'Every feature for 14 days, no card needed.')}'''
    jsonld = {'@context': 'https://schema.org', '@graph': [CP.org(site, same_as=True), CP.faq_ld(items)]}
    return ctx['layout'](path='/faq/', title='Glazing Software FAQ: Trial, Switching, Data & Tax | Coglass',
                         description='Questions about Coglass: the free trial with no card, moving your price list and customers '
                                     'in, contracts, your data, email, SMS and WhatsApp, tax and support.',
                         body=body, current='/faq/', og_title='Coglass — questions and answers', jsonld=jsonld)


def build(ctx):
    return {'pricing/index.html': pricing_page(ctx), 'pricing/billing/index.html': billing_page(ctx),
            'faq/index.html': faq_page(ctx)}
