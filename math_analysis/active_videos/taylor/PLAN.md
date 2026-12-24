# A polynomial that hugs the graph: Taylor's formula (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_taylor.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24
from `BRIEF.md`; version 2 (same day) applies the Codex review of the script, see `reviews/2026-12-24_codex_script.md` for what was
done with each finding. Coordinates and sizes are decided in the build.

`check_numbers.py` computes every number shown or spoken, looks up every formula of the last column in the list of its beat,
checks that beats and anchors stand in both texts in the same order, measures the time between the stops and the length.

**Working title:** «Բազմանդամ, որը գրկում է գրաֆիկը» (A polynomial that hugs the graph). Other candidate: «Ինչպե՞ս գտնել սինուս
մեկը՝ միայն գումարելով և բազմապատկելով» (How to find sin 1 by adding and multiplying only).

**After the video the student can:**

1. say where the coefficients come from: the derivatives up to order n agree at the point, therefore f⁽ᵏ⁾(x₀)/k!;
2. choose the smallest degree that Lagrange's remainder guarantees for a given error, minding the terms that are 0;
3. say that for a fixed x the polynomials approach f(x) exactly when the remainder goes to 0, and show two ways in which it does not.

**Source:** V. Musoyan, *Mathematical analysis*, part 1: 4.6.1-4.6.5 (PDF pages 117-123; theorem 6.1 is Peano's remainder), the
function e^(-1/x²) in 9.5.2 (page 304). The three parabolas, sin 3 from π, the slip and both tasks are ours.

**One thread:** sin 1 is asked in the hook, gets 5/6 at stop 2, an error bound 1/120 in `lagrange_sin`, and its millionth at stop 3.
The parabola 1 - x²/2 of stop 1 comes back as the answer of the final task.

## Colours

The function (cos, sin, ln, e^(-1/x²)) is BLUE. The current polynomial, its formula and its coefficients are ORANGE; the ones
before it stay as MUTED ghosts. The error is RED everywhere: the gap between the graphs and r_n. INK: points, the point c, tables,
cards, checks and also the cross on a wrong statement, because RED is the error. MUTED: axes, guides, ghosts.

## Fixed places on the screen

The plot on the left with both axes and tick values, a column on the right for formulas and numbers. In `sin_run` the plot takes
the whole width and its formula stands above it. The segment from 0 to x and the point c in `lagrange` lie on the x axis of the plot. The start point x₀ is
always a filled INK dot on the x axis. One caption line at the bottom, usually empty. **A polynomial is cut where it leaves
the frame, never squeezed; no flat ends** (`window_range` in `scenes/taylor_formula.py` does it).

**The stops, the same in all five videos:** the pause sign comes with the words "Pause the video"; the ring starts after the last
syllable of the beat and runs for the full thinking time; the data of the task stand on the screen, nothing that gives the answer away.
Sign and ring have the size, look and place of `task_ask` in `scenes/skew_lines_narrated.py` (ring at (6,60; -2,10)). An open bracket on
the left marks the column of a task; a closed card would touch the ring.

**One plot for the whole video:** its window glides, zooms and grows; the sine slides into the cosine and back. Between two degrees the
running polynomial grows by blended points (`grow` in `scenes/ma_taylor_stage.py`), the old one stays as a ghost.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian texts are listed below).

