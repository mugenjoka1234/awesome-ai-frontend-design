# Sample product statement — the mobile app

Locked 2026-12-28. Companion to the
[dashboard statement](../era-gallery/SAMPLE-STATEMENT.md) and the
[product-story statement](../product-story/SAMPLE-STATEMENT.md); the sample
types behind all three are in [docs/sample-types.md](../../docs/sample-types.md).
Every render uses this statement, word for word and number for number.

## The statement

> **Framely** is a fictional photo-sharing app. The name, the people, the
> posts and every count are invented for this sample; any resemblance to a
> real product is coincidence, and no real app's brand, copy, imagery or
> layout trade dress is used — only the generic conventions every feed app
> shares (a stories row, a scrolling feed, a tab bar). You are **June Park**
> (@june.frames). Your feed holds **six posts** from six people, under a
> stories row of the same six. You can like a post, save a post, start a
> new post of your own, and check your profile. That is the whole app.

Every "photo" is a CSS gradient/pattern tile drawn in the render — no
photography, no external images — so no era wins on production budget, and
the tile is identical in every era. An era may frame, crop, round, glow or
bury a post; it may not change who posted it, what it says, or how many
likes it has.

## Locked content

### Stories row (six people, this order)

1. Ana Ruiz — @ana.walks
2. Ben Okafor — @ben.builds
3. Cleo March — @cleo.march
4. Mara Voss — @mara.voss
5. Theo Lind — @theo.lind
6. Ivy Park — @ivy.park

A story starts unseen. Opening one marks it seen, and that state is real:
the ring/badge that meant "unseen" must go away, in every era, and stay
gone when the era changes.

### Feed (six posts, this order)

1. **@ana.walks** · North Pier · 2h — "Harbour fog, 6:40 a.m. The ferry
   knew the way even if we didn't." — **214 likes**. Tile: harbour fog.
2. **@ben.builds** · The workshop · 4h — "First shelf that doesn't wobble.
   Oak, patience, one very patient clamp." — **96 likes**. Tile: oak shelf.
3. **@cleo.march** · Saturday market · 6h — "Market tulips, bought for the
   colour, kept for the argument they start." — **341 likes**. Tile:
   market tulips.
4. **@mara.voss** · High trail · 9h — "Trail switchbacks above the tree
   line. Wind did most of the talking." — **512 likes**. Tile: trail
   switchbacks.
5. **@theo.lind** · Last tram · 12h — "Night tram, last stop. Everyone
   asleep except the city." — **187 likes**. Tile: night tram.
6. **@ivy.park** · Studio wall · 1d — "Studio wall, week nine. The blue
   one finally earns its place." — **268 likes**. Tile: studio wall.

Every post carries a like action with its count, and a save action. Liking
adds exactly one to that post's count; unliking takes it back. No other
numbers may appear on a post — no comment counts, no view counts, no
"trending" figures. Chrome that implies state (badges, dots, rings) must
either report real state or be there deliberately, as a tell, in the
undirected-AI render only.

### Create

One create-flow entry, reachable from the tab bar in every era. Starting it
opens a draft: pick one of three tiles, write a caption, save the draft or
discard it. The draft is state, not content — it carries across era
switches exactly as typed, and saving it publishes nothing (the feed stays
six posts; June's post count stays 86).

### Profile

- **June Park** — @june.frames
- Bio: "Weekend film, weekday pixels."
- **86 posts · 1,284 followers · 312 following**

Those three counts never change in any render or after any action in the
sample. What may change, because it is real session state, is how many
posts June has liked and saved — a render that shows those numbers must
show them truthfully.

## Structure (same screens, every render)

1. Feed — app bar, stories row, the six posts, tab bar.
2. Saved — the posts June saved this session, or a designed empty state.
3. Create — tile choice, caption field, save-draft / discard, draft status.
4. Profile — identity, bio, the three locked counts, session state.

All four are reachable from the tab bar in every era. An era may make one
harder to find — that is a finding, not a licence to remove it.

## Tasks a viewer must be able to complete

1. Find Mara Voss's trail post (@mara.voss, 512 likes) and like it; see
   the count become 513.
2. Save Cleo March's tulips post (@cleo.march); find it again in Saved.
3. Start creating a post: open Create, pick a tile, write a caption, save
   the draft.
4. Check June's profile counts: 86 posts, 1,284 followers, 312 following.
5. Switch era mid-task and find every like, save, seen story and the draft
   exactly as left — same app moment, different design language.

## Success criteria

- All five tasks completable in every render, one-handed on a phone-width
  screen, and with a keyboard alone.
- Locked content identical across renders: same six posts, handles,
  captions, like counts, stories, and profile counts; state (likes, saves,
  seen stories, draft, current screen) carries across era switches.
- No number appears that is not in this statement or derived truthfully
  from the viewer's own actions in the session.
- A viewer who sees two renders back to back recognises the same app, the
  same feed and the same moment — only the design language changed.

## What this sample measures that the other two don't

Habit and identity. The dashboard asks "can Devon act correctly at
6:30 AM?" and the product story asks "does anyone remember these earbuds
tomorrow?" A feed app is opened fifty times a day by someone who already
knows what it is, so it is judged on things neither other sample can see:

- **Glanceability** — whose post is this, have I seen that story, did my
  like register, all inside a half-second scroll-past.
- **Gesture affordances** — is it obvious what can be tapped, double-tapped
  or swiped, and does the chrome teach it or merely assume it?
- **Chrome honesty** — counts, badges, rings and dots are this genre's
  native language, which makes it the easiest genre to lie in. A badge
  that reports nothing is invisible on a launch page and corrosive here,
  because the user checks it against reality fifty times a day.
- **One-handed reach** — the create action and the like/save targets live
  or die by thumb geography; an era that moves them for looks pays for it
  in every session, not once.

It is also the genre where the undirected AI default is most tempted to
borrow a real app's clothes. The discipline of this sample — invented
name, invented people, CSS tiles, generic conventions only — is what keeps
the comparison about design decisions rather than recognition.

## Scoring

[Composed or Converged? rubric](../../docs/rubric.md), Look dimensions 1–8,
with Fit adapted to a habitual surface: surface match (feed/tab-bar vs
card grid), chrome honesty scored on counts/badges/rings against real
state, editability/recovery (unlike, unsave, discard draft), streaming
legibility scored as scroll/state legibility (does state survive a scroll
and an era switch visibly?). Blind protocol: strip era labels, randomise
order, five-second pass, then the five tasks above.
