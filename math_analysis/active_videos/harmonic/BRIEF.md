# Brief A17: how far can a tower of bricks lean (harmonic series)

Musoyan 9.1.3 and 9.2 (PDF pages 262, 267, 275-277: divergence, Euler's formula, the integral test with the only figure). Key `ma_harmonic`.

**The student can, after the video:** say why terms that go to 0 are not enough; prove divergence by blocks; bound a sum with an integral; compare with Σ1/k².

## Data (exact)

- **Tower:** equal bricks of length 1, one on each level. The top k bricks stand when their centre of mass is not beyond the end of the brick below; at the limit the k-th
  shift is 1/(2k). Overhang of n bricks: 1/2, 3/4, 11/12, 25/24. With 4 bricks the top one is completely beyond the table.
- **Overhang = Hₙ/2,** Hₙ = 1 + 1/2 + ... + 1/n.
- **Blocks:** 1/(n+1) + ... + 1/(2n) ≥ n·1/(2n) = 1/2. So 2^k terms give at least 1 + k/2.
- **How slow:** the sum passes 4 at 31 terms, 6 at 227, 10 at 12 367, 20 at about 272 million. Two brick lengths need 31 bricks, five need 12 367.
- **Integral:** ln(n + 1) ≤ Hₙ ≤ 1 + ln n. For 1000: 6,909 < 7,485 < 7,908.
- **The other side:** 1/k² ≤ 1/(k(k - 1)) for k ≥ 2, so 1 + 1/4 + ... + 1/n² ≤ 2 - 1/n < 2.
- **Slip:** "the terms go to 0, so the sum stops growing somewhere."
- **Final task:** two towers with the shifts 1/(10k) and 1/k² (as numbers, not as bricks that must balance). Which one gets beyond every distance? The first, although it
  is behind for a very long time (the second has 1 after one step, the first passes 1 only at step 12 367); the second never gets beyond 2.
- **Closing question:** throw out every number that has a digit 9. Is the sum of the rest still infinite? (no, it stays below 80; never shown or said)

## Story

1. **Hook.** A brick on the edge of a table: half of it may hang out. A second one, a third one. How far can the tower lean?
2. **Stop 1, predict:** not even one brick length, less than two, or as far as we like?
3. The rule: the centre of mass of everything above lies over the end of the brick below. **Stop 2, compute:** the shift for two bricks (centre of the upper two), 1/4,
   overhang 3/4. Then 1/6, 1/8: 25/24, the top brick is out (high point 1).
4. The overhang is half of 1 + 1/2 + 1/3 + ... Does it stop?
5. **Stop 3, find the slip:** "the shifts go to 0, so the tower stops." What do the shifts have to do, exactly?
6. Blocks: 1/3 + 1/4, then four terms, then eight: every block at least 1/2 (high point 2: bars fold into blocks as high as 1/2). **Stop 4, compute:** how many terms
   surely give more than 4 with blocks? (64; in truth 31)
7. How slow: 12 367 bricks for five lengths. Columns against 1/x: between ln(n + 1) and 1 + ln n.
8. Bars 1/k² fit into length 2: the same picture, another end.
9. **Stop 5, final task:** the two shifts.
10. Takeaway card, closing question.

## Traps

- One brick per level; with counterweights one gets further. Do not say "the best tower".
- At the limit the tower balances on an edge; a real one needs a little less. Say it once.
- 1/2 for the first block exactly (n = 1), more than 1/2 later.
- "Infinite" means: beyond every number, not "very big".
- Final task: shifts of an imaginary point, not of bricks.

## Picture

High point: the tower built from below in the right order (a new brick always comes in at the bottom), the centre of mass ORANGE exactly over the end of the brick below. Then the same
shifts lie down as bars and fold into blocks. The tower must stay in the picture: zoom out for 31 bricks, show 12 367 only as a number.
