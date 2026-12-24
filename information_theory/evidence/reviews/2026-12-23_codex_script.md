# Codex review of the script (version 1), 2026-12-23

An independent review of `PLAN.md`, the narration and `check_numbers.py` as of commit `5f8092c`: 16 findings. The report below is as
written, without its citation tags; its beat names and W numbers are those of version 1, and it still says «ապացույց». Version 2 of
`PLAN.md` applies all of them except F1, some in our own way. Its Armenian sentences were not taken over.

| finding | in version 2 |
|---------|--------------|
| F1 the sweep gives the closing question away | **Declined.** The sweep goes to "the testimony tells everything" in one move, as in the approved test shot; it passes 5/6 without a stop, a mark or a number that rests there. A viewer who notices it has earned the answer |
| F2 the closing question has no solution with clues that only split six suspects | «այս վկան կարող է նաև սխալվել. նույն մեղավորի դեպքում հնարավոր է երկու վկայությունն էլ» in the voice, W29 on the card; both prompts (W26, W30) and P(X=2) = 1/6 stay to the end. Checked: it can be done with a witness who may be wrong, and not without. `always` already takes such a witness, because only then the ends can go anywhere |
| F3 log of zero in the empty cell; "add up" skips the weights | 0 · log2 0 = 0 at the empty cell in `table`; the cell dims in `pair`; P(x,y) > 0 beside the logarithm; new beat `chain` with the two sums one after the other, H(Y) and then H(X\|Y) |
| F4 "below" and "independent" without conditions | "If the points are different" in the voice; pA ≠ pB and 0 < P(A) < 1 on the screen; P(x\|y) = P(x) for P(y) > 0 at "independent"; on the takeaway card the gap closes at that line and stays closed |
| F5 `why` jumps from two outcomes to the inequality | p = Σ w_y · q_y with w_y = P(y) > 0, then H(X) ≥ Σ w_y · H(q_y) = H(X\|Y), one line at a time |
| F6 "when Y is known" right after "we do not know the evidence" | «Այս կշռված միջինը կոչվում է պայմանական էնտրոպիա»; only the average carries the name H(X\|Y); `gap` starts with A (it rose) and the average (it falls) |
| F7 the option marked as right carries a wrong reason | Three short options without reasons; the reason comes in `rises`; the check shows that "fewer suspects" can go both ways |
| F8 "five" against the row and column entropies; no credit | The question "how many?" stays; five places open in the new beat `count`, with small rows and columns under the two conditional ones; credits W27 at the finished table and W31 on the end card |
| F9 `column`: the unit was attached to the probabilities | Two sentences, probabilities and then the entropy of this distribution; H(Y\|X=1) = h(2/5); the totals 5/6 and 1/6 go to their bars in the new beat `columns` |
| F10 the task could be solved by counting | Probabilities first, no suspects before the pause; P(A) = w = 1/4; "from B towards A"; eight suspects and 2/8 only as the check at the end |
| F11 the cards of the second case showed only the culprit | Every card carries culprit and testimony from the start, in both cases (1A, 1B, ...); own beat `cards`; P(A) = P(B) = 1/2 before the average; the red gap has its own cue |
| F12 no way to read a point of the triangle; the old point in the turn | Three guides, p1 = d1 : d and so on, checked; the camera turns without a point and without a number, the new start point comes with its words in `cards` |
| F13 any coin; the tick 1 too early; levelling before the weights | A fair coin; the upright axis is "uncertainty (bits)" and gets its tick 1 at "one bit"; p > 0; every bar takes its width with its own weight, they level at "we get" |
| F14 = on rounded values | ≈ on every rounded entropy, also in the live panel; the red piece is marked through all rows of bars by two thin lines; 0,54 and 0,29 at the gap in `task_answer` |
| F15 the pauses between the beats were not counted | `who` has two sentences; rings, 27 pauses of 0,35 s and the holds are in the length: 10:54; row A comes out in one move; both ends of the task stay in view |
| F16 slip open too early, no reset, replay in `falls` | A closed slip first; "imagine that we have not heard the witness yet"; in `falls` B leaves the old point and A does not move |

---

**F1 · critical · `always`, `question`**  
The live sweep gives away the closing exercise. In the test shot, A moves from \(1/3\) to \(1\) while the prior stays at \(1/6\). It therefore passes through \(5/6\), where \(h(5/6)=h(1/6)\), with B still on the other side of the prior. The return sweep crosses it again. The contact sheet already shows A near the old height. Keep the live sweep on the left half of the curve, with \(p_A\leq 1/2\). At “gives the answer completely,” dissolve to a separate, settled \(0,1\) diagram. Dissolve back before showing the two points coalescing at \(1/6\).

