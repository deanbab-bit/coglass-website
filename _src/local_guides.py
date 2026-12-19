"""Local guides: country-specific pages under each country section (/au/as-1288-safety-glass/, …).

They exist to give each country section genuinely local content — the standard, the tax rule or
the way of working that is particular to that country — so the section has more than a home,
pricing and FAQ page to rank with.

Rules for the copy (same as countries.py, stricter because these pages talk about regulations):
  * The explainer text is GENERAL GUIDANCE about the rule itself, written from the official
    source listed under `sources`. Every page says it is not legal or tax advice.
  * The "Where Coglass fits" list (`coglass`) only says what the app does TODAY. Per-country tax
    rates, tax-invoice headings, reverse charge, local bank formats and local safety-glazing
    rule tables are still being built behind flags in the app (TAX_SETTINGS_FULLY_LIVE = false,
    region PRs R2/R4 open) — none of that is claimed here. When it ships, add it to `coglass`.
  * These pages have no equivalent in other countries, so they carry no hreflang alternates:
    each is self-canonical (the layout adds the canonical tag).

Copy lives in GUIDES below; rendering is `guide_page`. Built from country_pages.build().
"""
import html

from countries import C
import countries as CS

UPDATED = 'October 2026'
DATE_MODIFIED = '2026-10-04'


def gpath(c, g):
    return f'/{c["slug"]}/{g["slug"]}/'


def guides_for(c):
    return GUIDES.get(c['key'], [])


def ext(label, url):
    return f'<a href="{url}" rel="noopener">{label}</a>'


def guide_page(ctx, c, g, org, cta_band):
    e, site = ctx['e'], ctx['SITE']
    home = f'/{c["slug"]}/'
    sections = ''.join(f'<h2>{e(h)}</h2>\n{html}\n' for h, html in g['sections'])
    fits = ''.join(f'<li>{x}</li>' for x in g['coglass'])
    fits_note = f'<p>{g["coglass_note"]}</p>' if g.get('coglass_note') else ''
    sources = ''.join(f'<li>{ext(e(lbl), url)}</li>' for lbl, url in g['sources'])
    sources = f'<h2>Sources</h2>\n<ul>{sources}</ul>' if sources else ''
    others = [o for o in guides_for(c) if o['slug'] != g['slug']]
    more = ''.join(f'<li><a href="{gpath(c, o)}">{e(o["nav"])}</a></li>' for o in others)
    more += (f'<li><a href="{home}">Coglass in {e(c["in_name"])}</a></li>'
             f'<li><a href="{ctx["pricing_href"](c)}">Pricing</a></li>'
             '<li><a href="/faq/">Questions and answers</a></li>')
    body = f'''<section class="page-head"><div class="wrap">
  <nav aria-label="Breadcrumb" class="fine" style="margin:0 0 12px"><a href="{home}">Coglass in {e(c['in_name'])}</a> <span aria-hidden="true">›</span> Guides for glaziers</nav>
  <h1>{e(g['h1'])}</h1>
  <p>{e(g['lead'])}</p>
  <p class="updated" style="margin-top:14px">General guidance, not legal or tax advice. Last checked: {g.get('updated', UPDATED)}.</p>
</div></section>
<article class="prose">
{sections}
<h2>Where Coglass fits</h2>
{fits_note}
<ul class="checks">{fits}</ul>
<p>Want to see it working? <a href="{ctx['TRY_DEMO']}" target="_blank" rel="noopener">Try the live demo</a> or <a href="{ctx['trial_href'](c)}">start a 14-day free trial</a>.</p>
{sources}
<p class="fine">{g.get('fine', 'This page explains the rules in general terms. Standards and tax rules change, and how they apply depends on the job — check the source, your building control body or your accountant before relying on it.')}</p>
<h2>More for glaziers in {e(c['in_name'])}</h2>
<ul class="related">{more}</ul>
</article>
{cta_band(ctx, c, g['cta'][0], g['cta'][1])}'''
    url = site + gpath(c, g)
    jsonld = {'@context': 'https://schema.org', '@graph': [
        org(site, same_as=c['slug'] != 'us'),  # the hidden /us/ guides stay as they are
        {'@type': 'Article', 'headline': g['h1'], 'description': g['description'], 'inLanguage': c['lang'],
         'dateModified': g.get('date_modified', DATE_MODIFIED), 'mainEntityOfPage': url, 'author': {'@id': 'https://coglass.net/#org'},
         'publisher': {'@id': 'https://coglass.net/#org'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': f'Coglass in {c["in_name"]}', 'item': site + home},
            {'@type': 'ListItem', 'position': 2, 'name': g['nav'], 'item': url}]},
    ]}
    return ctx['layout'](path=gpath(c, g), title=g['title'], description=g['description'], body=body,
                         current=gpath(c, g), og_title=g['h1'], jsonld=jsonld, lang=c['lang'],
                         og_locale=c['og_locale'], alternates=None, country=c, noindex=c.get('noindex', False))


def guides_section(ctx, c):
    """The 'Guides for glaziers in X' block on the country home."""
    e = ctx['e']
    gs = guides_for(c)
    if not gs:
        return ''
    tiles = ''.join(f'<li class="tile"><h3>{e(g["nav"])}</h3><p>{e(g["blurb"])}</p>'
                    f'<a href="{gpath(c, g)}">Read the guide<span class="sr-only">: {e(g["nav"])}</span>&nbsp;→</a></li>' for g in gs)
    return f'''<section class="sect" id="guides">
  <div class="wrap">
    <div class="sect-head"><span class="kicker">Guides for glaziers in {e(c['in_name'])}</span><h2>{e(c.get('guides_h2', 'The local rules, in plain English'))}</h2><p>{e(c.get('guides_sub', f"Short guides to the standards and paperwork glaziers in {c['in_name']} deal with — and where Coglass helps."))}</p></div>
    <ul class="tiles why" style="list-style:none;padding:0;margin:0">{tiles}</ul>
  </div>
</section>
'''


def footer_links(country):
    """One line of local-guide links for the footer of that country's pages."""
    if not country:
        return ''
    gs = guides_for(country)
    if not gs:
        return ''
    e = html.escape
    links = ' · '.join(f'<a href="{gpath(country, g)}">{e(g["nav"])}</a>' for g in gs)
    return f'\n    <p class="countries"><span>Guides for glaziers in {e(country["in_name"])}:</span> {links}.</p>'


GUIDES = {}


# ============================================================================ shared "Where Coglass fits" lines
# Each is true in the app today (see the PR's claim → proof table). Keep them that way.
FIT_SURVEY = ('<strong>Surveys on the phone.</strong> Each opening is measured, drawn and photographed, with notes, GPS and '
              'the access level — and it works with no signal, syncing when you are back in coverage.')
FIT_SPEC = ('<strong>The glass written down once.</strong> The product and make-up you pick on the line goes on the quote, the '
            "supplier's purchase order and the workshop's cutting sheet, so everyone works from the same specification.")
FIT_DOCS = ('<strong>Paperwork on the job.</strong> Keep certificates, product sheets and photos in the job\'s Documents tab, '
            'next to the quote and invoice.')
FIT_XERO = ('<strong>Xero.</strong> Invoices, payments and supplier bills push to your Xero organisation, coded to the '
            'accounts and tax rates you choose from your own Xero settings — your returns are then done in Xero.')
FIT_INVOICES = ('<strong>Deposit, proforma and final invoices</strong> from the job, with payments recorded against them '
                'and overdue invoices flagged.')
FIT_RAMS = ('<strong>A risk assessment and method statement on every job.</strong> Hazards, who is at risk and the controls, '
            'the method step by step, PPE, equipment and emergency notes — filled in on the desktop or the phone, and '
            'exported as a PDF. The equipment list is pre-filled from the access level recorded on the survey.')
FIT_HIRE = ('<strong>Scaffold and access hire priced properly.</strong> Set up scaffold, a tower or a MEWP as a hire item '
            'with a day rate; it is charged once per job, not per pane, and you can raise a hire order to the hire company.')
FIT_OFFLINE = ('<strong>The apps keep working offline.</strong> Surveys and fitting sign-offs are saved on the phone, and the '
               'shop-floor iPad keeps its production board, then both sync when the connection is back.')


