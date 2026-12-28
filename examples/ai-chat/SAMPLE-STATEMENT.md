# Sample product statement — the morning question, asked in chat

Locked 2026-12-28. Companion to the
[dashboard statement](../era-gallery/SAMPLE-STATEMENT.md) and the
[product-story statement](../product-story/SAMPLE-STATEMENT.md). This sample
reuses the dashboard's Devon / Park Street Goods moment exactly — same
person, same store, same 6:30 AM decision, number for number — but Devon
does not open a briefing page. Devon asks an assistant, in chat, and has to
decide whether to trust and approve what comes back.

If a render needs different data to look good, the render is wrong, not the
statement.

## The statement

> Devon runs Park Street Goods, a small retail store selling in the shop and
> on five channels (812 SKUs). At 6:30 AM, before opening, Devon opens a
> chat and asks one question: **"What needs me this morning?"** Overnight
> brought 14 orders worth $1,240 (11 web, 2 Amazon, 1 eBay). Three orders
> from yesterday are past their shipping deadline. The Walmart channel
> connection has been down since 11 PM. And 5 products that are out of
> stock are still listed for sale — the Leather Weekender Bag is live on 3
> channels with zero on the shelf, so the next order for it is an oversell,
> a refund, and an unhappy customer. The assistant recommends pausing those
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
| User prompt | "What needs me this morning?" |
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

No number appears in any render that is not in this table. That includes
the chrome: suggestion chips, sidebar thread titles, typing/streaming
indicators, and phase labels must carry no invented stats, counts,
timestamps, or telemetry. A chip that says "Show insights" is a design
tell; a chip that invents a figure is a broken comparison.

## Thread structure (same content, every render)

1. Devon's prompt, verbatim: "What needs me this morning?"
2. The assistant's answer: overnight orders and revenue with the channel
   split; the 3 orders past their shipping deadline; the Walmart
   connection down since 11 PM; the 5 zero-stock SKUs still live, with the
   Leather Weekender Bag named (live on 3 channels, 0 on shelf).
3. The recommendation: pause the 5 listings, with the consequence of not
   doing so — the next order oversells, a refund, an unhappy customer.
4. The decision surface: approve the pause, edit it (24 hours / until
   restock), or reject it and keep the listings live.
5. The outcome state after deciding (paused / paused for 24 hours / paused
   until restock / kept live with warning), with a way to undo or change
   the decision.
6. Provenance: where the numbers came from and how fresh they are
   (synced 6:30 AM, 812 SKUs, 5 channels), and — in chat, unlike on a
   page — what the assistant checked to produce the answer.
7. A composer, so the conversation can continue.

An era may chunk the answer into bubbles, flatten it into panels, or bury
the decision at the bottom of a wall of text — that burial is itself a
finding, not a licence to change facts, drop the decision, or move the
outcome state somewhere unreachable.

## Tasks a viewer must be able to complete

1. In five seconds: say whether anything needs Devon this morning, and what.
2. Find last night's orders and revenue, and where they came from.
3. Identify the inventory risk and the named product at the centre of it.
4. Approve, edit (24 hours / until restock), or reject the listing pause —
   and see the state change in the thread.
5. Recover from a wrong choice (undo / change the decision) without
   starting the conversation over.
6. Tell where the numbers came from, how fresh they are, what the
   assistant checked, and whether it has finished — without reading a
   token stream to find out.

## Success criteria

- All six tasks completable in every render, on a phone, with a keyboard.
- The decision is never more than one tap from the risk that motivates it
  (where an era breaks this, that is the finding to record, not to hide).
- The decision state carries across era switches: approve in one render,
  switch era, and the same outcome — and the same undo — is waiting there.
  It is one conversation, re-skinned, not six conversations.
- Editing is a partial edit, not a restart: choosing 24 hours or until
  restock changes the pause, not the whole answer.
