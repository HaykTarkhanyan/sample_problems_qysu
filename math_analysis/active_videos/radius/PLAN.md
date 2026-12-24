# The wall that the graph does not show: radius of convergence (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_radius.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24
from `BRIEF.md`; version 2 (same day) applies the Codex review of the script, see `reviews/2026-12-24_codex_script.md` for what was
done with each finding. The scene is `animations/scenes/ma_radius_narrated.py`, its drawing layer `ma_radius_stage.py`.

`check_numbers.py` computes every number shown or spoken, looks up every formula of the last column in the list of its beat,
checks that beats and anchors stand in both texts in the same order, tests the pauses, measures the time between the stops and the length.

**Working title:** «Պատը, որը գրաֆիկի վրա չի երևում» (The wall that the graph does not show). Other candidate: «Ո՞րն է
զուգամիտության շառավղի գաղտնիքը» (What is the secret of the radius of convergence?).

**After the video the student can:**

1. say why a power series converges in an open interval that is symmetric about its centre: the size of a term depends only on the
   distance to the centre, so the region is a disc (at the two ends anything is possible);
2. find the radius for a fraction of two polynomials as the distance from the centre to the nearest singular point, also when that
   point is not real, and say why it is neither smaller nor larger;
3. not confuse "smooth" with "equal to its Taylor series": smoothness gives the polynomials, the remainder term decides.

**Source:** V. Musoyan, *Mathematical analysis*, part 1: 9.5.1-9.5.2 (PDF pages 297-299: theorem 5.1, the ends of the interval, theorem
5.2) and 9.8 (324-326: complex numbers and series). The book has no picture there and no example with a complex singular point; the
fraction, the three sentences of the friend, the moved centre and the final task are ours.

**One thread:** x = 2. There the polynomials fail at stop 1 (-51 instead of 1/5); the friend tries to explain it at stop 2; with the centre
at 1 the same point lies inside and the same degree gives 0,1875 (`breathe`); in the final task 2 is inside, 2,5 is not.

**It follows `ma_taylor`** and answers its closing question. From there come the words (polynomial, degree, error, remainder term, "hugs",
"smooth"), the BLUE graph with ORANGE polynomials, the flag at error 0,1. The first two sentences of `hook` are all a viewer needs who has
not seen it.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the function and its graph; the disc and its shadow on the axis, thick: where the polynomials reach the function |
| ORANGE | the current polynomial, its values and its terms (also as bars); earlier polynomials stay as MUTED ghosts |
| RED | the singular points; the error (gap, error numbers); the two dashed lines of `jump` |
| INK | the centre (filled dot), z, the point x = 2 on the axis, the flag, right triangles, words, formulas, checks and crosses |
| MUTED | axes, grid of the plane, guides, ghosts, a radius that is only supposed |

A cross on a wrong answer is INK, as in `ma_taylor`, because RED is taken.

## Fixed places on the screen

- **Until `rest`:** the plot on the left (about 60 % of the width), formulas and numbers in the column on the right, the running
  polynomial as a formula above the plot. In `hook` and `jump` the plot has the whole width.
- **From `plane` on two pictures stand exactly over each other on the left:** above the complex plane, below it the graph, **with the same
  horizontal scale and the same zero**, so that the shadow of the disc and the limits of the flags lie exactly over each other. Two thin
  guides connect the ends of the shadow with the graph.
- The right column holds at most one block. Pause sign and ring at the place and in the size of all videos of the series
  (`task_ask` in `scenes/skew_lines_narrated.py`).
- The centre is always a filled INK dot on the axis. **Every polynomial is one smooth curve; it is cut where it leaves the frame, nothing
  happens to it at x = 1 or -1.** The walls are limits of the flags and ends of the open interval, not places where a curve hits something.

**The stops, the same in all videos of the series:** the pause sign comes with the words "Pause the video"; the ring starts after the last
syllable of the beat and runs for the full thinking time; the data of the task stand on the screen, nothing that gives the answer away.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian texts are listed below). P_n is the Taylor polynomial of order n; this
fraction has only even powers, so P_{2n} = P_{2n+1}, and "degree" is said only for the even degrees that are drawn. The remainder term is
r_n = f - P_n.