# ============================================================================ Australia
GUIDES['au'] = [
    dict(
        slug='as-1288-safety-glass', nav='AS 1288 and safety glass',
        blurb='Where Grade A safety glass is needed — doors, side panels, low-level glazing and bathrooms — and how to keep it on the job.',
        title='AS 1288 Safety Glass Guide for Australian Glaziers | Coglass',
        description='A plain-English guide to AS 1288:2021 and the NCC human-impact rules: doors, door side panels, low-level '
                    'glazing, bathrooms and safety-glass marking — for Australian glaziers.',
        h1='AS 1288 and safety glass: a guide for Australian glaziers',
        lead='Which glass goes where under AS 1288 and the NCC — doors, side panels, low-level glazing and bathrooms — and how to '
             'make sure the glass you specified is the glass that gets ordered and fitted.',
        sections=[
            ('What AS 1288 covers', '''<p>AS 1288 <em>Glass in buildings — Selection and installation</em> is the Australian Standard for choosing and installing glass. The current edition is <strong>AS 1288:2021</strong>, the fifth edition, which replaced AS 1288‑2006 in June 2021. It covers glass for wind loading, human impact and special uses such as overhead glazing and barriers.</p>
<p>The National Construction Code (NCC) brings it in. For Class 2 to 9 buildings, NCC Volume One references AS 1288. For houses, NCC Volume Two lets you use AS 1288 for glass selection and safety glazing (or AS 2047 for windows), and the ABCB Housing Provisions set out deemed-to-satisfy rules in Part 8: windows (8.2), glass sizing and installation (8.3) and human impact (8.4).</p>'''),
            ('Where Grade A safety glazing is needed in houses', '''<p>Part 8.4 of the ABCB Housing Provisions (Glazing — human impact) sets out the locations where people are most likely to walk into glass. In plain terms:</p>
<ul>
<li><strong>Doors</strong> — Grade A safety glazing. Unframed doors need toughened glass at least 10 mm thick.</li>
<li><strong>Door side panels</strong> — framed glass less than 300 mm from the nearest edge of the doorway opening must be Grade A, with limited exceptions for annealed glass based on a sight-line test.</li>
<li><strong>Low-level glazing</strong> — where the lowest sight line is less than 500 mm above the highest abutting finished floor, use Grade A safety glazing, or annealed glass at least 5 mm thick up to 1.2 m².</li>
<li><strong>Bathrooms, ensuites and shower screens</strong> — all glazing less than 2.0 m above the highest abutting finished level must be Grade A safety glazing.</li>
</ul>
<p>Grade A safety glass is toughened or laminated glass. Commercial buildings follow AS 1288 itself through NCC Volume One, which has its own detail — read the standard for those jobs.</p>'''),
            ('Marking: prove what went in', '''<p>Safety glass has to be permanently marked — etched, or with a label that cannot be reused once removed — showing the standard, the manufacturer, the grade, the thickness and the type. AS/NZS 2208 is the standard for safety glazing materials. On a replacement job, the mark on the glass coming out is also a quick check of what was there before.</p>'''),
            ('A simple routine that avoids the expensive mistake', '''<ol>
<li><strong>At the survey</strong>, note where each opening is: in a door, beside a door, low down, or in a wet area. A photo of each opening makes it obvious later.</li>
<li><strong>When you quote</strong>, put the glass type and grade on the line — "6.38 mm laminated Grade A", not just "clear".</li>
<li><strong>When you order</strong>, make sure the purchase order carries the same description, so the supplier makes what you quoted.</li>
<li><strong>On the day</strong>, check the mark on the glass before it goes in.</li>
</ol>'''),
        ],
        coglass_note='Coglass does not check your glass against AS 1288 for you — that stays with you and the standard. What it does is keep the specification consistent from survey to fitting:',
        coglass=[FIT_SURVEY, FIT_SPEC, FIT_DOCS],
        sources=[
            ('Standards Australia — AS 1288:2021 published', 'https://www.standards.org.au/blog/as-1288-2021'),
            ('ABCB — Housing Provisions Part 8.4, Glazing: human impact (NCC 2022)', 'https://www.abcb.gov.au/editions/ncc-2022/adopted/housing-provisions/8-glazing/part-84-glazing-human-impact'),
            ('ABCB — NCC Volume One referenced documents', 'https://www.abcb.gov.au/editions/ncc-2022/adopted/volume-one/2-referenced-documents/referenced-documents'),
        ],
        cta=('Keep the glass you quoted the glass you fit', 'Try the live demo to see a job going from survey to purchase order to fitting in Coglass.'),
    ),
    dict(
        slug='gst-tax-invoices', nav='GST tax invoices',
        blurb='What an Australian tax invoice must show, the $82.50 and $1,000 thresholds, and getting it all into BAS.',
        title='GST Tax Invoices for Australian Glaziers | Coglass',
        description='What a GST tax invoice must show in Australia: your ABN, the words "tax invoice", GST at 10%, the $82.50 '
                    'and $1,000 thresholds, the 28-day rule and BAS — a guide for glaziers.',
        h1='GST tax invoices: a guide for Australian glaziers',
        lead='What your invoices need to show for GST, when you need the buyer\'s ABN on them, and how the figures get to your BAS.',
        sections=[
            ('GST in one paragraph', '''<p>GST is 10% on most goods and services sold in Australia, including glass and glazing work. You must register for GST once your turnover is $75,000 or more a year. Most businesses report GST quarterly on their Business Activity Statement (BAS); monthly reporting applies at $20 million or more, or if the ATO directs it.</p>'''),
            ('What a tax invoice must show', '''<p>A tax invoice lets a GST-registered customer — a builder, a shopfitter, a property manager — claim the GST back. It must show:</p>
<ul>
<li>that it is intended to be a tax invoice (heading it "Tax invoice" is the simplest way);</li>
<li>your identity and your ABN;</li>
<li>the date it was issued;</li>
<li>a brief description of what was sold — the glass, the work, the quantities;</li>
<li>the GST amount, or a statement that the total price includes GST.</li>
</ul>'''),
            ('The thresholds that catch people out', '''<div class="table-wrap"><table>
<tr><th scope="col">Sale (including GST)</th><th scope="col">What you need to do</th></tr>
<tr><td>$82.50 or less</td><td>No tax invoice needed.</td></tr>
<tr><td>Over $82.50 and under $1,000</td><td>A tax invoice with the details above, if the customer asks.</td></tr>
<tr><td>$1,000 or more</td><td>The tax invoice must also show the buyer's identity or ABN.</td></tr>
</table></div>
<p>If a customer asks for a tax invoice, you must give it to them within 28 days. Most glaziers simply issue one on every job — and on a $1,000-plus job for a business customer, put their business name and ABN on it from the start.</p>'''),
            ('Deposits and progress payments', '''<p>Many glazing jobs take a deposit before glass is ordered. GST generally follows the payment or the invoice, depending on whether you account on a cash or accruals basis — ask your accountant which applies to you, and make sure the deposit invoice and the final invoice add up to the job, so GST isn't counted twice.</p>'''),
        ],
        coglass_note='Coglass is not BAS software. It produces the invoices and hands them to Xero, where your BAS is prepared:',
        coglass=[FIT_INVOICES, FIT_XERO,
                 '<strong>Customers pay by card</strong> from the invoice link when you connect your own Stripe account, and the payment is recorded on the invoice.'],
        sources=[
            ('ATO — Tax invoices', 'https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices'),
            ('ATO — Registering for GST', 'https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst'),
            ('ATO — How Australian GST works', 'https://www.ato.gov.au/businesses-and-organisations/international-tax-for-business/gst-for-non-resident-businesses/how-australian-gst-works'),
        ],
        cta=('Invoices out, payments in, BAS in Xero', 'Try the live demo to see a job from deposit invoice to paid, and how it lands in Xero.'),
    ),
    dict(
        slug='swms-working-at-height', nav='SWMS and working at height',
        blurb='When a Safe Work Method Statement is required for glazing work, and keeping one with every job.',
        title='SWMS for Glaziers: Working at Height in Australia | Coglass',
        description='When Australian glaziers need a Safe Work Method Statement (SWMS): high-risk construction work, the 2 metre '
                    'fall rule, what a SWMS covers, and keeping it on the job.',
        h1='SWMS and working at height: a guide for Australian glaziers',
        lead='Glazing work above the ground floor is often high-risk construction work. Here is when a Safe Work Method Statement '
             'is required, what goes in it, and how to keep one with every job.',
        sections=[
            ('When you need a SWMS', '''<p>Under the model Work Health and Safety (WHS) Regulations, construction work that involves a risk of a person falling more than <strong>2 metres</strong> is high-risk construction work. A Safe Work Method Statement must be prepared <em>before</em> that work starts, and the work must be done in line with it.</p>
<p>For glaziers that commonly means first-floor and higher windows, shopfronts and curtain walling worked from scaffold or a mobile elevating work platform, balustrades on balconies and stairwells, and overhead glazing. Other high-risk categories can apply too — for example work near traffic or powered mobile plant.</p>
<p>WHS laws are made by each state and territory. Most follow the model regulations; South Australia moved from a 3 metre to a 2 metre threshold on 1 July 2026. Check your own regulator's guidance — SafeWork NSW, WorkSafe Victoria, WorkSafe Queensland and so on.</p>'''),
            ('What a SWMS covers', '''<ul>
<li>the high-risk construction work being done;</li>
<li>the hazards and risks of that work;</li>
<li>the control measures, and how they will be put in place, monitored and reviewed;</li>
<li>written so the workers doing the job can follow it — and kept available on site.</li>
</ul>
<p>A generic SWMS copied from job to job tends to miss what is different about this site: the access, the ground conditions, the size and weight of the panes, who else is working nearby.</p>'''),
            ('Make the survey do the work', '''<p>The person who surveys the job already knows how high the openings are, how you will get to them and what access equipment you will need. Capture it then — access level, photos of the elevation, notes on the ground and parking — and the SWMS for the fitting crew starts from facts rather than a blank template.</p>'''),
        ],
        coglass_note='Coglass keeps a risk assessment and method statement with each job. It is a record you fill in, not a state-specific SWMS template — check it against your regulator\'s requirements:',
        coglass=[FIT_RAMS, FIT_SURVEY, FIT_HIRE],
        sources=[
            ('Safe Work Australia — Working at heights (construction)', 'https://safeworkaustralia.gov.au/duties-tool/construction/hazards-information/working-heights'),
            ('SafeWork SA — Lowering the height threshold', 'https://safework.sa.gov.au/news-and-alerts/news/news/2025/lowering-height-threshold-will-raise-safety-standards'),
        ],
        cta=('Every job with its safety paperwork', 'Try the live demo to see a survey turning into a job, a risk assessment and a fitting.'),
    ),
    dict(
        slug='glazing-software-australia', nav='Coglass across Australia',
        blurb='Support hours from Sydney to Perth, working out of range, and setting Coglass up for your business.',
        title='Glazing Software Across Australia: Sydney to Perth | Coglass',
        description='Coglass for glaziers across Australia — Sydney, Melbourne, Brisbane, Perth, Adelaide, Hobart, Darwin and '
                    'Canberra: support hours in your time zone, working out of range, and getting set up.',
        h1='Glazing software for glaziers across Australia',
        lead='From Sydney to Perth: when you can reach our team, how Coglass copes with long drives and patchy coverage, and how '
             'we get you set up.',
        sections=[
            ('Support hours in your time zone', '''<p>Our team is in the UK. Email any time and we usually reply within one UK working day; the live demo is open whenever suits you, early morning or evening. How far ahead of the UK you are depends on your city and the season:</p>
<div class="table-wrap"><table>
<tr><th scope="col">City</th><th scope="col">Time zone</th><th scope="col">Ahead of the UK, Nov–Mar</th><th scope="col">Ahead of the UK, Apr–Sep</th></tr>
<tr><th scope="row">Sydney, Melbourne, Canberra, Hobart</th><td>AEST / AEDT</td><td>11 hours</td><td>9 hours</td></tr>
<tr><th scope="row">Brisbane</th><td>AEST (no daylight saving)</td><td>10 hours</td><td>9 hours</td></tr>
<tr><th scope="row">Adelaide</th><td>ACST / ACDT</td><td>10½ hours</td><td>8½ hours</td></tr>
<tr><th scope="row">Darwin</th><td>ACST (no daylight saving)</td><td>9½ hours</td><td>8½ hours</td></tr>
<tr><th scope="row">Perth</th><td>AWST (no daylight saving)</td><td>8 hours</td><td>7 hours</td></tr>
</table></div>
<p class="fine">For a few weeks in October and around the start of April, both countries are on summer time at once and the gap is an hour different — Sydney is then 10 hours ahead.</p>'''),
            ('Long drives and patchy coverage', '''<p>A survey two hours up the highway, a fitting on a rural block with one bar of signal: the phone app is built for it. Surveys, drawings, photos and fitting sign-offs are saved on the phone and sync when you are back in range. The planner shows which ready jobs are close to the day's other stops, scored by driving distance rather than a straight line, so a long drive can pick up a second job on the way.</p>'''),
            ('Getting set up', '''<p>Coglass is priced in Australian dollars and sold to registered businesses. Try the live demo to see how it works on a demo company's jobs; when your account starts, email us and we will help you set up your products, trade prices, team and vans. There is no setup fee and no minimum term.</p>'''),
        ],
        coglass_note='What you get, wherever you are in Australia:',
        coglass=[FIT_OFFLINE,
                 '<strong>A planner for spread-out work.</strong> Drag surveys, fittings and deliveries onto people and vans, and see which ready jobs are near the day\'s other stops by driving distance.',
                 FIT_XERO],
        sources=[
            ('Australian Government — Time zones and daylight saving', 'https://info.australia.gov.au/about-australia/facts-and-figures/time-zones-and-daylight-saving'),
            ('NSW Government — Daylight saving', 'https://www.nsw.gov.au/about-nsw/daylight-saving'),
        ],
        cta=('Look around at a time that suits you', 'Try the live demo whenever you like — no sign-up and nothing to book. Email us with any questions.'),
    ),
]