<!-- beats:ma_taylor -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Imagine that your calculator can only add and multiply. How do we find sine of one with an accuracy of one millionth? What these two operations compute are polynomials, so let us replace the sine by a polynomial. But by which one, and how do we know that the error is small if we do not know the right answer? | The title over a large calculator in the middle. 1. At "Imagine" [Պատկերացրեք] all keys go dim except + and ×.<br>2. At "sine of one" [սինուս մեկը] `sin 1 = ?` on its display, small under it '1 ռադիան'.<br>3. At "one millionth" [մեկ միլիոներորդի] the calculator moves to the left, 'error' `< 1/1000000` in RED.<br>4. At "are polynomials" [հաշվվում են բազմանդամները] `a_0 + a_1x + a_2x^2 + a_3x^3`, the plus signs and the products pulse.<br>5. At "replace the sine" [սինուսը փոխարինենք] the graph of the sine appears beside the formula. No polynomial is drawn yet.<br>6. At "by which one" [ո՞ր մեկով] the coefficients turn into question marks.<br>7. At "how do we know" [որտեղի՞ց իմանանք] a RED question mark at the point of the sine over x = 1. | `sin 1 = ?`, `1/1000000` |
| `hug_ask` | Let us start with the cosine. Near its top the graph looks like a parabola. Which parabola hugs it best near zero? First option: one minus x squared. Second: one minus half of x squared. Third: one minus a quarter of x squared. Pause the video and choose. | 1. At "start with the cosine" [Սկսենք կոսինուսից] axes and the graph of cos x from -2,2 to 2,2.<br>2. At "Near its top" [Գագաթի մոտ] a round frame about (0, 1), a gentle pulse.<br>3. At "Which parabola" [Ո՞ր պարաբոլն է] the question 'Which parabola hugs the graph near 0?'; at "near zero" [զրոյի մոտ] a short bracket round 0 on the x axis.<br>4. At "First option" [Առաջին տարբերակ] `1 - x^2`.<br>5. At "Second: one" [Երկրորդ՝ մեկ] `1 - x^2/2`.<br>6. At "Third: one" [Երրորդ՝ մեկ] `1 - x^2/4`.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. **Only the cosine is drawn; the parabolas are formulas until the ring has run out.** | `1 - x^2`, `1 - x^2/2`, `1 - x^2/4` |
| `hug_answer` | The second one. The first comes down far too fast, the third far too slowly. When x is one half, the cosine is about eighty-eight hundredths. The second parabola gives almost the same number, the others do not. | 1. At "The second one" [Երկրորդը] the check on option b and its parabola: a thin ORANGE line on the thick BLUE one, so that both are seen; they part visibly beyond 1.<br>2. At "The first comes down" [Առաջինը չափազանց] the first parabola, MUTED, the gap to the cosine RED.<br>3. At "the third far" [երրորդը՝ չափազանց] the third one, MUTED, its gap RED.<br>4. At "When x is one half" [Երբ իքսը մեկ երկրորդ է] the picture comes closer, a guide at x = 1/2, the value of the cosine.<br>5. At "The second parabola gives" [Երկրորդ պարաբոլը տալիս է] 0,875 in ORANGE.<br>6. At "the others do not" [մյուսները՝ ոչ] 0,75 and 0,9375, each with its RED gap. | cos(1/2) ≈ 0,8776; 0,875; 0,75; 0,9375 |
| `why` | Why the half? At zero all three parabolas have the same value and the same horizontal tangent as the cosine. The difference is the second derivative: how sharply the graph bends. For the cosine it is minus one, for x squared it is two, so we have to divide by two. If you had chosen the first one, this two is exactly what you forgot. | 1. At "Why the half" [Ինչո՞ւ կեսը] a frame round the 2 in the denominator.<br>2. At "the same value" [նույն արժեքը] a dot at (0, 1); on the right a small table, row `f(0)`: 1 for the cosine and for all three.<br>3. At "horizontal tangent" [հորիզոնական շոշափողը] the tangent y = 1, row `f'(0)`: 0 everywhere.<br>4. At "the second derivative" [երկրորդ ածանցյալը] row `f''(0)`, still empty.<br>5. At "For the cosine it is" [Կոսինուսինը] -1; at "for x squared" [իսկ իքս քառակուսունը] `(x^2)'' = 2`.<br>6. At "divide by two" [բաժանել երկուսի] the row fills: -2, -1, -1/2; the middle one gets the check.<br>7. At "chosen the first one" [ընտրել էիք առաջինը] the -2 against the -1, an INK cross. | `(x^2)'' = 2`; f''(0): -1 and -2, -1, -1/2 |
| `factorial` | So that the third derivative agrees too, we add a term of degree three. Let us differentiate x cubed three times: three x squared, six x, six. Six is three factorial. The other terms disappear at zero. So every coefficient is the derivative of the same order at zero, divided by the factorial. This is the Taylor polynomial. | 1. At "the third derivative" [երրորդ ածանցյալն էլ] the last row of the table, `f'''(0)`: for the cosine 0, so there `a_3 = 0`. Then the table goes and the cosine slides a little: from here on f is any function.<br>2. At "a term of degree three" [երրորդ աստիճանի անդամ] the parabola of this function, `a_0 + a_1x + a_2x^2`; it grows into the polynomial of degree three and `+ a_3x^3` joins the formula; beside it the condition, equal third derivatives at 0.<br>3. At "three times" [երեք անգամ] `x^3` with three arrows; the first step arrives with "three x squared" [երեք իքս քառակուսի], the second with "six x" [վեց իքս], then 6.<br>4. At "Six is three factorial" [Վեցը երեք ֆակտորիալն է] `6 = 3·2·1`, then `3!`.<br>5. At "The other terms" [Մյուս անդամները] what is left at 0 after k derivatives, three short lines: lower powers: 0; `a_kx^k`: `k!a_k`; higher powers: a factor x is left, so 0.<br>6. At "every coefficient" [ամեն գործակից] `a_k = f^{(k)}(0)/k!`, framed.<br>7. At "the Taylor polynomial" [Թեյլորի բազմանդամն է] `P_n(x) = f(0) + f'(0)/1!x + ... + f^{(n)}(0)/n!x^n` with its name; under it `P_n^{(k)}(0) = f^{(k)}(0)`, `0 <= k <= n`. | `a_3 = 0`, `6 = 3·2·1`, `3!`, `a_k = f^{(k)}(0)/k!`, `P_n^{(k)}(0) = f^{(k)}(0)`, `0 <= k <= n` |
| `peano` | And what does 'hug' mean? Let us divide the error by x squared and move x to zero. Only for the second parabola does the ratio go to zero, for the other two it does not. This is Peano's theorem: for degree n the error near zero is much smaller than x to the power n. But about a particular x the theorem says nothing. | 1. At "what does" [ի՞նչ է նշանակում] the top of the cosine with the ORANGE parabola only.<br>2. At "divide the error" [Սխալանքը բաժանենք] `r_2(x) = cos x - (1 - x^2/2)` in RED and the ratio `r_2(x)/x^2`.<br>3. At "move x to zero" [իքսը մոտեցնենք զրոյին] x runs from 0,5 to 0,1, the ratio runs along from ≈ 0,0103 to ≈ 0,0004; it stays positive.<br>4. At "Only for the second" [Միայն երկրորդ] `→ 0`; at "the other two" [մյուս երկուսի] the two other formulas, small, with their limits only: 1/2 and -1/4. No running numbers for them.<br>5. At "Peano's theorem" [Պեանոյի թեորեմն է] the frame `r_n(x)/x^n → 0` as x → 0, 'n is fixed', small 'theorem 6.1: derivatives up to order n at 0'.<br>6. At "about a particular x" [կոնկրետ իքսի] `r_n(1) = ?` in RED, on the graph the gap at x = 1 with a question mark. | ratio ≈ 0,0103 at x = 1/2, ≈ 0,0004 at x = 1/10; limits 0, 1/2, -1/4 |
| `sin_ask` | Back to the sine. At zero its value is zero, the first derivative is one, the second is zero, the third is minus one. The polynomial starts with x. Find the coefficient of x cubed and the value of the polynomial when x is one. Pause the video and compute. | 1. At "Back to the sine" [Վերադառնանք սինուսին] the task card with an empty table of four rows: sin x, cos x, -sin x, -cos x at x = 0.<br>2. At "its value is zero" [արժեքը զրո է] 0, at "the first derivative" [առաջին ածանցյալը] 1, at "the second is" [երկրորդը՝ զրո] 0, at "the third is" [երրորդը՝ մինուս] -1, each in its row.<br>3. At "starts with x" [սկսվում է իքսով] `P_3(x) = x + ?·x^3`.<br>4. At "the value of the polynomial" [բազմանդամի արժեքը, երբ] `P_3(1) = ?`.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **The rule with k! is not on the card:** recalling it is the task. | 0, 1, 0, -1; `P_3(x) = x + ?·x^3`, `P_3(1) = ?` |
| `sin_answer` | Five sixths. The coefficient is minus one over three factorial, that is, minus one sixth. If you got zero, you forgot the factorial, and if two thirds, you divided by three and not by three factorial. | 1. At "Five sixths" [Հինգ վեցերորդ] `P_3(1) = 5/6`.<br>2. At "The coefficient is" [Գործակիցը մինուս] the rule comes back, `a_3 = -1/3!`, and fills the hole: `P_3(x) = x - x^3/6`.<br>3. At "If you got zero" [Եթե ստացաք զրո] `1 - 1 = 0`, at "two thirds" [երկու երրորդ] `1 - 1/3 = 2/3`, both with an INK cross.<br>Between 2 and 3, in the graph: `P_3` in ORANGE, its point at x = 1 with the exact label 5/6. The gap to the sine is thinner than a line, so a round glass shows it enlarged; in the glass the RED gap carries a question mark.<br>4. At "not by three factorial" [ոչ թե երեք ֆակտորիալի] the rule with 3! swells. | `P_3(1) = 5/6`, `a_3 = -1/3!`, `P_3(x) = x - x^3/6`, `1 - 1 = 0`, `1 - 1/3 = 2/3` |
| `sin_run` | Let us go on. Degree one is the tangent. The flag shows up to where the error is less than one tenth; here it is to the left of one. Degree three already bends with the graph. The seventh hugs a whole wave. And with the thirteenth the flag is already to the right of five. | **The high point.** 1. At "Let us go on" [Շարունակենք] the plot grows to the whole width, x from -7 to 7, ticks at the whole numbers; 1 and 5 are labelled, because the voice names them.<br>2. At "Degree one is" [Առաջին աստիճանը] P_1 in ORANGE.<br>3. At "The flag shows" [Դրոշակը ցույց է տալիս] a flag at the first x > 0 where the error reaches 0,1, with a short RED gap of this length at it; a legend `\|r_n(x)\| < 0,1` with a small flag, for all degrees; from 0 to the flag a faint strip along the axis. Nothing behind the flag is shaded.<br>4. At "to the left of one" [մեկից ձախ է] the flag pulses at ≈ 0,85. **Hold.** (While the flag glides it carries no number; the numbers of the degrees that pass are not shown.)<br>5. At "Degree three already" [Երրորդ աստիճանն արդեն] P_3, the flag moves to ≈ 1,67; the line stays as a ghost. **Hold.** P_5 passes without a hold, its flag place stays as a tick.<br>6. At "The seventh hugs" [Յոթերորդը գրկում է] P_7, the flag a little beyond π, the wave from -π to π lights up. **Hold.** P_9 and P_11 pass, two ticks.<br>7. At "with the thirteenth" [տասներեքերորդի դեպքում] P_13, the flag beyond 5. **Then 4 s without words**, the whole fan stays in view. | `\|r_n(x)\| < 0,1`; flags ≈ 0,85; 1,67; 3,24; 5,55; ticks at 2,46; 4,02; 4,79 |
| `lagrange` | And how large is the error of our five sixths? It is called the remainder term. In Lagrange's form it resembles the next term of the polynomial, only the derivative is taken at some point c between zero and x. The point c we do not know. But if we know how large the derivative can be in absolute value on this segment, we have an upper bound for the error. | 1. At "our five sixths" [մեր հինգ վեցերորդի] the picture of `sin_answer` is back: the point 5/6, the RED gap with its question mark.<br>2. At "the remainder term" [մնացորդային անդամ] `r_n(x) = f(x) - P_n(x)` with this name under it.<br>3. At "In Lagrange's form" [Լագրանժի տեսքով] **first the condition:** 'f has derivatives up to order n + 1 in a neighbourhood that contains the segment from 0 to x'; on the number line this segment lights up.<br>4. At "the next term" [հաջորդ անդամին] the next term with the derivative at 0, as a ghost.<br>5. At "at some point c" [ինչ-որ ցե կետում] its 0 flips to c: `r_n(x) = f^{(n+1)}(c)/(n+1)!x^{n+1}`, before it 'there is a c'; the ends of the segment become hollow, one small hollow dot c with a question mark stands inside. **It does not wander:** the equality holds at some point, not at every one.<br>6. At "we do not know" [չգիտենք] the question mark pulses.<br>7. At "on this segment" [այդ հատվածում] the whole segment lights up, `\|f^{(n+1)}(t)\| <= M` for all t on it.<br>8. At "an upper bound" [սխալանքի վերին եզրը] `\|r_n(x)\| <= M\|x\|^{n+1}/(n+1)!`, framed. | `r_n(x) = f^{(n+1)}(c)/(n+1)!x^{n+1}`, `\|f^{(n+1)}(t)\| <= M`, `\|r_n(x)\| <= M\|x\|^{n+1}/(n+1)!` |
| `lagrange_sin` | All derivatives of the sine are at most one in absolute value. The term of degree four is zero, that is, our polynomial is also the one of degree four. So the error holds the fifth power of x. When x is one, the error is at most one over five factorial, one one-hundred-and-twentieth. | 1. At "All derivatives of the sine" [Սինուսի բոլոր ածանցյալները] ±sin, ±cos inside a strip between -1 and 1, `M = 1`.<br>2. At "The term of degree four" [Չորրորդ աստիճանի անդամը] `0·x^4` appears in the polynomial and fades.<br>3. At "is also the one of" [նաև չորրորդ աստիճանինն] `P_3 = P_4`, from it `r_3 = r_4`.<br>4. At "the fifth power" [հինգերորդ աստիճանն է] Lagrange with n = 4: `\|r_4(x)\| <= \|x\|^5/5!`.<br>5. At "When x is one" [Երբ իքսը մեկ է] `1/5! = 1/120`. After the last word the question mark on the gap gives way to `sin 1 - 5/6` ≈ 0,0081, beside it 1/120 ≈ 0,0083. | `M = 1`, `P_3 = P_4`, `r_3 = r_4`, `\|r_4(x)\| <= \|x\|^5/5!`, `1/5! = 1/120`; 0,0081; 0,0083 |
| `degree_ask` | Now you choose the degree. The error of sine of one must certainly be less than one millionth. What is the smallest degree that guarantees this? The factorials are on the screen. Pause the video and choose. | 1. At "Now you choose" [Հիմա դուք ընտրեք] the task card, on it `\|r_n(1)\| <= 1/(n+2)!` and, **from its first frame**, 'n is odd'.<br>2. At "one millionth" [մեկ միլիոներորդից] `< 1/1000000`.<br>3. At "the smallest degree" [ամենափոքր աստիճանը] `n = ?`.<br>4. At "The factorials" [Ֆակտորիալներն] the table 'factorials of the sine'.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `\|r_n(1)\| <= 1/(n+2)!`, `3! = 6`, `5! = 120`, `7! = 5040`, `9! = 362880`, `11! = 39916800` |
| `degree_answer` | The ninth. Perhaps you chose the eleventh, because among the sine's factorials the first above a million is that of eleven. But that belongs to the next term, and the degree is two less. The seventh does not guarantee it: nine factorial is less than a million. Five summands, and we have found sine of one, and the upper bound of the error we knew without the right answer. | 1. At "The ninth" [Իններորդը] `n = 9`.<br>2. At "the first above" [միլիոնից մեծ առաջինը] the row of 11! lights up.<br>3. At "two less" [երկուսով փոքր է] an arrow from 11 down to 9, `n + 2 = 11`.<br>4. At "The seventh" [Յոթերորդը դա չի] `P_7 = P_8`, `1/9! > 1/1000000`: 'does not guarantee it'.<br>5. At "Five summands" [Հինգ գումարելի] `P_9(1) = 1 - 1/3! + 1/5! - 1/7! + 1/9!`, then ≈ 0,8414710 on the display of the calculator of the hook.<br>6. At "the upper bound" [սխալանքի վերին եզրը] `1/11!` ≈ 2,5·10⁻⁸ with a check; only now, small, the true sin 1 ≈ 0,8414710. | `n = 9`, `n + 2 = 11`, `P_7 = P_8`, `1/9! > 1/1000000`; 0,8414710; 2,5·10⁻⁸ |
| `shift` | And sine of three? Starting from zero, an accuracy of one thousandth is guaranteed only from degree eleven on. But we may start from a nearer point, for example from pi. Then we take the derivatives at pi, and instead of x we write x minus pi. And the tangent is enough. | 1. At "sine of three" [սինուս երե՞քը] a mark at x = 3 on the sine, `sin 3 = ?`; then 'error' `< 1/1000`.<br>2. At "only from degree eleven" [միայն տասնմեկերորդ] the bounds: `3^11/11!` ≈ 0,0044 (degree 9, not enough), `3^13/13!` ≈ 0,0003 (degree 11).<br>3. At "from a nearer point" [ավելի մոտ կետից] the start dot leaves 0 and glides along the axis, at "from pi" [պի-ից] it stops at π; beside it `P_n(x) = Σ f^{(k)}(x_0)/k!(x - x_0)^k`.<br>4. At "the derivatives at pi" [ածանցյալները վերցնում ենք] a frame round `f^{(k)}(x_0)`, the values 0, -1, 0 at x₀ = π.<br>5. At "x minus pi" [իքս հանած պի] a frame round `x - x_0`.<br>6. At "the tangent is enough" [բավական է շոշափողը] `P_1 = P_2 = -(x - π)`, its line in ORANGE; **then** the bound `\|3 - π\|^3/3!` ≈ 0,0005; at 3 the line gives 0,1416, the sine is 0,1411. | `P_1 = P_2 = -(x - π)`; 0,0044; 0,0003; 0,1416; 0,1411; 0,0005 |
| `slip_ask` | Now find the slip. In the polynomial of the logarithm of one plus x there are no factorials, the denominators are one, two, three, four. My friend says: the denominators grow, the terms get smaller, so at one and a half, too, the more terms the better. In absolute value, compare the fourth term with the third. Pause the video and find the slip. | 1. At "find the slip" [գտեք սխալը] the heading 'Find the slip'.<br>2. At "the logarithm of one plus x" [Լոգարիթմ մեկ գումարած] `ln(1 + x)` and `P_4(x) = x - x^2/2 + x^3/3 - x^4/4`; small: `a_k = ±(k-1)!/k! = ±1/k`; the polynomial of the sine with its factorials for comparison, then frames round 2, 3, 4.<br>3. At "My friend says" [Ընկերս ասում է] a speech card with the claim, line by line.<br>4. At "at one and a half" [մեկուկես կետում էլ] `x = 3/2`.<br>5. At "compare the fourth term" [համեմատեք չորրորդ անդամը] `(3/2)^4/4` and `(3/2)^3/3`, not computed, a question mark between them.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No graph on the card**, neither of the logarithm nor of a polynomial. | `P_4(x) = x - x^2/2 + x^3/3 - x^4/4`, `x = 3/2`, `(3/2)^4/4`, `(3/2)^3/3` |
| `slip_why` | The fourth is larger. The numerator grows one and a half times, the denominator less, and so on. And the last term is the difference of two neighbouring polynomials. If they approached the logarithm, the difference would go to zero. So to the right of one the polynomials in the end do not approach the logarithm. The right value is a positive number less than one, and degree twenty gives about minus ninety-seven. | 1. At "The fourth is larger" [Չորրորդն ավելի մեծ է] the quotient of the two terms, `3/2·3/4 = 9/8`, more than 1; an INK cross on 'the terms get smaller'.<br>2. At "The numerator grows" [Համարիչը մեծանում է] 3/2 lights up, at "the denominator less" [հայտարարը՝ ավելի քիչ] 4/3; at "and so on" [և այդպես շարունակ] bars of the sizes of the terms from the third on, up to term 20: ≈ 166,3.<br>3. At "the last term is" [վերջին անդամը երկու] `P_n(x) - P_{n-1}(x) = (-1)^{n-1}x^n/n`; the bars make room for the values `P_n(3/2)`, n = 1 to 12, joined point by point, around the BLUE level ln 5/2: each step is the last term, and from the third on the steps grow.<br>4. At "would go to zero" [կձգտեր զրոյի] `→ 0`? with these steps beside it, an INK cross.<br>5. At "to the right of one" [մեկից աջ] **only now the graph:** the logarithm BLUE, a guide at x = 1, the polynomials of degree 5, 10, 20, cut at the frame; small: for x > 1 the quotient `x·n/(n+1)` goes to x.<br>6. At "The right value" [Ճիշտ արժեքը] ln 2,5 ≈ 0,916; at "degree twenty" [քսաներորդ աստիճանը] the table 5, 10, 20: 1,75; -2,40; -96,83. | `3/2·3/4 = 9/8`, `P_n(x) - P_{n-1}(x) = (-1)^{n-1}x^n/n`; 166,3; 0,916; 1,75; -2,40; -96,83 |
| `flat` | But looking only at the last term is not enough. Let us take e to the power minus one over x squared, and at zero, zero. There all its derivatives are zero. So all its polynomials are zero as well, while away from zero the function is not zero. The terms are zero, but the error does not change. It is the error itself that has to go to zero. | 1. At "looking only at the last term" [միայն վերջին անդամին նայելը] the line with the last term and the graph of the logarithm stay, the rest goes.<br>2. At "Let us take" [Վերցնենք] the formula of the function, both lines, and its BLUE graph from -2 to 2.<br>3. At "all its derivatives" [նրա բոլոր ածանցյալները] one line: for x ≠ 0 `f^{(k)}(x) = Q_k(1/x)e^{-1/x^2}`, Q_k a polynomial; so `f^{(k)}(0) = 0`; small 'proof: Musoyan, 9.5.2'. No zoom.<br>4. At "all its polynomials" [բոլոր բազմանդամներն էլ] the ORANGE line on the axis, `P_n(x) = 0`.<br>5. At "away from zero" [զրոյից դուրս] a guide at x = 1: `P_n(1) = 0`, `f(1) = 1/e` ≈ 0,368, the RED gap between them.<br>6. At "the error does not change" [սխալանքը չի փոխվում] 'degree n' runs 1, 10, 100, the gap stands still.<br>7. At "the error itself" [հենց սխալանքը] `P_n(x) → f(x)` exactly when `r_n(x) → 0`; small: x is fixed, n → ∞. | `f^{(k)}(0) = 0`, `P_n(x) = 0`, `P_n(1) = 0`, `f(1) = 1/e`; 0,368 |
| `task_ask` | The last problem. We have to compute cosine of one fifth with an error less than one ten-thousandth. What is the smallest degree that guarantees this? The data are on the screen. Pause the video and choose. | 1. At "The last problem" [Վերջին խնդիրը] the task card.<br>2. At "cosine of one fifth" [կոսինուս մեկ հինգերորդը] `cos(1/5)`, at "one ten-thousandth" [մեկ տասհազարերորդից] 'error' `< 1/10000`.<br>3. At "the smallest degree" [ամենափոքր աստիճանը] `n = ?`.<br>4. At "The data" [Տվյալներն] two rows: the derivatives of the cosine at 0 from order 0 on, 1, 0, -1, 0, 1, 0; and for x = 1/5 the sizes `x^2/2! = 1/50`, `x^3/3! = 1/750`, `x^4/4! = 1/15000`, `x^5/5! = 1/375000`. No parabola, nothing marked in the rows.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `cos(1/5)`, `1/10000`, `n = ?`, `x^2/2! = 1/50`, `x^3/3! = 1/750`, `x^4/4! = 1/15000`, `x^5/5! = 1/375000` |
| `task_answer` | The second: the very parabola of our first problem. The cosine has no term of degree three, so the error holds the fourth power, and it is at most one fifteen-thousandth. Degrees zero and one are too small: both give one. And the answer is one minus one fiftieth, ninety-eight hundredths. | 1. At "The second: the very" [Երկրորդը՝ հենց] `n = 2`; the picture of stop 1 returns with `1 - x^2/2`.<br>2. At "no term of degree three" [Երրորդ աստիճանի անդամ] the 0 of order 3 lights up in the row of derivatives: `P_2 = P_3`, so `r_2 = r_3`.<br>3. At "the fourth power" [չորրորդ աստիճանն է] `\|r_3(x)\| <= x^4/4!`; at "one fifteen-thousandth" [մեկ տասնհինգհազարերորդից] `1/15000 < 1/10000` with a check.<br>4. At "Degrees zero and one" [Զրոյական և առաջին] `P_0 = P_1 = 1`, the level line in the graph, and `1 - cos(1/5) >= 1/50 - 1/15000`, more than 1/10000, an INK cross.<br>5. At "one minus one fiftieth" [մեկ հանած մեկ հիսուներորդ] `1 - 1/50 = 0,98`; small, last: cos(1/5) ≈ 0,98007. | `n = 2`, `P_2 = P_3`, `r_2 = r_3`, `\|r_3(x)\| <= x^4/4!`, `1/15000 < 1/10000`, `P_0 = P_1 = 1`, `1 - cos(1/5) >= 1/50 - 1/15000`, `1 - 1/50 = 0,98`; 0,98007 |
| `takeaway` | Let us sum up. A coefficient is the derivative divided by the factorial. Peano says that near the point the error is very small. Lagrange gives the upper bound of the error, and with it we choose the degree. And for a fixed x the polynomials approach the value of the function exactly when the remainder term goes to zero. | The takeaway card (below); each line appears when it is named.<br>1. At "A coefficient is" [Գործակիցն ածանցյալն է] line 1.<br>2. At "Peano says" [Պեանոն ասում է] line 2.<br>3. At "Lagrange gives" [Լագրանժը տալիս է] line 3, `n = ?` pulses at "choose the degree" [ընտրում ենք աստիճանը].<br>4. At "for a fixed x" [ֆիքսված իքսի համար] line 4, framed. | none new |
| `closing` | A question to think about at home, write the answer in the comments. Here is a fraction whose numerator is one and whose denominator is one plus x squared. It is smooth everywhere. For which x do its polynomials approach the value of the function, and does the graph warn us about it in any way? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the takeaway card shrinks to the left and **stays there, small, until the last frame**.<br>2. At "Here is a fraction" [Ահա կոտորակ] the formula and its BLUE graph, which lights up at "smooth everywhere" [ամենուրեք ողորկ է]; no polynomial, no tick numbers on the x axis except 0.<br>3. At "For which x" [Ո՞ր իքսերի համար] a question mark under the graph; it stands still; small: the polynomials are those at `x_0 = 0`.<br>4. At "does the graph warn" [գրաֆիկն այդ մասին] the graph pulses. Held 2 s, unanswered, with 'write the answer in the comments'. | `1/(1 + x^2)`, `x_0 = 0` |