<!-- beats:ma_radius -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | This is the sine with its Taylor polynomials. When the degree grows, the polynomial hugs a longer and longer part of the graph, and there is no end to it. And here is a calmer graph: a fraction whose numerator is one and whose denominator is one plus x squared. How far will its polynomials reach? | 1. At "This is the sine" [Սա սինուսն է] the title; the sine BLUE over the whole width with the tangent at 0, ORANGE; 'P_n: Taylor polynomial of order n', `P_n^{(k)}(0) = f^{(k)}(0)`, `0 <= k <= n`.<br>2. At "When the degree grows" [Աստիճանը մեծացնելիս] the degrees 5 and 13, each hugging farther.<br>3. At "a calmer graph" [ավելի հանգիստ գրաֆիկ] the sine goes away with its polynomials, the graph of the fraction is drawn.<br>4. At "whose numerator" [որի համարիչը] `f(x) = 1/(1 + x^2)`.<br>5. At "How far" [Մինչև ո՞ւր] a question mark. **No polynomial of this function yet, no mark at 1 or -1.** | `P_n^{(k)}(0) = f^{(k)}(0)`, `0 <= k <= n`, `f(x) = 1/(1 + x^2)` |
| `polys` | They begin with one, and each next term is the one before times minus x squared. Why, we shall see a little later. Let us test them at one half. The right value is zero point eight, and every new polynomial is closer to it. | 1. At "They begin with one" [Դրանք սկսվում են մեկով] on the right `f(x) = 1/(1 + x^2)`; the row above the plot: `P_0(x) = 1`, it grows to `P_2(x) = 1 - x^2`, `P_4(x) = 1 - x^2 + x^4`, `P_6(x) = 1 - x^2 + x^4 - x^6`.<br>2. At "times minus x squared" [բազմապատկած մինուս] an arrow from term to term with `·(-x^2)`.<br>3. At "a little later" [քիչ հետո] a small note 'Why? Soon'.<br>4. At "at one half" [մեկ երկրորդ կետում] a round glass over the graph at x = 1/2; the polynomials are drawn **only inside the glass**, which ends before 0,7.<br>5. At "The right value" [Ճիշտ արժեքը] `f(1/2) = 4/5 = 0,8`, a BLUE dot.<br>6. At "every new polynomial" [ամեն նոր բազմանդամ] in the glass the ORANGE dots one after the other, on the right the table: 1; 0,75; 0,8125; ≈ 0,797. **Then 0,6 s to read.** | `f(x) = 1/(1 + x^2)`, `P_0(x) = 1`, `P_2(x) = 1 - x^2`, `P_4(x) = 1 - x^2 + x^4`, `P_6(x) = 1 - x^2 + x^4 - x^6`, `·(-x^2)`, `f(1/2) = 4/5 = 0,8`; 0,75; 0,8125; 0,797 |
| `two_ask` | Now let x be two. The right value is one fifth. What will happen to the error when we raise the degree? First option: it will go to zero, as with the sine. Second: it will hardly change, because the graph is calm here. Third: it will grow. Pause the video and choose. | 1. At "let x be two" [իքսը հավասար երկուսի] the glass goes away together with the polynomials in it; an INK dot at 2 on the axis, a guide up to the graph.<br>2. At "one fifth" [մեկ հինգերորդ] `f(2) = 1/5`, a BLUE dot on the graph.<br>3. At "What will happen" [Ի՞նչ կլինի] `x = 2:` and the question 'What will happen to the error when the degree grows'.<br>4. At "First option" [Առաջին տարբերակ] '1. goes to 0'.<br>5. At "Second: it" [Երկրորդ՝ գրեթե] '2. hardly changes'.<br>6. At "Third: it" [Երրորդ՝ կաճի] '3. grows'.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. **On the plot only the BLUE graph; the row with P_6 stays above it.** | `f(2) = 1/5`, `x = 2:` |
| `two_answer` | The third. The polynomials give one, minus three, thirteen, minus fifty-one. From one polynomial to the next the error is multiplied by minus x squared. At one half it becomes four times smaller, at two four times larger. If you chose the first, you trusted the sine, if the second, the look of the graph. | 1. At "The third" [Երրորդը] the check on option 3.<br>2. At "give one" [տալիս են մեկ] the vertical axis is pressed together (from -56 to 20) and the polynomial runs through the degrees 0, 2, 4, 6; its dot over x = 2 at 1, -3, 13, -51, a RED gap to the graph; on the right `P_0(2) = 1`, `P_2(2) = 1 - 4 = -3`, `P_4(2) = -3 + 16 = 13`, `P_6(2) = 13 - 64 = -51`.<br>3. At "From one polynomial" [Մի բազմանդամից] three lines: `f = 1 - x^2·f`, `P_{2n+2} = 1 - x^2·P_{2n}`, under a line their difference `r_{2n+2} = -x^2·r_{2n}`, framed.<br>4. At "At one half" [Մեկ երկրորդ կետում] `x = 1/2: r : 4`, at "at two four times" [երկուսում՝ չորս անգամ] `x = 2: r · 4`.<br>5. At "chose the first" [ընտրեց առաջինը] option 1 comes back with an INK cross, at "if the second" [ով երկրորդը] option 2. | `P_0(2) = 1`, `P_2(2) = 1 - 4 = -3`, `P_4(2) = -3 + 16 = 13`, `P_6(2) = 13 - 64 = -51`, `f = 1 - x^2·f`, `P_{2n+2} = 1 - x^2·P_{2n}`, `r_{2n+2} = -x^2·r_{2n}`, `x = 1/2: r : 4`, `x = 2: r · 4` |
| `jump` | Let us look at the whole graph. The flag stands where the error is one tenth. When the degree grows, it comes closer to one, and on the left to minus one, but never passes it. As if a wall stood here. But on the graph it is not to be seen. | 1. At "the whole graph" [ամբողջ գրաֆիկին] the plot grows to the whole width, x from -2,6 to 2,6, ticks at the whole numbers; P_2 in ORANGE.<br>2. At "The flag stands" [Դրոշակը կանգնած է] two flags at the places with error 0,1, on the right and on the left, with a short RED gap; legend with a small flag: 'error' `\|f(x) - P_n(x)\| = 0,1`. The flags carry no number.<br>3. At "When the degree grows" [Աստիճանը մեծացնելիս] the degrees 6, 14, 30; the flags move a shorter way each time: ≈ 0,61; 0,80; 0,90; 0,95. The curves go on smoothly through x = 1 and leave the picture at its edge.<br>4. At "a wall stood" [այստեղ պատ կա] two dashed RED lines at -1 and 1, the limits of the flags.<br>5. At "on the graph" [գրաֆիկի վրա այն] the polynomials turn into ghosts; the BLUE graph lights up, a dot runs along it through both lines without a trace. **Then 2 s without words.** | `\|f(x) - P_n(x)\| = 0,1`; flags at ≈ 0,61; 0,80; 0,90; 0,95 |
| `slip_ask` | My friend explains this in three sentences. First: if a function is smooth everywhere, the polynomials go to its value everywhere. Second: at two our polynomials do not go to the right value. Third: so at some point our function is not smooth. With which sentence does the mistake begin? Pause the video and find it. | 1. At "in three sentences" [երեք նախադասությամբ] a speech card with the numbers 1, 2, 3; above it `f(x) = 1/(1 + x^2)`.<br>2. At "First: if" [Առաջին՝ եթե] line 1; under the card, small, 'smooth = has derivatives of every order'.<br>3. At "Second: at two" [Երկրորդ՝ երկուսում] line 2, `P_n(2)` does not go to `f(2)`.<br>4. At "Third: so" [Երրորդ՝ ուրեմն] line 3, an arrow from 1 and 2 to 3.<br>Beside the card stands the small graph with P_6 until the question comes; at 2 the dots of the axis and of f.<br>5. At "With which sentence" [Ո՞ր նախադասությունից] the question on the right.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No check and no cross on the card.** | `f(x) = 1/(1 + x^2)`, `P_n(2)`, `f(2)` |
| `slip_answer` | With the first. The third is wrong too: the denominator never becomes zero. But it really follows from the first two, and the second is right: the error becomes four times larger at every step. Smoothness gives the polynomials but does not guarantee that the error goes to zero. | 1. At "With the first" [Առաջինից] an INK cross on line 1.<br>2. At "The third is wrong" [Երրորդն էլ է սխալ] a cross on line 3; at "never becomes zero" [երբեք զրո չի դառնում] `1 + x^2 >= 1`.<br>3. At "really follows" [իսկապես հետևում է] the arrow from 1 and 2 to 3 swells: this step is right.<br>4. At "the second is right" [երկրորդը ճիշտ է] a check on line 2, `r_{2n+2}(2) = -4·r_{2n}(2)`.<br>5. At "gives the polynomials" [տալիս է բազմանդամները] 'the P_n exist'.<br>6. At "the error goes to zero" [սխալանքը կձգտի զրոյի] `r_n(x) = f(x) - P_n(x) → 0 ?`. | `1 + x^2 >= 1`, `r_{2n+2}(2) = -4·r_{2n}(2)`, `r_n(x) = f(x) - P_n(x) → 0 ?` |
| `rest` | Let us multiply the polynomial of degree four by the denominator. The middle terms cancel, and one plus x to the sixth is left. For the other degrees it is the same. From this we get the remainder term. It goes to zero exactly when x in absolute value is less than one. We have proved the wall, but we do not see the reason yet. | 1. At "multiply the polynomial" [բազմանդամը բազմապատկենք] `(1 + x^2)(1 - x^2 + x^4)`, under it the two rows of products `1 - x^2 + x^4` and `x^2 - x^4 + x^6`, like powers under each other.<br>2. At "terms cancel" [անդամները կրճատվում են] the pairs are struck out, `= 1 + x^6`.<br>3. At "the other degrees" [Մյուս աստիճանների] the same for every n: `(1 + x^2)·P_{2n}(x) = 1 - (-x^2)^{n+1}`.<br>4. At "the remainder term" [մնացորդային անդամը] `r_{2n}(x) = (-x^2)^{n+1}/(1 + x^2)`; small, the answer to 'Why? Soon': r_{2n} is x^{2n+2} times a smooth function, so `r_{2n}^{(k)}(0) = 0` for `k <= 2n + 1`: P_{2n} is the Taylor polynomial.<br>5. At "exactly when" [այն և միայն այն դեպքում] `r_{2n}(x) → 0 ⇔ \|x\| < 1`, framed; small `\|r_{2n}(±1)\| = 1/2`.<br>6. At "but we do not see" [բայց պատճառը] the BLUE graph with the two RED lines and a question mark. | `(1 + x^2)(1 - x^2 + x^4)`, `1 - x^2 + x^4`, `x^2 - x^4 + x^6`, `= 1 + x^6`, `(1 + x^2)·P_{2n}(x) = 1 - (-x^2)^{n+1}`, `r_{2n}(x) = (-x^2)^{n+1}/(1 + x^2)`, `r_{2n}^{(k)}(0) = 0`, `k <= 2n + 1`, `r_{2n}(x) → 0 ⇔ \|x\| < 1`, `\|r_{2n}(±1)\| = 1/2` |
| `plane` | The denominator becomes zero if x squared is minus one. On our axis there is no such number, but from algebra you know the number i, whose square is minus one. Let us open the axis: around it lies the plane of the complex numbers. Here is the point i, one step up from zero, and the point minus i, one step down. These are the singular points of the fraction. | **The high point, first half.** 1. At "x squared is minus one" [իքս քառակուսին լինի] `1 + x^2 = 0`, `x^2 = -1`.<br>2. At "On our axis" [Մեր առանցքի վրա] the axis lights up from end to end.<br>3. At "the number i" [ի թիվը] `i^2 = -1`.<br>4. At "open the axis" [Բացենք առանցքը] the graph glides down with a copy of the axis, the axis itself **stands still**; from it the plane unfolds upwards and downwards at the same time.<br>5. At "the point i, one" [Ահա ի կետը] a step of length 1 upwards and the RED dot i; at "the point minus i" [մինուս ի կետը] the same downwards.<br>6. At "These are the singular" [Սրանք կոտորակի] 'singular points: the denominator is 0', `1 + i^2 = 0`, `1 + (-i)^2 = 0`. **Then 2,5 s without words,** both dots glow. | `1 + x^2 = 0`, `x^2 = -1`, `i^2 = -1`, `1 + i^2 = 0`, `1 + (-i)^2 = 0` |
| `i_ask` | What happens there to our polynomials? In every term of the polynomial of degree four put the number i in place of x. Which three numbers do you get, and which will be the next one? Pause the video and compute. | 1. At "What happens there" [Ի՞նչ է կատարվում այնտեղ] the dot i pulses, the column becomes the task: `P_4(x) = 1 - x^2 + x^4`.<br>2. At "In every term" [ամեն անդամում] its terms fall into three places, under them arrows with `x = i`, small `i^2 = -1`.<br>3. At "Which three numbers" [Ի՞նչ երեք թիվ] three question marks.<br>4. At "the next one" [ո՞րը կլինի հաջորդը] a fourth place with a question mark.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 7 s of thinking time. **i⁴ is not on the card, no disc and no circle in the plane.** | `P_4(x) = 1 - x^2 + x^4`, `x = i`, `i^2 = -1` |
| `size` | One, one, one, and the next one is one too. i squared is minus one, so every term repeats the one before. If you got minus one in the second place, you lost a minus. And at any point z the absolute value of a term depends only on the distance between zero and z, not on the direction. | 1. At "One, one, one" [Մեկ, մեկ, մեկ] the three numbers 1; 1; 1, at "the next one is one" [հաջորդն էլ է մեկ] the fourth 1.<br>2. At "i squared is minus one" [Ի քառակուսին մինուս] `-i^2 = 1`: this is the factor; each term grows into an ORANGE bar, all of the same height; under them the sums `1, 2, 3, 4`.<br>3. At "If you got minus one" [Ով երկրորդ տեղում] `-i^2 = -1`, an INK cross.<br>4. At "at any point z" [ցանկացած զետ կետում] an INK point z in the plane at distance 0,8 from 0; the bars take its sizes, `\|(-z^2)^k\| = \|z\|^{2k}`.<br>5. At "only on the distance" [միայն զրոյի և զետի] the segment from 0 to z.<br>6. At "not on the direction" [ոչ թե ուղղությունից] z runs once round 0 at the same distance: the bars stand still. | 1; 1; 1; `-i^2 = 1`, `1, 2, 3, 4`, `-i^2 = -1`, `\|(-z^2)^k\| = \|z\|^{2k}` |
| `disc` | Let us grow a disc from zero. Inside, the terms go to zero, and so does the error. At radius one the disc touches the points i and minus i. On this circle and outside, the terms no longer go to zero. And a term is the difference of two neighbouring polynomials, so the polynomials do not go to any number either. The shadow of the disc on our axis is the interval from minus one to one. Here is the wall that was not to be seen. | **The high point, second half.** 1. At "grow a disc" [աճեցնենք շրջան] a BLUE disc opens round 0, slowly; its shadow, thick BLUE, grows on the axis with it.<br>2. At "Inside, the terms" [Ներսում անդամները] z inside, the bars fall; `\|z\| < 1`: `\|r_{2n}(z)\| = \|z\|^{2n+2}/\|1 + z^2\| → 0`.<br>3. At "touches the points" [դիպչում է ի և] the disc **stops at i and -i**, both dots flash.<br>4. At "On this circle" [Այս շրջանագծի վրա] z glides onto the circle, the bars are all of height 1, then outside, the bars rise.<br>5. At "the difference of two" [երկու հարևան] `P_{2n}(z) - P_{2n-2}(z) = (-z^2)^n`; at "to any number" [ոչ մի թվի] `\|z\| >= 1`: `\|(-z^2)^n\| >= 1`, so it does not go to 0; this line stays while z is outside.<br>6. At "The shadow" [Շրջանի ստվերը] two guides fall from the ends of the shadow to the graph below, `(-1; 1)`.<br>7. At "Here is the wall" [Ահա պատը] in the graph the dashed RED lines of `jump` stand exactly under the ends of the shadow, with the polynomials of degrees 14 and 30 as quiet curves. **Then 3 s without words.** | `\|z\| < 1`, `\|z\| >= 1`, `\|r_{2n}(z)\| = \|z\|^{2n+2}/\|1 + z^2\| → 0`, `P_{2n}(z) - P_{2n-2}(z) = (-z^2)^n`, `\|(-z^2)^n\| >= 1`, `(-1; 1)` |
| `left` | If we continue the polynomial without end, we get a power series, and the radius of the disc is its radius of convergence. The disc does not tell right from left, so the open interval is symmetric about the centre. For example, with the denominator one minus x the singular point is only on the right, but at minus three, too, the polynomials move away from the right value. And at the ends anything is possible. | 1. At "without end" [անվերջ շարունակենք] `1 - x^2 + x^4 - x^6 + ...`; at "its radius of convergence" [զուգամիտության շառավիղն է] `R = 1` with this name.<br>2. At "right from left" [աջը ձախից] two equal arrows from the centre to both ends; `\|x - x_0\| < R` 'converges absolutely', `\|x - x_0\| > R` 'diverges', small 'theorem 5.1'.<br>3. At "one minus x" [մեկ հանած իքս] the graph below changes to `1/(1 - x)`, in the plane the dots i and -i give way to one RED dot at 1, the disc stays; `P_n(x) = 1 + x + ... + x^n`.<br>4. At "at minus three, too" [մինուս երեքում էլ] an INK dot at -3, the values 1; -2; 7; -20 beside `1/(1 - (-3)) = 1/4`.<br>5. At "at the ends" [Իսկ ծայրերում] the two ends of the shadow become hollow; small: `x + x^2/2 + x^3/3 + ...` 'at -1 it converges, at 1 it diverges'. **Then 0,5 s to read.** | `1 - x^2 + x^4 - x^6 + ...`, `R = 1`, `\|x - x_0\| < R`, `\|x - x_0\| > R`, `1/(1 - x)`, `P_n(x) = 1 + x + ... + x^n`, `1/(1 - (-3)) = 1/4`, `x + x^2/2 + x^3/3 + ...` |
| `centre_ask` | Back to our fraction, but as the centre let us take one, not zero. We compute the derivatives there. How far is it from one to the point i? Pause the video and compute. | 1. At "Back to our fraction" [Վերադառնանք մեր կոտորակին] graph and dots of `f(x) = 1/(1 + x^2)` are back, disc and shadow are gone.<br>2. At "let us take one" [վերցնենք մեկը] the INK dot glides from 0 to 1 and keeps its letter x₀ from here on, `x_0 = 1`.<br>3. At "the derivatives there" [հաշվում ենք այնտեղ] `P_n(x) = a_0 + a_1(x - 1) + ...`.<br>4. At "How far" [Որքա՞ն է հեռավորությունը] the dots 1 and i pulse, `d(1, i) = ?`.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. **No segment from 1 to i, no disc, no shadow, no old wall.** | `f(x) = 1/(1 + x^2)`, `x_0 = 1`, `P_n(x) = a_0 + a_1(x - 1) + ...`, `d(1, i) = ?` |
| `centre_answer` | The square root of two: one step to the left and one step up. If you got two, you added the steps. The disc with this radius touches the points i and minus i. But we still have to prove that the series converges in exactly this disc. | 1. At "The square root" [Արմատ երկու] `d(1, i) = √2`.<br>2. At "one step to the left" [մեկ քայլ ձախ] the first leg, at "one step up" [մեկ քայլ վերև] the second, the hypotenuse to i; `1^2 + 1^2 = 2`.<br>3. At "If you got two" [Ով ստացավ երկու] `1 + 1 = 2`, an INK cross.<br>4. At "The disc with this radius" [Այս շառավղով շրջանը] from 1 a circle grows until it touches i and -i, **only its dashed outline,** not filled: a candidate.<br>5. At "we still have to prove" [դեռ պետք է ապացուցել] `R = √2 ?`; at "exactly this disc" [հենց այս շրջանում] it fills with BLUE for a moment and is empty again. | `d(1, i) = √2`, `1^2 + 1^2 = 2`, `1 + 1 = 2`, `R = √2 ?` |
| `why` | Our fraction is split into two simple fractions, each with one singular point. If z is closer to the centre than the singular point, each of them is the sum of an infinite geometric progression. So inside the disc the series converges. | 1. At "two simple fractions" [երկու պարզ կոտորակի] `1/(1 + z^2) = 1/(2i)·(1/(z - i) - 1/(z + i))`, the two RED dots pulse with their parts.<br>2. At "closer to the centre" [կենտրոնին ավելի մոտ է] two segments, from x₀ to z and from x₀ to i; `q = (z - x_0)/(a - x_0)`, `a = ±i`.<br>3. At "an infinite geometric" [անվերջ երկրաչափական] `1/(z - a) = -(1 + q + q^2 + ...)/(a - x_0)`, **the condition \|q\| < 1 stands in the same line**.<br>4. At "inside the disc" [շրջանի ներսում] the dashed circle fills with BLUE, its shadow appears; `\|q\| < 1 ⇔ \|z - x_0\| < √2`, 'the series converges'. **Then 1 s to read.** | `1/(1 + z^2) = 1/(2i)·(1/(z - i) - 1/(z + i))`, `q = (z - x_0)/(a - x_0)`, `a = ±i`, `1/(z - a) = -(1 + q + q^2 + ...)/(a - x_0)`, `\|q\| < 1 ⇔ \|z - x_0\| < √2` |
| `larger` | And a larger disc? If the series converged at a point farther out, its sum would stay bounded near the point i. But the absolute value of the fraction grows there without bound. So the radius is exactly the square root of two. | 1. At "a larger disc" [ավելի մեծ շրջա՞ն] a larger dashed MUTED circle, radius ρ.<br>2. At "at a point farther out" [ավելի հեռու կետում] a point on it; `\|a_n\|ρ^n <= M`: the terms there are bounded.<br>3. At "would stay bounded" [կմնար սահմանափակ] `\|z - x_0\| <= R`: `Σ\|a_n\|R^n <= M/(1 - R/ρ)`.<br>4. At "grows there without bound" [անսահմանափակ աճում է] z glides to i from inside the disc, a live number `\|f(z)\|` runs up, `→ ∞`.<br>5. At "So the radius" [Ուրեմն շառավիղը] the larger circle gets an INK cross and goes, `R = √2`, framed. **Then 1,5 s to read.** | `\|a_n\|ρ^n <= M`, `\|z - x_0\| <= R`, `Σ\|a_n\|R^n <= M/(1 - R/ρ)`, `\|f(z)\|`, `→ ∞`, `R = √2` |
| `breathe` | Now two is inside. Where we got minus fifty-one, the new polynomials go to one fifth. Let us slide the centre along the axis. The disc seems to breathe, and its edge always passes through the points i and minus i. | **The second high point.** 1. At "Now two is inside" [Հիմա երկուսը] the INK dot at 2 lights up inside the shadow, `2 - 1 < √2`.<br>2. At "Where we got" [Այնտեղ, որտեղ] a table for x = 2: centre 0, degree 6: -51; centre 1, degrees 6, 14, 22: 0,1875; ≈ 0,199; ≈ 0,200. In the graph the polynomial of degree 14 with centre 1, a dot on it over x = 2.<br>3. At "slide the centre" [Սահեցնենք կենտրոնն] the centre glides from 1 to the left past 0 (as far as -0,6) and back to 0; disc and shadow go with it, and on the graph the sum of the series, ORANGE, exactly over the shadow; the column shows `R = √(1 + x_0^2)` with both numbers live.<br>4. At "its edge always" [եզրը միշտ] i and -i glow. The INK dot at 2 is lit only while it is inside. **Then 1 s without words.** | `2 - 1 < √2`, `R = √(1 + x_0^2)`; -51; 0,1875; 0,199; 0,200 |
| `task_ask` | The last problem. The numerator is one, the denominator is the square of x minus one, plus four. The centre is zero. Find the radius of convergence. Are two and two and a half inside or outside? Pause the video and solve it. | 1. At "The last problem" [Վերջին խնդիրը] the plane is gone; the BLUE graph of the new fraction, a calm hill.<br>2. At "the denominator is" [հայտարարը՝ իքս հանած] `f(x) = 1/((x - 1)^2 + 4)`, under it 'the denominator is 0 when' `(z - 1)^2 = -4`.<br>3. At "The centre is zero" [Կենտրոնը զրոն է] `x_0 = 0`, the INK dot at 0.<br>4. At "Find the radius" [Գտեք զուգամիտության] `R = ?`.<br>5. At "Are two and" [Երկուսը և երկուսուկեսը] two hollow dots at 2 and 2,5 on the axis, 'inside or outside?'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No plane, no RED dot: finding the singular points is the task.** | `f(x) = 1/((x - 1)^2 + 4)`, `(z - 1)^2 = -4`, `x_0 = 0`, `R = ?` |
| `task_answer` | The radius is the square root of five: two is inside, two and a half outside. The singular points are one step to the right of zero and two steps up or down. If you got two, you forgot the step to the right. If you said there is no wall, you looked only at the axis. | 1. At "The radius is" [Շառավիղն արմատ] `R = √5`; at "two is inside" [երկուսը ներսում է] `2 < √5 < 2,5`, a check at 2, a cross at 2,5.<br>2. At "The singular points" [Եզակի կետերը] the plane opens in a smaller scale, the graph under it in the same scale; at "one step to the right" [մեկ քայլ աջ են] the first leg, at "two steps up" [երկու քայլ վերև] the second, the RED dots; `z = 1 ± 2i`, `1^2 + 2^2 = 5`; the disc grows until it touches both.<br>3. At "If you got two" [Ով ստացավ երկու] the point 2i, MUTED, straight above 0, an INK cross.<br>4. At "only at the axis" [միայն առանցքին] the calm graph pulses, over it both RED dots. | `R = √5`, `2 < √5 < 2,5`, `z = 1 ± 2i`, `1^2 + 2^2 = 5` |
| `takeaway` | Let us sum up. Smoothness is not enough: the error has to go to zero. A power series converges in a disc, so the open interval is symmetric about the centre. For an irreducible fraction of two polynomials, the radius is the distance from the centre to the nearest singular point, even if it is not on the axis. | The takeaway card (below); each line appears when it is named.<br>1. At "Smoothness is not enough" [Ողորկությունը բավական չէ] line 1.<br>2. At "A power series" [Աստիճանային շարքը] line 2.<br>3. At "For an irreducible fraction" [Երկու բազմանդամի] line 3 **with its conditions**, framed.<br>4. Beside the card, from line 2 on, the small picture of `disc`; at "the distance from the centre" [հեռավորությունն է մոտակա] two segments go from the centre to i and -i, at "even if it is not" [նույնիսկ եթե այն] both glow. | none new |
| `closing` | A question to think about at home, write the answer in the comments. The numerator of this fraction is x, and its denominator is e to the power x, minus one. At zero we take one, and the function is smooth everywhere. What is the radius of convergence of its series if the centre is zero? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the takeaway card goes to the left as a small card with the three lines in short, at least size 20, and **stays there until the last frame**.<br>2. At "The numerator of this" [Այս կոտորակի համարիչն] `f(x) = x/(e^x - 1)`, `x ≠ 0`; at "At zero we take" [Զրո կետում վերցնում] `f(0) = 1`; its BLUE graph, which lights up at "smooth everywhere" [ամենուրեք ողորկ է].<br>3. At "What is the radius" [Որքա՞ն է նրա շարքի] `x_0 = 0`, `R = ?`; no tick numbers on the axis except 0, no plane. Held 2 s, unanswered, with 'write the answer in the comments'. | `f(x) = x/(e^x - 1)`, `x ≠ 0`, `f(0) = 1`, `x_0 = 0`, `R = ?` |

