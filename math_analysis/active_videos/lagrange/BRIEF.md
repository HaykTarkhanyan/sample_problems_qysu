# Brief A2: the moment of the average speed (Rolle and Lagrange)

Musoyan 4.4.2-4.4.3, PDF pages 109-112 (theorems 4.2, 4.3; his auxiliary function). Key `ma_lagrange`. Quarry:
`scenes/fermat_rolle.py`, `scenes/lagrange_cauchy.py`. The book has no figure here.

**The student can, after the video:** state the theorem with its conditions and break it by dropping one; find c for a given
function; explain the proof as "tilt the picture until the chord is horizontal"; use it to bound a change.

## Data (exact)

- **Road:** 240 km in 3 hours, average 80 km/h. At some moment the speedometer shows exactly 80.
- **x³ on [0, 3]:** chord slope 9, 3c² = 9, c = √3 ≈ 1,73.
- **sin on [0, 3π]:** chord horizontal, three tangents parallel to it: π/2, 3π/2, 5π/2.
- **x² on [1, 5]:** slope (25 - 1)/4 = 6, c = 3, the midpoint. For every parabola and every segment c is the midpoint:
  (b² - a²)/(b - a) = 2·(a + b)/2.
- **Tilting:** φ(x) = f(x) - f(a) - k(x - a), k the slope of the chord. For x³: φ = x³ - 9x, φ(0) = φ(3) = 0, lowest at √3
  (≈ -10,39).
- **Broken conditions:** |x| on [-1, 1]: slope 0, but the derivative is only -1 or 1 and does not exist at 0. f(x) = x on [0, 1),
  f(1) = 0: slope 0, derivative 1 everywhere inside; continuity at the end is missing.
- **Final task:** f(0) = 1 and f'(x) ≤ 2 everywhere. How large can f(3) be? At most 7, reached by 1 + 2x.
- **Closing question:** a point goes once round a circle and comes back to the start. Its velocity is never 0. Why does
  this not contradict Rolle's theorem? (each coordinate has its own moment; never shown or said)

## Story

1. **Hook.** Two cameras, 240 km apart, 3 hours. The limit is 70 km/h. Nobody saw the car in between. Can the driver be fined?
2. The graph of the road; the average speed is the slope of the chord, the speed at a moment the slope of the tangent.
3. The chord slides parallel to itself until it leaves the graph: at the last moment it touches. That is c.
4. **Stop 1, predict:** sin on [0, 3π]: how many tangents are parallel to the chord? one, two or three. The theorem promises at
   least one, it does not say how many.
5. **Stop 2, compute:** x² on [1, 5]: the slope of the chord and c. Then the surprise: for a parabola always the midpoint.
6. **Rolle first:** equal values at the ends; a highest or a lowest point inside (Weierstrass), there the slopes from the left
   and from the right have different signs, so the derivative is 0. The constant function separately.
7. **Tilt:** subtract the line of the chord; the whole picture shears until the chord is horizontal, the parallel tangent
   becomes horizontal too. Every column moves only up or down. So Lagrange is Rolle seen askew.
8. **Stop 3, break a condition:** continuity on the segment, derivative inside. Draw a function without the point c. Then the two
   examples, each with the condition it breaks.
9. What it is for: derivative 0 on an interval means constant; |sin a - sin b| ≤ |a - b| in one line.
10. **Stop 4, final task** (at most 7), then the driver from the hook: yes.
11. Takeaway card, closing question.

## Traps

- "At least one point", never "the point". c is inside, not at the end.
- The sliding chord may leave the graph on the other side; for x³ on [0, 3] the graph is below the chord, slide it down.
- The speed is a derivative, so the road function is differentiable; say it as an assumption, once.
- In Rolle the case "highest and lowest value both at the ends" is the constant function; do not skip it.

## Picture

High points: the sliding chord and the shear; both slow, one move each. The function BLUE, chord and parallel tangent ORANGE,
touching point INK with a glow, the broken examples RED at the bad place only.
