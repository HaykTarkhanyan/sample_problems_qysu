# FadeIn and Indicate on the same mobject in one play() leave it invisible

**Symptom.** In the 100 prisoners video the orange «?» after «Ի՞նչ է մոռացված» never appeared (drafts 4 and 5 at
13:06-13:10), although the code faded it in.

**Cause.** `self.play(FadeIn(qm), Indicate(qm, color=ORANGE))`. Every animation snapshots its mobject in `begin()`.
`FadeIn.begin()` already sets `qm` to its faded starting state, so `Indicate` copies an invisible mobject; since it is
later in the list, its interpolation runs last on every frame and wins, and at the end it leaves `qm` invisible.
The same pair on *different* mobjects (`FadeIn(qm), Indicate(walker)` in the hook) works.

**Fix.** One animation per mobject per `play()`: `FadeIn(qm, scale=1.8)` gives the emphasis by itself; or Indicate in a
second `play()`. To find others: search a scene for a line that has both `FadeIn(x` and `Indicate(x` (or
`Circumscribe(x`, `Wiggle(x`) with the same `x`.