## The stops

Seconds are estimated from the text at 710 characters a minute; `check_numbers.py` prints them.

| # | beat | from the last stop | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|--------------------|-----------------------|---------------------------------------------|-------|
| 1 | `two_ask` | 65 s (from the start) | **predicts** what a higher degree does to the error at x = 2: it grows | **goes to 0**: carried over from the sine and from x = 1/2; **hardly changes**: judges by the calm graph, but the polynomial does not know the graph out there, it knows only the derivatives at 0 | 6 s |
| 2 | `slip_ask` | 73 s | **finds the slip:** the first wrong sentence of three | **the third**: it is false, everybody sees it, but it follows correctly from the first two; the false premise is the first. **The second**: trusts smoothness more than the own calculation -3, 13, -51 | 8 s |
| 3 | `i_ask` | 95 s | **computes** the terms 1, -i², i⁴ and says the next one: 1, 1, 1, and again 1 | **1; -1; 1**: loses the minus before i², the pattern of x = 1; then the next one is guessed as -1 | 7 s |
| 4 | `centre_ask` | 104 s | **computes** the distance from 1 to i: √2 | **2**: adds the two steps; **1**: only one of the two steps | 6 s |
| 5 | `task_ask` | 91 s | **final task:** finds the singular points of 1/((x - 1)² + 4), the radius √5, and places 2 and 2,5 | **2**: the height of the points only, then 2 is on the edge; **1**: the step to the right only; **"no bound, both inside"**: the denominator has no zero on the axis | 8 s |