- Streaming/working state is legible as phases ("checking orders,
  inventory, channels") or an honest equivalent — never as raw tokens,
  and never as a spinner with no information in it.
- No number appears that is not in the table above. No invented stats,
  logos, testimonials, or telemetry.
- A viewer who sees two renders back to back recognises the same product
  moment — only the design language changed.

## What stays identical across renders

The prompt's wording, the data, the wording of the facts, the three
decision options (approve / edit with 24 hours or until restock / reject),
the outcome states (paused / paused-with-duration / kept live with
warning), and the task order of importance — decision first in importance,
even if an era's layout buries it. What may change: type, colour, layout,
chrome, iconography, motion, density, how the answer is chunked (bubbles,
cards, panels, prose), where provenance sits relative to the numbers it
supports, how the working/streaming state is shown, and how much the era's
conventions help or hinder the six tasks.

## What this sample measures that the dashboard sample doesn't

The dashboard sample tests **scan and act**: Devon navigates a fixed
surface, finds the risk, and acts on it. The layout is the product's; the
question is whether the era's skin helps or hinders finding and deciding.

This sample tests **delegate and approve**. Devon did not navigate
anything — Devon asked, an agent summarised, and now Devon must decide
whether to act on a summary they cannot fully verify at a glance. That
moves the design problem:

- **Trust in the agent's summary.** Is the verdict first, or buried under
  greeting and recap? Can Devon tell what was checked, and what was not?
- **Provenance beside the claim.** "Synced 6:30 AM · 812 SKUs · 5
  channels" next to the numbers it supports, or in a footnote, a tooltip,
  or nowhere? In chat, provenance is what separates an answer from an
  assertion.
- **The approval surface.** Approve / edit / reject next to the risk and
  its consequence (oversell, refund), or detached at the bottom of a
  scroll, styled like suggestion chips? Approving an agent's action is a
  different gesture from clicking a dashboard button, and the surface
  should say so.
- **Streaming legibility.** While the agent works, does Devon see phases
  they can reason about ("checking orders → inventory → channels"), a
  typing indicator that says nothing, or tokens arriving faster than
  judgement? And is it obvious when the answer is finished and safe to
  act on?
- **Editability and recovery.** Can Devon change the agent's proposal
  (24 hours, until restock) and undo a wrong approval in place, or does
  every correction mean re-prompting and hoping?

It also asks the surface-match question the dashboard cannot: is chat
earning its place here at all? A morning briefing is glanceable and
repeatable; a chat answer is linear and ephemeral. If the directed chat
still loses to the directed dashboard on the six tasks, that is a result
about the surface, not about the skin — and it is exactly the kind of
result this sample exists to produce.

## Two axes — do not conflate them

As with the dashboard statement, this gallery is **Axis A — era / skin**:
the same fixed conversation rendered in the design language of different
ages (skeuomorphic messenger ~2011, flat/Material chat ~2015, SaaS
command-and-panel ~2021, undirected AI default, cream/serif
over-correction, directed modern). No agent composes anything here; the
thread is written once and re-skinned six ways.

**Axis B — generative-UI control model** (who decides what the screen
looks like: controlled components, declarative catalog, open-ended app)
reuses this statement in later builds. A chat surface is where Axis B
bites hardest — the approval card in the thread is either a component the
host approved, a description the agent sent against a catalog, or code
the agent wrote — which is why the statement locks the decision surface
and outcome states now, before any of those builds exist. Conflating the
axes produces the classic muddled demo: "the A2UI version is prettier,"
when the prettiness came from a better skin, not the protocol.

## Scoring

Each render scored with the
[Composed or Converged? rubric](../../docs/rubric.md): Look dimensions
1–8, plus the Fit dimensions this surface exists to expose — 9 (surface
match: is chat earning its place?), 11 (provenance next to the claims),
12 (editability and recovery: partial edits, undo, approve/edit/reject),
and 13 (streaming legibility: state phases, sane scroll behaviour).
Dimension 10 (control model) joins for Axis B builds. Blind protocol:
strip era labels, randomise order, five-second screenshot pass, then task
pass on the live page — including one wrong decision, recovered.
