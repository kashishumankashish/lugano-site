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
    'name': 'Lugano',
    'legal': 'Lugano Ethnic Wear Pvt. Ltd.',
    'street': 'IX/225, Main Road, Gandhi Nagar',
    'city': 'Delhi',
    'pin': '110031',
    'region': 'Delhi',
    'phone_display': '+91 97161 45738',
    'phone': '+919716145738',
    'email': 'care@lugano.in',
    'app': 'https://app.lugano.in/app/',
}
MAP = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(
    'Lugano, IX/225 Main Road, Gandhi Nagar, Delhi 110031')


def wa(text):
    return 'https://wa.me/919716145738?text=' + urllib.parse.quote(text)


WA_CAT = wa("Hello Lugano, I have a shop and would like your catalogue and price list.\nShop name:\nCity:\nLooking for:")

NAV = [
    ('sherwani-indo-western-manufacturer', 'Sherwani & Indo-western'),
    ('kurta-pajama-jodhpuri-manufacturer', 'Kurta & Jodhpuri'),
    ('blazer-suit-tuxedo-manufacturer', 'Blazers & Suits'),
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
    'alternateName': ['Lugano Ethnic Wear', 'Lugano Fashion'],
    'url': SITE + '/',
    'logo': SITE + '/logo.png',
    'image': SITE + '/og.png',
    'description': "Manufacturer and wholesaler of men's ethnic, formal and occasion wear in Gandhi Nagar, Delhi: "
                   "sherwanis, Indo-western sets, kurta pajamas, Jodhpuri and bandhgala suits, blazers, suits, "
                   "tuxedos and kids' suits for retail shops across India.",
    'foundingDate': '2019',
    'telephone': BIZ['phone'],
    'email': BIZ['email'],
    'address': ADDRESS_LD,
    'hasMap': MAP,
    'areaServed': {'@type': 'Country', 'name': 'India'},
    'knowsAbout': ['Sherwani', 'Indo-western', 'Kurta pajama', 'Jodhpuri suit', 'Bandhgala',
                   'Nehru jacket', 'Blazer', 'Three piece suit', 'Tuxedo', 'Kids suits'],
    'contactPoint': [{
        '@type': 'ContactPoint', 'contactType': 'sales', 'telephone': BIZ['phone'],
        'email': BIZ['email'], 'areaServed': 'IN', 'availableLanguage': ['en', 'hi'],
    }],
    'makesOffer': [
        {'@type': 'Offer', 'businessFunction': 'http://purl.org/goodrelations/v1#Sell',
         'itemOffered': {'@type': 'ProductGroup', 'name': n}}
        for n in ["Men's sherwani and Indo-western (wholesale)",
                  "Men's kurta pajama, Jodhpuri and bandhgala (wholesale)",
                  "Men's blazers, suits and tuxedos (wholesale)",
                  "Kids' suits and party wear (wholesale)"]
    ],
}


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;'))


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'


def breadcrumbs(slug, name):
    return {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Lugano', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': name, 'item': SITE + '/' + slug},
        ]}


def faq_ld(faqs):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}


def faq_html(faqs, heading='Questions retailers ask'):
    items = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="wrap faq"><h2>{heading}</h2>{items}</section>'


def cta_band(title="Get the full catalogue", text="Send us your shop name and city on WhatsApp. We'll reply with the catalogue, prices and how to see live stock on the Lugano app."):
    return f'''<section class="band"><div class="wrap band-in">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="btns"><a class="btn gold" href="{WA_CAT}" rel="nofollow">WhatsApp for catalogue</a>
<a class="btn ghost" href="tel:{BIZ['phone']}">Call {BIZ['phone_display']}</a></div>
</div></section>'''


