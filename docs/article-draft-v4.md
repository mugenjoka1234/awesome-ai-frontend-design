# My friend said my site looked AI-generated. He was right.

*DRAFT FOR APPROVAL — v4, local only, not published. Pranay's voice, for his site. Framework status checked Dec 2026; this field moves quarterly.*

I built my personal site with a lot of AI help, sent it to a friend who leads engineering teams, and got the kind of feedback you only get from people who like you. The content was fine. The site looked dated, it looked AI-generated, and it undersold the work.

The short answer, before the tour: humans converged first. A decade of flat design, design systems and the SaaS look narrowed what a competent interface looks like, and then we trained models on that convergence. Undirected, a model samples the average — Inter, purple gradients, three cards. My site didn't look AI-generated because a model touched it. It looked that way because nobody had made the decisions that make a page feel like *someone's*. The fix is direction, written down. And as agents start composing screens at runtime, the frameworks disagree about who composes, what they're allowed to use, and where trust lives. That disagreement is the interesting part.

## What I wanted to learn

How did design reach a point where a model produces something competent and anonymous in one shot? And when an agent assembles the interface per user, per request — who is designing the screen?

The history is shorter than you'd think. Interfaces once pretended to be physical — leather, linen, gloss — which taught people what to tap. Flat design won next: iOS 7 stripped the texture in 2013, and Material Design in 2014 turned flatness into a *system* of grids, spacing scales and tokens. Figma made the system collaborative. Every large team built its own version. Consistency rose; distinctiveness fell. Components, by design, repeat.

Then the SaaS look: Stripe's gradient, Linear and Vercel on near-black with hairline borders and one neutral typeface, bento grids, a glow behind the headline. It signalled precision, so everyone copied it, until it mostly signalled "startup." By 2022 a competent landing page had a shape you could recite: pill, centred hero, two buttons, logo row, three cards, pricing, gradient call to action.

Anthropic calls what a model does with that inheritance *distributional convergence*: without direction, it samples the centre of everything it has seen. The tells rotate as people react — warm cream, editorial serif and terracotta is already a cliché in Anthropic's own design skill. The smell is the default, not the style. One counterweight: HTTP Archive's Web Almanac found indigo "AI colours" on only about 2% of Tailwind root pages. The stereotype lives in demos and vibe-coded pages; the mechanism is the durable claim, any colour a snapshot. What's next is forming too — Apple's Liquid Glass, Google's Material 3 Expressive, agent-composed surfaces — and a model will eventually average that as well.

## What the examples taught me

Claims are cheap, so I built the same four products six ways each, content locked, only the design language moving: 2011 texture, 2015 flat system, 2021 SaaS dark, the undirected AI default, the cream/serif over-correction, and a directed version. Four products because one sample lies: a dashboard tests whether design helps someone *decide*, a chat whether you trust an agent enough to *delegate*, a product page whether design makes someone *want*, a mobile app what survives the fiftieth open. Five raters scored screenshots blind. Plainly: they were AI personas, not humans — directional, not proof. The pattern is still hard to argue with.

Directed won all four. The AI default came last on all four, trust 0 against 2 everywhere. But *how* it fails is the lesson. On the dashboard it dresses a stock problem like a marketing page. In chat, a wall of cheerful text buries the decision — a failure of delegation, not decoration. On the product page it's competent and unmemorable: its home turf, which is exactly the problem. In the mobile app, gradient chips and sparkle badges hide the like and save buttons. Genre competence, zero authorship.

Two surprises. Cream-and-serif finished second on every sample in screenshots — calm type photographs well, though surviving a task where urgency must jump out is another question, which is why my rubric scores look and fit separately. And the historical eras compressed into a middle band: flat, dark SaaS, even skeuomorphic. Answers once, costumes now.

Chat is where direction paid most; the directed chat scored highest of anything I built. Nothing exotic: state instead of tokens ("checking orders, inventory, channels"), provenance next to the number, approval next to the risk with edit and undo in the surface. Decisions, visible.

## The new things, and how they work

Underneath the look sits the structural question: when an agent composes the screen, who decides what it looks like, and what may they use? As of late 2026, three answers.

**Controlled.** You pre-build components; the agent chooses one and fills in data. Brand and accessibility are yours. It cannot invent a layout — the point, or the limitation.

**Declarative.** The agent emits a data description constrained to a catalog you approved; your app renders it natively. No code crosses the wire. Designing the catalog is real product work.

