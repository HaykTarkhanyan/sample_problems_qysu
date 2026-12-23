# A polynomial that hugs the graph: Taylor's formula (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_taylor.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; where it departs from the brief, see "Changes against the brief". Coordinates and sizes are decided in the build.

`check_numbers.py` computes every number shown or spoken, looks up every formula of the last column in the list of its beat,
checks that beats and anchors stand in both texts in the same order, measures the time between the stops and the length.

**Working title:** «Բազմանդամ, որը գրկում է գրաֆիկը» (A polynomial that hugs the graph). Other candidate: «Ինչպե՞ս գտնել սինուս
մեկը՝ միայն գումարելով և բազմապատկելով» (How to find sin 1 by adding and multiplying only).

**After the video the student can:**

1. say where the coefficients come from: all derivatives at the point agree, therefore f⁽ᵏ⁾(x₀)/k!;
2. choose the smallest degree that Lagrange's remainder guarantees for a given error, minding the terms that are 0;
3. say that more terms help only where the remainder goes to 0, and show a case where they do harm.

**Source:** V. Musoyan, *Mathematical analysis*, part 1: 4.6.1-4.6.5 (PDF pages 117-123; theorem 6.1 is Peano's remainder), the
function e^(-1/x²) in 9.5.2 (page 304). The three parabolas, sin 3 from π, the slip and both tasks are ours.

**One thread:** sin 1 is asked in the hook, gets 5/6 at stop 2, an error bound 1/120 in `lagrange_sin`, and its millionth at stop 3.
The parabola 1 - x²/2 of stop 1 comes back as the answer of the final task.

## Colours

The function (cos, sin, ln, e^(-1/x²)) is BLUE. The current polynomial, its formula and its coefficients are ORANGE; the ones
before it stay as MUTED ghosts. The error is RED everywhere: the gap between the graphs, r_n, the zone behind the mark. INK:
points, the point c, factorial tables, cards, checks and also the cross on a wrong answer, because RED is the error. MUTED: axes,
guides, ghosts.

## Fixed places on the screen

The plot on the left with both axes and tick values, a column on the right for formulas and numbers. In `sin_run` the plot takes
the whole width and its formula stands above it. The number line of c in `lagrange` lies under the plot. The start point x₀ is
always a filled INK dot on the x axis. One caption line at the bottom, usually empty. **A polynomial is cut where it leaves
the frame, never squeezed; no flat ends** (`window_range` in `scenes/taylor_formula.py` does it).

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian texts are listed below).

