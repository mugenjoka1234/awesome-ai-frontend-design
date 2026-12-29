# Product story — Nova + Sam critique of directed (20/24 `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`)

Method credit: Nova (AI Interaction Designer) + Sam (UX Lead) persona pass, same underlying model family as the builders and raters — directional, not independent human review `[internal::file] ~/workspace/ai-pm-factory/bundle/agents/nova.md, sam.md`. Locked content unchanged; only order, chrome, and affordance legibility change. Behavioural claims are `[hypothesis]` unless tagged otherwise; validation would be human task testing.

Usage moment (Sam): a visitor deciding in one scroll, likely on a phone, thumb on the buy action.

## Top failures
1. **The product is the smallest thing in the hero.** Pale CSS buds at left, headline doing all the work; desire surfaces need the object large `[hypothesis]`.
2. **Colour choice exists only at the very bottom**, so the hero Buy commits before the one configuration decision is visible. Buy label doesn't name the colour being bought.
3. **Spec strip duplicates** the three sections below it (32 h / 28 dB / 10 min / 45 days stated twice) — chrome, not information.
4. Delivery/returns (the risk-reducers) appear only in the final section, far from the first Buy.
5. Feature sections are mostly empty vertical space; the page reads longer than its content.

## Exact changes applied
- Hero becomes two columns: claim + colour selector + Buy (label names colour: "Buy Fog — $149") + delivery/returns line left; product visual enlarged right. Colour state syncs with the configure section (same radio group name, one state).
- Spec strip removed.
- Feature section padding tightened; numbers stay the section.
- Configure swatches enlarged with a selected ring (`:has(:checked)`), Buy label names colour there too.
- No sticky buy bar: it cannot be judged honestly from a full-page screenshot, so it is excluded rather than faked.

## Iteration 2 (clear failure in v1 render)
V1 screenshot: product scaled 1.45× clipped the right bud at the frame edge, and the hero Fog pill did not show selected — two radio groups sharing `name="colour"` cannot both hold `checked`, so the browser kept only the configure one. Fixes: scale 1.12×, hero headline capped smaller, hero radios renamed `colour-hero` with the same change handler syncing the one `colour` state. Re-shot before scoring; v1 scores discarded, not averaged.
