# Approaching Front End in the AI Era

*DRAFT FOR APPROVAL — v7, local only, not published. Pranay's voice, for his site. Framework status checked Dec 2026; this field moves quarterly.*

I built my personal site with a lot of AI help and sent it to a friend who leads engineering teams. The content was fine. The site looked dated, AI-generated, and undersold the work.

So instead of just fixing it, I rebuilt the same homepage ten ways — same words, ten design systems, 1995 to now — and ran the same test on four other products. The short answer: humans converged first. Forty years of interface design narrowed, era by era, into a competent default, and then we trained models on the convergence. Undirected, a model samples the average. Anthropic's Applied AI team calls it [*distributional convergence*](https://claude.com/blog/improving-frontend-design-through-skills): safe choices dominate the training data, so the model "samples from this high-probability center" — "Inter fonts, purple gradients on white backgrounds, and minimal animations." My site didn't look AI-generated because a model touched it, but because nobody had made the decisions that make a page feel like *someone's*. At build time the fix is direction, written down, then checked. At runtime a second question opens: who designs the screen agents compose, and what may they use? Frameworks disagree mechanically there — where the interesting decisions now live.

## One homepage, forty years: the timeline

Before the web, text was the interface: green or amber characters on black, function keys, forms navigated by tab, *layout as information* — alignment, grouping, fitting a job onto one screen. Every dense dashboard since negotiates with that discipline. Below is the negotiation, one homepage at a time. Explore it by concept and era in the gallery — five concepts, nine ages each; the static pairs below add the 2008 touch column and carry the same walk without JavaScript. Same words throughout, so only the decisions move.

[[EXPLORE-GALLERY]]

**1995, early HTML.** The web was for documents: headings, paragraphs, links, grey backgrounds. It optimised for publishing — anyone could put a page up — and hierarchy was heading size and rules. The cost: my proof becomes a plain list, and credibility has nowhere to live except the words. Designers abused what existed — nested tables, spacer GIFs. The constraint was the aesthetic.

**2000, portal tables.** Bevelled boxes, left nav, small Verdana, navy banner. Portals optimised for orientation at density; every pixel had a stakeholder. It is the ancestor of every dashboard that confuses completeness with clarity, and on a personal page I read as a department inside someone else's portal. CSS and web standards were already arguing structure and presentation should separate. It won slowly.

![1995: a document, proof as a list. 2000: dense and orienting, the person as a department page.](site-1995+site-2000)

**2005, Web 2.0 gloss.** Broadband and Ajax: rounded corners, gradients, reflections, the "beta" badge. Flash was the extreme: sites as movies, freedom by leaving the platform. Gloss optimised for signalling freshness, and freshness dates fastest: shine flatters my stats instead of evidencing them. Product pages still borrow this era to create desire, until every product shines the same way.

**2008, the touch column.** The iPhone had no manual, so early mobile went narrow and thumb-first: centred column, glossy nav, inset grouped lists, big tap targets. It optimised for legibility under a thumb; side-by-side proof became a queue of rows. My mobile sample shows the cost of forgetting it: the undirected AI default scored worst of anything I built (4/24), gradient chips and sparkle badges hiding like and save on a surface opened fifty times a day.

![2005: freshness signalling that dates fastest. 2008: thumb-first and legible, proof queued as rows.](site-2005+site-2008)

**2011, skeuomorphic.** Texture, gloss, buttons pressable because they imitate physical ones. It optimised for teaching: touch was new, so the interface borrowed the physical world. The cost was weight — heavy assets, dated metaphors, credibility dressed as a desk accessory. Costume now; once the kindest option available.

**2015, flat system.** Responsive design (2010) demanded one layout for every screen; Metro and iOS 7 (2013) stripped texture, and NN/g later showed flat stripped affordance cues too. Material Design (2014) made flatness a *system* — grid, spacing, tokens — and Figma (2016) made it collaborative. It optimised for scale: large teams shipping everywhere without drifting. The cost was sameness. Clear, competent, interchangeable. That was, for a while, the point.

