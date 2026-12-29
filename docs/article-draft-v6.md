# Approaching Front End in the AI Era

*DRAFT FOR APPROVAL — v6, local only, not published. Pranay's voice, for his site. Framework status checked Dec 2026; this field moves quarterly. Figure placeholders are filled by the preview build.*

I built my personal site with a lot of AI help and sent it to a friend who leads engineering teams. The content was fine. The site looked dated, AI-generated, and undersold the work.

So instead of just fixing it, I rebuilt the same homepage six ways — same words, same work, six design systems. The argument of this piece is visible in the strip.

**2011, skeuomorphic.** Texture, gloss, buttons that look pressable because they imitate physical ones. It optimised for teaching: touch was new, nobody had a manual, so the interface borrowed the physical world. The cost was weight — heavy assets, metaphors that date, a page dressed as an object. Costume now; once the kindest option available.

![site-2011-skeuomorphic](site-2011-skeuomorphic)

**2015, flat system.** Typography first, solid colour, a grid, components that repeat cleanly. It optimised for scale: one layout across every screen, built by large teams without drifting. The cost was sameness, and lost affordance — when everything is flat, what is clickable stops being obvious. Clear, competent, interchangeable with ten thousand others. That was, for a while, the point.

![site-2015-flat](site-2015-flat)

**2021, SaaS dark.** Near-black, hairline borders, grey type ramp, luminous gradient, bento cards. It optimised for signalling: *serious developer tool, well funded, fast*. Then the signal detached from the substance — any product could rent the look, so it stopped certifying anything. On a personal site it borrows a company's voice to describe a person.

![site-2021-saas-dark](site-2021-saas-dark)

**The AI default.** Ask a model for a homepage with no direction: Inter, indigo-to-purple gradient, announcement pill, centred hero, three cards, a sparkle where a decision should be. It optimised for nothing in particular — the average of the eras above, sampled at their most probable. It undersells because it could belong to anyone. A visitor learns a competent page was generated, and nothing about whose page it is.

![site-ai-default](site-ai-default)

**Cream over-correction.** Warm off-white, editorial serif, terracotta. It optimised for *not looking like the default* — briefly, until everyone fleeing purple arrives at the same warm room. Anthropic's own design skill already lists it as a cliché. Calmer, more authored. But a reaction is not a direction; it says what I am not, not what the work is.

![site-2026-cream](site-2026-cream)

**Directed, current.** The version I shipped, after writing the direction down: what the page must prove, in what order, what type and colour carry that, what gets cut. Nothing exotic. The difference is not talent or tooling — the decisions are mine, stated, and checkable against the page.

![site-directed](site-directed)

The short answer, before the technical tour: humans converged first. Forty years of interface design narrowed, era by era, into a competent default — and then we trained models on the convergence. Undirected, a model samples the average. Anthropic's Applied AI team calls it [*distributional convergence*](https://claude.com/blog/improving-frontend-design-through-skills): safe choices dominate the training data, so the model "samples from this high-probability center" — in their words, "Inter fonts, purple gradients on white backgrounds, and minimal animations." My site didn't look AI-generated because a model touched it, but because nobody had made the decisions that make a page feel like *someone's*. The fix is direction, written down. As agents compose screens at runtime, a second question opens: who designs the screen, and what may they use? The frameworks disagree — that is where the interesting product decisions now live.

## From green text to the average interface

To see why the average looks the way it does, you have to start before the web.

**Text was the interface (to ~1990).** Mainframes and terminals offered green or amber characters on black, function keys, and forms you navigated by tab. There was *layout as information*: alignment, grouping, fitting a job onto one screen. Every dense dashboard since is negotiating with that discipline.

**Documents, then tables (1991–1999).** Early HTML was for documents: headings, paragraphs, links, grey backgrounds, blue underlined text. Designers abused what existed — nested tables, spacer GIFs, image maps. The constraint was the aesthetic. CSS and the web-standards movement argued structure and presentation should separate. It won slowly.

**Flash and the portal wars (1999–2006).** Flash let designers ignore HTML: animation, custom type, sites as movies — unsearchable, inaccessible, heavy. Freedom purchased by leaving the platform. Portals converged on dense, link-stuffed homepages; every pixel had a stakeholder.

