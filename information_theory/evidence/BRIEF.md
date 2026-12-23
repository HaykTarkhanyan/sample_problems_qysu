# Brief: can evidence make a judge less certain?

Source: Ashot Harutyunyan, deck `L-5`: the exercise on slide 15 ("Compute all possible entropies (how many?)"), the court
case in words on slide 24, the second table on slide 41. The suspects that produce exactly these two tables, the picture on
the entropy curve and the dome are ours. He proves H(X|Y) ≤ H(X) with the divergence, slides 34-40.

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
- **All entropies of the exercise:** H(X) = 0,650; H(Y) = 1; H(X,Y) = 1,459; H(X|Y) = 0,459; H(Y|X) = 0,809. The parts:
  H(X|A) = 0,918, H(X|B) = 0, H(Y|not guilty) = 0,971, H(Y|guilty) = 0. Chain rule both ways: 1 + 0,459 = 0,650 + 0,809 = 1,459.
- **A different question, "who is it?":** log2 6 = 2,585 bits before, log2 3 = 1,585 after either clue: always exactly 1 bit less.
- **Dome, three suspects:** before (2/3, 1/6, 1/6), H = 1,252. Clue A: (1/3, 1/3, 1/3), H = log2 3 = 1,585. Clue B:
  (1, 0, 0), H = 0. Each with probability 1/2. Average 0,792, I = 0,459. The front edge of the dome (third suspect ruled
  out) is the curve h.
- **Final task (slide 41 as a story):** eight equally likely suspects, the clue says whether the culprit is among the first two.
  Guilt of number 1: 1/8 → 1/2 (probability 1/4) or 0 (probability 3/4). Uncertainty: 0,544 → 1 or 0; average 0,25;
  I = 0,294.
- **Closing question:** can there be evidence where **every** possible outcome raises the uncertainty? (no: the average cannot
  rise; never shown or said)

## Story

1. **Hook.** Six suspects, one culprit. The judge asks about number 1: the probability is 1/6, rather not guilty. A clue
   comes: the culprit is one of the first three. Three people are out. Is the judge more certain about number 1 now?
2. **Measuring uncertainty.** The entropy curve: at 0 and at 1 there is nothing to ask, at 1/2 it is one bit, like a coin.
   Where the height comes from: average surprise, once, on 1/6: (1/6)·log2 6 + (5/6)·log2(6/5) = 0,650.
3. **The table.** The six cards of the suspects sort themselves into the four cells: that is the joint distribution of
   the exercise. "How many different entropies can we compute here?" (open until step 9)
4. **Question with three options:** the clue says "one of the first three". The uncertainty about number 1 a) falls, because we
   learned something; b) stays, because the clue does not name him; c) rises. Hold for the thinking time.
5. **Answer: it rises,** from 0,650 to 0,918: 1/3 is closer to 1/2, and we were nearly sure before. The objection "but three
   people are out" is right for another question: who is it? There the clue always takes away exactly one bit. So the
   uncertainty belongs to a question.
6. **The other clue** gives 0: number 1 is out. The point on the curve has split into two, one went up, one fell.
7. **On average.** Both clues have probability 1/2. The average guilt is the old 1/6 (the balance), so the average uncertainty
   is the point of the segment between the two points that lies exactly under the old one: 0,459 < 0,650.
8. **Always?** Move both ends and the weights: the segment stays below the curve, because the curve bends downwards. The gap is
   what the evidence gives: the mutual information, 0,191 here. It is 0 only when both ends lie at the old point: the
   clue has nothing to do with number 1.
9. **The exercise, all of it:** the entropies as bars; H(X,Y) built in two ways. How many: five, and the mutual information.
10. **More than two answers.** Three suspects: the distribution is a point of a triangle, the uncertainty is a dome over it. The
    camera turns: our curve was the front edge of this dome. The same split: one point climbs to the top, one falls to the
    corner, the average lies under the dome.
11. **Why it holds for any number:** each term -x·log2 x bends downwards, and so does their sum.
12. **Takeaway card.**
13. **Final task** (eight suspects), solved: the clue can take the judge to one full bit, and still 0,25 on average.
14. **Closing question** (not answered).

If it gets too long: 9 becomes one picture with the finished bars, 11 one sentence.

## Traps (say or show it right)

- "Uncertainty" is always about a named question. "The judge knows less" is wrong: the judge knows more, and is less sure
  about number 1.
- A clue that raises the uncertainty is not a bad clue. Do not suggest that the judge should not look at it.
- "On average" is over the clue, before it is known, with the probabilities of the clues; not over many judges.
- The two weights need not be equal; for the eight suspects they are 1/4 and 3/4. The point under the old one is then not the
  middle of the segment.
- Strictly below the curve only when the ends differ. I = 0 exactly when X and Y are independent.
- The slides mix H(X/Y) and H(X|Y); the video always writes H(X|Y).
- H(Y|X) and H(X|Y) are different numbers, I(X;Y) is the same from both sides (1 - 0,809 = 0,650 - 0,459 = 0,191).

## Colours

ORANGE: the entropy curve and the dome. INK with a glow: the state before the clue. BLUE: everything after a clue (the two
points, the segment between them, the average on it), told apart by the names A and B. RED: the gap, what the evidence gives,
I(X;Y). MUTED: axes, triangle, ghosts, suspects who are out.

## Test shot (20-30 s, silent, 1080p60)

The curve with the glowing point at 1/6. It splits: one point climbs to 1/3, the other falls to 0, and the segment stretches
between them; the point under the old one appears and the RED gap opens. The ends slide through several other splits, the
balance point stays under the old one, the segment never touches the curve. Then the camera turns, and the curve is the front
edge of a dome over a triangle; the point moves inside, splits again, and the average lies under the dome. One continuous
camera path. At most three short Armenian captions.

## Picture notes

- `animations/scenes/_la3d.py` draws planes, lines and dots with its own camera, no curved surfaces. A dome needs its own
  drawing in the video's scene file: contour lines or a mesh of small faces sorted from back to front (the dome is one bent
  sheet, so sorting by depth is enough), see-through enough to show the average under it. Keep a frame cheap.
- In the front view (`persp=0`, looking along the triangle) the rest of the dome stands behind and above the edge: the top is
  at 1,585, the edge only reaches 1. Let the dome appear as the camera starts to turn.
- The average is a vertical relation: use a thin drop line from the old point through the balance point to the axis.
- Six suspects: simple figures with numbers, `Figure` in `scenes/_prisoners.py` exists. Sober tone, no jokes about guilt.
