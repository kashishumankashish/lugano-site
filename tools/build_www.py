#!/usr/bin/env python3
"""Builds the lugano.in website into ../www (plain HTML, no build step on Vercel).

Edit the copy here, run `python3 tools/build_www.py`, commit tools/ and www/ together.
"""
import json, os, urllib.parse, datetime, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'www')
SITE = 'https://lugano.in'
TODAY = datetime.date.today().isoformat()

BIZ = {
    'name': 'Lugano Ethnic Wear',  # same name as the verified Google Maps listing
    'legal': 'Lugano Fashion',  # legal name, per Kashish 15 Dec 2026
    'street': 'IX/225-26-27, Main Road, Gandhi Nagar',  # as on the verified Google Business Profile
    'hours': 'Tue to Sun, 10 AM to 9 PM (closed Monday)',
    'city': 'Delhi',
    'pin': '110031',
    'region': 'Delhi',
    'phone_display': '+91 97161 45738',
    'phone': '+919716145738',
    'email': 'care@lugano.in',
    'app': 'https://app.lugano.in/app/',
}
# Opens Lugano's own verified Google Maps listing (Lugano Ethnic Wear, Gandhi Nagar).
MAP = ('https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote('Lugano Ethnic Wear, Gandhi Nagar, Delhi')
       + '&query_place_id=ChIJbzS7Jwr9DDkRl_JUBW-ZMdw')


def wa(text):
    return 'https://wa.me/919716145738?text=' + urllib.parse.quote(text)


WA_CAT = wa("Hello Lugano, I have a shop and would like your catalogue and price list.\nShop name:\nCity:\nLooking for:")

NAV = [
    ('blazer-suit-tuxedo-manufacturer', 'Blazers & Suits'),
    ('sherwani-indo-western-manufacturer', 'Sherwani & Indo-western'),
    ('kurta-pajama-jodhpuri-manufacturer', 'Kurta & Jodhpuri'),
    ('kids-suits-manufacturer', 'Kids'),
    ('ordering-app', 'Ordering app'),
    ('wholesale', 'Wholesale'),
    ('contact', 'Contact'),
]

ADDRESS_LD = {
    '@type': 'PostalAddress',
    'streetAddress': BIZ['street'],
    'addressLocality': BIZ['city'],
    'addressRegion': BIZ['region'],
    'postalCode': BIZ['pin'],
    'addressCountry': 'IN',
}

BUSINESS_LD = {
    '@context': 'https://schema.org',
    '@type': ['Organization', 'WholesaleStore'],
    '@id': SITE + '/#business',
    'name': BIZ['name'],
    'legalName': BIZ['legal'],
    'alternateName': ['Lugano'],
    'url': SITE + '/',
    'logo': SITE + '/logo.png',
    'image': SITE + '/og.jpg',
    'description': "Manufacturer and wholesaler of men's ethnic, formal and occasion wear in Gandhi Nagar, Delhi: "
                   "sherwanis, Indo-western sets, kurta pajamas, Jodhpuri and bandhgala suits, blazers, suits, "
                   "tuxedos and kids' suits for retail shops across India.",
    'foundingDate': '2019',
    'telephone': BIZ['phone'],
    'email': BIZ['email'],
    'address': ADDRESS_LD,
    'hasMap': MAP,
    'geo': {'@type': 'GeoCoordinates', 'latitude': 28.66226, 'longitude': 77.26175},
    'openingHoursSpecification': [{
        '@type': 'OpeningHoursSpecification',
        'dayOfWeek': ['Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
        'opens': '10:00', 'closes': '21:00',
    }],
    'areaServed': {'@type': 'Country', 'name': 'India'},
    'knowsAbout': ['Blazer', 'Two piece suit', 'Three piece suit', 'Tuxedo', 'Indo-western shrug set',
                   'Sherwani', 'Kurta pajama', 'Modi jacket', 'Nehru jacket', 'Jodhpuri suit', 'Bandhgala',
                   'Boys five piece suit', 'Kids blazer'],
    'contactPoint': [{
        '@type': 'ContactPoint', 'contactType': 'sales', 'telephone': BIZ['phone'],
        'email': BIZ['email'], 'areaServed': 'IN', 'availableLanguage': ['en', 'hi'],
    }],
    'makesOffer': [
        {'@type': 'Offer', 'businessFunction': 'http://purl.org/goodrelations/v1#Sell',
         'itemOffered': {'@type': 'ProductGroup', 'name': n}}
        for n in ["Men's blazers, two-piece and three-piece suits and tuxedos (wholesale)",
                  "Men's Indo-western shrug sets and sherwanis (wholesale)",
                  "Men's kurta pajama, modi jackets, Jodhpuri and bandhgala (wholesale)",
                  "Boys' five-piece suits and kids' blazers (wholesale)"]
    ],
}

# Tells Google which name to show for the site, so it reads "Lugano Ethnic Wear" and not the Swiss city.
WEBSITE_LD = {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    '@id': SITE + '/#website',
    'name': 'Lugano Ethnic Wear',
    'alternateName': ['Lugano', 'Lugano Delhi', 'lugano.in'],
    'url': SITE + '/',
    'inLanguage': 'en-IN',
    'publisher': {'@id': SITE + '/#business'},
}

# Vercel Web Analytics: page views, plus WhatsApp, call and app clicks as enquiry events.
# Shows data once Web Analytics is turned on for the lugano-website project in Vercel.
ANALYTICS = '''<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)};
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href'),n=h.indexOf('wa.me')>-1?'WhatsApp click':h.indexOf('tel:')==0?'Call click':h.indexOf('app.lugano.in')>-1?'App click':h.indexOf('mailto:')==0?'Email click':'';if(n)window.va('event',{name:n,data:{page:location.pathname}})});</script>
<script defer src="/_vercel/insights/script.js"></script>'''


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;'))


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'


def breadcrumbs(slug, name, parent=None):
    trail = [('', 'Lugano')] + ([parent] if parent else []) + [(slug, name)]
    return {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': n, 'item': SITE + '/' + s}
            for i, (s, n) in enumerate(trail, 1)]}


def faq_ld(faqs):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}



# Version the stylesheet by its contents, so a changed style.css is never served from an old cache.
import hashlib
with open(os.path.join(OUT, 'style.css'), 'rb') as _f:
    VERSION = hashlib.sha256(_f.read()).hexdigest()[:10]
# ---------------- Ranges, photos and shared pieces ----------------
# Each range is one "chip" on the shade card: its colour, its size run, its page.
RANGES = [
    {'slug': 'blazer-suit-tuxedo-manufacturer', 'key': 'blazer', 'tone': 'black',
     'name': 'Blazers, suits &amp; tuxedos', 'short': 'Blazers &amp; suits',
     'blurb': 'Formal and casual blazers, two-piece and three-piece suits, tuxedos for receptions and parties.'},
    {'slug': 'sherwani-indo-western-manufacturer', 'key': 'sherwani', 'tone': 'maroon',
     'name': 'Sherwani &amp; Indo-western', 'short': 'Sherwani &amp; Indo-western',
     'blurb': 'Three-piece Indo-western shrug sets, wedding sherwanis, Nehru and modi jackets (koti), safa, stole and mala.'},
    {'slug': 'kurta-pajama-jodhpuri-manufacturer', 'key': 'kurta', 'tone': 'green',
     'name': 'Kurta pajama, Jodhpuri &amp; bandhgala', 'short': 'Kurta &amp; Jodhpuri',
     'blurb': 'Embroidered and schiffli kurta pajamas, kurta-koti sets, modi jackets, Jodhpuri and bandhgala suits.'},
    {'slug': 'kids-suits-manufacturer', 'key': 'kids', 'tone': 'mustard',
     'name': "Kids' suits", 'short': "Kids' suits",
     'blurb': "Boys' 5-piece party suits and kids' blazers, in kids' size runs, to match the men's range."},
]
RANGE_BY_SLUG = {r['slug']: r for r in RANGES}
MEN_SIZES = [34, 36, 38, 40, 42, 44, 46, 48]