**Web 2.0 gloss (2004–2010).** Broadband and Ajax: rounded corners, gradients, reflections, big friendly type, the "beta" badge. Gloss signalled modernity, so gloss spread.

**The phone teaches touch (2007–2013).** The iPhone had no manual, so interfaces borrowed the physical world: leather calendars, linen backgrounds, wooden bookshelves, glossy buttons. Skeuomorphism was pedagogy — the 2011 homepage above. It worked, then became baggage: heavy assets, dated metaphors, screens that fought the next idea.

**Flat, responsive, systems (2010–2018).** Responsive design (2010) said one layout must adapt to every screen. Metro and iOS 7 (2013) stripped the texture; NN/g later showed flat stripped some affordance cues too. Material Design (2014) turned flatness into a *system* — grid, spacing, elevation, tokens — and Figma (2016) made it collaborative. Consistency rose; distinctiveness fell. Components, by design, repeat.

**The SaaS look (2019–2022).** Stripe's animated gradient set a template; Linear, Vercel and Raycast put the glow on near-black — hairline borders, Inter, bento grids, keyboard shortcuts as seriousness. Glassmorphism was named in November 2020. Counter-styles each started as reaction and became template. By 2022 a competent landing page had a shape you could recite: announcement pill, centred hero, two buttons, logo row, three cards, pricing, gradient call to action. Humans converged first.