**F2 · critical · `question`**  
The six figures and the earlier first-three/last-three clue invite students to partition the six equally likely suspects. Under that interpretation, any clue that keeps suspect 1 possible gives a posterior \(1/k\), and none of the changed values has the original entropy. Also, W26 omits both the two-outcome construction and the condition that only one outcome needs to preserve entropy.

- **English:** “The clue can take either value even for the same culprit. Can one of its two outcomes change the probability that number one is guilty while leaving the entropy of that answer unchanged? If so, give the probability of each outcome and the guilt probability after each.”
- **Armenian:** «Նույն մեղավորի դեպքում էլ ապացույցը կարող է ընդունել երկու արժեքներից ցանկացածը։ Կարո՞ղ է այդ արժեքներից մեկի դեպքում փոխվել թիվ մեկի մեղավոր լինելու հավանականությունը, իսկ պատասխանի էնտրոպիան մնալ նույնը։ Եթե այո, նշեք յուրաքանչյուր արժեքի հավանականությունը և այդ արժեքի դեպքում թիվ մեկի մեղավոր լինելու հավանականությունը։»
- Keep two prompts visible on the end card. «Երկու արժեքներից մեկի դեպքում հավանականությունը փոխվո՞ւմ է նույն էնտրոպիայի դեպքում» and «Եթե այո, կառուցեք երկու արժեքով օրինակ» alongside \(P(X=2)=1/6\), with «Թիվ 1-ը մեղավո՞ր է» identifying \(X\).

**F3 · critical · `pair`**  
The script puts \(P(x,y)=0\) on screen and then displays \(\log_2(1/P(x,y))\) without a restriction. For the empty cell \(X=2,Y=B\), that expression is undefined. Also, “the average surprises add up” skips which probabilities weight each term. At the log step, dim the zero cell and put \(P(x,y)>0\) beside the identity. Show \(0\log_2 0:=0\) when the zero cell first appears. At “average surprises,” group the positive cells by row and show the two contributions in succession:
\[
\sum_y P(y)\log_2\frac1{P(y)}=H(Y),\qquad
\sum_y P(y)H(X\mid Y=y)=H(X\mid Y).
\]
That supplies the step between the log identity and the two bars adding up. Slide 13 makes that step through expectation.

**F4 · critical · `always`, `why`, `takeaway`**  
“Concave” alone does not justify “below” or the claimed equality case. A chord touches at its ends, strict inequality needs distinct endpoints and positive weights, and a zero-weight outcome has no posterior to compare. In `always`, use **EN** “Between two distinct points the chord lies strictly below the curve.” **HY** «Երկու տարբեր կետերի միջև լարը կորից խիստ ներքև է։» Show \(0<P(A),P(B)<1\) beside the sweep weights. In `why`, identify the term as strictly concave with \(f''(t)=-1/(t\ln 2)<0\) for \(t>0\) and \(f(0)=0\). At “independent,” show the criterion \(P(X=\cdot\mid Y=y)=P(X=\cdot)\) for every \(y\) with \(P(Y=y)>0\). In the takeaway, close the gap and hold it closed through «անկախ են». Reopening it on that line gives the equality condition the wrong picture. Slides 23, 36 and 39 distinguish the average inequality from its equality case.

**F5 · major · `why`**  
The general argument still shows only \(p=w_1q_1+w_2q_2\), and the screen jumps from that identity to \(H(X\mid Y)\le H(X)\). A student has to supply both the many-outcome extension and the link between the average height and conditional entropy. Build two lines at the existing cues. At “the old distribution,” show \(q_y=P(X=\cdot\mid Y=y)\), \(w_y=P(Y=y)>0\), and \(p=\sum_y w_yq_y\), highlighting the weights on the existing A/B picture. At the conclusion, show
\[
H(X)=H(p)\ \ge\ \sum_y w_y H(q_y)=H(X\mid Y).
\]
Use one line at a time. Slide 36 gives the inequality behind this step.

