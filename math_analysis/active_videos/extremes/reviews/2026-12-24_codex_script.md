# Codex review of the script, version 1 (2026-12-24)

15 findings. Decisions by the coordinating session; applied in version 2 of `PLAN.md` and `animations/narration/ma_extremes.hy.json`.
The Armenian sentences in the report are Codex's and were not used.

| finding | what was done |
|---------|---------------|
| F1 the closing question answers itself in part, and its curves are not specified | accepted with a change: simple closed curves in the plane, length 1 m; one question, "what is still missing in this argument?"; the conclusion "the circle" stays inside the argument, and the voice says that the argument claims it; the question about our theorem is gone |
| F2 the chips read as a test for any domain | accepted: the theorem is about a segment [a; b], "for every x in [a; b]" beside the inequality on both cards; chips two and three say what makes an interval a segment, a brace joins them |
| F3 each step needs its premise when it is used | accepted: a chip lights up at the step that uses it, and the voice names the premise first |
| F4 why the same values go to M | accepted: 0 ≤ M - f(x_{n_k}) < 1/n_k → 0 stands before the second limit, with the same n_k |
| F5 the chosen values; the lower side | accepted: "the chosen values" in `bounded`; then -f, on the screen (-f)(d) = max(-f) ⇒ f(d) = min f |
| F6 real boxes and the extension; the derivative at 6 | accepted: 0 < s < 6 for boxes, the ends are added with the volume 0, the stop asks for the inner candidate and its volume; the sentence about 6 and the product 200 are gone |
| F7 the rule of the points on the card before the pause | accepted: x_n = f(x_n) = n/(n + 1) stands there, and the student has to find c first |
| F8 stop 3 is decorative | accepted with a change: still a task of making something; the graph of x is there without its last point, the student puts the point so that no largest value exists. Every value below 1 works, 1 and 2 are shown to fail, the video goes on with 0. No vertical connector |
| F9 no point of the sequence may arrive | accepted: the chosen points stay where they are and light up in turn, a separate dot lights up at (c, M); the picture is marked "example" |
| F10 more hops than the voice has time for | accepted: one slow pair and two quick ones, last value 0,9875, no hop in the hold |
| F11 the task needs a hint, and the way back to the open interval | accepted: "try to add the ends" on the card; in the answer the ends are taken away again and 5 stays |
| F12 arctan: the values must go to the bound; one plot space | accepted: arctan x < π/2, arctan n → π/2, n → +∞; the three examples follow each other in the same place |
| F13 the RED ring beside "a condition is broken" | accepted: two small pictures on open intervals, the fence with the glow and x with the ring |
| F14 the length | accepted: the aside about an empty last point, 200, the derivative at 6, 1/x in the voice and "this is no accident" are cut. The joke at the end of the takeaway stays, it is the point of the video |
| F15 two names of one number; a reason; start with any x | in part: both names stay on purpose; the card asks "why?"; `climb` starts with any x and (x + 1)/2 |

---

**F1 · critical · `closing`**  
The voice asks which curve encloses the largest area, then says «Ուրեմն պատասխանը շրջանագիծն է» as a circle appears. The remaining question about whether Weierstrass applies is cued by the theorem card beside it. Also, “closed curves” admits self-intersections, and the dent flip illustrates only one case of the improvement claim. Specify simple closed plane curves of length 1 m. Give the improvement claim as a premise, keep the dent flip as its illustration, and remove the spoken verdict and circle reveal. End with one question, «Ի՞նչ է դեռ պետք ապացուցել, որպեսզի այս դատողությունից հետևի եզրակացությունը»։ [Closing beat](math_analysis/active_videos/extremes/PLAN.md:92)

**F2 · critical · `theorem`, `takeaway`**  
The three chips read as a test for any domain. A bounded domain can contain both endpoints and still omit a limit point. For example, on \(D=[0,\tfrac12)\cup\{1\}\), the function given by \(f(x)=x\) below \(\tfrac12\) and \(f(1)=0\) is continuous and has no maximum. Show \(f:[a,b]\to\mathbb R\), \(a\le b\), and use «տիրույթը փակ է» on the chip, with the included endpoints as the illustration for an interval. Put «ցանկացած \(x\in[a,b]\)» beside the inequality on the first theorem card as well as the takeaway.

**F3 · critical · `gather`, `land`**  
Both voices present step 3 as “the points go to \(c\), so the values go to \(f(c)\).” The jump example later disproves that implication as spoken. The empty slots also leave the first two steps without their premises at the point of use. Light the relevant premise with each inference: \(x_n\in[a,b]\) gives boundedness for Bolzano–Weierstrass, closedness keeps \(c\) in the interval, and continuity at \(c\) gives the limit of the values. Have stop 4 test that last limit numerically. [Proof beats](math_analysis/active_videos/extremes/PLAN.md:82)

**F4 · major · `upper`, `land`**  
“Those same values also go to \(M\)” skips the inference from the strip in `upper` to the selected subsequence. The squeeze is in the build notes, while the viewer gets only the asserted limit. At “also go to \(M\),” briefly replace the two separate bounds with \(0\le M-f(x_{n_k})<1/n_k\to0\). Keep the same \(n_k\) visible in both limit lines so the uniqueness argument has a clear subject.

