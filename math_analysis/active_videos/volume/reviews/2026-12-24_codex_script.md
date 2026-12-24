# Codex review of the script (24 December 2026)

Reviewed: script version 1 (commit 8313a9a), 14 findings. Below what was done with each in version 2; the report itself follows. Decisions by the
coordinator of the series.

| finding | what was done |
|---------|---------------|
| F1 | done, short: the lower and the upper volume and the integral stand between the same two sums; in general S - s <= (b - a) max(M_i - m_i), which goes to 0; one sentence in the voice. Card: "the areas of the sections are equal" |
| F2 | done: x is the signed height above the plane of both axes, the cylinders reach at least one unit to both sides; first the product P_ball(x) = (pi/4) P_body(x) for every x, then the volumes |
| F3 | done in another way: the numbers stay, but they run live with the plane (two places with the sign for "about", exact at rest). An old number never stands beside a new figure |
| F4 | done: no tilted water. The upright cup runs out through its tip, both levels are computed from the same volume; no depth label, nothing is dipped |
| F5 | done: the voice says which line is wrong and why, then the cut at height 1/2 gives a disc of pi/4 and a ring of 3 pi/4. One short sentence keeps the guess of one and a half, without a "because" |
| F6 | done: disc and ring by name; the areas, not only the squared radius, in both lines |
| F7 | done: both full cylinders and the sheet stay during the pause, nothing gets pale, no edges |
| F8 | done: radius rho and side 2 rho on the figure, one hint on the card (which part of the square is the disc), no integral, no rounded decimals, the clause about "made of cylinders" is gone |
| F9 | done: the question asks for the numbers in both columns; the answer shows S - s = h (P(0) - P(1)) = pi/n with h = 1/n |
| F10 | rejected in its main point: the two cups are poured early on purpose, "why exactly two" is the question of the whole video. Taken from it: the student notices what is being compared, and the answer uses it |
| F11 | done: similar triangles r/x = 1/1; the middle step of the integral; the condition on f before the figure turns |
| F12 | done: the outer cylinders stand before the inequality comes; texts shortened; the check measures moves up to the next cue |
| F13 | done: one closing question (what volume is left, and is the 6 cm enough to find it), no label for the radius |
| F14 | done: the check says "listed strings", searches both narrations and the plan; what only a picture gives away is judged on the frames |

---

**F1 · critical · `integral`, `takeaway`**  
The proof establishes a vanishing gap for the unit hemisphere, then jumps to a theorem on \([a,b]\). It also brackets \(V\) as though the body already has a volume. Musoyan brackets the lower and upper volumes separately and assumes the sections have area before introducing \(P\). **Fix.** Show the nested projections on one common plane before building the cylinders. On screen, bracket \(V_*\), \(V^*\), and \(I=\int_a^b P(x)\,dx\) by the same \(s,S\). Then show \(S-s\le(b-a)\max_i(M_i-m_i)\to0\) as the largest layer thickness tends to zero, by uniform continuity. Reveal the volume formula after that step. On the takeaway card, replace «Հավասար հատույթներ» with «Հատույթների մակերեսները հավասար են» and keep the common interval visible.

**F2 · critical · `task_ask`, `square_ask`, `task_answer`**  
Both narrations call \(x\) a distance, while the screen allows negative \(x\). The build note also says finite cylinders merely need to be longer than 2. A cylinder can meet that condition and still have an end cap that clips the common part. At \(x=\pm1\), both sections are points, so the stated area *ratio* is undefined. **Fix.** Label \(x\) as signed height from the plane containing both axes, with zero at that plane. Draw each cylinder extending at least one unit on either side of the axes’ intersection along its own axis. State the identity \(P_{\rm ball}(x)=(\pi/4)P_{\rm body}(x)\) on the whole interval, then apply the integral to both sides before showing the volume relation.

**F3 · critical · `rise`**  
The moving figures and their adjacent numbers describe different cuts between ticks. For example, at \(x=0.65\) on the way up, the figures have area \(0.5775\pi\) while both labels still show \(0.64\pi\). The voice explicitly asks viewers to watch those numbers. **Fix.** Keep the sweep continuous and display exact numbers only when the plane reaches their marked heights. At the final general cut, derive both areas on screen as \(\pi(1-x^2)\), reusing the two calculations from `compare_answer`.

**F4 · critical · `hook`, `guess_answer`, `cone_answer`**  
The build specifies that water in the tilted cone stays a level disc. A horizontal surface cuts the tilted cone obliquely and generally has a noncircular boundary. The upright formula \(\pi h^3/3\) also cannot drive the remaining volume during the tilt. **Fix.** Use upright before-and-after fill states. At the proof payoff, show the cylinder’s three equal volume increments and the two that remain. Drop the tilted water surface, the dip-and-lift, and the \(0.65\) depth label, which no later step uses.

**F5 · major · `slip_ask`, `slip_answer`**  
The script asks viewers to find the bad inference, then makes another unsupported inference from three times the centre’s path length to three times the swept volume. The square calculation exists only in the build notes. The Armenian final sentence also makes distance from the axis sound like the reason the side-view area ratio came out near \(1.5\). **Fix.** Ask which line fails and what changes when the two halves rotate. At \(x=1/2\), rotate the triangles’ two equal horizontal segments. Show the resulting disc and annulus with areas \(\pi/4\) and \(3\pi/4\). Cut the travelling squares and the final causal sentence.