def page(slug, title, desc, body, crumb=None, extra_ld=(), active=None):
    url = SITE + '/' + slug if slug else SITE + '/'
    nav = ''.join(
        f'<a href="/{s}"{" aria-current=\"page\"" if s == (active or slug) else ""}>{n}</a>' for s, n in NAV)
    lds = [ld(BUSINESS_LD)] if not slug else []
    if crumb:
        lds.append(ld(breadcrumbs(slug, crumb)))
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
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="IN-DL">
<meta name="geo.placename" content="Gandhi Nagar, Delhi">
<meta name="theme-color" content="#1c1a17">
<link rel="icon" href="/logo.png">
<link rel="apple-touch-icon" href="/logo.png">
<link rel="stylesheet" href="/style.css">
{chr(10).join(lds)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap top-in">
<a class="brand" href="/" aria-label="Lugano home"><img src="/wordmark.png" alt="Lugano" width="122" height="22"></a>
<a class="top-cta" href="{WA_CAT}" rel="nofollow">Get catalogue</a>
</div><nav class="nav wrap" aria-label="Main">{nav}</nav></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap foot-in">
<div><img src="/wordmark.png" alt="Lugano" width="122" height="22" class="foot-logo">
<p>Manufacturer and wholesaler of men's ethnic, formal and occasion wear, supplying retail shops across India since 2019.</p></div>
<div><h3>Visit or write to us</h3>
<address><b>{BIZ['legal']}</b><br>{BIZ['street']},<br>{BIZ['city']} {BIZ['pin']}, India<br>
<a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a> (call / WhatsApp)<br>
<a href="mailto:{BIZ['email']}">{BIZ['email']}</a><br><a href="{MAP}" rel="noopener">Open in Google Maps</a></address></div>
<div><h3>Wholesale ranges</h3><ul>
<li><a href="/sherwani-indo-western-manufacturer">Sherwani &amp; Indo-western</a></li>
<li><a href="/kurta-pajama-jodhpuri-manufacturer">Kurta pajama, Jodhpuri &amp; bandhgala</a></li>
<li><a href="/blazer-suit-tuxedo-manufacturer">Blazers, suits &amp; tuxedos</a></li>
<li><a href="/kids-suits-manufacturer">Kids' suits</a></li>
<li><a href="/ordering-app">Lugano ordering app</a></li>
<li><a href="/wholesale">Become a retail partner</a></li></ul></div>
</div><p class="wrap small">© {datetime.date.today().year} {BIZ['legal']} · <a href="https://app.lugano.in/privacy.html">Privacy</a></p></footer>
<div class="dock"><a href="{WA_CAT}" rel="nofollow">WhatsApp</a><a href="tel:{BIZ['phone']}">Call</a><a href="{BIZ['app']}">Open app</a></div>
</body>
</html>
'''


def category(slug, title, desc, crumb, h1, intro, ranges, why, occasions, faqs, related):
    cards = ''.join(f'<div class="card"><h3>{esc(n)}</h3><p>{esc(t)}</p></div>' for n, t in ranges)
    whys = ''.join(f'<li><b>{esc(a)}</b> {esc(b)}</li>' for a, b in why)
    rel = ' · '.join(f'<a href="/{s}">{n}</a>' for s, n in related)
    body = f'''<section class="hero small"><div class="wrap">
<p class="eyebrow">Manufacturer &amp; wholesaler · Gandhi Nagar, Delhi</p>
<h1>{h1}</h1><p class="lead">{intro}</p>
<div class="btns"><a class="btn gold" href="{WA_CAT}" rel="nofollow">Get the catalogue on WhatsApp</a>
<a class="btn ghost" href="{BIZ['app']}">See live stock on the app</a></div></div></section>
<section class="wrap"><h2>What we make in this range</h2><div class="cards">{cards}</div></section>
<section class="wrap two"><div><h2>Why shops stock it</h2><ul class="ticks">{whys}</ul></div>
<div><h2>Made for these occasions</h2><p>{occasions}</p>
<p class="muted">Also from Lugano: {rel}.</p></div></section>
{faq_html(faqs)}
{cta_band()}'''
    return page(slug, title, desc, body, crumb=crumb, extra_ld=[faq_ld(faqs)])


COMMON_WHY = [
    ('Sold in sets.', 'Each colour comes as a run of sizes, so your rack has the full size range; single extra sizes are available where stock allows.'),
    ('Live stock.', 'The Lugano app shows what is actually in our godown, taken from our billing system, so there are no calls to check and no promises we can\'t keep.'),
    ('Fresh designs.', 'New designs are added through the season and marked New in the app, with our top sellers marked Top Selling.'),
    ('Dispatch across India.', 'We supply retailers in 22 states and track every order from booking to dispatch.'),
]

PAGES = {}

# ---------------- Home ----------------
HOME_FAQ = [
    ('Is Lugano a manufacturer or a trader?',
     "Lugano is a manufacturer and wholesaler. We design and produce our own ranges of men's and kids' ethnic, formal and occasion wear, and sell them wholesale to retail shops from Gandhi Nagar, Delhi."),
    ('Do you sell to retailers outside Delhi?',
     'Yes. Since 2019 we have supplied over 1,500 retail partners in 22 states and more than 500 cities and towns, and we dispatch orders across India.'),
    ('How can I see your designs and stock?',
     'Message us on WhatsApp at +91 97161 45738 for the catalogue. Approved retailers also get the Lugano ordering app, which shows every design with photos and live stock in sets and sizes.'),
    ('Which sizes do you make?',
     "Men's garments are made in sizes 34 to 48, sold as sets of sizes per colour. Kids' suits come in kids' size runs."),
]
PAGES[''] = page(
    '', "Men's Ethnic & Formal Wear Manufacturer in Delhi | Lugano",
    "Manufacturer and wholesaler in Gandhi Nagar, Delhi: sherwanis, Indo-western, kurta pajama, Jodhpuri, blazers, suits and kids' suits for retailers. Catalogue on WhatsApp.",
    f'''<section class="hero"><div class="wrap">
<p class="eyebrow">Manufacturer &amp; wholesaler · Gandhi Nagar, Delhi · since 2019</p>
<h1>Men's ethnic, formal &amp; occasion wear manufacturer for retailers</h1>
<p class="lead">Lugano makes sherwanis, Indo-western sets, kurta pajamas, Jodhpuri and bandhgala suits, blazers, suits, tuxedos and kids' suits, and supplies them wholesale to shops across India. Ask for the catalogue on WhatsApp, or order from live stock on the Lugano app.</p>
<div class="btns"><a class="btn gold" href="{WA_CAT}" rel="nofollow">Get the catalogue on WhatsApp</a>
<a class="btn ghost" href="tel:{BIZ['phone']}">Call {BIZ['phone_display']}</a></div>
<ul class="stats"><li><b>1,500+</b>retail partners</li><li><b>22</b>states supplied</li><li><b>500+</b>cities &amp; towns</li><li><b>1,200+</b>designs in stock</li></ul>
</div></section>

<section class="wrap"><h2>What we manufacture</h2>
<p class="sub">Four wholesale ranges, each in sets of sizes per colour.</p>
<div class="cards cats">
<a class="card link" href="/sherwani-indo-western-manufacturer"><h3>Sherwani &amp; Indo-western</h3><p>Wedding sherwanis, Indo-western and shrug sets, Nehru jackets (koti), safa, stole and mala.</p><span>See the range →</span></a>
<a class="card link" href="/kurta-pajama-jodhpuri-manufacturer"><h3>Kurta pajama, Jodhpuri &amp; bandhgala</h3><p>Embroidered and schiffli kurta pajamas, kurta-koti sets, Jodhpuri and bandhgala suits.</p><span>See the range →</span></a>
<a class="card link" href="/blazer-suit-tuxedo-manufacturer"><h3>Blazers, suits &amp; tuxedos</h3><p>Formal and casual blazers, two-piece and three-piece suits, tuxedos for receptions and parties.</p><span>See the range →</span></a>
<a class="card link" href="/kids-suits-manufacturer"><h3>Kids' suits</h3><p>Five-piece party suits and blazers for boys, in kids' size runs, to match the men's range.</p><span>See the range →</span></a>
</div></section>

<section class="wrap two"><div><h2>Why retailers buy from Lugano</h2><ul class="ticks">
<li><b>We make what we sell.</b> Lugano designs and produces its own ranges, so you buy from the manufacturer, not through a chain of traders.</li>
{''.join(f'<li><b>{esc(a)}</b> {esc(b)}</li>' for a, b in COMMON_WHY)}
</ul></div>
<div><h2>Occasion wear for every function</h2>
<p>Wedding and baraat, sangeet and mehendi, engagement and reception, Eid, Diwali and festive season, parties and formal office wear: our ranges cover the occasions your customers shop for, from the groom's sherwani to the guest's blazer and the boy's party suit.</p>
<h2>Where we supply</h2>
<p>Shops in Lucknow, Varanasi, Jaipur, Ranchi, Jamshedpur, Gurugram and towns across Uttar Pradesh, Bihar, Jharkhand, Rajasthan and Haryana order from Lugano, along with retailers in 22 states in all.</p></div></section>

<section class="app-teaser"><div class="wrap two">
<div><p class="eyebrow">For our retailers</p><h2>Order from live stock on the Lugano app</h2>
<p>No more calling to ask what is available. Browse every design with photos, see stock in sets and sizes, place your order from your phone and follow it until it is dispatched.</p>
<a class="btn gold" href="/ordering-app">How the app helps your shop</a></div>
<ul class="ticks light"><li>Live stock from our billing system</li><li>Order in sets or single sizes, any time</li><li>Track: Ordered → Packed → Dispatched</li><li>Find a design from a photo</li><li>Order again in one tap</li></ul>
</div></section>

<section class="wrap"><h2>Start buying in three steps</h2><ol class="steps">
<li><b>Ask for the catalogue.</b> WhatsApp us your shop name, city and what you are looking for.</li>
<li><b>Get app access.</b> We approve your shop on the Lugano app so you see every design with live stock.</li>
<li><b>Order and receive.</b> Book sets from your phone or through our salesman; we confirm, pack and dispatch.</li></ol></section>
{faq_html(HOME_FAQ)}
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
     ('Nehru jackets (koti)', 'Classic and embroidered kotis to sell on their own or with kurtas.'),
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
     ('Nehru jackets', 'Classic kotis that pair with any kurta on your rack.')],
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
    "Kids' Suits & Boys' Party Wear Manufacturer | Lugano",
    "Wholesale boys' five-piece party suits and kids' blazers from Lugano, Gandhi Nagar, Delhi, in kids' size runs for retailers across India. Catalogue on WhatsApp.",
    "Kids' suits",
    "Kids' suits &amp; boys' party wear manufacturer",
    "Lugano makes boys' party suits and blazers in Delhi, so your shop can sell the whole family's occasion wear from one supplier.",
    [("Five-piece party suits", 'Complete boys\' suits for weddings, birthdays and functions.'),
     ("Kids' blazers", 'Smart blazers for boys, to match the men\'s formal range.'),
     ('Kids\' size runs', 'Sold in sets of kids\' sizes per colour, priced by size.'),
     ('Matching the men\'s range', 'Dress father and son from the same supplier for weddings and functions.')],
    COMMON_WHY,
    'Weddings, birthdays, school functions and annual days, festivals and family events.',
    [("Which kids' sizes do you make?", "Kids' suits come in kids' size runs, sold as sets per colour; prices can differ by size."),
     ("Can I order kids' and men's wear together?", "Yes. One order can mix kids' suits with men's sherwanis, suits and blazers.")],
    [('sherwani-indo-western-manufacturer', 'sherwani &amp; Indo-western'), ('kurta-pajama-jodhpuri-manufacturer', 'kurta pajama &amp; Jodhpuri'), ('blazer-suit-tuxedo-manufacturer', 'blazers &amp; suits')])

