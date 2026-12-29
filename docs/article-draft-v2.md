# My friend said my site looked AI-generated. He was right.

*DRAFT FOR APPROVAL — v2, local only, not published. Pranay's voice, for his site. Framework status checked Dec 2026; this field moves quarterly.*

I built my personal site with a lot of AI help, sent it to a friend who leads engineering teams, and got the kind of feedback you only get from people who like you. The content was fine. The site looked dated, it looked AI-generated, and it undersold the work it was describing.

What bothered me wasn't the criticism. It was that I couldn't say exactly what he was seeing. Nothing was broken. Cards, clean type, sensible spacing. It just felt like it could have been anyone's site, about anything.

So I went looking. Not just "how do I make this prettier," but the fuller question underneath it: how did front-end design get to a place where a model can produce something competent and anonymous in one shot — and now that agents can compose interfaces at runtime, who is actually designing the screen? That second question has a real, fast-moving answer: frameworks that disagree, productively, about who composes, what they're allowed to use, and where trust lives. This is a tour of that landscape, with the history that explains it and a small experiment to keep it honest.

## We converged before the models did

The AI look has a history, and most of it predates AI.

Interfaces once pretended to be physical: leather, linen, gloss. Skeuomorphism taught people what to tap, then became baggage.

Flat design won next. Microsoft's Metro, then iOS 7 in 2013, stripped the texture out: typography first, solid colour, translucency instead of materials. Then Material Design in 2014 turned flatness into a *system* — grid, spacing scale, elevation, motion physics, tokens. Figma made that system collaborative in 2016. Every large team built their own version. Consistency went up. Distinctiveness quietly went down. The component became the unit of design, and components, by design, repeat.

Then came the SaaS look. Stripe's animated gradient. Linear and Vercel on near-black with hairline borders, one neutral typeface, bento grids of screenshots, a soft glow behind the headline. It borrowed the code editor's clothes to signal precision — so everyone copied it, until it mostly signalled "startup." By 2022 a competent landing page had a shape you could recite: announcement pill, centred hero, two buttons, logo row, three cards, pricing, gradient call to action.

Humans converged first. Then we trained models on the convergence.

Anthropic has a name for what happens next: *distributional convergence*. Ask a model to design something without direction and it samples the centre of everything it has seen — Inter, purple gradients, minimal animation. The model isn't being lazy. Nobody made a decision, so it made the average one.

The tells rotate as people react. The current over-correction — warm cream, editorial serif, terracotta accent, monospace captions — is already listed as a cliché in Anthropic's own design skill. The smell is the default, not the style. And one honest counterweight: HTTP Archive's Web Almanac found indigo "AI colours" on only about 2% of Tailwind root pages. The stereotype is strongest in demos and vibe-coded landing pages, not the whole web. The mechanism is the durable claim; any specific colour is a snapshot.

That reframed the problem for me. My site didn't look AI-generated because a model touched it. It looked AI-generated because, on most of the decisions that make a page feel like *someone's*, nobody had decided anything.

## What AI actually changed

Three things are genuinely new, and they're where design now lives.

First, **design decisions moved into prompts and files.** A `DESIGN.md` contract, tokens, ban lists, reference screenshots — taste becomes something you write down, in a form an agent reads before it draws anything.

Second, **the interface can be composed at runtime.** An agent doesn't just fill in a page you designed; increasingly it assembles the screen itself, per user, per request. That makes "who decides what this looks like, and what are they allowed to use?" a product decision with trust consequences — and it's the question the new frameworks are really answering.

Third, **handmade became a signal.** As generated polish got cheap, real screenshots, specific copy and odd, deliberate details started reading as credibility. Competence stopped differentiating. Decisions do.

Platform design didn't stop meanwhile: Apple's Liquid Glass and Google's Material 3 Expressive push material and motion back into the systems layer. The next default is forming in that tension — and a model will eventually average it too.

## Who composes the screen? Three answers

Strip away the logos and the generative-UI field, as of late 2026, has settled into three control models. Everything else is a variation on where you sit in this triangle.

**Controlled.** You pre-build components; the agent chooses one and fills in data. Brand and accessibility are entirely yours. The agent cannot invent a layout — which is either the point or the limitation, depending on the surface.

**Declarative.** The agent emits a data description constrained to a catalog you approved; your app renders it with native components. No code crosses the wire. The catalog is the trust boundary — and designing it is real product work, because a basic catalog looks generic through any protocol.

