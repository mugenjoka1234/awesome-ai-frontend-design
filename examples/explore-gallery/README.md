# Explore gallery — same content, nine design ages

An interactive gallery over the five locked sample concepts. Pick a concept
tab (Site / Dashboard / Chat / Product / Mobile), then travel nine stops —
1995, 2000, 2005, 2011, 2015, 2021, AI default, 2026 cream, Directed — with
the slider, Prev/Next buttons, ← → arrow keys, or a swipe. A progress bar and
"Stop n of 9 · era" line track position, and every stop carries a caption in
three parts: the constraint or taste of the age, what it was optimised for,
and what it costs. The gallery opens on Directed, so the argument lands first
and the travel is backwards into how we got here. Deep links work:
`index.html#mobile/2005`.

The content never changes. Each concept renders its locked sample statement
word for word and number for number at every stop; only the design language
moves. That is the whole comparison, so nothing here invents a stat, a
rating, or a testimonial to make an era look better or worse.

## Stops per concept

Every concept runs the same nine stops. What differs is honesty about the
early ones: a personal homepage genuinely existed in 1995, but a briefing
dashboard, an assistant chat, a product scroll story, and a feed app did
not. For those, the 1995–2005 stops are the genre's real ancestors, labelled
**predecessor** in the caption and inside the render itself — not fake
history dressed up as the product.

- **Site** (Pranay's homepage): 1995 early HTML, 2000 portal tables, 2005
  Web 2.0 gloss, 2011 skeuomorphic texture, 2015 flat system, 2021 SaaS
  dark, AI default, 2026 cream over-correction, Directed. All nine are
  genuine era renders, reused from `../site-eras/` (its extra 2008
  touch-column stop is not part of this run).
- **Dashboard** (Devon's morning briefing): 1995 predecessor terminal
  report, 2000 predecessor portal / BI tables, 2005 predecessor Web 2.0
  dashboard, then the existing 2011 → Directed renders from
  `../era-gallery/`.
- **Chat** (the morning question, asked in chat): 1995 predecessor IRC /
  terminal log, 2000 predecessor IM client window, 2005 predecessor web
  chat gloss, then 2011 → Directed from `../ai-chat/`.
- **Product** (Northlight Buds): 1995 predecessor catalogue page, 2000
  predecessor e-commerce product table, 2005 predecessor gloss storefront,
  then 2011 → Directed from `../product-story/`.
- **Mobile** (Framely): 1995 predecessor pager / SMS text feed, 2000
  predecessor WAP deck, 2005 predecessor feature-phone app, then 2011 →
  Directed from `../mobile-app/`. All six posts, like counts, stories, and
  June's profile counts appear even in the text-only stops.

## What's here

- `index.html` — the gallery. Self-contained CSS/JS, no external assets;
  images are the relative files in `screenshots/`.
- `embed.html` — the same gallery as a drop-in fragment (scoped `.xg`
  classes, no page chrome). Set `data-base` on the fragment's root div to
  the folder holding the screenshots; it defaults to `screenshots/`.
- `dashboard-eras.html`, `chat-eras.html`, `product-eras.html`,
  `mobile-eras.html` — the twelve new predecessor renders, three per
  concept, each page with its own era switcher. The existing galleries are
  untouched.
- `screenshots/` — 45 PNGs, `<concept>-<era>.png`, every one normalised to
  the same 840×1120 (3:4) canvas so the carousel never jumps. Normalisation
  is fit-without-crop on a neutral letterbox: tall product renders scale
  down, short dashboard renders centre vertically, nothing is cut off.
- `screenshots-raw/` — the twelve new predecessor captures before
  normalisation, at native stage size.
- `site-assets/` + `embed-jpg.html` — JPG versions of all 45 screenshots
  (840px, quality 82, ~3.2 MB total) and a fragment wired to them, for a
  site page that serves images as files.
- `embed-base64.html` — one self-contained fragment with all 45 images
  inlined as base64 (700px JPEG, ~3.2 MB), for article preview where no
  asset hosting exists.
- `generate.py` — regenerates the predecessor pages, `index.html`, and
  `embed.html` from one source (locked content and captions live here).
- `shoot.js` — headless-captures the twelve predecessor stops into
  `screenshots-raw/`. `normalize.py` — rebuilds `screenshots/` from the raw
  captures plus the existing site-eras and blind-ID screenshots (mapped
  back through `../screenshots/KEY.json`). `make-embed.py` — rebuilds the
  base64 and JPG embed variants. `verify.js` — headless checks (below).

Screenshot inventory, by source: 9 site stops reused from
`../site-eras/screenshots/`; 24 stops (2011 → Directed for dashboard, chat,
product, mobile) reused from `../screenshots/`; 12 predecessor stops newly
rendered and captured here. 45 total, all 840×1120.

## Embedding it

**Article preview (no asset hosting):** paste the whole of
`embed-base64.html` where the gallery should appear. It is a fragment, not a
full page; its CSS is scoped under `.xg` and its script is an IIFE, so it
should not collide with article styles. At ~3.2 MB it is a preview
convenience, not a production asset — every image loads up front.

**Site page (asset JPGs):** deploy `site-assets/` (45 JPGs) alongside the
page and paste `embed-jpg.html`. If the assets live under a different URL
path than `site-assets/`, edit the paths in the fragment's `window.__xgSrc`
map (or regenerate with `python3 make-embed.py --jpg <folder>`). JPGs are
the right production choice: same 840×1120 canvas, a fraction of the PNG
weight, and the browser only fetches stops as the reader travels (the
gallery preloads just the neighbouring stops).

**Plain fragment:** `embed.html` plus the `screenshots/` folder works
anywhere relative paths resolve; point `data-base` at wherever the PNGs are
served from.

One caution for any embed: the fragment reads and writes the URL hash
(`#concept/era`) for deep links. On a page that uses the hash for something
else, that will fight — strip the `history.replaceState` line and the hash
parsing at the end of the fragment's script.

## Accessibility and fallback

Tabs are a real `tablist` with arrow-key travel and roving tabindex; the era
control is a native range slider with an `aria-valuetext` ("Stop 3 of 9:
2005"); Prev/Next disable at the ends; stop changes are announced through a
polite live region; every image carries alt text naming the concept, the
era, and the predecessor label where one applies. Focus rings are visible,
touch targets are at least 44px, swipe works on the image without hijacking
vertical scroll, and `prefers-reduced-motion` disables transitions (there is
no auto-play or animation to disable beyond that). Layout is phone-first
checked at 390px with no horizontal overflow; the five tabs wrap to two rows
rather than shrinking.

Static fallback: without JavaScript the gallery shell is inert, but the
argument survives — `screenshots/` holds the nine stops per concept in era
order as plain images, and each predecessor page and existing era gallery
renders its stops as ordinary HTML. For a no-JS article, sequence the JPGs
from `site-assets/` with the captions from `generate.py`.

## Regenerating

From the repo root:

```
python3 examples/explore-gallery/generate.py     # pages + index + embed fragment
node    examples/explore-gallery/shoot.js        # 12 predecessor captures
python3 examples/explore-gallery/normalize.py    # 45 screenshots, 840x1120
python3 examples/explore-gallery/make-embed.py --base64
python3 examples/explore-gallery/make-embed.py --jpg
node    examples/explore-gallery/verify.js       # headless checks
```

`verify.js` drives the real page headless: initial stop, Prev/Next, slider,
keyboard arrows, swipe, all five tabs, predecessor caption, all 45 images
resolving at 840×1120, phone-width overflow, hash deep-link, the three embed
variants rendering standalone, and each predecessor page's switcher.
