# Codex review of the script, version 1 (2026-12-24)

15 findings, on version 1 of `PLAN.md` and `animations/narration/ma_euler.hy.json` (commit `cd4a0e3`). Decisions by the coordinating session;
applied in version 2. The Armenian in the report is Codex's and was not used. The report below is as written, without its citation tags.

| finding | what was done |
|---------|---------------|
| F1 i^i has no meaning yet | accepted in sense: the card defines it, "take every w with e^w = i", i^i = e^(iw); the voice asks for "the i-th power of i" and points to the definition on the screen |
| F2 even and odd powers, every real φ | accepted: "terms of even degree", "terms of odd degree" of the series, the factorials stay visible; S_n = A_n + iB_n, A_n → cos φ, B_n → sin φ are the two Taylor sums for every real φ; no directions in the voice any more |
| F3 powers of e, arrow of length one | accepted: "when powers of e are multiplied"; the arrow has length one; "two such numbers" (not zero) in `polar` |
| F4 "one is left" | accepted: the sentence and "almost right" are gone; path length and distance of the end from zero are two numbers with their names |
| F5 the wrong step, the period | accepted: line 3 is "therefore the exponents are equal", 2πi = 0 is not on the card; `multiply` gives e^(z + 2πi) = e^z for every complex z |
| F6 anchor inside a longer word | accepted: «դա սինուսի շարքն է»; `check_numbers.py` now fails when the first match of an anchor is not the meant one or starts inside a word, for the plan and for the scene |
| F7 another first stop | rejected: how far from 0 the path for 10i ends is the question of the whole video, and it is answered at once |
| F8 the final task | accepted with a change: the task stays (1 + i)¹⁰ with its result; the card has three empty places (distance, angle, result), the answer fills them in this order, 32i comes last |
| F9 stop 4 | accepted with a change: the student still finds the point; the card reminds that angles are added; the second arc starts where the first one ends |
| F10 the product of two series | accepted: a table of the products, one diagonal is (z + w)²/2!, then all diagonals; absolute convergence stands beside the grouping |
| F11 the walk for 10i | accepted: steps 4 to 9 in one sweep, step 10 on its words, step 11 as long as step 10, shorter from step 12; only the tip comes back, the path stays as a faint trace |
| F12 only the limit is on the circle | accepted: "the next points come closer to the circle, and their limit is exactly on it"; S₆ is shown outside (1,0009); ordinary dots for partial sums, the glow only for the limit |
| F13 the length | accepted: no silent sweep after `breathe` (the line breathes under the words), no wandering dot, no row of brackets; the holds went from 11 s to 7 s |
| F14 "his point" | accepted: "doubling the coordinates has a meaning too" |
| F15 the last card | accepted: words at least 22, formulas at least 28, no repeated captions |

---

**F1 · critical · `closing`**  
The card treats \(i^i=(e^{?})^i\) as an ordinary power substitution, although the video has defined only powers of \(e\). It also asks students to find a representation of \(i\) that `multiply` already displays. Replace the voice and card with one question: “For each \(w\) satisfying \(e^w=i\), consider \(e^{iw}\). Are the resulting values real, and do they all agree?” Leave the values off screen.

**F2 · critical · `split`, `euler`**  
Both narrations call the horizontal and vertical steps even and odd powers of \(\phi\), dropping the factorial denominators. The up–down description also assumes positive \(\phi\), while the next card claims the result for every real \(\phi\). Say “even-indexed terms” and “odd-indexed terms,” and keep the factorials visible. At the handoff, show \(S_n=A_n+iB_n\to\cos\phi+i\sin\phi\), with \(A_n\) and \(B_n\) identified as the two real Taylor partial sums. Keep the directional description tied to the positive-\(\phi\) example.

**F3 · critical · `multiply`, `polar`**  
«Աստիճանները բազմապատկելիս ցուցիչները գումարվում են» and its English counterpart state the rule without a common base. The same beat then uses a rule for two unit-circle points to explain the rotation of a slanted arrow whose length is unspecified. Say «Է-ի աստիճանները բազմապատկելիս ցուցիչները գումարվում են։» Use a slanted unit arrow for the callback. In `polar`, keep the nonzero condition when stating the angle rule for two factors.

**F4 · critical · `ten_answer`**  
“Of twenty-two thousand, one is left” and «Քսաներկու հազարից մնում է մեկը» suggest that \(1\) is a scalar remainder of the total path length. The counters measure different things. Cut that sentence and “you were almost right.” Keep the Armenian labels for **total length** and **distance from zero** visible together, then go directly to “Why exactly one?”