<!-- beats:ma_taylor -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Imagine that your calculator can only add and multiply. How do we find sine of one with an accuracy of one millionth? What these two operations compute are polynomials, so let us replace the sine by a polynomial. But by which one, and how do we know that the error is small if we do not know the right answer? | 1. At "Imagine" [Պատկերացրեք] a calculator, all keys dim except + and ×.<br>2. At "sine of one" [սինուս մեկը] `sin 1 = ?` on its display, small under it '1 ռադիան'.<br>3. At "one millionth" [մեկ միլիոներորդի] 'error' `< 1/1000000` in RED.<br>4. At "are polynomials" [հաշվվում են բազմանդամները] `a_0 + a_1x + a_2x^2 + a_3x^3`, the plus signs and the products pulse.<br>5. At "replace the sine" [սինուսը փոխարինենք] the graph of the sine; an ORANGE curve without a label bends along it, wave after wave (degrees 1 to 9 in about 2,5 s), then goes.<br>6. At "by which one" [ո՞ր մեկով] the coefficients turn into question marks.<br>7. At "how do we know" [որտեղի՞ց իմանանք] a RED gap with a question mark at x = 1. | `sin 1 = ?`, `1/1000000` |
| `hug_ask` | Let us start with the cosine. Near its top the graph looks like a parabola. Which parabola 'hugs' it best? First option: one minus x squared. Second: one minus half of x squared. Third: one minus a quarter of x squared. Pause the video and choose. | 1. At "start with the cosine" [Սկսենք կոսինուսից] axes and the graph of cos x from -2,2 to 2,2.<br>2. At "Near its top" [Գագաթի մոտ] a round frame about (0, 1), a gentle pulse.<br>3. At "Which parabola" [Ո՞ր պարաբոլն է] the question card 'Which parabola hugs the graph?'; **no parabola is drawn before the answer**.<br>4. At "First option" [Առաջին տարբերակ] `1 - x^2`.<br>5. At "Second: one" [Երկրորդ՝ մեկ] `1 - x^2/2`.<br>6. At "Third: one" [Երրորդ՝ մեկ] `1 - x^2/4`.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time (ring). | `1 - x^2`, `1 - x^2/2`, `1 - x^2/4` |
| `hug_answer` | The second one. The first comes down far too fast, the third far too slowly. When x is one half, the cosine is about eighty-eight hundredths. The second parabola gives almost the same number, the others do not. | 1. At "The second one" [Երկրորդը] the check on option b; its parabola is drawn in ORANGE and lies on the cosine.<br>2. At "The first comes down" [Առաջինը չափազանց] the first parabola, MUTED, the gap to the cosine RED.<br>3. At "the third far" [երրորդը՝ չափազանց] the third one, MUTED, its gap RED.<br>4. At "When x is one half" [Երբ իքսը մեկ երկրորդ է] the picture comes closer, a guide at x = 1/2, the value of the cosine.<br>5. At "The second parabola gives" [Երկրորդ պարաբոլը տալիս է] 0,875 in ORANGE.<br>6. At "the others do not" [մյուսները՝ ոչ] 0,75 and 0,9375, each with its RED gap. | cos(1/2) ≈ 0,8776; 0,875; 0,75; 0,9375 |
| `why` | Why the half? At zero all three parabolas have the same value and the same horizontal tangent as the cosine. The difference is the second derivative: how sharply the graph bends. For the cosine it is minus one, for x squared it is two, so we have to divide by two. If you had chosen the first one, this two is exactly what you forgot. | 1. At "Why the half" [Ինչո՞ւ կեսը] a frame round the 2 in the denominator.<br>2. At "the same value" [նույն արժեքը] a dot at (0, 1); on the right a small table, row `f(0)`: 1 for the cosine and for all three.<br>3. At "horizontal tangent" [հորիզոնական շոշափողը] the tangent y = 1, row `f'(0)`: 0 everywhere.<br>4. At "the second derivative" [երկրորդ ածանցյալը] row `f''(0)`, still empty.<br>5. At "For the cosine it is" [Կոսինուսինը] -1; at "for x squared" [իսկ իքս քառակուսունը] `(x^2)'' = 2`.<br>6. At "divide by two" [բաժանել երկուսի] the row fills: -2, -1, -1/2; the middle one gets the check.<br>7. At "chosen the first one" [ընտրել էիք առաջինը] the -2 against the -1, an INK cross. | `(x^2)'' = 2`; f''(0): -1 and -2, -1, -1/2 |
| `factorial` | So that the third derivative agrees too, we add a term of degree three. Let us differentiate x cubed three times: three x squared, six x, six. Six is three factorial. From the fourth power four factorial will remain, and so on. So every coefficient is the derivative of the same order at zero, divided by the factorial. This is the Taylor polynomial. | 1. At "the third derivative" [երրորդ ածանցյալն էլ] a new row `f'''(0)` in the table.<br>2. At "a term of degree three" [երրորդ աստիճանի անդամ] `+ a_3x^3` joins the polynomial.<br>3. At "three times" [երեք անգամ] `x^3` with three arrows; the first step arrives with "three x squared" [երեք իքս քառակուսի], the second with "six x" [վեց իքս], then 6.<br>4. At "Six is three factorial" [Վեցը երեք ֆակտորիալն է] `6 = 3·2·1`, then `3!`.<br>5. At "From the fourth power" [Չորրորդ աստիճանից] `x^4` with four arrows to `4!`; under it, small: at x = 0 all other terms are 0, `P^{(k)}(0) = k!a_k`.<br>6. At "every coefficient" [ամեն գործակից] `a_k = f^{(k)}(0)/k!`, framed.<br>7. At "the Taylor polynomial" [Թեյլորի բազմանդամն է] `P_n(x) = f(0) + f'(0)/1!x + ... + f^{(n)}(0)/n!x^n` with its name. | `6 = 3·2·1`, `3!`, `4!`, `P^{(k)}(0) = k!a_k`, `a_k = f^{(k)}(0)/k!` |
| `peano` | And what does 'hug' mean? Let us divide the error by x squared and move x to zero. Only for the second parabola does the ratio go to zero, for the other two it does not. This is Peano's theorem: near the point the error is much smaller than the highest power of x. But how large it is when x is one, the theorem does not say. | 1. At "what does" [ի՞նչ է նշանակում] the cosine with the three parabolas comes back, close to the top.<br>2. At "divide the error" [Սխալանքը բաժանենք] `r_n(x) = f(x) - P_n(x)` in RED, three ratios `r(x)/x^2` in a column, one per parabola.<br>3. At "move x to zero" [իքսը մոտեցնենք զրոյին] x runs from 0,5 to 0,1 and the ratios run along: 0,510 to 0,500; 0,010 to 0,000; -0,240 to -0,250.<br>4. At "Only for the second" [Միայն երկրորդ] the limit 0 in ORANGE, at "the other two" [մյուս երկուսի] the limits 1/2 and -1/4.<br>5. At "Peano's theorem" [Պեանոյի թեորեմն է] the frame `r_n(x)/x^n → 0`, `x → 0`, small 'theorem 6.1: n derivatives at the point'.<br>6. At "how large it is" [որքան է այն] `r_n(1) = ?` in RED. | ratios at x = 1/2: 0,510; 0,010; -0,240; at x = 1/10: 0,500; 0,000; -0,250; limits 1/2, 0, -1/4 |
| `sin_ask` | Back to the sine. At zero its value is zero, the first derivative is one, the second is zero, the third is minus one. Write down the polynomial of degree three and find its value when x is one. Pause the video and compute. | 1. At "Back to the sine" [Վերադառնանք սինուսին] the graph of the sine, on the right the column sin x, cos x, -sin x, -cos x.<br>2. At "its value is zero" [արժեքը զրո է] 0, at "the first derivative" [առաջին ածանցյալը] 1, at "the second is" [երկրորդը՝ զրո] 0, at "the third is" [երրորդը՝ մինուս] -1, each beside its row.<br>3. At "Write down" [Կազմեք] `P_3(x) = ?`; **the rule for the coefficients is not on the screen**, recalling the k! is the task.<br>4. At "its value when x" [նրա արժեքը, երբ իքսը] `P_3(1) = ?`.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | 0, 1, 0, -1; `P_3(1) = ?` |
| `sin_answer` | Five sixths. The polynomial is x minus x cubed over six. If you got zero, you forgot the factorial, and if two thirds, you divided by three and not by three factorial. Five sixths is about eighty-three hundredths, and sine of one about eighty-four. | 1. At "Five sixths" [Հինգ վեցերորդ] `P_3(1) = 5/6`.<br>2. At "The polynomial is" [Բազմանդամն է] the rule `a_k = f^{(k)}(0)/k!` comes back, from it `P_3(x) = x - x^3/6`; the curve is drawn in ORANGE.<br>3. At "If you got zero" [Եթե ստացաք զրո] `1 - 1 = 0`, at "two thirds" [երկու երրորդ] `1 - 1/3 = 2/3`, both with an INK cross.<br>4. At "Five sixths is about" [Հինգ վեցերորդը մոտ] the point on the polynomial at x = 1, 0,8333.<br>5. At "and sine of one" [սինուս մեկը՝ մոտ] the point on the sine, 0,8415, and the RED gap between them, 0,0081. | `P_3(x) = x - x^3/6`, `P_3(1) = 5/6`, `1 - 1 = 0`, `1 - 1/3 = 2/3`; 0,8333; 0,8415; 0,0081 |
| `sin_run` | Let us go on. Degree one is the tangent, degree three already bends with the graph, and so the polynomial hugs one wave, then the next. The mark shows up to where the error is less than one tenth. At first it is to the left of one, at degree thirteen already to the right of five. | **The high point.** 1. At "Let us go on" [Շարունակենք] the plot grows to the whole width, x from -7 to 7, ticks at the whole numbers; 1 and 5 are labelled, because the voice names them.<br>2. At "Degree one is" [Առաջին աստիճանը] P_1 in ORANGE.<br>3. At "degree three already" [երրորդն արդեն] P_3, the line stays as a ghost.<br>4. At "one wave" [մի ալիք] P_5, at "then the next" [հետո՝ հաջորդը] P_7; every older one a ghost.<br>5. At "The mark shows" [Նշանը ցույց է տալիս] a flag on the x axis with the number of the current degree; behind it the space between the graphs is RED until the polynomial leaves the frame. The four marks so far appear as ticks, then P_9 and P_11 with the flag moving right.<br>6. At "At first it is" [Սկզբում այն] the tick of degree 1 pulses.<br>7. At "at degree thirteen" [տասներեքերորդ աստիճանի] P_13, the flag beyond 5. **Then 4 s without words**, the whole fan stays in view. | marks ≈ 0,85; 1,67; 2,46; 3,24; 4,02; 4,79; 5,55 |
| `lagrange` | How large is the error when x is one? It is called the remainder term, and its Lagrange form looks like the next term of the polynomial; only the derivative is taken not at zero but at some point c between zero and x. The point c we do not know. But if we know how large this derivative can be in absolute value, we have an upper bound for the error. | 1. At "the error when x" [սխալանքը, երբ իքսը] the plot is back at the left, degree 3, the RED gap at x = 1.<br>2. At "the remainder term" [մնացորդային անդամ] `r_n(x) = f(x) - P_n(x)` with this name under it.<br>3. At "the next term" [հաջորդ անդամին] the next term with the derivative at 0, as a ghost.<br>4. At "at some point c" [ինչ-որ ցե կետում] its 0 flips to c: `r_n(x) = f^{(n+1)}(c)/(n+1)!x^{n+1}`; on the number line a hollow dot c wanders between 0 and x.<br>5. At "we do not know" [չգիտենք] a question mark at the wandering dot.<br>6. At "this derivative can be" [այդ ածանցյալը մոդուլով] `\|f^{(n+1)}(c)\| <= M`.<br>7. At "an upper bound" [սխալանքի վերին եզրը] `\|r_n(x)\| <= M\|x\|^{n+1}/(n+1)!`, framed; small: 'one derivative more, in a whole neighbourhood'. | `r_n(x) = f^{(n+1)}(c)/(n+1)!x^{n+1}`, `\|r_n(x)\| <= M\|x\|^{n+1}/(n+1)!` |
| `lagrange_sin` | All derivatives of the sine are a sine or a cosine, with plus or minus, so in absolute value they are at most one. The term of degree four is zero, so after the third the next one is the fifth. When x is one, the error is at most one over five factorial, that is, one one-hundred-and-twentieth. | 1. At "All derivatives of the sine" [Սինուսի բոլոր ածանցյալները] the column of the four derivatives.<br>2. At "at most one" [մեկից մեծ չեն] a strip between -1 and 1 round them, `M = 1`.<br>3. At "The term of degree four" [Չորրորդ աստիճանի անդամը] `0·x^4` appears in the polynomial and fades: `P_3 = P_4`.<br>4. At "the next one is" [հաջորդը հինգերորդն է] `\|sin x - P_n(x)\| <= \|x\|^{n+2}/(n+2)!`, small: 'n odd'.<br>5. At "When x is one" [Երբ իքսը մեկ է] `1/5! = 1/120`; under it without words the true error 0,0081, a little less than 0,0083. | `P_3 = P_4`, `1/5! = 1/120`; 0,0081; 0,0083 |
| `degree_ask` | Now you choose the degree. The error of sine of one must certainly be less than one millionth. What is the smallest degree that guarantees this? The factorials are on the screen. Pause the video and choose. | 1. At "Now you choose" [Հիմա դուք ընտրեք] the task card, on it `\|sin 1 - P_n(1)\| <= 1/(n+2)!`.<br>2. At "one millionth" [մեկ միլիոներորդից] `< 1/1000000`.<br>3. At "the smallest degree" [ամենափոքր աստիճանը] `n = ?`.<br>4. At "The factorials" [Ֆակտորիալներն] the table 'factorials of the sine'.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `3! = 6`, `5! = 120`, `7! = 5040`, `9! = 362880`, `11! = 39916800` |
| `degree_answer` | The ninth. Perhaps you chose the eleventh, because among the sine's factorials the first above a million is that of eleven. But that belongs to the next term, and the degree is two less. The seventh is not enough, because nine factorial is less than a million. Five summands, and we have found sine of one, and the upper bound of the error we knew without the right answer. | 1. At "The ninth" [Իններորդը] `n = 9`.<br>2. At "the first above" [միլիոնից մեծ առաջինը] the row of 11! lights up.<br>3. At "two less" [երկուսով փոքր է] an arrow from 11 down to 9, `n + 2 = 11`.<br>4. At "The seventh" [Յոթերորդը] `1/9!` ≈ 2,8·10⁻⁶, an INK cross.<br>5. At "Five summands" [Հինգ գումարելի] `P_9(1) = 1 - 1/3! + 1/5! - 1/7! + 1/9!`, then ≈ 0,8414710 on the display of the calculator of the hook.<br>6. At "the upper bound" [սխալանքի վերին եզրը] `1/11!` ≈ 2,5·10⁻⁸ with a check; only now, small, the true sin 1 ≈ 0,8414710. | `n = 9`, `n + 2 = 11`; 2,8·10⁻⁶; 0,8414710; 2,5·10⁻⁸ |
| `shift` | And sine of three? Starting from zero, an accuracy of one thousandth takes degree eleven. But we may start from a nearer point where we know the derivatives, for example from pi. There the tangent is enough. The formula is the same, only instead of x we write x minus x zero. | 1. At "sine of three" [սինուս երե՞քը] a mark at x = 3 on the sine.<br>2. At "takes degree eleven" [տասնմեկերորդ աստիճան] degree 9: `3^11/11!` ≈ 0,0044 (not enough), degree 11: `3^13/13!` ≈ 0,0003.<br>3. At "from a nearer point" [ավելի մոտ կետից] the start dot leaves 0 and glides along the axis, at "from pi" [պի-ից] it stops at π; the values 0, -1, 0 of sine, first and second derivative there.<br>4. At "the tangent is enough" [բավական է շոշափողը] the line `-(x - π)` in ORANGE; at 3 it gives 0,1416, the sine 0,1411; `(π - 3)^3/3!` ≈ 0,0005.<br>5. At "The formula is the same" [Բանաձևը նույնն է] `P_n(x)` at 0; at "x minus x zero" [իքս հանած իքս զրո] every 0 becomes x₀ and every x becomes x - x₀, in one move with the dot. | 0,0044; 0,0003; 0,1416; 0,1411; 0,0005 |
| `slip_ask` | Now find the slip. In the polynomial of the logarithm of one plus x there are no factorials, the denominators are one, two, three, four. When x is one half, it gives a good approximation. My friend says: the denominators grow, the terms get smaller, so at one and a half, too, the more terms the better. Where is the slip? Pause the video and compute the first four terms. | 1. At "find the slip" [գտեք սխալը] the heading 'Find the slip'.<br>2. At "the logarithm of one plus x" [Լոգարիթմ մեկ գումարած] the graph of ln(1 + x) and `P_4(x) = x - x^2/2 + x^3/3 - x^4/4`; small: `a_k = ±(k-1)!/k! = ±1/k`.<br>3. At "When x is one half" [Երբ իքսը մեկ երկրորդ է] degree 5 gives 0,4073, the logarithm 0,4055. The polynomials are drawn up to x = 1 only; to the right of it a curtain.<br>4. At "My friend says" [Ընկերս ասում է] a speech card with the claim, line by line.<br>5. At "at one and a half" [մեկուկես կետում էլ] a mark at x = 1,5 in front of the curtain.<br>6. At "Where is the slip" [Որտե՞ղ է սխալը] the card with four boxes for the terms at 1,5, the first one filled: 1,5.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `P_4(x) = x - x^2/2 + x^3/3 - x^4/4`; 0,4073; 0,4055; 1,5 |
| `slip_why` | The numerators grow too, and faster. The second and the third are equal in absolute value, the fourth is already larger, and so on. That is why to the right of one the polynomials move away from the graph. The right value is about ninety-two hundredths, and degree twenty gives about minus ninety-seven. With the sine the factorial helped: in the end it beats the powers of any number. | 1. At "The numerators grow" [Համարիչներն էլ են աճում] the powers of 1,5 light up in the four terms.<br>2. At "The second and the third" [Երկրորդն ու երրորդը] 1,125 and 1,125, at "the fourth" [չորրորդն արդեն] 1,266; then a row of growing bars up to term 20: 166,3; an INK cross on 'the terms get smaller'.<br>3. At "to the right of one" [մեկից աջ] the curtain opens: degrees 5, 10, 20 turn away behind x = 1, the RED zone.<br>4. At "The right value" [Ճիշտ արժեքը] ln 2,5 ≈ 0,916; at "degree twenty" [քսաներորդ աստիճանը] the table: 1,75; -2,40; -96,83.<br>5. At "the factorial helped" [օգնում էր ֆակտորիալը] side by side `x^n/n! → 0` and, for x > 1, `x^n/n → ∞`. | 1,125; 1,125; 1,266; 166,3; 0,916; 1,75; -2,40; -96,83 |
| `flat` | But looking only at the terms is not enough. Let us take e to the power minus one over x squared, and at zero, zero. There the function is so flat that all its derivatives are zero. So all its polynomials are zero as well, and the function itself is not. No degree will make the error smaller. Thus more terms help only where the error goes to zero. | 1. At "looking only at the terms" [միայն անդամներին նայելը] the picture of the logarithm goes.<br>2. At "Let us take" [Վերցնենք] the formula of the function, both lines, and its BLUE graph, flat at 0.<br>3. At "so flat" [այնքան հարթ է] the picture comes closer to 0, the graph does not leave the axis: at 0,3 it is about 0,000015.<br>4. At "all its derivatives" [նրա բոլոր ածանցյալները] `f^{(k)}(0) = 0`, small 'proof: Musoyan, 9.5.2'.<br>5. At "all its polynomials" [բոլոր բազմանդամներն էլ] the ORANGE line lies on the axis, `P_n(x) = 0`; the degree counts 1, 10, 100, the line does not move.<br>6. At "No degree" [Ոչ մի աստիճան] the RED gap at x = 1: 0,368.<br>7. At "more terms help" [ավելի շատ անդամն օգնում է] `r_n(x) → 0` as n → ∞, framed. | `f^{(k)}(0) = 0`, `P_n(x) = 0`; 0,000015; 0,368 |
| `task_ask` | The last problem. Compute cosine of one fifth with an error less than one ten-thousandth. What is the smallest degree that guarantees this, and which number comes out? Pause the video and solve it. | 1. At "The last problem" [Վերջին խնդիրը] the task card.<br>2. At "cosine of one fifth" [կոսինուս մեկ հինգերորդը] `cos(1/5)`, at "one ten-thousandth" [մեկ տասհազարերորդից] 'error' `< 1/10000`.<br>3. At "the smallest degree" [ամենափոքր աստիճանը] `n = ?`, at "which number" [ի՞նչ թիվ] `P_n(1/5) = ?`. No parabola and no hint on screen.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `cos(1/5)`, `1/10000`, `n = ?` |
| `task_answer` | Degree two: the very parabola of our first problem. The cosine has no term of degree three, the next one is the fourth: the fourth power of one fifth divided by four factorial, one fifteen-thousandth. Adding it is no longer necessary. And the number is ninety-eight hundredths. | 1. At "Degree two" [Երկրորդ աստիճանը] `n = 2`; at "the very parabola" [հենց մեր առաջին] the picture of stop 1 returns with `1 - x^2/2`.<br>2. At "no term of degree three" [Երրորդ աստիճանի անդամ] `0·x^3` appears and fades, `P_2 = P_3`; beside it, crossed out in INK, the bound with the third power, `(1/5)^3/3! = 1/750`.<br>3. At "the next one is the fourth" [հաջորդը չորրորդն է] `\|cos x - P_2(x)\| <= x^4/4!`.<br>4. At "the fourth power of one fifth" [մեկ հինգերորդի չորրորդ] `(1/5)^4/4! = 1/15000`, then `1/15000 < 1/10000` with a check.<br>5. At "Adding it" [Այն ավելացնելն] `+ x^4/24` slides in and out.<br>6. At "the number is" [Իսկ թիվն է] `1 - 1/50 = 0,98`; small, last: cos(1/5) ≈ 0,98007. | `n = 2`, `P_2 = P_3`, `(1/5)^3/3! = 1/750`, `(1/5)^4/4! = 1/15000`, `1/15000 < 1/10000`, `1 - 1/50 = 0,98`; 0,98007 |
| `takeaway` | Let us sum up. A coefficient is the derivative divided by the factorial. Peano says that near the point the error is very small. Lagrange gives the upper bound of the error, and with it we choose the degree. And more terms help only where the remainder term goes to zero. | The takeaway card (below); each line appears when it is named.<br>1. At "A coefficient is" [Գործակիցն ածանցյալն է] line 1.<br>2. At "Peano says" [Պեանոն ասում է] line 2.<br>3. At "Lagrange gives" [Լագրանժը տալիս է] line 3, `n = ?` pulses at "choose the degree" [ընտրում ենք աստիճանը].<br>4. At "more terms help" [ավելի շատ անդամն օգնում է] line 4, framed. | none new |
| `closing` | A question to think about at home, write the answer in the comments. The function one over one plus x squared is smooth everywhere. Beyond which x do its polynomials stop helping, and does the graph warn us about it in any way? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the takeaway card shrinks to the left and stays readable.<br>2. At "The function one over" [Մեկ բաժանած մեկ] the formula and its BLUE graph; no polynomial, no mark, no tick numbers on the x axis except 0.<br>3. At "Beyond which x" [Ո՞ր իքսից հետո] a question mark glides along the x axis and does not stop anywhere; small: the polynomials are those at `x_0 = 0`.<br>4. At "does the graph warn" [գրաֆիկն այդ մասին] the graph pulses. Held 2 s, unanswered, with 'write the answer in the comments'. | `1/(1 + x^2)`, `x_0 = 0` |

