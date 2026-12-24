# Codex review of the script, version 1 (2026-12-24)

14 findings, on version 1 of `PLAN.md` and `animations/narration/ma_newton_leibniz.hy.json` (commit `18c1858`). Decisions by the coordinating
session; applied in version 2. The Armenian in the report is Codex's and was not used.

| finding | what was done |
|---------|---------------|
| F1 growth = strip | accepted, the most important one: F(x) is the integral from a to x, F(x + h) - F(x) is the integral from x to x + h, one line on the screen of `theorem`; for h < 0 a line with the two minus signs. The voice says it in `thinner` and `theorem` |
| F2 derivative at the ends | accepted on the screen: a < x < b for the derivative, F'_+(a) and F'_-(b) in `constant`; the takeaway says a < x < b |
| F3 continuity is enough, not necessary | accepted: two failures instead, 1/t² is not bounded near 0 and -1/t is two separate pieces; the condition is called enough on the screen, the voice says "first check it" |
| F4 the first turning point is not yet the highest one | accepted: "so far this is the highest place"; the last growth only brings back what was lost, three bars at the side show it; the peak stays marked; the heights 1 and -1 come in `harvest` |
| F5 the jump from both sides | accepted: guides at 1 - h and 1 + h during the stop, strips on both sides after it, the bound with the absolute value of h, then K in the place of 3 |
| F6 Lagrange's step | accepted: D = Φ - F, two points u < v, D(v) - D(u) = D'(ξ)(v - u) = 0; one shifted graph. D and not G, because G is the area function of the changed function in `closing` |
| F7 the friend's integral is missing | accepted: the whole line with the integral, and the student names the step that is wrong |
| F8 the lens, the left side | accepted: 1 and 1,1 under the edges, t² in the lens, heights open; the strip on the left with its bound for -1 < h < 0 stays through the derivative |
| F9 two questions in the final task | declined in part: one question, the largest amount; the 4 at the end stays in the answer. All data stand on the card |
| F10 which function in the closing question | accepted: a < c < b, g and G for the changed function |
| F11 the hook's curve gets its formula | accepted: x³/3 on the curve, 1/3 at its end |
| F12 length | accepted: the four cuts; the wrong answers stay on the screen |
| F13 "the graph" is ambiguous | accepted: "the lower graph" |
| F14 the arch stop | accepted: the arch stands still, the test "positive area" goes on into the friend's problem |

## The review

**F1 · critical · `strip_ask`, `theorem`**  
The script calls \(F(x+h)-F(x)\) the added strip and then bounds its quotient. It skips the identity that makes the proof work. Until this point, the only displayed definition of \(F\) starts at \(0\). At «Ընդհանուր դեպքում» show \(F(x)=\int_a^x f(t)\,dt\), then use a single line to connect the strip to the difference: \(F(x+h)-F(x)=\int_x^{x+h}f(t)\,dt\). When the wall moves left, reverse the integral and cancel the two minus signs so students can see why the same bounds apply. Keep \(h\ne0\) and \(x+h\in[a,b]\) on the strip label. [Plan, `theorem`](../PLAN.md) · Musoyan, PDF p. 161, equation (5.1)

