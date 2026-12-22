# Brief: what elimination does to the picture

Source: V. Mikaelian, sections 5.1-5.2 (pages 50-56), Examples 5.4, 5.11, 5.12, 5.13. The numbers are his; the order of
steps in 3D is ours. Checked by Codex on 2026-12-22 (`../reviews/2026-12-22_codex_plans.md`; F-numbers refer to it).

**The student can, after the video:** say what each row operation does to the lines or planes; explain why the solutions
stay exactly the same; read "a letter disappeared" as "parallel to that axis"; recognise 0 = 1 and 0 = 0 in the picture.

## Data (exact)

- **2D (Example 5.4):** R1: x + y = 5 (BLUE), R2: -x + y = 1 (ORANGE), common point (2, 3).
  R2 + c·R1: (c - 1)x + (c + 1)y = 1 + 5c. At c = 1: 2y = 6, so y = 3. Then R1 - R2/2 (R2 being 2y = 6): x = 2.
- **3D (Example 5.11):** R1: y + z = 1 (BLUE), R2: 2x - y + z = 9 (ORANGE), R3: x - y - z = 2 (RED), point (3, -1, 2).
  Four turns, no swap (F9):
  1. R3 + R1 → x = 3; hinge: planes 3 and 1.
  2. R2 - 2·R3 → -y + z = 3; hinge: planes 2 and 3.
  3. R2 - R1 → -2y = 2, scale to y = -1; hinge: planes 2 and 1.
  4. R1 - R2 → z = 2; hinge: planes 1 and 2, **the same line** as in turn 3 (y = -1, z = 2): keep it lit in between.
- **No solution (Example 5.12):** x - y + 2z = 1, 2x + y + z = 2, 3x + 3z = 4. After R2 - 2·R1 and R3 - 3·R1:
  3y - 3z = 0 and 3y - 3z = 1. Then R3 - c·R2: 3(1 - c)(y - z) = 1, distance from the origin 1/(3√2(1 - c)):
  0,24 at c = 0; 2,36 at 0,9; 23,57 at 0,99.
- **Infinitely many (Example 5.13):** the same with 3x + 3z = 3. Both rows become 3y - 3z = 0;
  3(1 - c)(y - z) = 0 is the same plane for every c < 1, and 0 = 0 at c = 1. Solutions (1 - a, a, a).
- **Slip:** R1 + R2 and R2 + R1 done at once from the old rows: 2y = 6 twice.
- **Final task:** x - y = 1, 2x + y = 8: R2 - 2·R1 gives 3y = 6; then x = 3. Solution (3, 2).
- **Closing question:** R1 is x + y + z = 2, R2 is x + z = 1; which multiple of R1 added to R2 sends the plane through
  the origin? (-1/2, never shown or said)

## Story

1. **Hook:** the three tilted planes of Example 5.11 turn one by one into x = 3, y = -1, z = 2; the common point never
   moves. Why are we allowed to turn them?
2. **2D:** two equations, two lines, one common point.
3. **Question with three options, before anything moves (F7).** Only R2 changes, to R2 + c·R1. Line 2: a) shifts parallel to
   itself; b) turns about its point (0, 1) on the y axis; c) turns about the common point (2, 3). Hold for the thinking
   time, then turn it with the live equation and test (2, 3) in it.
4. **Why it is allowed, both directions (F2):** a common solution satisfies both old equations, so also the new one; and the
   step can be undone by subtracting the same multiple, so no new solution can appear. "Exactly the same points solve both
   systems." This sentence comes back in 3D.
5. **Making a zero:** we choose c so that a letter disappears; then the line is parallel to that letter's axis. Finish 2D.
6. **Swapping rows and scaling by a number other than 0** change the writing, not the picture: rows trade places while the
   lines stand still.
7. **3D:** an equation is a plane, two planes meet in a line, and that line is the hinge. The four turns. Say that the hinge
   belongs to **two** planes; the solution is the point where the third plane cuts it (F11). If two planes are parallel
   there is no hinge and the plane slides instead (F2); say it when it first happens, in step 9.
8. **Find the slip:** both additions at once. Draw both arrows from the old rows. The two new rows are the same, the old pair
   cannot be recovered, and the point has become a whole line. One after the other is fine.
9. **No solution and infinitely many, side by side, from their last two rows (F5).** Left: the plane slides away, leaves the
   box, the distance keeps counting; at c = 1 the equation is 0 = 1 and no point satisfies it. Right: the two planes stay
   together the whole time; at c = 1 the row is 0 = 0, every point satisfies it, the duplicate goes, and the other two
   planes still meet in the line (1 - a, a, a). A plane that only fades out must not stand for either.
10. **Takeaway card.**
11. **Final task (F6):** ask "which multiple of the first equation makes the second line horizontal?", then solve.
12. **Closing question** (not answered).

## Test shot (20-30 s, silent, 1080p60)

The four turns of Example 5.11, continuous, each with its live equation and lit hinge, ending with x = 3, y = -1, z = 2 and
the point where they meet. Two planes and the hinge are bright, the third is a ghost. At most three short Armenian
captions.

## Picture notes

- Three see-through planes are hard to read: only the two planes of the hinge are bright, the third at about a quarter.
- Keep active planes away from edge-on. For the four turns, a fixed view along (4, -1, 3) (phi 54, theta -14) comes within
  11 degrees of edge-on; the best fixed view, phi 68, theta 112, stays 20 degrees away. A slow camera drift between turns
  may be better than either.
- Mild perspective (`persp` about 0.04) is fine here; the box makes the axis directions visible.
- RED is plane 3 in this video, so wrong answers get an INK cross.
- The live equation shows whole numbers exactly at the ends of a move; 0 = 1 and 0 = 0 are real rows, not typed text.
