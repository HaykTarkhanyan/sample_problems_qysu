# Codex review of the script "up on all four sides: is it a minimum?", version 1, 2026-12-24

Told not to edit files; on version 1 of `PLAN.md` and the narration (commit `31c261f`). The coordinating session decided what to apply;
version 2 of the script holds the result. The Armenian wording in the report is Codex's and was not copied; the sentences in the narration
are our own. The report below is as written, only citation tags are dropped.

## What was done with each finding

| finding | beats | done in version 2 |
|---------|-------|-------------------|
| F1 | `square_answer` | applied on the screen: the identity is written for 2a₁₁·k(φ), and what is left when the first square is 0 is k(φ) = D·sin²φ/(2a₁₁); the play on the word «որոշիչ» stays in the voice (coordinator) |
| F2 | `closing` | applied: "on every line through the origin the origin is a local minimum point", in the voice and on the card; the turning line is gone, the closing card has no picture. The word "local" is introduced in `task_example` |
| F3 | `rule` | applied: two short lines instead of the extra half turn: m = min abs(k(φ)) > 0, and for 0 < r < δ the rest is below m; the voice says that the coefficient does not become zero in any direction and that the small rest does not change its sign |
| F4 | `general`, `rule`, `takeaway` | applied: inner point, differentiable near P₀, twice differentiable at P₀, on both cards from the first frame; "at our saddle point" |
| F5 | `square_answer`, `rule` | applied: for D < 0 the direction x and the direction where the first square is 0, with the two values of k; one MUTED line for a₁₁ = 0 |
| F6 | `predict_ask`, `find_answer` | applied: the options exclude each other (none anywhere / none nearby but one far away / as near as you like); the definition with ∃δ > 0 and "for every point P of B(P₀, δ)"; 0 < t < 1, "positive number t"; the RED dot stops short of the origin |
| F7 | `family_ask`, `bend` | applied: k(φ) = 1 + (b/2)·sin 2φ on the screen, "at the same distance the lowest points are on this line", a circle on the floor; 1 - b/2 and the 2 only in the answer |
| F8 | `slip_answer` | applied: g ≥ 0 = g(0, 0) beside the first verdict, -x⁴ < 0 for x ≠ 0 beside the second; "on that line the sign is given by the small rest"; the card says "the rule does not decide" |
| F9 | `task_example`, `task_ask`, `task_answer` | applied: (1, 0) is worked out in a beat of its own; the student decides (-1, 0) from the increments s²(s - 3) and y²; D = -12 confirms it |
| F10 | `square_ask`, `square_answer` | applied with a change (coordinator): the student still chooses a point on the line where the first square is 0, but the question is the sign; the example (3/2, -1) with -5/4 lies inside the picture |
| F11 | `find_ask` | applied with a change (coordinator): x = 1 is given, the student chooses y freely, not from two values |
| F12 | `general`, `square_answer` | applied: the horizontal distance r is drawn on the floor; the three second derivatives stand in one row and come one by one; the full k(φ) moved to `square_answer` |
| F13 | `slip_answer` | applied: a cut (0,5 s) to the surface of the second function, same axes, same line, before "minus x to the fourth" is said |
| F14 | whole video | applied: the four cuts named there, and four more; 8:54 at 710 characters a minute, all six pauses kept |

## The report

**F1 — critical · `square_answer`**  
**Evidence.** Both narrations say the sign of the second term is governed by \(D\). On screen that is true for the right-hand side of \(2a_{11}k=(a_{11}\cos\varphi+a_{12}\sin\varphi)^2+D\sin^2\varphi\). When \(a_{11}<0\), dividing to recover \(k\) reverses the sign. The narration leaves that reversal implicit just before the maximum case.  
**Fix.** Keep the identity and label the two sides. When the first square vanishes, show \(k=\frac{D}{2a_{11}}\sin^2\varphi\). Cut “and here it really does determine” in both narrations.

