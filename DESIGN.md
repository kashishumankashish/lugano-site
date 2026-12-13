---
name: lugano.in
description: The shade card. Card-stock ground, near-black ink, each range a pinked chip of jewel-toned cloth with a zari border, a running stitch and its size run under it; range pages dye their bands in their own cloth.
colors:
  paper: "#f4f5f8"
  card: "#ffffff"
  line: "#d8dbe5"
  line-strong: "#b9bed0"
  ink: "#17141e"
  ink-soft: "#2f2b39"
  text: "#23202b"
  muted: "#5b5766"
  sold-out: "#666b88"
  band: "#120f18"
  band-deep: "#0b0910"
  on-band: "#ebe7f1"
  on-band-soft: "#b9b3c6"
  fine-print: "#8e879c"
  light-solid-hover: "#e6e8f0"
  shadow-ink: "#160c14"
  shade-black: "#000000"
  whatsapp-green: "#17793f"
  whatsapp-green-deep: "#12652f"
  whatsapp-mist: "#e6f4ec"
  ruby-cloth: "#8c0f2c"
  ruby-print-soft: "#f7d9e0"
  emerald-cloth: "#0b5e45"
  emerald-print-soft: "#cdeee2"
  ink-black-cloth: "#151419"
  black-print-soft: "#d9dae2"
  saffron-cloth: "#e0901a"
  saffron-ink: "#2a1700"
  saffron-print-soft: "#3b2c08"
  saffron-stitch: "#231a05"
  saffron-weave-shade: "#503200"
  zari-gold: "#e6c574"
  thread-gold: "#f1d79f"
  ruby-band: "#4e0818"
  ruby-band-deep: "#2a040d"
  on-ruby-band: "#f6e3e8"
  on-ruby-band-soft: "#d9b3bd"
  emerald-band: "#05382a"
  emerald-band-deep: "#021f17"
  on-emerald-band: "#e0f3ec"
  on-emerald-band-soft: "#a9cfc2"
  black-band-deep: "#0b0a0e"
  saffron-band: "#3f2402"
  saffron-band-deep: "#231301"
  on-saffron-band: "#fbecd3"
  on-saffron-band-soft: "#dcc29b"
  occasion-red: "#a1192a"
  occasion-mehendi: "#55701d"
  occasion-wine: "#5c1838"
  occasion-teal: "#1d6658"
  occasion-marigold: "#d8741a"
  occasion-charcoal: "#2b2e38"
typography:
  display:
    fontFamily: "Archivo, system-ui, -apple-system, Segoe UI, Roboto, Noto Sans, sans-serif"
    fontSize: "clamp(2.05rem, 4.6vw, 3.5rem)"
    fontWeight: 800
    lineHeight: 1.12
    letterSpacing: "-0.03em"
  display-hero:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(2.4rem, 3.4vw, 3.2rem)"
    fontWeight: 800
    lineHeight: 1.12
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(1.5rem, 2.8vw, 2.1rem)"
    fontWeight: 800
    lineHeight: 1.12
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "1.1rem"
    fontWeight: 800
    lineHeight: 1.12
    letterSpacing: "-0.01em"
  chip-name:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(1.02rem, 2.1vw, 1.45rem)"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  lead:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(1.05rem, 1.6vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  body-small:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 700
    lineHeight: 1.2
  size-run:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.6
    fontFeature: "tnum"
  size-run-mobile:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1.6
    fontFeature: "tnum"
  size-tag:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(13px, 2.2vw, 18px)"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "tnum"
  facts:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "13.5px"
    fontWeight: 600
    lineHeight: 1.6
  fine:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.6
  caption:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.6
  micro:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "11px"
    fontWeight: 400
    lineHeight: 1.2
rounded:
  dot: "2px"
  sm: "4px"
  md: "6px"
  lg: "8px"
  xl: "10px"
spacing:
  gutter-mobile: "20px"
  gutter: "32px"
  chip-gap-mobile: "12px"
  chip-gap-hero: "16px"
  chip-gap: "18px"
  section: "clamp(56px, 8vw, 104px)"
  container: "1200px"