**F2 · critical · `theorem`, `constant`, `formula`, `takeaway`**  
The voice says the derivative exists «ամենուր», and the screen says \(F'(x)=f(x)\) for every \(x\in[a,b]\). Ordinary two-sided differentiation is unavailable at the ends of the displayed domain. The build notes carry the one-sided convention, where the viewer cannot see it. Show \(a<x<b\) beside the ordinary derivative and add \(F'_+(a)=f(a)\), \(F'_-(b)=f(b)\) once, under the continuity hypothesis. Keep the takeaway consistent with that convention. [Plan, `constant`](../PLAN.md)

**F3 · critical · `slip_answer`**  
«Մեր բանաձևի պայմանն անընդհատությունն է ամբողջ հատվածում» makes continuity sound necessary for Newton–Leibniz. Musoyan’s 6.1 gives a sufficient hypothesis, and 6.2 allows exceptions. The example fails for a stronger reason. Replace that sentence with the two failures on screen: \(1/t^2\) is unbounded near \(0\), so it has no definite Riemann integral on \([-1,1]\), and the proposed \(-1/t\) is defined only on the two separate sides. Keep the spoken explanation focused on the break at zero. [Armenian narration, `slip_answer`](../../../../animations/narration/ma_newton_leibniz.hy.json) · Musoyan, PDF p. 162, theorems 6.1–6.2

**F4 · major · `predict_ask`, `sweep`, `harvest`**  
The sweep declares the global maximum at the first turning point while the last rising stretch is still unexplained. «Ավելացնելու բան չմնաց» also suggests positive contributions are over. Say the strip has zero height **here**, then pair equal-magnitude blue and orange regions to establish the returns to zero at \(\pi\) and \(2\pi\). Keep the peak marked through the final rise so the viewer can check the prediction. Save the exact heights \(1\) and \(-1\) for `harvest`, when \(F(x)=\sin x\) supplies them. The initial seven-second prediction remains feasible with the cosine and all three options visible. [Plan, `sweep`](../PLAN.md)

**F5 · major · `jump_ask`, `jump_answer`**  
A strip drawn only to the right of \(1\), with a bound restricted to \(h>0\), cannot establish the claimed absence of a jump. The same beat then states the general continuity theorem with its proof left in the build notes. Give the six-second stop two neutral guides at \(1-h\) and \(1+h\). After the pause, use them to show \(\lvert F(1+h)-F(1)\rvert\le3\lvert h\rvert\) from both sides. Draw the two slopes after the pieces meet. At the theorem card, replace \(3\) by \(K=\sup_{[a,b]}|f|\) in that same bound. This makes the student’s distinction between a jump and a corner carry the argument. [Plan, `jump_answer`](../PLAN.md) · Musoyan, PDF p. 161, proof of 5.1

**F6 · major · `constant`**  
The screen jumps from \((\Phi-F)'=0\) to a constant while the voice invokes Lagrange. A student has to supply both its hypotheses and the step that makes the constant global. At «ըստ Լագրանժի թեորեմի», put \(G=\Phi-F\) beside the graphs, mark two arbitrary points \(u<v\), and reveal \(G(v)-G(u)=G'(\xi)(v-u)=0\). Briefly label \(G\) continuous on \([u,v]\) and differentiable inside it. Then one translated graph suffices. [Plan, `constant`](../PLAN.md)

**F7 · major · `slip_ask`**  
The friend’s two written lines show a derivative and a subtraction. The definite integral and the equality being challenged are missing, although `slip_answer` later crosses out that integral. The interval is spoken once, so students must remember the premise during the pause. Keep \(\int_{-1}^{1}dt/t^2=[-1/t]_{-1}^{1}=-2\) visible as the friend’s work. Ask the student to point to the unjustified equality. The derivative-sign and subtraction-sign options then give two concrete checks within eight seconds. Reveal the domain annotation only after the ring. [Plan, `slip_ask`](../PLAN.md)

**F8 · major · `strip_ask`, `thinner`**  
The eight-second computation asks students to find heights, but the lens labels only the width and puts question marks at the heights. Put \(1\) and \(1{,}1\) under the two edges and keep \(t^2\) visible beside the lens. Leave both heights blank until the answer. Later, «Ձախից նույնն է» gets about 1.4 seconds and a single \(h=-0{,}1\) example. Use that cue for the moving left-hand strip and the bound \((1+h)^2\le [F(1+h)-F(1)]/h\le1\) for \(-1<h<0\). Hold it through the derivative reveal so the student can see a left-hand limit. [Plan, `strip_ask` through `thinner`](../PLAN.md)

**F9 · major · `task_ask`, `task_answer`**  
The pause asks only for the peak volume. The brief asks the student to locate the peak and compute the final accumulation. The answer supplies the final volume without asking the student to find it. Keep the tank and ask «Ե՞րբ է ջուրն ամենաշատը։ Որքա՞ն կմնա չորրորդ րոպեի վերջում» as soon as the graph is introduced. Keep the starting volume and the triangle bases and heights visible through the eight seconds. In the answer, use the student’s peak time to split the graph, then carry the \(5\) litres forward into \(5-1=4\). [Plan, `task_ask`](../PLAN.md)

**F10 · major · `closing`**  
After the dot moves, «դրա ածանցյալը» and «ֆունկցիայի արժեքին» leave the listener to resolve which function is being differentiated and whether the value is the old or new one. The card \(F'(c)=f(c)\,?\) reuses both symbols from the adjacent takeaway. Mark \(a<c<b\), label the edited input \(g\), and label its area function \(G\). Ask whether the area function changes and whether \(G'(c)=g(c)\). Keep the lower graph off screen through the last frame. [Armenian narration, `closing`](../../../../animations/narration/ma_newton_leibniz.hy.json)

**F11 · major · `harvest`**  
The hook leaves two question marks on the parabola picture. `harvest` restores both and resolves only the endpoint height before switching to cosine. At «Մակերեսը մեկ երրորդ է», put \(F(x)=x^3/3-0=x^3/3\) on the lower curve and \(F(1)=1/3\) at its endpoint. This answers which function the parabola drew using the formula just established. [Plan, `harvest`](../PLAN.md)

**F12 · major · `read`, `strip_answer`, `slip_answer`, `task_answer`**  
`python -I check_numbers.py` reported 180 checks and zero failures. Its length model leaves only 2.5 seconds under nine minutes, using an assumed narration rate and excluding any extra holds needed for the new formulas. Cut the repeated negative-slope sentence in `read`, the spoken ten-times-smaller explanation in `strip_answer`, the \(0{,}01\)-to-\(1\) and divergence detour in `slip_answer`, and the spoken wrong-answer recap in `task_answer`. Keep the useful wrong answers as screen annotations. Those four cuts save about 24 seconds at the stated rate. Confirm the final length against actual clip durations plus the full pauses and holds. [Plan, length](../PLAN.md)

**F13 · minor · `read`**  
In «Որտեղ կոսինուսը մեծ է, գրաֆիկը կտրուկ բարձրանում է», «գրաֆիկը» can refer by ear to the cosine graph, which is falling at the marked \(\pi/6\). Say «ներքևի գրաֆիկը» there and highlight the lower tangent as those words are spoken. [Armenian narration, `read`](../../../../animations/narration/ma_newton_leibniz.hy.json)

**F14 · minor · `arch_answer`, `slip_ask`**  
The arch stop comes closest to decoration. Its numerical answer ends with the reveal, and the next stop supplies the positivity observation independently. The arch sweep also repeats a relation already seen under cosine. Leave the shaded arch static and reveal a short check, «Դրական մակերես», beside \(2\). Bring that check into the friend’s problem next to \(-2\), then let the student decide which line failed. The seven-second arithmetic stop now supplies a check used in the next problem. [Plan, `arch_answer`](../PLAN.md)
