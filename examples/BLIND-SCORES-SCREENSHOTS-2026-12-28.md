# Blind scores — screenshot pass, all four samples + control models, 2026-12-28

Five persona raters (small-business owner, product designer, frontend
engineer, non-technical consumer, PM) scored 27 variants from screenshots
only — stage crops, era/model labels stripped, order randomised per rater,
[Composed or Converged? rubric](../docs/rubric.md) Look 1–8, Fit 9–12
adapted per sample, each 0–2, plus trust. Screenshots in
[screenshots/](screenshots/) under blind IDs; key in
[screenshots/KEY.json](screenshots/KEY.json). Medians below; disagreement
(rater-total spread) reported, not averaged away.

**Method caveats, plainly:** raters are AI personas from the same model
family that built the galleries — directional, not human evidence, same
gap as the [first pass](BLIND-SCORES-2026-12-28.md). Screenshots are static:
motion (L7) and recovery (F12) score visible evidence only. One variant
(declarative control) was first captured with a renderer bug hiding the
briefing; it was fixed, re-shot, and re-scored by five fresh persona
raters — the broken scores were discarded, not averaged in.

## Dashboard — decide (median /24)

| Rank | Era | Look /16 | Fit /8 | Total | Trust | Spread |
|---|---|---|---|---|---|---|
| 1 | Directed modern | 11 | 7 | **18** | 2 | 3 |
| 2 | Over-correction (cream/serif) | 10 | 6 | **16** | 2 | 3 |
| 3 | Skeuomorphic ~2011 | 7 | 6 | **13** | 1 | 6 |
| 4 | Flat / Material ~2015 | 6 | 6 | **12** | 1 | 5 |
| 5 | SaaS dark ~2021 | 5 | 6 | **11** | 1 | 3 |
| 6 | Undirected AI default | 2 | 5 | **7** | 0 | 3 |

## AI chat — delegate / approve (median /24)

| Rank | Treatment | Look /16 | Fit /8 | Total | Trust | Spread |
|---|---|---|---|---|---|---|
| 1 | Directed modern | 14 | 8 | **22** | 2 | 1 |
| 2 | Over-correction (cream/serif) | 11 | 7 | **18** | 2 | 2 |
| 3 | Skeuomorphic messenger ~2011 | 7 | 7 | **14** | 1 | 5 |
| 3 | SaaS command + panel ~2021 | 7 | 7 | **14** | 1 | 3 |
| 5 | Flat Material chat ~2015 | 6 | 7 | **13** | 2 | 3 |
| 6 | Undirected AI default | 3 | 4 | **7** | 0 | 0 |

## Product story — desire (median /24)

| Rank | Era | Look /16 | Fit /8 | Total | Trust | Spread |
|---|---|---|---|---|---|---|
| 1 | Directed modern | 13 | 7 | **20** | 2 | 1 |
| 2 | Over-correction (cream/serif) | 12 | 5 | **17** | 2 | 2 |
| 3 | Skeuomorphic ~2011 | 7 | 5 | **12** | 1 | 3 |
| 3 | SaaS dark ~2021 | 7 | 5 | **12** | 1 | 3 |
| 3 | Flat / Material ~2015 | 7 | 5 | **12** | 1 | 3 |
| 6 | Undirected AI default | 2 | 4 | **6** | 0 | 3 |

## Mobile app — habit / identity (median /24)

| Rank | Era | Look /16 | Fit /8 | Total | Trust | Spread |
|---|---|---|---|---|---|---|
| 1 | Directed modern | 12 | 6 | **18** | 2 | 2 |
| 2 | Over-correction (cream/serif) | 11 | 6 | **17** | 2 | 1 |
| 3 | Skeuomorphic ~2011 | 7 | 5 | **12** | 1 | 2 |
| 4 | Flat ~2015 | 6 | 5 | **11** | 1 | 4 |
| 5 | Dark glass ~2021 | 6 | 5 | **11** | 1 | 2 |
| 6 | Undirected AI default | 2 | 2 | **4** | 0 | 2 |

## Control models — who composes (median /24, same directed skin)

| Rank | Model | Look /16 | Fit /8 | Total | Trust | Spread |
|---|---|---|---|---|---|---|
| 1 | Declarative (A2UI-style catalog) | 11 | 7 | **18** | 2 | 3 |
| 2 | Controlled (agent picks components) | 8 | 7 | **15** | 2 | 6 |
| 2 | Open-ended (sandboxed mini-app) | 8 | 7 | **15** | 2 | 4 |

Read this one carefully: the skin is identical, so Look differences are
really *chrome* differences — stream controls and the visible RawHtml
refusal made the declarative version read as more authored and more
honest, not prettier. Raters rewarded the boundary they could see.

## What flips, what doesn't

- **Directed wins all four samples; AI default is last on all four.**
  Trust median 2 vs 0 everywhere. The default's worst surface is mobile
  (4/24, Fit 2/8 — badges and sparkles actively obscure like/save), its
  least-bad is dashboard/chat (7/24 — the numbers still work under the
  hype). Convergence fails differently by surface, again.
- **Cream/serif is second everywhere in the screenshot pass** — stronger
  than the structure-pack pass suggested, including on the dashboard.
  Screenshots reward calm type; the urgency cost raters named in pass one
  is a task-pass finding, not a screenshot one. Both can be true; that's
  why the rubric has two passes.
- **The historical middle compresses.** Skeuo/flat/SaaS sit within two
  points of each other on product and mobile; disagreement spreads are
  widest there. Eras that were once answers now read as costumes.
- **Chat is where direction pays most** (22/24, spread 1 — the tightest
  agreement in the set): verdict first, checks visible, provenance beside
  numbers, approval in the thread. And where the default's wall of text
  is most obviously a failure of delegation, not decoration.
- **Control models: visible boundary beats invisible safety.** All three
  are equally safe by construction here; the one that *shows* its refusal
  scored highest. Inspector-as-exhibit is not a debug extra.

Next evidence step remains human raters with a task pass. These numbers
say the rubric discriminates and the mechanism claim survives four
surfaces; they do not say humans agree.