**F5 · major · `slip_ask`, `slip_answer`, `multiply`**  
The written conclusion \(2\pi i=0\) lets students pick line 3 without identifying the invalid inference. The answer then says “the third would be right” for real exponents, even though line 3 contains that specific equation. Make line 3 read “Therefore the exponents are equal,” and ask which implication fails. In the reveal, show strict increase for real inputs and equal rays modulo \(2\pi\) for imaginary inputs. The brief also calls for \(2\pi i\) as a period of the complex exponential. Once the product law is available, show \(e^{z+2\pi i}=e^ze^{2\pi i}=e^z\) for \(z\in\mathbb C\). 

**F6 · major · `split`**  
The Armenian cue `սինուսի շարքն է` first occurs inside `կոսինուսի շարքն է`. The scene helper uses the first substring match, so the sine identification can come in as soon as the vertical animation finishes, ahead of its words. Change the cue to `Դա սինուսի շարքն է`. The number checker printed **209 checks, 0 failures** because it searches from the previous cue onward. Make it flag cues whose first match differs from the intended match. [Narration cue helper](animations/scenes/narration.py:72)

**F7 · major · `ten_ask`**  
This is the weakest stop. The lengths and quarter-turns support guesses about cancellation, but the student has no six-second route to **exactly** \(1\). The reveal uses no intermediate conclusion from the student. Ask instead whether step 3 leaves the walker closer to zero, farther away, or at the same distance as after step 2. Reveal the two tips at the same height, with horizontal offsets \(1\) and \(-49\), then use the increased distance to motivate the zoom. Keep the exact limiting distance as the open question.

**F8 · major · `task_ask`, `task_answer`**  
Eight seconds is tight for finding a modulus and angle, raising the modulus to the tenth power, and reducing the angle. Opening the reveal with \(32i\) gives away all four steps at once. Keep \((1+i)^{10}\) as the problem, but make the timed prompt “Find the starting distance and angle.” Use those two answers in the next beat and reveal \(32i\) only when the ray reaches \(90^\circ\) and the radius reaches \(32\).

**F9 · major · `double_ask`, `double_answer`**  
The eight-second prompt requires both choosing multiplication and computing two fractions. The answer then calls for the second arc to grow “on top of the first,” which could depict the same angle again. Ask which operation sends \(p\) to the required point, then use the pause answer to compute both coordinates on screen. Start the second arc at the ray for \(p\) and end it at the ray for \(p^2\).

**F10 · major · `multiply`**  
The displayed finite binomial sum leaves out the bridge from multiplying two infinite series to grouping terms by total degree. The spoken pointer to Musoyan supplies no bridge. On screen, highlight one diagonal \(k+(n-k)=n\), identify its sum as \((z+w)^n/n!\), then show the outer sum as the defining series for \(e^{z+w}\). Keep the absolute-convergence condition with the grouping step.

**F11 · major · `ten_walk`, `ten_answer`**  
At the plan’s reading rate, steps 4–10 and the rescale have about **1.5 seconds** before the tenth-corner cue. Step 11 is also equal in length to step 10, although it enters on “the steps get shorter.” Draw steps 4–9 in one sweep, land step 10 on its cue, and show step 11 at the same length before shortening from step 12. In the wide shot, keep the outer path as a faint trace and let the **tip** approach the unresolved circle. The build instruction that the whole path “has shrunk into the dot” conflates the path with its tip.

**F12 · major · `one_answer`**  
“The remaining steps take us onto it” suggests eventual arrival on the circle after a finite step. In the planned example, \(S_4\) is inside, while \(S_6\) is already slightly outside, with modulus about \(1.000902\). Keep the exact \(S_4\) comparison, then say that the **limit** lies on the circle. Retain the ordinary dot for the final drawn partial sum and use the glow for the limit.

**F13 · major · `hook`, `breathe`, `task_ask`, `closing`**  
The **8:44** estimate leaves **16 seconds** for any extra holds or slower delivery. The return sweep after `breathe` alone consumes four seconds and pushes the estimated stop gap to 121 seconds. Cut that sweep, the wandering hook dot, and the parade of ten brackets. Time a spoken Armenian read-through with the required pauses and formula holds. The character count cannot settle whether those holds fit.

**F14 · minor · `polar`**  
«Բայց նրա կետն էլ է հետաքրքիր» points back to the student who doubled the coordinates. The English points to \(2p\). Name the operation directly in Armenian: «Կոորդինատները կրկնապատկելիս կետը մնում է նույն ճառագայթի վրա։» Keep \(p\) and \(2p\) on that ray as the distance \(2\) appears.

**F15 · minor · `closing`**  
The closing layout allows the four-line takeaway card to shrink to size 20 while the viewer is reading a new problem. Set the house minima explicitly at 22 for Armenian text and 28 for formulas. Cut repeated captions from the condensed card to make room for the question and its final hold.
