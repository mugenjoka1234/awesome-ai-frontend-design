# My friend said my site looked AI-generated. He was right.

*Draft — Pranay's voice, for his site. Repo link to be added once published.*

I built my personal site with a lot of AI help, sent it to a friend who leads engineering teams, and got the kind of feedback you only get from people who like you. The content was fine. The site looked dated, it looked AI-generated, and it undersold the work it was describing.

What bothered me wasn't the criticism. It was that I couldn't say exactly what he was seeing. Nothing was broken. Cards, clean type, sensible spacing. It just felt like it could have been anyone's site, about anything.

So before fixing the site, I went looking for the answer to a smaller question: what does "looks AI-generated" actually consist of?

## We converged before the models did

The first thing I found is that the AI look has a history, and most of it predates AI.

Flat design won around 2013, when iOS 7 stripped out the leather and gloss. Material Design turned that flatness into a system in 2014 — grids, spacing scales, elevation, motion — and every large team built their own version. Consistency went up. Distinctiveness quietly went down.

Then came the SaaS look. Stripe's gradient, Linear and Vercel on near-black with hairline borders and one neutral typeface, bento grids of screenshots, a soft glow behind the headline. It signalled precision, so everyone copied it, until it mostly signalled "startup." By 2022 a competent landing page had a shape you could recite: pill, centred hero, two buttons, logo row, three cards, pricing, gradient call to action.

Humans converged first. Then we trained models on the convergence.

Anthropic has a name for what happens next: *distributional convergence*. Ask a model to design something without direction and it samples the centre of everything it has seen — Inter, purple gradients, minimal animation. The model isn't being lazy. Nobody made a decision, so it made the average one.

That reframed the problem for me. My site didn't look AI-generated because a model touched it. It looked AI-generated because, on most of the decisions that make a page feel like *someone's*, nobody had decided anything.

## The tells are a cluster, not a colour

Purple is the famous one, and it's already dated as a tell. Flee it and you land in the current over-correction — warm cream, editorial serif, terracotta — which reads as a default just as fast. The smell is the default, not the style.

What actually gives it away is accumulation: one typeface doing every job, cards inside cards, emoji standing in for icons, a sparkle on every feature, monospace eyebrows over every heading, copy full of words like "elevate" and "supercharge," a chat box bolted onto something that needed a form. None of these is a crime. Together they say: no one was here.

The best rule I found for fixing it comes from Taylor Finley's list of LLM UI smells: the *motivated move*. Every flourish has to orient the user, communicate real state, or reduce friction. Otherwise delete it.

## What the good products do instead

The AI products I admire mostly avoid the chat box as a default. Claude puts work on a canvas next to the conversation. Perplexity puts citations next to claims. Granola starts as a notepad and only becomes AI after the meeting. Linear and Raycast made the command palette the front door, with AI as one command among many.

Underneath those choices is a question I hadn't thought about as a product decision: when an agent composes the interface at runtime, who decides what the screen looks like, and what are they allowed to use? The field has settled into three answers. Controlled: the agent picks from components you built. Declarative: the agent describes UI as data against a catalog you approved — that's Google's A2UI, which I prototyped earlier this year. Open-ended: a whole mini-app in a sandboxed frame inside someone else's assistant — that's MCP Apps, which now runs in both ChatGPT and Claude.

Choosing between them is about trust and brand, not framework fashion. And all three share the same trap: a generic catalog produces generic UI through any protocol. The framework decides who can compose. Your components decide whether it looks designed.

## What I'm doing about it

Two things. First, the site got rebuilt around decisions instead of defaults — real figures instead of uniform cards, a type and colour system with reasons attached, copy that says specific things. Second, I put everything I found into a public repo: the history, the tell catalogue, the framework comparison, the design skills and plugins worth using, the reading list, and a rubric I'm calling *Composed or Converged?* for judging whether a design was actually decided or just averaged.

It's an awesome-list in the old GitHub sense — curated, opinionated, meant to be contributed to. Defaults rotate, frameworks die (one on my list shut down while I was researching it), and the next convergence is already forming. If you spot it before I do, there's a pull request template with your name on it.

My friend was right about the site. He was also, without meaning to, pointing at the most interesting design question of the next few years: when anyone can generate a competent interface, competence stops being the signal. Decisions are.