# ============================================================================ New Zealand
GUIDES['nz'] = [
    dict(
        slug='nzs-4223-3-safety-glazing', nav='NZS 4223.3 safety glazing',
        blurb='What NZS 4223.3 covers, how it links to Building Code clause F2, and a routine that keeps the right glass on the job.',
        title='NZS 4223.3 Safety Glazing Guide for NZ Glaziers | Coglass',
        description='A plain-English guide to NZS 4223.3:2016 human impact safety glazing for New Zealand glaziers: what it covers, '
                    'how F2/AS1 and the Building Code use it, and keeping the specification right from survey to fit.',
        h1='NZS 4223.3 safety glazing: a guide for New Zealand glaziers',
        lead='How human-impact safety glazing works under the New Zealand Building Code, what NZS 4223.3 covers, and a simple routine '
             'that makes sure the glass you specified is the glass that goes in.',
        sections=[
            ('The standard and the Building Code', '''<p><strong>NZS 4223.3:2016</strong> <em>Glazing in buildings — Part 3: Human impact safety requirements</em> is the New Zealand standard for glass that people could walk into, fall against or break. The 2016 edition (with Amendment 1, May 2016) replaced NZS 4223.3:1999.</p>
<p>It is a way of complying with the Building Code. MBIE's Acceptable Solution <strong>F2/AS1</strong> — for clause F2, <em>Hazardous building materials</em> — cites it for human impact, including glazing in bathrooms, and it is also cited for clause B1 (Structure) and F4 (Safety from falling).</p>'''),
            ('What it applies to', '''<p>NZS 4223.3 applies to glazing that is wholly or partly within <strong>2000 mm of the floor or ground</strong> and isn't protected from impact. Inside that zone, the standard sets out where safety glazing is needed and how the glass must be selected — the places people are most likely to collide with glass, such as doors and the panels beside them, low-level glazing, and bathrooms and shower areas.</p>
<p>The exact zones, grades and sizes are in the standard itself. Don't assume they are the same as Australia's AS 1288 — the two are separate standards.</p>'''),
            ('A routine that avoids the expensive mistake', '''<ol>
<li><strong>At the measure-up</strong>, note where each opening is — in or beside a door, low down, in a bathroom, on a stair or landing — and take a photo.</li>
<li><strong>When you quote</strong>, put the glass type and safety grade on the line, not just "clear".</li>
<li><strong>When you order</strong>, make sure the purchase order carries the same description, so the supplier makes what you quoted.</li>
<li><strong>On the day</strong>, check the safety-glass mark on each pane before it goes in, and keep a photo for the job file.</li>
</ol>'''),
        ],
        coglass_note='Coglass does not check your glass against NZS 4223.3 — that stays with you and the standard. It keeps the specification consistent from measure-up to fitting:',
        coglass=[FIT_SURVEY, FIT_SPEC, FIT_DOCS],
        sources=[
            ('MBIE Building Performance — NZS 4223.3:2016', 'https://codehub.building.govt.nz/resources/4223-32016-nzs'),
            ('MBIE Building Performance — F2 Hazardous building materials: acceptable solutions', 'https://www.building.govt.nz/building-code-compliance/f-safety-of-users/f2-hazardous-building-materials/acceptable-solutions-and-verification-methods'),
        ],
        cta=('Keep the glass you quoted the glass you fit', 'Try the live demo to see a job going from measure-up to purchase order to fitting in Coglass.'),
    ),
    dict(
        slug='gst-taxable-supply-information', nav='GST and taxable supply information',
        blurb='GST at 15% and what your invoices must show since tax invoices became "taxable supply information" in 2023.',
        title='GST Invoices for NZ Glaziers: Taxable Supply Info | Coglass',
        description='What New Zealand glaziers\' invoices must show for GST since 1 April 2023: taxable supply information, the '
                    '$200 and $1,000 thresholds, GST at 15% and the 28-day rule.',
        h1='GST invoices in New Zealand: a guide for glaziers',
        lead='Since April 2023 the rules talk about "taxable supply information" rather than tax invoices. Here is what your '
             'invoices need to show at each price level.',
        sections=[
            ('What changed in 2023', '''<p>From <strong>1 April 2023</strong>, Inland Revenue replaced the old tax invoice rules with <strong>taxable supply information</strong> (TSI). You no longer need one particular document — the information can be spread across invoices, contracts and statements — but most glaziers still send one invoice with everything on it, and you can still head it "Tax invoice". GST is 15%.</p>'''),
            ('What to show, by price', '''<div class="table-wrap"><table>
<tr><th scope="col">Supply (including GST)</th><th scope="col">Information to give</th></tr>
<tr><td>$200 or less</td><td>Your name, the date, a description of what was supplied, and the amount.</td></tr>
<tr><td>Over $200, up to $1,000</td><td>All of the above, plus your GST number, and either the amounts before and after GST with the GST shown, or the GST-inclusive total with a statement that it includes GST.</td></tr>
<tr><td>Over $1,000</td><td>All of the above, plus details that identify a GST-registered buyer — for example their name and an address, phone number, email, NZBN or website.</td></tr>
</table></div>
<p>If a GST-registered customer asks for the information on a supply over $200, you must give it within 28 days.</p>'''),
            ('In practice', '''<p>Builders, property managers and commercial customers will usually need the over-$1,000 information, so get their business details at the quote stage rather than chasing them at invoice time. Make sure deposit and final invoices add up to the job so the GST isn't counted twice.</p>'''),
        ],
        coglass_note='Coglass is not GST-return software. It produces the invoices and hands them to Xero, where your GST return is prepared:',
        coglass=[FIT_INVOICES, FIT_XERO,
                 '<strong>Customers pay by card</strong> from the invoice link when you connect your own Stripe account, and the payment is recorded on the invoice.'],
        sources=[
            ('Inland Revenue — Tax invoices for GST', 'https://www.ird.govt.nz/gst/tax-invoices-for-gst'),
            ('Inland Revenue — How tax invoices for GST work', 'https://www.ird.govt.nz/gst/tax-invoices-for-gst/how-tax-invoices-for-gst-work'),
        ],
        cta=('Invoices out, payments in, GST in Xero', 'Try the live demo to see a job from deposit invoice to paid, and how it lands in Xero.'),
    ),
    dict(
        slug='health-and-safety-working-at-height', nav='Health & safety and working at height',
        blurb='Your duties under HSWA 2015, site-specific safety plans, and notifying WorkSafe about work at height.',
        title='Health & Safety for NZ Glaziers: HSWA & Heights | Coglass',
        description='Health and safety for New Zealand glaziers: PCBU duties under HSWA 2015, site-specific safety plans, working at '
                    'height and when to notify WorkSafe — with safety paperwork kept on every job.',
        h1='Health and safety on glazing jobs in New Zealand',
        lead='Your duties as a PCBU, the site-specific safety plans main contractors ask for, and the work at height you must tell '
             'WorkSafe about before you start.',
        sections=[
            ('Your duty as a PCBU', '''<p>Under the <strong>Health and Safety at Work Act 2015</strong>, a glazing business is a PCBU — a person conducting a business or undertaking. Its primary duty is to ensure, so far as is reasonably practicable, the health and safety of its workers and of anyone else affected by its work: a safe work environment, safe plant and structures, and safe systems of work. Carrying and installing large panes, cutting, and working off ladders and scaffold are the obvious risks in glazing.</p>'''),
            ('Site-specific safety plans', '''<p>A <strong>site-specific safety plan</strong> (SSSP) sets out the hazards on a particular job and how they will be controlled. It isn't a document the Act itself names, but it is a common way to show you are meeting your duties, and main contractors routinely ask subcontractors for one before they come on site. A good one is about <em>this</em> site — access, heights, pane sizes and weights, who else is working nearby — not a copy of the last job's.</p>'''),
            ('Working at height and notifying WorkSafe', '''<p>WorkSafe's guidance <em>Working at height in New Zealand</em> expects businesses to manage the risk of falls on every job. Some work must also be notified to WorkSafe at least 24 hours before it starts — including construction work where someone could fall <strong>5 metres or more</strong>, and putting up or taking down scaffolding with that fall risk.</p>
<p>There are exclusions: work on a house up to and including two full storeys, work done from a ladder only, and minor or routine maintenance and repair. Check WorkSafe's notifications page for the full wording before relying on an exclusion.</p>'''),
        ],
        coglass_note='Coglass keeps the safety paperwork with each job. It is a record you fill in, not an official SSSP template — check it against what your main contractor and WorkSafe expect:',
        coglass=[FIT_RAMS, FIT_SURVEY, FIT_HIRE],
        sources=[
            ('WorkSafe — Introduction to the Health and Safety at Work Act 2015', 'https://www.worksafe.govt.nz/managing-health-and-safety/getting-started/introduction-hswa-special-guide'),
            ('WorkSafe — Working at height in New Zealand', 'https://www.worksafe.govt.nz/topic-and-industry/working-at-height/working-at-height-in-nz/'),
            ('WorkSafe — Notifying hazardous work', 'https://worksafe.govt.nz/notifications/hazardous-work/'),
            ('Site Safe — Site-specific safety plans', 'https://www.sitesafe.org.nz/products-and-services/sssp/'),
        ],
        cta=('Every job with its safety paperwork', 'Try the live demo to see a measure-up turning into a job, a risk assessment and a fitting.'),
    ),
]