components:
  button-whatsapp:
    backgroundColor: "{colors.whatsapp-green}"
    textColor: "{colors.card}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "12px 20px"
    height: "52px"
  button-whatsapp-hover:
    backgroundColor: "{colors.whatsapp-green-deep}"
  button-whatsapp-on-emerald:
    backgroundColor: "{colors.card}"
    textColor: "{colors.whatsapp-green}"
  button-whatsapp-on-emerald-hover:
    backgroundColor: "{colors.whatsapp-mist}"
  button-line:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "12px 20px"
    height: "52px"
  button-line-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.card}"
  button-light-solid:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "12px 20px"
    height: "52px"
  button-light-solid-hover:
    backgroundColor: "{colors.light-solid-hover}"
  header-plate:
    backgroundColor: "{colors.band}"
    textColor: "{colors.on-band}"
    height: "60px"
  range-chip:
    backgroundColor: "{colors.ruby-cloth}"
    textColor: "{colors.card}"
    typography: "{typography.chip-name}"
    padding: "20px 20px 28px"
  range-chip-saffron:
    backgroundColor: "{colors.saffron-cloth}"
    textColor: "{colors.saffron-ink}"
  occasion-swatch:
    textColor: "{colors.ink}"
    typography: "{typography.size-run}"
  city-tag:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "7px 12px"
  step-card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: "20px 20px 20px 70px"
  app-band:
    backgroundColor: "{colors.band}"
    textColor: "{colors.on-band}"
    padding: "clamp(56px, 8vw, 104px) 0"
  closing-band:
    backgroundColor: "{colors.band}"
    textColor: "{colors.on-band}"
    padding: "clamp(48px, 7vw, 80px) 0"
  closing-band-ruby:
    backgroundColor: "{colors.ruby-band}"
    textColor: "{colors.on-ruby-band}"
  closing-band-emerald:
    backgroundColor: "{colors.emerald-band}"
    textColor: "{colors.on-emerald-band}"
  closing-band-saffron:
    backgroundColor: "{colors.saffron-band}"
    textColor: "{colors.on-saffron-band}"
  footer:
    backgroundColor: "{colors.band-deep}"
    textColor: "{colors.on-band-soft}"
    padding: "56px 0 24px"
  phone-dock:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    height: "56px"
---

# Design System: lugano.in

Scope: this system covers lugano.in only, every page that `tools/build_www.py` generates into `www/` (home, four range pages, ordering app, wholesale, contact, 404) and `www/style.css`. The app.lugano.in pages at the repository root (`index.html`, `style.css`, `privacy.html`, `terms.html`) and the app wrapper, short links and share page were not redesigned; they keep their own look and are not governed by this file. The old lugano.in look (dark brown, gold, maroon chrome, serif headings) is retired, and so is the indigo chrome of this system's first version.

## Overview

**Creative North Star: "The Mill Shade Card"**

The site is the card a mill sends a shopkeeper: cool white card stock, near-black printing, and on it the actual cloth, cut into pinked chips with the size run printed under each. A menswear shop owner on a phone sees in one screen what Lugano makes (four ranges, four colours of cloth), that it sells in sets of sizes 34 to 48, and how to ask for the catalogue. Everything else is printed matter on the card: ruled spec lines, numbered steps, plain answers.

The colour lives in the cloth. Page chrome is a warm near-black ink on card stock, with deep near-black bands at the top and bottom; the four ranges are jewel tones (ruby, emerald, ink black, saffron) that appear as the ranges themselves, and the six occasion colours appear only as small swatches of cloth. On a range page the bands are dyed a deep shade of that range's own cloth, so the whole page wears the range. The cloth is finished like cloth: a woven twill, a sheen that catches the light, a zari border along the top, a running stitch inside the edge, and chips that sit on the card with a slight tilt and a soft shadow. The card itself carries a faint paper grain. WhatsApp green is reserved for getting in touch. Archivo does all the talking, heavy for headlines and with tabular figures wherever a size run is printed.

The world deliberately refuses the dark hero, gold serif headings and brown-and-gold "luxury" chrome that garment suppliers ship by default. Gold exists here only as zari, a thread woven into the cloth. It refuses icon-card grids: facts sit on ruled lines, label left, fact right.

**Key Characteristics:**
- Card-stock ground (paper with a faint ink-tinted grain) with white cards and near-black ink.
- Range chips: solid jewel-tone cloth, twill weave and sheen, zari border across the top, running stitch inside the edge, pinked (zig-zag) bottom edge, size run under a hairline.
- Cloth lifts off the paper (tilt and drop shadow); paper lies flat (1px rules and borders).
- Near-black bookends: header plate at the top, closing band and footer at the bottom; dyed in the range's own cloth on range pages.
- One green, for WhatsApp.
- Ruled spec lines instead of icon cards.
- Archivo only; tabular figures for sizes and counts.