**Open-ended.** A full mini-app in a sandboxed iframe. Maximum visual freedom, maximum accessibility burden, usually someone else's distribution.

Underneath sits AG-UI, often miscategorised: the runtime event pipe — typed events, shared-state patches, human-in-the-loop pauses — not a UI format.

The frameworks, briefly. **A2UI** (Google, declarative) streams JSON naming components from your catalog; 1.0 in November 2026, renderers across React, Angular, Lit, Flutter and SwiftUI, Apache 2.0. **json-render** (Vercel Labs) is the same catalog idea as a JavaScript framework, not a cross-platform protocol — pragmatic if JS-only. **CopilotKit + AG-UI** (AG-UI 1.0, September 2026) is the batteries-included stack for putting an existing agent in front of users; watch the commercial layer and single-company gravity. **Vercel's AI SDK** renders tool-call results through your React components; note it paused the RSC/`streamUI` path, so older tutorials mislead. **assistant-ui** is controlled chat primitives — streaming, autoscroll, accessibility handled, you own the pixels. **MCP Apps**, including OpenAI's Apps SDK, is the open-ended model inside Claude, ChatGPT and VS Code; stable since January 2026, accessibility entirely the widget author's problem. **Thesys C1** demos beautifully, but a proprietary API and DSL with docs under `/legacy/` — I couldn't verify its direction; verify before betting. And **Tambo** shut its cloud in October 2026 and archived the repo. Vendor survival is a design constraint, not a footnote.

## What we chose, how, and why

I built the same briefing through all three models, same skin, with an inspector showing what crossed the boundary. In the declarative version, one message asks for raw HTML — a sponsored button the agent invented. The host refuses it, in the open, because it isn't in the catalog. That refusal was the highest-scoring moment in the exercise. All three were equally safe by construction; the one that *showed* its boundary scored highest. People trust the boundary they can see: **the catalog is the trust boundary, not the prompt.**

It's why A2UI is the one I prototyped earlier — when third-party agents compose inside your product, brand, trust and native feel staying with the host is structural. But the honest guide is conditional. **By surface:** chat in your product points controlled; a dashboard wants controlled components plus shared state, or declarative when layout genuinely varies; inside someone else's assistant, MCP Apps, because distribution is the point; agent-composed consumer screens point declarative — A2UI cross-platform, json-render JS-only. **By trust:** untrusted agents or regulated actions mean catalog or controlled components, approval gates, never model-generated code in your origin; a trusted first-party visualisation can have its iframe. **By team:** React shipping now, AI SDK with assistant-ui; LangGraph already, its patterns or AG-UI; multi-platform or partner agents, A2UI; no front-end team, CopilotKit or MCP Apps.

Two warnings. App builders and hosted APIs win demos — don't confuse demo speed with platform safety. And every option defaults to generic if your components are generic. The framework decides who can compose; your catalog, tokens, type and copy decide whether it looks designed.

## Build time is the other half

At build time, Lovable, Bolt, v0 and Replit export real code and all default to the same shadcn-flavoured look unless directed — part of the answer, not the answer. The distinctive stack: copy-in components you own, a `DESIGN.md` token contract the agent reads, a design skill encoding direction (Anthropic's `frontend-design`, Impeccable, Taste Skill and peers), reference screenshots, a screenshot-critique loop. Practically: decide type, colour, density and radius before prompting, in a file, defaults explicitly banned. References, not adjectives — a screenshot beats "premium." The motivated-move test on every flourish: orient, communicate state, or reduce friction, or delete it. Then screenshot, critique, iterate. A few hundred tokens of direction beat a bigger model.

## The repo

Everything is public and meant to be argued with: the history, four samples in six eras, control-model demos with inspectors, blind scores with caveats, framework comparison, and the rubric — *Composed or Converged?*

- Repo: https://github.com/mugenjoka1234/awesome-ai-frontend-design
- Research wiki: https://github.com/mugenjoka1234/ai-research-wiki

An awesome-list in the old GitHub sense: curated, opinionated, open to contributions. Defaults rotate; one framework shut down while I was researching it. The next convergence is already forming — tasteful, copied by everyone, then averaged by a model.

My friend was right about the site. He was also pointing at the most interesting design question of the next few years. When anyone can generate a competent interface, competence stops being the signal.

Decisions are.
