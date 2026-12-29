# Frameworks, mechanically: what actually crosses the wire

Status checked Dec 2026. This field moves quarterly; date anything you cite.
Companion to [`frameworks.md`](frameworks.md) (the short choosing guide) and
the demos in [`../examples/control-models/`](../examples/control-models/)
(same briefing composed three ways, with a payload inspector). Diagrams:
[`../examples/control-models/diagrams.html`](../examples/control-models/diagrams.html),
PNGs in `../examples/control-models/diagrams/`.

## The mechanical question

"Generative UI" arguments usually stay at the level of taste: agent-built
screens versus hand-built screens. That is not where these frameworks differ.
They differ in three mechanical choices, and everything else — brand control,
accessibility, lock-in, failure modes — follows from them:

1. **What crosses the wire?** A tool call naming a component you built, a JSON
   description of a layout, a stream of typed events, or a whole HTML app.
2. **Who renders it, and with whose code?** Your components in your origin,
   your renderer mapping catalog types to native widgets, or someone else's
   code inside a sandboxed frame.
3. **How does the user's action get back?** As a tool result, an action
   event, a shared-state patch, or a message across a frame boundary — and
   who validates it before anything side-effecting happens.

Ask those three of any framework and the marketing falls away. A fourth
question decides whether the result looks designed: **who owns the parts list**
(the catalog, the component set, the tokens). No protocol supplies that.

One framing note, because it causes real confusion: **AG-UI is not a UI
format.** It is the event pipe — typed events, shared-state patches,
human-in-the-loop pauses — that can carry any of the payloads below. Comparing
"AG-UI versus A2UI" is comparing a road with a truck.

## The three control models, in payload terms

**Controlled.** The agent emits a tool call: a name plus arguments
(`show_decision_card` with risk, recommendation, options). Your code already
contains the component that name maps to; the agent only chose it and filled
it in. Layout was decided when a developer wrote the component, not at
runtime. The user's click returns as a tool result. Trust boundary: the tool
schema — arguments are data, never markup.

**Declarative.** The agent emits a data description of a layout — component
types, nesting, data bindings — restricted to a catalog you approved. Your
renderer turns each type into a native component. The agent composes order,
grouping and emphasis at runtime, but can only use parts that exist in the
catalog; a request for a type outside it is rejected, visibly, by the
renderer. The user's action returns as an event naming the component and what
happened. Trust boundary: the catalog itself.

**Open-ended.** A server ships a complete mini-app — HTML, CSS, JavaScript —
which the host runs in a sandboxed iframe. The host sends data in; the app
sends actions back; nothing else crosses. The app's author, not the agent at
runtime and not the host, decided every pixel. Trust boundary: the sandbox
and the message channel.

The demos in `examples/control-models/` run the same briefing through all
three, with an inspector showing the exact payload in each case. The diagrams
in `examples/control-models/diagrams/` draw the same flows.

---

## The frameworks, one card each

### A2UI (Google) — declarative, as a wire protocol

- **What crosses the wire:** a stream of JSON messages, not one document.
  `createSurface` opens a named surface against a catalog ID;
  `updateComponents` sends a flat list of components, each with an ID, a
  catalog type, properties and child IDs (a `root` ties them together);
  `updateDataModel` sends the data separately, and component properties bind
  to paths in that data model; `deleteSurface` tears it down. Version 1.0
  adds bidirectional function calls (`callRendererFunction` /
  `callAgentFunction`). It rides on other transports — A2A, AG-UI, MCP, any
  JSON carrier — with MIME type `application/a2ui+json`.
- **Who renders:** the host app, mapping catalog types to its own native
  widgets. Renderers exist for React, Angular, Lit, Flutter and SwiftUI;
  Jetpack Compose was still on v0.9.1 at the 1.0 launch. No code crosses the
  wire, so there is nothing for the agent to execute in your origin.
- **State, both ways:** layout and data are separate channels, which is the
  quiet mechanical advantage. Live values can update through
  `updateDataModel` without re-sending layout, and because binding happens on
  the host, sensitive values can be bound server-side without the model ever
  seeing them. User actions return as events; 1.0 function calls carry
  guards (`allowedCallers`, `requiresUserActivation`) so a renderer function
  can demand a real user gesture.
- **Tool calling back:** through the carrying transport and the 1.0 function
  calls, not through the components themselves. A button in the catalog can
  trigger an approved function; it cannot invent one.
