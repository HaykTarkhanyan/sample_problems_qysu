# Brief A16: beads on a wire (convex functions, Jensen's inequality)

Musoyan 4.8, PDF pages 131-136 (definition 8.1, theorems 8.3-8.5, the inequality of the means 8.8). Key `ma_convex`. The book draws three chords; Jensen's inequality is a page
of induction without a picture, and no word on what it means.

**The student can, after the video:** read f(Σαx) ≤ Σαf(x) as one picture; prove an inequality by choosing the function and the points; notice when the function is concave
and the sign turns.

## Data (exact)

- **Beads** with masses α₁, ..., αₙ sit on the graph of f. Their common centre of mass is (Σαᵢxᵢ; Σαᵢf(xᵢ)), Σαᵢ = 1. Jensen says: the centre is not below the graph.
- **Compute:** f = x², mass 3 at x = 0 and mass 1 at x = 4: centre (1; 4), the graph there 1.
- **Proof in one picture:** a line through the point of the graph at m = Σαᵢxᵢ that lies under the whole graph (theorem 8.4 with the tangent, 8.4' without). All beads are on
  or above it, so is their centre, and at m the line meets the graph. For x² at m = 1 the gap is (x - 1)².
- **Break it:** x³ is not convex on the whole line: beads at -1 and 0 with equal masses have the centre (-1/2; -1/2), the graph there is at -1/8. Below.
- **Inequality of the means:** f = eˣ, equal masses at ln a and ln b: √(ab) ≤ (a + b)/2. For 2 and 8: 4 and 5.
- **Final task:** the angles of a triangle, A + B + C = π. The largest value of sin A + sin B + sin C? sin is concave on [0; π], so the centre lies not above: at most
  3·sin 60° = 3√3/2 ≈ 2,598, reached by the equal triangle. The right one with equal legs has 2,414.
- **Closing question:** when does the centre lie exactly on the graph? What can you then say about the beads or about the function? (all beads in one point, or f is linear
  between the outer beads; never shown or said)

## Story

1. **Hook.** Three beads of different weight on a bent wire. Where can their centre of mass be?
2. **Stop 1, predict:** above the wire, on it, below it, or does it depend on the weights?
3. **Stop 2, compute:** two beads on the parabola, masses 3 and 1: the centre and the height of the wire under it.
4. Two beads: the centre moves along the chord while the weight goes from one to the other (high point 1). "The chord is not below the graph" is the definition of convex.
5. Many beads: the weights change, the centre walks through the whole polygon of beads and never gets out of the bowl. Why? The line under the graph (high point 2).
6. The inequality is read off the picture: horizontal place, height of the centre, height of the graph.
7. **Stop 3, break the condition:** find two beads on x³ whose centre is below the graph. How to recognise convex: f'' ≥ 0.
8. The means: which function, which beads? eˣ. √(2·8) = 4 against 5.
9. **Stop 4, final task:** the triangle with the largest sum of sines. The bowl is upside down.
10. Takeaway card, closing question.

## Traps

- "The centre is above": not below; equality is possible.
- The wire has no weight, only the beads.
- In Armenian the book says «ուռուցիկ» for f'' ≥ 0 (graph under its chords). Many schoolbooks mean the other thing: show the picture with the word.
- The line under the graph exists for every convex function on an open interval; the video may use the tangent and say "here it is the tangent".
- For the triangle the angles lie in (0; π), where sin is concave; the sum of angles fixes the centre's place at 60°.

## Picture

High point: the centre of mass, ORANGE, walks while the weights change live (beads grow and shrink), inside the polygon of the beads, never through the BLUE graph. The line
under the graph is INK. Weights as sizes of the beads and as numbers.
