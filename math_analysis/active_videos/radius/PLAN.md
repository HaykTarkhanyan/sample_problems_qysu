# The wall that the graph does not show: radius of convergence (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_radius.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what was changed against the brief is listed at the end. Not reviewed yet. Coordinates and sizes are decided in the build.

`check_numbers.py` computes every number shown or spoken, looks up every formula of the last column in the list of its beat,
checks that beats and anchors stand in both texts in the same order, tests the pauses, measures the time between the stops and the length.

**Working title:** «Պատը, որը գրաֆիկի վրա չի երևում» (The wall that the graph does not show). Other candidate: «Ո՞րն է
զուգամիտության շառավղի գաղտնիքը» (What is the secret of the radius of convergence?).

**After the video the student can:**

1. say why a power series converges in an interval that is symmetric about its centre: the size of a term depends only on the
   distance to the centre, so the region is a disc;
2. find the radius for a fraction as the distance from the centre to the nearest singular point, also when that point is not real;
3. not confuse "smooth" with "equal to its Taylor series": smoothness gives the polynomials, the remainder term decides.

**Source:** V. Musoyan, *Mathematical analysis*, part 1: 9.5.1-9.5.2 (PDF pages 297-299: theorem 5.1, the ends of the interval, theorem
5.2) and 9.8 (324-326: complex numbers and series). The book has no picture there and no example with a complex singular point; the
fraction, the three sentences of the friend, the moved centre and the final task are ours.

**One thread:** x = 2. There the polynomials fail at stop 1 (-51 instead of 1/5); the friend tries to explain it at stop 2; with the centre
at 1 the same point lies inside and the same degree gives 0,188 (`centre_answer`); in the final task 2 is inside, 2,5 is not.

**It follows `ma_taylor`** and answers its closing question. From there come the words (polynomial, degree, error, remainder term, "hugs",
"smooth"), the BLUE graph with ORANGE polynomials, the flag at error 0,1, the index n as degree. The first two sentences of `hook` are all a
viewer needs who has not seen it.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the function and its graph; the disc and its shadow on the axis, thick: where the polynomials reach the function |
| ORANGE | the current polynomial, its values and its terms; earlier polynomials stay as MUTED ghosts |
| RED | the singular points; the error (gap, error columns); the two dashed lines of `jump` |
| INK | the centre (filled dot), z, the point x = 2 on the axis, right triangles, words, formulas, checks and crosses |
| MUTED | axes, grid of the plane, guides, ghosts |

A cross on a wrong answer is INK, as in `ma_taylor`, because RED is taken.

## Fixed places on the screen

- **Until `rest`:** the plot on the left (about 60 % of the width), formulas and numbers in the column on the right. In `hook` and `jump` the
  plot has the whole width.
- **From `plane` on two pictures stand exactly over each other on the left:** above the complex plane, below it the graph, **with the same
  horizontal scale and the same zero**, so that the shadow of the disc ends exactly over the places where the polynomials jump off.
  Budget: 1,25 units per 1; the plane shows -1,55 to 1,55 upwards (3,9 units), the graph below is 2,2 units high; √2 fits (3,54 units). Two
  thin MUTED guides may connect the ends of the shadow with the graph.
- The right column holds at most one block. Pause sign and ring at the place and in the size of all videos of the series
  (`task_ask` in `scenes/skew_lines_narrated.py`). One caption line at the bottom, usually empty.
- The centre is always a filled INK dot on the axis. **A polynomial is cut where it leaves the frame, never squeezed.**

**The stops, the same in all videos of the series:** the pause sign comes with the words "Pause the video"; the ring starts after the last
syllable of the beat and runs for the full thinking time; the data of the task stand on the screen, nothing that gives the answer away.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian texts are listed below). P_n is the polynomial of degree n; this
fraction has only even powers, so P_{2n} = P_{2n+1} and only even degrees are drawn.