**Open-ended.** A full mini-app in a sandboxed iframe. Maximum visual freedom, maximum accessibility burden, and usually someone else's distribution.

Underneath all three sits AG-UI, which is worth naming precisely because it's often miscategorised: it's the runtime event pipe — typed events, shared-state patches, human-in-the-loop pauses — not a UI format. It carries whichever model you choose.

## The frameworks, compared from a product seat

**A2UI (Google) — declarative.** An open protocol: the agent streams JSON naming components from your catalog, the host renders natively. It reached 1.0 in November 2026, with renderers for React, Angular, Lit, Flutter and SwiftUI (Jetpack Compose lagging at launch). Apache 2.0. This is the one I prototyped earlier, and the appeal is structural: brand, trust and cross-platform native feel stay with the host, which matters most when third-party agents compose inside your product. Watch: it's Google-led, catalog design is entirely on you, and there are no independent latency or reliability benchmarks yet.

**json-render (Vercel Labs) — declarative, JavaScript.** The same catalog idea, but a JS framework rather than a cross-platform wire protocol. Fast-growing, pre-1.0. If you're JS-only and iteration speed matters more than protocol portability, it's the pragmatic sibling. The trade is real: you give up the "any host renders this" property that makes A2UI interesting for partner ecosystems.

**CopilotKit + AG-UI — pipe plus controlled.** AG-UI hit 1.0 in September 2026 (MIT) and connects any agent backend to any front end; CopilotKit is the batteries-included stack on top — chat, generative UI, shared state, approvals. Best for putting an existing agent in front of users inside your app, fast. Watch: the ecosystem still leans on CopilotKit the company, with a commercial layer on top.

**Vercel AI SDK — controlled.** Generative UI as tool-call results rendered by your React components. Mature, huge adoption, and the production path is tool-part rendering — Vercel paused the RSC/`streamUI` approach, which is worth knowing before you build on older tutorials. Best for React teams shipping chat plus tool cards today. Watch: React-centric, and there's no catalog portability — the agent can't describe a layout you didn't pre-build.

**assistant-ui — controlled chat primitives.** An MIT React library where streaming, autoscroll, keyboard and accessibility behaviour are handled, and components are copied into your project so you own the pixels. Best when chat *is* the surface and you don't want to re-derive the hard interaction details.

**MCP Apps, including OpenAI's Apps SDK — open-ended.** An MCP server ships an interactive HTML interface that hosts — Claude, ChatGPT, VS Code and others — render in a sandboxed iframe. It was the first official MCP extension, stable in January 2026, and ChatGPT implements the standard with `window.openai` extras for things like checkout. Best for distribution inside other people's assistants and genuinely bespoke widgets. Watch: accessibility is entirely the widget author's problem — the biggest weakness versus catalog approaches — and host extras quietly erode portability.

**Thesys C1 — hosted declarative, flagged.** The fastest demo of "chat that answers with UI," but a proprietary API and DSL, with docs sitting under `/legacy/` paths as of late 2026. I couldn't verify its current direction, so: verify before betting on it. High lock-in either way.

**Tambo — the cautionary tale.** A React generative-UI toolkit with a genuinely nice distinction between generative and interactable components. Its cloud shut down in October 2026; the repo is archived, self-host only. Read it for patterns. Don't start a new build on it without owning the backend. In a field this young, vendor survival is a design constraint, not a footnote.

## Choosing: surface, trust, team

From a product seat, the choice decomposes into three questions.

**By surface.** Chat inside your product points controlled — assistant-ui, CopilotKit, the AI SDK. A dashboard or workflow wants controlled components plus shared state, or declarative when layout genuinely must vary per request. Inside someone else's assistant, it's MCP Apps, because distribution is the point. An agent composing consumer screens points declarative: A2UI if cross-platform and brand matter, json-render if you're JS-only.

**By trust.** Untrusted or third-party agents, regulated actions: catalog or controlled components, plus approval gates. Never model-generated code in your origin. A trusted first-party agent with a bespoke visualisation can have its iframe. And whatever the framework, anything side-effecting needs an approval surface — a place where a human sees the action, the risk, and an edit or undo, in the surface rather than via re-prompt.

**By team.** A React team shipping now: AI SDK with assistant-ui or shadcn-style components. An agent already on LangGraph: its front-end patterns or AG-UI. Multi-platform or partner agents: A2UI. No front-end team: CopilotKit, or MCP Apps if distribution is the goal.

