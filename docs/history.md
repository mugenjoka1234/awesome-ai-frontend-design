# A short history of the default look

The point of this page: the "AI look" is not an AI invention. It's what happens when a model trained on a decade of converging design is asked to design without direction. To see that, you need the decade.

## Before flat: texture as meaning (to ~2013)

Skeuomorphism borrowed real-world materials — leather, felt, gloss — to teach people what touch interfaces did. It worked, then it became baggage: heavy assets, dated metaphors, screens that fought responsive layouts.

## Flat, then systems (2010–2018)

- **2010** — Responsive web design: one layout adapting to every screen. Fixed-width, texture-heavy pages stop making sense.
- **2010–2013** — Microsoft Metro, then iOS 7: typography first, solid colour, translucency instead of texture. Flat becomes the default. NN/g later showed flat stripped some affordance cues — people couldn't always tell what was clickable.
- **2014** — Google Material Design: flat surfaces plus meaningful shadow, elevation and motion physics. More importantly, design becomes a *system* — grid, spacing scale, states, tokens. Every large team builds one. Consistency improves; distinctiveness quietly narrows.
- **2016** — Figma makes design collaborative and browser-based; variable fonts arrive. Mobile passes desktop. The component becomes the unit of design.

## The SaaS look (2019–2022)

- Stripe's animated WebGL gradient (~2019) sets a marketing template: luminous colour field, bold sans, calm grid underneath.
- Linear, Vercel, Raycast put the glow on near-black: hairline borders, grey type ramps, Inter or similar, bento grids of product screenshots, keyboard shortcuts as a badge of seriousness. It borrows the code editor's clothes to signal precision.
- Glassmorphism is named in Nov 2020; mesh gradients, frosted cards and aurora washes spread through fintech and SaaS.
- In parallel, the counter-styles: brutalism and neo-brutalism (raw grids, hard borders), neumorphism (soft extruded surfaces, poor contrast), editorial/serif revivals. Each starts as a reaction and becomes a template.

By 2022 a competent SaaS landing page had a recognisable shape regardless of company: announcement pill, centred hero, two buttons, logo row, feature cards, pricing, gradient CTA. Humans converged first.

## The model averages it (2023–now)

Ask a model for a page with no design direction and it samples the centre of everything above. Anthropic calls this *distributional convergence*: "Inter fonts, purple gradients on white backgrounds, and minimal animations." Tailwind's creator has apologised for `bg-indigo-500` buttons seeding a generation of indigo AI interfaces. Preference training may add its own tilt: raters skimming outputs reward decorated screens over quiet functional ones.

The tells rotate as people react. The 2026 over-correction — warm cream, editorial serif, terracotta accent, monospace captions — is already listed as a cliché in Anthropic's own design skill. The smell is the default, not the style.

Counter-evidence worth keeping honest: HTTP Archive's Web Almanac found indigo/"AI colours" on only ~2% of Tailwind root pages. The stereotype is strongest in demos and vibe-coded landing pages, not the whole web. The mechanism is the durable claim; any specific colour is a snapshot.

## What AI actually changed

Three things are genuinely new, and they're the subject of the rest of this repo:

1. **Design decisions moved into prompts and files.** `DESIGN.md`, tokens, ban lists and reference screenshots are now design artifacts an agent reads. Taste becomes something you write down.
2. **The interface can be composed at runtime.** A2UI, json-render, AG-UI/CopilotKit and MCP Apps are different answers to "who decides what the screen looks like, and what are they allowed to use?" The catalog of allowed components becomes a design-system decision with trust consequences.
3. **Handmade became a signal.** As generated polish got cheap, NN/g and others note users reading human irregularity — real screenshots, specific copy, odd details — as credibility.

Platform design didn't stop meanwhile: Apple's Liquid Glass (2025) and Google's Material 3 Expressive push expressive motion and material back into the systems layer. The next default is probably already forming somewhere in that tension.

## Sources to start from

- Anthropic, *Improving frontend design through Skills* (Nov 2025) — distributional convergence.
- Taylor Finley, *LLM UI Smells and How to Avoid Them* — the motivated-move rule.
- Web Design Museum and Version Museum — screenshot archives, better than memory for what an era actually looked like.
- Material Design launch docs (2014); iOS 7 and Metro retrospectives; NN/g flat-design studies.