# ============================================================================ South Africa
GUIDES['za'] = [
    dict(
        slug='sans-10400-n-safety-glazing', nav='SANS 10400-N safety glazing',
        blurb='What Part N of the building regulations asks of glazing, SANS 1263-1 and the NRCS mark on safety glass.',
        title='SANS 10400-N Safety Glazing Guide for Glaziers | Coglass',
        description='A plain-English guide to SANS 10400-N (Part N: Glazing) for South African glaziers: what regulation N1 requires, '
                    'SANS 1263-1 safety glazing, the NRCS VC 9003 mark, and keeping the specification right on every job.',
        h1='SANS 10400-N safety glazing: a guide for South African glaziers',
        lead='What Part N of the National Building Regulations asks of glazing, how SANS 1263-1 and the NRCS compulsory '
             'specification fit in, and a routine that keeps the right glass on the job.',
        sections=[
            ('What Part N requires', '''<p>Part N of the National Building Regulations deals with glazing. Regulation <strong>N1</strong> says glazing must be securely fixed and durable, withstand the wind loads it can expect, keep water out, and be visible to people walking towards it. It also says glass and plastics must give a level of safety suited to where the glazing is and how many people will be around it.</p>
<p>You are <em>deemed to satisfy</em> the regulation if the glazing material is <strong>selected, fixed and marked in accordance with SANS 10400-N</strong>. SANS 10137, the code of practice for installing glazing in buildings, is commonly specified alongside it.</p>'''),
            ('Where safety glazing comes in', '''<p>SANS 10400-N identifies the places where people are most likely to collide with glass and where safety glazing is needed — glass in doors and close to doors, low-level glass near the floor, and glass around baths and showers among them. The exact distances, heights and pane-size exceptions are set out in the standard; work from a current copy rather than a rule of thumb.</p>'''),
            ('Performance and marking: SANS 1263-1 and the NRCS', '''<p>Safety glazing must perform to <strong>SANS 1263-1</strong>, and each pane must be permanently marked so the mark can be seen after installation.</p>
<p>Safety glass is also covered by the National Regulator for Compulsory Specifications' compulsory specification <strong>VC 9003</strong> (in force since 16 July 2014). On top of the SANS 1263-1 marking, each pane must permanently carry an <strong>"NRCS"</strong> approval mark with its number, in letters at least 2.5 mm high. Checking that mark on delivery is a quick way to catch glass that should never have reached site.</p>'''),
            ('A routine that avoids the expensive mistake', '''<ol>
<li><strong>At the measure</strong>, note where each opening is — in or near a door, low down, by a bath or shower — and take a photo.</li>
<li><strong>When you quote</strong>, put the glass type and safety classification on the line, not just "clear".</li>
<li><strong>When you order</strong>, make sure the purchase order carries the same description.</li>
<li><strong>On delivery and on the day</strong>, check the SANS 1263-1 and NRCS marks before the glass goes in.</li>
</ol>'''),
        ],
        coglass_note='Coglass does not check your glass against SANS 10400-N — that stays with you and the standard. It keeps the specification consistent from measure to fitting:',
        coglass=[FIT_SURVEY, FIT_SPEC, FIT_DOCS],
        sources=[
            ('National Building Regulations — Regulation N1, type and fixing of glazing', 'https://www.acts.co.za/national-building/r2378_n1__type_and_fixing_of_g'),
            ('Government of South Africa — NRCS compulsory specification notices', 'https://www.gov.za/documents/notices/national-regulator-compulsory-specifications-act-compulsory-specification-40'),
        ],
        cta=('Keep the glass you quoted the glass you fit', 'Try the live demo to see a job going from measure to purchase order to fitting in Coglass.'),
    ),
    dict(
        slug='vat-tax-invoices', nav='VAT tax invoices',
        blurb='Full and abridged tax invoices, the R5,000 and R50 thresholds, and the 21-day rule.',
        title='VAT Tax Invoices for SA Glaziers: the R5,000 Rule | Coglass',
        description='What a South African VAT tax invoice must show: full versus abridged tax invoices, the R5,000 and R50 '
                    'thresholds, the 21-day rule and VAT at 15% — a guide for glaziers.',
        h1='VAT tax invoices: a guide for South African glaziers',
        lead='When you need a full tax invoice, when an abridged one will do, and what each must show — so your customers can '
             'claim their input VAT and SARS has nothing to query.',
        sections=[
            ('VAT at 15%', '''<p>The standard VAT rate in South Africa is <strong>15%</strong>. The increase to 15.5% announced for May 2025 was withdrawn in April 2025, and the February 2026 Budget left the rate unchanged.</p>'''),
            ('Full or abridged: the thresholds', '''<div class="table-wrap"><table>
<tr><th scope="col">Consideration (including VAT)</th><th scope="col">What you issue</th></tr>
<tr><td>R50 or less</td><td>No tax invoice needed — a till slip is acceptable.</td></tr>
<tr><td>More than R50, up to R5,000</td><td>An abridged tax invoice is allowed.</td></tr>
<tr><td>More than R5,000</td><td>A full tax invoice.</td></tr>
</table></div>
<p>A tax invoice must be issued within <strong>21 days</strong> of the supply.</p>'''),
            ('What a full tax invoice must show', '''<ul>
<li>the words "Tax Invoice", "VAT Invoice" or "Invoice";</li>
<li>your name, address and VAT registration number;</li>
<li>the customer's name, address and — where they have one — VAT registration number;</li>
<li>a serial number and the date of issue;</li>
<li>a description of the goods or services, with the quantity or volume;</li>
<li>the value of the supply, the VAT charged and the total.</li>
</ul>
<p>An abridged tax invoice can leave out the customer's details. Most glazing jobs for builders and companies are well over R5,000, so collect the customer's registered name, address and VAT number when you quote, not when you invoice.</p>'''),
        ],
        coglass_note='Coglass is not VAT-return software. It produces the invoices and hands them to Xero, where your VAT201 figures are prepared:',
        coglass=[FIT_INVOICES, FIT_XERO],
        sources=[
            ('SARS — Tax invoices', 'https://www.sars.gov.za/businesses-and-employers/government/tax-invoices/'),
            ('SAnews — Proposed VAT increase officially withdrawn', 'https://www.sanews.gov.za/south-africa/proposed-vat-increase-officially-withdrawn'),
        ],
        cta=('Invoices out, payments in, VAT in Xero', 'Try the live demo to see a job from deposit invoice to paid, and how it lands in Xero.'),
    ),
    dict(
        slug='power-cuts-offline-working', nav='Working through power cuts and dead spots',
        blurb='Keeping surveys, fittings and the workshop going when the power or the signal drops.',
        title='Power Cuts & No Signal: Glazing in South Africa | Coglass',
        description='How Coglass keeps South African glaziers working when the power or signal drops: surveys and fitting sign-offs '
                    'saved on the phone, and a shop-floor iPad that keeps going when the workshop wifi is down.',
        h1='Working through power cuts and dead spots',
        lead='Load-shedding has been suspended since May 2025, but local outages, load reduction and patchy signal haven\'t gone '
             'away. Here is how to keep jobs moving when the connection doesn\'t.',
        sections=[
            ('Where things stand', '''<p>Eskom suspended load-shedding in May 2025, and by September 2026 it reported more than 470 days in a row without it. Local <strong>load reduction</strong> still affects some areas, and Eskom's target is to end it by March 2027. Add network dead spots on site and the odd router failure in the workshop, and any system that stops when the internet drops will cost you time.</p>'''),
            ('What actually needs to keep working', '''<ul>
<li><strong>On site</strong> — measuring, drawing and photographing openings, and signing off a fitting with the customer.</li>
<li><strong>In the workshop</strong> — seeing what to cut next and marking panes as made.</li>
<li><strong>In the office</strong> — less urgent: quotes and invoices can wait an hour, as long as nothing captured on site or at the bench is lost.</li>
</ul>'''),
            ('A sensible setup', '''<ul>
<li>Keep the office router and modem on a small UPS, so a short outage doesn't drop the connection.</li>
<li>Charge phones and tablets in the van and the workshop, and keep a power bank on every fitting team.</li>
<li>Use apps that save to the device first and sync later, rather than ones that need a live connection for every tap.</li>
</ul>'''),
        ],
        coglass_note='How Coglass behaves when the connection goes:',
        coglass=[FIT_OFFLINE, FIT_SURVEY,
                 '<strong>Nothing to re-type.</strong> Changes made offline queue on the device and sync on their own when the connection is back, with a visible banner while they are waiting.',
                 '<strong>The office web app needs a connection</strong> — it runs in the browser, so it waits for the power or the line to come back.'],
        sources=[
            ('Eskom — 2026 winter performance statement', 'https://www.eskom.co.za/eskom-fully-meets-2026-winter-demand-eaf-remains-at-its-highest-level-since-2020-67-79-and-diesel-expenditure-declines-by-r4-84-billion-or-81-64-to-deliver-energy-security/'),
            ('Eskom — Winter outlook statement', 'https://www.eskom.co.za/media-statement-winter-outlook-for-power-grid-again-predicts-no-loadshedding-system-stability-enables-key-energy-security-decisions-to-be-updated/'),
        ],
        cta=('See it work with the wifi off', 'Try the live demo to see a survey and a fitting captured offline and syncing afterwards.'),
    ),
]


