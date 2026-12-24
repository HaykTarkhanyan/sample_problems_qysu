# Codex review of the script "a surface under the microscope", version 1, 2026-12-24

15 findings on version 1 of `PLAN.md` and `animations/narration/ma_plane.hy.json` (commit `041b18c`). The decisions are the coordinating session's; version 2 of the
script holds the result. The Armenian in the report is Codex's and was not copied. The report below is as written, only citation tags are dropped.

## What was done with each finding

| finding | beats | done in version 2 |
|---------|-------|-------------------|
| F1 | `predict_answer`, `tangent`, `steps`, `takeaway` | applied: the plane of the partial derivatives is "the only candidate" until the test is passed; "tangent plane" is said and shown for the first time together with the test in `tangent`; "the candidate of the second surface did not pass". All statements stand beside the formula Z = z₀ + A·Δx + B·Δy |
| F2 | `definition`, `diagonal_answer`, `ratio` | applied: the zoom runs, the distance ρ keeps its length in the lens and the RED piece gets shorter; live ratio; the increment is measured upright over P from the height z₀; the bound E/ρ = ρ ≤ s for the whole window. The voice says that the error of the second surface goes to 0 as well |
| F3 | `microscope`, `tangent`, `steps` | applied: the ratio always stands with x = y = h > 0; `check_numbers.py` looks for this |
| F4 | `tangent` | applied: Δy = 0, Δx ≠ 0, ρ = abs(Δx), abs(E/Δx) = abs(E)/ρ → 0 before the limit; the same for B |
| F5 | `claim`, `partial_ask`, `partial_answer` | applied with a change (coordinator): stop 4 is a calculation now. The card gives f'ₓ outside the origin and at the origin; the student computes it on y = x and says what is wrong with it at the origin. The answer, not continuous, is the missing condition and leads to the theorem. The three candidate conditions are gone |
| F6 | `task_ask`, `task_answer` | applied with a change (coordinator): the student fills in the candidate, the bound and the verdict; p = y²·x²/(x² + y²) stands on the card as a hint, the bound does not |
| F7 | `predict_ask` | applied: "what can be concluded from this alone?", c is "if a plane comes out, it is horizontal"; a mask on the glass with slits instead of a cover on the surface |
| F8 | `diagonal_answer`, `microscope` | applied, the other way round: the window shows 3,8 steps now, so h can start at 2 inside it; the marked point keeps its place in the lens, so h/s stays 2 and it is a nearer point at each zoom |
| F9 | `takeaway`, `closing` | applied: both clauses, "exist around P₀" and "are continuous at P₀", in the voice, on the full card and on the small one |
| F10 | `diagonal_ask`, `diagonal_answer` | applied: "the same positive h" is said, h > 0 and h → 0+ stand on the card, h is already put in; E = f(h; h) - 0 = f(h; h) on the screen and "the error is exactly this height" in the voice |
| F11 | `steps`, `closing` | applied: "one way along which the ratio does not go to zero"; "along any straight line through the origin the slope at that point is zero"; the ratio test stays beside the question |
| F12 | `hook`, `microscope` | applied: two moves with a rest at zoom 10 in `hook`; in `microscope` the zoom starts a phrase earlier and 10, 100, 1000 are keyframes at their words |
| F13 | whole video | applied: 197 characters less, 8:36 instead of 8:52; stop 4 comes 1:59 after the pause of stop 3 (was 2:12). The cuts are listed in `PLAN.md` under "Length" |
| F14 | `theorem` | applied with a change (coordinator): the example is gone; the voice keeps "sufficient, but not necessary: if it is violated, we go back to the definition" |
| F15 | `microscope`, notes | applied: the posts show where the gap is, its size stands in the equation; nothing is measured in the slanted picture |

## The report

**F1 · critical · `tangent`, `predict_answer`, `steps`.** Both narrations call the plane with the two partial-derivative slopes the tangent plane before requiring the error test. That wording gives the counterexample a tangent plane too. Keep **«Միակ թեկնածուն»** on the sheet until the test is shown, then put \(Z\) is tangent \(\Longleftrightarrow |z-Z|/\rho\to0\) on screen. Scope the existence verdicts to planes of the form \(Z=z_0+A\Delta x+B\Delta y\). Musoyan defines tangency using perpendicular distance in space and proves the equivalence used here for nonvertical planes.

**F2 · critical · `definition`.** A shrinking disc with shrinking red gaps shows the *raw* error getting small. The counterexample does that too. At «նույնիսկ հեռավորության», show \(\rho\) in the base plane and measure \(\Delta z\) vertically at \(P\), from height \(z_0\). Keep the zoom window fixed on screen as its sampled radius \(s\) shrinks. For the bowl, show the bound \( |E|/\rho=\rho\le s\) across the whole window, with \(0<\rho\le s\).

**F3 · critical · `claim`, `steps`, `microscope`.** The recurring \(E/\rho=1/(2\sqrt2)\) loses its path label. The ratio is zero on either axis and changes sign on the other half of the diagonal. Attach \(x=y=h>0\) to the readout every time it returns.

