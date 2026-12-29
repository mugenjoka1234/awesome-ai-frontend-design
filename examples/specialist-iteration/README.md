# Specialist iteration — does a Nova + Sam pass beat directed?

Checkpoint ladder experiment, 2026-12-28. For each concept:
(1) undirected AI default, (2) directed, (3) specialist pass — Nova (AI
Interaction Designer) + Sam (UX Lead) critique of the directed version
against the [rubric](../../docs/rubric.md), then a revised standalone render
applying only the critique's changes on the same locked content — and
(4) synthetic test: five persona raters blind-score directed vs
specialist-iterated screenshots (labels stripped, order randomised per
rater, /24 + trust + task check). Full scores in [SCORES.md](SCORES.md),
critiques in [critiques/](critiques/), before/after screenshots in
[screenshots/](screenshots/) (`<concept>-default/directed/specialist.png`),
variants in `<concept>/index.html`, re-shoot with `node
examples/specialist-iteration/shoot.js` from the repo root.

**Method credit, honestly:** Nova, Sam, the builders, and the raters are
persona passes on the same underlying model family. This measures whether
a structured specialist critique moves the rubric, not whether humans
prefer the result. Deltas of +1 are inside rater spread.

## Results, one card per concept

**Dashboard (Devon briefing) — 7 → 18 → 19/24.** Specialist change:
decision box first, "Also before opening" alert rows, stats demoted to a
strip, Edit options + undo stated under the actions, Reject de-escalated.
Task check improved most (Edit/undo findable 2/5 → 5/5).

**AI chat — 7 → 22 → 22/24.** Specialist change: checks collapsed to one
line, Replay chrome removed, approval card moved beside the verdict,
provenance stated twice instead of three times. No median gain: designer
+1, owner/consumer trust down. Directed's redundancy was load-bearing for
non-designers — the clearest finding in the set.

**Product story (Northlight Buds) — 6 → 20 → 21/24.** Specialist change:
hero two-column with larger product, colour selector + colour-named Buy in
the hero, delivery/returns beside first Buy, duplicate spec strip removed.
V1 clipped the product and lost the selected colour state; fixed and
re-shot before scoring.

**Mobile app (Framely) — 4 → 18 → 19/24.** Specialist change: 16/10 tile
so the second post peeks, smaller stories with fade, gesture hint and tile
label removed. Scroll affordance 1/5 → 5/5; unseen-story legibility
unchanged (3/5 both) — not fixed, not claimed.

**Personal site — directed 17 → specialist 18/24** (no prior blind score;
default screenshot exists unscored). Specialist change: exhibit labels
("HOMEPAGE · HERO + PROOF + WORK", "PROJECT 1 OF 3") removed, stats before
CTAs, accent to the statement's teal, qualifiers legible, projects as
editorial rows.

## Verdict

A specialist pass on the same model family is a polish step, not a
re-decision: +1 median on four concepts, 0 at ceiling, gains in task
legibility rather than look or voice. It earns its keep where directed
buried the decision or the configuration (dashboard, product, mobile
scroll) and can actively trade trust away where it removes reassurance
(chat). Evidence, not theatre: none of these deltas would survive a claim
stronger than "directionally better, to synthetic raters." Next step is
human raters with a task pass, as with the earlier passes.