## The stops

Seconds are estimated from the text at 710 characters a minute; `check_numbers.py` prints them.

| # | beat | from the last stop | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|--------------------|-----------------------|---------------------------------------------|-------|
| 1 | `hug_ask` | 46 s (from the start) | **predicts** which of three parabolas hugs the cosine near 0 | **1 - x²**: "the second derivative is -1, so the coefficient is -1"; but x² brings a 2 of its own. **1 - x²/4**: a wider parabola stays closer far away (at 2,2 it really is the nearest of the three), but the question is about 0; at 1/2 it is already 0,06 away | 6 s |
| 2 | `sin_ask` | 117 s | **computes** the coefficient of x³ from the table and P_3(1) = 5/6 | **0** (coefficient -1, no factorial); **2/3** (-1/3, divided by 3 and not by 3!); 7/6 (sign lost: the third derivative is -1) | 8 s |
| 3 | `degree_ask` | 107 s | **chooses** the smallest degree for sin 1 with an error below a millionth: 9 | **11** (takes the number under the factorial for the degree, or the last term used for the error instead of the next one); **7** (1/9! ≈ 2,8 millionths taken for "about a millionth"; the true error, 2,7 millionths, is too large as well); 8 (forgets that n is odd: P_8 is P_7) | 8 s |
| 4 | `slip_ask` | 75 s | **finds the slip:** compares the fourth term with the third at 1,5 and uses it against the claim | "the fourth is smaller, 4 is more than 3": looks at the denominators only, the claim's own slip; "the signs alternate, so it settles": that needs terms that go to 0 | 8 s |
| 5 | `task_ask` | 73 s | **final task:** the smallest degree for cos(1/5) with an error below 1/10000: 2 | **3**: takes the third power for the next term, 1/750 is too large, goes one further; the idea needed is that the cosine has no x³. **4**: the same, but knows that only even degrees bring something new | 8 s |

