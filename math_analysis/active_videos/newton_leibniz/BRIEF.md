# Brief A8: the area that draws its own graph (Newton-Leibniz)

Musoyan 5.5-5.6, PDF pages 160-162 (theorems 5.1, 5.2, 6.1, 6.2). Key `ma_newton_leibniz`. Quarry: `scenes/newton_leibniz.py`. It follows the
video on Darboux sums (`darboux/`): there the area exists but has no formula. The book has no figure here.

**The student can, after the video:** sketch F(x) = ∫ from a to x of f from the graph of f; say why F' = f where f is continuous; use F(b) - F(a) and check its conditions.

## Data (exact)

- **Sweep:** f = cos on [0, 2π], F = sin: F grows while f > 0, is highest at π/2 where f = 0, falls while f < 0.
- **The thin strip:** f(t) = t² at x = 1, step 0,1: added area / step = 1,1033, between f(1) = 1 and f(1,1) = 1,21; step 0,01: 1,0100 (between 1 and 1,0201).
- **A jump:** f = 1 on [0, 1), 3 on [1, 2]: F is continuous, with a corner at 1 (slopes 1 and 3), no derivative there.
- **Use:** ∫ of x² from 0 to 1 = 1/3; the arch of the sine from 0 to π has area exactly 2.
- **Slip:** ∫ of 1/x² from -1 to 1 "= -1/x between the ends = -2", but 1/x² is positive. The function is unbounded at 0; the formula needs an
  antiderivative on the whole segment and an integrable f.
- **Final task,** no formula of f given, only the graph: a triangle up from 0 to 2 with height 2, then a triangle down from 2 to 4 with
  height 1. Where is F highest, and what is F(4)? F(2) = 2 is the highest value, F(4) = 1.
- **Closing question:** change f at one single point. What happens to F, and is F' = f still true there? (never shown or said)

## Story

1. **Hook.** The Darboux video ended with an area without a formula. Now the right wall of the area moves, and the area writes its value down as a
   point: a new graph appears.
2. The sweep under the cosine: slowly, F drawn below f, same x.
3. **Stop 1, predict:** f goes through 0 from plus to minus at π/2. At this place F is a) 0, b) highest, c) lowest. (a mixes f and F)
4. **Stop 2, compute:** the strip under t² between 1 and 1,1: between which two numbers is the added area divided by 0,1? (1 and 1,21)
5. The strip gets thinner: both numbers go to f(1). So F'(x) = f(x) where f is continuous. The jump as the counterexample: a corner.
6. From F' = f to the formula: another antiderivative differs only by a constant (mean value theorem), so the area is Φ(b) - Φ(a). First harvest:
   1/3, and the arch of the sine: 2.
7. **Stop 3, find the slip:** 1/x² from -1 to 1 gives -2.
8. **Stop 4, final task** (the two triangles).
9. Takeaway card, closing question.

## Traps

- Area below the axis counts negative; say it before the sweep passes π/2.
- F is one function of its right end; the letter under the integral is another one (t).
- F' = f at points where f is continuous; without that only "F is continuous".
- Do not say that every integrable function has an antiderivative.

## Picture

High point: the sweep with two graphs one above the other, the same vertical guide through both; the swept area BLUE, below the axis ORANGE; F INK with a glow.
The strip: a lens at the right wall, the lower and the upper rectangle RED against BLUE.