**F4 · major · `tangent`.** The proof jumps from \(A+E/\Delta x\) to \(A\). The definition controls \(E/\rho\), and \(\Delta x\) can be negative. Before the limit arrow, show \(\Delta y=0,\ \Delta x\ne0\), then \(\rho=|\Delta x|\) and \(|E/\Delta x|=|E|/\rho\to0\). Swap the axis labels for the \(B\) step.

**F5 · major · `condition_ask`, `condition_answer`.** Stop 4 is the closest to decoration. In eight seconds, students are asked to test two unfamiliar hypotheses on the counterexample and identify a sufficient one they have yet to learn. The reveal does that work for them. Ask instead whether this same surface refutes the repair “a slope exists along every straight line.” Leave \(f(tv)/t=\square\) and the failed diagonal ratio visible. After the pause, fill the blank using the scaling identity for \(t\ne0\), then introduce the theorem.

**F6 · major · `task_ask`.** The card asks for a yes/no verdict, which a student can guess from the zero axis slopes. The eight-second pause also leaves little time to discover the all-point bound from scratch. Display \(p=y^2[x^2/(x^2+y^2)]\) before the ring. Ask students to fill in \(Z=\square\) and \(0\le p\le\square\) for all nearby points. Use those two entries in the reveal before dividing by \(\rho\).

**F7 · major · `predict_ask`.** “What will the microscope show?” asks for an outcome, but the intended choice gives the range of outcomes compatible with the evidence. Ask “What can you conclude from the two axis sections alone?” Make option c “If there is a tangent plane, it is horizontal.” Use an opaque screen mask around the two slices. The proposed flat 3D cover can itself look like evidence for option a.

**F8 · major · `diagonal_answer`, `microscope`.** At zoom 1, \((1,1)\) lies at radius \(\sqrt2\), outside the lens’s unit disc. Also, a post attached to the same physical point cannot keep its displayed length while zoom changes. Start the in-lens sweep at \(h=0,5\), with heights \(0,25\), \(0,025\), \(0,0025\) for the three successive samples. Once the microscope starts, keep \(h/s\) fixed so the marker samples a nearer point at each zoom.

**F9 · major · `takeaway`, `closing`.** The persistent Armenian card drops the neighborhood hypothesis that the theorem card states. Its top line supplies finite derivatives only at \(P_0\). Put both clauses on the same row of the full and reduced cards: both partial derivatives exist in a neighborhood of \(P_0\) and are continuous at \(P_0\).

**F10 · major · `diagonal_ask`, `diagonal_answer`.** Both voices give the distance as \(h\sqrt2\) without saying \(h>0\). The condition is in the numbers column, but the plan gives it no reveal cue. Say “positive \(h\),” attach \(h>0\) to the point and use \(h\to0^+\) on the card. Pre-fill \(f(h,h)=h^3/(2h^2)=\square\) so the eight seconds go to cancellation and the limit. In the answer, replace the ambiguous «սա» with the on-screen equality \(E=f(h,h)-0=f(h,h)\).

**F11 · major · `steps`, `closing`.** The short screen instruction «ոչ՝ մեկ ուղղություն» can leave students treating straight-line checks as the whole test. The closing question then supplies every straight-line slope, which can sound like it has already settled the question. In `steps`, say “one approach along which the ratio fails is enough.” In `closing`, say explicitly that the slope **at the origin along each fixed straight line** is zero. Keep the general ratio criterion beside the question.

**F12 · major · `hook`, `microscope`.** The zoom instructions conflict with the spoken anchors. In `hook`, the character-rate estimate gives about 1.1 seconds from “Let us enlarge” to “Ten times” and another 4.1 seconds to “A hundred times.” A constant-rate exponential zoom needs equal time for those two decades. In `microscope`, the same cue is supposed to start at ×1 and pass ×10. Start each move on the preceding phrase and keyframe the named scales to the actual clip timings. A timed reading would settle the exact intervals.

**F13 · major · `microscope`, `condition_ask`, `theorem`, `task_answer`.** `python -I check_numbers.py` reported **211 checks, 0 failures**. Its runtime estimate is 8:52 at 710 characters per minute, with roughly seven seconds to spare. At 690 the estimate is 9:07. The gap before stop 4 is already 2:12 after the preceding pause, and the checker allows 2:30. Cut the run to ×10,000, the second pair of shrinking bars in `diagonal_answer`, the bowl derivative replay on the theorem card, and the spoken third-zoom wrap-up. Aim to remove about 250 Armenian characters and recover at least 13 seconds before stop 4. Verify both against a timed reading with the pauses included.

**F14 · minor · `theorem`.** The small \(x^2\sin(1/x)\) formula asks students to accept two unshown facts during a short theorem card. Remove the inset and the separate claim about necessity. Keep the theorem’s forward arrow and the instruction to use the definition when the theorem’s hypotheses fail.

**F15 · minor · `microscope`.** The notes say to measure \(0,354\) against the hypotenuse in the oblique lens. If that means comparing on-screen lengths, the planned M projection gives about \(0,310\) even before perspective. Use the 3D post to locate the gap and put the quantitative comparison in the equation or a flat inset with equal scales.