What the next minute does with each answer: 1, the half becomes the rule with k!; 2, 5/6 stands on the graph, its error is asked for in
`lagrange` and bounded by 1/120 in `lagrange_sin`; 3, the degree finishes sin 1 and the same rule decides about sin 3; 4, 9/8 > 1 is
the reason why the polynomials do not settle; 5 closes the circle with stop 1 and gives the number 0,98.

`closing` asks a sixth question, without an answer.

## Takeaway card

1. `P_n^{(k)}(x_0) = f^{(k)}(x_0)` for k = 0, ..., n, so `a_k = f^{(k)}(x_0)/k!` (ORANGE);
2. Peano: `r_n(x)/(x - x_0)^n → 0` as x → x₀, n fixed: near the point;
3. Lagrange: `|r_n(x)| ≤ M|x - x_0|^{n+1}/(n+1)!`, where `|f^{(n+1)}(t)| ≤ M` for all t between x₀ and x: so we choose n (RED);
4. x fixed, n → ∞: `P_n(x) → f(x) ⇔ r_n(x) → 0` (framed).

## Final task (`task_ask`, `task_answer`)

cos(1/5), error below 1/10000. It is not the sine formula with new numbers: the student has to notice that the cosine has no x³, so
P_2 = P_3 and the remainder starts with x⁴. The bound is 1/(625·24) = 1/15000. Degrees 0 and 1 both give 1; their error is at least
1/50 - 1/15000, about 0,02. The number, 1 - 1/50 = 0,98, comes in the answer; the true value is 0,980067.