What the next minute does with each answer: 1, "it grows" becomes the factor 4 and then the wall in `jump`; 2, the first sentence is
replaced by the check of the remainder term in `rest`; 3, "every term is 1" is the reason why the disc stops at i; 4, √2 is the candidate for
the radius, `why` and `larger` prove it, then x = 2 lies inside; 5 decides about x = 2 and x = 2,5.

`closing` asks a sixth question, without an answer.

## Takeaway card

1. 'Smooth: the P_n exist.' For a fixed x: `P_n(x) → f(x) ⇔ r_n(x) → 0`;
2. power series with centre x₀: `|x - x_0| < R` 'converges absolutely', `|x - x_0| > R` 'diverges', 'at the ends anything is possible' (BLUE);
3. `f = p/q`, polynomials without a common zero, `q(x_0) ≠ 0`: `R = min |a - x_0|` over all complex a with `q(a) = 0` (the a RED), framed;
   small: 'q constant: R = ∞'.

Line 3 is proved in the video for two singular points at the same distance (`why`, `larger`). For all fractions it follows in the same way
from the splitting into simple fractions, for other functions it is a theorem of complex analysis.

## Final task (`task_ask`, `task_answer`)

1/((x - 1)² + 4), centre 0. It is not stop 4 with new numbers: there the singular points were given, here the student has to look for them off
the axis and to find them, 1 ± 2i. The equation (z - 1)² = -4 stands on the card, because eight seconds are short; the root and the distance
are left to do. R = √5 ≈ 2,236, so x = 2 is inside and x = 2,5 outside.

