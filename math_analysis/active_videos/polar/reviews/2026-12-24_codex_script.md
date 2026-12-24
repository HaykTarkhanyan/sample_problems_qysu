# Codex review of the script (24 December 2026)

Reviewed: script version 1 (commit d4343c8), 14 findings. Below what was done with each in version 2; the report itself follows. Decisions by the
coordinator of the series.

| finding | what was done |
|---------|---------------|
| F1 | done: 9/64 is a part of the disc on one side and the area of the column on the other; both readouts carry their label from `match` to the end of `third`, and the equality sign stands between the labelled numbers |
| F2 | done: the area P and the integral I stand between the same two sums, one line under the other; the gap goes to 0 with the largest angle, then P = I. The second plot of `formula` is gone |
| F3 | done: the question is for which angles a real r >= 0 exists; one turn from -pi/4 to 7 pi/4 on the card and on the ticks; r = 0 at the ends belongs to it; no point in the empty parts |
| F4 | done: a new beat `region` with one turning segment and the set 0 <= rho <= r(theta); the one-turn condition stands there, before the formula; "the parts have no common area"; the takeaway says segment, not ray |
| F5 | done: the same sector enlarged twice, 2 times 2; no pieces, no arcs |
| F6 | done: the covered area stays filled from the centre to the spiral, the outer fan is an outline; "between" is shown on the scale |
| F7 | rejected: the first stop stays a prediction at the beginning, as in every video of the series, and its three options fall one by one |
| F8 | done: before the pause seven arcs join the outer edge of each piece to the inner edge of the next, one of them with its radius 5/8. The angle of the first part is not written, it would be the answer |
| F9 | done with a change: the student still chooses the radius, "r > 0" stands on the card, radius 1 is the example in the answer; "a disc whose radius is two" in the voice |
| F10 | done: the two equal petals and the bounded integral of the right one stand on the card, the question is the whole area; the answer doubles the student's number |
| F11 | done with a change: the last five pieces turn together. In `match` the student's pair comes first, alone and labelled; the ray still turns over eight parts, but in 4.4 s and over before the next cue, because this turn is the high point. The check now measures every move up to its next cue |
| F12 | done: "compare the areas of these two flowers"; nothing points at the number of petals. A ray draws the two outlines, once |
| F13 | done: the cosine from -pi/4 to 7 pi/4, the negative humps cancel the positive ones in the integral over the whole turn, "although there is no figure there" |
| F14 | done: one turn in the hook, no columns in `share_ask`, no 1/16 in `fold`; 8:43 at 710 characters a minute, 8:56 at 690 |

---

**F1 · critical · `match`, `third`**  
Both narrations call \(9/64\) the sector’s area and equate it with the column’s area. The sector’s area is \(9\pi/64\). Its **fraction of the unit disc** is \(9/64\). Label the two readouts «շրջանի մաս» and «սյան մակերես» before showing equality. Carry those labels through the eight-part comparison and the squeeze for \(P/\pi\).

**F2 · critical · `formula`**  
“The sums … are the lower and upper sums … so the area is its integral” skips the step that establishes the formula. Musoyan brackets the geometric area and the integral with the same two sums. At the existing inequality cue, keep the fan on screen and put \(P\) and \(I=\int_\alpha^\beta \tfrac12r(\theta)^2\,d\theta\) between the same bounds. Show the gap tending to zero as the largest angular step tends to zero, then reveal \(P=I\). Replace the second full plot with this short sequence.

**F3 · critical · `task_ask`, `draw`, `area_answer`**  
The task asks which rays contain points of the curve, but every ray contains the origin. The actual decision is which \(\theta\) admit a real \(r\ge0\) satisfying the equation. Ask that in the voice and on the card. Specify \([-\pi/4,7\pi/4]\) before the pause and label the ticks accordingly. The current ticks suggest a turn starting at \(0\), for which a correct answer splits the right petal across the seam. Keep \(r=0\) at the valid endpoints and remove the moving point in the gaps.

**F4 · critical · `formula`, `takeaway`**  
The formula is introduced as the area of a “general curve” without defining the region. The claim that one full turn prevents any point from being covered twice is also too strong. The origin is shared, and the first and last rays coincide at exactly \(2\pi\). Trace one finite segment from the origin to the curve and label the fill \(0\le\rho\le r(\theta)\), \(\alpha\le\theta\le\beta\). Put the one-turn condition beside the bounds before revealing the formula. Describe the condition as preventing overlap **of positive area**. Use “segment” for the object whose length changes in the takeaway.