## Closing question (not answered in the video)

1/(1 + x²) at x₀ = 0. The answer is in `BRIEF.md` for us; it is never shown or said. In the build: no polynomial of this function, no
tick at the critical places, the question mark stands still. The logarithm fails beyond 1 for a visible reason (its graph falls to
minus infinity at -1); do not point at that wall in `slip_why`, it would lead straight to the closing question.

## Notes for the build

- The voice never says how a real calculator computes. Real ones use other polynomials or other methods; the hook only asks how to do
  it with two operations. The numbers 1/3!, 1/5!, ... are constants prepared in advance.
- The flags of `sin_run` are measured on a grid, not proved: always with ≈. The error is meant for x > 0; the left half is its mirror.
- `peano`: the running ratio is always written with ≈ and never as 0,000.
- `lagrange`: the condition stands before the equality; c is one point strictly inside, it does not move.
- `sin_answer` to `lagrange_sin`: the gap at x = 1 carries a question mark until the bound 1/120 is there; the true value would
  spoil the question of the hook. Write 5/6 exactly and sin 1 - 5/6 ≈ 0,0081; do not put 0,8415 and 0,8333 side by side, their
  difference would be 0,0082.
- `degree_answer`: P_9(1) and sin 1 both round to 0,8414710; with eight places they differ (0,84147101 and 0,84147098), so do not
  show more than seven.