## Closing question (not answered in the video)

x/(eˣ - 1), 1 at 0. The answer is in `BRIEF.md` for us; it is never shown or said. In the build: no plane, no numbers on the axis except 0,
no vertical line, the graph from about -9 to 9 so that nothing special happens at its edge.

## Notes for the build

- **Same scale:** plane and graph share one x scale and one zero. The high point lives from this; the scene asserts it.
- **The axis does not move when the plane opens.** In `plane` the graph first stands with its axis where the real line of the plane will be; then
  it glides down with a copy.
- Taylor coefficients of 1/(1 + x²) at a real centre x₀: a_k = (-1)^k · Im 1/(x₀ - i)^(k+1), stable for every k and x₀ (the checker
  compares it with the derivatives). Used for the polynomial in `breathe`. While the centre slides, no polynomial is shown: a₁₄ changes its sign
  seven times between x₀ = 1 and -0,6, the tails would flap up and down. The sum of the series (= f on the open interval) is calm and says more.
- `breathe`: while the centre goes from 1 to 0, the point 2 leaves the disc exactly at x₀ = 3/4, where R = 5/4 and 3/4 + 5/4 = 2. Compute
  "inside" from the radius, do not type the moment.
- `breathe`: the polynomial of degree 14 with centre 1 does not hug on the whole interval (at -0,41 it is about 0,8 off). Say and show only the
  value at 2.