**F6 · major · `average`, `gap`**  
«երբ հայտնի է իգրեկը» lands just after «Քանի դեռ ապացույցը չգիտենք». A listener can take \(0.46\) to be the uncertainty once a specific clue has arrived, although the uncertainty then is \(0.92\) or \(0\). Replace the last sentence of `average` with **EN** “This weighted average is the conditional entropy of X given Y.” **HY** «Այս կշռված միջինը իքսի պայմանական էնտրոպիան է՝ իգրեկ պայմանով։» Keep \(H(X\mid Y=A)\) and \(H(X\mid Y=B)\) at the ends and attach \(H(X\mid Y)\) only to the average. At the start of `gap`, use **EN** “With A, the uncertainty rose. Averaged over A and B, it fell.” **HY** «Ա-ի դեպքում անորոշությունը մեծացավ։ Ա-ի և Բ-ի կշռված միջինը սկզբնական անորոշությունից փոքր է։» Pulse A on the first sentence and the average on the second.

**F7 · major · `ask`, `who`**  
The marked-correct option says uncertainty rose *because there were fewer suspects*. That reason is false as a general rule and points straight toward the different answer in `who`. The fallacy gets a check mark before it gets corrected. Use three short options, «Փոքրացավ», «Նույնը մնաց», «Մեծացավ». Ask **EN** “What happened to the uncertainty about whether number one is guilty? Did it fall, stay the same, or rise? Pause and think.” **HY** «Ինչպե՞ս փոխվեց թիվ մեկի մեղավոր լինելու մասին հարցի անորոշությունը։ Փոքրացա՞վ, նույնը մնա՞ց, թե՞ մեծացավ։ Դադար տվեք և մտածեք։» Let the pause test the direction and `rises` explain the reason.

**F8 · major · `table`, `both`**  
“Five” is presented as the answer to “How many different entropies can be computed from this table?” while the very next event adds four row and column entropies. Slide 15 leaves the counting convention open. Scope the initial prompt to what the video counts. **EN** “We’ll find the entropy of each variable, the entropy of the pair, and the conditional entropy in each direction.” **HY** «Կհաշվենք երկու մեծությունների էնտրոպիաներն առանձին, զույգի էնտրոպիան և պայմանական էնտրոպիաները երկու ուղղություններով։» Replace the empty W12 counter with those five slots. Put the row and column calculations under the two conditional slots as their ingredients. Add «Աշոտ Հարությունյանի վարժությունը, սահիկ 15» when the table is assembled. The lecturer’s credit is currently only in the production notes.

**F9 · major · `column`**  
Both voices run “two fifths and three fifths, about zero point nine seven bits” together. That attaches the unit to the probabilities and leaves the actual entropy operation implicit. Split at the calculation. **EN** “The probabilities are two fifths and three fifths. Their entropy is about ninety-seven hundredths of a bit.” **HY** «Հավանականությունները երկու հինգերորդ և երեք հինգերորդ են։ Այդ բաշխման էնտրոպիան մոտ իննսունյոթ հարյուրերորդ բիթ է։» On the second sentence, show \(H(Y\mid X=1)=h(2/5)\approx0{,}97\). When weighting the two columns, keep the \(5/6\) and \(1/6\) header totals beside their corresponding bars.

**F10 · major · `task_ask`, `task_answer`**  
The exercise is meant to recover the weight from the balance, but the setup supplies eight equal suspects and brackets the first two as A. The viewer can read \(2/8\) before the pause. Give the prior and posteriors first. **EN** “This time the probability that number one is guilty starts at one eighth. With A it becomes one half. With B it becomes zero.” **HY** «Այս անգամ թիվ մեկի մեղավոր լինելու սկզբնական հավանականությունը մեկ ութերորդ է։ Ա-ի դեպքում այն դառնում է մեկ երկրորդ։ Բե-ի դեպքում՝ զրո։» At the reveal, write \(P(A)=w=1/4\) beside A and mark the mean one quarter of the way **from B toward A**. Bring in the eight figures and the first-two bracket at the \(2/8\) check. That makes the count a check, as specified in the plan.

**F11 · major · `split`**  
A and B separate cards with the same culprit, but the cards are initially marked only \(1,1,1,1,2,3\). “One of each is left” can look like arbitrary card selection or like a restriction on the culprit alone, as in the first case. When introducing the six cards, say **EN** “Each card also shows which clue would arrive.” **HY** «Ամեն քարտի վրա նշված է նաև, թե որ ապացույցը կհայտնվի։» Mark the actual cards \(1_A,1_B,1_B,1_B,2_A,3_A\), then regroup by their marks. Show \(P(A)=P(B)=1/2\) before the midpoint appears. Reveal the mean at «միջինը» and the red gap on a separate cue, **EN** “The red gap is the mutual information.” **HY** «Կարմիր հատվածը փոխադարձ ինֆորմացիան է։»