<!-- beats:ma_radius -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | This is the sine with its Taylor polynomials. At zero the derivatives agree. When the degree grows, the polynomial hugs a longer and longer part of the graph, and there is no end to it. And here is a calmer graph: a fraction whose numerator is one and whose denominator is one plus x squared. How far will its polynomials reach? | 1. At "This is the sine" [Սա սինուսն է] the title; the sine BLUE over the whole width, the tangent at 0 ORANGE.<br>2. At "the derivatives agree" [ածանցյալները համընկնում են] the dot at 0 pulses; 'P_n: Taylor polynomial of degree n' and one line `P_n^{(k)}(0) = f^{(k)}(0)`, `0 <= k <= n`.<br>3. At "When the degree grows" [Աստիճանը մեծացնելիս] the degrees 3, 7, 13, each hugging farther, the old ones as ghosts.<br>4. At "a calmer graph" [ավելի հանգիստ գրաֆիկ] the sine glides away with its polynomials, the graph of the fraction is drawn from -3 to 3.<br>5. At "whose numerator" [որի համարիչը] `f(x) = 1/(1 + x^2)`.<br>6. At "How far" [Մինչև ո՞ւր] a question mark beside the formula. **No polynomial of this function yet, no mark at 1 or -1.** | `P_n^{(k)}(0) = f^{(k)}(0)`, `0 <= k <= n`, `f(x) = 1/(1 + x^2)` |
| `polys` | They begin with one, and each next term is the one before times minus x squared. Why, we shall see a little later. Let us test them at one half. The right value is eighty hundredths. The polynomials give one, seventy-five hundredths, about eighty-one, about eighty. The error shrinks fast. | 1. At "They begin with one" [Դրանք սկսվում են մեկով] `P_0(x) = 1` on the right; the next lines `P_2(x) = 1 - x^2`, `P_4(x) = 1 - x^2 + x^4`, `P_6(x) = 1 - x^2 + x^4 - x^6` grow term by term.<br>2. At "times minus x squared" [բազմապատկած մինուս] an arrow from term to term with `·(-x^2)`.<br>3. At "a little later" [քիչ հետո] a small note 'Why? Soon'.<br>4. At "at one half" [մեկ երկրորդ կետում] a round glass over the graph at x = 1/2; the polynomials are drawn **only inside the glass**, which ends before 0,7.<br>5. At "The right value" [Ճիշտ արժեքն] `f(1/2) = 4/5 = 0,8`, a BLUE dot.<br>6. At "give one" [տալիս են մեկ] beside the four lines their values, one after the other, and their ORANGE dots in the glass: 1; 0,75; 0,8125; ≈ 0,797.<br>7. At "The error shrinks" [Սխալանքն արագ] the RED column of the errors: 0,2; 0,05; 0,0125; ≈ 0,003. | `P_0(x) = 1`, `P_2(x) = 1 - x^2`, `P_4(x) = 1 - x^2 + x^4`, `P_6(x) = 1 - x^2 + x^4 - x^6`, `·(-x^2)`, `f(1/2) = 4/5 = 0,8`; 0,75; 0,8125; 0,797; errors 0,2; 0,05; 0,0125; 0,003 |
| `two_ask` | Now let x be two. The right value is one fifth. What will happen to the error when we raise the degree? First option: it will go to zero, as with the sine. Second: it will hardly change, because the graph is calm here. Third: it will grow. Pause the video and choose. | 1. At "let x be two" [իքսը հավասար երկուսի] the glass goes away together with the polynomials in it; an INK dot at 2 on the axis, a guide up to the graph.<br>2. At "one fifth" [մեկ հինգերորդ] `f(2) = 1/5`, a BLUE dot on the graph.<br>3. At "What will happen" [Ի՞նչ կլինի] the question 'The error at x = 2 when the degree grows'.<br>4. At "First option" [Առաջին տարբերակ] '1. goes to 0'.<br>5. At "Second: it" [Երկրորդ՝ գրեթե] '2. hardly changes'.<br>6. At "Third: it" [Երրորդ՝ կաճի] '3. grows'.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. **On the plot only the BLUE graph; the column with the values at 1/2 is gone, the four formulas stay small.** | `f(2) = 1/5` |
| `two_answer` | The third. The polynomials give one, minus three, thirteen, minus fifty-one. At one half the error became four times smaller at every step, here it becomes four times larger. If you chose the first, you trusted the sine, if the second, the look of the graph. | 1. At "The third" [Երրորդը] the check on option 3.<br>2. At "give one" [տալիս են մեկ] beside the formulas `P_0(2) = 1`, `P_2(2) = 1 - 4 = -3`, `P_4(2) = -3 + 16 = 13`, `P_6(2) = 13 - 64 = -51`, each with its number in the voice; on the guide at 2 a point leaves the frame downwards, upwards, downwards.<br>3. At "At one half" [Մեկ երկրորդ կետում] the errors at 1/2 come back: 0,2; 0,05; 0,0125, between them `:4`.<br>4. At "here it becomes" [այստեղ չորս անգամ] the errors at 2 beside them: 0,8; 3,2; 12,8; 51,2, between them `·4`.<br>5. At "chose the first" [ընտրեց առաջինը] an INK cross on option 1, a small wave beside it; at "if the second" [ով երկրորդը] one on option 2, the graph near 2 pulses. | `P_0(2) = 1`, `P_2(2) = 1 - 4 = -3`, `P_4(2) = -3 + 16 = 13`, `P_6(2) = 13 - 64 = -51`, `:4`, `·4`; 0,2; 0,05; 0,0125; 0,8; 3,2; 12,8; 51,2 |
| `jump` | Let us look at the whole graph. The flag shows where the error reaches one tenth. When the degree grows, it comes closer to one but never passes it. On the left it is the same, near minus one. As if a wall stood here. But on the graph it is not to be seen. | 1. At "the whole graph" [ամբողջ գրաֆիկին] the plot grows to the whole width, x from -2,6 to 2,6, ticks at the whole numbers; P_2 in ORANGE.<br>2. At "The flag shows" [Դրոշակը ցույց է] a flag at the first x > 0 where the error reaches 0,1, with a short RED gap at it; legend 'error' `\|f(x) - P_n(x)\| < 0,1` with a small flag. The flag carries no number.<br>3. At "When the degree grows" [Աստիճանը մեծացնելիս] the degrees 6, 14, 30; the flag moves a shorter way each time: ≈ 0,61; 0,80; 0,90; 0,95.<br>4. At "On the left" [Ձախում նույնն է] the mirror flag.<br>5. At "a wall stood" [այստեղ պատ կա] two dashed RED lines at -1 and 1, all polynomials hit them from inside and leave the frame.<br>6. At "on the graph" [գրաֆիկի վրա այն] the polynomials turn into ghosts; the BLUE graph lights up and runs through both lines without a trace. **Then 2,5 s without words.** | `\|f(x) - P_n(x)\| < 0,1`; flags at ≈ 0,61; 0,80; 0,90; 0,95 |
| `slip_ask` | My friend explains this in three sentences. First: if a function is smooth everywhere, the polynomials go to its value everywhere. Second: at two they do not. Third: so at some point the function is not smooth. With which sentence does the mistake begin? Pause the video and find it. | 1. At "in three sentences" [երեք նախադասությամբ] the plot returns to the left; a speech card with three empty lines.<br>2. At "First: if" [Առաջին՝ եթե] line 1; under the card, small, 'smooth = has derivatives of every order'.<br>3. At "Second: at two" [Երկրորդ՝ երկուսում] line 2.<br>4. At "Third: so" [Երրորդ՝ ուրեմն] line 3, an arrow from 1 and 2 to 3.<br>5. At "With which sentence" [Ո՞ր նախադասությունից] the three numbers pulse.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No check and no cross on the card; the formula of f stays visible.** | none new |
| `slip_answer` | With the first. The third is wrong too: the denominator never becomes zero, and the function is smooth everywhere. But it really follows from the first two, and the second is right, we computed it. Smoothness gives the polynomials but does not guarantee that the error goes to zero. Let us check. | 1. At "With the first" [Առաջինից] an INK cross on line 1.<br>2. At "The third is wrong" [Երրորդն էլ է սխալ] a cross on line 3; at "never becomes zero" [երբեք զրո չի դառնում] `1 + x^2 >= 1`.<br>3. At "really follows" [իսկապես հետևում է] the arrow from 1 and 2 to 3 gets a check.<br>4. At "the second is right" [երկրորդը ճիշտ է] a check on line 2, with the exact error `\|P_{2n}(2) - 1/5\| = 4^{n+1}/5`.<br>5. At "gives the polynomials" [տալիս է բազմանդամները] line 1 is rewritten: 'smooth' → 'P_n exist'.<br>6. At "the error goes to zero" [սխալանքը կձգտի զրոյի] the remainder term with its question: `r_n(x) = f(x) - P_n(x) → 0 ?`. | `1 + x^2 >= 1`, `\|P_{2n}(2) - 1/5\| = 4^{n+1}/5`, `r_n(x) = f(x) - P_n(x) → 0 ?` |
| `rest` | Let us multiply the polynomial of degree four by the denominator. The middle terms cancel, and one plus x to the sixth is left. So the remainder term in absolute value is x to the sixth divided by the denominator. In the next polynomials the six becomes eight, then ten. The error goes to zero exactly when x in absolute value is less than one. We have proved the wall, but we do not see the reason yet. | 1. At "multiply the polynomial" [բազմանդամը բազմապատկենք] `(1 + x^2)(1 - x^2 + x^4)`, under it the two rows of products `1 - x^2 + x^4` and `x^2 - x^4 + x^6`.<br>2. At "terms cancel" [անդամները կրճատվում են] the pairs are struck out, `= 1 + x^6`.<br>3. At "the remainder term" [մնացորդային անդամը] `r_4(x) = f(x) - P_4(x) = -x^6/(1 + x^2)`; small under it, the answer to 'Why? Soon': `r_4(x)/x^4 → 0` as x → 0, so P_4 is the Taylor polynomial.<br>4. At "the six becomes" [վեցը դառնում է] the 6 changes to 8, to 10, then `\|r_{2n}(x)\| = \|x\|^{2n+2}/(1 + x^2)`.<br>5. At "exactly when" [այն և միայն այն դեպքում] `r_{2n}(x) → 0 ⇔ \|x\| < 1`, framed; small: at -1 and 1 the polynomials give 1; 0; 1; 0 and `\|r_{2n}(1)\| = 1/2`.<br>6. At "we do not see" [պատճառը դեռ չենք] the BLUE graph with a question mark at 1. | `(1 + x^2)(1 - x^2 + x^4)`, `1 - x^2 + x^4`, `x^2 - x^4 + x^6`, `= 1 + x^6`, `r_4(x) = f(x) - P_4(x) = -x^6/(1 + x^2)`, `r_4(x)/x^4 → 0`, `\|r_{2n}(x)\| = \|x\|^{2n+2}/(1 + x^2)`, `r_{2n}(x) → 0 ⇔ \|x\| < 1`, `\|r_{2n}(1)\| = 1/2` |
| `plane` | The denominator becomes zero if x squared is minus one. On our axis there is no such number, but from algebra you know the number i, whose square is minus one. Let us open the axis: around it lies the plane of the complex numbers. Here is the point i, one step up from zero, and the point minus i, one step down. Here the denominator is zero: these are the singular points of the fraction. | **The high point, first half.** 1. At "x squared is minus one" [իքս քառակուսին լինի] `1 + x^2 = 0`, `x^2 = -1`.<br>2. At "On our axis" [Մեր առանցքի վրա] the axis lights up from end to end.<br>3. At "the number i" [ի թիվը] `i^2 = -1`.<br>4. At "open the axis" [Բացենք առանցքը] the graph glides down with a copy of the axis, the axis itself **stands still**; from it the plane unfolds upwards and downwards at the same time, its grid grows out of the axis (vertical scale from 0 to 1, about 3 s).<br>5. At "the point i, one" [Ահա ի կետը] a step of length 1 upwards and the RED dot i; at "the point minus i" [մինուս ի կետը] the same downwards.<br>6. At "the denominator is zero" [հայտարարը զրո է] `1 + i^2 = 0`, `1 + (-i)^2 = 0`; 'singular points'. **Then 3 s without words,** both dots glow. | `1 + x^2 = 0`, `x^2 = -1`, `i^2 = -1`, `1 + i^2 = 0`, `1 + (-i)^2 = 0` |
| `i_ask` | What happens there to our polynomials? In the polynomial of degree four put the number i in place of x. Pause the video and compute. | 1. At "What happens there" [Ի՞նչ է կատարվում այնտեղ] the dot i pulses, the column becomes the task.<br>2. At "the polynomial of degree four" [Չորրորդ աստիճանի բազմանդամում] `P_4(x) = 1 - x^2 + x^4`.<br>3. At "put the number i" [տեղադրեք ի թիվը] `P_4(i) = ?`, small `i^2 = -1`.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. **i⁴ is not on the card, no disc and no circle in the plane.** | `P_4(x) = 1 - x^2 + x^4`, `P_4(i) = ?`, `i^2 = -1` |
| `size` | Three. i squared is minus one, so all three terms are equal to one. If you got one, you lost a minus. The next polynomial gives four, then five: the terms do not shrink. And at any point z the absolute value of a term depends only on the distance between zero and z, not on the direction. | 1. At "Three" [Երեք] `P_4(i) = 3`; at "all three terms" [երեք անդամն էլ] `= 1 + 1 + 1`.<br>2. At "If you got one" [Ով ստացավ մեկ] `1 - 1 + 1 = 1`, an INK cross.<br>3. At "The next polynomial" [Հաջորդ բազմանդամը] `P_6(i) = 4`, `P_8(i) = 5`; at "do not shrink" [անդամները չեն փոքրանում] five ORANGE bars of the same height, the sizes of the terms at i.<br>4. At "at any point z" [ցանկացած զետ կետում] an INK point z in the plane at distance 0,8 from 0, 'z is a point of the plane'; the bars take its sizes, `\|(-z^2)^k\| = \|z\|^{2k}`.<br>5. At "only on the distance" [միայն զրոյի և զետի] the segment from 0 to z.<br>6. At "not on the direction" [ոչ թե ուղղությունից] z runs once round 0 at the same distance: the bars stand still. | `P_4(i) = 3`, `= 1 + 1 + 1`, `1 - 1 + 1 = 1`, `P_6(i) = 4`, `P_8(i) = 5`, `\|(-z^2)^k\| = \|z\|^{2k}` |
| `disc` | Let us grow a disc from zero. Inside, the terms go to zero, and so does the error. The disc grows, and at radius one it touches the points i and minus i. On this circle all terms have absolute value one, and outside they grow. The shadow of the disc on our axis is the interval from minus one to one. Here is the wall that was not to be seen. | **The high point, second half.** 1. At "grow a disc" [աճեցնենք շրջան] a BLUE disc opens round 0, slowly; its shadow, thick BLUE, grows on the axis with it.<br>2. At "Inside, the terms" [Ներսում անդամները] the bars for a point inside, falling; `\|r_{2n}(z)\| = \|z\|^{2n+2}/\|1 + z^2\| → 0`, `\|z\| < 1`.<br>3. At "The disc grows" [Շրջանն աճում է] it goes on growing and at "it touches" [դիպչում է] it **stops at i and -i**, both dots flash.<br>4. At "On this circle" [Այս շրջանագծի վրա] the circle lights up, the bars are all of height 1; at "outside they grow" [դրսում աճում են] a point outside, rising bars; small: if the polynomials approached a number, the last term would go to 0.<br>5. At "The shadow" [Շրջանի ստվերը] two guides fall from the ends of the shadow to the graph below, `(-1; 1)`.<br>6. At "Here is the wall" [Ահա պատը] in the graph the polynomials of `jump` come back and jump off exactly under the ends of the shadow. **Then 3,5 s without words,** nothing moves but the glow of i, -i and the two ends. | `\|r_{2n}(z)\| = \|z\|^{2n+2}/\|1 + z^2\| → 0`, `\|z\| < 1`, `(-1; 1)` |
| `left` | If we continue the polynomial without end, we get a power series, and the radius of the disc is its radius of convergence. The disc does not tell right from left, so the interval is symmetric about the centre. For example, with the denominator one minus x the singular point is only on the right, but at minus three, too, the polynomials move away from the right value. And the ends have to be checked separately. | 1. At "without end" [անվերջ շարունակենք] `1 - x^2 + x^4 - x^6 + ...`; at "its radius of convergence" [զուգամիտության շառավիղն է] `R = 1` with this name.<br>2. At "right from left" [աջը ձախից] two equal arrows from the centre to both ends; `\|x - x_0\| < R` 'converges', `\|x - x_0\| > R` 'diverges', small 'theorem 5.1'.<br>3. At "one minus x" [մեկ հանած իքս] the graph below changes to `1/(1 - x)`, in the plane the dots i and -i give way to one RED dot at 1, the disc stays; `P_n(x) = 1 + x + ... + x^n`.<br>4. At "at minus three, too" [մինուս երեքում էլ] a mark at -3 (an arrow at the left edge if it does not fit), the values 1; -2; 7; -20 beside `f(-3) = 1/4`.<br>5. At "the ends" [Իսկ ծայրերը] the two ends of the shadow become hollow; small: `x + x^2/2 + x^3/3 + ...` 'at -1 it converges, at 1 it diverges'. | `1 - x^2 + x^4 - x^6 + ...`, `R = 1`, `\|x - x_0\| < R`, `\|x - x_0\| > R`, `1/(1 - x)`, `P_n(x) = 1 + x + ... + x^n`, `f(-3) = 1/4`, `x + x^2/2 + x^3/3 + ...` |
| `centre_ask` | Back to our fraction, but as the centre let us take one, not zero. We compute the derivatives there. The singular points are where they were. How large is the new radius of the disc? Pause the video and compute. | 1. At "Back to our fraction" [Վերադառնանք մեր կոտորակին] graph and dots of `f(x) = 1/(1 + x^2)` are back, disc and shadow are gone.<br>2. At "let us take one" [վերցնենք մեկը] the INK dot glides from 0 to 1, `x_0 = 1`.<br>3. At "the derivatives there" [հաշվում ենք այնտեղ] `P_n(x) = a_0 + a_1(x - 1) + ... + a_n(x - 1)^n`, small `a_k = f^{(k)}(1)/k!`.<br>4. At "where they were" [իրենց տեղում են] i and -i pulse.<br>5. At "How large" [Որքա՞ն է շրջանի] `R = ?`.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 7 s of thinking time. **No segment from 1 to i, no disc, no shadow, no old wall.** | `f(x) = 1/(1 + x^2)`, `x_0 = 1`, `P_n(x) = a_0 + a_1(x - 1) + ... + a_n(x - 1)^n`, `a_k = f^{(k)}(1)/k!`, `R = ?` |
| `centre_answer` | The square root of two. From one to the point i it is one step to the left and one step up. If you said one, you kept the old radius, but it depends on the centre too. Now two is inside. Where we got minus fifty-one, the new polynomials go to one fifth. | 1. At "The square root" [Արմատ երկու] `R = √2`.<br>2. At "one step to the left" [մեկ քայլ ձախ է] the first leg, at "one step up" [մեկ քայլ վերև] the second, the hypotenuse to i; `1^2 + 1^2 = 2`.<br>3. At "If you said one" [Ով ասաց մեկ] a dashed circle of radius 1 about 1: it does not reach i, an INK cross.<br>4. At "it depends on the centre" [կախված է նաև կենտրոնից] the BLUE disc grows from 1 until it touches i and -i, its shadow with it: `(1 - √2; 1 + √2)` ≈ (-0,41; 2,41); a small note 'Why exactly there? Soon', because the proof comes in `why`.<br>5. At "Now two is inside" [Հիմա երկուսը ներսում է] the INK dot at 2 lights up inside the shadow.<br>6. At "Where we got" [Այնտեղ, որտեղ] a small table for x = 2: centre 0, degree 6: -51; centre 1, degrees 6, 14, 22: 0,1875; ≈ 0,199; ≈ 0,200. In the graph the polynomial of degree 14 with centre 1, which hugs from ≈ -0,41 to ≈ 2,41 and passes x = 2. | `R = √2`, `1^2 + 1^2 = 2`, `(1 - √2; 1 + √2)`; -0,41; 2,41; 0,1875; 0,199; 0,200 |
| `breathe` | Let us slide the centre along the axis. The disc seems to breathe, and its edge always passes through the points i and minus i. The smallest is the disc with centre zero. | **The second high point.** 1. At "slide the centre" [Սահեցնենք կենտրոնն] the centre glides from 1 to the left, disc, shadow and the polynomial of degree 14 in the graph go with it; the column shows only `R = √(1 + x_0^2)`.<br>2. At "its edge always" [եզրը միշտ] i and -i glow, the circle turns about them like a hinge.<br>3. At "The smallest is" [Ամենափոքրը] the centre is at 0, the disc is the one of `disc`. **Then 3,5 s without words:** it glides on to -3/4 and back to 1. The INK dot at 2 is lit only while it is inside. | `R = √(1 + x_0^2)` |
| `why` | Why does the disc reach exactly to the singular point? Our fraction is split into two simple fractions, each with one singular point. Each of them is the sum of an infinite geometric progression, which exists as long as z is closer to the centre than the singular point. And a larger disc is impossible: near the singular point the fraction grows without bound. | 1. At "Why does the disc" [Ինչո՞ւ է շրջանը] the note 'Why exactly there?' grows into the heading; the disc with centre x₀, 'x₀ is real', segment from x₀ to i.<br>2. At "two simple fractions" [երկու պարզ կոտորակի] `1/(1 + z^2) = 1/(2i)(1/(z - i) - 1/(z + i))`, each part with its RED dot.<br>3. At "an infinite geometric progression" [անվերջ երկրաչափական պրոգրեսիայի] `1/(z - a) = -1/(a - x_0)(1 + q + q^2 + ...)`, `a = ±i`, `q = (z - x_0)/(a - x_0)`.<br>4. At "closer to the centre" [կենտրոնին ավելի մոտ է] two segments, from x₀ to z and from x₀ to a, compared: `\|q\| < 1 ⇔ \|z - x_0\| < \|a - x_0\|`; both a are equally far, so both sums exist in the same disc.<br>5. At "a larger disc" [ավելի մեծ շրջան] a dashed larger circle, INK cross; at "grows without bound" [անսահմանափակ աճում է] `\|f(z)\| → ∞` as z → i, small: in a larger disc the sum of the series would stay bounded near i. **Then 1 s to read.** | `1/(1 + z^2) = 1/(2i)(1/(z - i) - 1/(z + i))`, `1/(z - a) = -1/(a - x_0)(1 + q + q^2 + ...)`, `a = ±i`, `q = (z - x_0)/(a - x_0)`, `\|q\| < 1 ⇔ \|z - x_0\| < \|a - x_0\|`, `\|f(z)\| → ∞` |
| `task_ask` | The last problem. The numerator is one, the denominator is the square of x minus one, plus four. The centre is zero. What is the radius of convergence? Pause the video and solve it. | 1. At "The last problem" [Վերջին խնդիրը] the plane is gone; the task, above it the BLUE graph of the new fraction, a calm hill.<br>2. At "the denominator is" [հայտարարը՝ իքս հանած] `f(x) = 1/(x^2 - 2x + 5)`, `x^2 - 2x + 5 = (x - 1)^2 + 4`.<br>3. At "The centre is zero" [Կենտրոնը զրոն է] `x_0 = 0`.<br>4. At "What is the radius" [Որքա՞ն է զուգամիտության] `R = ?`.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No plane, no RED dot: finding the singular points is the task.** | `f(x) = 1/(x^2 - 2x + 5)`, `x^2 - 2x + 5 = (x - 1)^2 + 4`, `x_0 = 0`, `R = ?` |
| `task_answer` | The square root of five, about two and twenty-four hundredths. The denominator is zero when the square of x minus one is minus four. These points are one step to the right of zero and two steps up or down. If you got two, you forgot the step to the right. If you said there is no wall, you looked only at the axis. At two the polynomials help, at two and a half they do not. | 1. At "The square root of five" [Արմատ հինգ] `R = √5` ≈ 2,24.<br>2. At "is minus four" [մինուս չորս է] `(x - 1)^2 = -4`, `x = 1 ± 2i`.<br>3. At "These points are" [Այդ կետերը] the plane is back in a smaller scale (0,8 units per 1), the graph under it in the same scale; from 0 one step right, two steps up and down, the RED dots; `1^2 + 2^2 = 5`; the disc grows until it touches both.<br>4. At "If you got two" [Ով ստացավ երկու] the point 2i, MUTED, straight above 0, at distance 2, an INK cross.<br>5. At "only at the axis" [միայն առանցքին] the calm graph pulses.<br>6. At "At two the polynomials" [Երկուսում բազմանդամներն] INK dot at 2, inside: degrees 30, 60: ≈ 0,207; ≈ 0,200, `f(2) = 1/5`.<br>7. At "at two and a half" [երկուսուկեսում] dot at 2,5, outside: ≈ 5,99; ≈ -107,03, `f(5/2) = 0,16`. Small: 'the same proof, with a = 1 ± 2i'. | `R = √5`, `(x - 1)^2 = -4`, `x = 1 ± 2i`, `1^2 + 2^2 = 5`, `f(2) = 1/5`, `f(5/2) = 0,16`; 2,24; 0,207; 0,200; 5,99; -107,03 |
| `takeaway` | Let us sum up. Smoothness is not enough: the error has to go to zero. A power series converges in a disc, so the interval is symmetric about the centre. For a fraction, the radius is the distance from the centre to the nearest singular point, even if it is not on the axis. | The takeaway card (below); each line appears when it is named.<br>1. At "Smoothness is not enough" [Ողորկությունը բավական չէ] line 1.<br>2. At "A power series" [Աստիճանային շարքը] line 2; small beside it the sine of the hook, `R = ∞`: no singular point, no wall.<br>3. At "For a fraction" [Կոտորակի համար] line 3 **with its conditions**, framed.<br>4. At "even if it is not" [նույնիսկ եթե այն] beside the card the small picture of `disc`, i and -i glow. | `R = ∞` |
| `closing` | A question to think about at home, write the answer in the comments. Here is a fraction whose numerator is x and whose denominator is e to the power x, minus one. At zero let us take one, and the function is smooth everywhere. If the centre is zero, up to which x do its polynomials help? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the takeaway card shrinks to the left and **stays there, small, until the last frame**.<br>2. At "Here is a fraction" [Ահա կոտորակ] `f(x) = x/(e^x - 1)`; at "At zero let us" [Զրո կետում վերցնենք] `f(0) = 1`; its BLUE graph, which lights up at "smooth everywhere" [ամենուրեք ողորկ է].<br>3. At "If the centre" [Եթե կենտրոնը] `x_0 = 0`, `R = ?`; no tick numbers on the axis except 0, no plane. Held 2 s, unanswered, with 'write the answer in the comments'. | `f(x) = x/(e^x - 1)`, `f(0) = 1`, `x_0 = 0`, `R = ?` |