## The stops

Seconds are estimated from the text at 710 characters a minute; `check_numbers.py` prints them.

| # | beat | from the last stop | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|--------------------|-----------------------|---------------------------------------------|-------|
| 1 | `hug_ask` | 45 s (from the start) | **predicts** which of three parabolas hugs the cosine | **1 - x²**: "the second derivative is -1, so the coefficient is -1"; but x² brings a 2 of its own. **1 - x²/4**: a wider parabola seems to stay close for longer; at 1/2 it is already 0,06 away | 6 s |
| 2 | `sin_ask` | 115 s | **computes** P_3 of the sine and its value at 1: 5/6 | **0** (x - x³, no factorial); **2/3** (x - x³/3, divided by 3 and not by 3!); 7/6 (sign lost: the third derivative is -1) | 8 s |
| 3 | `degree_ask` | 114 s | **chooses** the smallest degree for sin 1 with an error below a millionth: 9 | **11** (takes the number under the factorial for the degree, or the last term used for the error instead of the next one); **7** (1/9! ≈ 2,8 millionths taken for "about a millionth"; the true error, 2,7 millionths, is too large as well) | 8 s |
| 4 | `slip_ask` | 78 s | **finds the slip** by computing terms 2, 3, 4 at x = 1,5 | "no slip, 1/k goes to 0": true for the denominators, but the terms are 1,5^k/k; "the signs alternate, so it settles": that needs terms that go to 0 | 8 s |
| 5 | `task_ask` | 76 s | **final task:** cos(1/5) with an error below 1/10000: which degree, which number; answer 2 and 0,98 | **4**: takes the third power for the next term, gets 1/750, too large, and adds a term; the idea needed is that the cosine has no x³. **3**: right number, but not the smallest degree | 8 s |

