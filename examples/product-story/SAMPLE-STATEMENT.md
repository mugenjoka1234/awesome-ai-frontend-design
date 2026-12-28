# Sample product statement — the product story

Locked 2026-12-28. Companion to the
[dashboard statement](../era-gallery/SAMPLE-STATEMENT.md); together they are
the two-sample core described in [docs/sample-types.md](../../docs/sample-types.md).
Every render uses this statement, word for word and number for number.

## The statement

> **Northlight Buds** are wireless earbuds from an invented company,
> Northlight Audio. They cost **$149**. Three things are true about them,
> with numbers: the case and buds together give **32 hours** of listening
> (8 hours in the buds, 24 in the case); active noise cancellation cuts
> steady background noise by **up to 28 dB**; and a **10-minute charge**
> gives **3 hours** of playback. They come in two colours — **Fog** and
> **Charcoal** — and the box includes three ear-tip sizes (S, M, L).
> Shipping is free, delivery in **2–4 days**, returns within **45 days**.
> The page's one job: help a visitor decide, pick a colour, and buy —
> or leave knowing exactly what they'd be buying.

All product facts are fictional. Structure is informed by how strong
product pages work (one claim per section, product as visual, specs last);
no real brand's copy, imagery or trade dress is used. The product visual is
drawn in CSS in every render — no photography, so no render wins on
production budget.

## Locked data points

| Fact | Value |
|---|---|
| Product | Northlight Buds · Northlight Audio (invented) |
| Price | $149 |
| Battery | 32 hours total · 8 h buds + 24 h case |
| Noise cancellation | Up to 28 dB (steady background noise) |
| Fast charge | 10 minutes → 3 hours playback |
| Colours | Fog · Charcoal |
| In the box | Buds, case, ear tips S/M/L |
| Shipping | Free · delivery 2–4 days |
| Returns | 45 days |

## Page structure (same sections, every render)

1. Hero — product name, one-line claim, price, buy action, product visual.
2. Battery — 32 hours, split 8 + 24.
3. Quiet — up to 28 dB, what that means in plain words.
4. Fast charge — 10 minutes, 3 hours.
5. Configure & buy — colour choice (Fog/Charcoal), what's in the box,
   shipping and returns, buy button, confirmation state.

An era may bury, reorder visually, or over-decorate a section — that is a
finding, not a licence to change facts. No invented stats, reviews,
ratings, logos, or "as seen in" rows in any render, including the
deliberate AI-default one: its tells must be design tells, not fabricated
social proof, or the comparison stops being honest.

## Tasks a viewer must be able to complete

1. In five seconds: say what the product is and what it costs.
2. Find total battery life and how it splits between buds and case.
3. Say what the noise cancellation number means, in plain words.
4. Pick a colour and complete the buy action; see a confirmation that
   names the colour, price and delivery window.
5. Change their mind (switch colour / undo) without starting over.
6. Find shipping cost, delivery window and returns period.

## Success criteria

- All six tasks completable in every render, on a phone, with a keyboard.
- Price and buy action reachable from the hero and from the configure
  section; colour state carries across era switches (same product moment).
- No number appears that is not in the table above.
- A viewer who sees two renders back to back recognises the same product —
  only the design language changed.

## What this sample tests that the dashboard doesn't

Desire and memory. The dashboard asks "can Devon act correctly at 6:30 AM?"
This page asks "does anyone remember these earbuds tomorrow, and can they
say why these rather than any others?" The AI default is at its most
plausible here — a launch page is the centre of its distribution — which is
precisely why this sample is the harder test of the convergence claim. If
undirected generation still reads as generic on its home turf, the claim is
about the mechanism, not the genre.

## Scoring

[Composed or Converged? rubric](../../docs/rubric.md), Look dimensions 1–8,
with Fit adapted to a persuasion surface: surface match (scroll story vs
card grid), provenance (numbers stated plainly, no invented proof),
editability/recovery (change colour, undo), streaming legibility (n/a —
scored as motion/scroll legibility). Blind protocol: strip era labels,
randomise order, five-second pass, then task pass.
