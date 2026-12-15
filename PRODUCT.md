# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Owners and buyers of menswear retail shops across India (small towns as well as cities) who are deciding whether to stock Lugano, or who already buy from Lugano and want to see designs and order. They mostly visit on their phones.

## Product Purpose
This repository holds two public web surfaces for Lugano, a manufacturer and wholesaler of men's and kids' ethnic, formal and occasion wear in Gandhi Nagar, Delhi:

- **lugano.in** (`www/`): the public website for retailers. It explains what Lugano makes, ranks in search for each product range, and turns a visiting shop owner into an enquiry (catalogue on WhatsApp, a call) or an ordering-app user. Success means retailers ask for the catalogue and start ordering.
- **app.lugano.in** (repository root): the public home, privacy policy and terms for the Lugano Orders app (needed for Google sign-in), plus the installable full-screen wrapper (`app/`), short links (`go.js`, `404.html`) and the share page (`share/`) for the ordering app.

## Positioning
Lugano makes what it sells: retailers buy from the manufacturer, not through traders. Stock is sold in sets (a run of sizes per colour), and approved retailers see live stock from Lugano's own billing system in the ordering app, so there are no calls to check availability.

## Operating Context
Retailers find Lugano through search or word of mouth, ask for the catalogue and price list on WhatsApp, and then order through the Lugano ordering app. Orders are dispatched across India. The lugano.in copy is written in `tools/build_www.py`, which generates `www/`; edit there, regenerate, and commit `tools/` and `www/` together. lugano.in is served by Vercel (root `www`); app.lugano.in by GitHub Pages.

## Capabilities and Constraints
- Ranges: sherwani and Indo-western; kurta pajama, Jodhpuri and bandhgala; blazers, suits and tuxedos; kids' suits.
- Men's sizes 34 to 48, sold as sets of sizes per colour; kids' suits in kids' size runs.
- Static HTML/CSS pages; SEO matters (one page per product range, structured data, sitemap).
- Never put the ordering app's backend URL or secret in this repository.
- The app wrapper must keep working in Google's frame and fall back to opening the app's link directly.

## Brand Commitments
- Name: Lugano Ethnic Wear, as on the Google Maps listing (legal name Lugano Fashion; short form Lugano). No minimum order. Prices are not shown on the site; buyers get them on WhatsApp.
- The Lugano wordmark (`wordmark.png`) and logo (`logo.png`) stay as they are.

## Evidence on Hand
- Facts stated on the site: supplying since 2019; 1,500+ retail partners; 22 states; 500+ cities and towns; 1,200+ designs in stock.
- Contact: WhatsApp and phone +91 97161 45738, care@lugano.in, IX/225 Main Road, Gandhi Nagar, Delhi 110031.
- Share image `www/og.jpg`. No product photography, testimonials or press in the repository; do not invent them.

## Product Principles
1. Speak to a busy shop owner on a phone: plain words, the facts they need to decide, one clear way to get in touch.
2. Only state what is true and checkable: real figures, real stock, no invented claims.
3. Manufacturer, not trader: show that Lugano makes its own ranges and sells direct.
4. Every page leads to an enquiry or to the ordering app.
