# My friend said my site looked AI-generated. He was right.

*DRAFT FOR APPROVAL — v3, local only, not published. Pranay's voice, for his site. Framework status checked Dec 2026; this field moves quarterly.*

I built my personal site with a lot of AI help, sent it to a friend who leads engineering teams, and got the kind of feedback you only get from people who like you. The content was fine. The site looked dated, it looked AI-generated, and it undersold the work it was describing.

Here is the short answer I arrived at, before the tour. Humans converged first: a decade of flat design, design systems and the SaaS look narrowed what a competent interface looks like, and then we trained models on that convergence. Undirected, a model samples the average — Inter, purple gradients, three cards. My site didn't look AI-generated because a model touched it. It looked AI-generated because nobody had made the decisions that make a page feel like *someone's*. The fix is direction, written down. And as agents start composing screens at runtime, the frameworks disagree about who gets to compose, what they're allowed to use, and where trust lives. That disagreement is the interesting part.

## What I wanted to learn

Two questions. How did design get to a place where a model can produce something competent and anonymous in one shot? And now that agents assemble interfaces per user, per request — who is designing the screen?

The history is shorter than you'd think. Interfaces once pretended to be physical: leather, linen, gloss. Skeuomorphism taught people what to tap, then became baggage. Flat design won next — iOS 7 stripped the texture out in 2013 — and Material Design in 2014 turned flatness into a *system*: grid, spacing scale, elevation, tokens. Figma made that system collaborative. Every large team built their own version. Consistency went up; distinctiveness quietly went down. Components, by design, repeat.

Then the SaaS look. Stripe's animated gradient. Linear and Vercel on near-black, hairline borders, one neutral typeface, bento grids, a soft glow behind the headline. It signalled precision, so everyone copied it, until it mostly signalled "startup." By 2022 a competent landing page had a shape you could recite: pill, centred hero, two buttons, logo row, three cards, pricing, gradient call to action.

Anthropic has a name for what a model does with that inheritance: *distributional convergence*. Without direction it samples the centre of everything it has seen. The model isn't lazy; nobody decided, so it made the average decision. The tells rotate as people react — the current escape route, warm cream with an editorial serif and terracotta, is already listed as a cliché in Anthropic's own design skill. The smell is the default, not the style. One honest counterweight: HTTP Archive's Web Almanac found indigo "AI colours" on only about 2% of Tailwind root pages. The stereotype is strongest in demos and vibe-coded landing pages. The mechanism is the durable claim; any colour is a snapshot.

What's next is already forming. Apple's Liquid Glass and Google's Material 3 Expressive push material and motion back into the systems layer, and agent-composed surfaces are becoming a design material of their own. A model will eventually average that too.

## What the examples taught me

Claims are cheap, so I built the same four products six ways each, content locked, only the design language moving: 2011 texture, 2015 flat system, 2021 SaaS dark, the undirected AI default, the cream/serif over-correction, and a directed version where every choice is deliberate. Four products because one sample lies: a dashboard tests whether design helps someone *decide*, an AI chat whether you trust an agent enough to *delegate*, a product page whether design makes someone *want*, a mobile app what survives the fiftieth open. Five raters scored screenshots blind — labels stripped, order shuffled. Caveat, plainly: the raters were AI personas, not humans. Directional, not proof. The pattern is still hard to argue with.

The directed version won all four. The AI default came last on all four, trust 0 against 2 everywhere. But *how* it fails is the lesson, because it fails differently each time. On the dashboard it dresses a stock problem like a marketing page. In chat it's a wall of cheerful text with the decision buried at the bottom — a failure of delegation, not decoration. On the product page it's competent and unmemorable: its home turf, which is exactly the problem. In the mobile app, gradient chips and sparkle badges actively hide the like and save buttons. Genre competence, zero authorship.

Two surprises. The cream-and-serif over-correction finished second on every sample in screenshots — calm type photographs well, though whether it survives a task where urgency must jump out is a different question, which is why the rubric I used scores look and fit separately. And the historical eras compressed into a middle band within a couple of points: flat, dark SaaS, even skeuomorphic. Answers once, costumes now.

Chat is where direction paid most — the directed chat scored highest of anything I built. Nothing in it is exotic: state instead of tokens ("checking orders, inventory, channels"), provenance next to the number it supports, approval next to the risk with edit and undo in the surface. Just decisions, visible.

## The new things, and how they work

Underneath the look sits the structural question: when an agent composes the screen, who decides what it looks like, and what are they allowed to use? The field, as of late 2026, has settled into three answers.

**Controlled.** You pre-build components; the agent chooses one and fills in data. Brand and accessibility are yours. The agent cannot invent a layout — the point, or the limitation, depending on the surface.

**Declarative.** The agent emits a data description constrained to a catalog you approved; your app renders it natively. No code crosses the wire. The catalog is the trust boundary, and designing it is real product work.

**Open-ended.** A full mini-app in a sandboxed iframe. Maximum visual freedom, maximum accessibility burden, usually someone else's distribution.