# ============================================================================ United Kingdom
GUIDES['uk'] = [
    dict(
        slug='safety-glazing-approved-document-k', nav='Safety glazing: Approved Document K',
        blurb='Critical locations, BS EN 12600 classes, and the different rules in Wales, Scotland and Northern Ireland.',
        title='Safety Glazing & Approved Document K: UK Guide | Coglass',
        description='A plain-English guide to safety glazing in critical locations for UK glaziers: Approved Document K in England, '
                    'BS EN 12600 classes, BS 6262-4, and the rules in Wales, Scotland and Northern Ireland.',
        h1='Safety glazing in critical locations: a guide for UK glaziers',
        lead='Where safety glass is needed under Approved Document K, what "break safely" means in BS EN 12600 terms, and how the rules '
             'differ in Wales, Scotland and Northern Ireland.',
        sections=[
            ('England: Approved Document K', '''<p>In England, glazing that people might walk into is covered by requirement K4 of the Building Regulations and by <strong>Approved Document K</strong> (2013 edition, in force since 6 April 2013), which absorbed the old Approved Document N. Section 5 defines the <strong>critical locations</strong>:</p>
<ul>
<li>glazing in a <strong>door</strong>, between floor level and 1500 mm;</li>
<li>glazing <strong>within 300 mm of the edge of a door</strong>, between floor level and 1500 mm;</li>
<li><strong>any other glazing</strong> between floor level and 800 mm — low-level glazing in walls and partitions.</li>
</ul>'''),
            ('What the glass in a critical location must do', '''<p>In a critical location, glazing should do one of three things:</p>
<ol>
<li><strong>Break safely</strong> — classified to <strong>BS EN 12600</strong> (the pendulum impact test) as <strong>Class 3</strong> or better, or Class C of BS 6206. For door and side-panel panes wider than 900 mm the bar is higher: Class 2 (or Class B).</li>
<li><strong>Be robust, or in small panes</strong> — for example annealed glass at least 6 mm thick in small panes, or 4 mm in traditional leaded lights, within the limits Approved Document K sets out.</li>
<li><strong>Be permanently protected</strong> — behind a screen or barrier that stops people falling against it.</li>
</ol>
<p>In practice that usually means toughened or laminated glass. Approved Document K also covers manifestation (making large panes visible) and safe opening and cleaning — read it in full for those.</p>'''),
            ('BS 6262-4', '''<p><strong>BS 6262-4</strong> is the British Standard code of practice for glazing safety related to human impact; the current edition is BS 6262-4:2018. It is the industry's detailed reference — the Scottish and Irish guidance cite it directly — even though England's Approved Document K works from the BS EN 12600 classes above.</p>'''),
            ('Wales, Scotland and Northern Ireland', '''<ul>
<li><strong>Wales</strong> didn't take England's 2013 merger: glazing safety is still in a Wales-only <strong>Approved Document N</strong>, alongside Wales's own Approved Document K.</li>
<li><strong>Scotland</strong> — Building Standards Technical Handbook, <strong>standard 4.8</strong>: glazing within 800 mm of the floor, any glazing in a door leaf, and glazing within 300 mm of a door leaf and within 1.5 m of the floor should meet BS 6262-4 or be guarded.</li>
<li><strong>Northern Ireland</strong> — <strong>Technical Booklet V</strong> (Glazing), covering regulations 96 to 99.</li>
</ul>'''),
            ('A routine that avoids the expensive mistake', '''<ol>
<li><strong>At the survey</strong>, record where each opening is — in or beside a door, low level, a bathroom — with a photo.</li>
<li><strong>When you quote</strong>, put the glass and its safety class on the line.</li>
<li><strong>When you order</strong>, make sure the purchase order carries the same description.</li>
<li><strong>On the day</strong>, check the safety-glass mark before it goes in.</li>
</ol>'''),
        ],
        coglass_note='Coglass gives guidance — it is not a sign-off, and the final choice stays with you:',
        coglass=[
            '<strong>A heads-up on the line.</strong> On the work bench, when a pane is larger than a quick-reference UK guide for its glass type and thickness, Coglass shows a note; and for larger annealed panes it reminds you that doors, side panels and low-level glazing normally need safety glass. Guidance only, never a hard stop.',
            '<strong>A safety-glazing library.</strong> Coglass comes with notes on doors, low-level glazing, side panels, shower and bath screens, balustrades and overhead glazing that you can edit, switch off or add to.',
            '<strong>Online sales checked.</strong> ' + CS.shop('If you sell glass through the Coglass webshop', 'When the Coglass webshop launches (coming soon) and you sell glass through it') + ', customers are asked where the glass is going: non-safety glass is blocked for doors, glass within 300 mm of a door, low-level glazing and bathrooms, and balustrades and overhead glass come to you as an enquiry.',
            FIT_SURVEY, FIT_SPEC],
        sources=[
            ('GOV.UK — Approved Document K: protection from falling, collision and impact', 'https://www.gov.uk/government/publications/protection-from-falling-collision-and-impact-approved-document-k'),
            ('legislation.gov.uk — Building Regulations 2010, Schedule 1', 'https://www.legislation.gov.uk/uksi/2010/2214/schedule/1'),
            ('BSI — BS 6262-4:2018', 'https://knowledge.bsigroup.com/products/glazing-for-buildings-code-of-practice-for-safety-related-to-human-impact'),
            ('Welsh Government — Approved Document N: glazing safety', 'https://www.gov.wales/approved-document-n-glazing-safety-relation-impact-opening-and-cleaning'),
            ('Scottish Government — Building Standards Technical Handbook (domestic), 4.8', 'https://www.gov.scot/publications/building-standards-technical-handbook-2022-domestic/4-safety/4-8-danger-accidents/'),
            ('Department of Finance NI — Technical Booklet V', 'https://www.finance-ni.gov.uk/publications/technical-booklet-v'),
        ],
        cta=('Keep the glass you quoted the glass you fit', 'Try the live demo to see a job going from survey to purchase order to fitting in Coglass.'),
    ),
    dict(
        slug='making-tax-digital-xero', nav='Making Tax Digital and Xero',
        blurb='MTD for VAT, the MTD for Income Tax dates for sole traders, and where your glazing software fits.',
        title='Making Tax Digital for Glaziers: VAT & Income Tax | Coglass',
        description='Making Tax Digital for UK glaziers: MTD for VAT, MTD for Income Tax from April 2026 (£50,000), 2027 (£30,000) '
                    'and 2028 (£20,000), and how job software and Xero fit together.',
        h1='Making Tax Digital: a guide for UK glaziers',
        lead='MTD for VAT already covers every VAT-registered glazier, and MTD for Income Tax started for sole traders in April 2026. '
             'Here is who is in, when, and where your job software fits.',
        sections=[
            ('MTD for VAT', '''<p>Since April 2022, <strong>every VAT-registered business</strong> — whatever its turnover — has had to keep VAT records digitally and file VAT returns through MTD-compatible software. For most glaziers that means accounting software such as Xero, fed by the invoices and bills the business raises.</p>'''),
            ('MTD for Income Tax: sole traders and landlords', '''<p>Making Tax Digital for Income Tax applies to sole traders and landlords according to their <strong>qualifying income</strong> — self-employment plus property income, before expenses:</p>
<div class="table-wrap"><table>
<tr><th scope="col">Qualifying income</th><th scope="col">MTD for Income Tax from</th></tr>
<tr><td>Over £50,000</td><td>6 April 2026 (based on the 2024–25 tax return)</td></tr>
<tr><td>Over £30,000</td><td>6 April 2027</td></tr>
<tr><td>Over £20,000</td><td>6 April 2028</td></tr>
</table></div>
<p>If you are in, you keep digital records and send HMRC quarterly updates through compatible software, then finalise the year. Limited companies are not in MTD for Income Tax. Check your own position with HMRC's eligibility checker or your accountant.</p>'''),
            ('Where job software fits', '''<p>The figures HMRC sees start life on your jobs: deposit invoices, final invoices, card payments, supplier bills for glass. The less re-typing between your job system and your accounts, the fewer errors at quarter end. The usual setup is a job system that raises the paperwork, connected to accounting software that holds the books and files with HMRC. Xero says it is recognised by HMRC for both MTD for VAT and MTD for Income Tax — HMRC now lists compatible software through its online finder.</p>'''),
        ],
        coglass_note='Coglass is not MTD filing software. It raises the paperwork and sends it to Xero, which files with HMRC:',
        coglass=[FIT_INVOICES, FIT_XERO,
                 '<strong>Customers pay by card</strong> from the invoice link when you connect your own Stripe account, and the payment is recorded on the invoice.',
                 '<strong>VAT invoices</strong> with your VAT number, with UK VAT at 20%.'],
        sources=[
            ('GOV.UK — Making Tax Digital for VAT', 'https://www.gov.uk/government/news/making-tax-digital-for-vat-is-coming-are-you-ready'),
            ('GOV.UK — Check if you\'re eligible for Making Tax Digital for Income Tax', 'https://www.gov.uk/guidance/check-if-youre-eligible-for-making-tax-digital-for-income-tax'),
            ('GOV.UK — Find software for Making Tax Digital for Income Tax', 'https://www.gov.uk/guidance/find-software-thats-compatible-with-making-tax-digital-for-income-tax'),
            ('Xero — Making Tax Digital', 'https://www.xero.com/uk/programme/making-tax-digital/income-tax/'),
        ],
        cta=('From invoice to Xero without re-typing', 'Start a 14-day trial and connect your Xero organisation — or try the live demo first.'),
    ),
    dict(
        slug='van-mot-reminders', nav='Van MOTs and reminders',
        blurb='When vans need an MOT, Class 4 versus Class 7, the £1,000 fine, and never missing a due date.',
        title='Van MOT Rules & Reminders for Glazing Companies | Coglass',
        description='MOT rules for glazing vans in the UK: first MOT at three years, Class 4 and Class 7 vans, testing early, the '
                    '£1,000 fine — and MOT reminders for the whole fleet in Coglass.',
        h1='Van MOTs: a guide for glazing companies',
        lead='A van off the road is a fitting that doesn\'t happen. Here are the MOT rules for glazing vans, and how to make sure a '
             'due date never slips past.',
        sections=[
            ('When a van needs an MOT', '''<p>In Great Britain a van needs its first MOT by the <strong>third anniversary of its registration</strong>, then every year. Vans in Northern Ireland are also first tested at three years (it is cars that wait until four there), under the NI testing scheme.</p>'''),
            ('Class 4 or Class 7', '''<div class="table-wrap"><table>
<tr><th scope="col">Van</th><th scope="col">MOT class</th><th scope="col">Maximum fee</th></tr>
<tr><td>Goods vehicle up to 3,000 kg design gross weight</td><td>Class 4</td><td>£54.85</td></tr>
<tr><td>Goods vehicle over 3,000 kg, up to 3,500 kg</td><td>Class 7</td><td>£58.60</td></tr>
</table></div>
<p>Glazing vans with an A-frame and a full load of glass are often in the heavier bracket — check the plated weight, and book a garage that tests Class 7 if you need one.</p>'''),
            ('Book early, keep the date', '''<p>You can have the MOT up to <strong>one month (minus a day)</strong> before it is due and keep the same renewal date — so there's no reason to leave it to the last week. Driving without a valid MOT can mean a fine of up to <strong>£1,000</strong>, and it can affect your insurance. GOV.UK runs a free reminder service by text or email, a month before each due date.</p>'''),
            ('Running a fleet', '''<p>With several vans, the dates spread across the year and get lost. Keep them in one list with the paperwork, decide who books them, and give yourself a series of nudges rather than a single reminder.</p>'''),
        ],
        coglass_note='Coglass keeps the fleet with the jobs:',
        coglass=[
            '<strong>MOT dates for every van</strong>, flagged OK, due soon or overdue, with the certificates stored on the vehicle.',
            '<strong>Reminders that escalate.</strong> Set, per van, how many days ahead and how many nudges; Coglass reminds the team in its notifications as the date approaches, on the day, and if it lapses.',
            '<strong>Log each MOT</strong> with the date it was done and the next due date, so the reminders count down to the right day.',
            '<strong>Vans on the planner.</strong> Put a van with each person for the day, or let staff pick theirs on the phone — with a history of who drove what, and when.'],
        sources=[
            ('GOV.UK — When to get an MOT', 'https://www.gov.uk/getting-an-mot/when-to-get-an-mot'),
            ('GOV.UK — MOT test fees', 'https://www.gov.uk/getting-an-mot/mot-test-fees'),
            ('GOV.UK — Get an MOT reminder', 'https://www.gov.uk/mot-reminder'),
            ('nidirect — How the MOT scheme works', 'https://www.nidirect.gov.uk/articles/how-mot-scheme-works'),
        ],
        cta=('Keep every van on the road', 'Start a 14-day trial and add your fleet — or try the live demo first.'),
    ),
]

