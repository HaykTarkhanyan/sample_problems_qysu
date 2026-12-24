# Codex review of the script, version 1 (2026-12-24)

14 findings, on version 1 of `PLAN.md` and `animations/narration/ma_taylor.hy.json` (commit `3c63867`). Decisions by the coordinating
session; applied in version 2. The Armenian in the report is Codex's and was not used. The report below is as written, without its
citation tags.

| finding | what was done |
|---------|---------------|
| F1 Lagrange's condition, the wandering c, M | accepted, on screen: the condition stands before the equality, 'there is a c' in the open segment, c is one dot that does not move, M bounds the derivative for all t on the segment; the voice says "on this segment" |
| F2 why the fifth power; n is odd | accepted: P₃ = P₄, so r₃ = r₄, then Lagrange with n = 4; the voice says that the polynomial is also the one of degree four; 'n is odd' beside the bound from the first frame; P₇ = P₈ and "does not guarantee it" in the answer |
| F3 derivatives agree only up to order n | accepted: P_n⁽ᵏ⁾(0) = f⁽ᵏ⁾(0) for 0 ≤ k ≤ n, also on the card; what is left at 0 after k derivatives in three lines; a₃ = 0 for the cosine before the general polynomial |
| F4 the step to x₀ | accepted: the voice names both changes (derivatives at π, x - π); on screen the general formula, then P₁ = P₂ = -(x - π), then the bound; "guaranteed only from degree eleven on" |
| F5 "every new term makes it worse" | accepted: "in the end do not approach"; P_n - P_(n-1) is the last term and would have to go to 0; takeaway: x fixed, P_n(x) → f(x) ⇔ r_n(x) → 0; a build note with the numbers at 1,01 |
| F6 stop 1 is a guess | accepted with a change: it stays a prediction, but asks about 0; only the cosine is drawn, the parabolas are formulas until the ring has run out; the second derivative explains it afterwards |
| F7 two results in one pause | accepted: the pause asks for the degree only, derivatives and sizes of the terms stand on the card, 0,98 comes in the answer; degrees 0 and 1 are ruled out; the crossed-out bound and "Adding it" are gone |
| F8 Peano's numbers and the "highest power" | accepted for ≈ and for "x to the power n" (n fixed); the simplest picture: only the right parabola has a running ratio, the two others show their limits. The formula with a general coefficient a was not taken |
| F9 stop 4 too long, the curtain | accepted: compare the fourth term with the third, not computed; the answer uses 3/2 · 3/4 = 9/8 against the claim; no graph before the answer |
| F10 "the function itself is not" | accepted: "away from zero the function is not zero"; P_n(1) = 0 against f(1) = 1/e; the derivatives in one line, no zoom. The induction step was not taken |
| F11 stop 2 too long, 0,0082 against 0,0081 | accepted with a change: the table and x + ? · x³ stand on the card, the student finds the coefficient and the value at 1; the exact label 5/6; 5/6 opens `lagrange`. The gap carries a question mark until the bound is there, 0,0081 comes with it in `lagrange_sin` |
| F12 the flag | accepted: introduced with P₁, first x > 0 where the error reaches 0,1, a strip from 0 to the flag only; holds for degrees 1, 3, 7, 13, the others pass |
| F13 the closing question | accepted: numerator and denominator named, "for which x", the question mark stands still |
| F14 the length | accepted: all four cuts; 8:52 with all holds, 9:00 is reached at 699 characters a minute |

---

**F1 · critical · `lagrange`, `takeaway`**  
The Lagrange equality appears before its hypothesis, and the wandering \(c\) makes the equality look valid at every point it passes. The takeaway also calls \(M\) the *largest* derivative magnitude, which need not exist under the stated hypotheses. **Fix:** Before the equality, show that \(f\) has finite derivatives through order \(n+1\) on a neighborhood containing the segment from the center to \(x\), as in Musoyan, PDF pp. 121–122. Mark the open segment and write \(\exists c\) in it. Define \(M\) by \(|f^{(n+1)}(t)|\le M\) throughout the segment.