## The stops

Seconds are estimated from the text at 710 characters a minute; `check_numbers.py` prints them.

| # | beat | from the last stop | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|--------------------|-----------------------|---------------------------------------------|-------|
| 1 | `two_ask` | 75 s (from the start) | **predicts** what a higher degree does to the error at x = 2: it grows | **goes to 0**: carried over from the sine and from x = 1/2; **hardly changes**: judges by the calm graph, but the polynomial does not know the graph out there, it knows only the derivatives at 0 | 6 s |
| 2 | `slip_ask` | 67 s | **finds the slip:** the first wrong sentence of three | **the third**: it is false, everybody sees it, but it follows correctly from the first two; the false premise is the first. **The second**: trusts smoothness more than the own calculation -3, 13, -51 | 8 s |
| 3 | `i_ask` | 99 s | **computes** P₄(i) = 1 - i² + i⁴ = 3 | **1**: takes i² for 1 or loses the minus before it, so 1 - 1 + 1, the pattern of x = 1; **-1**: i⁴ taken for -1 and i² for 1 | 6 s |
| 4 | `centre_ask` | 100 s | **computes** the radius for the centre 1: √2 | **1**: takes the radius for a property of the function alone; **2**: forgets the root, or measures to the old wall at -1; **0**: "at 1 there is a wall", but that wall belonged to the centre 0 | 7 s |
| 5 | `task_ask` | 79 s | **final task:** finds the singular points of 1/(x² - 2x + 5) and the radius √5 | **2**: the height of the points only; **1**: the step to the right only; **5**: root forgotten; **no bound**: the denominator has no zero on the axis | 8 s |