**F6 · major · `compare_ask`, `compare_answer`**  
The Armenian «Ձախում» and «Աջում» direct attention left and right, but both true-shape figures are stacked in the right column. The Pythagorean subtraction also gives \(r^2\), while the answer being compared is an area. **Fix.** Refer to the disc and the ring by name in both languages. During the stop, leave the triangle’s two known lengths and the ring’s two radii visible. At the reveal, put \(P_{\rm disc}=\pi r^2=\pi(1-0{,}6^2)\) next to the disc and \(P_{\rm ring}=\pi-\pi(0{,}6)^2\) next to the ring. Highlight the common expression.

**F7 · major · `task_ask`**  
The stop calls for the student to infer the section, but the plan fades everything outside the common body before bringing in a translucent plane. Depending on the transparency and outlines, that mask can expose the intersection the plan is trying to withhold. A settled frame at the start of the pause would settle this. **Fix.** Keep both full cylinder outlines and the sheet during the pause. Show the two cut strips and highlight their common square at the start of `square_ask`.

**F8 · major · `square_ask`, `task_answer`**  
The eight-second stop asks for the full volume before the ratio method has been demonstrated. A student has to invent that method and do the division, or derive the area and integrate it across the full interval. **Fix.** At the stop, label the disc radius \(\rho\) and the square side \(2\rho\). Ask for the factor that multiplies the square’s area to give the disc’s area. Use the student’s \(\pi/4\) immediately with the displayed ball volume to find the solid’s volume. Cut the competing integral, the rounded decimals, and the Armenian clause «մարմինը կազմված է գլաններից», which describes the intersection as though it were assembled from cylinders.

**F9 · major · `gap_ask`, `shift`**  
The seven-second stop depends on spotting cancellation across rows of a new table. The spoken hint gives no direction for finding the pairs. The reveal then jumps from four layers to \(\pi/n\) without displaying what survives for general \(n\). **Fix.** Keep the table static during the pause and ask which base areas occur in both columns, then what volume remains after pairing. On the reveal, move and cancel the pairs and replace the two small full sums with \(S-s=h[P(0)-P(1)]=\pi/n\), showing \(h=1/n\).

**F10 · major · `guess_ask`, `guess_answer`**  
This is the decorative stop. Students are told to judge by eye, then a programmed pour reports the correct guess. Their decision has no mathematical use in the next minute, and the opening spends time revealing the result that `cone_answer` will establish. **Fix.** Keep the three choices, freeze the silhouettes, and ask students to pick a count and identify the feature they compared. In the next beat, use the side outlines to identify the feature behind the \(1.5\) guess, then ask what a horizontal cut would let them compare. Save the checked answer and fill states for `cone_answer`.

**F11 · major · `ring`, `cone_answer`, `revolve`**  
The small triangle in `ring` is drawn with both legs labelled \(x\) before the script establishes why they are equal. The cone calculation later skips directly to \(\pi/3\). In `revolve`, the voice already calls \(f(x)\) a radius before the nonnegativity condition appears. **Fix.** In `ring`, show the full unit triangle and its similar triangle at height \(x\), with \(r/x=1/1\) for \(x>0\). In `cone_answer`, include \([\pi x^3/3]_0^1\) as the calculation step and mark \(\pi x\) as one possible mistake. In `revolve`, show \(0\le y\le f(x)\), \(a\le x\le b\), and the continuity condition alongside the graph before it turns.

**F12 · major · `slices`, `integral`, `closing`**  
At the script’s estimated Armenian pace, about **0.68 s** separates the outer-cylinder cue in `slices` from the inequality cue, yet the plan puts the outer extrusion and a **1.5 s** all-layer reveal in that interval. The total estimate is **8:54.5** at 710 characters per minute and **9:01.2** at the owner brief’s approximate 700. Actual clip lengths are unverified. **Fix.** Let the outer cylinder settle before showing the inequality and cut the separate all-layer flourish. Shorten the opening commentary in `cut`, the side-view explanation in `guess_answer`, and the duplicate ending in `slip_answer`. Keep `revolve` and spend the recovered time on the proof and full pauses.

**F13 · minor · `closing`**  
The last frame has two separately timed questions and two unknown labels, although the owner asked for one closing question. **Fix.** Keep the 6 cm arrow along the bore wall and use one spoken and written prompt: “What can you determine about the remaining volume from the information shown?” Remove the separate \(R=?\) label.

**F14 · minor · `compare_ask`, `slip_ask`, `task_ask`, `closing`**  
`python -I` printed **238 checks, 0 failures**. The checker’s claim that “nothing of the answer [is] said or written” exceeds what it tests. It searches selected substrings in the plan table and never searches the full Armenian narration for spoilers. Its motion checks also omit the short `slices` interval in F12. **Fix.** Report the spoiler result as “no listed strings found,” search both narrations, and check timed moves against the immediately following cue. Use the settled pause frame to judge visual giveaways.
