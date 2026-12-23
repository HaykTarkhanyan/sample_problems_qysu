# Brief: can evidence make a judge less certain?

Source: Ashot Harutyunyan, deck `L-5`: the exercise on slide 15 ("Check if the table indicates a joint probability
distribution. Compute all possible entropies (how many?)"), the court case in words on slide 24, the table on slide 41. The
suspects that produce exactly these two tables, the picture on the entropy curve and the dome are ours. He proves
H(X|Y) ≤ H(X) with the divergence, slides 34-40. Checked by Codex on 2026-12-23 (`../reviews/2026-12-23_codex_plans.md`;
F-numbers refer to it).

**The student can, after the video:** compute all entropies of a small joint table; say why one particular piece of evidence
may raise the uncertainty while evidence on average cannot; read H(X), H(X|Y) and I(X;Y) off one picture.

**Needs from before:** conditional probability, logarithm to base 2. Entropy is explained again.

## Data (exact)

- **Six suspects, exactly one culprit, all equally likely.** X: is number 1 guilty? The clue Y says whether the culprit is
  among the first three (A) or among the last three (B). This gives exactly the table of slide 15:

  | | not guilty (X = 1) | guilty (X = 2) | |
  |---|---|---|---|
  | clue A (Y = 1) | 1/3 | 1/6 | 1/2 |
  | clue B (Y = 2) | 1/2 | 0 | 1/2 |
  | | 5/6 | 1/6 | |

- **Guilt of number 1:** 1/6 before; 1/3 after clue A, 0 after clue B. Balance: 1/2·1/3 + 1/2·0 = 1/6.
- **Uncertainty (bits):** H(X) = h(1/6) = 0,650. After A: h(1/3) = 0,918. After B: 0. Average H(X|Y) = 0,459.
  I(X;Y) = 0,191.
- **All entropies of the exercise:** H(X) = 0,650; H(Y) = 1; H(X,Y) = 1,459; H(X|Y) = 0,459; H(Y|X) = 5/6·0,971 + 1/6·0 =
  0,809. The parts: H(X|Y=A) = 0,918, H(X|Y=B) = 0; P(A | not guilty) = 2/5, so H(Y | not guilty) = h(2/5) = 0,971;
  H(Y | guilty) = 0. Chain rule both ways: 1 + 0,459 = 0,650 + 0,809 = 1,459.
- **A different question, "who is it?":** log2 6 = 2,585 bits before, log2 3 = 1,585 after either clue: always exactly 1 bit less.
- **Dome, a new case with three suspects:** six equally likely cards; the culprit is number 1 on four cards, number 2 on one,
  number 3 on one. Clue A is on one card of each suspect, clue B on the other three cards of number 1. Before
  (2/3, 1/6, 1/6), H = 1,252. After A (1/3, 1/3, 1/3), H = log2 3 = 1,585. After B (1, 0, 0), H = 0. Each clue has probability
  1/2. Average 0,792, I = 0,459. On the edge where the third suspect has probability 0 the dome is the curve h.
- **Final task (the table of slide 41, relabelled so that guilty / not guilty and A / B mean the same as before):** eight equally
  likely suspects, clue A: the culprit is among the first two, clue B: among the other six. Guilt of number 1: 1/8 → 1/2 or 0.
  The weight of A follows from the balance: 1/8 = w·1/2, w = 1/4. Uncertainty: 0,544 → 1 or 0; average 0,25; I = 0,294.
- **Closing question:** the probability of guilt is 1/6. Can a clue change this probability and leave the uncertainty exactly the
  same? Build such a clue with two outcomes. (for example 5/6 with weight 1/5, and 0; never shown or said)

## Story

1. **Hook.** Six suspects, one culprit. The judge asks about number 1: the probability is 1/6, rather not guilty. A clue
   comes: the culprit is one of the first three. Three people are out. Is the judge more certain about number 1 now?
2. **Measuring uncertainty.** The entropy curve: at 0 and at 1 there is nothing to ask, at 1/2 it is one bit, like a coin.
   Where the height comes from: average surprise, once, on 1/6: (1/6)·log2 6 + (5/6)·log2(6/5) = 0,650.
3. **The table.** The six cards of the suspects sort themselves into the four cells: the numbers are not negative and add up
   to 1, so this is a joint distribution, the one of the exercise. "How many different entropies can we compute here?" (open
   until step 9). The rows are not normalised yet.
4. **Question with three options:** the clue says "one of the first three". The uncertainty about number 1 a) falls, because we
   learned something; b) stays, because the clue does not name him; c) rises, because fewer suspects are left. Hold for the
   thinking time.
5. **Answer: it rises.** Take row A and divide by its sum: 2/3 and 1/3. From 0,650 to 0,918, because 1/3 is closer to 1/2, and
   we were nearly sure before. "But three people are out" is right for another question, who is it: there the clue takes away
   exactly one bit. Uncertainty belongs to a question. (one or two sentences)
