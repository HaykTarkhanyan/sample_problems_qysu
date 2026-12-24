# Brief A7: a zero we can catch but not name (Bolzano-Cauchy)

Musoyan 3.2.1, PDF pages 76-78 (theorems 2.1, 2.2, his proof by halving). Key `ma_bisect`. Quarry: `scenes/bolzano_cauchy_narrated.py` (no tasks),
`scenes/intermediate_value.py` (silent). The book has no figure here.

**The student can, after the video:** prove that an equation has a root and catch it by halving; say how many halvings a given error needs; break the
theorem by dropping continuity or the completeness of the numbers; turn "two things must meet" into a zero of a difference.

## Data (exact)

- **x³ + x - 1 on [0, 1]:** -1 and 1. Halving: 1/2: -3/8; 3/4: 11/64; 5/8: -67/512; 11/16: 51/4096 (signs - + - +). The zero ≈ 0,6823.
- After n halvings the segment has length 1/2ⁿ; below 1/1000 needs n = 10 (1/1024): [0,6816; 0,6826].
- **1/x on [-1, 1]:** values -1 and 1, no zero (not defined, not continuous at 0). **x² - 2 with rational x only:** -1 at 1, 2 at 2, and no zero.
- **Same signs at the ends prove nothing:** (x - 1/2)² - 1/16 on [0, 1] is 3/16 at both ends and has the zeros 1/4 and 3/4.
- **The hiker:** starts up at 8, arrives at the hut at 18; next day down on the same path from 8 to 18, with any speeds and rests. There is a time at which he is at the same
  place on both days. (difference of the two heights: negative at 8, positive at 18, or: let both walk on the same day)
- **Final task:** cos x = x has a solution between 0 and 1: the difference is 1 at 0 and ≈ -0,46 at 1. (≈ 0,739)
- **Closing question:** on the equator there are two opposite points with the same temperature at this moment. Why? (temperature continuous; never shown or said)

## Story

1. **Hook:** the hiker. Is there a time of day at which he is at the same place on both days? No formula, no speeds. **Stop 1, predict:** always, sometimes, never.
   (answered only near the end; say that we come back)
2. A graph from below the axis to above it without lifting the pen. It must cross. But how do we find the place, and what does "must" rest on?
3. x³ + x - 1: no formula at hand. Signs - and +. Halve, look at the sign, keep the half with different signs.
4. **Stop 2, compute:** the student makes the second and the third halving (values given as fractions, only the signs and the half count).
5. The segments shrink, 1/2, 1/4, ... **Stop 3:** how many halvings for an error below 1/1000?
6. Why there is a zero at the end: nested segments have one common point c; the left ends give f(c) ≤ 0, the right ends f(c) ≥ 0, by continuity.
7. **Stop 4, break it:** a function with values -1 and 1 at the ends and no zero. Then 1/x. And the quiet condition: with rational numbers only, x² - 2 jumps over its zero:
   the number line without gaps is needed.
8. Every value in between is taken (theorem 2.2): shift the axis.
9. Back to the hiker: let yesterday's hiker walk today. They meet. The difference changes its sign.
10. **Final task:** cos x = x.
11. Takeaway card, closing question.

## Traps

- "At least one zero", never "the zero".
- If a middle point is a zero, we are done: say it once on the screen.
- Different signs are sufficient, not necessary (the parabola).
- The hiker needs only continuity of the position, not the same speed.

## Picture

High point: the halving with a zoom, each kept half grows to the full width while the graph straightens; signs as BLUE minus and ORANGE plus at the ends; the zero INK with a glow; broken
places RED.
