# Codex review of the script, version 1 (2026-12-24)

15 findings, on version 1 of `PLAN.md` and `animations/narration/ma_harmonic.hy.json` (commit `fa3279c`). Decisions by the coordinating session; applied in
version 2. The Armenian in the report is Codex's and was not used.

| finding | what was done |
|---------|---------------|
| F1 only the common centre of the upper bricks is at 0 | accepted: one ORANGE disc for the upper bricks, with their number as its mass, one for the new brick; `((k - 1) · 0 - 1/2)/k = -1/(2k)`; the discs glide together, then the whole stack moves right. The voice names the two centres and "the common centre moves to the left" |
| F2 a one-sided stability rule | accepted, short: the centre has to be over the support; the surface where the bricks touch lights up; the two upper bricks move with their centre to its right end |
| F3 "equal two" and "equal four" | accepted: "greater than" everywhere; 64 is what the groups guarantee, 31 the first number that really does it; the 25/12 at four bricks is corrected in the table of the stops |
| F4 272 million steps are not enough | accepted: "fewer than 273 million", the counter stands at 272 400 600; the milestones on the way are gone; the point crosses the wall at the words "to the right of two" |
| F5 the groups are not tied to the partial sums | accepted: `H_2`, `H_4`, `H_8`, `H_16` and `H_(2^m) >= 1 + m/2` while the groups are stacked; `H_(n+1) > H_n`; `H_n > 2A ⇒ L_n > A` in `infinite` |
| F6 the test follows from one example | accepted: a beat of its own, `test`: both positions of the columns for a general positive decreasing f give the two bounds, then the statement |
| F7 the shading ends at n, the bound at n + 1 | accepted: first the area to n with `H_n > ln n`, then the last piece with `H_n > ln(n+1)` |
| F8 "these are the partial sums" after single terms | accepted: "the sum of the first n terms is the partial sum", with a bracket |
| F9 the prediction at the beginning is decoration | rejected (coordinator): every video of the series begins with a prediction; the options fall one after the other |
| F10 any large number answers stop 5 | accepted in sense: "what upper bound does the same shift give?"; the columns stay unshifted during the pause |
| F11 "neither the one nor the other" | accepted: "from these conditions alone we cannot decide" |
| F12 a single overtaking can be guessed | accepted in sense: which point passes every distance, and what does that mean for the race? |
| F13 27 bricks in 2,8 s | accepted: one calm zoom from the four bricks to the finished tower of 31, no insertions |
| F14 the length | in part (coordinator): the stop of F9 stays; other cuts, see "Length" and "Cut from version 1" in the plan. 8:55 with everything |
| F15 the straight tower of the hook | accepted: a new picture with all right ends at the edge |

---

**F1 · critical · `tower`, `series`.** The screen says “\(k-1\) centres at 0,” and the sums \(0+0+\tfrac12\) and \(0+0+0+\tfrac12\) reinforce that claim. Only the **common** centre of the upper stack is at 0. Show one orange marker for that stack, labelled with its mass in brick units. With rightward coordinates positive, show the new common centre as \(\big((k-1)\cdot0-\tfrac12\big)/k=-1/(2k)\). Then move the whole stack right by that distance. Replace “only the new one pulls to the left” in both narrations with “the common centre moves left.”

**F2 · critical · `rule`.** Both narrations give a one-sided stability rule. A centre can satisfy “must not go beyond the end” and still lie beyond the other side of the contact. Mark the actual contact interval and show that the vertical through the upper stack’s centre must meet it. At “exactly over the end,” move the rigid upper stack and its marker together to the right endpoint. Use the same rule at the table.

**F3 · critical · `count_ask`, `count_answer`.** Both voices ask for the overhang to **equal** two, then say the sum has to **equal** four. The screen uses \(\ge\), and the brief asks for a strict crossing. Ask for the **first doubling row that certifies \(L_n>2\)**. Prefill the brick counts and leave one lower-bound step to compute in the eight seconds. In the reveal, use \(H_{64}>1+6/2=4\), pointing back to the block \(1/3+1/4>1/2\) for strictness. Label 64 as the guarantee from these block bounds. Label 31 as the actual first crossing. The stops table’s “the sum is 2” at four bricks is also false. It is \(25/12\).