What the next minute does with each answer: 1, "it grows" becomes the wall at 1 and -1 in `jump`; 2, the first sentence is replaced by a
check of the remainder term in `rest`; 3, "every term is 1" is the reason why the disc stops at i; 4, with √2 the point x = 2 comes inside and
the failed -51 becomes 0,1875; 5 decides about x = 2 and x = 2,5.

`closing` asks a sixth question, without an answer.

## Takeaway card

1. 'Smooth: the polynomials P_n exist.' For a fixed x: `P_n(x) → f(x) ⇔ r_n(x) → 0`;
2. power series with centre x₀: `|z - x_0| < R` converges, `|z - x_0| > R` diverges; on the axis `(x_0 - R; x_0 + R)`, 'check the ends separately' (BLUE); small: sin x, `R = ∞` (its series converges everywhere, page 326 of the book);
3. `f = p/q`, polynomials without a common zero, `q(x_0) ≠ 0`: `R = min |a - x_0|` over all complex a with `q(a) = 0` (the a RED), framed.

Line 3 is proved in the video for two singular points at the same distance (`why`). For all fractions it follows in the same way from the
splitting into simple fractions, for other functions it is a theorem of complex analysis; small under the card: 'in general: complex analysis'.

## Final task (`task_ask`, `task_answer`)

