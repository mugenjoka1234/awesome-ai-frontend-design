# My friend said my site looked AI-generated. He was right.

*DRAFT FOR APPROVAL — local only, not published. Pranay's voice, for his site.*

I built my personal site with a lot of AI help, sent it to a friend who leads engineering teams, and got the kind of feedback you only get from people who like you. The content was fine. The site looked dated, it looked AI-generated, and it undersold the work it was describing.

What bothered me wasn't the criticism. It was that I couldn't say exactly what he was seeing. Nothing was broken. Cards, clean type, sensible spacing. It just felt like it could have been anyone's site, about anything.

So before fixing the site, I went looking for the answer to a smaller question: what does "looks AI-generated" actually consist of? I ended up building the same four products six ways each, and scoring them blind. This is what I found.

## We converged before the models did

The AI look has a history, and most of it predates AI.

For a while, interfaces pretended to be physical: leather, linen, gloss, stitched edges. It taught people what to tap. Then flat design won — iOS 7 stripped the texture out in 2013 — and Material Design turned flatness into a system in 2014: grids, spacing scales, elevation, motion. Every large team built their own version. Consistency went up. Distinctiveness quietly went down.

Then came the SaaS look. Stripe's gradient. Linear and Vercel on near-black with hairline borders and one neutral typeface. Bento grids of screenshots, a soft glow behind the headline. It signalled precision, so everyone copied it, until it mostly signalled "startup." By 2022 a competent landing page had a shape you could recite: pill, centred hero, two buttons, logo row, three cards, pricing, gradient call to action.

Humans converged first. Then we trained models on the convergence.

Anthropic has a name for what happens next: *distributional convergence*. Ask a model to design something without direction and it samples the centre of everything it has seen — Inter, purple gradients, minimal animation. The model isn't being lazy. Nobody made a decision, so it made the average one.

That reframed the problem for me. My site didn't look AI-generated because a model touched it. It looked AI-generated because, on most of the decisions that make a page feel like *someone's*, nobody had decided anything.

## One sample lies, so I built four

My first instinct was a dashboard: a small-business morning briefing, one decision — pause five out-of-stock listings before the doors open. Same data, six design eras, from 2011 texture to the undirected AI default to a version where every choice is deliberate.

Then I caught the flaw in my own experiment. A dashboard is one kind of front end. It tests whether design helps someone *decide*. An Apple product page tests whether design makes someone *want*. An AI chat tests whether you trust an agent enough to approve what it proposes. A mobile app tests habit — what survives the fiftieth open.

So there are four samples now, each rendered in the same six eras, with the content locked so only the design language moves:

- **Dashboard — decide.** The morning briefing.
- **AI chat — delegate.** The same decision, handled conversationally: "What needs me this morning?"
- **Product story — desire.** A fictional pair of earbuds, $149, three features with real numbers.
- **Mobile app — habit.** A fictional photo app: feed, stories, like, save, post.

Then five raters scored screenshots blind — labels stripped, order shuffled, a rubric that asks whether each choice looks decided or defaulted. Honest caveat: the raters were AI personas, not humans, so treat the numbers as directional. The pattern is still hard to argue with.

The directed version won all four samples. The undirected AI default came last on all four. Trust scores were 2 out of 2 against 0, everywhere.

But the interesting part is *how* the default fails, because it's different each time. On the dashboard it dresses a stock problem like a marketing page — "supercharge" copy over a decision that costs real money. In chat it's a wall of cheerful text with the decision buried at the bottom: a failure of delegation, not decoration. On the product page it's competent and completely unmemorable — its home turf, which is exactly the problem. In the mobile app it's worst of all: gradient chips and sparkle badges actively hiding the like and save buttons. Genre competence, zero authorship.

Two more findings I didn't expect. The cream-and-serif over-correction — the look people flee to when they escape purple — finished second on every sample in screenshots. Calm type photographs well. Whether it survives a task, where urgency has to jump out, is a different question, and that's why the rubric has two passes. And the historical eras compressed into a middle band within a couple of points of each other. Flat, dark SaaS, even skeuomorphic: answers once, costumes now.

## Who composes the screen?

There's a second question underneath the first, and it's the one I think matters more for product people. When an agent builds the interface at runtime, who decides what it looks like, and what are they allowed to use?

The field has settled into three answers. **Controlled:** the agent picks from components you built — safe, branded, limited to what you imagined in advance. **Declarative:** the agent describes the UI as data against a catalog you approved; that's Google's A2UI, which I prototyped earlier. **Open-ended:** a whole mini-app in a sandboxed frame inside someone else's assistant; that's MCP Apps, now running in both ChatGPT and Claude.

I built the same briefing all three ways, same skin, with an inspector showing exactly what crossed the boundary in each case. In the declarative version, one message asks for raw HTML — a sponsored button the agent invented. The host refuses it, in the open, because it isn't in the catalog.

That refusal turned out to be the highest-scoring moment in the whole exercise. All three models were equally safe by construction. The one that *showed* its boundary scored highest. Raters rewarded the safety they could see.

That's the line I'd put on a wall: **the catalog is the trust boundary, not the prompt.** And its corollary: a generic catalog produces generic UI through any protocol. The framework decides who can compose. Your components, tokens, type and copy decide whether it looks designed.

## What to actually do

None of this needs a new tool. App builders like Lovable and v0 export real code, but they default to the same look as everything else unless directed. Direction is the work, and it's mostly writing things down:

Decide the design system before prompting — type pairing, colour with a reason, density, radius. Put it in a file the agent reads, a `DESIGN.md` contract, with the defaults explicitly banned. Give references, not adjectives: screenshots of the thing you mean beat the word "premium" every time. Use the motivated-move test on every flourish: does it orient the user, communicate real state, or reduce friction? If not, delete it. And close the loop — screenshot what the agent made, critique it against the contract, iterate. A few hundred tokens of direction beat a bigger model.

For agent surfaces specifically: chat has to earn its place. Show state, not tokens — "checking orders, inventory, channels," not a typing shimmer. Put provenance next to the number it supports. Put the approval next to the risk, with edit and undo in the surface, not a re-prompt. The directed chat in my samples scored highest of anything I built, and nothing in it is exotic. It's just decisions, visible.

## The repo

Everything above is public and meant to be argued with: the history, the four samples in six eras, the control-model demos with their inspectors, the blind scores with their caveats, the framework comparison, the design skills worth using, and the rubric — *Composed or Converged?* — for judging whether a design was decided or averaged.

- Repo: https://github.com/mugenjoka1234/awesome-ai-frontend-design
- Research wiki behind it: https://github.com/mugenjoka1234/ai-research-wiki

It's an awesome-list in the old GitHub sense — curated, opinionated, open to contributions. Defaults rotate; one framework on my list shut down while I was researching it. The next convergence is already forming, and it will look tasteful, and everyone will copy it, and then a model will average it.

My friend was right about the site. He was also, without meaning to, pointing at the most interesting design question of the next few years. When anyone can generate a competent interface, competence stops being the signal.

Decisions are.
