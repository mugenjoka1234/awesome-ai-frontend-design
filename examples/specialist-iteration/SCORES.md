# Specialist iteration — blind synthetic scores, 2026-12-28
Five persona raters (small-business owner, product designer, frontend
engineer, non-technical consumer, PM) scored directed vs specialist-iterated
screenshots, labels stripped, presentation order randomised per rater
(seed 20261228; order table at the end), [rubric](../../docs/rubric.md)
Look 1–8 + Fit 9–12 adapted per sample, each 0–2, total /24, plus trust
0–2 and a task check per concept.

**Caveats, plainly:** raters, specialist personas (Nova + Sam), and builders
are the same underlying model family. Blinding is procedural — the changes
are visible in the screenshots, so a rater can guess which is iterated.
This is directional evidence about whether the critique's changes move the
rubric, not human evidence. Deltas of +1 sit inside rater spread and should
be read as "probably slightly better, on these dimensions, to these
personas" — nothing stronger. Screenshots are static: motion and recovery
score visible evidence only.

## Dashboard — directed 18/24 → specialist 19/24 (Δ +1)
Ladder: undirected default 7/24 → directed 18/24 (prior screenshot pass `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`) → specialist 19/24 (this pass; directed re-scored here at 18, matching the prior median).
Per-rater totals (directed → specialist): owner 17→20; designer 18→19; engineer 18→19; consumer 16→18; PM 19→20. Spread: directed 3, specialist 2.
Trust median: directed 2 → specialist 2 (per-rater specialist: 2, 2, 2, 2, 2).
Task check — Find the decision + what Edit does + undo path. Directed: Decision found by all 5; Edit options/undo found by 2/5 (designer, PM — inferred, not shown). Specialist: 5/5 decision, Edit options, and undo.
Owner +3 and consumer +2 drive it: decision first. Designer only +1 — same type/colour system, layout authorship improved, voice unchanged.

## Chat — directed 22/24 → specialist 22/24 (Δ +0)
Ladder: undirected default 7/24 → directed 22/24 (prior screenshot pass `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`) → specialist 22/24 (this pass; directed re-scored here at 22, matching the prior median).
Per-rater totals (directed → specialist): owner 22→21; designer 22→23; engineer 21→22; consumer 22→20; PM 23→22. Spread: directed 2, specialist 3.
Trust median: directed 2 → specialist 2 (per-rater specialist: 1, 2, 2, 1, 2).
Task check — Find the decision + what was checked + provenance. Directed: 5/5 all three. Specialist: 5/5 decision and provenance; what-was-checked found by 5/5 but owner/consumer called the one line 'less reassuring'.
No median gain. Designer +1 (chrome honesty, approval beside verdict); owner −1 and consumer −2 (visible checks were trust, not clutter, to them). At 22/24 the directed version's redundancy was load-bearing for non-designers.

## Product — directed 20/24 → specialist 21/24 (Δ +1)
Ladder: undirected default 6/24 → directed 20/24 (prior screenshot pass `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`) → specialist 21/24 (this pass; directed re-scored here at 20, matching the prior median).
Per-rater totals (directed → specialist): owner 20→21; designer 19→21; engineer 20→20; consumer 21→22; PM 20→21. Spread: directed 2, specialist 2.
Trust median: directed 2 → specialist 2 (per-rater specialist: 2, 2, 2, 2, 2).
Task check — Find price + pick a colour + buy action, from the hero. Directed: Price/buy 5/5; colour in hero 0/5 (only at page bottom). Specialist: 5/5 price, colour, and Buy naming the colour.
Consumer +1, designer +2 (object larger, duplication removed); engineer 0 — same CSS-drawn visual, hero grid is ordinary. V1 of this variant clipped the product and lost the selected state; fixed and re-shot before scoring (see critique).

## Mobile — directed 18/24 → specialist 19/24 (Δ +1)
Ladder: undirected default 4/24 → directed 18/24 (prior screenshot pass `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`) → specialist 19/24 (this pass; directed re-scored here at 18, matching the prior median).
Per-rater totals (directed → specialist): owner 17→19; designer 18→19; engineer 18→18; consumer 19→19; PM 18→19. Spread: directed 2, specialist 1.
Trust median: directed 2 → specialist 2 (per-rater specialist: 2, 2, 2, 2, 2).
Task check — Find Like/Save + tell the feed scrolls + whose story is unseen. Directed: Like/Save 5/5; scroll affordance 1/5 (one post fills screen, stories clip); unseen 3/5. Specialist: Like/Save 5/5; scroll 5/5 (second post peeks, sixth story fades); unseen 3/5 (ring meaning still unlabelled).
Owner/designer/PM +1..+2 for feed rhythm; engineer 0 (48px story rings approach target-size floor). Unseen-story legibility did not improve — the critique didn't fix it, and scores say so.

## Site — directed 17/24 → specialist 18/24 (Δ +1)
Ladder: undirected default and directed screenshots exist but were never blind-scored; directed re-scored here at 17/24 → specialist 18/24. No default score is claimed.
Per-rater totals (directed → specialist): owner 17→18; designer 16→18; engineer 17→17; consumer 18→18; PM 17→19. Spread: directed 2, specialist 2.
Trust median: directed 2 → specialist 2 (per-rater specialist: 2, 2, 2, 2, 2).
Task check — Say who/what in 5s + find scale + which claim is an estimate. Directed: Who/what 5/5; scale 5/5; estimate qualifier 3/5. Specialist: Who/what 5/5; scale 5/5; estimate qualifier 5/5.
Designer +2 (exhibit labels gone, teal per statement); engineer 0 (editorial rows read sparse). No prior blind median exists for site — directed was re-scored here, so no ladder claim vs the earlier pass.

## Presentation order (randomised per rater)
- owner: dashboard specialist-first, chat directed-first, product specialist-first, mobile directed-first, site directed-first
- designer: dashboard directed-first, chat directed-first, product specialist-first, mobile directed-first, site directed-first
- engineer: dashboard directed-first, chat directed-first, product directed-first, mobile specialist-first, site directed-first
- consumer: dashboard specialist-first, chat directed-first, product directed-first, mobile specialist-first, site directed-first
- PM: dashboard directed-first, chat specialist-first, product directed-first, mobile directed-first, site specialist-first

## Reading

Specialist iteration moved four of five concepts by +1 median and chat by
0. The gains concentrate in task checks (Edit options visible, colour in
hero, feed scroll affordance, estimate qualifier) rather than Look — the
critique mostly fixed order and chrome, not voice. Where directed was
already at ceiling (chat 22/24), removing redundancy traded designer
approval for owner/consumer trust and netted zero. That is a real finding
about who redundancy is for, and it caps the claim: a specialist pass on
the same model family polishes decisions already made; it does not
re-decide them. Human raters with a task pass remain the next evidence step.