- `slip_why`: never write or suggest that every new term makes it worse. At 1,01 the second term still helps (0,312 becomes 0,198),
  at 1,5 too, a little (0,584 becomes 0,541); from degree 2 on the error grows there. The statement is about n → ∞.
- Degree 20 of the logarithm leaves the frame shortly behind x = 1: cut it there and give the value only in the table.

### What answers the voice (round of 24 December: nothing stands still for long)

Things light up, swell or move at the word that names them; no new words, numbers or stops.

- `hook`: "the error is small" the tolerance, "the right answer" the display and the question mark.
- `hug_answer`: the point walks to 1/2; cosine and its number, second parabola and its number, then the two numbers together.
- `why`: "how sharply" the steep parabola, the cosine and the flat one, one after the other; at the values the graph they belong to.
- `peano`: "the error near zero" the numerator, and the RED gap runs towards 0 and closes; "the n-th power of x" the denominator.
- `sin_ask`: the start point and a short dashed line of slope 1; the line is gone before the task.
- `sin_run`: the flag starts at 0 and walks to 0,85 while the voice says "up to where".
- `lagrange_sin`: a thin copy of the sine slides through cos, -sin, -cos and never leaves the strip; then the zero term, P_3, the gap in the glass, 1/5!, 1/120.
- `degree_answer`: the factorials one after the other up to 11!; the bound at "belongs to the next term"; 9! at "nine factorial".
- `slip_ask`: x/1, x^2/2, x^3/3, x^4/4 on the right, one with each number, denominators INK; they swell at "the denominators grow"; the third and
  the fourth stay last, then the task takes their place. No graph.