And one warning about demos: app builders and hosted APIs win demos. Don't confuse demo speed with platform safety. Say which one you're optimising for.

The warning that outranks all of it: every option defaults to generic if your components are generic. The framework decides who can compose. Your catalog, tokens, type and copy decide whether it looks designed.

## Builders and design skills: the build-time half

Runtime composition is half the story. The other half is build time: Lovable, Bolt, v0 and Replit all export real code now, and all default to the same shadcn-flavoured look unless directed. They're part of the answer, not the answer.

The distinctive stack, such as it is, converged too: copy-in components you own (shadcn/ui and its registries), a `DESIGN.md` token contract the agent reads, a design skill that encodes direction — Anthropic's `frontend-design`, Impeccable, Taste Skill and their peers — plus reference screenshots and a screenshot-critique loop. Notice what that stack really is: decisions, written down, checked against output. The tooling is interchangeable. The writing-down is not.

## A small experiment, to keep this honest

Frameworks are claims. I wanted at least one piece of evidence that wasn't a vendor page, so I built the same four products six ways each — a dashboard (decide), an AI chat (delegate), a product page (desire), a mobile app (habit) — content locked, only the design language moving: 2011 texture, 2015 flat system, 2021 SaaS dark, the undirected AI default, the cream/serif over-correction, and a directed version where every choice is deliberate. Five raters scored screenshots blind, labels stripped, order shuffled. Honest caveat: the raters were AI personas, not humans, so treat the numbers as directional. The pattern is still hard to argue with.

The directed version won all four samples. The undirected AI default came last on all four, trust 0 against 2 everywhere. But the useful part is *how* the default fails, because it's different each time: on the dashboard it dresses a stock problem like a marketing page; in chat it's a wall of cheerful text with the decision buried at the bottom; on the product page it's competent and unmemorable — its home turf, which is exactly the problem; in the mobile app, gradient chips and sparkle badges actively hide the like and save buttons. Genre competence, zero authorship.

Two findings surprised me. The cream-and-serif over-correction finished second on every sample in screenshots — calm type photographs well, though whether it survives a task where urgency must jump out is a different question, which is why the rubric I used has separate look and fit passes. And the historical eras compressed into a middle band: flat, dark SaaS, even skeuomorphic. Answers once, costumes now.

I also built the same briefing through the three control models, same skin, with an inspector showing exactly what crossed the boundary each time. In the declarative version, one message asks for raw HTML — a sponsored button the agent invented. The host refuses it, in the open, because it isn't in the catalog. That refusal was the highest-scoring moment in the exercise. All three models were equally safe by construction. The one that *showed* its boundary scored highest. People trust the boundary they can see.

That's the line I'd put on a wall: **the catalog is the trust boundary, not the prompt.**

## What to actually do

None of this needs a new tool. Direction is the work, and it's mostly writing things down.

Decide the design system before prompting — type pairing, colour with a reason, density, radius. Put it in a file the agent reads, with the defaults explicitly banned. Give references, not adjectives: screenshots of the thing you mean beat the word "premium" every time. Use the motivated-move test on every flourish: does it orient the user, communicate real state, or reduce friction? If not, delete it. And close the loop — screenshot what the agent made, critique it against the contract, iterate. A few hundred tokens of direction beat a bigger model.

For agent surfaces: chat has to earn its place. Show state, not tokens — "checking orders, inventory, channels," not a typing shimmer. Put provenance next to the number it supports. Put the approval next to the risk, with edit and undo in the surface. The directed chat in my samples scored highest of anything I built, and nothing in it is exotic. It's just decisions, visible.

## The repo

Everything above is public and meant to be argued with: the history, the framework comparison, the four samples in six eras, the control-model demos with their inspectors, the blind scores with their caveats, and the rubric — *Composed or Converged?* — for judging whether a design was decided or averaged.

- Repo: https://github.com/mugenjoka1234/awesome-ai-frontend-design
- Research wiki behind it: https://github.com/mugenjoka1234/ai-research-wiki

It's an awesome-list in the old GitHub sense — curated, opinionated, open to contributions. Defaults rotate; one framework on my list shut down while I was researching it. The next convergence is already forming, and it will look tasteful, and everyone will copy it, and then a model will average it.

My friend was right about the site. He was also, without meaning to, pointing at the most interesting design question of the next few years. When anyone can generate a competent interface, competence stops being the signal.

Decisions are.