**F2 — critical · `closing`**  
**Evidence.** Both narrations and the card say “a minimum” on every line. The statement is true locally on each line. Read globally, it is false even on \(y=x\), where \(w(3/4,3/4)=-9/128<w(0,0)\). The script has already asked students to distinguish local and global minima, so the ambiguity matters here.  
**Fix.** Say and display “a local minimum at the origin on each line through it.” In Armenian, «Սկզբնակետով անցնող ցանկացած ուղղի վրա ֆունկցիան սկզբնակետում տեղային մինիմում ունի»։ Keep the final question and cut the rotating line. Show no example or hint that settles the two-variable question.

**F3 — critical · `rule`**  
**Evidence.** The caption “\(k\) has one sign, near \(P_0\) \(\varepsilon\) is too small to change it” skips the step that gives a single neighbourhood for all directions. A bowl making another half-turn illustrates the conclusion but supplies no uniform bound.  
**Fix.** Use that turn’s time for two short screen steps. For \(D>0\), the two terms in the completed square cannot both vanish, so continuity gives \(m=\min_\varphi |k(\varphi)|>0\). Then show \(0<r<\delta\Rightarrow|\varepsilon|<m\) for every direction. Use this to transition to the minimum and maximum rows.

**F4 — major · `general`, `rule`, `takeaway`**  
**Evidence.** The cards say only “twice differentiable at \(P_0\),” which a beginner could read as “the three second partials exist there.” Musoyan explicitly assumes differentiability in a neighbourhood and second differentiability at the stationary point. The Armenian “Բայց թամբի կետում էլ են զրո” also loses the English sentence’s reference to the saddle just shown.  
**Fix.** Put the full hypothesis on the theorem and takeaway cards. Introduce the necessary condition for an interior extremum where the first partials exist. In both narrations say “at **our** saddle point” and highlight the two zero partials.

**F5 — major · `square_answer`, `rule`**  
**Evidence.** The derivation assumes \(a_{11}\ne0\), but the rule immediately claims the full \(D<0\) case. Even under that assumption, the script shows only the example’s descending direction. It never identifies the two opposite signs in the general argument.  
**Fix.** For \(a_{11}\ne0\), highlight the \(x\)-direction and then the direction that kills the first square. Their \(k\) signs are opposite. Add one screen line for \(a_{11}=0\): \(D<0\) gives \(a_{12}\ne0\), and the quadratic terms on \((1,t)\) and \((1,-t)\) have opposite signs for small \(t>0\), since \(|a_{22}t|<2|a_{12}|\).

**F6 — major · `predict_ask`, `find_answer`**  
**Evidence.** The spoken option b says that some farther point is lower. The card says only “lower than the near points,” and its strict wording differs from the later definition with \(\ge\). The eventual definition has no explicit “every point” or disk radius, and the scaling narration says the sign never changes even though \(t=0\) gives zero.  
**Fix.** Make the options exhaustive in both languages: “no lower point anywhere,” “no lower point nearby, but a lower point exists elsewhere,” and “lower points arbitrarily close.” At the reveal, show \(\exists\delta>0:\ f(P)\ge f(P_0)\) for every \(P\in B(P_0,\delta)\). Put \(0<t<1\) beside the scaling formula and keep the red dot short of the origin.

**F7 — major · `family_ask`, `bend`**  
**Evidence.** The stop asks for a two-variable verdict using one line. The previous beat derived the coefficient only for \(b=3\). The small caption gives the angle where the sine is smallest, but omits the step that makes that angle minimize the height for every \(b>0\) at the same radius.  
**Fix.** When \(3\) becomes \(b\), show \(k_b(\varphi)=1+\frac b2\sin2\varphi\). Mark \(y=-x\) as lowest **at fixed \(r\)** for \(b>0\). Save \(1-b/2\) and the threshold \(2\) for the reveal.

