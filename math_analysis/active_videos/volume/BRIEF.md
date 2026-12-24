# Brief A15: how many cones fill the bowl (volume by sections)

Musoyan 6.2.3-6.2.4, PDF pages 180-182 (formula 2.2, the ellipsoid, bodies of revolution, the cone). Key `ma_volume`. 3D. The section has one small sketch
(two nested ellipses); the idea that a volume is a sum of slices has no picture.

**The student can, after the video:** find a volume from the areas of its sections; say why the cone is a third and not a half of the cylinder; find a section where no
formula is at hand.

## Data (exact)

- **Three bodies, radius 1, height 1:** cylinder π, half ball 2π/3, cone π/3. Half ball = cylinder - cone. So two cones fill the bowl.
- **Section at height x** (0 at the flat side of the half ball, cone with its tip there): half ball π(1 - x²); cylinder without the cone π·1² - πx², a ring. Equal at every
  height. At x = 0,6: disc of radius 0,8, area 0,64π; ring 1 - 0,36 = 0,64.
- **Slices, half ball, n equal parts:** inner sum < V < outer sum, the difference is π/n. n = 4: 1,669 and 2,454; n = 10: 1,932 and 2,246; true 2,094.
- **Formula:** V = ∫ P(x) dx, P continuous; the book asks that of any two sections, projected along the axis, one lies in the other.
- **Slip:** the triangle is half of the rectangle, so the cone it draws when it turns is half of the cylinder. Wrong: π/3, not π/2. A strip far from the axis goes a longer
  way. (Its section is πx², not πx.)
- **Final task:** two cylinders of radius 1 cross at a right angle. The section parallel to both axes at height x is a square with side 2√(1 - x²), area 4(1 - x²); volume
  16/3 ≈ 5,33. The unit ball inside: 4π/3 ≈ 4,19, in every section a circle in a square, so the ratio is π/4.
- **Closing question:** a ball is drilled through its centre, and the hole is 6 cm long. What volume is left, and must we know the ball's radius? (36π, no; never shown
  or said)

## Story

1. **Hook, stop 1, predict:** a bowl (half ball) and a cone with the same circle and the same height. How many cones of water fill the bowl: one and a half, two, three?
2. A plane rises through both bodies. We cannot compare the bodies, but we can compare two flat sections.
3. **Stop 2, compute:** at height 0,6 the area of the disc and of the ring. Equal. The plane goes up and down: equal at every height (high point 1).
4. Why equal sections give equal volumes: slices. Thin cylinders inside and outside, the difference π/n (high point 2). V = ∫ P(x) dx.
5. The bowl is cylinder minus cone, so with the cone a third: two cones. The cone's third comes from ∫ πx² dx.
6. **Stop 3, find the slip:** triangle and rectangle turn round the axis; "half stays half".
7. Bodies of revolution: P = πf². One line.
8. **Stop 4, final task:** two crossed cylinders: which figure is the section at height x, and what is the volume? The ball in it as a check.
9. Takeaway card, closing question.

## Traps

- The cone in the ring stands on its tip at the flat side of the half ball; say which height x means before the first formula.
- "Equal sections, so equal volumes" is a theorem for bodies with continuous section areas, not an observation.
- The crossed cylinders: students take the section across one of the cylinders (a circle or a rectangle). Choose the plane parallel to both axes, and say so.
- Do not say that the book proves it for every body; its condition about nested sections holds for all bodies in the video.

## Picture

High point: one plane that rises through the half ball and through the cylinder without the cone, side by side, disc and ring with the same live number. Bodies as thin INK
outlines with a light fill, sections BLUE and full, slices ORANGE. Pour water only if it stays honest: the amounts are 1/3 and 2/3 of the cylinder.