**F12 · major · `triangle`, `dome`**  
“Every such triple is a point of a triangle” gives no rule for locating a general triple. The next beat relies on an affine map so that averaging two distributions lands at the corresponding point of the segment. As the point moves, use three matching guides from it to the sides and show \(p_i=d_i/d\), where \(d_i\) is its distance to the side opposite suspect \(i\) and \(d\) is the triangle’s altitude. Then use **EN** “On this side the probability that suspect three is guilty is zero. Over this side we see our binary curve.” **HY** «Այս կողմի վրա երրորդ կասկածյալի մեղավոր լինելու հավանականությունը զրո է։ Այս կողմի վերևում տեսնում ենք մեր երկու պատասխանով հարցի կորը։» The test-shot turn also carries the old dot into the dome with live \(H(X)=0.69\) and \(1.38\). Suppress that dot and readout during the turn. Introduce the new \(H(X)\) readout at «Ահա սկզբնական կետը» in `split`.

**F13 · major · `measure`, `height`**  
`measure` gives a generic coin toss as the one-bit comparison and introduces W5, `1 բիթ`, with the axes before the voice has named that height. A biased coin is the counterexample to the comparison as worded. Use **EN** “At one half, the two answers are as likely as the two sides of a fair coin. The uncertainty is one bit.” **HY** «Մեկ երկրորդի դեպքում երկու պատասխանները նույնքան հավանական են, որքան արդար մետաղադրամի երկու կողմերը։ Անորոշությունը մեկ բիթ է։» At the axes cue, label the vertical axis «Անորոշություն (բիթ)». Put \(1/2\) under the coin and add the tick \(1\) only at «մեկ բիթ». In `height`, put \(p>0\) beside \(\log_2(1/p)\). Set each surprise bar’s width when its own weight is spoken, and level them at «Ստացվում է», after both weights are visible. The current cue starts the leveling before the weighting has been explained. Slides 4 and 7 distinguish the binary curve from the fair-coin example.

**F14 · major · `pair`, `both`, `task_answer`, live panel**  
The two-decimal rule is used as if it made the displayed entropies exact. For example, \(H(X,Y)=1.4591479\ldots\), \(H(Y\mid X)=0.8091255\ldots\), and \(I=0.1908745\ldots\). In the contact sheet’s first moving dome split, the three panel values are \(1.25,\ 0.26,\ 1.00\). They disagree by \(0.01\) when combined, despite all three being legitimate independent roundings. Keep \(=\) for exact symbolic identities and use \(\approx\) on rounded entropy readouts, including the live panel. In `both`, project the two endpoints of the red piece across the stacked bars so the viewer can see it is the interval from \(H(X\mid Y)\) to \(H(X)\). In `task_answer`, show \(H(X)\approx0{,}54\) at «Սկզբում», then \(I(X;Y)\approx0{,}29\) as the gap appears.

**F15 · major · `who`, `rises`, `task_ask`, timing table**  
At the plan’s own rate, the total is \(656.17\) s, leaving \(3.83\) s. The 22 default \(0.35\) s beat pads add \(7.7\) s if they sit outside the unallocated 20 s hold budget. The text-based cue estimate also leaves only \(1.29\) s between extracting row A and normalizing it, and \(1.11\) s between the two task endpoints. The audio timings are still unknown. Budget the pads explicitly, use one move for highlighting and extracting row A, and keep both task endpoints visible through the pause. Cut `who` to **EN** “For ‘who is the culprit?’, the clue leaves three equally likely answers instead of six. That is exactly one bit less.” **HY** ««Ո՞վ է մեղավորը» հարցի վեց հավասարահավանական պատասխաններից մնում է երեքը։ Անորոշությունը փոքրանում է ճիշտ մեկ բիթով։» Show only \(\log_2 6-\log_2 3=1\). Check the 11-minute cap against the actual clip durations plus the timed holds and longest cue-bound animations.

**F16 · minor · `hook`, `table`, `falls`**  
The hook shows the bracket and W2 at «նոր ապացույց», before the voice says which suspects the clue includes. The table then jumps from the known clue back to two possible clues without an explicit reset. Slide in a closed slip at «նոր ապացույց». Open it and bracket suspects 1–3 at «մեղավորն առաջին երեքից է». At the start of `table`, use **EN** “Before the clue arrives, two outcomes are possible.” **HY** «Մինչև ապացույցը ստանալը երկու դեպք է հնարավոր։» In `falls`, start B’s move from the prior and leave A in place. The prescribed full rewind briefly depicts both posteriors returning to the prior while the voice is describing their two different destinations.
