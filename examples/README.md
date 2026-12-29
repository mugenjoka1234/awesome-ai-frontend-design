# Examples

Five locked samples, built several ways, so the comparison is about the
approach rather than the content. Why these, and what other front-end types
exist: [docs/sample-types.md](../docs/sample-types.md). In short: dashboard
tests decide, AI chat tests delegate/approve, product story tests desire,
mobile app tests habit/identity, personal site tests identity/credibility.
One sample alone over-claims.

**Example 0 — [Era gallery](era-gallery/).** The locked
[sample statement](era-gallery/SAMPLE-STATEMENT.md) — a small-business
morning briefing with one approve/edit/reject decision — rendered in six
design eras, from skeuomorphic texture to the undirected AI default to
directed modern. Axis A (skin/defaults).

**Example 1 — [Product story](product-story/).** The locked
[sample statement](product-story/SAMPLE-STATEMENT.md) — fictional Northlight
Buds earbuds, $149, three features with real numbers, one configure-and-buy
decision — rendered in the same six eras. The AI default's home turf, which
makes it the harder test of the convergence claim.

**Example 2 — [AI chat](ai-chat/).** The same Devon decision as Example 0,
handled conversationally: "What needs me this morning?" Six chat treatments,
from 2011 messenger bubbles to a directed approval surface in the thread.
Same statement, different surface — so surface is the only variable.

**Example 3 — [Mobile app](mobile-app/).** Fictional photo app Framely:
six locked posts, stories, like/save/create/profile tasks, six era
treatments inside a phone frame.

**Example 4 — [Site eras](site-eras/).** The locked
[sample statement](site-eras/SAMPLE-STATEMENT.md) — a real personal
homepage: hero, four scoped stats, three projects — rendered in ten
eras: the same six as the other samples, plus four earlier ones (1995
early HTML, 2000 portal tables, 2005 Web 2.0 gloss, 2008 early mobile).
The only sample with real content, and the one where a converged
template does the most damage: the thing being sold is a specific person's
credibility. Screenshots in [site-eras/screenshots/](site-eras/screenshots/).

**Axis B — [Control models](control-models/).** The Devon statement in the
directed skin through three control models — controlled components,
declarative A2UI-style catalog (scripted stream, labelled), sandboxed
mini-app — each with a payload inspector. Who composes, what they may use,
where the trust boundary sits.

**Specialist iteration — [specialist-iteration/](specialist-iteration/).**
Checkpoint ladder on all five samples: undirected default → directed →
Nova + Sam specialist critique and revised render (same locked content) →
five persona raters blind-score directed vs specialist. Result: +1 median
on dashboard/product/mobile/site, 0 on chat (22/24 ceiling; removing
redundant checks traded designer approval for owner/consumer trust).
Same-model personas throughout — directional, not human evidence.

Blind scoring: first pass (structure packs)
[BLIND-SCORES-2026-12-28.md](BLIND-SCORES-2026-12-28.md); screenshot pass
all four samples + control models
[BLIND-SCORES-SCREENSHOTS-2026-12-28.md](BLIND-SCORES-SCREENSHOTS-2026-12-28.md),
screenshots in [screenshots/](screenshots/) under blind IDs.

**The original brief:** "Plan a 3-day Lisbon trip under €900 — flights, hotel, day plan — and let me approve the booking." It exercises comparison, forms, a budget, a map/chart moment and an approval surface, which is most of what generative UI has to handle. The dashboard statement above supersedes it for the first builds because the demo, data and A2UI comparison already exist; the Lisbon brief remains a good second use case.

| # | Approach | What it proves | Status |
|---|---|---|---|
| 1 | Fixed UI + chat sidebar | The quality ceiling, and what it costs to build by hand | Planned |
| 2 | A2UI, small custom catalog, message inspector | Brand, trust and portability; same payload, two themes | Planned (builds on an earlier dashboard A2UI prototype) |
| 3 | CopilotKit / AG-UI controlled components | Shared state (budget slider updates the agent) and approval pauses | Planned |
| 4 | MCP Apps widget in a mock host | Bespoke freedom vs host chrome and accessibility cost | Planned |
| 5 | Model-generated code, undirected vs `DESIGN.md`-directed | Convergence, and what direction actually changes | Planned |
| 6 | json-render | Framework vs protocol, against the A2UI version | Planned |

Rules for every example: same data, same tasks, scored with the [rubric](../docs/rubric.md), prompts/catalogs/payloads published. The inspector view — what the agent actually sent — is part of the exhibit, not a debug extra.