# Product photos: drop a JPG into www/img/ named after the key (sherwani.jpg, kurta.jpg, blazer.jpg,
# kids.jpg, or an item key such as sherwani-1.jpg) and the chip shows the photo instead of plain cloth.
IMG_DIR = os.path.join(OUT, 'img')


# Model photos Kashish supplied (15 Dec 2026), per range: (file in www/img without .jpg, short caption, alt text).
# The first one also fills the range's chip.
LOOKS = {
    'blazer': [
        ('blazer-tuxedo', 'Three-piece tuxedo with beaded lapels',
         'Model in a black three-piece tuxedo with beaded shawl lapels, matching waistcoat and black bow tie'),
        ('blazer-suit', 'Textured two-piece suit',
         'Model in a light grey textured two-piece suit with notch lapels over a white textured shirt'),
    ],
    'sherwani': [
        ('sherwani-indo-western', 'Indo-western sherwani with belt',
         'Model in an off-white Indo-western sherwani with thread and mirror work, small red accents and a matching belt'),
    ],
    'kids': [
        ('kids-jodhpuri', "Boys' embroidered Jodhpuri suit",
         'Boy in a black Jodhpuri jacket with tone-on-tone embroidery, a gold brooch chain on the pocket and fancy buttons, over a black kurta'),
    ],
    'kurta': [
        ('kurta-jodhpuri', 'Jodhpuri bandhgala with embroidered crest',
         'Model in a cream Jodhpuri bandhgala with a gold embroidered crest on the chest and an embroidered collar'),
        ('kurta-nehru-jacket', 'Embroidered Nehru jacket with kurta',
         'Model in a cream Nehru jacket with gold-tone floral embroidery worn over a cream kurta'),
    ],
}
IMG_SIZE = 'width="1086" height="1448"'


def photo(key, alt):
    if key in LOOKS:
        f, _, a = LOOKS[key][0]
        return f'<img src="/img/{f}.jpg" alt="{esc(a)}" {IMG_SIZE} loading="lazy" decoding="async">'
    if os.path.exists(os.path.join(IMG_DIR, key + '.jpg')):
        return f'<img src="/img/{key}.jpg" alt="{esc(alt)}" loading="lazy" decoding="async">'
    return ''


def looks_html(key):
    items = LOOKS.get(key)
    if not items:
        return ''
    figs = ''.join(
        f'<figure class="look"><img src="/img/{f}.jpg" alt="{esc(a)}" {IMG_SIZE} loading="lazy" decoding="async">'
        f'<figcaption>{esc(c)}</figcaption></figure>' for f, c, a in items)
    return f'<section class="wrap sec"><h2>From this range</h2><div class="looks">{figs}</div></section>'


ICON = {
    'wa': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 19.5l1.2-3.6A8 8 0 1 1 8.4 18.6z"/><path d="M9 9.2c.2 2.5 3 5.3 5.6 5.6l1.2-1.3-1.9-1-1 .8c-1-.4-2-1.4-2.4-2.4l.8-1-1-1.9z"/></svg>',
    'call': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h3.5l1.7 4.3-2.2 1.4a11 11 0 0 0 6.3 6.3l1.4-2.2L20 15.5V19a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg>',
    'arrow': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>',
    'app': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 17.5h2"/></svg>',
}


def sizes_html(r):
    if r['key'] == 'kids':
        return '<span class="sizes kids">Kids\' size runs</span>'
    return '<span class="sizes">' + ''.join(f'<span>{s}</span>' for s in MEN_SIZES) + '</span>'


def chip(r, tag='a', label=None, extra=''):
    """One range as a swatch chip: cloth (or photo), name, size run."""
    img = photo(r['key'], r['name'].replace('&amp;', '&'))
    href = f' href="/{r["slug"]}"' if tag == 'a' else ''
    return (f'<{tag} class="chip t-{r["tone"]}{" has-photo" if img else ""}{extra}"{href}>{img}'
            f'<span class="chip-name">{label or r["name"]}</span>{sizes_html(r)}</{tag}>')


def chips(active=None):
    return '<div class="chips">' + ''.join(chip(r) for r in RANGES if r['slug'] != active) + '</div>'


