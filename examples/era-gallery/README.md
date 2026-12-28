# Example 0 — Era gallery: same briefing, six ages

Open `index.html` in any browser. No build, no network, no dependencies.
Keyboard: tab to the era switcher, arrow keys move between eras.

## What it is

One locked [sample statement](SAMPLE-STATEMENT.md) — Devon, Park Street
Goods, 6:30 AM, 14 orders / $1,240 overnight, 5 zero-stock listings still
live, one approve/edit/reject decision — rendered in six design languages:

1. **Texture (~2011)** — skeuomorphic materials teaching touch.
2. **Flat system (~2015)** — Material rules, consistency at scale.
3. **SaaS dark (~2021)** — Linear look: near-black, glow, bento.
4. **AI default (deliberate)** — undirected convergence: purple gradient,
   sparkles, emoji icons, generic cards. The control group.
5. **Over-correction (~2026)** — cream, serif, terracotta: fleeing era 4
   into this year's default.
6. **Directed modern** — verdict first, risk beside its decision,
   provenance beside numbers, one accent with a job.

Your decision carries across era switches. That is the point: same product
moment, same state, only the design language changes.

## What it proves

- The "AI look" is the last step of a decade of convergence, not a model
  invention. Eras 2 and 3 already look like siblings; era 4 averages them.
- Defaults have user costs you can point at: era 4 dresses an urgent stock
  decision as a marketing page; era 5 softens it; era 3 taxes it with
  dark-by-default. Era 6 is not prettier by magic — it is the only one
  where someone decided type, colour roles, and what to leave out.
- Taste claims become testable: six viewer tasks (in the statement),
  completable or not, per era.

## Scoring

Use [Composed or Converged?](../../docs/rubric.md), Look dimensions 1–8.
Blind protocol: screenshot each era with labels stripped, randomise,
five-second pass, then task pass on the live page. Include era 4 as the
undirected control and era 6 as the directed control; report median and
disagreement, not just the mean.

## Next builds, in order (Axis B: control models)

Same statement, directed skin, vary only who composes the UI:

1. **Controlled** — agent picks pre-built components (Vercel AI SDK tool
   parts or assistant-ui). Effort: ~1 day. Proves brand/a11y ceiling.
2. **Declarative** — A2UI small custom catalog + message inspector,
   extending the existing dashboard A2UI comparison; same payload in two
   themes. Effort: 1–2 days. Proves catalog-as-trust-boundary.
3. **Open-ended** — MCP Apps widget in a mock host. Effort: ~1 day.
   Proves bespoke freedom vs host chrome and accessibility cost.
4. **json-render** — same catalog idea, JS framework vs protocol.
   Effort: ~half day.
5. **Undirected vs directed generation** — model-generated code from the
   statement alone vs with a `DESIGN.md`. Effort: hours. This is era 4
   vs era 6, generated live instead of hand-built.

Do not conflate axes: era (skin) answers "what does the default do to the
content?"; control model answers "who decides, and what may they use?"
