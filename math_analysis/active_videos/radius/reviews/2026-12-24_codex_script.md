# Codex review of the script, version 1 (2026-12-24)

14 findings, on version 1 of `PLAN.md` and `animations/narration/ma_radius.hy.json` (commit `23185a8`). Decisions by the coordinating
session; applied in version 2. The Armenian in the report is Codex's and was not used. The report below is as written, without its
citation tags.

| finding | what was done |
|---------|---------------|
| F1 why the disc cannot be larger | accepted: own beat `larger`; if the series converged farther out, its terms there would be bounded by M, so near i its sum would stay below M/(1 - R/ρ), but the modulus of the fraction grows without bound. The condition \|q\| < 1 stands beside the geometric progression in `why` |
| F2 the interval is symmetric | accepted: "the open interval is symmetric", "at the ends anything is possible" in the voice; 'converges absolutely' on the card; the comparison of the terms stands in `larger` |
| F3 curves that "hit" the lines | accepted: every polynomial is one smooth curve and is cut at the edge of the picture; the dashed lines are the limits of the flags and the ends of the shadow; with centre 1 only the value at 2 is shown |
| F4 "for a fraction" | accepted: "an irreducible fraction of two polynomials"; R = ∞ for a constant denominator on the card; the closing question asks for the radius, x ≠ 0 and f(0) = 1 on the screen |
| F5 growth at every step | accepted: r_{2n+2} = -x²·r_{2n} from f = 1 - x²f and P_{2n+2} = 1 - x²P_{2n}; this one line carries 1/2 (: 4) and 2 (· 4) and returns in `slip_answer` |
| F6 every n | accepted: (1 + x²)P_{2n} = 1 - (-x²)^{n+1} after the example; r_{2n} is x^{2n+2} times a smooth function, so P_{2n} is the Taylor polynomial |
| F7 the radius before its proof | accepted: stop 4 asks for the distance from 1 to i; it gives a dashed candidate; `why` and `larger` prove it; only then "2 is inside" and the new values |
| F8 terms and partial sums | accepted: the difference of two neighbours, P_{2n}(z) - P_{2n-2}(z) = (-z²)ⁿ, is said and stays on the screen while z is outside |
| F9 P₄(i) = 3 | accepted with a change: the student puts i into the terms of P₄ one by one and says the next one; the answer (1, 1, 1, 1) is the reason |
| F10 the final task | accepted: radius, and which of 2 and 2,5 lies inside; (z - 1)² = -4 stands on the card |
| F11 the spoken list | accepted: no values in the voice; four dots and a table on the screen |
| F12 the length | accepted: two sine degrees after the tangent, no dashed old radius, no long hold after `breathe`, no tables in the final task; 8:51 with everything |
| F13 the flag | accepted: = 0,1 in the legend, "the flag stands where the error is one tenth" |
| F14 order and degree | accepted: 'Taylor polynomial of order n'; "degree" only for the degrees that are drawn |

---

**F1 · critical · `why`**  
The larger-disc proof skips its key implication. The fraction is unbounded near \(i\), but that only contradicts a larger radius once students see why the series would be bounded there. The geometric-series equality also appears before its condition. **Fix:** Put \(|q|<1\) beside the equality when it first appears. For the upper bound, suppose the series converges at distance \(\rho>R\). Its terms there are bounded by some \(M\), so on \(|z-x_0|\le R\) its sum is bounded in modulus by \(M/(1-R/\rho)\). Show that bound as \(z\) approaches \(i\) from inside the blue disc, where \(|f(z)|\to\infty\). Give the two lines separate holds. In both voices, say that the *modulus* grows without bound.

**F2 · critical · `left`, `takeaway`**  
Both voices say the convergence interval is symmetric. The script’s own example \(\sum_{n\ge1}x^n/n\) has convergence set \([-1,1)\). Equal term moduli explain why **absolute** convergence is the same at equal distances. They leave open what happens to ordinary convergence on the boundary. **Fix:** Say that the *open interior* is symmetric and keep the endpoint caveat in the voice. On the theorem card, label the inside “converges absolutely.” To justify the general rule, show the comparison reused in F1: convergence at distance \(\rho\) gives \(|a_n|\rho^n\le M\), hence \(|a_n|r^n\le M(r/\rho)^n\) for \(r<\rho\). That is the step from term sizes to convergence. Musoyan states the absolute-convergence clause on PDF page 298 and treats shifted centres on page 299.

**F3 · critical · `jump`, `disc`, `centre_answer`**  
The directions say the finite polynomials “hit” the lines \(x=\pm1\) and leave the frame exactly under the disc’s edges. At either endpoint their values alternate between 1 and 0, and each curve continues smoothly through it. The shifted degree-14 curve also fails to “hug” across the stated interval. Its absolute error at \(x=-0.41\) is about \(0.82\). **Fix:** Align the disc’s shadow with the dashed *limiting* boundaries. Draw each finite polynomial continuously and clip it at the actual frame edge. Keep the moving tolerance flags at their computed positions. For the shifted curve, highlight the tested point \(x=2\) and let the shadow represent the open convergence interval.