- **Theming and tokens:** entirely the host's. The catalog names component
  *types*; your design system decides what a `DecisionCard` looks like. The
  shipped Basic Catalog (18 components, 14 functions) is a starting vocabulary,
  not a look — ship it unstyled and the result reads generic through a
  perfectly good protocol.
- **Accessibility:** 1.0 adds accessibility support (vendor claim), but the
  real quality is whatever your catalog components already have. That is the
  structural advantage over iframes: if your components are accessible, every
  agent-composed screen inherits it.
- **Lock-in and maturity:** Apache 2.0, open spec, reached 1.0 (first stable)
  on 11 Nov 2026. Still a Google project — CLA required, no foundation
  handoff found — and SDK package versions lag the protocol number. Named
  adopters (Atlassian, Alation, Bloomberg, ByteDance) are vendor claims. No
  independent latency or reliability benchmarks exist yet.
- **Differs from its nearest neighbour (json-render) in one line:** A2UI is a
  cross-platform wire protocol with surfaces, a separate data model and
  function calls; json-render is a JavaScript framework solving the same
  catalog problem inside one ecosystem.
- **Main limitation:** the catalog is real product work that nobody can do for
  you. Too small and every screen looks like the basic catalog; too large and
  the model composes badly and your team maintains a second design system.
  Android lag also means "cross-platform" is currently "cross-platform except
  the platform you may care about."
- **How it could improve / what to watch:** Jetpack Compose reaching 1.0,
  Gemini's own renderer catching up from 0.9.1, a foundation handoff or
  second-vendor governance, and any independent benchmark of composition
  quality (how often models produce valid, sensible layouts from a given
  catalog). Catalog-design tooling — linting, previewing, evaluating a
  catalog before shipping it — is the missing layer.
- **Choose when:** third-party or partner agents compose inside your host,
  the same agent must render natively on several platforms, or brand and
  trust requirements rule out shipping code. Sources:
  https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences ·
  https://docs.cloud.google.com/gemini/enterprise/docs/a2ui-agents/a2ui-component-gallery-reference

### json-render (Vercel Labs) — declarative, as a JS framework

- **What crosses the wire:** a flat JSON spec — a `root` plus an `elements`
  map — where each element names a catalog component and its props. You define
  the catalog with `defineCatalog` (Zod schemas); the framework generates the
  prompt that teaches the model the catalog, and the model emits spec, not
  code. Progressive rendering uses SpecStream: JSONL patches that fill the
  spec in as tokens arrive, so the screen assembles instead of popping.
- **Who renders:** your registry maps catalog types to your components.
  Renderers cover React, Vue, Svelte, Solid and React Native, plus PDF, email
  and video — the same spec can become a screen or a document. It does not
  call a model itself; you bring the model and the streaming.
- **State, both ways:** state lives in your app and your components; the spec
  describes structure and props. There is no separate data-model channel with
  server-side binding in the A2UI sense — if a value must not reach the model,
  that is your architecture to arrange, not the framework's.
- **Tool calling back:** your components' event handlers, as in any React app.
  The framework's job ends at rendering the spec; actions are ordinary app
  code.
- **Theming and tokens:** yours, through your components. Same warning as
  A2UI: the catalog's quality is the ceiling.
- **Accessibility:** your components', inherited the same way as A2UI.
- **Lock-in and maturity:** Apache-2.0, created 14 Jan 2026, fast-growing
  (~17.5k stars by Sep 2026, secondary count) but pre-1.0 (0.x) — breaking
  changes are possible, though the blast radius is an npm update, not a
  protocol migration. An MCP Apps package lets the same catalog render inside
  Claude/ChatGPT, which is a genuinely useful bridge.
- **Differs from its nearest neighbour (A2UI) in one line:** same catalog
  idea, opposite bet — a framework you install today in a JS app, rather than
  a protocol other people's agents and platforms implement.
- **Main limitation:** JS-only, and the catalog is coupled to your codebase
  and your prompt. There is no wire contract a partner's agent can target, and
  no native mobile renderer beyond React Native.
- **How it could improve / what to watch:** a 1.0 with a stability promise,
  and whether the spec format converges with A2UI's or stays a dialect. If
  they converge, the choice stops mattering; if they don't, catalogs become
  the thing you port.
- **Choose when:** you are JS-only, layout must vary per request, and
  iteration speed matters more than protocol portability. Source:
  https://github.com/vercel-labs/json-render/blob/main/apps/web/content/docs/index.mdx

