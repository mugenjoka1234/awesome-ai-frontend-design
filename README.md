# Awesome AI Frontend Design

A field guide to designing front ends in the AI age — how we got here, why so much of it looks the same, and the patterns, frameworks, skills and examples that help it not.

## Why this exists

I built my personal site with AI help and sent it to a friend who leads engineering teams. He was kind about the content and blunt about the rest: it looked dated, it looked AI-generated, and it undersold the work behind it.

He was right. The strange part was that I couldn't immediately say *why* he was right. The site had cards, clean type, sensible spacing. Nothing was broken. It just felt like it could have been anyone's site, about anything.

So I started pulling on that thread. What makes a page read as "AI made this"? Which of those signals are new, and which ones did we inherit from a decade of SaaS landing pages that already looked alike before any model touched them? And when an agent is composing the interface at runtime — not just helping you build it — what should a product person actually choose between?

This repo is what I found, organised so other people can use it and add to it. It is a curation, not a collection: if something is here, there's a reason, and the reason is written next to it.

## Contents

- [The short history](#the-short-history-how-we-got-a-default-look)
- [Why AI output looks like AI output](#why-ai-output-looks-like-ai-output)
- [Patterns worth stealing](#patterns-worth-stealing)
- [When the agent builds the UI](#when-the-agent-builds-the-ui)
- [Getting a distinctive front end out of AI tools](#getting-a-distinctive-front-end-out-of-ai-tools)
- [Skills, plugins and repos](#skills-plugins-and-repos)
- [Reading](#reading)
- [Examples in this repo](#examples-in-this-repo)
- [Contributing](#contributing)

## The short history: how we got a default look

Most readers already know this story in pieces. It helps to see it as one line, because the "AI look" turns out to be the last step of a much older convergence.

**2010–2013, flat wins.** Responsive design (2010) meant one layout for every screen. Microsoft's Metro and then iOS 7 (2013) stripped out leather, felt and gloss. Interfaces became type, colour and space. That was a genuine liberation — and it also removed a lot of the texture that used to make products look different from each other.

**2014–2018, systems win.** Google's Material Design (2014) turned a style into rules: grid, spacing, elevation, motion. Design systems spread because teams needed consistency at scale. The side effect nobody voted for: everyone's buttons, cards and shadows started obeying the same physics.

**2019–2022, the SaaS look.** Stripe's animated gradient, then Linear, Vercel and Raycast on near-black grounds with hairline borders, one neutral grotesque (usually Inter), a soft glow and a bento grid of screenshots. It signalled precision. It was also copied so widely that by 2022 it signalled "startup" more than it signalled any particular company. Glassmorphism and mesh gradients rode along.

**2023–now, the model averages all of it.** Train a model on a decade of converging design and ask it for a landing page with no further direction, and you get the centre of that distribution: Inter, an indigo or violet primary, a centred hero, three identical feature cards, a sparkle icon. Anthropic has a name for the mechanism — *distributional convergence* — and it's the most useful idea in this whole repo. The model isn't being lazy. Nobody made a decision, so it made the average one.

Two things follow. First, the tells rotate: flee purple and you land in the current over-correction (warm cream, editorial serif, terracotta), which already reads as a default too. Second, the fix is not a better adjective in the prompt. It's making the decisions yourself — type, colour roles, layout, what *not* to include — and handing those to the tool.

Longer version, with sources: [docs/history.md](docs/history.md).

## Why AI output looks like AI output

No single item below convicts a page. It's the cluster.

- **Colour** — indigo/violet primary with no brand reason; purple-blue-pink gradients on buttons, text and background at once; glow orbs; dark mode by default.
- **Type** — one sans doing every job; gradient-filled headline words; everything centred; hierarchy carried by size alone.
- **Layout** — pill, centred hero, two buttons, greyed logo row, three identical cards, pricing with the middle tier highlighted, gradient CTA. Cards inside cards. One corner radius for everything.
- **Furniture** — monospace all-caps eyebrows over every heading, numbered markers on things that aren't steps, pulsing dots and fake telemetry on static screens.
- **Icons and imagery** — emoji as icons in identical rounded squares; a sparkle for every AI feature; no real screenshot of the product.
- **Copy** — Elevate, Supercharge, Unleash. "It's not just X, it's Y." Invented stats. Helper text that describes the prompt instead of helping the user.
- **Interaction** — a chat box bolted onto a product that needed a form or a table; every section fading in on scroll; motion that communicates no state.

The antidote I keep coming back to is Taylor Finley's "motivated move": every flourish has to orient the user, communicate real state, or reduce friction. Otherwise delete it.

## Patterns worth stealing

The admired AI products mostly avoid chat-box-everywhere. What they do instead:

- **Canvas / artifact** — chat holds intent, a separate surface holds the work, with versions and export (Claude Artifacts, Gemini Canvas).
- **Inline AI** — help appears where the work already is: selection toolbar, slash menu, in-buffer diff (Notion AI, Cursor).
- **Structured cards** — comparisons and entities as scannable components, not paragraphs (Perplexity).
- **Citations next to claims** — provenance as design, not a footnote (Perplexity's numbered sources).
- **Approval surfaces** — before an agent does something irreversible, show what, why, and how to undo it; edit-before-execute beats yes/no.
- **Streaming state, not just tokens** — "Searching → Reading → Writing" tells the user where they are.
- **Editable output** — let people fix the thing directly instead of re-prompting the whole thing.
- **Ambient capture** — Granola's notepad-first meeting notes; AI invisible until the value moment.
- **Command palette** — keyboard-first, AI as one command among many (Linear, Raycast).
- **Empty states that teach** — a blank prompt box hands the hardest work (articulating the ask) to the user. Contextual, working starter prompts fix that.

## When the agent builds the UI

Generative UI consolidated into three control models. Choosing between them is a product decision about trust and brand, not a framework preference.

- **Controlled** — the agent picks from components you built and fills in the data. Vercel AI SDK tool parts, CopilotKit, assistant-ui. You own every pixel; the agent can't invent a layout.
- **Declarative** — the agent describes UI as data against a catalog you approved; your app renders it natively. Google's A2UI (1.0, Nov 2026) and Vercel Labs' json-render. The catalog is the trust boundary: worst case, the agent composes approved pieces badly.
- **Open-ended** — a whole mini-app in a sandboxed iframe inside someone else's assistant. MCP Apps, which OpenAI's Apps SDK now implements. Most freedom, most accessibility burden, best distribution.

AG-UI sits underneath all three as the event pipe between agent and front end; it isn't a UI format.

Rough guide: chat inside your product → controlled. Layout that must vary per request, or third-party agents inside your host → declarative catalog. Your product inside ChatGPT or Claude → MCP Apps. Full comparison, limitations and maturity notes: [docs/frameworks.md](docs/frameworks.md).

One warning that applies to all three: the framework decides who can compose. Your catalog, tokens, type and copy decide whether it looks designed. A generic catalog produces generic UI through any protocol.

## Getting a distinctive front end out of AI tools

App builders (Lovable, Bolt, v0, Replit) export real code and are genuinely fast. They also default to the same shadcn look unless directed, because that is the centre of their distribution too. What works, from Anthropic's and OpenAI's own guidance and a lot of trial and error:

1. **Write the design plan before the code.** Named colours with roles, a type pair, a layout concept, three principles specific to this brief. Check it against the cliché list, then build.
2. **References beat adjectives.** "Modern and clean" gets you the average. Screenshots of work you admire, annotated with *why*, get you a direction. Ask for two or three divergent directions, pick one, then converge.
3. **Tokens as a contract.** A `DESIGN.md` with semantic colour roles, type roles, radius, spacing — and an explicit ban list.
4. **Compose from a catalog, don't free-generate.** shadcn-style copy-in components plus a registry/MCP so the agent installs real components. This is the build-time version of the A2UI catalog idea.
5. **Spend your distinctiveness budget on type and motion.** A display face with a point of view, one dominant colour with a sharp accent, two or three intentional motions under 300ms.
6. **Critique loops.** Have the agent screenshot its work at several widths and audit it against the plan. Taste here is curation of attempts, not first output.
7. **Real content early.** Placeholder copy produces placeholder structure, and invented stats.

## Skills, plugins and repos

- [anthropics/skills](https://github.com/anthropics/skills) — includes `frontend-design`, Anthropic's art-direction skill; the two-pass plan-then-review approach above comes from here.
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable) — design commands plus a detector for AI tells.
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) — art direction with reference images and a browser check.
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — searchable styles, palettes, font pairings and UX rules.
- [emilkowalski/skills](https://github.com/emilkowalski/skills) — design-engineering and animation taste from the Linear/Vercel school.
- [shadcn/ui](https://github.com/shadcn-ui/ui) — copy-in components, registry protocol, MCP server so agents install real components.
- [motiondivision/motion](https://github.com/motiondivision/motion) — the animation engine under most of the animated component libraries.
- [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) — the A2UI spec and renderers.
- [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) and [CopilotKit](https://github.com/copilotkit/copilotkit) — the agent-to-front-end event protocol and stack.
- [vercel-labs/json-render](https://github.com/vercel-labs/json-render) — declarative catalog UI for JS.
- [assistant-ui](https://github.com/assistant-ui/assistant-ui) — composable chat primitives; you own the pixels.
- Figma's official MCP server — design context, variables and Code Connect for agents.

Star counts move fast and some are inflated; check recent commits and read a skill's files before running it. Two cautionary tales: Tambo's cloud shut down in Oct 2026 (repo archived, self-host only) and Vercel paused AI SDK RSC/`streamUI` in favour of tool-part rendering. Maturity is part of the evaluation.

## Reading

- *Improving frontend design through Skills* — Anthropic, Nov 2025. Distributional convergence, named by the people who make the model.
- *LLM UI Smells and How to Avoid Them* — Taylor Finley. Eight smells and the motivated-move rule.
- *How to Spot AI Slop in Design* — Michael Damoah. The visual tell catalogue.
- NN/g on AI chatbots, scannable answers, and handmade design as a trust signal.
- *Guidelines for Human-AI Interaction* — Microsoft, CHI 2019. Still the canon.
- Google PAIR's People + AI Guidebook.
- A2UI 1.0 announcement (Google, Nov 2026); MCP Apps proposal (Nov 2025); AG-UI protocol post (CopilotKit).
- Rauno Freiberg and Emil Kowalski on interaction craft and animation restraint — the floor that makes non-AI products feel designed.

Full list with dates and one-line takeaways: [docs/reading.md](docs/reading.md).

## Examples in this repo

Four locked samples — one per job a front end does — each rendered in six
design eras, so differences are about the approach, not the content.
Why four, and what each measures: [docs/sample-types.md](docs/sample-types.md).

- **Dashboard — decide:** [era gallery](examples/era-gallery/) — a
  small-business morning briefing, one approve/edit/reject decision.
- **AI chat — delegate / approve:** [ai chat](examples/ai-chat/) — the same
  decision handled conversationally.
- **Product story — desire:** [product story](examples/product-story/) — a
  fictional pair of earbuds, one configure-and-buy decision.
- **Mobile app — habit / identity:** [mobile app](examples/mobile-app/) — a
  fictional photo app, like/save/create/profile tasks in a phone frame.

Then Axis B, who composes: [control models](examples/control-models/) —
the same briefing through controlled components, a declarative A2UI-style
catalog, and a sandboxed mini-app, each with a payload inspector showing
exactly what crossed the boundary.

Blind scoring (labels stripped, randomised, screenshots):
[examples/BLIND-SCORES-2026-12-28.md](examples/BLIND-SCORES-2026-12-28.md)
and [examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md](examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md).
Rubric: *Composed or Converged?* in [docs/rubric.md](docs/rubric.md).
Status and build notes: [examples/README.md](examples/README.md).

## Contributing

Trends move, defaults rotate, and this list will go stale without help. Additions, corrections and "this is dead now" reports are all welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first — the short version is: one entry per pull request, say why it belongs, disclose if it's yours, and no entries that read like they were generated to promote something. Given the subject of this repo, that last one is enforced with some feeling.

## Licence

The list and docs are CC0. Example code, when it lands, will be MIT unless a folder says otherwise.