**F5 · critical · `why_square`**  
“Far points travel longer arcs” explains the doubling of arc length, but leaves the second factor of two unexplained. The three annular pieces are then asserted to equal the small sector in area. Cut those subdivisions and arc labels. Overlay the two sectors at fixed angle, show that one is a dilation of the other, and cue \(2^2=4\). Keep the sector-fraction calculation that supplies the factor \(1/2\).

**F6 · major · `fan`**  
“Light up the area between the fans” can make the entire gap between the blue and orange boundaries look like the swept region. That gap includes points outside the spiral. Keep the actual swept region filled from the origin to the spiral, with the two fans outlined over it. Highlight \(P/\pi\) between \(s\) and \(S\) on the scale. Save the gap fill for `red_ask`.

**F7 · major · `guess_ask`, `fan`**  
The first stop is decorative as written. A student records a guess, and the first check of any option comes about 77 seconds after the pause at the script’s estimated rate. The next task proceeds the same way for every choice. Keep the three options as the hook, then move the five-second stop to just after \(S=30/64\) appears in `fan`. Ask which option the outer fan already rules out. Reveal \(1/2=32/64\) and cross it out after the pause.

**F8 · major · `red_ask`, `fold`**  
Seven seconds asks a first-time viewer to rotate eight pieces mentally, discover that their radial edges fit, and turn the result into a fraction. The arrow shows where to move them but gives no cue for why they fit. Before the pause, mark the matching radius on the outer edge of one piece and the inner edge of its neighbor, and label the target wedge’s angle share. Leave the pieces in place. After the pause, use the student’s result to build \(S-s=1/n\) from the same geometry.

**F9 · major · `slip_ask`, `slip_answer`**  
The prompt allows “another radius,” while the answer’s uniqueness claim assumes \(r>0\). A student who tries \(r=0\) gets agreement again. Ask everyone to test \(r=1\) and fill the two cells, then use that discrepancy to introduce \(2\pi r\) and \(\pi r^2\). In Armenian, «երկու շառավղով շրջանի վրա» can be heard as a disc with two radii. Say «մի շրջանի վրա, որի շառավիղը հավասար է երկուսի» when naming the original test.

**F10 · major · `area_ask`, `area_answer`**  
The eight-second pause asks for the whole area, but the card leaves the student to set the limits, substitute the antiderivative, and infer why the two petals have equal area. The reveal jumps from the right-petal integral to \(1/2+1/2\). Before the pause, mark the half-turn symmetry with \(r(\theta+\pi)=r(\theta)\), show the bounded right-petal integral, and ask for the total. At the reveal, carry the student’s one-petal number into the doubling step.

**F11 · major · `fold`, `match`, `check_numbers.py`**  
The requested `python -I` run printed **226 checks, 0 failures**, but its motion checks combine windows that have separate cues. At the script’s rate, `fold` leaves 2.70 seconds for the last five rotations scheduled to take 3.0. In `match`, the equality cue lands 5.32 seconds into a 7.2-second sweep. Rotate the last five pieces together. Show one fully labeled sector–column pair, then reveal the rest together at the equality cue. Check each move against its next dependent cue. The voiced clip will settle the exact timings.

**F12 · major · `closing`**  
“Which one covers the larger part?” presupposes a unique winner and can steer students away from a valid conclusion. Use «Համեմատեք երկու ծաղիկների մակերեսները» in the voice and on the card. Two static outlines at the same scale suffice. Cut the successive petal pulses, which direct attention to the petal count without helping the comparison.

**F13 · minor · `area_answer`**  
On the specified \(0\) to \(2\pi\) plot, the positive humps are split across the ends. Showing two complete positive humps there would misdraw \(\cos 2\theta\). Use the same window as the task in F3. Shade the negative contributions on the cosine graph and say that they cancel the positive contributions **in the full-turn integral**. “Those parts are subtracted” can sound as though the empty wedges have geometric area to subtract.

**F14 · minor · `hook`, `share_ask`, `fold`, `length`**  
At 680 characters per minute the estimate is about 8:59.4, leaving roughly half a second of margin. Cut the empty radar revolution and start with the single turn that draws the spiral. Cut the muted columns crossing the ray in `share_ask` and the \(1/16\) detour in `fold`. Keep the actual task pauses and the visual holds needed to read the proof.