What the next minute does with each answer: 1, the half becomes the rule with k!; 2, 5/6 is the number whose error is bounded by
1/120; 3, the degree finishes sin 1 and the same rule decides about sin 3; 4, "the terms must go to 0" is corrected to "the remainder
must go to 0" in `flat`; 5 closes the circle with stop 1.

`closing` asks a sixth question, without an answer.

## Takeaway card

1. `a_k = f^{(k)}(x_0)/k!`: all derivatives at x₀ agree (ORANGE);
2. Peano: `r_n(x)/(x - x_0)^n → 0` as x → x₀: near the point;
3. Lagrange: `|r_n(x)| ≤ M|x - x_0|^{n+1}/(n+1)!`: a number, so we choose n (RED);
4. more terms help only where `r_n(x) → 0` as n → ∞ (framed).

In line 3, M is the largest |f⁽ⁿ⁺¹⁾| between x₀ and x.

## Final task (`task_ask`, `task_answer`)

cos(1/5), error below 1/10000. It is not the sine formula with new numbers: the student has to notice that the cosine has no x³, so
P_2 = P_3 and the remainder starts with x⁴. The bound is 1/(625·24) = 1/15000, the number 1 - 1/50 = 0,98, the true value 0,980067. The
smallest degree is really 2: degrees 0 and 1 give 1, and their error is about 0,02.