**F2 · critical · `lagrange_sin`, `degree_ask`, `degree_answer`**  
The script jumps from the vanishing \(x^4\) coefficient to the fifth-order bound. The degree card then introduces \(1/(n+2)!\) without scheduling the odd-\(n\) restriction alongside it. A student can plug in \(n=8\), get \(1/10!<10^{-6}\), and follow the displayed rule to the wrong answer. **Fix:** Show \(P_3=P_4\Rightarrow r_3=r_4\), then apply Lagrange with order \(4\). Put «\(n\)-ը կենտ է» beside the bound from its first frame. In the reveal, show \(P_7=P_8\) and say that \(1/9!\) fails to *certify* the tolerance.

**F3 · critical · `factorial`, `takeaway`**  
“All derivatives at \(x_0\) agree” is false for a finite Taylor polynomial. The small caption “all other terms are 0” also hides the step that explains the coefficient rule. **Fix:** Display \(P_n^{(k)}(x_0)=f^{(k)}(x_0)\) for \(0\le k\le n\), including on the takeaway. After the \(x^3\) example, show what survives at zero after \(k\) differentiations. Lower powers have disappeared, higher powers still contain \(x\), and \(a_kx^k\) gives \(k!a_k\). If the cosine table stays up, fill in \(a_3=0\) before switching to the generic polynomial.

**F4 · critical · `shift`**  
Both voices say that the formula changes only by replacing \(x\) with \(x-x_0\). That leaves the derivatives evaluated at zero. The screen’s instruction to replace *every* \(x\) also risks changing the argument on the left of the formula. The \(\pi\)-centered bound arrives before the change of center is explained. **Fix:** When the center dot reaches \(\pi\), show \(P_n(x)=\sum_{k=0}^n f^{(k)}(x_0)(x-x_0)^k/k!\). Highlight the derivative evaluation point and the power base. Then show \(P_{1,\pi}=P_{2,\pi}=-(x-\pi)\) before the cubic error bound. Say that the displayed bound first certifies order \(11\) when starting at zero.

**F5 · critical · `slip_why`, `flat`, `takeaway`**  
“To the right of one the polynomials move away” and “more terms help only where the error goes to zero” suggest that each new term worsens a divergent approximation. At \(x=1{,}01\), the log error actually falls from about \(0{,}312\) at order \(1\) to \(0{,}198\) at order \(2\). The shot also skips the implication from growing terms to divergence. **Fix:** Say that the polynomials eventually fail to converge to the logarithm there. Show \(P_n-P_{n-1}=(-1)^{n-1}x^n/n\) and that these differences would have to tend to zero if \(P_n\) converged. On the takeaway, write \(P_n(x)\to f(x)\iff r_n(x)\to0\), with \(x\) fixed and \(n\to\infty\).

**F6 · major · `hug_ask`, `hug_answer`, `why`**  
Stop 1 is a guess because “hugs best” has no criterion. On the proposed plot, the third option is closer than the second at \(x=2{,}2\). The check mark appears before the script gives any evidence. **Fix:** Ask which parabola matches \(\cos''(0)=-1\). Put \((x^2)''=2\) on the card and keep the three graphs hidden for the six seconds. Reveal \(2a_2=-1\) with the check, then use the chosen coefficient to introduce the factorial. Draw the cosine and parabola as distinct curves.

**F7 · major · `task_ask`, `task_answer`**  
The last stop asks for two outputs in eight seconds, with no on-screen data to support recalling the cosine derivatives, choosing the remainder order, and doing the arithmetic. The reveal certifies order \(2\) but never rules out \(0\) or \(1\), even though the plan notes do. It also crosses out the valid but weaker \(1/750\) bound. **Fix:** Give the derivative cycle and \(5^4=625,\ 4!=24\) on the card. Ask for the smallest order during the pause, then compute \(0{,}98\) in the reveal. Show \(P_0=P_1=1\) and \(|r_0|=|r_1|\ge 1/50-1/15000>1/10000\). Drop the crossed-out bound and the “Adding it” line.

