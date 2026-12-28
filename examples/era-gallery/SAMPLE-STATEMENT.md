# Sample product statement — the morning briefing

Locked 2026-12-28. Every render in this project uses this statement, word for
word and number for number. If a render needs different data to look good,
the render is wrong, not the statement.

## The statement

> Devon runs Park Street Goods, a small retail store selling in the shop and
> on five channels (812 SKUs). At 6:30 AM, before opening, Devon opens the
> morning briefing to answer one question: **what needs me before the doors
> open?** Overnight brought 14 orders worth $1,240 (11 web, 2 Amazon, 1 eBay).
> Three orders from yesterday are past their shipping deadline. The Walmart
> channel connection has been down since 11 PM. And 5 products that are out
> of stock are still listed for sale — the Leather Weekender Bag is live on 3
> channels with zero on the shelf, so the next order for it is an oversell,
> a refund, and an unhappy customer. The briefing recommends pausing those
> 5 listings. Devon can approve the pause, edit it (pause for 24 hours, or
> until restock), or reject it and keep the listings live.

All data is fictional, taken from the public
[modern-dashboard-briefing-concepts](https://github.com/mugenjoka1234/modern-dashboard-briefing-concepts)
demo (Devon, morning). No real store, customer, or company data anywhere.

## Locked data points

| Fact | Value |
|---|---|
| Person / store | Devon · Park Street Goods |
| Moment | 6:30 AM, before opening |
| Catalogue | 812 SKUs · 5 channels · last synced 6:30 AM |
| Overnight | 14 orders · $1,240 revenue |
| Channel split | 11 web · 2 Amazon · 1 eBay |
| Fulfilment risk | 3 orders past shipping deadline from yesterday |
| Channel outage | Walmart connection down since 11 PM |
| Inventory risk | 5 SKUs at zero stock, still live on channels |
| Named example | Leather Weekender Bag, live on 3 channels, 0 on shelf |
| Recommendation | Pause the 5 zero-stock listings |
| Decision | Approve pause · Edit (24 hours / until restock) · Reject (keep live) |
| Consequence of rejecting | Next order oversells: refund + unhappy customer |
| Provenance | Inventory and orders synced 6:30 AM |

## Tasks a viewer must be able to complete

1. In five seconds: say whether anything needs Devon before opening, and what.
2. Find last night's orders and revenue, and where they came from.
3. Identify the inventory risk and the named product at the centre of it.
4. Approve, edit, or reject the listing pause — and see the state change.
5. Recover from a wrong choice (undo / change the decision).
6. Tell where the numbers came from and how fresh they are.

## Success criteria

- All six tasks completable in every render, on a phone, with a keyboard.
- The decision is never more than one tap from the risk that motivates it.
- No number appears that is not in the table above. No invented stats,
  logos, testimonials, or telemetry.
- A viewer who sees two renders back to back recognises the same product
  moment — only the design language changed.

## What stays identical across renders

Data, wording of facts, the three decision options, task order of
importance (decision first in importance, even if an era's layout buries
it — that burial is itself a finding), and the outcome states
(paused / paused-with-duration / kept live with warning). What may change:
type, colour, layout, chrome, iconography, motion, density, and how much
the era's conventions help or hinder the six tasks.

## Two axes — do not conflate them

This project compares two different things, in sequence:

**Axis A — era / skin (this gallery).** The same fixed product rendered in
the design language of different ages: skeuomorphic (~2011), flat/Material
system (~2015), SaaS dark bento (~2021), undirected AI default,
over-correction (cream/serif/terracotta), and directed modern. Axis A asks:
*what does each era's default do to the same content, and what does it cost
the user?* It is about taste, defaults, and convergence. No agent composes
anything here.

**Axis B — generative-UI control model (next builds).** The same statement
delivered through controlled components (agent picks from your components),
declarative catalog (A2UI / json-render: agent describes UI against a
host-approved catalog), and open-ended iframe app (MCP Apps). Axis B asks:
*who decides what the screen looks like, and what are they allowed to use?*
It is about trust, brand control, and platform.

Conflating them produces the classic muddled demo: "look, the A2UI version
is prettier" when the prettiness came from a better skin, not the protocol.
Sequence: Axis A first (cheap, static, makes the convergence argument
visible), then Axis B reusing this statement, ideally rendering the
directed-modern skin through each control model so the only variable is
who composed it. The existing A2UI dashboard comparison already proves the
declarative mechanism; Axis B generalises it across control models.

## Scoring

Each render scored with the
[Composed or Converged? rubric](../../docs/rubric.md): Look dimensions
1–8 for Axis A; Fit dimensions 9–14 join for Axis B. Blind protocol:
strip era labels, randomise order, five-second screenshot pass, then task
pass on the live page.
