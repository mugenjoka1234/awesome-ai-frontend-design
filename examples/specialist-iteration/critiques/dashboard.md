# Dashboard — Nova + Sam critique of directed (18/24 `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`)

Method credit: Nova (AI Interaction Designer) + Sam (UX Lead) persona pass, same underlying model family as the builders and raters — directional, not independent human review `[internal::file] ~/workspace/ai-pm-factory/bundle/agents/nova.md, sam.md`. Locked content unchanged; only order, chrome, and affordance legibility change. Behavioural claims are `[hypothesis]` unless tagged otherwise; validation would be human task testing.

Usage moment (Sam): Devon, 6:30 AM, before opening, one decision. Alerts before analytics.

## Top failures
1. **Verdict is a badge, decision is last.** Stats and two bullet issues precede the risk box, so the one thing that needs Devon is the fourth thing read. Sam: action-required before passive data `[hypothesis]`.
2. **`Edit…` is opaque.** The locked options (24 hours / until restock) and undo are invisible until clicked — recovery (Fit 12) scores on faith.
3. **Equal-weight bullets.** Late orders and the Walmart outage read as footnotes to revenue, with no label separating them from the decision.
4. **Reject is styled as danger** (red outline), steering by colour rather than consequence; the consequence sentence already does that job.
5. Channel split wraps mid-phrase (`11 web · 2 Amazon · / 1 eBay`), breaking the stat row's rhythm.

## Exact changes applied
- Order: header → decision box → "Also before opening" alert rows → overnight stats strip → provenance beside the stats it supports.
- Under the actions, one hint line: Edit means 24 hours or until restock; undo after deciding. Button renamed `Edit pause…`.
- Issues become labelled alert rows with a left rule, not bullets.
- Reject de-escalated to ink outline; red reserved for the risk line only.
- Split stat set smaller so it holds one line; stats demoted in size (they are context, not the decision).