# ============================================================================ Ireland
GUIDES['ie'] = [
    dict(
        slug='safety-glazing-tgd-d', nav='Safety glazing: TGD D and BS 6262-4',
        blurb='Where safety glazing is needed under the Irish Building Regulations, and how TGD D and TGD K fit together.',
        title='Safety Glazing in Ireland: TGD D & BS 6262-4 | Coglass',
        description='A plain-English guide to safety glazing in Ireland: critical locations under Technical Guidance Document D, '
                    'BS 6262-4, glazing used as guarding under TGD K — for Irish glaziers.',
        h1='Safety glazing in Ireland: a guide for Irish glaziers',
        lead='Which Technical Guidance Document covers safety glazing in Ireland, where it is needed, and a routine that keeps the '
             'right glass on the job.',
        sections=[
            ('It\'s in TGD D, not TGD K', '''<p>In Ireland, the main guidance on safety glazing is <strong>Technical Guidance Document D</strong> (Materials and Workmanship, 2013), paragraph 1.5 — not TGD K, as people often assume. TGD D says unguarded glazing in <strong>critical locations</strong> should be safety glazing in line with the recommendations of <strong>BS 6262-4</strong>.</p>
<p><strong>TGD K</strong> (Stairways, Ladders, Ramps and Guards, 2014) deals with glazing only where it forms guarding — a glass balustrade or a screen protecting a drop — again by reference to BS 6262-4, and points back to TGD D for safety glazing generally.</p>'''),
            ('The critical locations', '''<p>TGD D's diagram follows the same layout as England's Approved Document K. In plain terms, the critical locations are:</p>
<ul>
<li>glazing in <strong>doors</strong>;</li>
<li>glazing in <strong>side panels beside doors</strong>;</li>
<li><strong>low-level glazing</strong> in walls and partitions.</li>
</ul>
<p>The exact heights and widths are in the diagram in TGD D and in BS 6262-4. Glazing in those zones that isn't guarded should be safety glazing — in practice, toughened or laminated glass.</p>'''),
            ('A routine that avoids the expensive mistake', '''<ol>
<li><strong>At the survey</strong>, note where each opening is — in or beside a door, low down, on a stairway or landing — with a photo.</li>
<li><strong>When you quote</strong>, put the glass and its safety class on the line, not just "clear".</li>
<li><strong>When you order</strong>, make sure the purchase order carries the same description.</li>
<li><strong>On the day</strong>, check the safety-glass mark, and keep a photo for the job file — useful for grant paperwork too.</li>
</ol>'''),
        ],
        coglass_note='Coglass doesn\'t sign off safety glazing for you — that stays with you and the guidance. It keeps the specification consistent from survey to fitting:',
        coglass=[FIT_SURVEY, FIT_SPEC, FIT_DOCS],
        sources=[
            ('gov.ie — Technical Guidance Document D (Materials and Workmanship), 2013', 'https://assets.gov.ie/100165/51323749-83aa-4710-81b2-78ef100672f2.pdf'),
            ('gov.ie — Technical Guidance Document K', 'https://www.gov.ie/en/publication/6b632-technical-guidance-document-k-stairways-ladders-ramps-and-guards'),
            ('BSI — BS 6262-4', 'https://knowledge.bsigroup.com/products/glazing-for-buildings-code-of-practice-for-safety-related-to-human-impact'),
        ],
        cta=('Keep the glass you quoted the glass you fit', 'Try the live demo to see a job going from survey to purchase order to fitting in Coglass.'),
    ),
    dict(
        slug='vat-rct-eircodes', nav='VAT, RCT and Eircodes',
        blurb='13.5% or 23%, the two-thirds rule, RCT and the reverse charge, and Eircodes on every job.',
        title='VAT, RCT & Eircodes for Irish Glaziers | Coglass',
        description='VAT, RCT and Eircodes for Irish glaziers: 13.5% for supply-and-fit, 23% for goods, the two-thirds rule, '
                    'Relevant Contracts Tax and the VAT reverse charge, and keeping Eircodes on every job.',
        h1='VAT, RCT and Eircodes: a guide for Irish glaziers',
        lead='The two VAT rates on glazing work, when the two-thirds rule changes the rate, how RCT and the reverse charge work for '
             'subcontractors — and why every job should carry its Eircode.',
        sections=[
            ('Two VAT rates', '''<p>Irish glazing work usually involves two VAT rates. Supplying <em>and installing</em> fixtures — construction services — is generally at the reduced rate of <strong>13.5%</strong>. Supplying building materials on their own (glass collected or delivered, not fitted) is at the standard rate of <strong>23%</strong>, as is scaffolding.</p>'''),
            ('The two-thirds rule', '''<p>On a supply-and-fit job, if the <strong>cost of the goods</strong> you use (excluding VAT) is more than <strong>two-thirds</strong> of the total VAT-exclusive price, the goods rate — 23% — applies to the whole job. That can catch a job where the glass is expensive and the fitting is quick. Note it is the <em>cost</em> of the goods to you, not what you charge for them. The rule doesn't apply where the RCT reverse charge applies, or between connected persons.</p>'''),
            ('RCT and the VAT reverse charge', '''<p><strong>Relevant Contracts Tax</strong> applies when a principal contractor pays a subcontractor for construction work. The principal deducts RCT at <strong>0%, 20% or 35%</strong>, depending on the subcontractor's record with Revenue, and all of it runs through Revenue Online Service (ROS).</p>
<p>Where RCT applies, the <strong>VAT reverse charge</strong> applies too: as the subcontractor you invoice without VAT and add the line <em>"VAT on this supply to be accounted for by the principal contractor"</em>, and the principal accounts for the VAT. A glazier working for a builder on one job and a homeowner on the next deals with both kinds of invoice.</p>'''),
            ('Eircodes on every job', '''<p>Every Irish address has a seven-character <strong>Eircode</strong>: a three-character routing key for the area, and a four-character identifier unique to the address — for example <em>A65 F4E2</em>. On rural jobs, where several houses share a townland name, the Eircode is what gets the fitter to the right door. Take it at the enquiry and keep it with the site address.</p>'''),
        ],
        coglass_note='What Coglass does today. RCT deductions and returns are done on ROS, not in Coglass:',
        coglass=[
            '<strong>Eircodes on addresses.</strong> On an Irish account, customer and site addresses have an Eircode field with a format check, and a county picker.',
            FIT_INVOICES, FIT_XERO, FIT_SURVEY],
        sources=[
            ('Revenue — VAT on construction services (Tax and Duty Manual)', 'https://www.revenue.ie/en/tax-professionals/tdm/value-added-tax/part11-immovable-goods/construction-services/construction-servcies.pdf'),
            ('Revenue — The two-thirds rule', 'https://www.revenue.ie/en/vat/vat-on-services/two-thirds-rule/index.aspx'),
            ('Revenue — Relevant Contracts Tax', 'https://www.revenue.ie/en/self-assessment-and-self-employment/rct/index.aspx'),
            ('Revenue — Reverse charge (self-accounting)', 'https://www.revenue.ie/en/vat/what-is-vat/reverse-charge-self-accounting.aspx'),
            ('Eircode — What is Eircode?', 'https://www.eircode.ie/what-is-eircode'),
        ],
        cta=('Every job with the right address', 'Try the live demo to see a glazing company\'s day in Coglass — no sign-up needed.'),
    ),
]


# ============================================================================ United States (hidden until US_LIVE)
# US spelling and trade words. "Where Coglass fits" lines only say what the US version does today (Dec 2026 —
# US_CA_REGIONS_LIVE tenants): inches & fractions, square-foot / linear-foot pricing, sales tax by area with exempt
# customers, US words, safety glass described to ANSI Z97.1 / CPSC 16 CFR 1201 in the catalog and design checks, a JHA
# for installation and delivery jobs, QuickBooks Online export files (one-click sync coming soon), Xero.
US_UPDATED = 'December 2026'
US_DATE_MODIFIED = '2026-12-07'
US_FINE = ('This page is general guidance, not legal advice. Codes are adopted and amended state by state and city by '
           'city — check the code your building department enforces, and the instructions from your glass and hardware '
           'suppliers, before relying on it.')
US_FINE_PRICING = ('This page is general guidance. The prices in the examples are made up to show the arithmetic — use '
                   'your own costs and your supplier\'s price list.')

FIT_US_INCHES = ('<strong>Inches, fractions and square feet.</strong> Type sizes the way you measure them — 36 1/2 × 48 3/4 — '
                 'and glass is priced per square foot, with edgework priced per linear foot.')
FIT_US_SPEC = ('<strong>The glass written down once.</strong> The product, make-up and processing you pick on the line go on '
               "the quote, the supplier's purchase order and the shop's cutting sheet, so everyone works from the same "
               'specification.')
FIT_US_PRICELISTS = ('<strong>Your prices, applied for you.</strong> Glass, edgework, holes and processing come from your own '
                     'catalog, with trade price lists and quantity breaks for contractor customers.')
FIT_US_TAX = ('<strong>Sales tax by state or local area.</strong> Set the rate for the area you work in, and mark tax-exempt '
              'customers and keep their certificate on file, so their quotes and invoices leave it off.')
FIT_US_MEASURE = ('<strong>Site measures on the phone.</strong> Each opening is measured, drawn and photographed, with notes, '
                  'GPS and access — and it works with no signal, syncing when you are back in coverage.')
FIT_US_IGU = ('<strong>IGU make-ups on the line.</strong> Each lite, the airspace, gas fill and spacer are set per line, and the '
              'same description goes on the quote, the purchase order and the pane label.')
FIT_US_SIGNOFF = ('<strong>Installer sign-off.</strong> The installer marks each lite installed, partly done or not installed, '
                  'with photos and the customer\'s signature — anything left over is flagged back to the office.')
FIT_US_ANSI = ('<strong>Safety glass described to US standards.</strong> Safety glass is described to ANSI Z97.1 / CPSC 16 CFR '
               '1201 in your product catalog and design checks.')
FIT_US_JHA = ('<strong>A Job Hazard Analysis (JHA)</strong> for installation and delivery jobs, as a PDF.')
FIT_US_QBO = ('<strong>QuickBooks Online.</strong> Works with QuickBooks Online — export ready-to-import files on every plan; '
              'one-click sync coming soon.')
FIT_US_XERO = ('<strong>Xero.</strong> If you keep your books in Xero, invoices, payments and supplier bills sync to it directly, '
               'coded to the accounts and tax rates you choose.')
FIT_US_DOCS = ('<strong>Paperwork on the job.</strong> Keep product sheets, certificates and photos in the job\'s Documents tab, '
               'next to the quote and invoice.')

