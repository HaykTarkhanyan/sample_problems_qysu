# Brief A18: the wall you cannot see (radius of convergence)

Musoyan 9.5.1-9.5.2 and 9.8 (PDF pages 297-299: power series, theorem 5.1; 324-328: complex series, exponential). Key `ma_radius`. No figure in these sections. It answers the
closing question of `ma_taylor` ("1/(1 + x²) is smooth on the whole line. Beyond which x do its polynomials stop helping?"), but works without it.

**The student can, after the video:** say why a power series converges in an interval that is symmetric around its centre; find the radius for a fraction by the distance
to its nearest bad point, also when that point is complex; not confuse "smooth" with "equal to its series".

## Data (exact)

- **f = 1/(1 + x²)** = 1 - x² + x⁴ - ... for |x| < 1. At x = 1/2: 1; 0,75; 0,8125; 0,796875 → 0,8. At x = 2: 1; -3; 13; -51, true value 0,2. At x = 1: 1; 0; 1; 0.
- **Rest:** 1/(1 + x²) minus the sum up to (-x²)ⁿ is (-x²)ⁿ⁺¹/(1 + x²): goes to 0 exactly when |x| < 1. The same line holds for complex z.
- **1/(1 - x)** has a wall at x = 1: there the interval (-1; 1) is no surprise.
- **Complex:** 1 + z² = 0 at z = i and z = -i, distance 1 from 0. Inside the disc |z| < 1 the series converges, outside it diverges (theorem 5.1). The interval is the
  shadow of the disc.
- **Move the centre** along the real line to x₀: radius √(1 + x₀²), the distance to ±i. x₀ = 1: √2, interval (-0,414; 2,414). x₀ = 3/4: 5/4, interval (-1/2; 2).
- **Why the distance:** 1/(1 + z²) = (1/(2i))·(1/(z - i) - 1/(z + i)); each part is a geometric series in (z - x₀)/(±i - x₀), so it converges when |z - x₀| < |i - x₀|. Farther it
  cannot, because near i the function is unbounded.
- **Slip:** "f has all derivatives everywhere, so its Taylor series gives f everywhere."
- **Final task:** 1/(x² - 2x + 5), centre 0: bad points 1 ± 2i, radius √5 ≈ 2,236. Does its series converge at x = 2? (yes, 2 < √5) At x = 2,5? (no)
- **Closing question:** x/(eˣ - 1), with 1 at 0, is smooth on the whole line. How far do its polynomials reach? (2π, the bad points ±2πi, page 327 of the book; never
  shown or said)

## Story

1. **Hook.** Polynomials hug the graph better and better, and at -1 and 1 they all jump off, as if at a wall. But the graph has no wall there.
2. **Stop 1, predict:** at x = 2, what does a higher degree do: better, no change, worse? **Stop 2, compute:** 1, 1 - 4, 1 - 4 + 16. Then: worse and worse.
3. Compare: 1/(1 - x) has a wall at 1. For 1/(1 + x²) nothing is there. **Stop 3, find the slip** of the friend ("smooth everywhere").
4. The geometric series: the rest, |x| < 1. The proof is done, the reason is not.
5. The line opens into a plane (high point 1): two points where 1 + z² = 0, above and below 0, at distance 1. The disc grows until it touches them. Its shadow on the line is
   (-1; 1).
6. **Stop 4, compute:** the centre moves to 1. How large may the disc be? √2. The centre slides, the disc breathes (high point 2); the polynomials of the new centre go exactly as far.
7. Why the nearest bad point: two geometric series.
8. **Stop 5, final task:** x² - 2x + 5.
9. Takeaway card, closing question.

## Traps

- "Diverges at the two end points" is true here (1, 0, 1, 0), not always: say "at the ends anything can happen".
- The rule "radius = distance to the nearest bad point" is a theorem of complex analysis for every such function; the video proves it for our fraction and says so.
- Complex numbers: one sentence and the picture (i is one step up from 0). First-year students know them from algebra.
- Smooth and not equal: e^(-1/x²) belongs to the Taylor video; do not repeat it.

## Picture

High point: the real line stands still while the plane opens around it, the two bad points RED, the disc BLUE, its shadow on the line thick BLUE. Below or beside it the graph with the
polynomials, on the same horizontal scale, so that the shadow and the place where they jump off lie exactly over each other.