1/(x² - 2x + 5), centre 0. It is not stop 4 with new numbers: there the singular points were given, here the student has to notice that they
must be looked for off the axis and to find them, 1 ± 2i. The square is completed on the card, because that is only bookkeeping. R = √5 ≈ 2,236,
so x = 2 is inside and x = 2,5 outside. The values at 2 approach 1/5 slowly (the quotient is 2/√5 ≈ 0,894), so high degrees are shown.

## Closing question (not answered in the video)

x/(eˣ - 1), 1 at 0. The answer is in `BRIEF.md` for us; it is never shown or said. In the build: no plane, no numbers on the axis except 0,
no vertical line, the graph from about -9 to 9 so that nothing special happens at its edge.

## Notes for the build

- **Same scale:** plane and graph share one x scale and one zero; test it by dropping the guide from the end of the shadow. The high point
  lives from this.
- **The axis does not move when the plane opens.** Move the graph down first, with its own copy of the axis, then unfold.
- Taylor coefficients of 1/(1 + x²) at a real centre x₀: a_k = (-1)^k · Im 1/(x₀ - i)^(k+1), stable for every k and x₀ (the checker
  compares it with the derivatives). Use it for `centre_answer` and for the live polynomial in `breathe`; do not differentiate.
- `breathe`: while the centre goes from 1 to 0, the point 2 leaves the disc exactly at x₀ = 3/4, where R = 5/4 and 3/4 + 5/4 = 2. Compute
  "inside" from the radius, do not type the moment.
