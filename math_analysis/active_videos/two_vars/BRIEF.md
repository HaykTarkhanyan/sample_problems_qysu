# Brief A5: how many ways lead to a point (limit in two variables)

Musoyan 7.2.2, 7.2.5, 7.3.5, PDF pages 194-198 and 207-208 (his example xy/(x² + y²)). Key `ma_two_vars`. 3D on
`scenes/_la3d.py`. The book has no figure here; chapters 7 and 8 together have one.

**The student can, after the video:** say why two ways with different limits are enough for "no limit" and why checking lines is
never enough for "limit exists"; prove a limit with a bound by the distance from the point.

## Data (exact)

- **f = xy/(x² + y²),** not defined at (0, 0). On the axes 0. On y = kx constant: k/(1 + k²): k = 1/2: 2/5; k = 1: 1/2; k = 2: 2/5;
  k = -1: -1/2. On the ray with angle t: sin(2t)/2. So the surface is made of horizontal rays: a ray turns round the z axis and rises and
  falls twice per turn between -1/2 and 1/2.
- **g = x²y/(x⁴ + y²).** On y = kx: kx/(x² + k²) → 0, on both axes 0. On the parabola y = x²: always 1/2.
- **h = x²y/(x² + y²).** |h| ≤ |y| ≤ r, r the distance from (0, 0). So delta = eps works; limit 0.
- **Final task:** (x² - y²)/(x² + y²): along the x axis 1, along the y axis -1: no limit.
- **Closing question:** xy³/(x² + y⁶). All lines give 0. Is the limit 0? Look for a way. (x = y³ gives 1/2; never shown or said)

## Story

1. **Hook.** On a line one can come to a point from two sides. In a plane there are endlessly many ways. A walker on the surface f goes to the
   middle along the x axis: height 0 all the time.
2. The definition: a disc of radius delta round the point, without the point; all heights over it lie in the eps layer. It is
   the same game, the window is now a disc.
3. **Stop 1, predict:** along both axes f is 0. The limit at (0, 0) is a) 0, b) something else, c) we cannot say yet.
4. **Stop 2, compute:** the height along y = 2x. Then the ray turns and the whole surface grows under it: every direction keeps
   its own height. Two ways, two limits: no limit. The eps layer with eps = 1/4 fails for every disc.
5. **Stop 3, find the slip:** g. "Along every line through the point the values go to 0, so the limit is 0." The walker follows the
   parabola: height 1/2 all the way. Lines are not all the ways.
6. How do we prove that a limit exists? Not by ways, by a bound: h is squeezed between -r and r; the two cones close in on the
   surface; delta = eps.
7. **Stop 4, final task.**
8. Takeaway card: two ways with different limits: no limit; a bound by the distance: limit. Closing question.

## Traps

- On a ray f is constant, so "limit along the ray" is this constant; the surface has no height at the middle: leave a small hole.
- For g the parabola shows that the limit does not exist (0 along lines, 1/2 along it), not that it is 1/2.
- |h| ≤ |y|, because x²/(x² + y²) ≤ 1; for the point itself nothing is claimed.
- Repeated limits (7.2.5) are not needed; at most one sentence.

## Picture

High point: the turning ray that leaves the surface behind it, with its height as a live number. Surface as a net of rays and
circles, see-through, BLUE; the walker and its way ORANGE; the eps layer MUTED; the parabola's way RED only when it breaks the claim. Lines
of `_la3d.py` are cheap; for the net and the order of drawing see `Dome` in `scenes/evidence_stage.py` (branch
`worktree-agent-a637dd7667effd3be`). A few calm camera moves, never while numbers are read.
