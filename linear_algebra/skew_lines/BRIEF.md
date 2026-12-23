# Brief: two lines that never meet (the distance between skew lines)

Source: V. Mikaelian, exercise E.2.13 part 2 (page 37), using the parametrizations of part 1. Final task and closing
question: problems 91 and 92 of `_claude_inbox/done/2026-12-20-2320_analytic_geometry_lines_in_space.jpg`.
Checked by Codex on 2026-12-22 (`../reviews/2026-12-22_codex_plans.md`; F-numbers below refer to it).

**The student can, after the video:** say why a picture from one side cannot show whether two lines in space meet; find
the shortest segment between two skew lines; explain why the view that makes them parallel shows the true distance.

## Data (exact)

- ℓ1 = A + t·d1, A = (1, 3, 1), B = (2, 4, 3), d1 = (1, 1, 2). BLUE.
- ℓ2 = C + r·d2, C = (0, -1, -4), D = (2, 1, 2), d2 = (2, 2, 6). ORANGE.
- False crossing from the front (looking along +y, dropping y): (3, 5, 5) on ℓ1 (t = 2) and (3, 2, 5) on ℓ2 (r = 3/2),
  both at (x, z) = (3, 5), really 3 apart.
- From above (dropping z): shadows x - y = -2 and x - y = 1, parallel, gap 3/√2 ≈ 2,12.
- Shortest segment: M = (-3/2, 1/2, -4) (t = -5/2), N = C (r = 0), MN = (3/2, -3/2, 0).
- d2 - 2·d1 = (0, 0, 2): the vertical direction lies in the plane of d1 and d2; that is why "from above" works here.
- n = d1 × d2 = (2, -2, 0), AC·n = 6, 6/(2√2) = 3/√2.
- With C fixed: |MC|² = 9/2 + 6(t + 5/2)²; at t = 0 it is √42 ≈ 6,48.
- The drawing window must hold t from -5/2 to 2 and r from 0 to 3/2, a little more on both sides (F3).

## Story

1. **Hook.** From the front (no perspective) the lines cross and the crossing glows. The camera turns: the one bright
   point splits into two, 3 apart. It goes on to the view from above: now the lines look parallel. Neither is true.
2. **Why they are skew** (short): the shadows from above never meet, so there is no common point; d1 and d2 are not
   proportional, so they are not parallel.
3. **What "distance" means:** the shortest of all segments between the lines.
4. **Question with three options** (lengths hidden until after the pause, F8): a) the segment at the false crossing
   (length 3); b) the perpendicular from A to ℓ2, foot K = (20/11, 9/11, 16/11), length √(62/11) ≈ 2,37, which is
   perpendicular to only one line; c) MN (≈ 2,12). Draw all three in space with neutral names.
5. **Sliding:** C stays fixed, the other end slides along ℓ1 from A to M; the length counts down 6,48 → 2,12. Then the
   right triangle: if a segment is not perpendicular to a line, sliding that end to the foot makes it shorter. So the
   shortest one is perpendicular to both lines.
6. **Main idea, from above, in two steps (F1; both are needed):**
   - *Nothing can be shorter:* a segment is never shorter than its shadow, and a segment between the shadow lines is never
     shorter than their gap, 3/√2.
   - *It is reached:* is there a segment that is horizontal and whose shadow is the perpendicular between the shadow
     lines? Start at C, go to the height z = -4 on ℓ1: that is M, and MN does both. So the distance is 3/√2.
   Do not say "MN is horizontal, so it is the shortest": the false-crossing segment is horizontal too and has length 3.
7. **Any two skew lines (F4):** look, without perspective, along a direction in the plane of d1 and d2 that is parallel
   to neither line. The shadows are two different parallel lines and their gap is the distance.
8. **Formula:** n = d1 × d2 is perpendicular to both lines. Sliding the ends changes AC only by multiples of d1 and d2, so
   the part of AC along n never changes: distance |AC·n| / |n|. For lines that are not parallel, 0 means that they meet
   (problem 87: x2 - x1, y2 - y1, z2 - z1 in the first row and the determinant equal to 0; the print has a slip, F17).
9. **Takeaway card.**
10. **Final task, problem 91:** (9, -2, 0) + t(4, -3, 1) and (0, -7, 2) + r(-2, 9, 2). Find the view first (F10):
    2u - v = (10, -15, 0), so look along (2, -3, 0); then the gap by the common normal (-3, -2, 6): 49/7 = 7.
11. **Closing question, problem 92** (answer 13, never shown or said).

## Test shot (20-30 s, silent, 1080p60)

Story step 1 and its answer: the glowing false crossing from the front, the turn that splits it, the 3-unit gap, the
continuing turn to the view from above, the two parallel lines, and MN growing between them with its right angles. One
continuous camera path. At most three short Armenian captions.

## Picture notes

- Proof views need `persp=0`; with perspective the two points of the false crossing do not even coincide (F3).
- In the front view the lines must look like they really cross: no halo there (the halo tells which line is nearer; fade
  it in when the camera starts to turn).
- Give the depth help from the start of the turn: axes, a light floor grid, drop lines or shadows on the floor.
- Name the coordinate that a view drops.
