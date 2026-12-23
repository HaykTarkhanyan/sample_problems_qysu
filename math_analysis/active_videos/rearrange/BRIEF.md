# Brief A9: the same numbers, another sum (rearranging a series)

Musoyan 9.3.2, 9.4.2, PDF pages 283-284 and 290-292 (theorems 4.2 Dirichlet, 4.3 Riemann). Key `ma_rearrange`. Quarry:
`scenes/series_rearrangement.py` (silent). The book has no figure here.

**The student can, after the video:** say why the order may matter in an infinite sum; steer a conditionally convergent series to a given
number; decide from the sums of the positive and of the negative terms whether steering is possible.

## Data (exact)

- **1 - 1/2 + 1/3 - 1/4 + ...:** partial sums 1; 0,5; 0,833; 0,583; 0,783; 0,617; limit ln 2 ≈ 0,693.
- **Same terms, one plus and two minus:** 1 - 1/2 - 1/4 + 1/3 - 1/6 - 1/8 + ... Join each plus with the first minus after it:
  1/2 - 1/4 + 1/6 - 1/8 + ... = half of the first series: ≈ 0,347.
- **Steering to 1,5:** while the sum is at most 1,5 take the next plus, else the next minus: 1; 1,333; 1,533; -1/2: 1,033; then +1/7, +1/9, +1/11,
  +1/13, +1/15: 1,522; -1/4: 1,272; ... Signs: +++-+++++-+++++-... Each overshoot is at most the last term used, so it goes to 0.
- **Steering to 0:** 1; -1/2, -1/4, -1/6, -1/8: -0,042; +1/3; four minus; ... always one plus and four minus.
- **Why it works:** the plus terms alone 1 + 1/3 + 1/5 + ... = +∞, the minus terms alone 1/2 + 1/4 + ... = +∞, single terms → 0.
- **1 - 1/4 + 1/9 - 1/16 + ...:** sum ≈ 0,822; all plus terms together only ≈ 1,234, all minus terms ≈ 0,411. So 1,5 is out of
  reach, and every order gives the same sum (absolutely convergent).
- **Closing question:** in which order does the first series grow to +∞? (never shown or said)

## Story

1. **Hook.** Ten numbers in any order: the same sum. Infinitely many: the same numbers give 0,693 and 0,347. No trick with the numbers, only the order.
2. The usual order as a walker on the number line: right 1, left 1/2, right 1/3, ...; it settles at ln 2.
3. **Stop 1, predict:** the same terms, but after each plus two minus. The sum a) stays, b) becomes smaller, c) no longer exists. (a is the real mistake)
4. The proof of "half" by joining pairs; every number is used once, nothing is lost.
5. **Stop 2, steer:** the target is 1,5; the student makes the first five moves by the rule. Then the machine goes on: the walker swings round 1,5 with
   smaller and smaller overshoot.
6. Why it always works: two endless supplies and terms that go to 0. Riemann's theorem.
7. **Stop 3, find the slip:** "so the sum of any series depends on the order." 1 - 1/4 + 1/9 - ...: the student compares the target 1,5 with the supply of
   plus terms (≈ 1,234 given). Dirichlet's theorem.
8. **Stop 4, final task:** steer to 0 and find the repeating pattern (one plus, four minus).
9. Takeaway card, closing question.

## Traps

- The two series contain the same terms, each exactly once; show it with marks on a list.
- "The supply is endless" means that the partial sums of the plus terms grow without bound, not only that there are infinitely many.
- Overshoot at most the last term used; the sums converge to the target because the terms go to 0.
- Say "conditionally convergent" once and link it: it converges, but the series of the moduli does not.

## Picture

High point: the walker that steers to the target, plus moves BLUE to the right, minus moves ORANGE to the left, target INK, overshoot RED; under it the two
supplies as shrinking stacks. The walk also as a graph of partial sums (sum against step), the same colours.