- `flat`: the gap opens on the way out to x = 1; the polynomial lights up with each new degree.
- `takeaway`: the line that is spoken about is bright, the others are quiet; the three parts of the last line at their words.
- `closing`: the card becomes narrow and as tall as the frame allows, so that its formulas stay larger.

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook` | Բազմանդամ, որը գրկում է գրաֆիկը / 1 ռադիան / սխալանքը |
| stop 1 | Դադար տվեք և ընտրեք / Ո՞ր պարաբոլն է զրոյի մոտ գրկում գրաֆիկը |
| `why` | արժեքը / 1-ին ածանցյալը / 2-րդ ածանցյալը / 3-րդ ածանցյալը |
| `factorial` | Թեյլորի բազմանդամ / ավելի ցածր աստիճանները / ավելի բարձր աստիճանները |
| `peano` | Պեանո / n-ը ֆիքսված է / թեորեմ 6.1՝ զրո կետում գոյություն ունեն մինչև n-րդ կարգի ածանցյալներ |
| `sin_ask` | Դադար տվեք և հաշվեք |
| `lagrange` | մնացորդային անդամ / Լագրանժի տեսքը / 0-ից x հատվածը պարունակող շրջակայքում f-ն ունի մինչև (n+1)-րդ կարգի ածանցյալներ / հաջորդ անդամը / գոյություն ունի c |
| `degree_ask` | Դադար տվեք և ընտրեք / սինուսի ֆակտորիալները / n-ը կենտ է |
| `degree_answer` | չի երաշխավորում |
| `slip_ask` | Դադար տվեք և մտածեք / Գտեք սխալը / Հայտարարներն աճում են / Անդամները փոքրանում են / Որքան շատ անդամ, այնքան լավ |
| `flat` | Ապացույցը՝ Մուսոյան, 9.5.2 / x-ը ֆիքսված է, n → ∞ |
| `task_ask` | Վերջին խնդիրը / կոսինուսի ածանցյալները զրո կետում / ամենափոքր աստիճանը |
| takeaway card | Մինչև n-րդ կարգի ածանցյալները համընկնում են / Պեանո՝ կետի մոտ / Լագրանժ՝ վերին եզր, ընտրում ենք աստիճանը / Ֆիքսված x-ի համար |
| closing card | Մի հարց տանը մտածելու համար / Ո՞ր x-երի համար է P_n(x) → f(x) / Գրաֆիկը զգուշացնո՞ւմ է / Պատասխանը գրեք մեկնաբանություններում |

## Length

21 beats, 5778 Armenian characters: 8:08 of voice at 710 characters a minute, **8:46 with the 38 s of thinking time** (6 + 8 + 8 + 8 +
8), 8:58 with everything the scene adds without words: 4 s after `sin_run`, 2 s at the end, 1,6 s for the true error in `lagrange_sin`, short
reading holds in seven beats and the 0,3 s in which each ring goes. The holds inside `sin_run` lie under its words. If the voice comes out
slower than about 707 characters a minute, 9:00 is passed (the two finished standalone videos had 711 and 741); the first things to go: "The data are on the screen" and "The factorials are
on the screen", then the last sentence of `why`.

**Cut from version 1:** the wave sweep in `hook`, x⁴ in `factorial`, the comparison of 0,83 and 0,84 in `sin_answer`, "a sine or a cosine
with plus or minus" in `lagrange_sin` (on screen), x = 1/2 for the logarithm, the factorial against the powers in `slip_why`, the
zoom at 0 in `flat`, "Adding it is no longer necessary" in `task_answer`.

## Changes against the brief

1. **e^x at 1 is out** (story step 6). Stop 2 asks for P_3 of the sine and its value at 1 instead: 5/6 is used in the next minutes, the
   factorial is needed for it, and the video keeps one thread, sin 1. e is already computed this way in `monotone_e`.
2. **The final task is cos(1/5),** not sin(1/2) with degree 3. The brief's task was the formula of stop 3 with new numbers; this one
   needs the missing x³ term and brings back the parabola of stop 1. 1/3840 is therefore not in the video.
3. **Peano stands right after the general polynomial,** with the parabolas, and not beside Lagrange: it says what "hugs" means.
4. **The step to x₀ comes after stop 3** and has a reason: sin 3 to a thousandth takes degree 11 from 0 and only the tangent from π.
5. **"Find the slip" gives an argument, not only a claim:** "the denominators grow, so the terms get smaller". One comparison tests it.
6. The brief's Lagrange bound for the sine at 1 is right, but "the first factorial above a million is 11!" holds only among the odd
   ones (10! = 3628800). The voice says "among the sine's factorials", the table shows only these.
7. "Good only where the remainder goes to 0" became an exact statement: x fixed, n → ∞, P_n(x) → f(x) exactly when r_n(x) → 0.

**Left out for length:** e^x, the proofs of Peano's and Lagrange's form, |x| and x|x| (where the hypotheses fail), Cauchy's form, the
arctangent, a sixth stop "from which point would you start for sin 3?" (the tempting answer is 3 itself, where the value is the unknown
one). That stop would be a good task for a site page.
