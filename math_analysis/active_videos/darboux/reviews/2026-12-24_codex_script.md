# Codex review of the script, version 1 (2026-12-24)

15 findings; the decisions are the coordinator's. The line numbers in the links belong to version 1.

| finding | severity | what was done in version 2 |
|---|---|---|
| F1 | critical | accepted: `takeaway` shows S - s at most λ times the absolute value of f(b) - f(a) |
| F2 | critical | accepted, on the screen: one closed part I_i, inf and sup on it, the upper one not reached (hollow dot); then the two general sums; 14/64 < A < 30/64 with the fractions |
| F3 | critical | accepted, on the screen: "for every division", s ≤ L ≤ U ≤ S with L = sup s, U = inf S, then L = U; σ in the same bracket. The voice now says "however we divide". The reverse half (S - s ≤ 2ε) is a note in PLAN.md, not a line on the screen |
| F4 | critical | accepted: the sentence ends after the two heights, then the voice names the sums; the gliding point is replaced by a standing general case with both comparisons and the widths that add up; the voice gives both comparisons |
| F5 | critical | accepted: at n = 100 the ORANGE mark settles at 0,02 with a visible gap; the marks meet only in a state labelled λ → 0 |
| F6 | critical | accepted except for the badge: f(0) = 0, the formula for 0 < x ≤ 1, "integer part", ellipsis and filled origin instead of the wedge; the voice reads the definition by its steps. Theorem 3.4 stays: it stands on printed page 154, just after the pages the reviewer had |
| F7 | major | accepted: 1/3 moved to a new beat `third` after the monotone functions, with the sum of the squares and S_n - s_n = 1/n; the midpoint decimal is gone |
| F8 | major | accepted: the heights 36/64, 49/64, 64/64 of one part stand on the card, the voice asks to compare; the note on 1/16 corrected (4 · 1/64 instead of 8 · 1/64), also on the panel of `column` |
| F9 | major | accepted: sign at the words, ring after the last syllable, full length; the check counts it so |
| F10 | major | accepted: the spike stands on the card; the student says how many parts can touch the point and whether the claim is refuted; the count gives 2λ |
| F11 | major | accepted: n = 100 is only the boundary case; the division into 101 parts, λ = 1/101, is the first row of the criterion card |
| F12 | major | accepted: the five rectangles slide together in 1,2 s; the cross stands on h = 1, not on the true inequality; "eleven are enough, but not the fewest" |
| F13 | major | accepted: "every part contains both kinds of points" is said and stands on the card; the answer halves one of the thousand parts under a lens, the scale stands still |
| F14 | major | accepted: every hold and the 0,35 s after each beat are counted; the cuts are listed in PLAN.md, "Length"; `between` became one sentence of `criterion` |
| F15 | minor | accepted: [0, 1] on the card, the dots at 0 and 1 come first |

## The review

1. **F1 · critical · `takeaway`**  
   The beat’s display column gives \(\lambda(f(b)-f(a))\) for a **monotone** function. Applied to the decreasing \(1/x\) example just shown, that gives a negative upper bound for a positive gap. Use the formula from the expanded takeaway card everywhere in this beat, \(S-s\le\lambda|f(b)-f(a)|\). [Beat and takeaway card](../PLAN.md:71)

2. **F2 · critical · `lower`, `upper`**  
   The general definition shows \(m_i=\inf f\) and \(M_i=\sup f\) without saying where to take them. Both levels touch the wavy graph, so the example also leaves students with the impression that the bounds must be attained. No general sum formula follows. Label one closed part \(I_i=[x_i,x_{i+1}]\), show \(m_i=\inf_{I_i}f\) and \(M_i=\sup_{I_i}f\), then show \(s=\sum m_i\Delta x_i\) and \(S=\sum M_i\Delta x_i\) in turn. Use a hollow endpoint at one unattained bound. Keep \(14/64\) and \(30/64\) visible when asserting the area bound, since \(0{,}22\) rounds the lower sum upward. Musoyan gives the closed-part definitions on PDF p. 147.

3. **F3 · critical · `criterion`, `between`**  
   Both readings describe choosing a refinement, then say that exactly one number remains “between them.” This leaves two things implicit: the mesh condition ranges over arbitrary partitions, and the unique number is common to **all** the Darboux intervals. Put «ցանկացած տրոհման համար» beside the small-mesh implication. Then show \(s(P)\le L\le U\le S(P)\), with \(L=\sup_P s(P)\) and \(U=\inf_P S(P)\). The vanishing gap forces \(L=U\). In `between`, qualify convergence by that condition and use the same bracket for \(\sigma\). To justify the reverse implication in one screen line, show that if every sufficiently fine tagged sum lies within \(\varepsilon\) of \(I\), its infimum and supremum give \(S-s\le2\varepsilon\). This is the argument on PDF pp. 150–151.

4. **F4 · critical · `point_answer`, `any_two`**  
   The Armenian «ամենափոքր արժեքը բարձրացավ, … ամենամեծն իջավ՝ մեկ ութերորդ և հինգ ութերորդ» attaches \(1/8\) and \(5/8\) to the extrema by ear. English has the same ambiguity. Both changed heights are \(1/4\). End the sentence after the two height changes, then name the **sums** at their existing reveal. For the general proof, replace the moving tick with a static split that shows both bound comparisons and that the two widths add to the old width. The current voice explains only the lower comparison before `any_two` relies on both. [Refinement beats](../PLAN.md:55)

