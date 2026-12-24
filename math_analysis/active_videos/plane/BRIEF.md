# Brief A19: two slopes are not yet a plane (differentiable in two variables)

Musoyan 8.1.2-8.1.4, PDF pages 224-229 (the example x²y/(x² + y²), definition 1.4, theorem 1.3, tangent plane). Key `ma_plane`. 3D. The section has one figure (a smooth
surface on its plane); the example that breaks it is only computed.

**The student can, after the video:** say what differentiable means in two variables (error small against the distance, from every side); test a function at a point in three steps; use
the plane to estimate a value.

## Data (exact)

- **f = x²y/(x² + y²), f(0; 0) = 0.** |f| ≤ |x|/2, so it is continuous (in `ma_two_vars` its limit was the example with 0). On both axes f = 0, so both partial derivatives at (0; 0)
  are 0. The only candidate is the plane Z = 0.
- **On the diagonal** f(h; h) = h/2, distance h√2: error/distance = 1/(2√2) ≈ 0,354, for h = 1, 0,1, 0,01 the same.
- **Under the microscope nothing changes:** f(tx; ty) = t·f(x; y). Zoom by any factor gives the same surface.
- **A smooth one:** g = x² + y² at (1; 1): partial derivatives 2 and 2, plane Z = 2 + 2Δx + 2Δy, error exactly Δx² + Δy² = ρ², error/ρ = ρ → 0. At (1,1; 1,2): plane 2,6, true
  2,65, error 0,05.
- **Definition:** Δz = AΔx + BΔy + o(ρ), ρ = √(Δx² + Δy²); then A and B are the partial derivatives.
- **Enough:** partial derivatives exist near the point and are continuous at it (theorem 1.3). Here f'ₓ = 2xy³/(x² + y²)²: 0 at the origin, but 1/2 everywhere on the
  diagonal.
- **Final task:** p = x²y²/(x² + y²), 0 at the origin. Has it a tangent plane there? Partial derivatives 0, candidate Z = 0; p ≤ ρ²/4, so error/ρ ≤ ρ/4 → 0: yes. Zoom by 1/t makes
  it t times flatter.
- **Closing question:** x³y/(x⁴ + y²), 0 at the origin. On every line through the origin the slope is 0. Is the plane Z = 0 then the tangent plane? (no: on y = x² the height is
  x/2; never shown or said)

## Story

1. **Hook.** In one variable a derivative means: under the microscope the graph is a line. In two variables: the surface becomes a plane. The smooth surface under the microscope
   (high point 1).
2. **Stop 1, predict:** another surface; along both axes the slope at the point is 0. What will the microscope show: a flat plane, a tilted plane, or can we not say yet?
3. **Stop 2, compute:** f on the diagonal at h = 1; 0,1; 0,01, and the ratio to the distance.
4. The microscope on f: the picture does not change (high point 2). Two slopes say something about two directions only.
5. What "tangent plane" must mean: the error small against the distance, from every side. **Stop 3, compute** with g: the plane's value at (1,1; 1,2) and the error.
6. **Stop 4, find the slip:** "the partial derivatives exist and the function is continuous, so it is differentiable." Which extra condition helps? Continuous partial
   derivatives; on the diagonal f'ₓ is 1/2.
7. The three steps: partial derivatives, the only candidate, error over distance.
8. **Stop 5, final task:** x²y²/(x² + y²). Almost the same formula, the opposite answer.
9. Takeaway card, closing question.

## Traps

- "Not differentiable" does not mean "not continuous": f is continuous.
- Theorem 1.3 is enough, not necessary (the book's example x²·sin(1/x) on page 225).
- Zoom: all three axes by the same factor.
- Along the diagonal the surface is a straight line through the point; it is only not in the plane that the two axes ask for.
- The error is measured vertically; the ratio is to the distance in the (x; y) plane.

## Picture

High point: two microscopes, one after the other with the same frame: the smooth surface becomes flat, f stays as it is while the scale numbers run. Surfaces as nets (the net
of the `two_vars` stage), candidate plane light BLUE, axes sections INK, the diagonal RED with its live ratio 0,354.