**F8 · major · `peano`**  
The three numerical traces stop at \(x=0{,}1\) and then turn into exact limits. The middle readout already says `0,000`, and the voice describes the comparison as the “highest power,” which can differ from the truncation order. **Fix:** Mark the running values with \(\approx\) and keep the middle endpoint visibly positive, about \(0{,}0004\). Apply Peano to \(P_2=1-x^2/2\) first. Then show that replacing its coefficient \(-1/2\) by \(-a\) shifts the normalized error by \(a-1/2\). In both voices, refer to \(x^n\) for order \(n\), with \(n\) fixed as \(x\to0\).

**F9 · major · `slip_ask`, `slip_why`**  
Eight seconds is too short to evaluate three remaining signed terms at \(1{,}5\) and diagnose the argument. The curtain edge at \(x=1\) also signals the threshold before the student acts. **Fix:** Ask only whether the fourth term has larger magnitude than the third. Show the unsimplified comparison \(\frac{|T_4|}{|T_3|}=\frac32\cdot\frac34\), then use the student’s \(9/8>1\) immediately to challenge the claim. Keep the plot off the task card until the reveal.

**F10 · major · `flat`**  
Both voices say that the function itself “is not” zero immediately after talking about what happens at zero, where the function *is* zero. The beat also uses visual flatness as the explanation for vanishing derivatives. **Fix:** Replace the zoom and tiny decimal with a short screen argument. For \(x\ne0\), \(f^{(k)}(x)=Q_k(1/x)e^{-1/x^2}\) with \(Q_k\) a polynomial. In the induction step, \(f^{(k)}(x)/x\to0\), so the next derivative at zero also vanishes. Then show \(P_n(1)=0<f(1)=e^{-1}\) for all \(n\). Label the changing \(n\) as the truncation order.

**F11 · major · `sin_ask`, `sin_answer`, `lagrange`**  
Stop 2 asks students to write a polynomial and evaluate it in eight seconds. Its numerical payoff is delayed about 91 seconds after the pause, and the reveal shows \(0{,}8415\), \(0{,}8333\), and a gap of \(0{,}0081\). Subtracting the two displayed decimals gives \(0{,}0082\). **Fix:** Ask for \(P_3(1)\) alone and build the polynomial during the reveal. Keep \(5/6\) as the exact point label and show \(\sin 1-5/6\approx0{,}0081\). Bring \(5/6\) back on the gap when `lagrange` opens, about 49 seconds after the pause, so the next minute uses the student’s number.

**F12 · major · `sin_run`**  
The \(P_5\) and \(P_7\) cues are roughly \(0{,}7\) seconds apart, and two curves, four ticks, and the error region arrive before the viewer has learned to read the flag. “Behind it” also leaves the shading undefined on a plot extending to \(-7\). **Fix:** Introduce the flag with \(P_1\). Label it as the approximate first positive crossing of \(|r_n|=0{,}1\), and shade only from zero to that flag. Give \(P_1,P_3,P_7,P_{13}\) distinct holds and leave the intermediate degrees as ticks.

**F13 · major · `closing`**  
«Մեկ բաժանած մեկ գումարած իքս քառակուսի» can be heard as \(1/1+x^2\). “Beyond which \(x\)” also points to a single right-hand boundary and leaves the boundary cases out of the question. **Fix:** Name the numerator and denominator separately, with denominator «մեկ գումարած իքս քառակուսի». Ask for all real \(x\) where the Taylor polynomials centered at zero converge to the function’s value, then keep the graph-warning question. Hold the question mark still.

**F14 · major · `hook`, `factorial`, `slip_ask`, `task_answer`**  
The checker’s \(8{:}52\) estimate leaves about eight seconds of margin at 710 Armenian characters per minute. At about 698 characters per minute, the same script and holds reach nine minutes before any extra reading time. **Fix:** Cut the unlabeled wave sweep in `hook`, the separate \(x^4\) differentiation demonstration in `factorial`, the spoken \(x=1/2\) log detour in `slip_ask`, and the “Adding it” line in `task_answer`. Keep the five pauses and budget the final duration against the actual clip lengths and settled screen holds.