**F5 · major · `bounded`, `land`**  
«Նույն երեք քայլով արժեքները պետք է ձգտեին…» and the English equivalent make it sound as though all the original values would converge to \(f(c)\). Only the selected subsequence is used for the contradiction. The proof then stops at boundedness above, and the minimum gets a two-second «նույնը \(-f\)-ի դեպքում» aside before boundedness has been proved. Say “the selected values” in `bounded`. Once the contradiction establishes the upper bound, apply that result to \(-f\) to finish Theorem 2.3. Then show \((-f)(d)=\max(-f)\Rightarrow f(d)=\min f\) to finish Theorem 2.4.

**F6 · major · `box_ask`, `box_answer`**  
The voice calls \([0,6]\) the range of actual cuts, although neither endpoint yields a box. It then gives \(V'(6)=0\) special emphasis, even though \(6\) enters the candidate list as an endpoint. Show \(0<s<6\) for real boxes and mark \(V(0)=V(6)=0\) as the extension. At the stop, use a row with \(0,\ \square,\ 6\) and ask for the interior candidate and its volume. Reveal that \(2\) wins the comparison and belongs to the real-box domain. Cut the tangent at \(6\) and its narration.

**F7 · major · `step_ask`**  
The paused frame shows \(1/2,2/3,3/4\) but withholds \(x_n=n/(n+1)\) until the answer. Three points suggest a pattern without determining the limit. Put the rule on screen before the pause and ask whether \(\lim f(x_n)\) equals \(f(1)\). Reveal the comparison \(1\ne0\) and use it to identify step 3. The wrong choice then tests a specific mistake, substituting the endpoint into a discontinuous function. [Stop 4](math_analysis/active_videos/extremes/PLAN.md:84)

**F8 · major · `break_ask`, `break_answer`**  
Stop 3 is the most decorative as written. The domain already determines which chip must fail, while the eight-second free sketch can produce several valid graphs and the later proof uses only the script’s jump. Give \(f(x)=x\) for \(0\le x<1\) and ask students to choose \(f(1)\) from \(0,1,2\) so there is no maximum. Carry their choice of \(0\) into stop 4. On reveal, show \(f([0,1])=[0,1)\) and the isolated dot at \((1,0)\). The dashed vertical connector risks looking like extra values at \(x=1\).

**F9 · major · `gather`, `land`**  
The selected terms first “run towards” \(c\), then the climbing point moves into \((c,M)\). The prescribed odd terms have \(x_{n_k}<c\) throughout, so this reads as a last term reaching the limit. Keep the plotted terms fixed and highlight successive members. At \(f(c)=M\), light a separate stationary dot at \((c,M)\). Label the two hills as the example so their visibly attained tops do not stand in for the general proof.

**F10 · major · `climb`**  
The seven repeat pairs require 7.7 seconds, but the Armenian cue from «Ավելի մոտ» to «երբեք չի հասնում» allows about 3.0 seconds at the script’s rate. The checker budgets from the earlier “Let us climb there,” which masks the conflict. Keep the first slow pair and two quick repeats, ending at \(0,9875\). Cut the remaining readouts and the extra hop during the final hold. Use that hold for the upper-bound line and the decimal explanation. [Motion instructions](math_analysis/active_videos/extremes/PLAN.md:156)

**F11 · major · `task_ask`, `task_answer`**  
In eight seconds a student can plausibly read the derivative and compute \(25\), but that calculation alone leaves the friend’s claim about existence unresolved. The pause asks for both without cueing the extension used in the solution. Add a small hint at the pause, «Փորձեք ավելացնել ծայրերը»։ Keep the endpoint values and \(25\) hidden. In the answer, show that \(x=5\) lies in the original interval as the two added endpoints disappear. That is the step that transfers the maximum back to the fence problem.

**F12 · major · `step_answer`**  
The arctangent panel shows \(\arctan n<\pi/2\) and points running right. That inequality alone leaves open whether those points were approaching the supremum, which is what makes them relevant to step 1. Show \(\arctan x<\pi/2\) for all real \(x\), and \(\arctan n\to\pi/2\) alongside \(n\to+\infty\). Reuse the same plot space instead of shrinking the jump, open interval, and arctangent into three simultaneous panels.

**F13 · major · `takeaway`**  
The red ring beside “a condition is broken” visually asserts a missing maximum. That contradicts the fence result, where a condition fails and the maximum stays. Replace the ring with the failed hypothesis chip. If a graph stays beside the line, use the two existing open-domain examples, one with the glow and one with the missing endpoint.

**F14 · major · overall timing**  
`python -I math_analysis/active_videos/extremes/check_numbers.py` printed **239 checks, 0 failures**. Its 8:55 estimate leaves 4.9 seconds of margin, and the same script runs about 9:02 at 700 characters per minute. Cut the spoken missing-dot aside in `break_answer`, the \(200\) aside and derivative-at-\(6\) sentence in `box_answer`, and the repeated natural-number joke in `takeaway`. That recovers about 23 seconds at the assumed rate. A timed Armenian read-through would settle the runtime and cue spacing. [Length estimate](math_analysis/active_videos/extremes/PLAN.md:206)

**F15 · minor · `open_ask`, `climb`**  
The first two options name the same number. The infinite-nines option catches a real misconception, but a bare choice can reward guessing “none” after the joke. Keep the intended options and make the paused card ask for a witness, «Եթե կարծում եք, որ մեծագույն արժեք չկա, ձեր ընտրած \(x\)-ից մեծ մի արժեք գրեք»։ In `climb`, start from a generic student choice \(x\), show \(x<(x+1)/2<1\), then use \(0,9\) for the animation.