Underneath all three sits AG-UI, often miscategorised: it's the runtime event pipe — typed events, shared-state patches, human-in-the-loop pauses — not a UI format. It carries whichever model you choose.

The frameworks, briefly. **A2UI** (Google, declarative) streams JSON naming components from your catalog; it reached 1.0 in November 2026 with renderers across React, Angular, Lit, Flutter and SwiftUI. Apache 2.0. **json-render** (Vercel Labs) is the same catalog idea as a JavaScript framework rather than a cross-platform protocol — pragmatic if you're JS-only, at the cost of "any host renders this." **CopilotKit + AG-UI** (AG-UI 1.0, September 2026) is the batteries-included stack for putting an existing agent in front of users inside your app; watch the commercial layer and single-company gravity. **Vercel's AI SDK** does controlled generative UI as tool-call results rendered by your React components — mature, and note Vercel paused the RSC/`streamUI` path, so older tutorials mislead. **assistant-ui** is controlled chat primitives where streaming, autoscroll and accessibility are handled and you own the pixels. **MCP Apps**, including OpenAI's Apps SDK, is the open-ended model: an MCP server ships an interactive HTML interface that Claude, ChatGPT, VS Code and others render sandboxed; stable since January 2026, and accessibility is entirely the widget author's problem — its biggest weakness. **Thesys C1** demos beautifully but is a proprietary API and DSL with docs under `/legacy/` paths; I couldn't verify its direction, so verify before betting. And **Tambo**, a React generative-UI toolkit I liked, shut its cloud in October 2026 and archived the repo. In a field this young, vendor survival is a design constraint, not a footnote.

## What we chose, how, and why

I built the same briefing through all three control models, same skin, with an inspector showing exactly what crossed the boundary each time. In the declarative version, one message asks for raw HTML — a sponsored button the agent invented. The host refuses it, in the open, because it isn't in the catalog. That refusal was the highest-scoring moment in the exercise. All three models were equally safe by construction; the one that *showed* its boundary scored highest. People trust the boundary they can see. That's the line I'd put on a wall: **the catalog is the trust boundary, not the prompt.**

It's also why A2UI is the one I prototyped earlier. When third-party agents compose inside your product, brand, trust and native feel staying with the host is structural, not cosmetic. But the honest choosing guide is conditional:

**By surface.** Chat inside your product points controlled — assistant-ui, CopilotKit, the AI SDK. A dashboard wants controlled components plus shared state, or declarative when layout genuinely varies per request. Inside someone else's assistant, MCP Apps, because distribution is the point. An agent composing consumer screens points declarative: A2UI if cross-platform and brand matter, json-render if JS-only.

**By trust.** Untrusted agents or regulated actions: catalog or controlled components, approval gates, never model-generated code in your origin. A trusted first-party agent with a bespoke visualisation can have its iframe. Anything side-effecting needs an approval surface — action, risk, edit, undo — in the surface, not via re-prompt.

**By team.** React team shipping now: AI SDK with assistant-ui. Agent already on LangGraph: its patterns or AG-UI. Multi-platform or partner agents: A2UI. No front-end team: CopilotKit, or MCP Apps if distribution is the goal.

Two warnings. App builders and hosted APIs win demos; don't confuse demo speed with platform safety, and say which you're optimising for. And every option defaults to generic if your components are generic. The framework decides who can compose. Your catalog, tokens, type and copy decide whether it looks designed.

## Build time is the other half

Runtime composition is half the story. At build time, Lovable, Bolt, v0 and Replit all export real code now, and all default to the same shadcn-flavoured look unless directed. They're part of the answer, not the answer. The distinctive stack converged too: copy-in components you own, a `DESIGN.md` token contract the agent reads, a design skill encoding direction — Anthropic's `frontend-design`, Impeccable, Taste Skill and peers — reference screenshots, and a screenshot-critique loop. Notice what that stack is: decisions, written down, checked against output. The tooling is interchangeable. The writing-down is not.

So, practically: decide the design system before prompting — type pairing, colour with a reason, density, radius — in a file the agent reads, defaults explicitly banned. References, not adjectives: a screenshot of the thing you mean beats the word "premium" every time. The motivated-move test on every flourish: does it orient, communicate real state, or reduce friction? If not, delete it. Then close the loop — screenshot, critique against the contract, iterate. A few hundred tokens of direction beat a bigger model.

## The repo

Everything above is public and meant to be argued with: the history, the four samples in six eras, the control-model demos with inspectors, the blind scores with caveats, the framework comparison, and the rubric — *Composed or Converged?* — for judging whether a design was decided or averaged.

- Repo: https://github.com/mugenjoka1234/awesome-ai-frontend-design
- Research wiki behind it: https://github.com/mugenjoka1234/ai-research-wiki

It's an awesome-list in the old GitHub sense — curated, opinionated, open to contributions. Defaults rotate; one framework on my list shut down while I was researching it. The next convergence is already forming. It will look tasteful, everyone will copy it, and then a model will average it.

My friend was right about the site. He was also pointing at the most interesting design question of the next few years. When anyone can generate a competent interface, competence stops being the signal.

Decisions are.