**F4 · critical · `task_answer`.** The narration says about 272 million steps are enough to get past 2, but \(x_{272\,000\,000}\approx1.999853\). The checker prints the first crossing at \(272\,400\,600\) and accepts rounding that count down. The animation also starts its run below 1 on the words “already to the right of two.” Cut the intermediate milestones here. Show \(y_n<2\), then \(H_n>20\Rightarrow x_n>2\), and move the first point across the wall on “to the right of two.” If a numerical guarantee stays, use 273 million.

**F5 · major · `blocks`, `infinite`.** The proof concludes \(H_n\to+\infty\) before the screen connects \(m\) completed groups to a partial sum. That connection first appears in `count_answer`. Move \(H_{2^m}\ge1+m/2\) to the stacking moment, indicate that the other partial sums increase too, then show \(H_n\to+\infty\). When the target switches to an overhang of \(A\), highlight \(H_n>2A\) before showing \(L_n>A\).

**F6 · major · `squares_answer`.** “This is Cauchy’s integral test” follows a single upper bound for \(1/k^2\). The two example rows illustrate the theorem, but the script skips the inference for a general \(f\). At \(a_k=f(k)\), reuse the two rectangle positions to build \(\int_1^{n+1} f(x)\,dx\le S_n\le f(1)+\int_1^n f(x)\,dx\). Highlight one side at a time and show that positivity makes both accumulated quantities increasing. The two bounds then explain why either quantity being bounded forces the other to be bounded. See Musoyan, PDF pp. 276–277.

**F7 · major · `cover`, `fit`.** The only shaded region in `cover` ends at \(n\), but the screen asserts the stronger \(H_n>\ln(n+1)\), which `fit` uses in the thousand-term example. Hold the shading at \(n\) while the voice says \(\ln n\). Then extend it under the last rectangle to the tick \(n+1\) as the stronger bound appears.

**F8 · major · `series`.** “These are the partial sums” and «Սրանք հարմոնիկ շարքի մասնակի գումարներն են» follow a list of individual terms while the screen labels individual bars. Replace the pointing sentence with “The sum of the first \(n\) terms is \(H_n\).” Reveal \(H_n\) there, with a bracket over the bars being added.

**F9 · major · `lean_ask`.** This is the decorative stop. At the plan’s own reading rate, the first option falls about 100 seconds after the pause, and the choice is settled about 231 seconds after it. The intervening work uses no decision from the student. Keep the opening question and definition of overhang. Cut the options, the six-second ring, and the later reminders and crosses tied to that card.

**F10 · major · `squares_ask`.** A student can write 10 and satisfy the prompt without transferring the rectangle argument. The picture during the pause only shows the position that gives a lower comparison. Ask, “What upper bound does the same one-unit shift give?” Keep the rectangles unshifted until the reveal so the student has to supply the move and account for the column left outside.

**F11 · major · `slip_ask`.** “Neither the one nor the other” and «ոչ մեկը, ոչ մյուսը» can sound like a third possible behaviour of the partial sums. For positive terms the partial sums are either bounded or eventually pass every fixed number. Make option C read «Միայն այս պայմաններից չենք կարող որոշել» in the voice and on the card. The two examples can then show why the hypotheses allow either outcome.

**F12 · major · `task_ask`.** The brief asks which point gets beyond every distance. The revised yes/no question only asks about a single overtake, which a guess can get right. Ask “Which point can pass every distance? Give a mark that proves it must overtake the other.” Use 2 as the revealed mark so the answer requires both earlier results.

**F13 · major · `count_answer`.** From «Իրականում» to «Ահա այդ աշտարակը» the timing model gives about 2.8 seconds for 27 separate insertions, the pushes, and the zoom. Cut directly from the four-brick tower to the settled 31-brick tower, with a one-brick ruler and \(L_{31}\approx2{,}01\). Use the hold to read that measurement. The repeated insertions have already done their explanatory work in `tower`.

**F14 · major · `length`.** `python -I` printed 202 checks and zero failures, but the 8:51 runtime is a character-count estimate. At 670 characters per minute the same script runs about 9:19. Cut the opening prediction sequence in F9 and the repeated “the first thousand” verdict in `task_answer`, then time the revised Armenian read-through with all pauses and holds. The actual delivery rate is still unverified.

**F15 · minor · `hook`.** The replacement brick lies at its half-overhang limit, with its right end half a brick beyond the edge. The script then puts the other right ends at the table edge and calls the result a straight tower. Cut to a straight tower with every right end aligned at the edge before drawing the question arrow.
