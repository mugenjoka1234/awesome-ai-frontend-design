# Mobile app — Nova + Sam critique of directed (18/24 `[internal::file] examples/BLIND-SCORES-SCREENSHOTS-2026-12-28.md`)

Method credit: Nova (AI Interaction Designer) + Sam (UX Lead) persona pass, same underlying model family as the builders and raters — directional, not independent human review `[internal::file] ~/workspace/ai-pm-factory/bundle/agents/nova.md, sam.md`. Locked content unchanged; only order, chrome, and affordance legibility change. Behavioural claims are `[hypothesis]` unless tagged otherwise; validation would be human task testing.

Usage moment (Sam): June, one-handed, half-second scroll-past, fifty times a day `[hypothesis]`.

## Top failures
1. **One post fills the screen.** No peek of the next post means no scroll affordance and no feed rhythm; glanceability is the genre's job.
2. **Stories clip mid-handle** (`@theo…` cut by the frame edge) with no fade to signal horizontal scroll.
3. **Instructional clutter:** "Double-tap the photo to like…" under every caption teaches once, taxes forever; the labelled Like pill already teaches it.
4. **Tile label on the photo** ("Harbour fog") is exhibit chrome — the caption says it; a real photo would not carry a caption plate.
5. `@june.frames` in 11px mono is the least legible identity element on an identity surface.

## Exact changes applied
- Tile aspect 4/3 → 16/10 and tighter post padding, so the second post's head peeks above the tab bar.
- Story rings 56→48px, tighter gaps, right-edge fade mask: five stories legible, sixth peeking as scroll signal.
- Gesture hint and tile label removed in this variant (Like/Save pills kept — task clarity was directed's win).
- Handle set larger, non-mono.
