# Axis B — same briefing, three composers

One locked product moment, one skin, three answers to *who decides what the
screen looks like, and what are they allowed to use?*

## How to open

Open `index.html` in any browser — double-click it, or serve the folder with
any static server. It is a single self-contained file: no build step, no
network calls, no external assets. It works from `file://`, on a phone, and
with a keyboard (arrow keys move between models in the switcher).

## The statement

Every model renders the locked Devon statement from
[`../era-gallery/SAMPLE-STATEMENT.md`](../era-gallery/SAMPLE-STATEMENT.md),
word for word and number for number: Devon at Park Street Goods, 6:30 AM,
812 SKUs on 5 channels, 14 overnight orders worth $1,240 (11 web, 2 Amazon,
1 eBay), 3 orders past their shipping deadline, the Walmart connection down
since 11 PM, and 5 zero-stock listings still live — the Leather Weekender
Bag on 3 channels with 0 on the shelf. The decision is the same in all
three: approve pausing the 5 listings, edit it (24 hours, or until
restock), or reject it and keep them live, with undo. The choice carries
across models, because it is the same product moment.

All three use the directed-modern skin from the era gallery (Axis A). That
is deliberate: if the skins differed, you could not tell whether a
difference came from the design or from the control model. Here the only
variable is the composer. Background: [`../../docs/frameworks.md`](../../docs/frameworks.md).

## What each model proves

**Controlled** — a simulated agent emits two tool calls
(`show_briefing_card`, `show_decision_card`); the host renders its own
pre-built `BriefingCard` and `DecisionCard` components with the arguments
filled in. The inspector shows the tool-call JSON exactly, and appends the
tool result when Devon decides. Proves: the agent can choose and fill, but
cannot invent a layout — brand and accessibility stay entirely the host's,
and the ceiling is whatever components someone pre-built.

**Declarative** — a scripted stream of catalog JSON
(`createSurface` / `updateComponents` / `updateDataModel`, A2UI-style)
that you can step or play message by message. The host renderer maps the
four catalog types (`BriefingStack`, `BriefingCard`, `DecisionCard`,
`ContextLine`) to DOM and resolves data-model bindings. Message 6 asks for
a `RawHtml` component that is not in the catalog; the renderer rejects it
visibly and its markup never touches the page. Proves: the agent composes
layout, but only from parts the host approved — the catalog is the trust
boundary, and the refusal is the boundary working, not an error state.

**Open-ended** — a self-contained mini briefing app in an iframe with
`sandbox="allow-scripts"` (opaque origin, MCP Apps style), framed by host
chrome that states the consent terms. The host sends the briefing data in
via `postMessage`; the app sends approve / edit / reject / undo back; the
host accepts messages only from that frame and only in the expected shape,
and confirms the new state back in. The inspector logs every message in
both directions. Proves: maximum visual freedom, paid for with duplicated
skin code inside the frame, an accessibility burden that is now the app
author's, and a host that can frame and broker but not reach in.

Each model carries a caption — who composes, what they may use, trust
boundary, failure mode, choose when — and the inspector under the stage is
part of the exhibit: monospace, copyable, and showing exactly what crossed
the boundary in each model.

## Honest limits

- **Scripted, not a live model.** The controlled agent's tool calls and the
  declarative stream are fixed in the page. The declarative stream is
  labelled "scripted stream, real catalog shape": the message shapes follow
  the A2UI pattern, but no agent generated them and no A2UI renderer library
  is running — the renderer is ~40 lines written for this exhibit.
- **The iframe app is first-party here.** It ships in the same file via
  `srcdoc`, so the sandbox demonstrates the boundary mechanics, not a real
  third-party distribution or consent flow. The host's message validation
  (source frame + shape) is real, though.
- **One decision, one surface.** Real control-model trade-offs also show up
  in follow-ups that change shape, streaming latency, error recovery
  mid-stream, and catalog evolution across app versions. None of that is
  exercised here; the follow-up is where declarative composition earns its
  keep, and this exhibit only sets up that argument.
- **Copy is fixed.** In production, declarative and controlled copy is
  often model-authored even when components are constrained. Catalog
  constraints do not constrain wording; that needs its own evals.
- Fictional data only, from the public modern-dashboard-briefing-concepts
  demo. No real store, customer, or company data anywhere.

## Scoring notes

Score with the Fit dimensions (9–14) of
[`../../docs/rubric.md`](../../docs/rubric.md); Look dimensions 1–8 should
come out identical across the three models by construction — if they don't,
the skin leaked and the comparison is muddled.

- **9 Surface match** — is a briefing a chat surface at all? All three
  models here render a card surface; judge whether the control model, not
  the surface, is doing the work.
- **10 Control model** — the core question: is each model's trust level
  matched to a side-effecting decision (pausing live listings)? Note where
  the approval gate lives in each.
- **11 Provenance** — sync line and source note sit next to the numbers in
  all three; the inspector adds payload-level provenance. Check whether
  that survives in the iframe, where the host cannot enforce it.
- **12 Editability and recovery** — approve / edit (24 hours / until
  restock) / reject / undo in every model, state visible in host chrome
  even for the iframe. The declarative rejection is the graceful-wrongness
  test.
- **13 Streaming legibility** — only declarative streams; step it slowly
  and judge whether partial states (surface without components, card
  without decision) read as progress or as breakage. Reduced-motion
  visitors get step-only, no autoplay.
- **14 Brand portability** — controlled and declarative inherit the host
  skin for free; the iframe carries a hand-copied duplicate. Ask what
  happens to each under a rebrand or a different host theme, and how good
  the four-type catalog would look with a less directed skin behind it.

Blind protocol per the rubric: strip model labels, randomise order,
five-second screenshot pass, then a task pass on the live page — including
one error recovery (reject, then undo) in each model.
