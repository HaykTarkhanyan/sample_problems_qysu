# Brief A1: one delta for all points (uniform continuity)

Musoyan 3.2.4, PDF pages 82-86 (theorem 2.6, Cantor). Key `ma_uniform`. It is the third round of the game of the two limits
videos: first eps and N, then eps and delta, now one delta for everybody. Quarry: `scenes/uniform_continuity.py`,
`scenes/uniform_continuity_narrated.py`, helpers of `scenes/function_limit_narrated.py`.

**The student can, after the video:** say the difference between the two definitions by the order of the words; show with pairs
of points that a function is not uniformly continuous; use Cantor's theorem and say where its proof needs the closed segment.

## Data (exact)

- f(x) = 1/x on (0, 1], eps = 1/2. The largest delta at the point x is eps·x²/(1 + eps·x) (the left side is the worse one):
  x = 1: 1/3; x = 1/2: 1/10; x = 1/10: 1/210 ≈ 0,0048; x = 1/100: 1/20100 ≈ 0,00005.
- No single delta: x = 1/n and 1/(n + 1) are 1/(n(n + 1)) apart, the values are exactly 1 apart.
- **Task on the way:** delta = 1/100, find two points closer than that with values at least 1/2 apart. First pair of this kind:
  n = 10, distance 1/110, values 10 and 11.
- On [1/10, 1] the worst point is 1/10, and delta = 1/210 works for all pairs at once.
- x² on the whole line: n and n + 1/n are 1/n apart, the values 2 + 1/n² apart. On [0, 10] delta = eps/20 works.
- √x on [0, 1]: |√x - √y| ≤ √|x - y|, so delta = eps² works, although the graph is vertical at 0.
- Closing question: sin(x²) on the whole line. (not uniformly: distances go to 0, values 0 and 1; never shown or said)

## Story

1. **Hook.** A window of width delta slides along 1/x towards 0. At 1 it is fine, at 1/2 the same window fails.
2. The game again: eps = 1/2, at x = 1 we find delta = 1/3; at 1/2 it must be 1/10, at 1/10 already 1/210. So the function is
   continuous at every point, each point has its own delta.
3. **Stop 1, predict:** can we find one delta that works at all points of (0, 1]? a) yes, take the smallest one; b) yes, because the
   function is continuous at every point; c) no. (a is the real mistake: there is no smallest one)
4. **Stop 2, compute:** the opponent says delta = 1/100. Find two points of the graph that beat it. Then the general pair.
5. **The two definitions,** one under the other, built piece by piece; only the place of "there is a delta" changes, and it moves on
   screen from behind "for every x" to before it.
6. The segment [1/10, 1]: the window stops at the worst point; one delta for all.
7. **Cantor's theorem** and its proof as a picture: if no delta worked, there would be bad pairs, closer and closer; by
   Bolzano-Weierstrass a part of them gathers at a point c; the segment is closed, so c belongs to it; the function is
   continuous at c, but the values of the pairs stay eps apart: impossible. Then the same picture on (0, 1]: the pairs gather at
   0, and 0 is missing.
8. **Stop 3, find the slip:** "√x is vertical at 0, so no delta can work on [0, 1]." The slope alone does not decide: delta = eps².
9. **Stop 4, final task:** sort four functions: x² on [0, 10], x² on the whole line, √x on [0, 1], 1/x on (0, 1]; for x² on the line find
   the bad pairs.
10. Takeaway card, closing question.

## Traps

- The window is tested against all pairs of points, not only against the middle point.
- "Not uniformly" needs one eps and pairs for every delta; show the negation once.
- Do not say that a steep graph is never uniformly continuous, or that boundedness is enough.

## Picture

The high point is the sliding window: its width stays, its frame turns RED where the graph leaves the eps band. Real numbers
under it all the time. eps ORANGE, delta and the graph BLUE, bad pairs RED.