5. **F5 · critical · `spike`**  
   At \(n=100\) the directions bring the orange mark “down to the BLUE one,” while the same row gives \(S=2/100\) and \(s=0\). Settle the orange mark at \(0{,}02\) and keep the red gap visible. If the two marks are shown coinciding, reserve that image for a separate state explicitly labelled \(\lambda\to0\). [Spike beat](../PLAN.md:67)

6. **F6 · critical · `jumps`**  
   The displayed \(1/[1/x]\) is undefined at \(0\), yet the first rectangle and the frame height use \(f(0)\). The planned solid wedge can also read as part of the graph. Show \(f(0)=0\) and \(f(x)=1/\lfloor1/x\rfloor\) for \(0<x\le1\), label the floor as the integer part, and end the drawn steps with an ellipsis and a filled origin. Read the definition in Armenian in place of the opening rhetorical question. The assigned PDF range ends during Theorem 3.3, so omit the 3.4 badge unless the owner verifies the reference separately. [Staircase beat and drawing notes](../PLAN.md:68)

7. **F7 · major · `criterion`, `between`, `jumps`**  
   The \(1/3\) reveal uses formulas for equal partitions before the script establishes integrability for arbitrary small mesh. It also gives the two formulas about 1.1 seconds from the Armenian anchor to the end of the beat at the stated pace. Move the reveal after the monotone bound in `jumps`. Reuse the \(x^2\) plot, briefly show \(s_n=n^{-3}\sum_{k=0}^{n-1}k^2\to1/3\), and use the already established \(S_n-s_n=1/n\) to bring the marks together. Cut the midpoint decimal in `between` and keep the focus there on \(s\le\sigma\le S\).

8. **F8 · major · `gap_ask`, `column`**  
   “Narrower, lower, twice as many” gives no quantitative relation between the old height and the two new heights. Seven seconds makes \(1/8\) largely a guess unless the student independently discovers the relation. Before the pause, label the old interval’s two endpoints and midpoint with their three graph heights. Leave the red rectangles unchanged and ask students to compare the two height increases with the original increase. In the distractor notes, correct the explanation of \(1/16\). It is the **old** mean strip area. The new mean is \(1/64\). The distractor comes from quartering the old total while keeping the old count. [Stop and distractor notes](../PLAN.md:83)

9. **F9 · major · all six `_ask` beats**  
   The ring is anchored to the start of «Դադար տվեք», while the checker adds the full pause after the voice. At the script’s estimated rate, starting the countdown at that anchor spends about 1.7 seconds of it on speech. The nominal five-second `parts_ask` stop would give about 3.3 seconds of silence. Show the pause icon at the spoken cue, start the countdown after the clip ends, and hold the complete task unchanged for the stated silent interval.

10. **F10 · major · `slip_ask`, `spike`**  
    Seven seconds asks students to invent a discontinuous function and decide whether it is integrable before they have seen any such example. The follow-up uses the student’s answer only if they happen to invent the spike. Put the single-spike graph on the pause card and ask whether it refutes the claim and how many closed parts can contribute to \(S\). Then use their count to reveal the shared-endpoint case and \(S-s\le2\lambda\). [Counterexample beats](../PLAN.md:66)

11. **F11 · major · `parts_ask`, `parts_answer`, `criterion`**  
    This is the most dispensable stop as written. The student finds \(101\), but the plot shows \(100\) and the criterion uses only “as small as we like.” Show the \(100\)-part plot briefly as the boundary case, then make the \(101\)-part partition the first example on the criterion card. Label its longest part \(\lambda=1/101\), and carry the student’s \(1/101<1/100\) into the general condition.

12. **F12 · major · `task_answer`**  
    The five rightward slides need \(4.0\) seconds, but the Armenian leaves about \(1.5\) seconds between «սահեցնում ենք աջ» and «Սյան լայնությունը» at the script’s estimated pace. The checker counts through the later height phrase. Slide the five strips together in about \(1.2\) seconds so the column is settled for the width brace. Also move the cross from the line \(1/11<1/10\), which is true, to the mistaken height \(h=1\). Eleven parts work. The question asks for the minimum. [Final task answer](../PLAN.md:70)

13. **F13 · major · `dirichlet_ask`, `dirichlet_answer`**  
    The viewer is asked to infer both bounds before the script supplies the decisive fact that every positive-width part contains both kinds of points. The answer then switches from \(1000\) parts to \(10,20,40\) while saying the rectangles narrow. Give the density fact as a short cue on the pause card and let students derive the sums. In the answer, zoom into one of the \(1000\) parts and split it, with a rational and irrational point in each child and the scale fixed.

14. **F14 · major · `hook`, `column`, `task_answer`, `closing`**  
    The checker’s \(8{:}58\) includes the six silent pauses and the `slide` hold. If the final \(1.5\)-second and \(2\)-second holds are additional, the estimate is already \(9{:}02\) before ordinary beat padding. The exact runtime depends on the voiced clip lengths and whether those holds overlap speech. Cut the rectangle-fit gag and the unexplained moving sum marks in `hook`. In `column`, keep the four-versus-eight width comparison and cut the two separate distractor animations. Budget the remaining holds after speech explicitly. [Length estimate](../PLAN.md:155)

15. **F15 · minor · `closing`**  
    The closing plot starts drawing at denominator \(2\). On the displayed interval \([0,1]\), the reduced forms \(0/1\) and \(1/1\) give two points at height \(1\), above every dot the script schedules. Put \([0,1]\) on the card and show those two dots first. Then reveal the sample interior dots and leave the integrability question on screen.