6. **The other clue** gives 0: number 1 is out. The point on the curve has split into two, one went up, one fell.
7. **On average.** Both clues have probability 1/2. The average guilt is the old 1/6 (the balance: total probability), so the
   average uncertainty is the point of the segment between the two that lies exactly under the old one: 0,459 < 0,650. The end
   points are H(X|Y=A) and H(X|Y=B), the point under the old one is H(X|Y).
8. **Always?** Move both ends and the weights: between its ends the segment lies below the curve, because the curve bends
   downwards. The gap is what the evidence gives: the mutual information, 0,191 here. It closes only when both ends lie at the
   old point: the clue has nothing to do with number 1.
9. **The exercise, all of it,** as bars on one scale of bits. H(Y) = 1. The other direction: take a column, divide by its sum,
   2/5 and 3/5, and average: H(Y|X) = 0,809. The pair as one variable with four outcomes: H(X,Y). Why the bars add up: P(x,y) =
   P(y)·P(x|y), and the logarithm turns the product into a sum. Both ways give 1,459, and both differences give the same
   0,191. Answer: five entropies of this pair, H(X), H(Y), H(X,Y), H(X|Y), H(Y|X); the entropies of single rows and columns are
   what the last two are averaged from.
10. **More than two answers.** A new case with three suspects, now the question is "who?". A distribution is a point of a
    triangle, its uncertainty is the height of a dome. The camera turns: our curve was the edge of this dome where the third
    suspect has probability 0. The same split: one point climbs to the top, one falls to the corner, the average lies under the
    dome. Why, for any number of answers: each term -t·log2 t bends downwards, so does their sum, and the old distribution
    is the average of the new ones.
11. **Takeaway card.**
12. **Final task** (eight suspects), solved: the point 1/8 and the two new points 1/2 and 0 are given. How likely is clue A, and
    where is the average?
13. **Closing question** (not answered).

Length 9 to 11 minutes with all pauses and holds. If it gets too long, shorten the comparison with "who is it?" in 5 and the sweep
in 8; keep the row and the column calculation.

## Traps (say or show it right)

- "Uncertainty" is always about a named question. "The judge knows less" is wrong: the judge knows more, and is less sure
  about number 1.
- A clue that raises the uncertainty is not a bad clue. Do not suggest that the judge should not look at it.
- "On average" is over the clue, before it is known, with the probabilities of the clues; not over many judges.
- The two weights need not be equal; for the eight suspects they are 1/4 and 3/4. The point under the old one is then not the
  middle of the segment.
- The segment touches the curve at its two ends; it is below only between them, and only when the ends differ (F4). I = 0
  exactly when all outcomes of the clue that can happen leave the distribution as it was, that is when X and Y are independent.
- The dome is another random variable (who?, not number 1: yes or no?). Say that it is a new case, name the new start point (F9).
- The slides mix H(X/Y) and H(X|Y); the video always writes H(X|Y).
- H(Y|X) and H(X|Y) are different numbers in this table, I(X;Y) is the same from both sides (1 - 0,809 = 0,650 - 0,459 = 0,191).

## Colours

ORANGE: the entropy curve and the dome. INK with a glow: the state before the clue. BLUE: everything after a clue (the two
points, the segment between them, the average on it), told apart by the names A and B. RED: the gap, what the evidence gives,
I(X;Y). MUTED: axes, triangle, ghosts, suspects who are out.

## Test shot (20-30 s, silent, 1080p60)

The curve with the glowing point at 1/6. It splits: one point climbs to 1/3, the other falls to 0, and the segment stretches
between them; the point under the old one appears and the RED gap opens. The ends slide through several other splits, the
average stays under the old point, the gap closes for a moment when both ends meet there. Then the camera turns, and the curve is
the front edge of a dome over a triangle; a new start point inside, it splits again, and the average lies under the dome.
One continuous camera path. At most three short Armenian captions.

## Picture notes

- `animations/scenes/_la3d.py` draws planes, lines and dots with its own camera, no curved surfaces. A dome needs its own
  drawing in the video's scene file. Safest: a sparse net of contour lines or a wireframe, see-through, so that the average
  under it can be seen; a filled surface only if the test shot proves that points, segment and faces hide each other
  correctly while turning (F10). Keep a frame cheap; same objects during a whole animation (F15).
- Set the edge "third suspect 0" on y = 0, entropy along z, and start at phi = 90, theta = -90, `persp=0`: then the curve is seen
  exactly as in the flat part. The rest of the dome stands behind and above it (the top is at 1,585, the edge only reaches 1):
  let it appear once the turn has separated them.
- The average is a vertical relation, in 3D too: a thin line parallel to z through the old point on the dome, the average on
  the segment and their common point in the triangle. The two markers and the RED gap must stay apart in every frame.
- Six suspects: simple figures with numbers, `Figure` in `scenes/_prisoners.py` exists. Sober tone, no jokes about guilt.
