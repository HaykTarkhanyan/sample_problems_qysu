# Brief A12: the staircase that proves √2 = 2 (length of a curve)

Musoyan 6.3, PDF pages 183-187 (definition by inscribed broken lines, theorem 3.1). Key `ma_length`. The book has two still figures (a parabola's
arc and an ellipse), none of the idea.

**The student can, after the video:** say why the length is defined with chords and not with any lines that come close; compute a length with the integral; explain
what the staircase does wrong.

## Data (exact)

- **Unit square:** a staircase from corner to corner has length 2 at every fineness; the diagonal is √2 ≈ 1,414. The staircases come as close
  to the diagonal as we like.
- **Quarter circle, radius 1:** inscribed broken lines with 1, 2, 4, 8 pieces: 1,4142; 1,5307; 1,5607; 1,5683; true π/2 ≈ 1,5708. The staircase: 2, always.
- **Why chords work:** one small piece has dx and dy, its length is √(dx² + dy²) = √(1 + y'(c)²)·dx by the mean value theorem; the staircase takes dx + dy.
- **Formula:** ∫ √(1 + f'(x)²) dx.
- **Compute:** y = x^(3/2) on [0, 4/3]: 1 + (9/4)x, length (8/27)(8 - 1) = 56/27 ≈ 2,074; the chord is ≈ 2,037.
- **Areas are different:** under the staircase the area does go to the area under the diagonal (1/2).
- **Closing question:** the graph of x·sin(π/(2x)), 0 at 0, on [0, 1] is continuous and stays in a small rectangle. Has it a length? (no: the
  zigzags add up like the harmonic series; never shown or said)

## Story

1. **Hook.** From one corner of a square to the other along streets: 2. More and smaller turns: still 2. In the end the way looks like the diagonal. So √2 = 2?
2. **Stop 1, predict:** what is the length of the finer and finer staircases? a) goes to √2, b) stays 2, c) goes to something in between. Then: it stays 2,
   although the distance to the diagonal goes to 0.
3. What does "close" not see? The direction: every step goes east or north, never north-east. Two lengths need more than two close curves.
4. **Stop 2, compute:** the quarter circle with one chord and with two chords: which numbers, and in which direction do they move? (√2; with two pieces 1,53; they
   grow, because a new corner makes the way longer: triangle inequality)
5. Definition: the length is the limit (the least upper bound) of the inscribed broken lines.
6. One small piece under a lens: chord √(dx² + dy²) against dx + dy. The mean value theorem turns it into √(1 + y'²)·dx; the sum becomes an integral.
7. **Stop 3, find the slip:** "with the staircase the area comes out right, so the length must too." Area does not feel the direction.
8. **Stop 4, final task:** y = x^(3/2) from 0 to 4/3; the integrand first, then the number, then the check against the chord.
9. Takeaway card, closing question.

## Traps

- Do not say "the limit of the staircase is not the diagonal": the curves do converge, the lengths do not.
- Inscribed: the corners of the broken line lie on the curve.
- The formula needs a continuous derivative; the definition does not.

## Picture

High point: the staircase that becomes finer until the eye sees the diagonal while the live number stays at 2,000. Curve INK, chords BLUE, staircase RED, dx and dy
ORANGE. The lens on one step must show the same right angle at every fineness.