![2011: texture teaching a gesture, at the cost of weight. 2015: a system built to scale, clear and interchangeable.](site-2011+site-2015)

**2021, SaaS dark.** Stripe's animated gradient set a template; Linear, Vercel and Raycast put the glow on near-black — hairlines, grey type, bento cards, shortcuts as seriousness. It optimised for signalling: *serious developer tool, well funded, fast*. Then the signal detached from substance; anyone could rent the look, so it certified nothing. By 2022 a competent landing page had a recitable shape: pill, centred hero, logo row, three cards, gradient call to action. Humans had converged — and on a personal site, this borrows a company's voice.

**The AI default.** Ask a model with no direction and it samples the centre of everything above: Inter, indigo-to-purple gradient, pill, centred hero, three cards, a sparkle where a decision should be. It optimised for nothing in particular. Tailwind's creator Adam Wathan [apologised in August 2025](https://promptplay.io/guides/ai-slop-website) for making every Tailwind UI button `bg-indigo-500`, "leading to every AI generated UI on earth also being indigo." OpenAI's guidance now warns against the same centre — no default fonts, "no purple bias or dark mode bias," no cards by default ([OpenAI developer docs](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.3-codex)). The tells are catalogued: glow orbs, emoji tiles, *Elevate, Supercharge, Unleash*, motion communicating no state ([Finley](https://www.developersdigest.tech/blog/llm-ui-smells-avoid-ai-slop-2026); [Damoah](https://mikol.design/blog/how-to-spot-ai-slop-in-design/)). Counterweights: indigo appears on only ~2% of Tailwind root pages — the stereotype lives in demos ([LLM Design Arena](https://llmdesignarena.com/guides/why-ai-websites-look-the-same)) — and tells rotate. The smell is the default, not the style. Here, real numbers inside invented-feeling chrome start to feel invented.

![2021: the precision signal every startup rented. AI default: the average of the eras above — what my friend was seeing.](site-2021+site-ai-default)

**Cream over-correction.** Warm off-white, editorial serif, terracotta. It optimised for *not looking like the default*, until everyone fleeing purple arrives at the same warm room; Anthropic's design skill already lists it as a cliché. Calmer, more authored — second everywhere in my screenshot scores, because calm type photographs well. But a reaction is not a direction. It says what I am not, not what the work is.

**Directed, current.** The version I shipped, after writing the direction down: what the page must prove, in what order, what carries it, what gets cut. Paper and ink, one accent with a job, qualifiers visible, omissions — no phone, title or company — deliberate. Nothing exotic; the decisions are stated and checkable against the page. [Gallery and locked content in the repo](https://github.com/mugenjoka1234/awesome-ai-frontend-design/tree/main/examples/site-eras).

![Cream: calmer, already the standard escape hatch. Directed: one accent, labels with jobs, choices defensible.](site-cream+site-directed)

One sample lies, so four products got the same treatment, content locked: dashboard *deciding*, chat *delegating*, product *wanting*, mobile the fiftieth open. Five blind raters — AI personas; directional, not proof. Directed won all four; the default came last on all four, trust 0 against 2. Historical eras compressed into a middle band: answers once, costumes now.

![Dashboard directed vs default: "supercharge" copy over a decision that costs money. 18 vs 7 of 24.](dashboard-directed+dashboard-default)

![Chat directed vs default: cheerful text buries the decision — a delegation failure. 22 vs 7, my highest score.](chat-directed+chat-default)

![Product directed vs default: competent, unmemorable, on its home turf. Genre competence, zero authorship. 20 vs 6.](product-directed+product-default)

![Mobile directed vs default: badges hide like and save. On a habit surface that is the whole failure. 18 vs 4.](mobile-directed+mobile-default)

## What good looks like instead

Admired AI products refuse a chat box bolted onto everything. Persistent work gets a **canvas** beside the chat — chat holds intent, canvas the work ([Designify](https://designify.design/blog/ai-canvas-ux); the reported ChatGPT Canvas phase-out rests on [one secondary source](https://softwired.com.au/post/ai-artefacts-canvases-pages-explained) — unverified). Claims carry **citations beside them**, as Perplexity treats sources as trust architecture ([925 Studios](https://www.925studios.co/blog/perplexity-design-breakdown)). Side effects get an **approval surface** first, with edit and undo in place. Streaming shows **state** — searching, reading, writing — not just tokens. Granola is notepad-first, no bot in the call ([Granola](https://www.granola.ai/ai-note-taker), vendor claim); Linear and Raycast make the **command palette** the front door ([Setproduct](https://www.setproduct.com/blog/command-palette-ui-design-guide)). Underneath sit Microsoft's Human-AI Interaction guidelines, Google's People + AI Guidebook, and NN/g's "less chat, more answer."

Taylor Finley's antidote is the line I keep returning to: the **motivated move**. Every flourish must orient the user, communicate real state, or reduce friction. Otherwise delete it.

## The checkpoints: direction, specialist, synthetic test, iterate

Direction took each concept from the default's 4–7 to 18–22. Does more process help? I ran the ladder explicitly. One: the written direction. Two: a **specialist agent pass** — Nova, an AI interaction designer, and Sam, a UX lead, from my AI PM Factory — critiquing each directed version against the rubric, changes applied with content locked. Three: **synthetic testing**, five persona raters blind-scoring directed against specialist-iterated screenshots, order randomised, with a task check per concept. Then iterate on what the test showed. Honestly: specialists, builders and raters share one model family, so this measures whether critique moves the rubric, not human preference; +1 sits inside rater spread. [Scores](https://github.com/mugenjoka1234/awesome-ai-frontend-design/blob/main/examples/specialist-iteration/SCORES.md) and [critiques](https://github.com/mugenjoka1234/awesome-ai-frontend-design/tree/main/examples/specialist-iteration/critiques) are public.

**Dashboard: 7 → 18 → 19.** Decision box first, stats demoted to a strip, alerts labelled "Also before opening," Edit options and undo stated, Reject no longer styled as danger. Edit and undo went from findable by 2 of 5 raters to 5 of 5.

![Dashboard directed vs specialist: decision first, Edit and undo findable. Legibility, not a new look.](dashboard-directed+dashboard-specialist)

**Chat: 7 → 22 → 22.** No gain, and the clearest finding here. The specialists collapsed checks to one line, removed exhibit chrome, moved approval beside the verdict, stated provenance twice instead of three times. The designer rater scored it up; owner and consumer raters scored trust down — the one line felt less reassuring. At 22/24, redundancy was load-bearing for non-designers: repetition that reads as clutter to a designer reads as *someone checked* to the person approving. Tidiness traded away trust and netted zero.

![Chat directed vs specialist: tidier, approval beside the verdict, no median gain. The checks were trust.](chat-directed+chat-specialist)

**Product: 6 → 20 → 21.** Larger product in a two-column hero, colour selector and a Buy naming the colour ("Buy Fog — $149") in the hero, delivery and returns beside the first Buy, duplicate spec strip deleted. Colour in the hero: 0 of 5 to 5 of 5. The first specialist render clipped the product and lost the selected state; the screenshot caught it, and it was fixed before scoring. That is the checkpoint working.

![Product directed vs specialist: object larger, colour and colour-named Buy in the hero.](product-directed+product-specialist)

**Mobile: 4 → 18 → 19.** Shorter tile so the second post peeks, stories fading instead of clipping, gesture hint and on-photo label removed. Scroll affordance: 1 of 5 to 5 of 5. Unseen-story legibility stayed 3 of 5, and the scores say so instead of letting the critique claim it.

![Mobile directed vs specialist: the feed visibly scrolls. Unseen-story meaning still unlabelled.](mobile-directed+mobile-specialist)

**Site: directed 17 → specialist 18** (the default was never blind-scored; no ladder claim). Exhibit labels removed, stats before the calls to action, accent unified to the statement's teal, qualifiers legible, projects as editorial rows. Which claim is an estimate: 3 of 5 to 5 of 5.

![Site directed vs specialist: exhibit chrome gone, proof before the ask, qualifiers legible.](site-directed+site-specialist)

Verdict: same-family specialist critique is polish, not re-decision — +1 on four concepts, 0 at ceiling, gains in legibility, not look. It helps where direction buried the decision, and can trade trust away by removing reassurance. Each checkpoint catches a different failure: averaging, buried decisions, then the specialist's own taste — the chat result exists only because the test disagreed with the critique. Nothing survives a stronger claim than "directionally better, to synthetic raters." Human raters are next.

## Who composes the screen: the frameworks, mechanically

When an agent composes the screen at runtime, who decides what it looks like, and what may they use? Frameworks differ mechanically: **what crosses the wire** (tool call, JSON layout, typed events, whole HTML app), **who renders it with whose code**, **how the action gets back**, and **who owns the parts list** — the last decides whether it looks designed, and no protocol supplies it. Three control models, a framing [CopilotKit](https://github.com/CopilotKit/generative-ui) popularised; the [deep-dive](https://github.com/mugenjoka1234/awesome-ai-frontend-design/blob/main/docs/frameworks-deep-dive.md) has a card per framework.

**Controlled.** The agent emits a tool call; your code already contains that component, so layout was decided at build time. Clicks return as tool results; the schema is the trust boundary — arguments are data, never markup. It cannot invent a layout: the point, or the limitation.

![Controlled: the agent picks your component and fills data. The schema is the trust boundary.](model-controlled)

**Declarative.** The agent emits a layout description restricted to your catalog; your renderer maps types to native components. It composes order and emphasis from approved parts only; anything outside the catalog is rejected, visibly. Trust boundary: the catalog — designing it is real product work, and a basic one looks generic through any protocol.

![Declarative: a description crosses, no code does. Anything outside the catalog is refused.](model-declarative)

**Open-ended.** A server ships a mini-app; the host sandboxes it in an iframe, data in, actions back. The author decided every pixel: maximum freedom, maximum accessibility burden, usually someone else's distribution.

![Open-ended: the whole app crosses, sandboxed. Author controls the rectangle; host controls consent.](model-open-ended)

[AG-UI](https://www.copilotkit.ai/blog/ag-ui-protocol-bridging-agents-to-any-front-end) is none of these: it is the event pipe — typed events, shared-state patches, human-in-the-loop pauses — that can carry any payload above. Comparing AG-UI with A2UI is comparing a road with a truck. Now the frameworks, each against its nearest neighbour, status dated because this field moves quarterly.

**[A2UI](https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences)** (Google; declarative as a wire protocol; 1.0, November 2026; Apache 2.0) streams JSON: `createSurface` against a catalog ID, `updateComponents` as a flat list, `updateDataModel` separately, properties binding to data paths — live values update without re-sending layout; sensitive values can bind server-side, unseen by the model. Host renders natively (React, Angular, Lit, Flutter, SwiftUI; Compose lagged); actions return as events or guarded calls demanding a real gesture. Limitation: catalog size — too small looks like the Basic Catalog, too large composes badly. Watch Android 1.0, governance beyond Google, composition benchmarks, catalog tooling. [Gallery](https://docs.cloud.google.com/gemini/enterprise/docs/a2ui-agents/a2ui-component-gallery-reference).

![A2UI: surfaces, separate data model, host rendering. Catalog quality is the ceiling.](fw-a2ui)

**[json-render](https://github.com/vercel-labs/json-render)** (Vercel Labs, January 2026) is the same catalog idea as a JS framework: flat JSON spec, Zod catalog generating the model's prompt, progressive rendering, renderers React to React Native, even PDF. Actions are ordinary app code; hiding values from the model is your architecture. Versus A2UI: library today versus protocol others implement. Limitation: JS-only, pre-1.0, no partner contract. Watch spec convergence; otherwise catalogs become the thing you port.

![json-render: the catalog idea inside one ecosystem. No wire contract for partners.](fw-json-render)

**[CopilotKit + AG-UI](https://github.com/copilotkit/copilotkit)** (AG-UI 1.0, September 2026) is pipe plus controlled stack: messages, tools and shared state up; typed events, state patches and approval pauses back. Shared state is the contribution — one object, approval as protocol event, not chat convention. You still build every component, and the included path pulls toward one vendor: protocol lock-in low, gravity lock-in real. Watch for non-CopilotKit implementations; those make a protocol real.

![CopilotKit + AG-UI: events and shared state cross, not layouts.](fw-copilotkit-agui)

**Vercel's AI SDK** is controlled React rendering: typed parts stream, a tool-call part carries name, input, output, your component renders. No layout description; state sync is your code. RSC/`streamUI` is paused (flicker, remounts) — older tutorials mislead. Versus CopilotKit: model-to-React versus any-agent-to-any-frontend. Limitation: new screen shapes mean code and a deploy. json-render is its declarative sibling.

![AI SDK tool parts: name and data cross; the component was written in advance.](fw-vercel-ai-sdk)

**[assistant-ui](https://github.com/assistant-ui/assistant-ui)** is controlled chat primitives copied into your project — pixels yours, streaming, autoscroll, keyboard and focus handled. It plugs into your runtime instead of bringing one, unlike CopilotKit's stack. Limitation: scope. It solves chat, not composition, and won't make a generic tool card look designed.

![assistant-ui: a chat surface on your runtime. Composition remains yours.](fw-assistant-ui)

**[MCP Apps](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/)**, including [OpenAI's Apps SDK](https://developers.openai.com/plugins/build/chatgpt-ui), is open-ended inside Claude, ChatGPT and VS Code: a `ui://` HTML resource beside the tools, host-sandboxed over JSON-RPC, data split model-visible / narration / widget-only. First official MCP extension, stable January 2026. Versus A2UI: shipment versus composition. Limitation: you are a guest — host-matching is your courtesy, accessibility entirely yours in a frame the host cannot fix. Watch host design tokens and accessibility review.

![MCP Apps: the app ships into the host's sandbox. Distribution, as a guest.](fw-mcp-apps)

**[Thesys C1](https://docs.thesys.dev/legacy/guides/rendering-ui)** demos beautifully: prompt out, proprietary DSL back, their SDK renders. Language, model and renderer are all theirs, default font Inter, docs under `/legacy/`, direction unverifiable. Versus json-render: rent the loop or own the catalog. A roadmap or DSL export would change this; verify before betting.

![Thesys C1: prompt out, proprietary DSL back. Demo speed is the purchase.](fw-thesys-c1)

**[Tambo](https://github.com/tambo-ai/tambo)** shut its cloud on 31 October 2026 and archived the repo. Keep one idea: *generative* components rendered once versus *interactable* ones that persist, hold state and stay editable in the conversation — a distinction survivors leave you to invent. Versus tool parts: a living component versus a result rendered once. Vendor survival is a design constraint, not a footnote.

![Tambo: components that persist and stay editable. The idea outlived the company.](fw-tambo)

I built one briefing through all three models, inspector showing what crossed. Declarative: the agent asks for raw HTML — an invented sponsored button — and the host refuses it openly; it isn't in the catalog. That refusal scored highest. All three were equally safe; the one that *showed* its boundary won. **The catalog is the trust boundary, not the prompt.** Hence my A2UI prototype. The guide is still conditional. **By surface:** chat in your product, controlled; dashboard, controlled plus shared state, declarative when layout genuinely varies; inside someone else's assistant, MCP Apps, because distribution is the point; agent-composed consumer screens, declarative. **By trust:** untrusted agents or regulated actions, catalog or controlled components with approval gates, never model code in your origin. **By team:** React now, AI SDK with assistant-ui; LangGraph already, its [front-end patterns](https://docs.langchain.com/oss/python/langchain/frontend/overview) or AG-UI; multi-platform or partners, A2UI; no front-end team, CopilotKit or MCP Apps. By demo honesty: hosted APIs win demos; don't confuse demo speed with platform safety.

> **The takeaway.** A frontend used to be screens a team designed, built and shipped; increasingly it is parts an agent composes at runtime, per user and per request. That moves the design work, it does not remove it: the catalog — components, tokens and rules an agent may compose with — becomes a product surface, designed, versioned and evaluated like an API. Because composition happens after you ship, testing moves with it: synthetic users scoring what the agent assembled belong in the loop, not at launch. And because an undirected model averages, direction must be written down where model and next designer can read it. Teams who look designed in this era will treat their design system as something an agent consumes, and check what it made.

## Build time is the other half

Lovable, Bolt, v0 and Replit export real code — roughly $20–30 a month entry, late 2026 ([comparison](https://aibotradar.com/guides/ai-coding/lovable-vs-bolt-vs-v0-vs-replit/)) — defaulting to the same shadcn-flavoured look unless directed. Part of the answer, not the answer. Stitch answers "what could it look like?", Figma Make "how would it work?" ([comparison](https://www.inspireca.design/blog/google-stitch-vs-figma-make-which-is-better)).

The distinctive stack: **copy-in components you own** — [shadcn/ui](https://vibecode.fun/learn/shadcn-ui-for-ai-builders) (Base UI default since July 2026; registries and MCP so agents install real components), Radix/Base UI/React Aria as accessibility floor, Tailwind tokens — remembering its defaults seeded the purple. **A design skill**: Anthropic's [`frontend-design`](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design), [Impeccable](https://github.com/pbakaus/impeccable), [Taste Skill](https://github.com/Leonxlnx/taste-skill), [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill). **A `DESIGN.md` contract** ([design.md](https://github.com/google-labs-code/design.md)) banning defaults explicitly. **References, not adjectives**: Mobbin, Godly, each annotated with *why*. And the **screenshot-critique loop**, checkpoints as habit. Implementation is abundant; taste is scarce ([Lenny's Newsletter](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review)).

Practically: decide type, colour, density and radius before prompting, in a file. Motivated-move test on every flourish. Real copy and numbers early. Screenshot, critique, iterate. A few hundred tokens of direction beat a bigger model: Anthropic's finding, and mine.

## The rubric, and the repo

The argument, written down as a rubric: *Composed or Converged?* Eight look dimensions (type voice, colour conviction, layout authorship, chrome honesty, copy specificity, icon system, motion intent, craft floor) and six fit dimensions (surface match, control model, provenance, editability, streaming legibility, brand portability), scored 0 default, 1 directed, 2 distinctive and justified. The total matters less than forcing the conversation about *which* decisions were made. Run it blind, with an undirected control, and report disagreement, not just the mean — the chat checkpoint is disagreement carrying information.

Everything is public and meant to be argued with: eras, products, checkpoint ladder, demos, diagrams, deep-dive, scores, rubric.

- Repo: https://github.com/mugenjoka1234/awesome-ai-frontend-design
- Deep-dive: https://github.com/mugenjoka1234/awesome-ai-frontend-design/blob/main/docs/frameworks-deep-dive.md
- Specialist iteration: https://github.com/mugenjoka1234/awesome-ai-frontend-design/tree/main/examples/specialist-iteration
- Research wiki: https://github.com/mugenjoka1234/ai-research-wiki

Defaults rotate; one framework shut down mid-research. The next convergence is forming — tasteful, copied by everyone, then averaged.

## Back to my site

The shipped homepage is not an eleventh style; it is the directed column of the timeline, reached by keeping and rejecting on purpose. From 1995 and 2000, proof must be findable — not the list, not the portal chrome. From 2005, friendliness without shine; 2008, thumb-first legibility; 2011, orientation without costume; 2015, typographic clarity without interchangeability; 2021, restraint without the borrowed company voice. From the AI default, only the warning. From cream, the calm, not the idea that calm is a position. What remains proves specific things about specific work, in an order I chose, every flourish passing the motivated-move test or cut — with one specialist polish pass still to apply or argue with.

My friend was right. He was also pointing at the most interesting design question of the next few years. When anyone can generate a competent interface, competence stops being the signal.

Decisions are.

## Sources

Checked December 2026. Star counts and pricing are dated snapshots — re-check before quoting.

- Anthropic Applied AI, [*Improving frontend design through Skills*](https://claude.com/blog/improving-frontend-design-through-skills), Nov 2025 — distributional convergence.
- OpenAI, [frontend prompting guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.3-codex) — no purple/dark bias.
- Taylor Finley, [*LLM UI Smells*](https://www.developersdigest.tech/blog/llm-ui-smells-avoid-ai-slop-2026), 2026 — motivated move.
- Michael Damoah, [*How to Spot AI Slop in Design*](https://mikol.design/blog/how-to-spot-ai-slop-in-design/), Oct 2026 — tell catalogue.
- LLM Design Arena, [*Why AI-generated websites look the same*](https://llmdesignarena.com/guides/why-ai-websites-look-the-same), 2026 — Web Almanac counter-evidence.
- Google, [A2UI 1.0](https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences), Nov 2026; [component gallery](https://docs.cloud.google.com/gemini/enterprise/docs/a2ui-agents/a2ui-component-gallery-reference).
- MCP blog, [MCP Apps](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/), Nov 2025; OpenAI, [Apps SDK UI](https://developers.openai.com/plugins/build/chatgpt-ui).
- CopilotKit, [AG-UI](https://www.copilotkit.ai/blog/ag-ui-protocol-bridging-agents-to-any-front-end), [generative-ui](https://github.com/CopilotKit/generative-ui), [repo](https://github.com/copilotkit/copilotkit).
- Vercel Labs, [json-render](https://github.com/vercel-labs/json-render); [assistant-ui](https://github.com/assistant-ui/assistant-ui); [Tambo](https://github.com/tambo-ai/tambo) (archived); [Thesys](https://docs.thesys.dev/legacy/guides/rendering-ui) (legacy, unverified).
- Anthropic, [`frontend-design`](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design); [Impeccable](https://github.com/pbakaus/impeccable); [Taste Skill](https://github.com/Leonxlnx/taste-skill); [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill); Google Labs, [DESIGN.md](https://github.com/google-labs-code/design.md).
- Designify, [*Artifacts and Canvas UX*](https://designify.design/blog/ai-canvas-ux); 925 Studios, [Perplexity breakdown](https://www.925studios.co/blog/perplexity-design-breakdown); Setproduct, [command palette guide](https://www.setproduct.com/blog/command-palette-ui-design-guide).
- a16z, [*How Generative AI Is Remaking UI/UX Design*](https://a16z.com/how-generative-ai-is-remaking-ui-ux-design/); Lenny's Newsletter, [Codex lead conversation](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review), Jun 2026.
- This repo: [frameworks deep-dive](https://github.com/mugenjoka1234/awesome-ai-frontend-design/blob/main/docs/frameworks-deep-dive.md), [specialist scores](https://github.com/mugenjoka1234/awesome-ai-frontend-design/blob/main/examples/specialist-iteration/SCORES.md), [site eras](https://github.com/mugenjoka1234/awesome-ai-frontend-design/tree/main/examples/site-eras) — synthetic raters, directional only.
- Unverified, flagged inline: ChatGPT Canvas phase-out ([secondary source](https://softwired.com.au/post/ai-artefacts-canvases-pages-explained)); Thesys C1 direction.