**F8 — major · `slip_answer`**  
**Evidence.** “There the small rest decides” can be heard as a second test for an extremum. The positive result on \(y=-x\) alone does not prove the first function has a minimum. The plan has the right global inequality in the numbers column, but leaves its role to an unspecified “why it is one” cue.  
**Fix.** Show \(g=(x+y)^2+x^4\ge0\) next to the first verdict and \(h(x,-x)=-x^4<0\) for \(x\ne0\) next to the second. End the explanation with “Along that line, the remainder gives the sign.” Keep the card’s \(D=0\) verdict as “the test gives no decision.”

**F9 — major · `task_ask`, `task_answer`**  
**Evidence.** The final pause supplies the stationary points, second partials and determinant formula. Students substitute twice and pick labels. The reasoning about the two incompatible sections happens after the answer, so the task misses the README’s requirement to use the main idea. Eight seconds also leaves little room for two substitutions and two classifications.  
**Fix.** Work \((1,0)\) as the example. Give the eight-second stop to \((-1,0)\). Show the two local increments \(s^2(s-3)\) along \(x\) and \(y^2\) along \(y\). Ask students to choose the classification from the two signs. Use those signs in the reveal, then connect them to \(D=-12\).

**F10 — major · `square_ask`, `square_answer`**  
**Evidence.** The exact value at the chosen point is decorative. The next step uses the direction that cancels the first square and the sign that remains. The model point \((3,-2)\) is outside the picture, and “at another point the number is different” fails at the opposite point on the same line.  
**Fix.** Ask for the line that makes the first square vanish and the sign on that line away from the origin. Reveal \(x=-\tfrac32y\) and \(-\tfrac54y^2<0\) for \(y\ne0\), highlight that section, and carry the same cancellation into the general identity. Cut the numerical example and the sentence about a different point.

**F11 — major · `find_ask`**  
**Evidence.** The eight-second pause asks a novice to invent two coordinates and evaluate three terms. The hint identifies which term could be negative, but a first reasonable attempt with opposite signs can still fail, as the plan’s \((1,-3)\) example shows.  
**Fix.** Give \(x=1\) and ask students to choose \(y=1\) or \(y=-1\), then compute \(f(1,y)\). Keep the choice unmarked until the reveal and use the negative value in the scaling argument.

**F12 — major · `general`**  
**Evidence.** At the nominal pace, the full trigonometric expression for \(k\) appears about two seconds before the three derivative labels start. Those labels have about 3.2 seconds of voice and a half-second hold, with the increment and remainder already on screen. This is also where “distance” can be mistaken for distance to a point on the 3D surface.  
**Fix.** Mark the horizontal displacement \(r=\sqrt{(\Delta x)^2+(\Delta y)^2}\) on the floor when the voice says “increment.” Introduce the three derivative labels in one row. Move the full expression for \(k\) to the start of `square_answer`, where the next operation uses it.

**F13 — major · `slip_answer`**  
**Evidence.** The cue “minus \(x^4\)” starts a morph from the positive example through the flat trough. For the first part of that morph, the section can still bend up while the voice and formula say it bends down.  
**Fix.** Cut to the negative section at “minus \(x^4\).” Keep the same axes and line in both views and use a brief emphasis on the changed term. This makes the sign change readable at the word that names it.

**F14 — major · `find_answer`, `bend`, `task_answer`, `takeaway`**  
**Evidence.** `python -I` reports 195 checks and zero failures, but its timing model gives 8:58.6 at 710 characters per minute and 9:05.5 at the owner’s approximate rate of 700. The two cuts already listed in the plan save only about five seconds. Actual clip duration remains unverified.  
**Fix.** Cut the spoken halving example while retaining the scaled-point motion, the spoken \(b=1\) explanation while retaining the term highlight, the spoken far-left comparison while retaining \(u(-3,0)<u(1,0)\), and the second reading of the determinant rows on the takeaway. Those cuts free roughly 23 seconds at the nominal rate. Spend some of that time on the proof and keep all six pauses at their scripted lengths.