## Closing question (not answered in the video)

1/(1 + x²) at x₀ = 0. The answer is in `BRIEF.md` for us; it is never shown or said. In the build: no polynomial of this function,
no tick at the critical place, and the question mark does not slow down there. The logarithm turning away at 1 is a different
function with a visible reason (its graph falls to minus infinity at -1); do not point at that wall in `slip_why`, it would lead
straight to the closing question.

## Notes for the build

- The voice never says how a real calculator computes. Real ones use other polynomials or other methods; the hook only asks how to do
  it with two operations. The numbers 1/3!, 1/5!, ... are constants prepared in advance.
- The marks of `sin_run` are measured on a grid, not proved: always with ≈.
- Peano's row in `peano` shows ratios rounded to three places; the zero at x = 0,1 is 0,0004 before rounding. Do not write "= 0".
- `lagrange`: c lies strictly between 0 and x; the dot never touches either end.
- `degree_answer`: P_9(1) and sin 1 both round to 0,8414710; with eight places they differ (0,84147101 and 0,84147098), so do not
  show more than seven.
- `slip_ask`: a polynomial must not be visible to the right of 1 before the answer. `sin_ask`: neither the rule with k! nor P_3.
- Degree 20 of the logarithm leaves the frame shortly behind x = 1: cut it there and give the value only in the table.

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook` | 1 ռադիան / սխալանքը |
| question card 1 | Դադար տվեք և ընտրեք / Ո՞ր պարաբոլն է գրկում գրաֆիկը |
| `why` | արժեքը / 1-ին ածանցյալը / 2-րդ ածանցյալը |
| `factorial` | Թեյլորի բազմանդամ |
| `peano` | Պեանո / թեորեմ 6.1՝ կետում գոյություն ունեն մինչև n-րդ կարգի ածանցյալներ |
| `sin_ask` | Դադար տվեք և հաշվեք |
| `lagrange` | մնացորդային անդամ / Լագրանժի տեսքը / հաջորդ անդամը / Պետք է ևս մեկ ածանցյալ՝ ամբողջ շրջակայքում |
| `degree_ask` | Ընտրեք աստիճանը / սինուսի ֆակտորիալները / n-ը կենտ է |
| `slip_ask` | Գտեք սխալը / Հայտարարներն աճում են / Անդամները փոքրանում են / Որքան շատ անդամ, այնքան լավ |
| `flat` | Ապացույցը՝ Մուսոյան, 9.5.2 |
| `task_ask` | Վերջին խնդիրը / ամենափոքր աստիճանը / թիվը |
| takeaway card | Բոլոր ածանցյալները համընկնում են / Պեանո՝ կետի մոտ / Լագրանժ՝ վերին եզր, ընտրում ենք աստիճանը / Ավելի շատ անդամն օգնում է միայն այստեղ |
| closing card | Մի հարց տանը մտածելու համար / Պատասխանը գրեք մեկնաբանություններում |

## Length

21 beats, 5773 Armenian characters: 8:08 of voice at 710 characters a minute, **8:46 with the 38 s of thinking time** (6 + 8 + 8 + 8 +
8), 8:52 with the two silent holds (4 s after `sin_run`, 2 s at the end). If the voice comes out slower, the first things to go: the
sentence "Adding it is no longer necessary" in `task_answer`, then "From the fourth power four factorial will remain, and so on" in `factorial`.

## Changes against the brief

1. **e^x at 1 is out** (story step 6). Stop 2 asks for P_3 of the sine and its value at 1 instead: 5/6 is used in the next minute, the
   factorial is needed for it, and the video keeps one thread, sin 1. e is already computed this way in `monotone_e`.
2. **The final task is cos(1/5),** not sin(1/2) with degree 3. The brief's task was the formula of stop 3 with new numbers; this one
   needs the missing x³ term and brings back the parabola of stop 1. 1/3840 is therefore not in the video.
3. **Peano stands right after the general polynomial,** with the three parabolas, and not beside Lagrange: it says what "hugs"
   means. Beside Lagrange it would also stretch the way from stop 2 to stop 3 to about 2:20.
4. **The step to x₀ comes after stop 3** and has a reason: sin 3 to a thousandth takes degree 11 from 0 and only the tangent from π.
5. **"Find the slip" gives an argument, not only a claim:** "the denominators grow, so the terms get smaller". The student can test it
   with three small numbers.
6. The brief's Lagrange bound for the sine at 1 is right, but "the first factorial above a million is 11!" holds only among the odd
   ones (10! = 3628800). The voice says "of the sine's factorials", the table shows only these.

**Left out for length:** e^x, the proofs of Peano's and Lagrange's form, |x| and x|x| (where the hypotheses fail), Cauchy's form, the
arctangent, a sixth stop "from which point would you start for sin 3?" (the tempting answer is 3 itself, where the value is the unknown
one). That stop would be a good task for a site page.
