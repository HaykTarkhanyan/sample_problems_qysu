# Brief A4: an area caught between two sums (Darboux sums)

Musoyan 5.2-5.3, PDF pages 145-154 (theorems 2.1, 2.2, 3.1, 3.4). Key `ma_darboux`. Quarry: `scenes/darboux_sums.py`. The book has no
figure here.

**The student can, after the video:** build the lower and the upper sum; say why every lower sum is at most every upper one;
decide with the difference of the two whether a function is integrable; give a bounded function that is not.

## Data (exact)

- **x² on [0, 1], n equal parts:** n = 4: 0,2188 and 0,4688; n = 10: 0,2850 and 0,3850; n = 100: 0,3284 and 0,3384 (≈; the area is
  1/3). The difference is exactly 1/n.
- **Why 1/n:** the small rectangles between the two staircases slide sideways into one column of width 1/n and height
  f(1) - f(0) = 1. The same for every increasing function: (f(b) - f(a))·(length of a part).
- **Compute:** for a difference below 0,01 we need n = 101 (n = 100 gives exactly 0,01).
- **One more point:** [0, 1] as one part: 0 and 1. Add 1/2: 1/8 and 5/8. The lower sum grew, the upper one fell.
- **Dirichlet's function:** 1 at rational, 0 at irrational points. On every part the lowest value is 0, the highest 1: always 0 and 1.
- **One spike:** 0 everywhere, 1 at one point. Lower sum 0, upper sum at most 2·(length of a part), so the difference goes to 0.
- **Final task:** f(x) = x on [0, 2], 4 equal parts: 1,5 and 2,5; how many parts until the difference is below 1/10? The difference is 4/n, so 41.
- **Closing question:** the function that is 1/q at p/q (in lowest terms) and 0 at irrational points jumps at every rational point. Is it
  integrable? (yes; never shown or said)

## Story

1. **Hook.** The area under x² from 0 to 1. We cannot measure it, but we can catch it: columns from below, columns from above.
2. Four parts: the two sums, the area is between them.
3. **Stop 1, predict:** we add one more point of division. The lower sum a) can only grow or stay, b) can fall too, c) stays the same.
   Then the picture: a column splits in two, and its lower half may only rise.
4. So every lower sum is at most every upper sum, also for two different divisions: put both together.
5. More parts: 4, 10, 100. The difference is a row of small rectangles; they slide into one column: 1/n.
6. **Stop 2, compute:** how many parts for a difference below 0,01?
7. **The criterion:** the difference of the two sums goes to 0 when the parts get finer. The common number is the integral; any sum with
   points chosen in between is caught too.
8. **Stop 3, predict and break:** Dirichlet's function: what are the two sums? They never meet: no integral. Bounded is not enough.
9. **Stop 4, find the slip:** "a function that is not continuous has no integral." One spike: put it into a thin column. And an increasing function
   with many jumps: the column of the differences again.
10. **Final task,** takeaway card, closing question.

## Traps

- Lower and upper sums use inf and sup on the part, not the values at its ends; for an increasing function they are at the ends.
  Say this when x² is used.
- "Finer" means that the longest part goes to 0, not only that n grows.
- "The two sums meet" is about the limit; for x² they are never equal.
- The one spike can lie on a division point: then it touches two parts, therefore 2·(length).
- An increasing function may have infinitely many jumps; do not promise more than theorem 3.4.

## Picture

High point: the small rectangles slide into one column, slowly, one after another. Lower columns BLUE, upper ORANGE, their
difference RED, the graph INK. n = 100 is drawn as an outline, not as 100 borders.
