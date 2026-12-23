# Brief A10: up in both directions and still no minimum (extremum in two variables)

Musoyan 8.4.1-8.4.2, PDF pages 251-254 (theorems 4.1, 4.2; his polar form of the increment). Key `ma_saddle`. 3D on `scenes/_la3d.py`; it follows
`two_vars/` and uses the same kind of surface net. The book has no figure here.

**The student can, after the video:** say why looking along the axes is not enough; find the direction that goes down; decide with a11, a12, a22; say what the test does not decide.

## Data (exact)

- **f = x² + b·xy + y².** At distance r in direction t: r²·(1 + (b/2)·sin 2t). Along both axes r², for every b. Lowest direction 135° (y = -x):
  r²·(1 - b/2).
- b = 0: bowl. b = 1: still a bowl, lowest factor 1/2. b = 2: (x + y)², a trough, 0 along y = -x. b = 3: along (1, -1) the value is -1: a saddle.
- **Determinant** of the halves of the second derivatives: 1 - b²/4: positive for |b| < 2, 0 at 2, negative above. In the book's notation (whole second
  derivatives): a11·a22 - a12² = 4 - b².
- **Undecided case:** (x + y)² + x⁴ has a minimum at 0, (x + y)² - x⁴ does not (on y = -x it is -x⁴).
- **Final task:** x³ - 3x + y²: the derivatives are 0 at (1, 0) and (-1, 0); at (1, 0) 6 and 2: minimum, value -2; at (-1, 0) -6 and 2: saddle, value 2.
- **Closing question:** (y - x²)(y - 2x²). Along every line through the origin it has a minimum there. Has it a minimum at the origin? (no: on y = 1,5·x² it is
  negative; never shown or said)

## Story

1. **Hook.** A walker at a point of a surface. East and west: up. North and south: up. Is it the lowest point around? The night hides the rest.
2. **Stop 1, predict:** f = x² + 3xy + y², along both axes x² and y². The origin is a) a minimum, b) not a minimum, c) we cannot say yet. (a is the real mistake)
3. **Stop 2, compute:** the value at (1, -1), and at (t, -t). It goes down: the light comes on, a saddle.
4. The cut turns round the vertical axis: its curve opens up, flattens, turns over and comes back. The number 1 + (b/2)·sin 2t is the bend of the cut.
5. Now b grows from 0 to 3: bowl, narrower bowl, trough at 2, saddle. **Stop 3:** at which b does the lowest direction stop going up? (2)
6. The rule: first derivatives 0; then a11·a22 - a12². Where it comes from: complete the square, the same turning cut.
7. **Find the slip** (inside the rule): "the determinant is 0, so it is a flat minimum." The two examples with x⁴.
8. **Stop 4, final task.**
9. Takeaway card, closing question.

## Traps

- First derivatives equal to 0 is necessary only.
- Determinant > 0 and a11 > 0: minimum; a11 < 0: maximum. Determinant = 0: nothing.
- The test speaks about a small neighbourhood.
- Name a11, a12, a22 as second derivatives once; keep the factor 2 consistent (use whole second derivatives in the rule: 2, b, 2).

## Picture

High point: b as a slider while the surface bends from bowl to saddle, the cut along y = -x glowing: it opens up, lies flat at b = 2, turns down. Surface net
BLUE and see-through, the cut ORANGE, going down RED, the walker INK. Few camera moves; heights scaled so that the saddle is not a needle.