# ---------------- App ----------------
APP_FAQ = [
    ('Who can use the Lugano app?', 'Retail shops that buy from Lugano, and our salesmen. Ask for access on WhatsApp or sign up in the app; our office approves your shop.'),
    ('Do I need to download it from the Play Store?', 'No. Open app.lugano.in/app in Chrome or Safari and add it to your home screen. It works on ordinary Android phones and iPhones, even on slow mobile data.'),
    ('Is the stock in the app real?', "Yes. Stock and bills come from Lugano's billing system through the day, and every order is checked against real stock."),
    ('How fast is an order confirmed?', 'Lugano usually confirms within 2 hours during working hours, and the app shows each step until dispatch.'),
]
PAGES['ordering-app'] = page(
    'ordering-app', 'Lugano Orders: Wholesale Ordering App for Retailers',
    "Retailers see live stock of every Lugano design in sets and sizes, order from their phone, find designs by photo and track orders to dispatch. No calls needed.",
    f'''<section class="hero small"><div class="wrap">
<p class="eyebrow">For Lugano's retail partners</p>
<h1>The Lugano ordering app: wholesale ordering from live stock</h1>
<p class="lead">Buying wholesale usually means calls to check stock, orders on paper and no idea when goods will leave. The Lugano app puts our whole range, with live stock, on your phone.</p>
<div class="btns"><a class="btn gold" href="{BIZ['app']}">Open the app</a>
<a class="btn ghost" href="{wa('Hello Lugano, I would like access to the Lugano ordering app for my shop.\nShop name:\nCity:')}" rel="nofollow">Ask for access on WhatsApp</a></div></div></section>

<section class="wrap"><h2>Problems it solves for your shop</h2><div class="cards">
<div class="card"><h3>"Is this design in stock?"</h3><p>Every design shows the sets and sizes we have right now, taken from our billing system. No calls, no waiting for a reply.</p></div>
<div class="card"><h3>Promised stock that is gone</h3><p>Your order is checked against real stock as you place it, so you are never promised pieces that were sold to someone else.</p></div>
<div class="card"><h3>Paper orders and mistakes</h3><p>Pick sets or single sizes with big + and − buttons and send the order yourself, at any hour. You get an order number at once.</p></div>
<div class="card"><h3>"Where is my order?"</h3><p>Follow each order through Ordered, Processing, Goods ready, Packed and Dispatched, with a notification when it moves.</p></div>
<div class="card"><h3>"What was that design number?"</h3><p>Take a photo or use a WhatsApp forward: Find by photo shows the same design and similar ones in stock. Nothing matches? Send the photo to Lugano.</p></div>
<div class="card"><h3>Reordering best sellers</h3><p>Order again puts a past order back in your bag with whatever is in stock now, in one tap.</p></div>
<div class="card"><h3>Too many sizes to scroll through</h3><p>The app learns your shop's usual sizes from what you buy and shows those first.</p></div>
<div class="card"><h3>Showing designs to customers</h3><p>Browse like an online shop with photos of every colour, shortlist designs, and open lists our salesman shares as a link or PDF.</p></div>
</div></section>

<section class="wrap two"><div><h2>Works on any phone</h2><ul class="ticks">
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
    ("How are orders placed?", "In sets: one colour in a run of sizes. Single extra sizes are available on some designs. You can order on the Lugano app, through our salesman, or on WhatsApp."),
    ("Which sizes do you make?", "Men's sizes 34 to 48; kids' suits in kids' size runs."),
    ("Do you deliver outside Delhi?", "Yes. We supply retailers in 22 states and more than 500 cities and towns."),
    ("Can I visit you?", "Yes. We are at IX/225, Main Road, Gandhi Nagar, Delhi 110031. Call ahead on +91 97161 45738."),
]
PAGES['wholesale'] = page(
    'wholesale', "Wholesale Men's Ethnic Wear Supplier, Delhi | Lugano",
    "Buy men's ethnic, formal and occasion wear wholesale from the maker in Gandhi Nagar, Delhi. Catalogue on request, live stock on our app, dispatch across India.",
    f'''<section class="hero small"><div class="wrap">
<p class="eyebrow">Wholesale · Retail partnership</p>
<h1>Buy men's ethnic &amp; formal wear wholesale from the manufacturer</h1>
<p class="lead">Lugano supplies menswear shops, wedding stores, boutiques and wholesalers across India. Ask for the catalogue and we will send designs, prices and app access.</p>
<div class="btns"><a class="btn gold" href="{WA_CAT}" rel="nofollow">Catalogue on request</a>
<a class="btn ghost" href="mailto:{BIZ['email']}?subject=Wholesale%20enquiry">Email {BIZ['email']}</a></div></div></section>
<section class="wrap two"><div><h2>Who we work with</h2><ul class="ticks">
<li><b>Menswear shops</b> stocking ethnic and formal wear.</li>
<li><b>Wedding and sherwani stores</b> that need groom and family ranges.</li>
<li><b>Boutiques</b> looking for ready designs in size sets.</li>
<li><b>Wholesalers and distributors</b> supplying shops in their region.</li></ul></div>
<div><h2>What you get</h2><ul class="ticks">
<li>Catalogue with photos and prices on WhatsApp or as a PDF.</li>
<li>1,200+ designs in stock across four ranges.</li>
<li>Access to the <a href="/ordering-app">Lugano ordering app</a> with live stock.</li>
<li>Order tracking until dispatch, anywhere in India.</li></ul></div></section>
<section class="wrap"><h2>Our wholesale ranges</h2><div class="cards cats">
<a class="card link" href="/sherwani-indo-western-manufacturer"><h3>Sherwani &amp; Indo-western</h3><span>See the range →</span></a>
<a class="card link" href="/kurta-pajama-jodhpuri-manufacturer"><h3>Kurta pajama, Jodhpuri &amp; bandhgala</h3><span>See the range →</span></a>
<a class="card link" href="/blazer-suit-tuxedo-manufacturer"><h3>Blazers, suits &amp; tuxedos</h3><span>See the range →</span></a>
<a class="card link" href="/kids-suits-manufacturer"><h3>Kids' suits</h3><span>See the range →</span></a></div></section>
{faq_html(WH_FAQ, 'Wholesale questions')}
{cta_band()}''', crumb='Wholesale', extra_ld=[faq_ld(WH_FAQ)])

# ---------------- Contact ----------------
PAGES['contact'] = page(
    'contact', 'Contact Lugano – Gandhi Nagar, Delhi | Wholesale Enquiries',
    "Contact Lugano, men's ethnic and formal wear manufacturer: IX/225, Main Road, Gandhi Nagar, Delhi 110031. Call or WhatsApp +91 97161 45738, email care@lugano.in.",
    f'''<section class="hero small"><div class="wrap">
<p class="eyebrow">Contact</p><h1>Contact Lugano, Gandhi Nagar, Delhi</h1>
<p class="lead">For the catalogue, prices, app access or a visit, the quickest way is WhatsApp.</p></div></section>
<section class="wrap two"><div class="card"><h2>Address</h2>
<address><b>{BIZ['legal']}</b><br>{BIZ['street']},<br>{BIZ['city']} {BIZ['pin']}, India</address>
<p><a class="btn ghost dark" href="{MAP}" rel="noopener">Open in Google Maps</a></p></div>
<div class="card"><h2>Phone, WhatsApp &amp; email</h2>
<p><a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a> (call or WhatsApp)<br><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
<p><a class="btn gold" href="{WA_CAT}" rel="nofollow">WhatsApp for catalogue</a></p>
<p class="muted">Already a Lugano customer? <a href="{BIZ['app']}">Open the ordering app</a>.</p></div></section>''',
    crumb='Contact', extra_ld=[dict(BUSINESS_LD, **{'@type': 'WholesaleStore'})])

NOT_FOUND = page('404', 'Page not found | Lugano', 'This page does not exist.',
                 '''<section class="hero small"><div class="wrap"><h1>Page not found</h1>
<p class="lead">That page doesn't exist. Try our <a href="/">home page</a> or <a href="/wholesale">wholesale page</a>.</p></div></section>''')
NOT_FOUND = NOT_FOUND.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, html in PAGES.items():
        with open(os.path.join(OUT, (slug or 'index') + '.html'), 'w') as f:
            f.write(html)
    with open(os.path.join(OUT, '404.html'), 'w') as f:
        f.write(NOT_FOUND)
    urls = ''.join(
        f'<url><loc>{SITE}/{s}</loc><lastmod>{TODAY}</lastmod></url>' for s in PAGES)
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + urls + '</urlset>\n')
    with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    for name in ('logo.png', 'wordmark.png'):
        shutil.copy(os.path.join(ROOT, name), os.path.join(OUT, name))
    print('built', len(PAGES), 'pages into', OUT)


if __name__ == '__main__':
    main()