def spec(rows, cls=''):
    """Ruled spec lines, like the quality block printed on a mill's shade card."""
    items = ''.join(f'<div class="spec-row"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return f'<dl class="spec {cls}">{items}</dl>'


def actions(primary=None, secondary='call'):
    p = primary or (WA_CAT, 'Get the catalogue on WhatsApp')
    out = f'<a class="btn wa" href="{p[0]}" rel="nofollow">{ICON["wa"]}{p[1]}</a>'
    if secondary == 'call':
        out += f'<a class="btn line" href="tel:{BIZ["phone"]}">{ICON["call"]}Call {BIZ["phone_display"]}</a>'
    elif secondary:
        out += f'<a class="btn line" href="{secondary[0]}"{secondary[2] if len(secondary) > 2 else ""}>{ICON[secondary[3] if len(secondary) > 3 else "arrow"]}{secondary[1]}</a>'
    return f'<div class="actions">{out}</div>'


def faq_html(faqs, heading='Questions retailers ask'):
    items = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="wrap sec faq"><h2>{heading}</h2><div class="faq-list">{items}</div></section>'


def cta_band(title="Get the full catalogue", text="Send us your shop name and city on WhatsApp. We'll reply with the catalogue, prices and how to see live stock on the Lugano app."):
    return f'''<section class="close"><div class="wrap close-in">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="actions">
<a class="btn wa" href="{WA_CAT}" rel="nofollow">{ICON["wa"]}WhatsApp for catalogue</a>
<a class="btn line light" href="tel:{BIZ['phone']}">{ICON["call"]}Call {BIZ['phone_display']}</a></div>
</div></section>'''


NAV_LABELS = [  # ordered by what retailers buy most (Lugano Orders sales mix, Dec 2026)
    ('blazer-suit-tuxedo-manufacturer', 'Blazers &amp; suits'),
    ('sherwani-indo-western-manufacturer', 'Sherwani'),
    ('kurta-pajama-jodhpuri-manufacturer', 'Kurta &amp; Jodhpuri'),
    ('kids-suits-manufacturer', 'Kids'),
    ('ordering-app', 'Ordering app'),
    ('wholesale', 'Wholesale'),
    ('contact', 'Contact'),
]


def page(slug, title, desc, body, crumb=None, extra_ld=(), active=None, parent=None, tone=None):
    url = SITE + '/' + slug if slug else SITE + '/'
    cur = active or slug
    nav = ''.join(
        f'<a href="/{s}"{" aria-current=\"page\"" if s == cur else ""}>'
        + (f'<i class="dot t-{RANGE_BY_SLUG[s]["tone"]}" aria-hidden="true"></i>' if s in RANGE_BY_SLUG else '')
        + f'{n}</a>' for s, n in NAV_LABELS)
    tone = tone or (RANGE_BY_SLUG[slug]["tone"] if slug in RANGE_BY_SLUG else None)
    body_cls = f' class="p-{tone}"' if tone else ''
    lds = [ld(BUSINESS_LD), ld(WEBSITE_LD)] if not slug else []
    if crumb:
        lds.append(ld(breadcrumbs(slug, crumb, parent)))
    lds += [ld(x) for x in extra_ld]
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lugano">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="IN-DL">
<meta name="geo.placename" content="Gandhi Nagar, Delhi">
<meta name="theme-color" content="#120f18">
<link rel="icon" href="/logo.png">
<link rel="apple-touch-icon" href="/logo.png">
<link rel="preload" href="/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={VERSION}">
{chr(10).join(lds)}
{ANALYTICS}
</head>
<body{body_cls}>
<a class="skip" href="#main">Skip to content</a>
<header class="plate"><div class="wrap plate-in">
<a class="brand" href="/" aria-label="Lugano home"><img src="/wordmark.png" alt="Lugano" width="122" height="22"></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<a class="plate-wa" href="{WA_CAT}" rel="nofollow">{ICON["wa"]}<span>WhatsApp</span></a>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap foot-in">
<div class="foot-brand"><img src="/wordmark.png" alt="Lugano" width="122" height="22" class="foot-logo">
<p>Manufacturer and wholesaler of men's ethnic, formal and occasion wear, supplying retail shops across India since 2019.</p></div>
<div><h3>Visit or write to us</h3>
<address><b>{BIZ['name']}</b><br>{BIZ['street']},<br>{BIZ['city']} {BIZ['pin']}, India<br>{BIZ['hours']}<br>
<a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a> (call / WhatsApp)<br>
<a href="mailto:{BIZ['email']}">{BIZ['email']}</a><br><a href="{MAP}" rel="noopener">Open in Google Maps</a></address></div>
<div><h3>Wholesale ranges</h3><ul>
{''.join(f'<li><a href="/{r["slug"]}"><i class="dot t-{r["tone"]}" aria-hidden="true"></i>{r["name"]}</a></li>' for r in RANGES)}
<li><a href="/ordering-app">Lugano ordering app</a></li>
<li><a href="/wholesale">Become a retail partner</a></li></ul></div>
</div><p class="wrap fine">© {datetime.date.today().year} {BIZ['legal']} · <a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></p></footer>
<nav class="dock" aria-label="Quick contact"><a class="d-wa" href="{WA_CAT}" rel="nofollow">{ICON["wa"]}WhatsApp</a><a href="tel:{BIZ['phone']}">{ICON["call"]}Call</a><a href="{BIZ['app']}">{ICON["app"]}Open app</a></nav>
<script>(function(){{var a=document.querySelector('main .actions'),d=document.querySelector('.dock');if(!a||!d||!('IntersectionObserver'in window))return;new IntersectionObserver(function(e){{d.classList.toggle('away',e[0].isIntersecting)}}).observe(a)}})();</script>
</body>
</html>
'''


def category(slug, title, desc, crumb, h1, intro, ranges, why, occasions, faqs, related):
    r = RANGE_BY_SLUG[slug]
    shots = [(n, t, photo(r['key'] + '-' + str(i), n)) for i, (n, t) in enumerate(ranges, 1)]
    if all(img for _, _, img in shots):
        made = '<ul class="items">' + ''.join(
            f'<li class="item"><div class="chip mini t-{r["tone"]} has-photo">{img}</div><h3>{esc(n)}</h3><p>{esc(t)}</p></li>'
            for n, t, img in shots) + '</ul>'
    else:
        made = spec([(esc(n), esc(t)) for n, t, _ in shots])
    sizes = "Kids' size runs, sold as sets per colour; prices can differ by size." if r['key'] == 'kids' \
        else 'Sizes 34 to 48, sold as sets: each colour comes in a run of sizes. Single extra sizes are available where stock allows.'
    rows = [('Who makes it', 'Lugano, in Gandhi Nagar, Delhi. You buy from the manufacturer, not through traders.'),
            ('Sizes &amp; sets', sizes)]
    rows += [(esc(a.rstrip('.')), esc(b)) for a, b in why if not a.startswith('Sold in sets')]
    rows += [('Occasions', esc(occasions))]
    body = f'''<section class="range-head t-{r["tone"]}"><div class="wrap range-in">
<p class="crumb"><a href="/">Lugano</a> / {crumb}</p>
<h1>{h1}</h1><p class="lead">{intro}</p>
{actions(secondary=(BIZ['app'], 'See live stock on the app', '', 'app'))}
{sizes_html(r)}
<div class="fan" aria-hidden="true"><span class="chip t-{r["tone"]}"></span><span class="chip t-{r["tone"]}"></span><span class="chip t-{r["tone"]}{" has-photo" if photo(r["key"], "") else ""}">{photo(r["key"], "")}<span class="chip-name">{r["name"]}</span></span></div>
</div></section>
{looks_html(r["key"])}
<section class="wrap sec"><h2>What we make in this range</h2>{made}{sub_links(slug)}</section>
<section class="wrap sec"><h2>What a shop needs to know</h2>{spec(rows)}</section>
{faq_html(faqs)}
<section class="wrap sec"><h2>Also from Lugano</h2>{chips(active=slug)}</section>
{cta_band()}'''
    return page(slug, title, desc, body, crumb=crumb, extra_ld=[faq_ld(faqs)])

COMMON_WHY = [
    ('Sold in sets.', 'Each colour comes as a run of sizes, so your rack has the full size range; single extra sizes are available where stock allows.'),
    ('Live stock.', 'The Lugano app shows what is actually in our godown, taken from our billing system, so there are no calls to check and no promises we can\'t keep.'),
    ('Fresh designs.', 'New designs are added through the season and marked New in the app, with our top sellers marked Top Selling.'),
    ('Dispatch across India.', 'We supply retailers in 22 states and track every order from booking to dispatch.'),
]

# ---------------- Sub-range pages ----------------
# One page per style that shops search for by name. Each belongs to one or more range pages
# (the first is its breadcrumb parent). Facts only: the styles match categories in the Lugano app.
SUBRANGES = [
    {'slug': 'tuxedo-manufacturer', 'parents': ['blazer-suit-tuxedo-manufacturer'], 'name': 'Tuxedos',
     'title': 'Tuxedo Manufacturer in Delhi for Retailers | Lugano',
     'desc': 'Wholesale three-piece tuxedos from Lugano, Gandhi Nagar, Delhi, for menswear shops across India. Sizes 34–48 in sets per colour. Catalogue on WhatsApp.',
     'h1': 'Three-piece tuxedo manufacturer for retailers',
     'intro': 'Lugano makes three-piece tuxedos in Delhi, with a jacket, trousers and a matching waistcoat, and sells them wholesale to menswear shops across India.',
     'looks': ['blazer-tuxedo'],
     'rows': [('The three pieces', 'Jacket, trousers and a matching waistcoat.'),
              ('Next to it on the rack', 'Formal and casual blazers and two- and three-piece suits come from the same range, so one order covers your formal wall.')],
     'occasions': 'Receptions and engagements, cocktail and party nights, evening events and college farewells.',
     'faqs': [('Do you make tuxedos yourselves?', 'Yes. Lugano designs and produces its tuxedos and sells them wholesale from Gandhi Nagar, Delhi.'),
              ('How are tuxedos sold?', 'In sets: one colour in a run of sizes from 34 to 48. Single extra sizes are available where stock allows.'),
              ('Can I order tuxedos with blazers and suits in one order?', 'Yes. One order can mix tuxedos with blazers, suits, sherwanis and kids\' suits.')]},
    {'slug': 'jodhpuri-bandhgala-suit-manufacturer', 'parents': ['kurta-pajama-jodhpuri-manufacturer', 'kids-suits-manufacturer'],
     'name': 'Jodhpuri &amp; bandhgala suits',
     'title': 'Jodhpuri & Bandhgala Suit Manufacturer, Delhi | Lugano',
     'desc': "Wholesale two-piece Jodhpuri and bandhgala suits from Lugano, Gandhi Nagar, Delhi, in sets of sizes 34–48, plus boys' Jodhpuri suits. Catalogue on WhatsApp.",
     'h1': 'Jodhpuri &amp; bandhgala suit manufacturer',
     'intro': 'Lugano makes two-piece Jodhpuri and bandhgala suits in Delhi, a closed band-collar jacket with matching trousers, and supplies them wholesale to shops across India.',
     'looks': ['kurta-jodhpuri', 'kids-jodhpuri'],
     'rows': [('The two pieces', 'A band-collar jacket with matching trousers.'),
              ('For boys', "Boys' Jodhpuri suits are part of our kids' range, in kids' size runs, so a shop can dress father and son."),],
     'occasions': 'Weddings and receptions, wedding guests, engagements, Eid, Diwali and family functions.',
     'faqs': [('Is a bandhgala the same as a Jodhpuri suit?', 'Both names are used for a suit with a closed, band-collar jacket. We list them together as one range.'),
              ('Which sizes do you make?', "Men's Jodhpuri suits come in sizes 34 to 48, sold as sets per colour. Boys' Jodhpuri suits come in kids' size runs."),
              ('Do you supply outside Delhi?', 'Yes. We supply retailers in 22 states and dispatch across India.')]},
    {'slug': 'nehru-jacket-koti-manufacturer', 'parents': ['kurta-pajama-jodhpuri-manufacturer', 'sherwani-indo-western-manufacturer'],
     'name': 'Nehru &amp; modi jackets (koti)',
     'title': 'Nehru Jacket & Modi Koti Manufacturer, Delhi | Lugano',
     'desc': 'Wholesale Nehru jackets and modi jackets (koti), classic and casual, from Lugano, Gandhi Nagar, Delhi. Sell them alone or with kurtas. Catalogue on WhatsApp.',
     'h1': 'Nehru jacket &amp; koti manufacturer',
     'intro': 'Lugano makes classic and casual kotis, sold as Nehru or modi jackets, in Delhi and supplies them wholesale to shops across India. They sell on their own or over a kurta.',
     'looks': ['kurta-nehru-jacket'],
     'rows': [('Styles', 'Classic and casual kotis, including embroidered designs.'),
              ('With kurtas', 'Our kurta-koti sets come with a matching koti, and kotis are also sold on their own to pair with any kurta on your rack.')],
     'occasions': 'Eid, Diwali and the festive season, haldi and mehendi, puja and family functions, wedding guests.',
     'faqs': [('Are Nehru jackets and modi jackets the same?', 'Both names are used for a sleeveless, band-collar jacket, also called a koti. We list them together as one range.'),
              ('Can I buy kotis without the kurta?', 'Yes. Kotis are sold on their own, and also as part of our kurta-koti sets.'),
              ('How are kotis sold?', 'In sets: one colour in a run of sizes from 34 to 48. Single extra sizes are available where stock allows.')]},
    {'slug': 'indo-western-shrug-set-manufacturer', 'parents': ['sherwani-indo-western-manufacturer'], 'name': 'Indo-western &amp; shrug sets',
     'title': 'Indo-Western & Shrug Set Manufacturer, Delhi | Lugano',
     'desc': 'Wholesale three-piece Indo-western and shrug sets from Lugano, Gandhi Nagar, Delhi, for sangeet, engagement and reception. Sizes 34–48 in sets.',
     'h1': 'Indo-western &amp; shrug set manufacturer',
     'intro': 'Lugano makes three-piece Indo-western and shrug sets in Delhi for sangeet, engagement and reception, and sells them wholesale to wedding and menswear shops across India.',
     'looks': ['sherwani-indo-western'],
     'rows': [('Styles', 'Three-piece shrug sets and Indo-western sherwanis, with thread and mirror work in some designs.'),
              ('Next to it on the rack', 'Wedding sherwanis, kotis, safa, stole and mala come from the same range, so one order covers the groom and the family.')],
     'occasions': 'Sangeet, engagement and reception, wedding guests and the groom\'s family.',
     'faqs': [('Do you make Indo-western sets yourselves?', 'Yes. Lugano designs and produces its Indo-western and shrug sets and sells them wholesale from Gandhi Nagar, Delhi.'),
              ('How are they sold?', 'In sets: one colour in a run of sizes from 34 to 48. Single extra sizes are available where stock allows.'),
              ('Can I see the designs before ordering?', 'Yes. WhatsApp +91 97161 45738 for the catalogue, or see every design with live stock on the Lugano ordering app once your shop is approved.')]},
]
SUB_BY_SLUG = {x['slug']: x for x in SUBRANGES}
LOOK_BY_FILE = {f: (f, c, a) for items in LOOKS.values() for f, c, a in items}


def sub_links(parent):
    subs = [x for x in SUBRANGES if parent in x['parents']]
    if not subs:
        return ''
    return '<ul class="sub-links">' + ''.join(
        f'<li><a href="/{x["slug"]}">{x["name"]}{ICON["arrow"]}</a></li>' for x in subs) + '</ul>'


def subrange(x):
    r = RANGE_BY_SLUG[x['parents'][0]]
    parent_name = r['name'].replace('&amp;', '&')
    crumb = x['name'].replace('&amp;', '&')
    f0, _, a0 = LOOK_BY_FILE[x['looks'][0]]
    img0 = f'<img src="/img/{f0}.jpg" alt="" {IMG_SIZE} loading="lazy" decoding="async">'
    figs = ''.join(
        f'<figure class="look"><img src="/img/{f}.jpg" alt="{esc(a)}" {IMG_SIZE} loading="lazy" decoding="async">'
        f'<figcaption>{esc(c)}</figcaption></figure>' for f, c, a in (LOOK_BY_FILE[k] for k in x['looks']))
    rows = [('Who makes it', 'Lugano, in Gandhi Nagar, Delhi. You buy from the manufacturer, not through traders.'),
            ('Sizes &amp; sets', 'Sizes 34 to 48, sold as sets: each colour comes in a run of sizes. Single extra sizes are available where stock allows.')]
    rows += [(esc(a), esc(b)) for a, b in x['rows']]
    rows += [(esc(a.rstrip('.')), esc(b)) for a, b in COMMON_WHY if not a.startswith('Sold in sets')]
    rows += [('Occasions', esc(x['occasions']))]
    others = [y for y in SUBRANGES if y is not x and set(y['parents']) & set(x['parents'])]
    more = ''.join(f'<li><a href="/{p}">All {RANGE_BY_SLUG[p]["name"]}{ICON["arrow"]}</a></li>' for p in x['parents'])
    more += ''.join(f'<li><a href="/{y["slug"]}">{y["name"]}{ICON["arrow"]}</a></li>' for y in others)
    body = f'''<section class="range-head t-{r["tone"]}"><div class="wrap range-in">
<p class="crumb"><a href="/">Lugano</a> / <a href="/{r["slug"]}">{r["name"]}</a> / {x["name"]}</p>
<h1>{x["h1"]}</h1><p class="lead">{x["intro"]}</p>
{actions(secondary=(BIZ['app'], 'See live stock on the app', '', 'app'))}
{sizes_html(r)}
<div class="fan" aria-hidden="true"><span class="chip t-{r["tone"]}"></span><span class="chip t-{r["tone"]}"></span><span class="chip t-{r["tone"]} has-photo">{img0}<span class="chip-name">{x["name"]}</span></span></div>
</div></section>
<section class="wrap sec"><h2>From this range</h2><div class="looks">{figs}</div></section>
<section class="wrap sec"><h2>What a shop needs to know</h2>{spec(rows)}</section>
{faq_html(x['faqs'])}
<section class="wrap sec"><h2>More in this range</h2><ul class="sub-links">{more}</ul></section>
<section class="wrap sec"><h2>Also from Lugano</h2>{chips()}</section>
{cta_band()}'''
    return page(x['slug'], x['title'], x['desc'], body, crumb=crumb, extra_ld=[faq_ld(x['faqs'])],
                active=r['slug'], parent=(r['slug'], parent_name), tone=r['tone'])


PAGES = {}

# ---------------- Home ----------------
HOME_FAQ = [
    ('Is Lugano a manufacturer or a trader?',
     "Lugano is a manufacturer and wholesaler. We design and produce our own ranges of men's and kids' ethnic, formal and occasion wear, and sell them wholesale to retail shops from Gandhi Nagar, Delhi."),
    ('Do you sell to retailers outside Delhi?',
     'Yes. Since 2019 we have supplied over 1,500 retail partners in 22 states and more than 500 cities and towns, and we dispatch orders across India.'),
    ('How can I see your designs and stock?',
     'Message us on WhatsApp at +91 97161 45738 for the catalogue. Approved retailers also get the Lugano ordering app, which shows every design with photos and live stock in sets and sizes.'),
    ('Is there a minimum order?',
     'No. There is no minimum order.'),
    ('Which sizes do you make?',
     "Men's garments are made in sizes 34 to 48, sold as sets of sizes per colour. Kids' suits come in kids' size runs."),
    ('Is the stock in the app real?',
     'Yes. The Lugano app shows what is in our godown, taken from our billing system, so there are no calls to check.'),
    ('Do you add new designs?',
     'Yes. New designs are added through the season and marked New in the app, with top sellers marked Top Selling.'),
    ('Can I track my order?',
     'Yes. Every order is tracked from booking to dispatch, and the app shows each step.'),
]

SET_DEMO = ('<figure class="set-demo"><div class="set-tags">'
            + ''.join(f'<span class="tag t-maroon"><b>{s}</b></span>' for s in MEN_SIZES)
            + '</div><div class="set-brace" aria-hidden="true"></div>'
            '<figcaption><b>One colour, a run of sizes: that is a set.</b> '
            'Illustration. Single extra sizes are available where stock allows.</figcaption></figure>')

STOCK_DEMO = '''<figure class="stock-demo" aria-label="Illustration of a design's stock in the app">
<div class="sd-head"><span class="chip swatch t-maroon"></span><div><b>Design photo, name and colour</b><span>Stock from our billing system</span></div></div>
<div class="sd-sizes">''' + ''.join(
    f'<span class="{"out" if s in (46, 48) else ""}"><b>{s}</b><i>{"–" if s in (46, 48) else "in stock"}</i></span>'
    for s in MEN_SIZES) + '''</div>
<div class="sd-foot"><span class="qty"><i>−</i><b>1 set</b><i>+</i></span><span class="add">Add to order</span></div>
<figcaption>Illustration of how a design shows in the app.</figcaption></figure>'''

PAGES[''] = page(
    '', "Men's Ethnic & Formal Wear Manufacturer in Delhi | Lugano",
    "Manufacturer and wholesaler in Gandhi Nagar, Delhi: sherwanis, Indo-western, kurta pajama, Jodhpuri, blazers, suits and kids' suits for retailers. Catalogue on WhatsApp.",
    f'''<section class="hero"><div class="wrap hero-in">
<div class="hero-copy">
<h1>Men's ethnic, formal &amp; occasion wear manufacturer for retailers</h1>
<p class="lead">Made by us in Gandhi Nagar, Delhi, sold wholesale to shops across India. Every design comes as a set: one colour in sizes 34 to 48. Ask for the catalogue on WhatsApp.</p>
{actions()}
<p class="facts"><span>Since 2019</span><span>1,500+ retail partners</span><span>22 states</span><span>1,200+ designs in stock</span></p>
</div>
<div class="hero-chips">{chips()}</div>
</div></section>

<section class="wrap sec split">
<div><h2>Every design comes in sets</h2>
<p>We make sherwanis, Indo-western sets, kurta pajamas, Jodhpuri and bandhgala suits, blazers, suits, tuxedos and kids' suits. A set is one colour in a run of sizes, so your rack has the full size range for each colour you pick. See the sets and sizes we have for any design in the Lugano app.</p></div>
{SET_DEMO}
</section>

<section class="app-band"><div class="wrap split">
<div><h2>Order from live stock on the Lugano app</h2>
<p>No more calling to ask what is available. Browse every design with photos, see stock in sets and sizes, place your order from your phone and follow it until it is dispatched.</p>
<ul class="ticks"><li>Live stock from our billing system</li><li>Order in sets or single sizes, any time</li><li>Track: Ordered, Packed, Dispatched</li><li>Find a design from a photo</li><li>Order again in one tap</li></ul>
<a class="btn light-solid" href="/ordering-app">How the app helps your shop {ICON["arrow"]}</a></div>
{STOCK_DEMO}
</div></section>

<section class="wrap sec"><h2>Start buying in three steps</h2><ol class="steps">
<li><b>Ask for the catalogue.</b> WhatsApp us your shop name, city and what you are looking for.</li>
<li><b>Get app access.</b> We approve your shop on the Lugano app so you see every design with live stock.</li>
<li><b>Order and receive.</b> Book sets from your phone or through our salesman; we confirm, pack and dispatch.</li></ol></section>

<section class="wrap sec split">
<div><h2>Occasion wear for every function</h2>
<ul class="occasions">
<li class="o-red">Wedding &amp; baraat</li><li class="o-mehendi">Sangeet &amp; mehendi</li><li class="o-wine">Engagement &amp; reception</li>
<li class="o-teal">Eid</li><li class="o-marigold">Diwali &amp; festive</li><li class="o-charcoal">Parties &amp; office</li></ul>
<p>Wedding and baraat, sangeet and mehendi, engagement and reception, Eid, Diwali and festive season, parties and formal office wear: our ranges cover the occasions your customers shop for, from the groom's sherwani to the guest's blazer and the boy's party suit.</p></div>
<div><h2>Where we supply</h2>
<ul class="places"><li>Lucknow</li><li>Varanasi</li><li>Jaipur</li><li>Ranchi</li><li>Jamshedpur</li><li>Gurugram</li></ul>
<p>Shops in Lucknow, Varanasi, Jaipur, Ranchi, Jamshedpur, Gurugram and towns across Uttar Pradesh, Bihar, Jharkhand, Rajasthan and Haryana order from Lugano, along with retailers in 22 states in all.</p></div></section>
<section class="wrap sec"><h2>Questions retailers ask</h2>{spec([(esc(q), esc(a)) for q, a in HOME_FAQ])}</section>
{cta_band()}''', extra_ld=[faq_ld(HOME_FAQ)])

# ---------------- Categories ----------------
PAGES['sherwani-indo-western-manufacturer'] = category(
    'sherwani-indo-western-manufacturer',
    'Sherwani & Indo-Western Manufacturer in Delhi | Lugano',
    'Wholesale sherwanis, Indo-western and shrug sets, Nehru jackets and safa from Lugano, Gandhi Nagar, Delhi, in size sets for retailers. Catalogue on WhatsApp.',
    'Sherwani & Indo-western',
    'Sherwani &amp; Indo-western manufacturer for retailers',
    "Lugano makes wedding sherwanis and Indo-western sets in Delhi and supplies them wholesale to menswear and wedding shops across India, in sets of sizes 34 to 48.",
    [('Wedding sherwanis', 'Embroidered sherwanis for the groom and the baraat, with matching bottoms.'),
     ('Indo-western & shrug sets', 'Three-piece Indo-western and shrug sets for sangeet, engagement and reception.'),
     ('Nehru &amp; modi jackets (koti)', 'Classic and embroidered kotis, also sold as modi jackets, to sell on their own or with kurtas.'),
     ('Safa, stole & mala', 'Groom accessories to complete the look and lift the bill value.')],
    COMMON_WHY,
    'Weddings and baraat, sangeet, engagement, reception, Eid and Diwali.',
    [('Do you manufacture sherwanis yourselves?', 'Yes. Lugano designs and produces its sherwanis and Indo-western sets and sells them wholesale from Gandhi Nagar, Delhi.'),
     ('How are sherwanis sold?', 'In sets: one colour in a run of sizes from 34 to 48. Single extra sizes are available where stock allows.'),
     ('Can I see the designs before ordering?', 'Yes. WhatsApp +91 97161 45738 for the catalogue, or see every design with live stock on the Lugano ordering app once your shop is approved.')],
    [('kurta-pajama-jodhpuri-manufacturer', 'kurta pajama &amp; Jodhpuri'), ('blazer-suit-tuxedo-manufacturer', 'blazers &amp; suits'), ('kids-suits-manufacturer', "kids' suits")])

PAGES['kurta-pajama-jodhpuri-manufacturer'] = category(
    'kurta-pajama-jodhpuri-manufacturer',
    'Kurta Pajama & Jodhpuri Suit Manufacturer, Delhi | Lugano',
    "Wholesale men's kurta pajama, kurta-koti sets, Jodhpuri and bandhgala suits from Lugano, Gandhi Nagar, Delhi. Sizes 34–48 in sets. Catalogue on WhatsApp.",
    'Kurta pajama & Jodhpuri',
    'Kurta pajama, Jodhpuri &amp; bandhgala manufacturer',
    "From festive kurta pajamas to Jodhpuri and bandhgala suits, Lugano manufactures men's ethnic wear in Delhi and supplies it wholesale to shops across India.",
    [('Kurta pajama', 'Schiffli-embroidered and neck-design kurta sets for festivals and functions.'),
     ('Kurta-koti sets', 'Kurta pajama with a matching Nehru jacket, ready to sell as one set.'),
     ('Jodhpuri & bandhgala suits', 'Two-piece bandhgala and Jodhpuri suits for weddings and receptions.'),
     ('Nehru &amp; modi jackets', 'Classic kotis (modi jackets) that pair with any kurta on your rack.')],
    COMMON_WHY,
    'Eid, Diwali and the festive season, haldi and mehendi, puja and family functions, wedding guests and receptions.',
    [('Do you make Jodhpuri and bandhgala suits?', 'Yes. Two-piece bandhgala and Jodhpuri suits are a regular part of our range, made in sizes 34 to 48.'),
     ('Can I order kurta pajamas with a matching koti?', 'Yes. Our kurta-koti sets come together; kotis are also sold on their own.'),
     ('Do you supply outside Delhi?', 'Yes. We supply retailers in 22 states and dispatch across India.')],
    [('sherwani-indo-western-manufacturer', 'sherwani &amp; Indo-western'), ('blazer-suit-tuxedo-manufacturer', 'blazers &amp; suits'), ('kids-suits-manufacturer', "kids' suits")])

PAGES['blazer-suit-tuxedo-manufacturer'] = category(
    'blazer-suit-tuxedo-manufacturer',
    "Blazer, Suit & Tuxedo Manufacturer in Delhi | Lugano",
    "Wholesale men's blazers, two- and three-piece suits and tuxedos from Lugano, Gandhi Nagar, Delhi. Sizes 34–48 in sets for retailers. Catalogue on WhatsApp.",
    'Blazers, suits & tuxedos',
    "Men's blazer, suit &amp; tuxedo manufacturer",
    "Blazers and suits are our biggest range. Lugano manufactures formal and party blazers, two- and three-piece suits and tuxedos in Delhi for menswear shops across India.",
    [('Formal blazers', 'Single blazers in plain and textured fabrics for office, parties and functions.'),
     ('Casual blazers', 'Lighter, smarter blazers for parties and everyday occasions.'),
     ('Two-piece & three-piece suits', 'Formal suits with trousers, and with a waistcoat in the three-piece range.'),
     ('Tuxedos', 'Three-piece tuxedos for receptions, engagements and evening events.')],
    COMMON_WHY,
    'Receptions and engagements, wedding guests, cocktail and party nights, office and formal events, college farewells.',
    [('Do you make blazers and suits in bulk for retailers?', 'Yes. Blazers and suits are our largest range, sold wholesale in sets of sizes 34 to 48 per colour.'),
     ('Do you have tuxedos?', 'Yes, three-piece tuxedos are part of the suits range.'),
     ('How do I get the price list?', 'WhatsApp +91 97161 45738 with your shop name and city, and we will send the catalogue and prices.')],
    [('sherwani-indo-western-manufacturer', 'sherwani &amp; Indo-western'), ('kurta-pajama-jodhpuri-manufacturer', 'kurta pajama &amp; Jodhpuri'), ('kids-suits-manufacturer', "kids' suits")])

PAGES['kids-suits-manufacturer'] = category(
    'kids-suits-manufacturer',
    "Boys' 5-Piece Suit & Kids' Blazer Manufacturer, Delhi | Lugano",
    "Wholesale boys' 5-piece party suits and kids' blazers from Lugano, Gandhi Nagar, Delhi, in kids' size runs for retailers across India. Catalogue on WhatsApp.",
    "Kids' suits",
    "Kids' suits &amp; boys' party wear manufacturer",
    "Lugano makes boys' party suits and blazers in Delhi, so your shop can sell the whole family's occasion wear from one supplier.",
    [("Boys' 5-piece party suits", 'Complete five-piece boys\' suits for weddings, birthdays and functions.'),
     ("Kids' blazers", 'Smart blazers for boys, to match the men\'s formal range.'),
     ('Kids\' size runs', 'Sold in sets of kids\' sizes per colour, priced by size.'),
     ('Matching the men\'s range', 'Dress father and son from the same supplier for weddings and functions.')],
    COMMON_WHY,
    'Weddings, birthdays, school functions and annual days, festivals and family events.',
    [("Which kids' sizes do you make?", "Kids' suits come in kids' size runs, sold as sets per colour; prices can differ by size."),
     ("Can I order kids' and men's wear together?", "Yes. One order can mix kids' suits with men's sherwanis, suits and blazers.")],
    [('sherwani-indo-western-manufacturer', 'sherwani &amp; Indo-western'), ('kurta-pajama-jodhpuri-manufacturer', 'kurta pajama &amp; Jodhpuri'), ('blazer-suit-tuxedo-manufacturer', 'blazers &amp; suits')])

for _x in SUBRANGES:
    PAGES[_x['slug']] = subrange(_x)

APP_FAQ = [
    ('Who can use the Lugano app?', 'Retail shops that buy from Lugano, and our salesmen. Ask for access on WhatsApp or sign up in the app; our office approves your shop.'),
    ('Do I need to download it from the Play Store?', 'No. Open app.lugano.in/app in Chrome or Safari and add it to your home screen. It works on ordinary Android phones and iPhones, even on slow mobile data.'),
    ('Is the stock in the app real?', "Yes. Stock and bills come from Lugano's billing system through the day, and every order is checked against real stock."),
    ('How fast is an order confirmed?', 'Lugano usually confirms within 2 hours during working hours, and the app shows each step until dispatch.'),
]
APP_WA = wa('Hello Lugano, I would like access to the Lugano ordering app for my shop.\nShop name:\nCity:')
PAGES['ordering-app'] = page(
    'ordering-app', 'Lugano Orders: Wholesale Ordering App for Retailers',
    "Retailers see live stock of every Lugano design in sets and sizes, order from their phone, find designs by photo and track orders to dispatch. No calls needed.",
    f'''<section class="page-head ink"><div class="wrap split">
<div><p class="crumb"><a href="/">Lugano</a> / Ordering app</p>
<h1>The Lugano ordering app: wholesale ordering from live stock</h1>
<p class="lead">Buying wholesale usually means calls to check stock, orders on paper and no idea when goods will leave. The Lugano app puts our whole range, with live stock, on your phone.</p>
{actions((BIZ['app'], 'Open the app'), (APP_WA, 'Ask for access on WhatsApp', ' rel="nofollow"', 'wa'))}</div>
{STOCK_DEMO}
</div></section>

<section class="wrap sec"><h2>Problems it solves for your shop</h2>
{spec([
    ('"Is this design in stock?"', 'Every design shows the sets and sizes we have right now, taken from our billing system. No calls, no waiting for a reply.'),
    ('Promised stock that is gone', 'Your order is checked against real stock as you place it, so you are never promised pieces that were sold to someone else.'),
    ('Paper orders and mistakes', 'Pick sets or single sizes with big + and − buttons and send the order yourself, at any hour. You get an order number at once.'),
    ('"Where is my order?"', 'Follow each order through Ordered, Processing, Goods ready, Packed and Dispatched, with a notification when it moves.'),
    ('"What was that design number?"', 'Take a photo or use a WhatsApp forward: Find by photo shows the same design and similar ones in stock. Nothing matches? Send the photo to Lugano.'),
    ('Reordering best sellers', 'Order again puts a past order back in your bag with whatever is in stock now, in one tap.'),
    ('Too many sizes to scroll through', "The app learns your shop's usual sizes from what you buy and shows those first."),
    ('Showing designs to customers', 'Browse like an online shop with photos of every colour, shortlist designs, and open lists our salesman shares as a link or PDF.'),
], 'wide')}
</section>

<section class="wrap sec split"><div><h2>Works on any phone</h2><ul class="ticks">
<li><b>No app store.</b> Open app.lugano.in/app and add it to your home screen.</li>
<li><b>Easy sign-in.</b> Continue with Google or Apple, or sign up with your mobile number and we call to confirm.</li>
<li><b>Light and fast.</b> Built for ordinary Android phones and patchy mobile data, with large text and buttons.</li></ul></div>
<div><h2>How to get access</h2><ol class="steps compact">
<li>Message us your shop name and city on WhatsApp, or tap "Ask for access" in the app.</li>
<li>Our office links the app to your shop's account.</li>
<li>See every design with live stock and order straight away.</li></ol></div></section>
{faq_html(APP_FAQ, 'About the app')}
{cta_band('Want the app for your shop?', 'Tell us your shop name and city on WhatsApp and we will set you up.')}''',
    crumb='Ordering app', extra_ld=[faq_ld(APP_FAQ), {
        '@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Lugano Orders',
        'url': BIZ['app'], 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Android, iOS, Web',
        'description': "Lugano's wholesale ordering app for retailers: live stock in sets and sizes, ordering, order tracking and find by photo.",
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'},
        'publisher': {'@id': SITE + '/#business'}}])

# ---------------- Wholesale ----------------
WH_FAQ = [
    ("Is Lugano a manufacturer?", "Yes. Lugano designs and produces men's and kids' ethnic, formal and occasion wear and sells it wholesale from Gandhi Nagar, Delhi."),
    ("How do I get your catalogue and prices?", "WhatsApp +91 97161 45738 or email care@lugano.in with your shop name and city. We send the catalogue with photos and prices."),
    ("Is there a minimum order?", "No. There is no minimum order."),
    ("How are orders placed?", "In sets: one colour in a run of sizes. Single extra sizes are available on some designs. You can order on the Lugano app, through our salesman, or on WhatsApp."),
    ("Which sizes do you make?", "Men's sizes 34 to 48; kids' suits in kids' size runs."),
    ("Do you deliver outside Delhi?", "Yes. We supply retailers in 22 states and more than 500 cities and towns."),
    ("Can I visit you?", "Yes. We are at IX/225-26-27, Main Road, Gandhi Nagar, Delhi 110031, open Tuesday to Sunday from 10 AM to 9 PM and closed on Monday. Call ahead on +91 97161 45738."),
]
PAGES['wholesale'] = page(
    'wholesale', "Wholesale Men's Ethnic Wear Supplier, Delhi | Lugano",
    "Buy men's ethnic, formal and occasion wear wholesale from the maker in Gandhi Nagar, Delhi. Catalogue on request, live stock on our app, dispatch across India.",
    f'''<section class="page-head"><div class="wrap">
<p class="crumb"><a href="/">Lugano</a> / Wholesale</p>
<h1>Buy men's ethnic &amp; formal wear wholesale from the manufacturer</h1>
<p class="lead">Lugano supplies menswear shops, wedding stores, boutiques and wholesalers across India. Ask for the catalogue and we will send designs, prices and app access.</p>
{actions((WA_CAT, 'Catalogue on request'), ('mailto:' + BIZ['email'] + '?subject=Wholesale%20enquiry', 'Email ' + BIZ['email'], '', 'arrow'))}
</div></section>
<section class="wrap sec split"><div><h2>Who we work with</h2><ul class="ticks">
<li><b>Menswear shops</b> stocking ethnic and formal wear.</li>
<li><b>Wedding and sherwani stores</b> that need groom and family ranges.</li>
<li><b>Boutiques</b> looking for ready designs in size sets.</li>
<li><b>Wholesalers and distributors</b> supplying shops in their region.</li></ul></div>
<div><h2>What you get</h2><ul class="ticks">
<li>Catalogue with photos and prices on WhatsApp or as a PDF.</li>
<li>No minimum order.</li>
<li>1,200+ designs in stock across four ranges.</li>
<li>Access to the <a href="/ordering-app">Lugano ordering app</a> with live stock.</li>
<li>Order tracking until dispatch, anywhere in India.</li></ul></div></section>
<section class="wrap sec"><h2>Our wholesale ranges</h2>{chips()}</section>
{faq_html(WH_FAQ, 'Wholesale questions')}
{cta_band()}''', crumb='Wholesale', extra_ld=[faq_ld(WH_FAQ)])

# ---------------- Contact ----------------
PAGES['contact'] = page(
    'contact', 'Contact Lugano – Gandhi Nagar, Delhi | Wholesale Enquiries',
    "Contact Lugano, men's ethnic and formal wear manufacturer: IX/225-26-27, Main Road, Gandhi Nagar, Delhi 110031, open Tue to Sun 10 AM to 9 PM. Call or WhatsApp +91 97161 45738, email care@lugano.in.",
    f'''<section class="page-head"><div class="wrap">
<p class="crumb"><a href="/">Lugano</a> / Contact</p><h1>Contact Lugano, Gandhi Nagar, Delhi</h1>
<p class="lead">For the catalogue, prices, app access or a visit, the quickest way is WhatsApp.</p>
{actions()}</div></section>
<section class="wrap sec">
{spec([
    ('WhatsApp &amp; phone', f'<a href="tel:{BIZ["phone"]}">{BIZ["phone_display"]}</a> (call or WhatsApp)'),
    ('Email', f'<a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a>'),
    ('Address', f'<address><b>{BIZ["legal"]}</b><br>{BIZ["street"]},<br>{BIZ["city"]} {BIZ["pin"]}, India</address><a href="{MAP}" rel="noopener">Open in Google Maps</a>'),
    ('Visiting', f'Call ahead on {BIZ["phone_display"]} before you come.'),
    ('Already a customer?', f'<a href="{BIZ["app"]}">Open the ordering app</a>'),
])}
</section>''',
    crumb='Contact', extra_ld=[dict(BUSINESS_LD, **{'@type': 'WholesaleStore'})])


# ---------------- Privacy and terms for lugano.in ----------------
# These cover the website only. The ordering app has its own pages on app.lugano.in.
LEGAL_DATE = '15 December 2026'
APP_PRIVACY = 'https://app.lugano.in/privacy.html'
APP_TERMS = 'https://app.lugano.in/terms.html'


def legal_body(h1, intro, sections):
    parts = ''.join(f'<h2>{h}</h2>{t}' for h, t in sections)
    return (f'<section class="page-head"><div class="wrap"><h1>{h1}</h1>'
            f'<p class="lead">{intro}</p><p>Last updated: {LEGAL_DATE}</p></div></section>'
            f'<section class="wrap sec legal">{parts}</section>')


CONTACT_LINE = (f'<p>{BIZ["legal"]} (trading as {BIZ["name"]}), {BIZ["street"]}, {BIZ["city"]} {BIZ["pin"]}, India. '
                f'Email <a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a>, or call or WhatsApp '
                f'<a href="tel:{BIZ["phone"]}">{BIZ["phone_display"]}</a>.</p>')

PAGES['privacy'] = page(
    'privacy', 'Privacy policy | Lugano', 'How lugano.in handles information about visitors: no forms, no cookies, and only anonymous visit counts.',
    legal_body('Privacy policy',
        f'This policy covers this website, lugano.in. "Lugano", "we" and "us" mean {BIZ["legal"]}, which trades as {BIZ["name"]}.',
        [
        ('What this website collects',
         '<p>This website has no forms, no sign-in and no advertising, and it sets no cookies.</p>'
         '<p>We use Vercel Web Analytics to count visits. For each page view it records the page, the time, the site you came from, '
         'your country and region, and your type of device, operating system and browser. It uses no cookies and keeps no personal '
         'identifier. It tells visits apart with a code made from the request, and that code is thrown away after 24 hours.</p>'
         '<p>We also count clicks on the WhatsApp, call, email and ordering app links, together with the page the click came from, '
         'so we know which pages bring enquiries. We do not record who clicked.</p>'
         '<p>Our host, Vercel, receives the technical details that every visit to a website sends, such as your IP address, '
         'so that it can deliver the pages and keep the site secure.</p>'),
        ('When you contact us',
         '<p>If you message us on WhatsApp, call us or email us, we receive what you send: usually your name, phone number or email '
         'address, your shop name, your city and what you are looking for. We use it to reply, send you our catalogue and prices, '
         'and do business with you. WhatsApp and your email provider handle these messages under their own terms.</p>'),
        ('Who we share it with',
         '<p>We do not sell your information or share it for advertising. Our own staff see your messages so they can answer you. '
         'We may disclose information if the law requires it.</p>'),
        ('How long we keep it',
         '<p>We keep messages and order records for as long as we need them for our business and for accounting and tax law. '
         'If you contacted us and no business followed, ask us and we delete your details.</p>'),
        ('Your choices',
         '<p>You can ask us what information we hold about you, ask us to correct it, or ask us to delete it where the law does not '
         'require us to keep it. You can also tell us to stop contacting you. Write to us at the address below.</p>'),
        ('Links to other sites',
         f'<p>Links on this site open WhatsApp, Google Maps and the Lugano ordering app. Each has its own privacy policy. '
         f'The ordering app\'s policy is at <a href="{APP_PRIVACY}">app.lugano.in/privacy.html</a>.</p>'),
        ('Children', '<p>This website is for businesses and is not meant for children.</p>'),
        ('Changes', '<p>If we change this policy, we will update the date at the top of this page.</p>'),
        ('Contact', CONTACT_LINE),
        ]),
    crumb='Privacy policy')

PAGES['terms'] = page(
    'terms', 'Terms of use | Lugano', 'The terms for using lugano.in, the website of Lugano Ethnic Wear, a menswear manufacturer and wholesaler in Delhi.',
    legal_body('Terms of use',
        f'These terms cover this website, lugano.in, run by {BIZ["legal"]}, which trades as {BIZ["name"]}. By using the site you agree to them.',
        [
        ('About this website',
         '<p>This website tells retailers what Lugano makes and how to buy from us. It does not sell anything directly.</p>'),
        ('Designs, stock and prices',
         '<p>Prices are not shown on this site. We send them on WhatsApp, and they can change.</p>'
         '<p>Ranges, designs, sizes and stock described here can change at any time. Photos show the style of a range. '
         'The colour, fabric and detail of a design you order can differ, so please check the design with us before you order.</p>'
         '<p>Nothing on this site is an offer to sell. An order is confirmed only when Lugano accepts it. Billing, delivery and '
         'payment follow our usual terms of trade with you.</p>'),
        ('Our content',
         '<p>The Lugano name, logo, photos and text on this site belong to Lugano. Please ask us before you copy or reuse them.</p>'),
        ('Other sites and the ordering app',
         f'<p>Links here open WhatsApp, Google Maps and the Lugano ordering app, which have their own terms. '
         f'The ordering app\'s terms are at <a href="{APP_TERMS}">app.lugano.in/terms.html</a>.</p>'),
        ('Liability',
         '<p>We work to keep this site correct, but it is provided as it is. Lugano is not liable for losses caused by the site being '
         'unavailable or by mistakes on it, except where the law says otherwise.</p>'),
        ('Law', f'<p>These terms are governed by the laws of India, and the courts at {BIZ["city"]} have jurisdiction.</p>'),
        ('Changes', '<p>If we change these terms, we will update the date at the top of this page.</p>'),
        ('Contact', CONTACT_LINE),
        ]),
    crumb='Terms of use')

NOT_FOUND = page('404', 'Page not found | Lugano', 'This page does not exist.',
                 f'''<section class="page-head"><div class="wrap"><h1>Page not found</h1>
<p class="lead">That page doesn't exist. Pick a range below, or go to our <a href="/">home page</a>.</p></div></section>
<section class="wrap sec">{chips()}</section>''')
NOT_FOUND = NOT_FOUND.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, html in PAGES.items():
        with open(os.path.join(OUT, (slug or 'index') + '.html'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)
    with open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(NOT_FOUND)
    urls = ''.join(
        f'<url><loc>{SITE}/{s}</loc><lastmod>{TODAY}</lastmod></url>' for s in PAGES)
    with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + urls + '</urlset>\n')
    with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    for name in ('logo.png', 'wordmark.png'):
        shutil.copy(os.path.join(ROOT, name), os.path.join(OUT, name))
    print('built', len(PAGES), 'pages into', OUT)


if __name__ == '__main__':
    main()
