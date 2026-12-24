# Codex review of the script, version 1 (2026-12-24)

14 findings; the decisions are the coordinator's. Applied in version 2 of `PLAN.md` and `animations/narration/ma_length.hy.json`.
The Armenian in the report is Codex's and was not used.

| finding | severity | what was done in version 2 |
|---|---|---|
| F1 | critical | accepted: the integral is called I; `integral` shows p(P) ≤ p(P_k) and p(P_k) → I, so p(P) ≤ I and sup p = I; one sentence in the voice; ≤, not < |
| F2 | critical | accepted: the chord of x√x lies above the graph; only the ruler compares the lengths |
| F3 | critical | accepted: one line for any division, p = Σ 2·sin(Δθ_i/2) < Σ Δθ_i = π/2, before the equal chords; the voice says why (each chord is shorter than its arc) |
| F4 | critical | accepted with a change (coordinator): the stop stays, but it asks about our staircase on this arc, however fine we make it; the answer uses the same staircase with 2048 steps, not the diagonal; no vertex is marked before the answer |
| F5 | major | accepted: the card has the conditions of "inscribed", sup p < +∞ directly above l = sup p, and "this is enough" at the continuous derivative |
| F6 | major | accepted: the question is which total error is halved when n is doubled; the voice names no formula; the table and the general sentence are gone, two bars show it |
| F7 | major | accepted: 1 + (3/2)√x and √(1 + (9/4)x) side by side, which one measures the curve; both numbers come later, in `task_number` and `task_check` |
| F8 | major | accepted: what does the length do when the steps become more; tends to √2, stays 2, tends to a number strictly between; the staircase in the plot carries n = 4 |
| F9 | major | accepted: the chord keeps its two ends; the arc is a pale band under the thin chord, nothing is enlarged; the tangent at (c, f(c)) stands in the plot; x_1 < c < x_2 and the conditions of the theorem on the screen |
| F10 | major | accepted: the live number is called "all pieces together", n changes only when the way is whole again |
| F11 | major | accepted: its own beat `task_number` with two held screens; the sentence about three halves is gone |
| F12 | major | accepted: the three cuts and a shorter `paradox`; the second stop comes 117 s after the first pause |
| F13 | minor | accepted |
| F14 | minor | accepted: the lines say which cases were tried; the limit between two stops is 120 s; the last frame is checked by eye in the build |

## The review

**F1 · critical · `integral`.** The proof identifies the Riemann-sum limit with the supremum before showing they are equal. The caption “a new vertex makes \(p\) only longer, so \(p\) never passes \(l\)” assumes the result and suggests a strict increase even on a straight segment. **Fix.** Call the integral \(I\) first. Show an arbitrary partition \(P\) and refinements \(P_k\) whose mesh tends to zero. Put \(p(P)\le p(P_k)\) beside the refinement and \(p(P_k)\to I\) beside the sum. This shows every \(p(P)\le I\) and that lengths approach \(I\), so the final frame can say \(\sup p=I\). Musoyan gives the mesh-limit definition on printed p. 183 and the supremum definition on p. 186.

**F2 · critical · `task_check`.** The BLUE endpoint chord is storyboarded “under the graph.” The graph of \(x^{3/2}\) is strictly convex, so its endpoint chord lies **above** it in the interior. **Fix.** Draw the straight segment between the actual endpoints above the curve. Use the ruler to show the comparison of lengths.

**F3 · critical · `definition`.** Equal-angle inscribed lines approaching \(\pi/2\) show that the supremum is at least \(\pi/2\). The upper bound for *arbitrary* inscribed lines is present only in the build notes. **Fix.** Before the equal-angle limit, show one line for an arbitrary angular partition, \(p=\sum_i2\sin(\Delta\theta_i/2)\le\sum_i\Delta\theta_i=\pi/2\). Then the existing limit establishes that this bound is the least one.

**F4 · critical · `rule_ask`, `rule_answer`.** Both versions ask which condition *no staircase* satisfies. A staircase can itself be the curve. The question shows a coarse staircase on the arc, while the reveal uses a fine staircase on the diagonal to dismiss the other options. The visible off-arc dots make the intended choice largely decorative. **Fix.** Keep the four-step arc and ask which marked vertices must be removed and how many chords will remain. Leave all dots alike during the pause. On the reveal, remove the four off-arc vertices and join the five remaining vertices in order to get four chords. This gives the student a decision the next animation uses directly.