### CopilotKit + AG-UI — the pipe, plus a controlled stack on top

- **What crosses the wire:** events, not layouts. The client POSTs a
  `RunAgentInput` — messages, the frontend tools it offers, shared state,
  context — and the agent streams back roughly 31 typed event types (AG-UI
  1.0): text, tool calls, `STATE_DELTA` patches, reasoning, and
  human-in-the-loop pauses. The payload inside those events can be a
  controlled tool call, an A2UI surface, or an MCP Apps widget; AG-UI carries
  all three control models.
- **Who renders:** CopilotKit's React (also Angular, Vue, React Native, Slack,
  Teams) components, or yours. In the default controlled pattern
  (`useFrontendTool`), you register a component as a tool; the agent calls it
  with data and your layout renders.
- **State, both ways:** this is AG-UI's real mechanical contribution. Shared
  state is a first-class channel: the agent patches state with deltas, the UI
  re-renders, user edits flow back the same way, and streams are resumable.
  The screen and the agent hold one state object instead of exchanging
  snapshots and hoping.
- **Tool calling back:** frontend tools are the mechanism — the agent invokes
  UI-side capabilities, and approval pauses let a human approve, edit or
  reject before a side effect runs. That pause is a protocol event, not a
  chat convention.
- **Theming and tokens:** yours; CopilotKit supplies behaviour and chrome you
  can style or replace.
- **Accessibility:** your components'. The stack does not solve it for you.
- **Lock-in and maturity:** AG-UI 1.0 released 17 Sep 2026, MIT, created by
  CopilotKit; adoption by Google/Microsoft/AWS/LangChain/Mastra/PydanticAI is
  claimed by the vendor and secondary sources. The protocol is open, but the
  ecosystem still leans on CopilotKit the company, and there is a commercial
  layer on top. Protocol lock-in is low; gravity lock-in is the thing to
  watch.
- **Differs from its nearest neighbour (Vercel AI SDK) in one line:** the AI
  SDK connects a model to your React app; AG-UI connects *any agent backend*
  to *any frontend*, with shared state and approval pauses as protocol
  events rather than app code.
- **Main limitation:** it is infrastructure, and infrastructure does not make
  screens look designed. You still build every component, and the
  batteries-included path pulls you toward one vendor's stack.
- **How it could improve / what to watch:** implementations that are not
  CopilotKit's (that is what makes a protocol real), and whether shared-state
  semantics stay consistent across agent frameworks or fragment into dialects.
- **Choose when:** an agent already exists (LangGraph, CrewAI, Mastra,
  PydanticAI, ADK) and needs to face users inside your app, fast, with
  approvals. It is also the pragmatic transport even if A2UI supplies the
  payloads. Sources:
  https://www.copilotkit.ai/blog/ag-ui-protocol-bridging-agents-to-any-front-end ·
  https://github.com/copilotkit/copilotkit

### Vercel AI SDK tool parts — controlled, inside React

- **What crosses the wire:** a streamed message made of typed *parts*. When
  the model calls a tool, the part carries the tool name, its input as it
  streams in, and eventually its output; part states move from
  `input-streaming` to `output-available`, with approval states in v6+. Your
  client code switches on the part type and renders your React component.
  There is no layout description anywhere — the component was written by a
  developer, in advance, for exactly this tool.
- **Who renders:** your React components, in your origin. AI Elements provides
  shadcn-style AI components if you want a starting set.
- **State, both ways:** ordinary React state plus the message stream. The
  model sees tool results you return; there is no shared-state protocol, so
  keeping a dashboard and an agent in sync is your code.
- **Tool calling back:** the tool result is the return path, and approval
  states let the user confirm before a tool executes. Side effects live in
  your tool implementations, where you can gate them.
- **Theming and tokens:** entirely yours — it is just your app.
- **Accessibility:** entirely yours, for better and worse.
- **Lock-in and maturity:** Apache-2.0, provider-agnostic, huge adoption
  (~124M npm downloads/month for `ai`, Oct 2026, secondary). The important
  status fact: RSC/`streamUI` — the earlier approach that streamed actual
  components from the server — is paused/experimental, and Vercel recommends
  tool-part rendering for production. The mainstream retreated from
  "stream components" to "model picks, app renders," for concrete reasons:
  flicker and remounts, suspense crashes, quadratic transfer.
- **Differs from its nearest neighbour (assistant-ui) in one line:** the AI
  SDK is the model-and-streaming layer; assistant-ui is the chat surface that
  sits on top of it (or on other runtimes). They compose more than compete.
