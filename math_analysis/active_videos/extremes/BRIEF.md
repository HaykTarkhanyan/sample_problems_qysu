# Brief A14: the largest number is 1 (why a maximum must first exist)

Musoyan 3.2.3, PDF pages 80-82 (theorems 2.3, 2.4, Weierstrass). Key `ma_extremes`. Quarry: `scenes/weierstrass_extremes.py` (silent), `scenes/weierstrass_theorems_narrated.py` (no tasks). The book has no figure
here.

**The student can, after the video:** say why "there is a largest value" needs a proof; state the theorem with its three conditions and break each of them; use it: existence first, then compare candidates.

## Data (exact)

- **Perron's joke:** let N be the largest natural number. If N > 1, then N² > N, impossible. So N = 1. Every step is right except the first word.
- **Breaking the conditions:** x on (0, 1): values as close to 1 as we like, 1 is not reached (open). 1/x on (0, 1]: no bound at all. x - [x] on [0, 1]: jumps down at 1, 1 is not reached (not
  continuous). arctan x on the whole line: π/2 is not reached (not bounded).
- **The box:** a square sheet 12 × 12, squares of side s cut from the corners: V(s) = s(12 - 2s)², s in [0, 6]. V(0) = V(6) = 0; V(1) = 100, V(2) = 128, V(3) = 108, V(4) = 64; V' = 12(6 - s)(2 - s).
  Largest value 128 at s = 2.
- **Final task:** a fence of 20 m, rectangle with sides s and 10 - s: which conditions hold, why is there a largest area, which one is it? 25 at s = 5.
- **Closing question:** among all curves of length 1 that close, which one encloses the largest area? What would have to be proved before one says "the circle"? (existence; never shown or said)

## Story

1. **Hook:** Perron's joke, step by step. The largest natural number is 1. **Stop 1, find the slip.**
2. So "let M be the largest value" is a claim. For functions on a segment Weierstrass proves it.
3. The box: a real question with a real maximum; the volume as a graph that grows with s.
4. **Stop 2, predict:** x on the open interval (0, 1). Which is its largest value? a) 1, b) 0,999..., c) there is none.
5. The theorem: continuous, on a segment (closed and bounded): a largest and a smallest value are reached.
6. **Stop 3, break it:** three conditions; the student draws a function without a largest value on [0, 1], keeping the segment. Then the gallery: one broken condition each.
7. The proof as a picture: the exact upper bound M of the values; points whose values come up to M; they gather at c (Bolzano-Weierstrass); c belongs to the segment; by continuity f(c) = M. Where each condition is
   used: light it up. (first that the values are bounded: the same gathering)
8. How it is used: existence first, then only candidates: points with derivative 0, points without derivative, ends. The box: 0, 2, 6.
9. **Final task:** the fence.
10. Takeaway card, closing question.

## Traps

- 0,999... with infinitely many nines is 1 and does not belong to (0, 1); do not start this discussion in the voice, one line on the screen.
- The conditions are sufficient, not necessary.
- A candidate with derivative 0 is not yet the largest value: compare all candidates.

## Picture

High point: the point that climbs towards the missing maximum and never arrives, against the segment where it lands. Graph BLUE, height M ORANGE, missing point as a RED ring, the reached maximum INK with a glow.
