# When the agent builds the UI: choosing a framework

Status checked Dec 2026. This field moves quarterly; date anything you cite.

## The three control models

**Controlled** — you pre-build components; the agent chooses one and fills in data. Brand and accessibility are entirely yours. The agent cannot invent a layout, which is either the point or the limitation.

**Declarative** — the agent emits a data description constrained to a catalog you approved; your app renders it with native components. No code crosses the wire. The catalog is the trust boundary, and designing it is real product work: a basic catalog looks generic through any protocol.

**Open-ended** — a full mini-app in a sandboxed iframe. Maximum visual freedom, maximum accessibility burden, and usually someone else's distribution.

AG-UI is the runtime event pipe under all three (typed events, shared-state patches, human-in-the-loop pauses), not a UI format.

## The options, plainly

### A2UI (Google) — declarative
Open protocol; agent streams JSON naming components from your catalog, host renders natively. Reached 1.0 in Nov 2026; renderers for React, Angular, Lit, Flutter, SwiftUI (Jetpack Compose lagging). Apache 2.0. Best when brand, trust and cross-platform native feel matter, or third-party agents compose inside your host. Watch: Google-led, catalog design is on you, no independent latency/reliability benchmarks yet.

### AG-UI + CopilotKit — pipe plus controlled
AG-UI 1.0 (Sep 2026, MIT) connects any agent backend to any front end; CopilotKit is the batteries-included stack on top (chat, generative UI, shared state, approvals). Best for putting an existing agent in front of users inside your app, fast. Watch: ecosystem still leans on CopilotKit the company; commercial layer on top.

### Vercel AI SDK — controlled
Generative UI as tool-call results rendered by your React components. Mature, huge adoption. RSC/`streamUI` is paused; tool-part rendering is the production path. Best for React teams shipping chat plus tool cards today. Watch: React-centric, no catalog portability — the agent can't describe new layouts.

### MCP Apps (incl. OpenAI Apps SDK) — open-ended
An MCP server ships an interactive HTML interface that hosts (Claude, ChatGPT, VS Code and others) render in a sandboxed iframe. First official MCP extension, stable Jan 2026; ChatGPT implements the standard, with `window.openai` extras for checkout and the like. Best for distribution inside other people's assistants and bespoke widgets. Watch: accessibility is entirely the widget author's problem; host extras erode portability.

### json-render (Vercel Labs) — declarative, JS
Same catalog idea as A2UI, but a JavaScript framework rather than a cross-platform wire protocol. Fast-growing, pre-1.0. Best if you're JS-only and iteration speed matters more than protocol portability.

### assistant-ui — controlled chat primitives
MIT React library: streaming, autoscroll, keyboard and accessibility behaviour handled; components copied into your project so you own the pixels. Best when chat *is* the surface.

### LangGraph front-end — controlled, graph-shaped
UI mirrors agent structure: node cards, state regions, interrupts as first-class approval pauses. Best for workflow/pipeline agents and control planes, not consumer chat.

### Thesys C1 — hosted declarative
Fastest demo of "chat that answers with UI." Proprietary API and DSL, docs under `/legacy/` paths as of late 2026 — verify current direction before betting on it. High lock-in.

### Tambo — cautionary tale
React generative-UI toolkit with a nice generative-vs-interactable distinction. Cloud shut down Oct 2026, repo archived, self-host only. Read it for patterns; don't start a new build on it without owning the backend.

## Choosing, from a product seat

- **By surface.** Chat in your product → controlled (assistant-ui, CopilotKit, AI SDK). Dashboard/workflow → controlled plus shared state, or declarative when layout must vary per request. Inside someone else's assistant → MCP Apps. Agent composing consumer screens → A2UI if cross-platform/brand matter, json-render if JS-only.
- **By trust.** Untrusted or third-party agents, regulated actions → catalog or controlled components plus approval gates; never model-generated code in your origin. Trusted first-party agent, bespoke visualisation → iframe is fine. Anything side-effecting needs an approval surface whatever the framework.
- **By team.** React team shipping now → AI SDK + assistant-ui/shadcn. Agent already on LangGraph → its front-end or AG-UI. Multi-platform or partner agents → A2UI. No front-end team → CopilotKit, or MCP Apps if distribution is the point.
- **By demo honesty.** App builders and hosted APIs win demos. Don't confuse demo speed with platform safety; say which one you're optimising for.

And the warning that outranks all of it: every option defaults to generic if your components are generic. The framework decides who can compose. Your catalog decides whether it looks designed.