## Colors

A cool, nearly colourless card printed in warm near-black ink, so the jewel-tone cloth and the single WhatsApp green carry all the saturation.

### Primary
- **Ink** (#17141e): headings, links, outline buttons, step numbers, spec and FAQ top rules, the set brace, stock-cell borders and the "add" pill, occasion labels and city tags.
- **Ink Soft** (#2f2b39): lead paragraphs, nav links on light grounds, range-item descriptions.
- **Band** (#120f18): the header plate, the app band, the ink page head and the closing band. **On-Band** (#ebe7f1) is body text and nav links on any band; headings on bands are white.
- **Band Deep** (#0b0910): the footer only, a shade below the closing band so the card ends darker. Footer copy is **On-Band Soft** (#b9b3c6); the 13px fine print is **Fine Print** (#8e879c).
- **Shadow Ink** (#160c14): the colour of every drop shadow under cloth (at 20% and 12%), so shadows read as a warm aubergine, never grey.

### Secondary
- **WhatsApp Green** (#17793f), hover **WhatsApp Green Deep** (#12652f): fills only the WhatsApp actions (header button, primary button, the dock's first cell). As a stroke or small text it means "yes / available": tick-list marks on paper and in-stock counts in the stock illustration. On the emerald range head the button inverts to white with WhatsApp Green text (hover **WhatsApp Mist**, #e6f4ec) so it does not sink into the green cloth.

### Tertiary (cloth)
Applied through tone classes (`.t-maroon`, `.t-green`, `.t-black`, `.t-mustard`) that set `--c` (cloth), `--on` (print on cloth) and `--on-soft` (lead on cloth). The CSS variable names (`--maroon`, `--green`, `--black`, `--mustard`) are kept; the cloth they hold is now jewel-toned.
- **Ruby Cloth** (#8c0f2c): sherwani and Indo-western. Print white, soft print **Ruby Print Soft** (#f7d9e0).
- **Emerald Cloth** (#0b5e45): kurta pajama and Jodhpuri. Print white, soft print **Emerald Print Soft** (#cdeee2).
- **Ink Black Cloth** (#151419): blazers, suits and tuxedos. Print white, soft print **Black Print Soft** (#d9dae2).
- **Saffron Cloth** (#e0901a): kids' suits. Print **Saffron Ink** (#2a1700), soft print **Saffron Print Soft** (#3b2c08). Its twill shade is a warm brown (**Saffron Weave Shade**, #503200 at 18%) instead of black, and its running stitch is **Saffron Stitch** (#231a05) at 35%. Saffron is also the focus ring and the tick on the dark app band.
- **Zari Gold** (#e6c574): the zari border only, drawn inside the `--zari` SVG (two 1px rules, a 35%-filled lozenge, end beads). On saffron range heads it is darkened (`brightness(.45)`). Never a fill, never type, never chrome.

### Dyed bands (range pages)
Each range page's `<body>` carries `p-<tone>` (`.p-maroon`, `.p-green`, `.p-black`, `.p-mustard`), which re-sets `--band`, `--band-2`, `--on-band` and `--on-band-2` so the header plate, closing band and footer are a deep shade of that page's cloth.
- **Ruby:** band **Ruby Band** (#4e0818), footer **Ruby Band Deep** (#2a040d), text **On-Ruby Band** (#f6e3e8), footer text **On-Ruby Band Soft** (#d9b3bd).
- **Emerald:** band **Emerald Band** (#05382a), footer **Emerald Band Deep** (#021f17), text **On-Emerald Band** (#e0f3ec), footer text **On-Emerald Band Soft** (#a9cfc2).
- **Ink black:** band is the cloth itself (#151419), footer **Black Band Deep** (#0b0a0e); text keeps On-Band and On-Band Soft.
- **Saffron:** band **Saffron Band** (#3f2402), footer **Saffron Band Deep** (#231301), text **On-Saffron Band** (#fbecd3), footer text **On-Saffron Band Soft** (#dcc29b).

### Occasion cloth
Six small swatches, one per occasion, set through `--o` on `.occasions li`: **Occasion Red** (#a1192a, wedding and baraat), **Mehendi** (#55701d, sangeet and mehendi), **Wine** (#5c1838, engagement and reception), **Teal** (#1d6658, Eid), **Marigold** (#d8741a, Diwali and festive), **Charcoal** (#2b2e38, parties and office). They appear nowhere else.

### Neutral
- **Paper** (#f4f5f8): page ground and nav hover on light grounds. Overlaid with `--grain`: a 180px fractal-noise tile at 5% alpha.
- **Card** (#ffffff): step cards, the set illustration, the stock illustration, city tags, the phone dock.
- **Light Solid Hover** (#e6e8f0): hover fill of the white solid button on a band.
- **Line** (#d8dbe5): hairlines between spec rows, FAQ items, card and tag borders, dock dividers.
- **Line Strong** (#b9bed0): the rule above the home facts line, the quantity stepper border.
- **Text** (#23202b): body copy. **Muted** (#5b5766): facts line, captions, secondary text. **Sold Out** (#666b88): sold-out size cells in the stock illustration.
- **Shade Black** (#000000): never solid. Mask stops, the twill's dark thread (14 to 17%), sheen and chip shading (18 to 22%), the chip-name text shadow (25%) and the photo scrim (72% to 25%).
- **Thread Gold** (#f1d79f): text selection only. Never a fill, never type.

### Named Rules
**The Cloth Not Chrome Rule.** Ruby, emerald, ink black, saffron, zari gold and the six occasion colours appear only as cloth: a range chip, a range page head, a fan swatch, a nav/footer dot, a set tag or an occasion swatch. They never colour buttons, rules, headings or tags. Three sanctioned exceptions: saffron is the focus ring and the tick on the dark app band, and a range page's bands are dyed in its own cloth (The Dyed Band Rule).

**The Dyed Band Rule.** On a range page, and only there, the header plate, closing band and footer take a deep shade of that range's cloth through the body's `p-<tone>` class; every other page keeps the neutral near-black bands. A page never wears another range's colour.

**The One Green Rule.** WhatsApp green fills only actions that open WhatsApp. If something green is not a WhatsApp action, it is a tick or an in-stock figure, never a fill. Where the ground is itself green cloth, the WhatsApp action inverts (white fill, green text) rather than losing its green.

## Typography

**Font:** Archivo (self-hosted variable woff2, weights 400 to 800, latin and latin-ext), falling back to system-ui, -apple-system, Segoe UI, Roboto, Noto Sans, sans-serif. A sturdy grotesque that reads like printed card stock: heavy and compact in headlines, plain in body. One family for everything; there is no display face and no mono.

### Hierarchy
- **Display** (800, clamp(2.05rem, 4.6vw, 3.5rem), line-height 1.12, -0.03em, balanced): page h1.
- **Display Hero** (800, clamp(2.4rem, 3.4vw, 3.2rem)): the home hero h1 from 980px, where it shares the row with the chips.
- **Headline** (800, clamp(1.5rem, 2.8vw, 2.1rem), 1.12, -0.02em): section h2, 0.7em below.
- **Title** (800, 1.1rem, -0.01em): h3 in cards and items; 1rem in footer columns; 1.05rem for the set illustration caption title.
- **Chip Name** (800, clamp(1.02rem, 2.1vw, 1.45rem), 1.15, -0.015em): the range name printed on a chip, with a 1px 25% black text shadow on dark cloth (none on saffron).
- **Lead** (400, clamp(1.05rem, 1.6vw, 1.2rem), max 62ch, Ink Soft): the one paragraph under a page h1.
- **Body** (400, 17px, 1.6): all running copy; measures held at 56 to 68ch. **Body Small** (16px): range-item descriptions.
- **Label** (700, 15 to 16px, 1.2): buttons (16px), the dock, header WhatsApp, city tags (600), nav at 15px weight 500 (700 when current), spec labels (1.02rem), FAQ questions (1.05rem). The quantity stepper's plus and minus are 700 18px.
- **Size Run** (600, 13px under 700px / 14px from 700px, tabular figures): the size numbers under a chip; 15px on range page heads. Occasion swatch labels use 600 14px, line-height 1.3.
- **Size Tag** (clamp(13px, 2.2vw, 18px), tabular figures): figures on the set illustration's tags.
- **Facts** (600, 14px, Muted; 13.5px and single-line from 980px): the facts line under the home hero.
- **Fine** (13px): footer fine print and the stock illustration's sub-line. **Caption** (12px): the stock illustration's caption. **Micro** (11px): in-stock / sold-out marks inside size cells.

**The Tabular Sizes Rule.** Every size run, size tag and stock count uses `font-variant-numeric: tabular-nums` so columns of sizes line up like a printed card.

## Layout

- **Container:** 1200px max, 20px side padding, 32px from 700px.
- **Section rhythm:** each section is `padding-top: clamp(56px, 8vw, 104px)`; bands (app band, closing band) use the same value as margin-top and padding.
- **Home hero:** single column on phones, ordered headline, lead, actions, then the 2x2 chips, then facts. From 980px a 5fr / 7fr grid, copy left, chips right, 56px gap; the hero chips sit 16px apart.
- **Facts line:** wraps (6px 20px gap) below 980px; from 980px it is `nowrap` on one line, 13.5px, 16px gap.
- **Chips grid:** 2 columns always on phones (12px gap, 18px from 700px); 4 across inside a section from 900px, 3 when there are exactly three.
- **Range page head:** copy full width below 1020px. From 1020px the inner block is at least 420px tall, copy is held to min(600px, 52%) and the swatch fan sits absolutely at the right (32px in, 8px down, min(330px, 30%) wide, aspect 1 / 1.15). Bottom padding clamp(56px, 7vw, 88px) leaves room for the zari band.
- **Range items:** 1 column (104px chip beside text) below 620px, 2 columns from 620px, 4 from 1000px, 22px gap.
- **Occasions:** a 3-column grid of swatches, 16px row and 12px column gap. **Places:** wrapping row of tags, 8px gap. Both end 22px above the paragraph that follows.
- **Splits:** 1 column, 2 equal columns from 900px with a 64px gap; top-aligned, centred when one side is a figure.
- **Spec rows:** stacked label over fact on phones; from 760px a `minmax(200px,1fr) 2fr` grid with 32px column gap.
- **Steps:** stacked, three across from 860px (`.compact` stays one column).
- **Footer:** 1 column, `1.2fr 1fr 1fr` from 860px.
- **Phone dock:** fixed bottom bar below 900px (body gets 68px bottom padding), hidden from 900px. It slides away (`.dock.away`) when another call to action is on screen.
- **Breakpoints observed:** 520, 620, 700, 760, 860, 900, 980, 1000, 1020, 1100px. The nav wraps to its own scrolling row under the logo below 1100px, with a right-edge fade mask.

## Elevation & Depth

Two materials, two behaviours. Paper (cards, tags, rules) is flat and separated by 1px Line borders. Cloth (chip groups, the fan) lifts off the paper: a slight tilt and a soft, warm-tinted drop shadow, as if the swatches were pinned onto the card.

**Shadow Vocabulary:**
- `drop-shadow(0 14px 18px rgb(22 12 20/.20)) drop-shadow(0 2px 3px rgb(22 12 20/.12))` as a `filter` on the chip group (`.hero-chips`, `.sec > .chips`, `.fan`): the cloth's lift. Applied to the group, so it follows the pinked mask.
- `0 20px 40px -20px rgb(0 0 0/.55)`: the stock illustration card on the dark app band.
- `text-shadow: 0 1px 0 rgb(0 0 0/.25)`: chip names on dark cloth.
- `inset 0 -2px 0 currentColor` (white on the plate): the current-page underline in the nav.
- `0 0 0 1px rgb(255 255 255/.45)`: ring around range dots on band grounds so ink black stays visible.

**Tilt:** from 980px the four home hero chips rest at -1.2deg, 0.8deg (10px lower), 0.6deg and -0.9deg (10px lower). The range-head fan stacks three chips of the range's cloth: back -9deg (shifted -46px, 14px, brightness .72), middle 6deg (34px, 8px, brightness 1.22, saturate .9), front -1.5deg carrying the range name. Hovering a linked chip straightens it (rotate 0) and lifts it 6px. Reduced motion removes the hero tilt.

**The Cloth Lifts, Paper Lies Flat Rule.** Drop shadows belong to cloth groups and to the stock card on the dark app band. Cards, tags, buttons and rules on paper never carry a shadow; they are separated by a 1px Line border.

## Shapes

- **The pinked edge:** chips, set tags, occasion swatches and range page heads are masked with a 14px zig-zag (`--pink`, a conic-gradient mask) along the bottom; the closing band uses the mirrored `--pink-top` along its top edge. This is the world's signature shape: the edge of cloth cut with pinking shears.
- **Weave and sheen:** cloth carries `--weave` (white 7.5% at 45deg every 5px, black 17% at -45deg every 6px) under `--sheen` (a 115deg highlight band at 13% white plus top-to-bottom shading to 22% black). Set tags and range heads keep the plain twill (white 6 to 7%, black 14 to 16%).
- **Zari border:** large chips carry the `--zari` tile (22 by 12px, repeat-x) 16px from the top edge; range page heads carry a 12px zari band 22px above the pinked bottom at 90% opacity. Mini chips, 44px swatches and photo chips have none.
- **Running stitch:** `.chip::after`, a 1.5px dashed white 32% line inset 8px (14px at the bottom), open at the bottom, 2px radius, on large chips only.
- **Radii:** square cloth (chips and range heads have no radius); 2px dots and stitch; 4px nav hover, step numbers and city tags; 6px buttons, size cells, stepper; 8px cards (steps, set illustration); 10px the stock illustration; city-tag dots are round.
- **Rules:** 2px Ink rule opens a spec block or FAQ list; 1px Line closes each row. The size run sits under a 1px currentColor hairline.

**The Pinking Shears Rule.** Anything that is cloth (a range, an occasion) gets the pinked edge and the weave; anything that is paper (cards, buttons, tags) gets a plain edge and a small radius. Never pink a card or round a chip.

## Components

### Buttons
Solid and printed, sized for a thumb.
- **Shape:** 52px min height, 12px 20px padding, 6px radius, 1.5px border, 700 16px Archivo, 10px gap to a 20px stroke icon. Full width under 520px.
- **WhatsApp (primary):** WhatsApp Green fill, white text; hover WhatsApp Green Deep. On a range page head it gains a white 45% border; on the emerald range head it inverts to a white fill and border with WhatsApp Green text, hover WhatsApp Mist.
- **Line (secondary):** transparent, 1.5px Ink border and text; hover fills Ink with white text. On bands and dark cloth the border and text go white (70 to 75%) and hover fills white with Ink or cloth text; on saffron it uses Saffron Ink and hovers to a Saffron Ink fill with saffron text.
- **Light solid:** white fill, Ink text, hover Light Solid Hover (#e6e8f0); on bands only.
- **Focus:** 3px saffron outline (#e0901a), 2px offset, site-wide. Transitions are colour-only, 0.2s.

### Header plate
Sticky band plate, 60px min height: inverted wordmark left, compact WhatsApp button (15px, 9px 14px padding, 6px radius), and the nav. Nav links are On-Band 15px 500 with a 10px cloth dot before each range; hover is white 8%; the current page is white 700 with a 2px white inset underline. On range pages the plate takes the dyed band.

### Range chip (signature)
A swatch of cloth with its size run. Flex column, content at the bottom, aspect ratio 1 / 1.05, padding 14px 14px 22px (20px 20px 28px from 700px), background the tone's cloth, text the tone's print. Layers: zari border at the top, sheen, weave, running stitch inside the edge, pinked bottom. Content: Chip Name, then the size run (34 to 48, or kids' sizes) under a 1px hairline, spread edge to edge. Chip groups carry the cloth drop shadow. Linked chips lift 6px and straighten on hover (0.5s, ease-out-expo). On the home hero the four chips are dealt in on load (0.9s, 70ms stagger, from -18px and -2deg) and rest tilted from 980px. Variants: `.mini` (range items, 4 / 3, no zari, no stitch), `.swatch` (44px square, no zari, no stitch), and `.has-photo` (a real product photo under a bottom-up black scrim, print forced white, no stitch) once a JPG exists in `www/img/`.

### Range page head
The chip seen large: full-width band in the range's cloth with twill, a zari band above the pinked bottom edge, breadcrumb at 14px 85% opacity, Display h1 in the print colour (max 20ch), lead in the soft print colour, and the size run at 15px, 40px below. From 1020px a fan of three chips of the same cloth sits at the right (decorative, `aria-hidden`), the front one printed with the range name. Above and below it the page's bands are dyed in a deep shade of the same cloth.

### Occasion swatches
A row of small cloth swatches for the occasions a shop sells into: each item is a 16 / 11 pinked swatch (sheen and weave over its occasion colour) with the occasion name below in Ink, 600 14px.

### City tags
Printed paper tags for the places Lugano supplies: white, 1px Line border, 4px radius, 7px 12px padding, Ink 600 15px, an 8px gap to a 7px round Ink dot.

### Spec block
Facts as ruled lines: 2px Ink top rule, each row a label (`dt`, 700, Ink) and a fact (`dd`, max 64ch) separated by 1px Line. Used for delivery, terms, contact details, range facts and FAQ answers in place of icon cards.

### Steps
Numbered white cards (1px Line, 8px radius, 20px padding, 70px left) with a 36px Ink square number (4px radius, white 800 figure).

### FAQ
Native `details` under a 2px Ink rule, 1px Line between items. Question 700 1.05rem Ink with a drawn plus (two 16px by 2px bars) that turns to a minus on open (0.3s rotate).

### Ticks
Lists of plain yeses: a drawn check (2.5px WhatsApp Green L rotated -45deg) 28px left of each item; saffron on the dark app band.

### Illustrations (set and stock)
Built from the system, not pictures. **Set illustration:** a white card holding eight pinked ruby size tags (Size Tag figures) bracketed by a 2px Ink brace, explaining one set of one colour. **Stock illustration:** a white 10px card on the app band showing a design header with a 44px swatch, four 6px-radius size cells (Ink border, green 11px in-stock mark; sold-out cells dashed Line with Sold Out text), a quantity stepper and an Ink "add" pill (700 14px), with a 12px Muted caption.

### App band and ink page head
The home page's app band and the ordering app's page head are Band grounds with white headings and On-Band copy; outline buttons on them go white and hover to a white fill with Ink text.

### Closing band and footer
Every page ends on the closing band (Band, pinked top edge, white h2, On-Band copy, actions right-aligned from 900px), then the Band Deep footer: inverted logo, address, range links with ringed cloth dots, On-Band Soft copy at 15px, 13px fine print in Fine Print. On range pages both take the dyed band shades.

### Phone dock
Below 900px a fixed white bar of three 56px cells (1.3fr 1fr 1fr) divided by 1px Line: WhatsApp (green fill, white), call, app (Ink 700 15px). Respects the safe-area inset.

## Do's and Don'ts

### Do:
- **Do** print every range as cloth: tone class, pinked edge, weave and sheen, zari border and running stitch on large chips, size run under a hairline.
- **Do** lift cloth groups with the warm-tinted drop shadow (`rgb(22 12 20/.20)` and `/.12`) and keep hero tilts within about 1.2deg.
- **Do** keep page chrome near-black on paper: Ink (#17141e) type and rules, Band (#120f18) plate and bands, Band Deep (#0b0910) footer.
- **Do** give every range page its body class `p-<tone>` so its bands are dyed in its own cloth.
- **Do** put facts on ruled spec lines (2px Ink top, 1px #d8dbe5 between rows).
- **Do** set every size, count and stock figure in tabular figures.
- **Do** make WhatsApp the first action on every screen, in WhatsApp Green (#17793f), 52px tall; invert it to white with green text on emerald cloth.
- **Do** use only real product photographs, dropped in as `www/img/<key>.jpg`, under the chip's photo scrim.
- **Do** keep the 3px saffron focus ring and respect `prefers-reduced-motion` (chip deal, lift and hero tilt switch off).

### Don't:
- **Don't** bring back the dark hero, gold serif headings or brown-and-gold "luxury" chrome; gold appears only as zari woven into cloth (#e6c574).
- **Don't** reintroduce indigo or other blue chrome; the ink and bands are warm near-black.
- **Don't** use the cloth or occasion colours for anything that is not cloth (buttons, headings, tags, section grounds), beyond the saffron focus ring, the saffron app-band tick and a range page's own dyed bands.
- **Don't** dye a page's bands in a range colour that is not that page's range.
- **Don't** use WhatsApp green as a decorative fill or for non-WhatsApp actions.
- **Don't** build icon-card grids; use spec lines or numbered steps.
- **Don't** add a second typeface; Archivo carries display and body.
- **Don't** add drop shadows to cards, tags or buttons on paper; shadows belong to cloth groups and the stock card on the dark app band.
- **Don't** round a chip or pink a card.
- **Don't** add eyebrow or kicker labels above headings; the only line above an h1 is the breadcrumb.
- **Don't** invent photos, testimonials or figures beyond PRODUCT.md.