- `jump`: the flag is measured, not proved, always ≈; "never passes 1" is exact, because at 1 the error is 1/2 for every degree (`rest`).
- `polys` and `two_ask`: the glass must end clearly before 1 and disappear completely before the pause. Any glimpse of a polynomial beyond
  1 answers stop 1.
- `size`: z at distance 0,8, so that the bars fall visibly but slowly: 1; 0,64; 0,41; 0,26; 0,17 (not shown as numbers).
- `left`: at the ends of (-1; 1) our own series diverges (1; 0; 1; 0). The example under it shows that this is not a rule.
- `larger`: for ρ > R the terms at distance ρ are bounded by some M, so |a_n|R^n ≤ M(R/ρ)^n, a geometric progression with sum M/(1 - R/ρ).
- The number i in the voice always stands with a noun («ի թիվը», «ի կետը») except in "i squared" and in "i and minus i".

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook` | Պատը, որը գրաֆիկի վրա չի երևում / P_n-ը n-րդ կարգի Թեյլորի բազմանդամն է |
| `polys` | Ինչո՞ւ։ Քիչ հետո |
| stop 1 | Դադար տվեք և ընտրեք / Ի՞նչ կլինի սխալանքի հետ, երբ աստիճանը մեծանա / կձգտի զրոյի / գրեթե չի փոխվի / կաճի |
| `jump` | սխալանքը |
| stop 2 | Դադար տվեք և գտեք / Եթե ֆունկցիան ամենուրեք ողորկ է, P_n(x) → f(x) ամենուրեք / P_n(2)-ը չի ձգտում f(2)-ին / Ուրեմն ինչ-որ կետում f-ը ողորկ չէ / Ողորկ՝ ունի բոլոր կարգի ածանցյալները / Ո՞ր նախադասությունից է սկսվում սխալը |
| `slip_answer` | P_n-երը գոյություն ունեն |
| `rest` | մնացորդային անդամ / ուրեմն P_2n-ը Թեյլորի բազմանդամն է |
| `plane` | կոմպլեքս հարթություն / Եզակի կետեր՝ հայտարարը զրո է |
| stop 3 | Դադար տվեք և հաշվեք / հաջորդը |
| `size` | գումարները / անդամների մոդուլները |
| `left` | աստիճանային շարք / զուգամիտության շառավիղ / զուգամիտում է բացարձակ / տարամիտում է / թեորեմ 5.1 / -1-ում զուգամիտում է, 1-ում տարամիտում է |
| stop 4 | Դադար տվեք և հաշվեք |
| `why` | շարքը զուգամիտում է |
| `larger` | եթե զուգամիտեր ավելի հեռու կետում / i կետի մոտ գումարը սահմանափակ է |
| `breathe` | կենտրոնը / աստիճանը |
| stop 5 | Վերջին խնդիրը / հայտարարը զրո է, երբ / ներսո՞ւմ, թե՞ դրսում / Դադար տվեք և լուծեք |
| takeaway card | Ողորկությունը տալիս է միայն P_n-երը / Շարքը զուգամիտում է շրջանում / ծայրերում ամեն ինչ հնարավոր է / Անկրճատելի կոտորակ՝ / R-ը հեռավորությունն է մինչև մոտակա եզակի կետը / Եթե q-ն հաստատուն է, R = ∞ |
| closing card | անկրճատելի / Մի հարց տանը մտածելու համար / Պատասխանը գրեք մեկնաբանություններում |

## Length

22 beats, 5605 Armenian characters: 7:54 of voice at 710 characters a minute, 8:29 with the 35 s of thinking time, 8:52 with everything
that the scene adds: 0,6 s after `polys`, 2 s after `jump`, 2,5 s after `plane`, 3 s after `disc`, 0,5 s after `left`, 1 s each after `why` and
`breathe`, 1,5 s after `larger`, 2 s at the end, 0,3 s in which each ring goes and 0,35 s after every beat. 9:00 is passed below 698 characters a minute (the two finished
standalone videos had 711 and 741). The first things to go: "As if a wall stood here", then the hold after `breathe`.
The silent draft of 2026-12-24 is 8:35 long, because its placeholder clips run at 12,5 characters a second.

**Cut from version 1:** the spoken list of values at 1/2, the derivatives at 0 in `hook` (on screen), "and the function is smooth everywhere" and
"let us check" in `slip_answer`, the spoken formula of the remainder and the exponents 8 and 10 in `rest`, the sums at i, the old radius as a dashed
circle, "the smallest is the disc with centre zero", the tables of high degrees and the decimal value of √5 in the final task.

## Changes against the brief

1. **The hook no longer shows the wall.** In the brief all polynomials jump off at -1 and 1 in the first seconds; that answers stop 1 (what
   happens at x = 2) before it is asked. The hook now shows the sine, where the polynomials reach farther and farther, and asks the same of
   the calmer graph. The prediction "it goes to 0" becomes a real temptation, and the wall comes as the answer (`jump`).
2. **Stops 1 and 2 of the brief are one stop.** Everybody computes 1; -3; 13 correctly, so the calculation is the proof of the answer and not a
   stop of its own. In its place stands stop 3, the terms of P₄ at i: short, with a typical sign error, and its result (every term is 1) is
   the reason for the disc.
3. **The friend's slip has three sentences** and the question is where the mistake begins. With the claim alone ("smooth, so equal everywhere") the
   answer is obvious after x = 2; now the obviously false third sentence tempts.
4. **A reason before the disc:** the size of a term depends only on the distance to the centre, and at i no term shrinks. The brief went from
   the picture straight to theorem 5.1. This makes the disc, and with it the symmetric interval, understandable without the root test.
5. **1/(1 - x) comes after the disc,** not before it. Its visible wall on the right is not the interesting part; that it also fails on the calm left
   side is, and that needs the disc.
6. **Stop 4 asks for a distance, not for a radius.** That the distance is the radius is a claim, and it is proved in two halves: not smaller
   (two geometric progressions), not larger (the sum would stay bounded near i).
7. **The flag of `ma_taylor`** is used in `jump`, so that "as if at a wall" has an exact meaning: it never passes 1.
8. "Bad point" is called «եզակի կետ» (singular point), the term of the glossary.

**Left out for length:** x₀ = 3/4 as an example with numbers (it stays in the build notes), the formula of Cauchy and Hadamard, theorem 5.2 by
name, the arctangent, a stop "how far to the left does 1/(1 - x) reach?" (the tempting answer: everywhere). That stop would be a good task
for a site page.