- `breathe`: at x₀ = -3/4 the left end is -2; the frame of the graph must reach it.
- `jump`: the flag is measured, not proved, always ≈; "never passes 1" is exact, because at 1 the error is 1/2 for every degree (shown in `rest`).
- `polys` and `two_ask`: the glass must end clearly before 1 and disappear completely before the pause. Any glimpse of a polynomial beyond
  1 answers stop 1.
- `size`: z at distance 0,8, so that the bars fall visibly but slowly: 1; 0,64; 0,41; 0,26; 0,17 (not shown as numbers).
- `disc`: the reason why the outside fails is the last term, P_{2n} - P_{2n-2} = (-z²)ⁿ, which does not go to 0 for |z| ≥ 1.
- `left`: at the ends of (-1; 1) our own series diverges (1; 0; 1; 0). The example under it shows that this is not a rule.
- The number i in the voice always stands with a noun («ի թիվը», «ի կետը») except in "i squared" and in "i and minus i", so that the single vowel is not lost.
- `task_answer`: with 0,8 units per 1 the disc is 3,6 units high, the dots 1 ± 2i are at ±1,6.

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook` | Պատը, որը գրաֆիկի վրա չի երևում / P_n՝ n-րդ աստիճանի Թեյլորի բազմանդամ |
| `polys` | Ինչո՞ւ։ Քիչ հետո / ճիշտ արժեքը / սխալանքը |
| stop 1 | Դադար տվեք և ընտրեք / Ի՞նչ կլինի սխալանքի հետ, երբ աստիճանը մեծանա / կձգտի զրոյի / գրեթե չի փոխվի / կաճի |
| stop 2 | Դադար տվեք և գտեք / Եթե ֆունկցիան ամենուրեք ողորկ է, P_n(x) → f(x) ամենուրեք / x = 2 կետում այդպես չէ / Ուրեմն ինչ-որ կետում ֆունկցիան ողորկ չէ / Ողորկ՝ ունի բոլոր կարգի ածանցյալները |
| `slip_answer` | Ողորկ է, ուրեմն P_n-երը գոյություն ունեն |
| `rest` | մնացորդային անդամ / ուրեմն P_4-ը Թեյլորի բազմանդամն է |
| `plane` | կոմպլեքս հարթություն / եզակի կետեր |
| stop 3 | Դադար տվեք և հաշվեք |
| `size` | անդամների մոդուլները / z-ը հարթության կետ է |
| `left` | աստիճանային շարք / զուգամիտության շառավիղ / զուգամիտում է / տարամիտում է / թեորեմ 5.1 / -1-ում զուգամիտում է, 1-ում տարամիտում է |
| stop 4 | Դադար տվեք և հաշվեք / կենտրոնը |
| `centre_answer` | կենտրոնը 0 / կենտրոնը 1 / աստիճանը / Ինչո՞ւ հենց այնտեղ։ Քիչ հետո |
| `why` | Ինչո՞ւ հենց այնտեղ / x_0-ն իրական թիվ է / Ավելի մեծ շրջանում շարքի գումարը i կետի մոտ կլիներ սահմանափակ |
| stop 5 | Վերջին խնդիրը / Դադար տվեք և լուծեք |
| `task_answer` | Նույն ապացույցը՝ a = 1 ± 2i / ներսում է / դրսում է |
| takeaway card | Ողորկությունը բավական չէ / Շարքը զուգամիտում է շրջանում / Ծայրերը ստուգում ենք առանձին / Կոտորակ՝ առանց ընդհանուր զրոների / R-ը հեռավորությունն է մինչև մոտակա եզակի կետը / Ընդհանուր դեպքը՝ կոմպլեքս անալիզում |
| closing card | Մի հարց տանը մտածելու համար / Մինչև ո՞ր x-ն են օգնում բազմանդամները / Պատասխանը գրեք մեկնաբանություններում |

## Length

21 beats, 5549 Armenian characters: 7:49 of voice at 710 characters a minute, 8:24 with the 35 s of thinking time, 8:51 with everything
that the scene adds: 2,5 s after `jump`, 3 s after `plane`, 3,5 s each after `disc` and `breathe`, 1 s after `why`, 2 s at the end, short reading holds
in five beats (3 s together), 0,3 s in which each ring goes and 0,35 s after every beat. 9:00 is passed below 697 characters a minute (the two
finished standalone videos had 711 and 741). The first things to go: the hold after `breathe`, then "And the ends have to be checked
separately" (it is also on the screen and on the card).

## Changes against the brief

1. **The hook no longer shows the wall.** In the brief all polynomials jump off at -1 and 1 in the first seconds; that answers stop 1 (what
   happens at x = 2) before it is asked. The hook now shows the sine, where the polynomials reach farther and farther, and asks the same of
   the calmer graph. The prediction "it goes to 0" becomes a real temptation, and the wall comes as the answer (`jump`).
2. **Stops 1 and 2 of the brief are one stop.** Everybody computes 1; -3; 13 correctly, so the calculation is the proof of the answer and not a
   stop of its own. In its place stands a new stop 3, P₄(i): short, with a typical sign error, and its result (every term is 1) is the reason
   for the disc.
3. **The friend's slip has three sentences** and the question is where the mistake begins. With the claim alone ("smooth, so equal everywhere") the
   answer is obvious after x = 2; now the obviously false third sentence tempts.
4. **A reason before the disc:** the size of a term depends only on the distance to the centre, and at i no term shrinks. The brief went from
   the picture straight to theorem 5.1. This makes the disc, and with it the symmetric interval, understandable without the root test.
5. **1/(1 - x) comes after the disc,** not before it. Its visible wall on the right is not the interesting part; that it also fails on the calm left
   side is, and that needs the disc.
6. **The final task asks for the radius,** not for x = 2 and x = 2,5. "Yes" at 2 would also come from the wrong idea "smooth, so everywhere"; the wrong
   radii 1, 2, 5 and "none" can be told apart. The two points are decided in the answer.
7. **The flag of `ma_taylor`** is used in `jump`, so that "as if at a wall" has an exact meaning: it never passes 1.
8. "Bad point" is called «եզակի կետ» (singular point), the term of the glossary.

**Left out for length:** x₀ = 3/4 as an example with numbers (it stays in the build notes), the formula of Cauchy and Hadamard, theorem 5.2 by
name, the arctangent, a stop "how far to the left does 1/(1 - x) reach?" (the tempting answer: everywhere). That stop would be a good task
for a site page.