**F5 · major · `takeaway`, `closing`.** The card that stays beside the closing question drops the finiteness condition and reduces “inscribed” to vertices lying on the curve. A student using that card can conclude that taking the supremum always gives the curve a length. **Fix.** Keep “in order, from end to end” beside the chord sketch and put \(\sup p<+\infty\) directly above \(l=\sup p\). Label the continuous-derivative condition as sufficient.

**F6 · major · `slip_ask`, `slip_answer`.** “The area comes out right” sounds like equality at a finite \(n\), while “for the area it is enough to be close” drops the common interval and the vertical-gap condition. The Armenian «մեկ բաժանած երկու էն» can also be heard as \((1/2)n\). **Fix.** Ask which *total* error halves when \(n\) doubles and which stays fixed. Reveal the two products, leave \(1/(2n)\) on screen, and have the voice say only that the total area error tends to zero. Cut the eight-entry table and the general slogan.

**F7 · major · `task_ask`, `task_answer`.** With the derivative and the general length formula both supplied, the final stop tests squaring a coefficient. It never asks the student to distinguish the chord calculation from the staircase calculation. **Fix.** Show \(\sqrt{1+(9/4)x}\) and \(1+(3/2)\sqrt{x}\). Ask which measures the graph and which counts the horizontal and vertical travel. Use the first in the integral and carry the second into `task_check`. Eight seconds can go to that one decision.

**F8 · major · `stairs_ask`.** “Almost \(\sqrt2\)” overlaps with “some number between them.” Also, the panel says \(n=1024\) while the plot still depicts four steps. **Fix.** Ask what happens as \(n\) increases. Use “tends to \(\sqrt2\),” “stays exactly \(2\),” and “tends to a limit strictly between \(\sqrt2\) and \(2\).” Label the plotted staircase \(n=4\) and keep \(1024\) on the question card.

**F9 · major · `piece_ask`, `slope`.** The lens says the BLUE chord lies on the arc, then changes to a “larger piece” just as the exact slope of the original chord is used. Enlarging the piece can mean changing the chord. Also, \(c\) is an \(x\)-coordinate, while the narration calls it a point on the piece. **Fix.** Keep the two chord endpoints fixed and widen only the view. Use slight visual separation between chord and arc, and show \(x_{\rm left}<c<x_{\rm right}\) with the tangent drawn at \((c,f(c))\). At “Lagrange,” add the short on-screen condition that \(f\) is continuous between the endpoints and differentiable in the interior.

**F10 · major · `stairs_answer`.** The build notes acknowledge that the route breaks apart during the two glides, but the beat keeps the live route length at \(2{,}000\). At that moment the picture shows detached pieces. **Fix.** During the glides label \(2{,}000\) as the sum of the pieces’ lengths. Restore the route-length label and change the step count when the path reconnects.

**F11 · major · `task_answer`.** At the script’s speech rate, the substitution and its two bounds get about 4 seconds, and the transformed integral gets about 3 more before the rounded answer arrives. The voice reads the final fraction while the screen is still meant to introduce the transformed integral. **Fix.** Cut the spoken “three halves” correction. Use that time for two held screens. Show \(u\), \(dx\), and the new bounds on the first, then the transformed integral and its antiderivative on the second. Say \(56/27\) when that result appears.

**F12 · major · `lens`, `arc`, `rule_ask`.** The first two pauses are about 130 seconds apart, and the estimated total of 8:51 leaves about nine seconds for a slower read or extra holds. **Fix.** Cut the repeated opening-square comparison and the final “place/direction” sentence in `lens`, plus the last sentence in `arc`. Keep the arrows and the existing length marks. Those cuts save about ten seconds before stop 2. A timed Armenian read with the full holds will settle the runtime.

**F13 · minor · `piece_ask`.** The stop notes equate \(0{,}000025\) with “25 thousandths.” It is 25 millionths. **Fix.** Keep \(0{,}000025\) as the forgotten-root distractor and delete the verbal equivalent.

**F14 · minor · `definition`, `closing`, `rule_ask`.** `python -I math_analysis/active_videos/length/check_numbers.py` printed `216 checks, 0 failures, 0.8 s`. Some check labels claim more than the tests establish. The supremum test samples the displayed polygons, the closing test searches three Armenian words, and the stop-spacing test allows 150 seconds. **Fix.** Name those checks after what they measure, use about 120 seconds for the spacing check, and review the last frame and its narration together for an accidental answer.