- **Main limitation:** React/Next-centric, no catalog portability, and the
  agent cannot describe a layout nobody pre-built. Every new screen shape is
  a code change and a deploy.
- **How it could improve / what to watch:** whether tool parts grow a
  declarative sibling (json-render is Vercel Labs' answer in that direction),
  and whether approval/state patterns standardise across frameworks instead
  of being re-implemented per app.
- **Choose when:** a React team shipping chat plus tool cards today. This is
  the pattern most developers learn first, and for a first-party agent in
  your own product it is often simply enough. Source:
  https://vercel.com/new/heam/templates/next.js/rsc-genui

### assistant-ui — controlled chat primitives

- **What crosses the wire:** whatever your runtime sends — it has runtimes
  for the AI SDK, LangGraph, AG-UI, A2A and ADK. assistant-ui's own layer is
  the message model the chat surface renders: streaming text, tool calls
  rendered as your components, approval cards, elicitation forms.
- **Who renders:** composable React primitives for the chat surface itself —
  thread, composer, message parts — with styled components copied into your
  project via the shadcn registry, so you own the pixels and can edit the
  source. The unglamorous behaviours are the product: streaming, autoscroll,
  keyboard handling, focus management.
- **State, both ways:** the runtime owns agent state; assistant-ui owns
  conversation UI state. Generative UI here means tool/JSON results mapped to
  your components — controlled model, chat-shaped.
- **Tool calling back:** through the runtime's tool mechanism; approval cards
  and forms give the user a structured way to answer instead of typing "yes"
  into a chat box.
- **Theming and tokens:** yours, because the components live in your repo.
- **Accessibility:** built-in behaviours are its selling point — the chat
  mechanics most teams get wrong (scroll anchoring, keyboard, announcements)
  are handled. Your custom tool components still carry their own burden.
- **Lock-in and maturity:** MIT, active, YC-backed, ~14k stars (secondary,
  late 2026). React-only. Lock-in is low precisely because the code is copied
  in, not imported as a black box.
- **Differs from its nearest neighbour (CopilotKit) in one line:** CopilotKit
  is a full agent-frontend stack with its own protocol; assistant-ui is a
  chat surface that plugs into whichever runtime you already have.
- **Main limitation:** it solves the chat surface, not composition. If chat is
  not your surface — a dashboard, a workflow, an ambient tool — it has little
  to offer, and it will not make a generic tool card look designed.
- **How it could improve / what to watch:** how far its generative-UI and
  elicitation patterns go beyond chat, and runtime coverage as protocols
  consolidate.
- **Choose when:** chat *is* the product surface and you want
  production-grade chat behaviour without building it. Sources:
  https://github.com/assistant-ui/assistant-ui ·
  https://www.assistant-ui.com/components

### MCP Apps, including the OpenAI Apps SDK — open-ended

- **What crosses the wire:** an app. An MCP server declares a `ui://` resource
  — an HTML interface — alongside its tools. When a tool runs, the host
  (Claude, ChatGPT, VS Code Copilot, Microsoft 365 Copilot, Cursor and
  others) renders that HTML in a sandboxed iframe and bridges it to the
  server with JSON-RPC (`ui/*` methods). Three data channels matter:
  `structuredContent` (seen by model and widget), `content` (the model's
  narration), and `_meta` (widget-only — where anything the model should not
  see belongs).
- **Who renders:** the widget's own code, inside the frame. The host controls
  the container, display modes (inline, fullscreen, picture-in-picture) and
  consent; the author controls everything inside the rectangle.
- **State, both ways:** tool-result driven, not token-streamed. The widget
  can call tools back through the bridge, and UI-initiated tool calls require
  user consent. There is no shared-state channel with the host beyond what
  the bridge messages carry.
- **Tool calling back:** yes — that is the point of the bridge — but every
  call is auditable JSON-RPC, and permissions (camera, microphone, clipboard)
  are declared up front.
- **Theming and tokens:** the host passes theme context in; inside the frame,
  styling is the author's. OpenAI offers `@openai/apps-sdk-ui` to match
  ChatGPT's container. Matching the host is a courtesy you implement, not a
  property you inherit — the same widget in five hosts is five chances to
  look foreign.
- **Accessibility:** entirely the widget author's burden, inside iframe
  constraints. This is the model's biggest weakness: the host cannot fix a
  widget's focus order, contrast or labels, and no audits of widget
  accessibility were found in the research.
- **Lock-in and maturity:** MCP Apps became the first official MCP extension
  (stable spec 26 Jan 2026, proposed by Anthropic, OpenAI and the MCP-UI
  creators). ChatGPT implements the standard via `_meta.ui.resourceUri` and
  the `ui/*` bridge, keeping `window.openai` for extras — checkout, file
  upload, modals, widget state. Write to the standard and lock-in is the
  lowest of any option here; use the extras and you are building a ChatGPT
  app with extra steps. Safety rests on deny-by-default CSP
  (`default-src 'none'` if undeclared), pre-declared templates hosts can
  review, and consent for tool calls.
- **Differs from its nearest neighbour (A2UI) in one line:** A2UI sends a
  description and the host renders it natively; MCP Apps sends the rendered
  thing itself and the host sandboxes it — composition versus shipment.
- **Main limitation:** you are a guest in someone else's product. Distribution
  is the benefit and the dependency: host review, host chrome, host roadmap.
  And the accessibility and brand-consistency costs are structural, not
  incidental.
- **How it could improve / what to watch:** host support for passing richer
  design context (tokens, not just light/dark), accessibility requirements in
  host review, and whether `window.openai`-style extras get standardised or
  keep eroding portability.
- **Choose when:** your product should live inside other people's assistants,
  or the visualisation is genuinely bespoke — a map, a configurator, a chart
  no catalog would justify. Not for embedding an agent in your own product.
  Sources: https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/ ·
  https://developers.openai.com/plugins/build/chatgpt-ui

### Thesys C1 — hosted declarative (unverified)

Treat this card as a caution, not a recommendation. The research could not
verify C1's current status or pricing, and that unverifiability is itself the
finding.

- **What crosses the wire:** your prompt goes to a hosted, OpenAI-compatible
  endpoint; their model returns a proprietary UI DSL; their React SDK renders
  it as interactive components. You can register custom components with Zod
  schemas for domain UI. Mechanically it is declarative — a description, not
  code — but the description language, the model and the renderer are all
  theirs.
- **Who renders:** their primitives plus your registered components, in your
  page.
- **State, both ways / tool calling back:** through their API and SDK
  (details unverified in the research).
- **Theming and tokens:** themeable via a ThemeProvider and design tokens;
  the default font is Inter, which is exactly the convergence tell the rest
  of this research warns about. A hosted default look is still a default look.
- **Accessibility:** depends on their primitives; not verified, no audit found.
- **Lock-in and maturity:** high lock-in by construction — proprietary model,
  API, DSL and renderer. Docs were live but under `/legacy/` paths (updated
  Sep 2026), which usually signals a product in transition. Verify current
  direction with the vendor before betting anything on it.
- **Differs from its nearest neighbour (json-render) in one line:** json-render
  gives you a catalog and a renderer you own; C1 rents you the whole loop,
  model included.
- **Main limitation:** you cannot inspect, port or outlive the layer that
  decides what your screens look like. If the vendor pivots, your UI
  generation pivots with it.
- **How it could improve / what to watch:** a public roadmap, non-legacy docs,
  an open spec or export path for the DSL. Until then, watch from a distance.
- **Choose when:** the fastest possible demo of "chat that answers with UI,"
  with eyes open that demo speed is what you are buying. Source:
  https://docs.thesys.dev/legacy/guides/rendering-ui

### Tambo — controlled/interactable, shut down Oct 2026

Included because it is the clearest recent lesson in maturity risk, and
because one of its ideas is worth stealing.

- **What crosses the wire:** tool-call-style component selection. You register
  React components with Zod schemas; the agent picks one and streams its
  props. The distinctive idea is the split between *generative* components
  (rendered once from agent output) and *interactable* components (persist,
  hold state, update in place as the conversation continues) — a distinction
  the other controlled frameworks mostly leave you to invent.
- **Who renders:** your React components, your pixels.
- **State, both ways:** interactables are the state story — a component the
  user is editing stays mounted and addressable instead of being re-rendered
  from scratch each turn.
- **Tool calling back:** through its toolkit; details now matter only if you
  self-host.
- **Theming / accessibility:** yours, as with any controlled React approach.
- **Lock-in and maturity:** Tambo Cloud shut down 31 Oct 2026 and the repo is
  archived (MIT, ~11.2k stars, self-hostable). The maturity risk every
  framework card above mentions in the abstract happened here, on a date, to
  a well-liked toolkit.
- **Differs from its nearest neighbour (Vercel AI SDK tool parts) in one
  line:** tool parts render a result; Tambo's interactables keep a living
  component in the conversation that both user and agent can keep editing.
- **Main limitation:** it is over as a hosted product. Self-hosting means
  owning a backend whose upstream has stopped.
- **How it could improve / what to watch:** whether the generative-vs-
  interactable distinction gets absorbed into the surviving frameworks — it
  should be; editable, persistent components are where chat UIs feel least
  like chat.
- **Choose when:** never for a new build, unless you are deliberately adopting
  the codebase. Read it for patterns. Source:
  https://github.com/tambo-ai/tambo

---

## The nearest-neighbour differences, without the cards

If you only remember the contrasts:

- **A2UI vs json-render:** protocol versus framework. Same catalog idea; one
  is a wire contract other platforms implement, the other is a library in
  your JS app.
- **CopilotKit/AG-UI vs Vercel AI SDK:** any-agent-to-any-frontend with
  shared state as a protocol, versus model-to-React with state as your code.
- **assistant-ui vs CopilotKit:** a chat surface that plugs into your runtime,
  versus a stack that brings its own.
- **MCP Apps vs A2UI:** ship the app and sandbox it, versus describe the
  screen and let the host render it. Distribution inside other assistants
  versus composition inside yours.
- **Thesys C1 vs everything declarative:** rent the loop, versus own the
  catalog.
- **Tambo vs tool parts:** a component that persists and stays editable,
  versus a result that renders once. The idea outlived the company; look for
  it elsewhere.

And the warning that outranks all of it: every option defaults to generic if
your components are generic. The framework decides who can compose. Your
catalog decides whether it looks designed.

## Choosing, from a product seat

- **By surface.** Chat in your product → controlled (assistant-ui, CopilotKit,
  AI SDK). Dashboard or workflow → controlled plus shared state, or
  declarative when layout must vary per request. Inside someone else's
  assistant → MCP Apps. Agent composing consumer screens → A2UI if
  cross-platform and brand matter, json-render if JS-only.
- **By trust.** Untrusted or third-party agents, regulated actions → catalog
  or controlled components plus approval gates; never model-generated code in
  your origin. Trusted first-party agent, bespoke visualisation → iframe is
  fine. Anything side-effecting needs an approval surface whatever the
  framework — that is policy, not a framework feature.
- **By team.** React team shipping now → AI SDK + assistant-ui. Agent already
  on LangGraph → its front-end or AG-UI. Multi-platform or partner agents →
  A2UI. No front-end team → CopilotKit, or MCP Apps if distribution is the
  point.
- **By demo honesty.** Hosted APIs and app builders win demos. Say which you
  are optimising for: demo speed or platform safety. They are rarely the same
  choice.

## Takeaway: how building a frontend changes

> **The takeaway.** A frontend used to be a set of screens a team designed,
> built and shipped; increasingly it is a set of parts an agent composes at
> runtime, per user and per request. That moves the design work, it does not
> remove it: the catalog — the components, tokens and rules an agent is
> allowed to compose with — becomes a product surface in its own right,
> designed, versioned and evaluated like an API. Because composition now
> happens after you ship, testing moves with it: synthetic users and evals
> that score what the agent actually assembled become part of the loop, not a
> launch-day check. And because an undirected model averages, direction has
> to be written down — tokens, references, ban lists — where both the model
> and the next designer can read it. The teams who look designed in this era
> will be the ones who treated their design system as something an agent
> consumes, and checked what it made.

## Sources and honesty flags

Claims above come from the Dec 2026 research report
(`research_notes/ai-products-not-look-ai-design-20261228-1716/report.md`),
`docs/frameworks.md`, the control-model demos, and the ai-research-wiki
overview; URLs are inline per card. Dated status: A2UI 1.0 on 11 Nov 2026;
AG-UI 1.0 on 17 Sep 2026; MCP Apps stable 26 Jan 2026; Tambo Cloud shut down
31 Oct 2026; Vercel AI SDK RSC/`streamUI` paused in favour of tool parts.
Unverified and flagged as such in place: Thesys C1's current status and
pricing, its accessibility, adopter lists (vendor claims), star and download
counts (secondary snapshots, Nov–Dec 2026), and A2UI accessibility support
(vendor claim). No independent latency, reliability or composition-quality
benchmarks were found for any protocol — where a card says "watch for
benchmarks," that gap is real, not rhetorical.