**The model averages it (2023–now).** Ask a model for a page with no direction and it samples the centre of everything above — the fourth homepage in the strip. Tailwind's creator Adam Wathan [apologised in August 2025](https://promptplay.io/guides/ai-slop-website) for making every Tailwind UI button `bg-indigo-500` five years earlier, "leading to every AI generated UI on earth also being indigo." OpenAI's own frontend guidance now warns against the same centre from the other side — no default font stacks, "no purple bias or dark mode bias," no cards by default ([OpenAI developer docs](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.3-codex)). The tells are catalogued in detail by practitioners: indigo buttons with no brand reason, glow orbs, emoji in rounded-square tiles, a sparkle on every AI feature, vacuous copy — *Elevate, Supercharge, Unleash* — and motion that communicates no state ([Finley, *LLM UI Smells*](https://www.developersdigest.tech/blog/llm-ui-smells-avoid-ai-slop-2026); [Damoah, *How to Spot AI Slop in Design*](https://mikol.design/blog/how-to-spot-ai-slop-in-design/)). Two counterweights. HTTP Archive's Web Almanac found indigo "AI colours" on only about 2% of Tailwind root pages — the stereotype lives in demos, not the whole web ([LLM Design Arena](https://llmdesignarena.com/guides/why-ai-websites-look-the-same)). And tells rotate: cream/serif/terracotta is already a listed cliché. The smell is the default, not the style. What's next — Liquid Glass, Material 3 Expressive, agent-composed surfaces — a model will eventually average too.

## What good looks like instead

The admired AI products mostly refuse a chat box bolted onto everything. Work that persists gets a **canvas or artifact** beside the chat — chat holds intent, canvas holds the work ([Designify on Artifacts and Canvas UX](https://designify.design/blog/ai-canvas-ux); note the reported ChatGPT Canvas phase-out in May 2026 rests on [one secondary source](https://softwired.com.au/post/ai-artefacts-canvases-pages-explained) — unverified). Claims carry **citations next to them**, the way Perplexity treats sources as trust architecture ([925 Studios teardown](https://www.925studios.co/blog/perplexity-design-breakdown)). Anything with side effects gets an **approval surface** before it happens, with edit and undo in place. Streaming shows **state** — searching, reading, writing — not just tokens. Granola captures meetings ambiently, notepad-first, no bot in the call ([Granola](https://www.granola.ai/ai-note-taker), vendor claim). Linear and Raycast make the **command palette** the front door, AI as one command among many ([Setproduct's palette anatomy](https://www.setproduct.com/blog/command-palette-ui-design-guide)). Underneath: Microsoft's Guidelines for Human-AI Interaction (CHI 2019), Google's People + AI Guidebook, and NN/g's "less chat, more answer" — specific copy and real screenshots now read as credibility.

Taylor Finley's one-rule antidote is the line I keep returning to: the **motivated move**. Every flourish must orient the user, communicate real state, or reduce friction. Otherwise delete it.

## What the examples taught me

One sample lies, so I built four products six ways each — content locked, same six eras: a dashboard tests *deciding*, a chat *delegating*, a product page *wanting*, a mobile app what survives the fiftieth open. Five raters scored screenshots blind. Plainly: AI personas, not humans — directional, not proof. The pattern is still hard to argue with.

![Dashboard directed vs AI default](dashboard-directed-vs-ai-default)

![Chat directed vs AI default](chat-directed-vs-ai-default)

![Product directed vs AI default](product-directed-vs-ai-default)

![Mobile directed vs AI default](mobile-directed-vs-ai-default)

Directed won all four. The AI default came last on all four, trust 0 against 2 everywhere. But *how* it fails is the lesson. On the dashboard it dresses a stock problem like a marketing page — "supercharge" copy over a decision that costs real money. In chat, a wall of cheerful text buries the decision: a failure of delegation, not decoration. On the product page it's competent and unmemorable — its home turf, which is exactly the problem. In the mobile app, gradient chips and sparkle badges hide the like and save buttons. Genre competence, zero authorship.

Two surprises. Cream-and-serif finished second everywhere in screenshots — calm type photographs well; surviving urgency is another question, hence rubric scores for look and fit separately. Historical eras compressed into a middle band: answers once, costumes now. Direction paid most in chat — the directed chat scored highest of anything I built, nothing exotic: state not tokens, provenance next to the number, approval next to the risk.

## The new things, and how they work

Underneath sits the structural question: when an agent composes the screen at runtime, who decides what it looks like, and what may they use? Late 2026, three answers — a framing [CopilotKit](https://github.com/CopilotKit/generative-ui) popularised.

**Controlled.** You pre-build components; the agent chooses one and fills in data. Brand and accessibility are yours. It cannot invent a layout — the point, or the limitation.

![control-controlled](control-controlled)

**Declarative.** The agent emits a data description constrained to a catalog you approved; your app renders it natively. No code crosses the wire. Designing the catalog is real product work, and a basic catalog looks generic through any protocol.

![control-declarative](control-declarative)

**Open-ended.** A full mini-app in a sandboxed iframe. Maximum visual freedom, maximum accessibility burden, usually someone else's distribution.

![control-open-ended](control-open-ended)

Underneath sits [AG-UI](https://www.copilotkit.ai/blog/ag-ui-protocol-bridging-agents-to-any-front-end), often miscategorised: the runtime event pipe — typed events, shared-state patches, human-in-the-loop pauses — not a UI format.

The frameworks, with status dated because this field moves quarterly. **[A2UI](https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences)** (Google, declarative) streams JSON naming components from your catalog; 1.0 in November 2026, renderers across React, Angular, Lit, Flutter and SwiftUI, Apache 2.0. **[json-render](https://github.com/vercel-labs/json-render)** (Vercel Labs, January 2026) is the same catalog idea as a JavaScript framework, not a cross-platform protocol — pragmatic if JS-only, pre-1.0. **[CopilotKit + AG-UI](https://github.com/copilotkit/copilotkit)** (AG-UI 1.0, September 2026) is the batteries-included stack for putting an existing agent in front of users; watch the commercial layer and single-company gravity. **Vercel's AI SDK** renders tool-call results through your React components; note it paused the RSC/`streamUI` path, so older tutorials mislead. **[assistant-ui](https://github.com/assistant-ui/assistant-ui)** is controlled chat primitives — streaming, autoscroll, accessibility handled, you own the pixels. **[MCP Apps](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/)**, including [OpenAI's Apps SDK](https://developers.openai.com/plugins/build/chatgpt-ui), is the open-ended model inside Claude, ChatGPT and VS Code; first official MCP extension, stable January 2026, accessibility entirely the widget author's problem. **[Thesys C1](https://docs.thesys.dev/legacy/guides/rendering-ui)** demos beautifully, but a proprietary API and DSL with docs under `/legacy/` — I couldn't verify its direction; verify before betting. And **[Tambo](https://github.com/tambo-ai/tambo)** shut its cloud on 31 October 2026 and archived the repo. Vendor survival is a design constraint, not a footnote.

## What we chose, how, and why

I built the same briefing through all three models, same skin, with an inspector showing what crossed the boundary. In the declarative version, one message asks for raw HTML — a sponsored button the agent invented. The host refuses it, in the open, because it isn't in the catalog. That refusal was the highest-scoring moment in the exercise. All three were equally safe by construction; the one that *showed* its boundary scored highest. **The catalog is the trust boundary, not the prompt.**

It's why A2UI is the one I prototyped earlier — when third-party agents compose inside your product, brand, trust and native feel staying with the host is structural. But the honest guide is conditional. **By surface:** chat in your product points controlled; a dashboard wants controlled components plus shared state, or declarative when layout genuinely varies; inside someone else's assistant, MCP Apps, because distribution is the point; agent-composed consumer screens point declarative — A2UI cross-platform, json-render JS-only. **By trust:** untrusted agents or regulated actions mean catalog or controlled components, approval gates, never model-generated code in your origin; a trusted first-party visualisation can have its iframe. **By team:** React shipping now, AI SDK with assistant-ui; LangGraph already, its [front-end patterns](https://docs.langchain.com/oss/python/langchain/frontend/overview) or AG-UI; multi-platform or partner agents, A2UI; no front-end team, CopilotKit or MCP Apps. And by demo honesty: app builders and hosted APIs win demos — don't confuse demo speed with platform safety.

## Build time is the other half

At build time, Lovable, Bolt, v0 and Replit export real code — roughly $20–30 a month entry, late 2026 ([comparison](https://aibotradar.com/guides/ai-coding/lovable-vs-bolt-vs-v0-vs-replit/)) — all defaulting to the same shadcn-flavoured look unless directed. Part of the answer, not the answer. Stitch answers "what could it look like?", Figma Make "how would it work?" ([comparison](https://www.inspireca.design/blog/google-stitch-vs-figma-make-which-is-better)).

The distinctive stack has converged too. **Copy-in components you own** — [shadcn/ui](https://vibecode.fun/learn/shadcn-ui-for-ai-builders), now on Base UI by default since July 2026, with registries and an MCP server so agents install real components instead of inventing them; Radix, Base UI and React Aria as the accessibility floor; Tailwind tokens, with the warning that its palette defaults are where the purple came from. **A design skill** encoding direction: Anthropic's [`frontend-design`](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design), [Impeccable](https://github.com/pbakaus/impeccable) with its detector rules for AI tells, [Taste Skill](https://github.com/Leonxlnx/taste-skill), [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — each a large open-source repo by December 2026 (star counts are dated snapshots; check before quoting). **A `DESIGN.md` contract** the agent reads — Google Labs open-sourced the format ([design.md](https://github.com/google-labs-code/design.md)) — with semantic colour roles, type roles, and defaults explicitly banned. **Reference screenshots, not adjectives**: Mobbin for pattern truth, Godly for direction, each reference annotated with *why*. And a **screenshot-critique loop**: the agent renders, audits against the contract and the tell list, iterates. As Lenny's conversation with OpenAI's Codex lead put it, implementation is abundant; taste and curation are scarce ([Lenny's Newsletter](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review)).

Practically: decide type, colour, density and radius before prompting, in a file. References, not "premium." Motivated-move test on every flourish. Real copy and numbers early — placeholder content produces placeholder structure. Screenshot, critique, iterate. A few hundred tokens of direction beat a bigger model: Anthropic's finding, and mine.

## The rubric, and the repo

To make the argument reusable I wrote it down as a rubric — *Composed or Converged?* Eight look dimensions (type voice, colour conviction, layout authorship, chrome honesty, copy specificity, icon system, motion intent, craft floor) and six fit dimensions (surface match, control model, provenance, editability, streaming legibility, brand portability), each scored 0 default, 1 directed, 2 distinctive and justified. The point isn't the total; it's forcing the conversation about *which* decisions were made. Run it blind, with an undirected control, and report disagreement, not just the mean.

Everything is public and meant to be argued with: history, homepage and four products in six eras, control-model demos, blind scores, framework comparison, rubric.

- Repo: https://github.com/mugenjoka1234/awesome-ai-frontend-design
- Research wiki: https://github.com/mugenjoka1234/ai-research-wiki

An awesome-list in the old sense: curated, opinionated, open to contributions. Defaults rotate; one framework shut down mid-research. The next convergence is forming — tasteful, copied by everyone, then averaged.

## Back to my site

The homepage I shipped is not a seventh style. It is the directed column of the strip, and it got there by keeping and rejecting on purpose. From 2011 I kept the lesson that a first-time visitor needs orientation, and rejected the costume. From 2015, typographic clarity and a real grid; not the interchangeability. From 2021, restraint and density where the work is dense; not the borrowed company voice. From the AI default, nothing except the warning — competence with no author is the failure mode, not a starting point. From cream, the calm; not the idea that calm alone is a position. What remains is a page that tries to prove specific things about specific work, in an order I chose, with every flourish passing the motivated-move test or getting cut.

My friend was right about the site. He was also pointing at the most interesting design question of the next few years. When anyone can generate a competent interface, competence stops being the signal.

Decisions are.

## Sources

Primary and practitioner sources cited above, checked December 2026. Star counts and pricing are dated snapshots — re-check before quoting.

- Anthropic Applied AI, [*Improving frontend design through Skills*](https://claude.com/blog/improving-frontend-design-through-skills), Nov 2025 — distributional convergence.
- OpenAI, [frontend prompting guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.3-codex) — no purple/dark bias, design system first.
- Taylor Finley, [*LLM UI Smells and How to Avoid Them*](https://www.developersdigest.tech/blog/llm-ui-smells-avoid-ai-slop-2026), 2026 — the motivated-move rule.
- Michael Damoah, [*How to Spot AI Slop in Design*](https://mikol.design/blog/how-to-spot-ai-slop-in-design/), Oct 2026 — tell catalogue.
- LLM Design Arena, [*Why AI-generated websites look the same*](https://llmdesignarena.com/guides/why-ai-websites-look-the-same), 2026 — counts and Web Almanac counter-evidence.
- Google, [A2UI 1.0 announcement](https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences), Nov 2026; [component gallery](https://docs.cloud.google.com/gemini/enterprise/docs/a2ui-agents/a2ui-component-gallery-reference).
- MCP blog, [MCP Apps proposal](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/), Nov 2025; OpenAI, [Apps SDK UI docs](https://developers.openai.com/plugins/build/chatgpt-ui).
- CopilotKit, [AG-UI protocol](https://www.copilotkit.ai/blog/ag-ui-protocol-bridging-agents-to-any-front-end) and [generative-ui repo](https://github.com/CopilotKit/generative-ui).
- Vercel Labs, [json-render](https://github.com/vercel-labs/json-render); [assistant-ui](https://github.com/assistant-ui/assistant-ui); [Tambo](https://github.com/tambo-ai/tambo) (archived); [Thesys docs](https://docs.thesys.dev/legacy/guides/rendering-ui) (legacy path — unverified).
- Anthropic, [`frontend-design` skill](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design); [Impeccable](https://github.com/pbakaus/impeccable); [Taste Skill](https://github.com/Leonxlnx/taste-skill); [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill); Google Labs, [DESIGN.md](https://github.com/google-labs-code/design.md).
- Designify, [*Artifacts and Canvas UX*](https://designify.design/blog/ai-canvas-ux); 925 Studios, [Perplexity design breakdown](https://www.925studios.co/blog/perplexity-design-breakdown); Setproduct, [command palette guide](https://www.setproduct.com/blog/command-palette-ui-design-guide).
- a16z, [*How Generative AI Is Remaking UI/UX Design*](https://a16z.com/how-generative-ai-is-remaking-ui-ux-design/); Lenny's Newsletter, [Codex lead conversation](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review), Jun 2026.
- Unverified, flagged inline: ChatGPT Canvas phase-out (May 2026, [secondary source](https://softwired.com.au/post/ai-artefacts-canvases-pages-explained)); Thesys C1 current direction.