GUIDES['us'] = [
    dict(
        slug='price-glass-per-square-foot', nav='Pricing glass per square foot',
        blurb='Square feet from inches, minimum charges, edgework per linear foot, holes and tempering — with a worked example.',
        title='How to Price Glass per Square Foot — a Guide for Glass Shops | Coglass',
        description='How to price cut glass per square foot: square feet from inches, rounding and minimum charges, edgework per '
                    'linear foot, holes, cut-outs and tempering, with a worked example for US glass shops.',
        h1='How to price glass per square foot',
        lead='The arithmetic behind a cut-glass price — square feet from inches, minimums, edgework by the linear foot and the '
             'extras — so every person in the shop quotes the same job the same way.',
        updated=US_UPDATED, date_modified=US_DATE_MODIFIED, fine=US_FINE_PRICING,
        sections=[
            ('Square feet from inches', '''<p>Flat glass is bought and sold by area, so the base of almost every glass price is the square foot. Multiply the width by the height in inches and divide by 144 (the square inches in a square foot):</p>
<p><strong>square feet = width (in) × height (in) ÷ 144</strong></p>
<p>A 36 1/2" × 48 3/4" lite is 36.5 × 48.75 = 1,779.4 square inches, or <strong>12.36 sq ft</strong>. Work in decimals while you calculate (1/8 = .125, 1/4 = .25, 3/8 = .375, 1/2 = .5, 5/8 = .625, 3/4 = .75, 7/8 = .875) and only round the answer. Our <a href="/us/glass-weight-calculator/">glass weight and price-per-square-foot calculator</a> does the conversion for you.</p>'''),
            ('Rounding and minimum charges', '''<p>Most shops don't charge for the exact area. Two habits are common, and whichever you use, write it down so everyone applies it the same way:</p>
<ul>
<li><strong>Round the size up</strong> — for example to the next whole inch, or the next even inch — before working out the area. It covers the waste around every cut.</li>
<li><strong>Set a minimum area per piece</strong> — for example 2 or 3 sq ft — so a small piece still pays for the handling, cutting and wrapping it takes.</li>
</ul>
<p>Thick glass, tinted, low-iron and specialty products often carry higher minimums or are sold in full sheets only. Check the supplier's terms before you quote a small piece of something unusual.</p>'''),
            ('What the square-foot price should cover', '''<p>Your price per square foot for each product is more than the glass cost on the supplier's price list. Build it from:</p>
<ul>
<li><strong>Glass cost</strong> per square foot, delivered to your shop.</li>
<li><strong>Waste and breakage</strong> — the offcuts you can't use and the occasional lite that breaks on the table.</li>
<li><strong>Handling</strong> — cutting, moving, racking and wrapping.</li>
<li><strong>Your margin.</strong></li>
</ul>
<p>Then add the work done to the glass as separate items, so a plain cut piece and a fully processed one are priced fairly.</p>'''),
            ('Edgework, holes, cut-outs and tempering', '''<p><strong>Edgework is priced per linear foot</strong> of edge. The perimeter of a rectangle is 2 × (width + height) in inches; divide by 12 for linear feet. The 36 1/2" × 48 3/4" lite has 2 × 85.25 = 170.5 inches of edge, or 14.2 linear feet. Price seamed, flat-polished, pencil-polished and beveled edges separately — they take different time on the machine.</p>
<p><strong>Holes and cut-outs</strong> are usually priced per each, often stepped by hole diameter, with notches and cut-outs priced by size or complexity.</p>
<p><strong>Tempering and laminating</strong> are usually priced per square foot with a minimum per piece, whether you temper in-house or send the glass to a fabricator. Remember all cutting, edgework and holes must be done <em>before</em> tempering — the glass can't be worked afterwards.</p>'''),
            ('A worked example', '''<p>A 1/4" clear tempered tabletop, 30" × 40", polished edge all around, with two holes. The prices are made up to show the arithmetic:</p>
<div class="table-wrap"><table>
<tr><th scope="col">Item</th><th scope="col">Quantity</th><th scope="col">Rate</th><th scope="col">Amount</th></tr>
<tr><td>1/4" clear, tempered</td><td>8.33 sq ft (30 × 40 ÷ 144)</td><td>$9.50 / sq ft</td><td>$79.17</td></tr>
<tr><td>Flat polished edge</td><td>11.67 linear ft (2 × 70 ÷ 12)</td><td>$3.00 / linear ft</td><td>$35.00</td></tr>
<tr><td>Holes up to 1"</td><td>2</td><td>$12.00 each</td><td>$24.00</td></tr>
<tr><th scope="row" colspan="3">Total before sales tax</th><td>$138.17</td></tr>
</table></div>
<p>Installation, delivery and removal of old glass are separate lines — price labor by the hour or by the opening, not by burying it in the square-foot price.</p>'''),
            ('A quick checklist', '''<ol>
<li>Convert fractions to decimals and work out the area in square feet.</li>
<li>Apply your rounding rule and minimum area.</li>
<li>Price the glass from your square-foot price for that product and thickness.</li>
<li>Add edgework by the linear foot, holes and cut-outs per each, and tempering or laminating.</li>
<li>Add labor, delivery and disposal as separate lines.</li>
<li>Add sales tax where it applies — or leave it off for a tax-exempt customer.</li>
</ol>'''),
        ],
        coglass_note='Coglass does this arithmetic on every line, from the prices you set:',
        coglass=[FIT_US_INCHES, FIT_US_PRICELISTS, FIT_US_SPEC, FIT_US_TAX],
        sources=[],
        cta=('Price every job the same way', 'Set up your own square-foot and linear-foot prices and quote your next job in Coglass.'),
    ),
    dict(
        slug='quoting-insulated-glass-units', nav='Quoting insulated glass units (IGUs)',
        blurb='What to record at the measure, how IGUs are priced, and how to stop a wrong unit being made.',
        title='Quoting Insulated Glass Units (IGUs) — a Guide for Glass Shops | Coglass',
        description='How to measure, specify and price insulated glass units: lites, airspace, gas fill, spacer, Low-E, tempered '
                    'lites and grilles — and how to make sure the unit you quoted is the unit that gets made.',
        h1='Quoting insulated glass units (IGUs)',
        lead='Replacing a fogged or broken IGU is everyday work — and an easy one to get wrong. What to record at the measure, '
             'how units are priced, and how to keep one description from the quote to the fabricator.',
        updated=US_UPDATED, date_modified=US_DATE_MODIFIED, fine=US_FINE_PRICING,
        sections=[
            ('What an IGU is made of', '''<p>An insulated glass unit is two lites of glass (three in a triple-pane unit) held apart by a spacer and sealed around the edge. The space between them — the airspace — is filled with dry air or a gas such as argon.</p>
<p>The <strong>overall thickness</strong> is the lites plus the airspace. A common 1" unit is 1/4" glass, a 1/2" airspace and 1/4" glass; a 3/4" unit is often 1/8" glass, a 1/2" airspace and 1/8" glass. A replacement unit has to match the overall thickness the sash or frame was built for, or it won't glaze in properly.</p>'''),
            ('What to record at the measure', '''<ul>
<li><strong>The size</strong> — and which size you measured. The glass size, the daylight opening and the sight size are different numbers; note the one you took and the deduction you'll make.</li>
<li><strong>The overall thickness</strong> of the existing unit, measured with a gauge.</li>
<li><strong>Each lite</strong>: thickness and type — clear, Low-E, tinted, obscure — and whether it is tempered or laminated. Note where the unit is: in or near a door, near the floor, by a tub or shower, by stairs. Those locations usually need safety glazing (see our <a href="/us/safety-glazing-hazardous-locations/">safety glazing guide</a>).</li>
<li><strong>The airspace, gas fill and spacer</strong> — including the spacer color, so the new unit matches the others in the house.</li>
<li><strong>Grilles</strong> between the glass: pattern, profile and color.</li>
<li><strong>Shape</strong> — for anything that isn't a rectangle, a template or a drawing with every dimension.</li>
<li><strong>Photos</strong> of the opening, the frame and any label or mark on the old unit.</li>
</ul>'''),
            ('How IGUs are priced', '''<p>Fabricators price units by the square foot for each make-up, usually with a minimum size, and then add:</p>
<ul>
<li>upcharges for tempered or laminated lites, Low-E, tints and low-iron glass;</li>
<li>gas fill and warm-edge spacers;</li>
<li>grilles, priced by pattern or by the number of lites;</li>
<li>shapes and oversize units.</li>
</ul>
<p>Your selling price is the fabricator's cost plus your margin, plus the labor to remove the old unit, set the new one and re-stop or re-glaze it, and disposal. Check the fabricator's maximum size and aspect ratio before you promise a large unit.</p>'''),
            ('One description, from quote to fabricator', '''<p>Most wrong units come from a description that changed somewhere between the measure, the quote and the order. Write the build-up once, outside lite first, and use it everywhere:</p>
<p><strong>IGU 1/4" Clear Tempered / 1/4" Low-E Tempered · 1/2" Argon · Black spacer · 23 7/8" × 35 1/2"</strong></p>
<p>The same line goes on the quote, the purchase order and the label on the finished unit. When the unit arrives, check it against that line before it leaves the shop.</p>'''),
            ('Tell the customer the lead time', '''<p>Units with tempered lites, grilles, special coatings or shapes take longer from the fabricator. Give the customer a realistic date when they accept the quote, and keep the job visible until the unit is in — fogged units are rarely an emergency, but a broken one in a door often is, so board up or temporarily glaze where you need to.</p>'''),
        ],
        coglass_note='Coglass keeps the unit you measured the unit that gets ordered and installed:',
        coglass=[FIT_US_MEASURE, FIT_US_IGU, FIT_US_INCHES, FIT_US_ANSI],
        sources=[],
        cta=('Quote IGUs without the remakes', 'Measure on the phone, quote the make-up and order it from the same line.'),
    ),
    dict(
        slug='quoting-frameless-shower-doors', nav='Quoting frameless shower doors',
        blurb='Measuring out-of-plumb walls, glass and hardware choices, door weight, and pricing a shower enclosure.',
        title='Quoting Frameless Shower Doors — a Guide for Glass Shops | Coglass',
        description='How to measure, specify and price frameless shower doors and enclosures: out-of-plumb walls, 3/8" and 1/2" '
                    'tempered glass, hinges and clamps, door weight, fabrication before tempering, and pricing.',
        h1='Quoting frameless shower doors',
        lead='Frameless showers are good work and unforgiving of mistakes: tempered glass can\'t be cut or drilled once it '
             'arrives. How to measure, specify and price them so the glass fits first time.',
        updated=US_UPDATED, date_modified=US_DATE_MODIFIED, fine=US_FINE,
        sections=[
            ('The usual layouts', '''<ul>
<li><strong>Single door</strong> between two walls.</li>
<li><strong>Door and inline panel</strong> — a fixed panel beside the door, often on a curb.</li>
<li><strong>90° corner</strong> — door and return panel.</li>
<li><strong>Neo-angle</strong> — three or more panels across a corner.</li>
<li><strong>Steam showers</strong> — fully enclosed, with a transom and seals; they need more hardware and closer tolerances.</li>
</ul>'''),
            ('Glass', '''<p>Frameless enclosures are usually <strong>3/8" or 1/2" tempered glass</strong> — 3/8" is the common choice, 1/2" feels heavier and more solid but needs heavier hardware. Clear and low-iron are the usual types, with patterned or acid-etched glass for privacy. Shower doors and enclosures are safety glazing (see our <a href="/us/safety-glazing-hazardous-locations/">safety glazing guide</a>), so every lite needs the permanent safety-glazing mark.</p>
<p>Many customers want a factory-applied protective coating to make cleaning easier; price it per square foot like any other process.</p>'''),
            ('Measuring', '''<p>Bathrooms are rarely square. At the measure:</p>
<ol>
<li>Check each wall for <strong>plumb</strong> with a level, and the curb or floor for <strong>level and slope</strong> — curbs often slope into the shower.</li>
<li>Measure the opening at the <strong>top, middle and bottom</strong>, and the height at each wall and at the door position.</li>
<li>Note what is behind the wall where hinges and clamps will go — studs, blocking or tile only.</li>
<li>Photograph everything, including the tile and the plumbing, so the drawing can be checked back at the shop.</li>
</ol>
<p>Out-of-plumb walls usually mean the panel against the wall is cut out of square to follow it. Draw each lite with every dimension and the position of every hinge, clamp, handle hole and notch before ordering.</p>'''),
            ('Hardware and door weight', '''<p>Hinges, clamps, handles and seals come as sets from the hardware supplier, with limits on <strong>door weight and width</strong>. Work out the weight before choosing hinges: 1/4" glass weighs about 3.25 lb per square foot, so 3/8" is about 4.9 lb and 1/2" about 6.5 lb. A 28" × 76" door is 14.78 sq ft — roughly 72 lb in 3/8" and 96 lb in 1/2". The <a href="/us/glass-weight-calculator/">glass weight calculator</a> does it for you.</p>
<p>Wall-mount hinges, glass-to-glass hinges, pivot hinges, clamps or U-channel, header or headerless — follow the hardware maker's instructions for hole sizes, positions and the gaps between panels.</p>'''),
            ('Fabrication happens before tempering', '''<p>Every hole, notch and polished edge must be in the glass <em>before</em> it is tempered. If a hole is in the wrong place, the lite is scrap. That is why the drawing matters more than on almost any other job: check the measurements, the hardware positions and the edge finish before the order goes to the temperer.</p>'''),
            ('Pricing a shower enclosure', '''<ul>
<li><strong>Glass</strong> per square foot, by thickness and type, with a minimum per lite.</li>
<li><strong>Polished edges</strong> per linear foot.</li>
<li><strong>Holes and notches</strong> per each.</li>
<li><strong>Coating</strong> per square foot, if chosen.</li>
<li><strong>Hardware</strong> per set, by finish — brushed nickel, matte black and brass usually cost more than chrome.</li>
<li><strong>Installation</strong> — by the job or by the hour, with removal of the old enclosure and any travel.</li>
</ul>
<p>Show the hardware finish and the glass type on the quote in words the customer recognizes, and get it signed off before you order — changes after the glass is tempered are expensive.</p>'''),
        ],
        coglass_note='Coglass keeps the drawing, the price and the order on the same line:',
        coglass=[FIT_US_MEASURE, FIT_US_INCHES, FIT_US_SPEC, FIT_US_SIGNOFF],
        sources=[],
        cta=('Measure it once, make it once', 'Draw the shower on the phone, price it from your catalog and send the order with the drawing.'),
    ),
    dict(
        slug='glass-shop-software-quickbooks-online', nav='Glass shop software and QuickBooks Online',
        blurb='What belongs in your shop software, what belongs in QuickBooks Online, and how to stop typing invoices twice.',
        title='Glass Shop Software and QuickBooks Online | Coglass',
        description='How glass shop software and QuickBooks Online fit together: what to keep where, getting invoices and '
                    'customers into QuickBooks, sales tax and exempt customers, and what to look for when choosing software.',
        h1='Glass shop software and QuickBooks Online',
        lead='QuickBooks Online is where many US glass shops keep their books. Here is how a glass-shop system and QuickBooks '
             'divide the work — so invoices are typed once and the books still balance.',
        updated=US_UPDATED, date_modified=US_DATE_MODIFIED,
        fine='This page is general guidance, not accounting or tax advice. Ask your bookkeeper or accountant how your own books '
             'should be set up.',
        sections=[
            ('Two systems, two jobs', '''<p>QuickBooks Online is built for the books: invoices and payments, bills, bank feeds, sales tax returns and your profit and loss. It isn't built to measure a window, draw a shower door, order glass from a fabricator or plan the installers' week.</p>
<p>Glass-shop software does the job side — enquiries, measures, quotes with the glass priced properly, purchase orders, the shop floor, scheduling and the installer's sign-off — and hands the finished invoice to QuickBooks. The rule that saves the most time: <strong>each invoice is created once</strong>, in the system where the job lives, and then passed to the books.</p>'''),
            ('What goes across to QuickBooks', '''<ul>
<li><strong>Invoices</strong> — the final figures, with sales tax.</li>
<li><strong>Customers</strong> — so names and addresses match in both places.</li>
<li><strong>Payments</strong> — so the invoice shows as paid.</li>
<li><strong>Vendors</strong> (your glass and hardware suppliers) and, if you track them, the bills for what you bought.</li>
</ul>
<p>Quotes, measures, drawings and schedules stay in the shop software; QuickBooks doesn't need them.</p>'''),
            ('Import files or a direct sync', '''<p>There are two ways to get the data across. A <strong>direct sync</strong> connects the two systems and sends each invoice as it's created. An <strong>import file</strong> is a spreadsheet in QuickBooks Online's own layout, which you upload from QuickBooks (in QuickBooks Online, open the settings menu and choose Import data). Import files take a minute a week and need nothing connected; a sync saves that minute.</p>
<p>Whichever you use, export on a routine — weekly, or before your bookkeeper starts — and don't create the same invoice by hand in QuickBooks as well, or it will be counted twice.</p>'''),
            ('Sales tax and exempt customers', '''<p>Sales tax on glass work depends on the state, sometimes the county and city, and on the kind of job — repair, new construction, materials only. Many contractor customers buy for resale or hold exemption certificates.</p>
<ul>
<li>Set the rate in your shop software for the area the job is in, so the quote the customer accepted already shows the right tax.</li>
<li>Mark exempt customers once, and keep their certificate on file.</li>
<li>Make sure the tax on the invoice that reaches QuickBooks is the tax the customer was charged — don't let the books recalculate it differently.</li>
</ul>
<p>Your accountant can tell you what is taxable in the states you work in.</p>'''),
            ('Keep the lists tidy', '''<ul>
<li>Use the same customer name in both systems — "Smith Construction LLC", not "Smith Const." in one and "John Smith" in the other — or QuickBooks will create duplicates.</li>
<li>Decide which products and services map to which QuickBooks items and income accounts before the first export.</li>
<li>Let one system number the invoices, and don't renumber them in the other.</li>
</ul>'''),
            ('Choosing shop software: questions to ask', '''<ol>
<li><strong>Does it do glass maths?</strong> Inches and fractions, square-foot and linear-foot pricing, IGU make-ups, holes, cut-outs and tempering.</li>
<li><strong>How is it priced?</strong> Per user, or per shop? Per-user pricing grows every time you hire an installer.</li>
<li><strong>Does the installer app work with no signal?</strong> Basements and new builds often have none.</li>
<li><strong>How does it get invoices into QuickBooks Online?</strong> And what does that cost?</li>
<li><strong>Can you try it on your own jobs</strong> before you pay?</li>
</ol>'''),
        ],
        coglass_note='How Coglass fits with your books today:',
        coglass=[FIT_US_QBO, FIT_US_XERO, FIT_US_TAX, FIT_US_INCHES],
        sources=[],
        cta=('Keep the job side in Coglass', 'Quote, order, schedule and invoice in Coglass, and take ready-to-import files to QuickBooks Online.'),
    ),
    dict(
        slug='safety-glazing-hazardous-locations', nav='Safety glazing and hazardous locations',
        blurb='Doors, glass beside doors, large low windows, tubs and showers, stairs: where safety glazing is usually required.',
        title='Safety Glazing and Hazardous Locations (IRC R308) — a Guide for Glaziers | Coglass',
        description='A plain-English guide to safety glazing in hazardous locations for US glaziers: IRC R308, CPSC 16 CFR 1201 '
                    'categories, ANSI Z97.1, the permanent mark, and a routine that keeps the right glass on the job.',
        h1='Safety glazing and hazardous locations',
        lead='Which openings usually need tempered or laminated safety glass in a home, how safety glass is tested and marked, '
             'and a simple routine that makes sure the glass you specified is the glass that gets installed.',
        updated=US_UPDATED, date_modified=US_DATE_MODIFIED, fine=US_FINE,
        sections=[
            ('Where the rules come from', '''<p>For one- and two-family homes, most US jurisdictions adopt the <strong>International Residential Code (IRC)</strong>, with or without local amendments. Section <strong>R308</strong> covers glazing, and R308.4 lists the <em>hazardous locations</em> — places where people are likely to walk or fall into glass — that need safety glazing. Commercial buildings follow the International Building Code (IBC) instead, in Section 2406.</p>
<p>Which edition is enforced, and what has been amended, varies by state and city. <strong>Always check IRC R308 as adopted by your local code, and ask your building department when in doubt.</strong> The summary below is general guidance, not legal advice.</p>'''),
            ('Hazardous locations in a home, in plain terms', '''<p>In recent editions of the IRC, safety glazing is generally required for:</p>
<ul>
<li><strong>Glass in doors</strong> — swinging, sliding and bifold doors, with limited exceptions such as small openings and decorative glass.</li>
<li><strong>Glass next to doors</strong> — within a 24-inch arc of either vertical edge of a door in its closed position, where the bottom edge of the glass is less than 60 inches above the floor.</li>
<li><strong>Large, low windows</strong> — a single pane where all of these apply: more than 9 square feet, bottom edge less than 18 inches above the floor, top edge more than 36 inches above the floor, and a walking surface within 36 inches horizontally.</li>
<li><strong>Guards and railings</strong> — glass in railings, regardless of size or height.</li>
<li><strong>Wet surfaces</strong> — glass in walls and enclosures facing tubs, showers, hot tubs, whirlpools, saunas, steam rooms and indoor or outdoor pools, where the bottom edge is less than 60 inches above a standing or walking surface.</li>
<li><strong>Stairs and ramps</strong> — glass near stairways, landings and ramps, and near the bottom of a stairway, at the heights and distances the code sets out.</li>
</ul>
<p>Each of these has exceptions and measurement details. Read the section itself before deciding an opening doesn't need safety glass — and when unsure, use safety glass.</p>'''),
            ('How safety glass is tested', '''<p>Safety glazing must pass an impact test. Two standards are used:</p>
<ul>
<li><strong>CPSC 16 CFR 1201</strong> — the federal safety standard for architectural glazing. It has two categories: <strong>Category II</strong> covers shower and bathtub doors and enclosures, patio-type sliding doors, and doors and storm doors with any piece of glass over 9 square feet; <strong>Category I</strong> covers doors and storm doors where no single piece is over 9 square feet.</li>
<li><strong>ANSI Z97.1</strong> — the American National Standard for safety glazing materials.</li>
</ul>
<p>The IRC generally requires glazing in hazardous locations to pass <strong>CPSC 16 CFR 1201</strong> — and doors and enclosures, such as shower and tub enclosures, always fall under the federal standard. In the other hazardous locations the federal standard doesn't cover, such as glass beside a door or a large low window, the code generally allows glazing tested to <strong>ANSI Z97.1</strong> instead. The details are in R308.3 — check them in the edition your jurisdiction enforces.</p>
<p>Tempered and laminated glass are the usual ways to meet them. Your glass supplier or fabricator can tell you which standard and category their product is tested to.</p>'''),
            ('The permanent mark', '''<p>Each pane of safety glass in a hazardous location must carry a mark — often called the "bug" — that identifies who applied it, the type of glass and the safety-glazing standard it meets, and that can still be seen once the glass is installed. On tempered glass it must be permanent: etched, sandblasted, ceramic-fired, laser-etched, embossed, or a label that is destroyed if removed. The code has limited exceptions for other glazing, so check R308.1.</p>
<p>The inspector will look for it, and so should you: on a replacement job, the mark on the glass coming out tells you what was there before.</p>'''),
            ('A routine that avoids the expensive mistake', '''<ol>
<li><strong>At the measure</strong>, note where each opening is — in a door, beside a door, low and large, by a tub or shower, by stairs — and photograph it.</li>
<li><strong>On the quote</strong>, write the glass as safety glass: "1/4" clear tempered", not just "1/4" clear".</li>
<li><strong>On the purchase order</strong>, use the same description, so the fabricator makes what you quoted.</li>
<li><strong>Before it goes in</strong>, check the mark on every lite.</li>
</ol>'''),
        ],
        coglass_note='Coglass does not decide whether an opening is a hazardous location — that stays with you and your local code. What it does is keep the specification the same from the measure to the install:',
        coglass=[FIT_US_MEASURE, FIT_US_SPEC, FIT_US_ANSI, FIT_US_DOCS],
        sources=[
            ('ICC — 2021 International Residential Code, Chapter 3 (Section R308 Glazing)', 'https://codes.iccsafe.org/content/IRC2021P2/chapter-3-building-planning'),
            ('16 CFR 1201 — Safety standard for architectural glazing materials (Cornell LII)', 'https://www.law.cornell.edu/cfr/text/16/part-1201'),
        ],
        cta=('Keep the glass you quoted the glass you install', 'Measure on the phone, specify safety glass on the line and order exactly that.'),
    ),
]