**F4 · critical · `takeaway`, `closing`**  
Both voices say “for a fraction.” The card narrows that to a quotient of polynomials, but its minimum is still undefined when the reduced denominator is constant. The very next fraction has an exponential denominator that vanishes at the centre. **Fix:** Say “for a rational function in reduced form.” On screen, keep \(q(x_0)\ne0\) and add \(R=\infty\) for a constant denominator. In `closing`, show the quotient for \(x\ne0\) and the assigned value \(f(0)=1\), then ask for the radius explicitly in both languages. “Up to which \(x\)” can also be heard as asking about the endpoints.

**F5 · major · `two_answer`, `slip_ask`, `slip_answer`**  
Four values show an initial pattern. The script uses them to justify growth at *every* step and to certify the friend’s second premise. It then displays \(4^{n+1}/5\) before deriving it. **Fix:** After the four values, replace the two error lists with the exact recurrence \(r_{2n+2}(x)=-x^2r_{2n}(x)\), obtained by subtracting \(P_{2n+2}=1-x^2P_{2n}\) from \(f=1-x^2f\). Reuse the factor \(4\) in `slip_answer`. Put \(P_n(2)\not\to f(2)\) on the second line so the Armenian «դրանք չեն ձգտում» has an explicit target.

**F6 · major · `polys`, `rest`**  
The promised explanation of how the Taylor polynomials are built establishes only \(P_4\). Changing the exponent from 6 to 8 to 10 shows a pattern, while the all-\(n\) conclusion needs an identity. Small print about \(r_4/x^4\) also leaves the link to the derivative-matching definition implicit. **Fix:** Keep the \(P_4\) cancellation, then replace the exponent animation with \((1+x^2)P_{2n}=1-(-x^2)^{n+1}\). Show that the resulting remainder is \(x^{2n+2}\) times a smooth factor, so its derivatives through order \(2n\) vanish at zero.

**F7 · major · `centre_ask`, `centre_answer`, `why`**  
The fourth stop asks students to compute a radius using a rule they have only seen work at centre zero. The triangle gives a distance. Its identification with the new radius arrives after the script has already used it to claim convergence at \(2\). **Fix:** Ask “How far is \(1\) from \(i\)?” and show \(d(1,i)=?\). Reveal \(\sqrt2\) as the distance, use it to draw the candidate disc, then run `why`. After the proof, use the student’s \(\sqrt2\) to decide that \(2\) is inside and show the new approximation.

**F8 · major · `disc`**  
The bars describe individual terms, while the conclusion concerns partial sums. The bridge is small print introduced alongside the outside point, with about 1.4 seconds before attention shifts to the shadow at the planned speech rate. **Fix:** At “On this circle,” turn two consecutive partial sums into their difference on screen, \(P_{2n}(z)-P_{2n-2}(z)=(-z^2)^n\). Hold it through “outside.” If the partial sums had a limit, that difference would tend to zero. The bars then show exactly which necessary condition fails.

**F9 · major · `i_ask`, `size`**  
This is the decorative stop as written. The student computes \(P_4(i)=3\), but the next argument needs the repeated multiplier. A partial sum of 3 gives no reason for later terms to stay at 1. **Fix:** Ask for \(-i^2\), the factor that takes one term to the next. Keep \(i^2=-1\) visible during the six seconds. At the reveal, use the student’s \(1\) to copy each bar at the same height and build the partial sums \(1,2,3,\ldots\).

**F10 · major · `task_ask`, `task_answer`**  
The last stop asks only for \(R\). The video then supplies both convergence decisions that the brief gives the student. Eight seconds may also be tight for moving from a real quadratic to two complex roots, then to their distance. **Fix:** Put \((z-1)^2=-4\) on the task card and ask for \(R\) and which of \(2\) and \(2.5\) is inside. Keep the card visible while reading the question, then give the full eight seconds. In the reveal, use \(z=1\pm2i\) and show \(2<\sqrt5<2.5\) before any polynomial values. A timed first-semester read-through would settle whether the prompt still asks for too much in eight seconds.

**F11 · major · `polys`**  
The Armenian voice says «մոտ ութսունմեկ, մոտ ութսուն». The listener hears “about 81, about 80” and has to carry “hundredths” across the list. The English has the same omission. **Fix:** Cut the spoken list in both versions. Keep the four values on screen and highlight each dot against the \(4/5\) target as its error shrinks.

**F12 · major · `hook`, `centre_answer`, `breathe`, `task_answer`**  
The estimated runtime is 8:51, leaving nine seconds for timing variation. The checker puts the cutoff at about 697 Armenian characters per minute and does not measure how long the planned visual steps take. In `task_answer`, the final two outside values, the true value, and the proof note arrive about 1.6 seconds before the voice ends, plus a 0.5-second reading hold. **Fix:** Show two sine degrees and cut the extra sweep, remove the dashed wrong-radius replay and the 3.5-second `breathe` hold, and replace the final task’s degree-value tables with the radius comparison. Use the recovered time for the proof formulas and check the revised length with a timed read-through. (`check_numbers.py`)

**F13 · minor · `jump`**  
The flag marks where the error **equals** \(0.1\), but its legend says \(<0.1\). **Fix:** Put \(=0.1\) beside the flag. Use \(<0.1\) only to label the interior region if that region is shaded.

**F14 · minor · `hook`, `polys`**  
The label calls \(P_n\) a Taylor polynomial “of degree \(n\).” The script itself gives \(P_{2n+1}=P_{2n}\), so the degree can be smaller. **Fix:** Label \(P_n\) as the Taylor polynomial of order \(n\) and use “degree” for the actual degrees drawn.
