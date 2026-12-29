# AI chat — Nova + Sam critique of directed (22/24 `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`)

Method credit: Nova (AI Interaction Designer) + Sam (UX Lead) persona pass, same underlying model family as the builders and raters — directional, not independent human review `[internal::file] ~/workspace/ai-pm-factory/bundle/agents/nova.md, sam.md`. Locked content unchanged; only order, chrome, and affordance legibility change. Behavioural claims are `[hypothesis]` unless tagged otherwise; validation would be human task testing.

Usage moment (Nova): Devon delegates, then must approve an agent action he cannot fully verify. Component type: BriefingView + approval card, not prose `[internal::file] bundle/agents/nova.md`.

## Top failures
1. **The check is stated four times** (phase line + three "— done" rows) and `Replay check` is exhibit chrome leaking into the product — no owner replays a check at 6:30 AM `[hypothesis]`.
2. **Provenance is pasted three times identically.** Repetition reads as boilerplate, which is the opposite of provenance-beside-the-claim; raters may stop reading it `[hypothesis]`.
3. **Approval is detached from verdict** by two cards. The verdict says pause; the buttons sit a screen-third later.
4. Highlight covers the whole verdict sentence, so nothing in it is emphasised.

## Exact changes applied
- Phases collapse to one line: "✓ Checked orders, inventory, channels" (streaming legibility kept as phases, stated once). Replay button removed.
- Order: verdict → risk + approval card → overnight / also-needs-attention cards.
- Provenance once in the approval card (beside the decision it supports) and once under the evidence cards; per-card copies removed.
- Highlight narrowed to "pause the 5 listings".

Risk, stated plainly: at 22/24 there is little headroom, and removing visible checks/provenance could *lower* trust scores. That is the experiment.
