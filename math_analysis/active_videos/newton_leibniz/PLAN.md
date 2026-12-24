# The area that draws its own graph (script, version 2)

The script of the video `ma_newton_leibniz`: what is said (complete English narration; the Armenian text that will be voiced
is `animations/narration/ma_newton_leibniz.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done
with each finding. Not seen by the owner yet.

`python -I math_analysis/active_videos/newton_leibniz/check_numbers.py` (about 1 s) computes every number of the last column and
every number word of the Armenian text, looks up all anchors, and checks the stops, the big moves and the length.

**Working title:** «Մակերեսը գծում է իր գրաֆիկը» (The area draws its own graph).

**After the video the student can:**

1. sketch the area function from the graph of a function: where it grows, where it is highest, where it is steep;
2. say why its derivative is the function itself at every point of continuity, and what happens at a jump;
3. compute a definite integral as the difference of an antiderivative at the two ends, with the signs right;
4. check the condition of the formula before using it, and use it with a starting value.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 5.5-5.6: theorems 5.1, 5.2, 6.1 (6.2 only in "Rigour" below), printed
pages 159-161. Theorem numbers stand small on the screen; the video works without the book. It is the sequel of `darboux/`: there an
area was caught between two sums without a formula.

## The thread

"The height above is the slope below." It is seen in the sweep, doubted at the end of `read`, proved with one narrow strip, broken at a
jump, turned into the formula, and used by the student in a problem where nothing is written as an integral. The two questions of the
hook, which function it is and whether it can be found without columns, are answered in `harvest`.

## Words

The voice never says the letters f and F: they sound the same in Armenian. F is «մակերեսի ֆունկցիա» (the area function), f is "the
function" or «սկզբնական ֆունկցիա» (the original function), Φ is «նախնական» (an antiderivative). "Wall" («պատ») is the right end of the
area. "Column", "lower", "upper", "exact bounds", "growth" («աճ») are the words of the Darboux video.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | area above the axis, counted with a plus; the lower column of a strip (as in `darboux/`); in the last task water flowing in |
| ORANGE | area below the axis, counted with a minus; in the last task water flowing out |
| RED | the difference between the upper and the lower column of a strip, the same meaning as in `darboux/`, and nothing else |
| INK | both graphs: f thin in the upper plot, F thick with a glow in the lower one; Φ thin, without a glow; formulas, words |
| MUTED | axes, ticks, the guide through both plots, ghosts |

The moving wall and the tangent below it always have the same colour, BLUE above the axis and ORANGE below it: one number, seen once
as a height and once as a slope. A wrong option gets an INK cross, the right one an INK check. ORANGE is the upper column in the Darboux
video; here it means "minus", so the upper column is an INK outline whose part above the lower one is RED.

## Fixed places on the screen

- **Upper plot,** left: the function f over the axis t, with the area and the wall.
- **Lower plot,** directly below it: F over the axis x. Both plots have the same horizontal scale and the same left edge, and one row of
  tick names between them, so that one vertical MUTED guide at the wall runs through both. The point on F hangs on this guide. The name of
  the lower graph, F(x) with its integral, stands at its upper left.
- **At the side,** right of the lower plot and at its scale: in `sweep` three small bars, plus, minus, plus (what the area has gained and lost);
  in the last task the tank. The place of the scale in the Darboux video.
- **Panel,** right: formulas and numbers; the question cards take its place. In the strip beats the lens (the strip enlarged) has the
  upper half of the panel. The pause sign with its ring always stands at the same spot of the panel (`task_ask` of the skew lines video).
- **One line at the bottom** for a condition or a theorem, usually empty.

## The curves (exact)

| where | function | area function |
|-------|----------|---------------|
| `hook`, `strip_ask` to `thinner`, `harvest` | t² | x³/3; the wall goes to 1, the axis to 1,25 |
| `rule` to `read`, `harvest` | cos t on [0, 2π] | sin x |
| `theorem`, `constant`, `formula` | 1 + 0,8 sin(1,5t) on [0, 4], letters only | x + (8/15)(1 - cos(1,5x)); Φ is the same graph 1,3 higher. The strip: x = 1,6, h = 0,6, there f falls from 1,54 to 0,87 |
| `jump_ask`, `jump_answer` | 1 on [0, 1), 3 on [1, 2] | x, then 3x - 2 |
| `arch_ask`, `arch_answer` | sin t on [0, π] | not drawn |
| `slip_answer` | 1/t² on [-1, 1], plot cut off at height 8; below it -1/t, cut off at about 4 and -4 | none |
| `task_ask`, `task_answer` | straight lines through (0, 0), (1, 2), (2, 0), (3, -1), (4, 0) | V = 3 + area: 3, 4, 5, 4,5, 4 at 0, 1, 2, 3, 4 |

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_newton_leibniz -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The area under a parabola can be caught between two sums of columns. But that is a lot of work for one number. Now let us move the right wall. At every moment the area is a number, and below we mark it as the height of a point. In this way the area draws its own graph. Which function is this, and can we find it without columns? | 1. At "The area under a parabola" [Պարաբոլի տակ] the upper plot with the parabola, its area up to 1; the title on the panel; at "two sums of columns" [սյուների երկու գումարի] eight columns from below in BLUE and eight from above in INK outlines, between them RED, as in the Darboux video.<br>2. At "Now let us move" [Հիմա շարժենք] the columns fade; the wall stands at 1 and goes back to 0.<br>3. At "and below we mark it" [և այն ներքևում] the lower plot; the guide runs from the wall down, on it a glowing point; the wall sets off, the BLUE area behind it.<br>4. At "the area draws its own graph" [մակերեսը գծում է իր գրաֆիկը] the trace of the point is lit; the wall reaches 1.<br>5. At "Which function is this" [Ի՞նչ ֆունկցիա է սա] a question mark at the lower curve and one at the height of its last point. No number, no formula for the lower curve. | `y = t²` |
| `rule` | Let us take the cosine on the segment from zero to two pi. Let us denote the place of the wall by x. We will call the area from zero to x the area function. Above the axis we count the area with a plus, below it with a minus. At the start the wall is at the point zero, and the area is zero. | 1. At "Let us take the cosine" [Վերցնենք կոսինուսը] both plots new: the cosine above, an empty lower plot below, the multiples of π/2 in the row between them.<br>2. At "the place of the wall" [Պատի տեղը] the wall at 0 with the letter x; the axis of the upper plot is named t.<br>3. At "the area from zero to x" [Զրոյից մինչև իքս] the definition on the panel with 'the area function' over it; under it 'x: the place of the wall, t: the letter under the integral'.<br>4. At "Above the axis" [Առանցքից վերև] a BLUE plus over the axis, at "below it with a minus" [ներքև՝ մինուս] an ORANGE minus under it. Only the signs, no area is filled yet.<br>5. At "At the start" [Սկզբում պատը] the glowing point stands at the origin of the lower plot. | `f(t) = cos t`; `F(x) = ∫_0^x f(t) dt`; `0 ≤ x ≤ 2π`; `F(0) = 0` |
| `predict_ask` | The wall will go as far as two pi. Where will the area function be largest? First option: at the point zero, under the top of the cosine. Second: at the point pi over two, where the cosine passes through zero. Third: at the point two pi, at the end of the way. Pause and choose. | 1. At "The wall will go" [Պատը կհասնի] a MUTED arrow along the axis from 0 to 2π; the wall does not move.<br>2. At "Where will" [Որտե՞ղ կլինի] the question card.<br>3. At "First option" [Առաջին տարբերակ] option a, a letter a at 0 between the plots; at "Second" [Երկրորդ՝ պի] option b at π/2; at "Third" [Երրորդ՝ երկու] option c at 2π. The three letters look alike, nothing is lit.<br>4. At "Pause and choose" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The lower plot is empty but for the point at 0. | `x = 0`; `x = π/2`; `x = 2π` |
| `sweep` | The second is right. Let us move the wall. The cosine is positive, every new strip is added, and the area grows. The strips get lower, and the growth slows down. At the point pi over two the height of the strip is zero: so far this is the highest place. Now the strips are below the axis and are subtracted: the area falls. At the point pi the plus and the minus are equal, the area is zero. It falls as far as three pi over two, then it grows again. But this growth only brings back what was lost: at the end the area is zero again. | **The high point.** Panel: only the definition, so that both plots and the bars at the side can be read.<br>1. At "The second is right" [Ճիշտ է երկրորդը] the check on b; the card leaves.<br>2. At "Let us move the wall" [Շարժենք պատը] the wall starts, slowly; BLUE fills, the point below rises and draws; at the side a BLUE bar grows to the height of the point. The newest strip is a little brighter than the rest.<br>3. At "The strips get lower" [Շերտերը ցածրանում են] the wall is near π/3; the wall itself is seen shrinking.<br>4. At "At the point pi over two" [Պի երկրորդ կետում] the wall has arrived and rests until step 5: it has no height left; below a mark at the point, **it stays until the end of the beat**. No number: 1 comes in `harvest`.<br>5. At "Now the strips" [Հիմա շերտերն] the wall goes on, ORANGE hangs under the axis, the point comes down; at the side an ORANGE bar hangs down from the top of the BLUE one.<br>6. At "At the point pi" [Պի կետում] the wall rests 1 s at π; the BLUE region and the ORANGE one, its mirror image, pulse together, the point stands on the axis.<br>7. At "It falls as far as" [Նվազում է մինչև] on to 3π/2; at "then it grows again" [հետո նորից աճում] BLUE again, at the side a second BLUE bar from the lowest place up.<br>8. At "only brings back" [միայն հետ է բերում] the third bar comes back to the zero line, exactly as high as the ORANGE one went below it; at "at the end the area is zero" [վերջում մակերեսը] the wall is at 2π; the letters a and c get crosses, b a check at the marked top. | `F(π) = 0`; `F(2π) = 0` |
| `read` | The lower graph looks like a sine. Where the cosine is large, the lower graph rises steeply. Where it is zero, below the tangent is horizontal. It looks as if the height above is the slope below. But is this exact? | 1. At "looks like a sine" [նման է սինուսի] 'sine?' at the lower graph, with the question mark.<br>2. At "Where the cosine is large" [Որտեղ կոսինուսը մեծ է] the guide goes to π/6: the wall as a BLUE height; at "the lower graph rises" [ներքևի գրաֆիկը կտրուկ] a BLUE tangent below, the height on the panel.<br>3. At "Where it is zero" [Որտեղ զրո է] the guide glides to π/2, height 0, the tangent turns horizontal.<br>4. At "the height above" [վերևի բարձրությունը] wall and tangent travel on together as far as π, where both are ORANGE and the tangent goes down; on the panel 'height above' and 'slope below' with an equals sign.<br>5. At "But is this exact" [Բայց ճշգրի՞տ] a question mark over the equals sign. | `cos(π/6) ≈ 0,87`; `cos(π/2) = 0`; `cos π = -1` |
| `strip_ask` | Let us check on the parabola. x is one. Let us shift the wall to the right by one tenth. The narrow strip that is added is caught between two columns, a lower and an upper one. Divide the area of the strip by its width. Between which two numbers will the answer be? Pause and compute. | 1. At "on the parabola" [Ստուգենք պարաբոլի] both plots with the parabola and its area up to 1; at "x is one" [Իքսը մեկ է] the wall there.<br>2. At "Let us shift the wall" [Պատը տեղաշարժենք] a new strip of width h; the lens opens on it, in the upper half of the panel, with t² written in it.<br>3. At "caught between two columns" [բռնված է երկու սյան միջև] in the lens the lower column in BLUE, on it the RED piece up to the upper column; the graph crosses the RED piece. Under the two edges stand 1 and 1,1, at the two heights question marks.<br>4. At "Divide the area" [Շերտի մակերեսը բաժանեք] the quotient with its two empty places, its numerator named 'area of the strip'.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `f(t) = t²`; `x = 1`; `h = 0,1`; `? < (F(1,1) - F(1))/0,1 < ?` |
| `strip_answer` | Between one and one point two one. The width cancels, and the heights of the columns remain: the values of the parabola at the two ends of the strip. | 1. At "Between one" [Մեկի և] the two question marks in the lens become heights, the two empty places are filled.<br>2. At "The width cancels" [Լայնությունը կրճատվում է] two lines, lower and upper column, the width crossed out above and below.<br>3. At "the values of the parabola" [պարաբոլի արժեքները] the left end of the strip is lit, then the right end with its square; small under it, with an INK cross, the two undivided areas, 'these are the areas of the columns'. | `1 · 0,1 / 0,1 = 1`; `1,21 · 0,1 / 0,1 = 1,21`; `1,1² = 1,21`; `1 < (F(1,1) - F(1))/0,1 < 1,21`; `1 · 0,1 = 0,1`; `1,21 · 0,1 = 0,121` |
| `thinner` | Let us make the strip narrower. With a step of one hundredth the upper number is already about one point zero two. When the step tends to zero, both numbers tend to one, to the value of the parabola at this point. So the quotient tends to one too. When we move the wall to the left, we get the same limit. And the strip is the growth of the area function, so this limit is its derivative. | 1. At "make the strip narrower" [Շերտը նեղացնենք] h shrinks; the lens zooms in with it, so the strip looks as wide as before and **only the RED piece gets lower**.<br>2. At "already about" [վերին թիվն արդեն] h = 0,01, the new line in the place of the old one.<br>3. At "When the step tends to zero" [Երբ քայլը ձգտում է] the RED piece goes to a line; at "both numbers tend to one" [երկու թիվն էլ] the limit under the line.<br>4. At "So the quotient" [Ուրեմն մեկի է] in the lower plot the tangent at the point, BLUE like the wall.<br>5. At "When we move the wall to the left" [Պատը ձախ շարժելիս] the strip lies left of the wall, in the lens the lower column is now on its left side; the bound for negative h; it narrows again and stays to the end.<br>6. At "And the strip is the growth" [Իսկ շերտը] the strip above and the step of F below pulse together; at "this limit is its derivative" [այդ սահմանը դրա ածանցյալն] the limit as F'(1), the wall and the tangent both BLUE. | `h = 0,01`; `1 < (F(1,01) - F(1))/0,01 < 1,0201`; `1,0201 ≈ 1,02`; `(1+h)² ≤ (F(1+h) - F(1))/h ≤ 1, -1 < h < 0`; `F'(1) = lim (F(1+h) - F(1))/h = 1 = f(1)` |
| `theorem` | In general too the growth is the strip, and the quotient is caught between the exact lower and upper bounds of the function on the strip. If the function is continuous at the point x, both bounds tend to its value. So the derivative of the area function at this point is the value of the function. The height above is the slope below. | 1. At "In general too" [Ընդհանուր դեպքում] a general graph on [a, b], letters instead of numbers; the lower graph is named with the integral from a to x; **the line that carries the proof: growth = strip**, with 'h is not 0, x + h in [a, b]'.<br>2. At "the exact lower and upper bounds" [ճշգրիտ ստորին և վերին եզրերի] the two levels m_h and M_h in the lens with their definitions on I_h, the closed segment between x and x + h; then the chain.<br>3. At "If the function is continuous" [Եթե ֆունկցիան իքս կետում] the condition in the bottom line; at "both bounds tend" [երկու եզրն էլ] the levels close in on f(x), h goes to 0.<br>4. At "So the derivative" [Ուրեմն մակերեսի] the framed result for a < x < b, 'theorem 5.2' small beside it; under it one line for h < 0: the two minus signs cancel.<br>5. At "The height above" [Վերևի բարձրությունը] wall and tangent pulse together; 'height above = slope below' without the question mark. | `F(x) = ∫_a^x f(t) dt`; `F(x+h) - F(x) = ∫_x^{x+h} f(t) dt`; `h ≠ 0, x + h ∈ [a, b]`; `m_h = inf f on I_h`; `M_h = sup f on I_h`; `m_h ≤ (F(x+h) - F(x))/h ≤ M_h`; `m_h → f(x), M_h → f(x), h → 0`; `F'(x) = f(x), a < x < b`; `h < 0: (-∫_{x+h}^x f)/(-abs(h)) = 1/abs(h) · ∫_{x+h}^x f` |
| `jump_ask` | And if the function is not continuous? In the left half of the segment it is one, in the right half three. What will happen to the area function in the middle? First option: it will have a jump too. Second: it will not have a jump, but a corner. Third: it will stay smooth. Pause and think. | 1. At "And if the function" [Իսկ եթե ֆունկցիան] new plots.<br>2. At "In the left half" [Հատվածի ձախ կեսում] the two steps, hollow dot at the left one, filled dot at the right one. No area, the lower plot is empty.<br>3. At "What will happen" [Ի՞նչ կլինի] the card, and three MUTED guides through both plots at 1 - h, 1 and 1 + h, with their names.<br>4. At "First option" [Առաջին տարբերակ] a, 'a jump'; at "Second" [Երկրորդ՝ թռիչք] b, 'a corner'; at "Third" [Երրորդ՝ կմնա] c, 'smooth: no jump, no corner'. In words, no small pictures.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `f(t) = 1, 0 ≤ t < 1`; `f(t) = 3, 1 ≤ t ≤ 2` |
| `jump_answer` | The second. On both sides of the middle a narrow strip has a small area, at most three times its width, so there is no jump. But from the left the slope is one, from the right three, and no derivative exists. For an integrable function the area function is always continuous, but the derivative is guaranteed only at points of continuity. | 1. At "The second" [Երկրորդը] the check on b.<br>2. At "On both sides of the middle" [Մեջտեղի երկու կողմում] the two strips between the guides, the bound on the panel; both get narrower and go to nothing; cross on a.<br>3. At "But from the left" [Բայց ձախից] the wall sweeps from 0 to 2 and draws the two straight pieces, they meet; at "from the right three" [աջից՝ երեք] both slopes at the corner; cross on c.<br>4. At "For an integrable function" [Ինտեգրելի ֆունկցիայի] the same bound with K in the place of 3, 'F is continuous', 'theorem 5.1'; at "but the derivative" [իսկ ածանցյալը] the second line, 'f is continuous at x' and the derivative. | `abs(F(1+h) - F(1)) ≤ 3 · abs(h)`; `F'_-(1) = 1`; `F'_+(1) = 3`; `abs(F(x+h) - F(x)) ≤ K · abs(h)`; `K = sup abs(f) on [a, b]`; `F'(x) = f(x)` |
| `constant` | Let us assume that the function is continuous on the whole segment. Then the derivative of the area function is our function everywhere. Such a function is called an antiderivative. And the others? The difference of two antiderivatives has the derivative zero, and by Lagrange's theorem it has the same value at any two points. So the others are the same graph, shifted up or down. | 1. At "continuous on the whole segment" [անընդհատ է ամբողջ հատվածում] the general graph of `theorem` again; the condition on [a, b] in the bottom line, it stays there until the end of `formula`.<br>2. At "Then the derivative" [Այդ դեպքում] the derivative inside, and under it the one-sided derivatives at the two ends.<br>3. At "is called an antiderivative" [կոչվում է նախնական] the word at the lower graph.<br>4. At "And the others" [Իսկ մյուսնե՞րը] a second curve, Φ, with a question mark.<br>5. At "The difference of two" [Երկու նախնականի] D = Φ - F and its derivative; at "by Lagrange's theorem" [ըստ Լագրանժի] two points u < v with their two arrows from F up to Φ, and the line with ξ between them, 'D is continuous on [u, v] and has a derivative inside'.<br>6. At "the same graph" [նույն գրաֆիկն են] the two arrows are the same length: C; Φ is F shifted. | `F'(x) = f(x), a < x < b`; `F'_+(a) = f(a), F'_-(b) = f(b)`; `D = Φ - F, D' = f - f = 0`; `D(v) - D(u) = D'(ξ)(v - u) = 0`; `u < ξ < v`; `Φ(x) = F(x) + C` |
| `formula` | Let us take any one of them. At the left end the area is zero, and the value of the antiderivative is just the shift. At the right end it is the area plus the same shift. From the right one we subtract the left one: the area remains. So the integral is the difference of the values of an antiderivative at the two ends. This is the Newton-Leibniz formula. | 1. At "any one of them" [որևէ մեկը] F and Φ stay, the points u and v leave.<br>2. At "At the left end" [Ձախ ծայրում] at a: the point of F on the axis, the arrow C up to Φ.<br>3. At "At the right end" [Աջ ծայրում] at b: a BLUE bar as high as F, it is the area, and on it the same arrow C.<br>4. At "From the right one" [Աջից հանենք] the left arrow glides to b onto the right one and both go out; the BLUE bar stands alone.<br>5. At "So the integral" [Ուրեմն ինտեգրալը] the framed formula on the panel, under it what Φ is: 'an antiderivative of f on [a, b]'; the continuity stands in the bottom line.<br>6. At "Newton-Leibniz" [Նյուտոն-Լայբնիցի] the name over it, 'theorem 6.1' small. 1 s of silence. | `F(a) = 0`; `Φ(a) = C`; `Φ(b) = F(b) + C`; `∫_a^b f(t) dt = Φ(b) - Φ(a)` |
| `harvest` | Let us go back to the parabola. t cubed divided by three is an antiderivative of t squared. At the point zero it is zero, so the area had drawn exactly this function. At the right end the area is one third, and no column was needed. And the sine is that antiderivative of the cosine which is zero at the point zero. So our guess was right. | 1. At "back to the parabola" [Վերադառնանք պարաբոլին] the last picture of `hook` with its two question marks.<br>2. At "t cubed" [տե խորանարդը] the derivative that checks it.<br>3. At "exactly this function" [հենց այս ֆունկցիան] the formula runs along the lower curve in the place of its question mark.<br>4. At "the area is one third" [մակերեսը մեկ երրորդ է] the subtraction, and the number in the place of the second question mark.<br>5. At "And the sine" [Իսկ սինուսը] the last picture of `sweep` with 'sine?'; the line on the panel.<br>6. At "our guess was right" [ճիշտ էինք կռահել] the question mark after 'sine' goes; the formula runs along the lower graph, and now its heights are known: 1 and -1. | `(t³/3)' = t²`; `F(x) = x³/3 - 0 = x³/3`; `F(1) = 1/3`; `(sin t)' = cos t`; `F(x) = sin x - sin 0 = sin x`; `F(π/2) = 1`; `F(3π/2) = -1` |
| `arch_ask` | Now you compute. How large is the area under one arch of the sine, on the segment from zero to pi? Minus cosine is an antiderivative of the sine. Pause and compute. | 1. At "Now you compute" [Հիմա հաշվեք դուք] one plot instead of two.<br>2. At "one arch of the sine" [սինուսի մեկ կամարի] the arch, pale BLUE below it, the integral with a question mark.<br>3. At "Minus cosine" [Սինուսի նախնական է] the antiderivative and the two values of the cosine; the formula of `formula` in one line above.<br>4. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `∫_0^π sin t dt = ?`; `(-cos t)' = sin t`; `cos 0 = 1`; `cos π = -1`; `∫_a^b f(t) dt = Φ(b) - Φ(a)` |
| `arch_answer` | Exactly two. At the right end minus cosine is one, at the left end minus one. From one we subtract minus one. If you got zero, one of the minuses was lost. Always check the sign: the arch is above the axis, so the area is positive. | 1. At "Exactly two" [Ճիշտ երկու] the number in the arch.<br>2. At "At the right end" [Աջ ծայրում] the first value, at "at the left end" [ձախում՝ մինուս մեկ] the second with its brackets, then the result.<br>3. At "If you got zero" [Եթե ստացաք զրո] the wrong line with an INK cross, the lost minus is ringed.<br>4. At "Always check the sign" [Միշտ ստուգեք նշանը] a small frame at the arch, 'positive area' with a check beside 2. The arch stands still. | `-cos π - (-cos 0) = 1 - (-1) = 2`; `1 - 1 = 0`; `2 > 0` |
| `slip_ask` | Let us check my friend's solution in the same way. One over t squared is positive, but on the segment from minus one to one my friend got minus two. Which step is wrong: the differentiation, the subtraction or the use of the formula? Pause and check. | 1. At "my friend's solution" [ընկերոջս լուծումը] the heading, no plot.<br>2. At "One over t squared" [Մեկ բաժանած տե] the function with its sign; at "minus two" [մինուս երկու] the whole line of the friend, integral, brackets, -2, and beside it the small frame of `arch_answer`, 'positive area' with a question mark.<br>3. At "the differentiation" [ածանցո՞ւմը] step a with its line; at "the subtraction" [հանո՞ւմը] step b; at "the use of the formula" [բանաձևի կիրառումը] step c, the equality of the integral and the brackets.<br>4. At "Pause and check" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. No graph and no condition on the screen: they would answer. | `1/t² > 0`; `∫_{-1}^1 dt/t² = [-1/t]_{-1}^1 = -2`; `(-1/t)' = 1/t²`; `-1/1 - (-1/(-1)) = -1 - 1 = -2`; `∫_{-1}^1 dt/t² = [-1/t]_{-1}^1` |
| `slip_answer` | The use of the formula. The differentiation and the subtraction are right. But near zero our function is not bounded, so on this segment the integral does not exist. The antiderivative we found is two separate pieces too, and the difference of its ends is not an area. First check that the function is continuous on the whole segment. | 1. At "The use of the formula" [Բանաձևի կիրառումը] a frame and an INK cross at step c: this is the wrong one; at "are right" [ճիշտ են] checks on the two other lines, 't is not 0' beside the first.<br>2. At "near zero" [զրոյի մոտ] the graph of 1/t² in the upper plot, two branches that leave it through the top, a dashed line at 0; arrows show that they go on; 'not bounded' on the panel.<br>3. At "the integral does not exist" [ինտեգրալը գոյություն չունի] the friend's integral is crossed out, not only its value.<br>4. At "The antiderivative we found" [Գտնված նախնականն էլ] below the graph of -1/t, two pieces that do not meet; at "the difference of its ends" [ծայրերի տարբերությունը] dots at its two ends and the arrow -2 between them, across the gap, with an INK cross.<br>5. At "First check" [Նախ ստուգեք] the condition as one line, 'enough for our formula', and that 0 breaks it here. | `t ≠ 0`; `∫_{-1}^1 dt/t²`; `-1/t`; `-2`; `0 ∈ [-1, 1]` |
| `task_ask` | The last problem. There are three litres of water in a tank. The graph shows how many litres flow in per minute; below the axis the water flows out. At most how many litres of water will there be in the tank during the four minutes? Pause and solve. | 1. At "The last problem" [Վերջին խնդիրը] the heading; at "three litres of water" [երեք լիտր ջուր] the tank at the side with its level at 3.<br>2. At "The graph shows" [Գրաֆիկը ցույց է տալիս] the upper plot, axes 'minutes' and 'litres per minute', the broken line with its ticks 1, 2, 3, 4 and its heights 2 and -1; 'continuous on [0, 4]'.<br>3. At "below the axis" [առանցքից ներքև] 'flows in' over the axis, 'flows out' under it. No area is filled.<br>4. At "At most how many" [Ամենաշատը քանի՞] the question; all data once more on the card.<br>5. At "Pause and solve" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. The level does not move, the lower plot has only its starting point at 3. | `V(0) = 3`; `0 ≤ t ≤ 4`; `2`; `-1` |
| `task_answer` | Five. As long as the graph is above the axis, the water increases. The area of the first triangle is two, three plus two is five. Then one litre flows out, and four remain at the end. | 1. At "Five" [Հինգ] the number at the question.<br>2. At "above the axis" [առանցքից վերև] the wall goes from 0 to 2, BLUE; the level of the tank rises, the lower graph starts at height 3 and climbs with it.<br>3. At "The area of the first triangle" [Առաջին եռանկյան] the two lines; the top of the lower graph stands under the zero of the upper one, the guide runs through both.<br>4. At "Then one litre" [Հետո մեկ լիտր] the wall goes on to 4, ORANGE, the level falls to 4.<br>5. In the last words and 2 s of silence the largest amount keeps its mark and the two wrong answers come with INK crosses, 'the start is missing' and 'the water that flows out was added'. | `1/2 · 2 · 2 = 2`; `3 + 2 = 5`; `1/2 · 2 · 1 = 1`; `5 - 1 = 4`; `2`; `3 + 2 + 1 = 6`; `V(x) = V(0) + ∫_0^x f(t) dt` |
| `takeaway` | Let us sum up. The area with a moving wall is a new function. Where the original function is continuous, the derivative of the new one is the original one. And if the original one is continuous on the whole segment, the integral is the difference of the values of any antiderivative at the two ends. | The takeaway card (below), each line with a small picture at its left.<br>1. At "with a moving wall" [Շարժվող պատով] line 1, its picture is the sweep in small.<br>2. At "Where the original function" [Որտեղ սկզբնական] line 2, framed; condition first, then the formula.<br>3. At "And if the original one" [Իսկ եթե սկզբնականն] line 3, framed; again the condition first. | `F(x) = ∫_a^x f(t) dt`; `F'(x) = f(x), a < x < b`; `∫_a^b f(t) dt = Φ(b) - Φ(a)` |
| `closing` | A question to think about at home, write the answer in the comments. Let us change the value of a continuous function at only one point. Will the area function change? And will its derivative at this point be equal to the new value of the function? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**, readable; at the right the open question.<br>2. At "Let us change the value" [Անընդհատ ֆունկցիայի արժեքը] a small graph; one dot is lifted off it at c, a hollow place stays behind; the changed function is named g.<br>3. At "Will the area function" [Կփոխվի՞ մակերեսի] question 1 with G, the area function of g; at "And will its derivative" [Իսկ դրա ածանցյալն] question 2; 'write the answer in the comments' and the credit line. 2 s of silence after the voice. No area, no lower plot, nothing that answers. | `a < c < b`; `G(x) = ∫_a^x g(t) dt`; `G = F ?`; `G'(c) = g(c) ?` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring (look and place of
`task_ask` in the skew lines video) starts after the last syllable and runs the full length of the table. During it nothing moves but the
ring, and everything the task needs is on the screen.

<!-- stops:ma_newton_leibniz -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `predict_ask` | 67 | 7 | predicts from the graph of f alone where the area function is largest | a) at 0, under the top: mixes the height of f with the amount of area; there the area has not even begun. c) at 2π: "area only piles up", true for the parabola of the hook; here a part is subtracted and at the end nothing is left | `sweep` shows it; `task_ask` needs the same idea without help |
| 2 | `strip_ask` | 78 | 8 | squares 1,1 and sees that the width cancels | 0,1 and 0,121: the areas of the columns, not divided. 1 and 1,1: the ends of the strip instead of the heights, the square forgotten | `thinner`: the upper number 1,21 becomes 1,0201 and goes to 1 |
| 3 | `jump_ask` | 90 | 6 | predicts what a jump of f does to F | a) a jump too: the picture of f is carried over to F, but a narrow strip has almost no area. c) smooth: "the area always runs smoothly"; the slope is the height of f, and it jumps from 1 to 3 | `jump_answer` and the condition in `constant` |
| 4 | `arch_ask` | 118 | 7 | first use of the formula, three minuses in one line | 0: 1 - 1, the minus of the antiderivative at the left end is lost. -2: left minus right | `slip_ask`: the test "positive area" is what makes the friend's -2 impossible |
| 5 | `slip_ask` | 36 | 8 | checks a derivative and a subtraction, both short, and so finds the step that is not allowed | a) or b): the answer -2 is impossible, so one looks for a slip in the calculation; both lines are right | `slip_answer`; the condition stands on the takeaway card |
| 6 | `task_ask` | 42 | 8 | reads the highest place off a graph without a formula, takes one area and adds the start | 2: the area without the 3 litres at the start. 6: both triangles added, "area is always positive". 4: the amount at the end, not the largest | the final task |

Stops 4, 5 and 6 are close together on purpose: the last third of the video belongs to the student.

## Takeaway card

1. F(x), the integral from a to x: above the axis plus, below it minus;
2. f is integrable on [a, b] and continuous at the point x, a < x < b: F'(x) = f(x) (framed);
3. f is continuous on [a, b], Φ is its antiderivative there: the integral is Φ(b) - Φ(a) (framed).

It stays, small but readable (effective size at least 20), beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

Only the graph is given: up to 2 and back to 0 in the first two minutes, down to -1 and back in the next two. The amount of water has this
graph as its derivative, so it is largest where the graph goes from plus to minus, at the second minute: 3 + 2 = 5 litres. At the end 4.
The same data as in the brief (F(2) = 2 highest, F(4) = 1) with a starting value of 3. One question, the largest amount; the amount at the
end is in the answer.

## Closing question (not answered in the video)

One value of a continuous function f is changed, the changed function is g. The answer, for us: its area function G does not change, G = F, so
G'(c) is still the old value f(c) and not the new one g(c); G'(c) exists although g is not continuous at c. Nothing in the video says or
shows it. That is why `jump_answer` says "guaranteed only at points of continuity" and never "exists only there".

## Rigour, for the build

- **"Area" is signed** from `rule` on: plus above, minus below. For f ≥ 0 it is the area in the ordinary sense.
- **F is a function of the wall,** a ≤ x ≤ b; t is the letter under the integral. The upper axis is named t, the lower one x.
- **Growth = strip:** F(x + h) - F(x) is the integral from x to x + h. For h < 0 it is minus the integral from x + h to x, and h = -|h|: the
  quotient is again the mean of f over I_h, so the chain holds with the same signs.
- **Inside and at the ends:** F'(x) = f(x) for a < x < b; at a and b only one side exists, F'_+(a) = f(a) and F'_-(b) = f(b). "Everywhere" in
  the voice of `constant` is read with these two lines on the screen.
- **In the strip beats f increases,** so its bounds are the values at the two ends. F(1,1) - F(1) is not computed: at this point no
  formula for F is known. (It is 0,331/3, the quotient about 1,1033; with h = 0,01 about 1,0100.)
- **`sweep` and `read`** draw the sine before it is proved; the voice says "looks like", no height of the lower graph has a number but the
  two zeros, which follow from the mirror images. The question marks at 'sine?' and at the equals sign go only in `harvest` and `theorem`.
- **The highest place:** at π/2 the voice says "so far". That nothing later is higher follows from the last growth: it takes back exactly the
  loss below zero.
- **`jump_answer`:** the bound holds for both signs of h; 3 is the largest value of f. The general bound is K|h| with K = sup |f| (theorem 5.1).
- **`constant`:** D = Φ - F is continuous on [a, b] and has the derivative 0 inside, so for any u < v by Lagrange's theorem D(v) = D(u).
- **"Not every integrable function has an antiderivative":** the video claims an antiderivative only for continuous f. The function of
  `jump_ask` is integrable and has none; this is not said.
- **`slip_answer`:** continuity on the whole segment is what our formula asks for; it is enough, not necessary (theorem 6.2: f integrable, Φ
  continuous on [a, b], Φ' = f up to finitely many points). Here two things fail: 1/t² is not bounded near 0, so it is not integrable on
  [-1, 1] whatever value is given at 0, and -1/t lives on two separate pieces and cannot be made continuous at 0. 'Integral' means the
  definite integral of the course; improper integrals come later.
- **`-1/t`** is an antiderivative on each side of 0, not on [-1, 1]. That is why step a speaks of the differentiation, which is right for
  t ≠ 0, and not of the antiderivative.

## Notes for the build

- One helper for the pair of plots with wall, area, guide and point; it is used in all beats but `slip_ask`, `takeaway` and `closing`.
- `sweep`: inside each quarter the speed is constant. F is computed as sin x, not summed up. The bars at the side have the scale of the lower
  plot: their moving end is always at the height of the point.
- The lens shows heights from the axis up at a fixed scale: the RED piece is 0,21 high on a column of 1. In `thinner` only the horizontal
  scale changes.
- The columns of `hook` are the ones of the Darboux video for eight parts.
- The tank is a plain rectangle with a level line and the ticks 3, 4, 5; it has the scale of the lower plot, so level and graph move at the
  same height.

**Settled in the code** (`animations/scenes/ma_newton_leibniz_narrated.py`, pictures in `ma_newton_leibniz_stage.py`), where it adds to the table:

- `sweep`: "what is lost" is seen at the side: the BLUE bar goes up, the ORANGE one hangs from its top, the second BLUE one comes back to the
  zero line. The verdict on the three options stands also as three lines on the panel.
- `read`: height and slope are two live numbers, joined by a bracket with the equals sign and the question mark. The lower graph stays
  complete when the wall goes back.
- Strip beats and `theorem`: a BLUE bar in the lower plot shows the growth of F over the strip. For h = 0,1 a secant of x³/3 cannot be told
  from the tangent, so the secant that turns into the tangent comes in `theorem` only, where h = 0,6.
- `thinner`: for "the step tends to zero" h starts once more from 0,1, so that the RED piece is seen going to nothing.
- `theorem`: I_h is the thick segment under the strip in the lens.
- `strip_ask` to `theorem`: the lens has its own fixed vertical scale; f is monotone on every strip shown, so the bounds are the values at
  its ends.
- `slip_ask`: a sheet with the friend's lines at the left, no plots. In `slip_answer` the three steps move to the panel as a short list.
- `task_ask`: axes and starting point of the lower plot are visible, so that the student can sketch.
- Round against still pictures (24 Dec): what the voice names answers at that word, with no new order, numbers or stops. `rule`: the
  arcs above and below the axis light up BLUE and ORANGE (no area is filled before `sweep`), F(0) = 0 at the point. `sweep`: at π/2 the height
  runs along the graph down to nothing, then the level of the maximum is drawn; at π the two equal bars light up. `strip_answer`: the lens
  lights the lower column, the upper one, the width, the two heights. `constant`: height above and slope below run over [a, b] together; the
  tangents of both antiderivatives run in parallel; u and v move and the two arrows keep their length. `formula`: the BLUE bar rises
  to stand between Φ(a) and Φ(b). `harvest`: the wall goes to 0 and draws the graph again. `slip_ask`: the frame 'positive area' of the arch
  comes along without its tick, the question mark comes with -2. `takeaway`: the three small pictures move, the lines are underlined.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերեսը գծում է իր գրաֆիկը |
| `rule` | մակերեսի ֆունկցիա / x՝ պատի տեղը / t՝ ինտեգրալի տակի տառը |
| `predict_ask` | Որտե՞ղ է մակերեսի ֆունկցիան ամենամեծը / ա) զրո կետում / բ) π/2 կետում / գ) 2π կետում / Դադար տվեք և ընտրեք |
| `read` | սինո՞ւս / վերևի բարձրությունը / ներքևի թեքությունը |
| `strip_ask` | Ո՞ր երկու թվի միջև է / շերտի մակերեսը / Դադար տվեք և հաշվեք |
| `strip_answer` | սյուների մակերեսներն են |
| `theorem` | աճը շերտն է / f-ն ինտեգրելի է [a, b] հատվածում և անընդհատ է x կետում / Թեորեմ 5.2 |
| `jump_ask` | Ի՞նչ կլինի մեջտեղում / ա) թռիչք / բ) անկյուն / գ) ողորկ՝ ո՛չ թռիչք, ո՛չ անկյուն / Դադար տվեք և մտածեք |
| `jump_answer` | f-ն ինտեգրելի է. F-ն անընդհատ է / f-ն անընդհատ է x կետում / Թեորեմ 5.1 |
| `constant`, `formula` | f-ն անընդհատ է [a, b] հատվածում / նախնական / ծայրերում՝ միակողմանի / Նյուտոն-Լայբնիցի բանաձև / Թեորեմ 6.1 |
| `arch_ask`, `arch_answer` | Հաշվեք մակերեսը / դրական մակերես / Դադար տվեք և հաշվեք |
| `slip_ask` | Ընկերոջս լուծումը / Ո՞ր քայլն է սխալ / ա) ածանցումը / բ) հանումը / գ) բանաձևի կիրառումը / Դադար տվեք և ստուգեք |
| `slip_answer` | սահմանափակ չէ / գոյություն չունի / երկու առանձին կտոր / Մեր բանաձևի համար բավական է անընդհատությունն ամբողջ հատվածում |
| `task_ask`, `task_answer` | Վերջին խնդիրը / րոպե / լիտր/րոպե / լցվում է / դուրս է հոսում / անընդհատ է [0, 4] հատվածում / Ամենաշատը քանի՞ լիտր / Դադար տվեք և լուծեք / մոռացվել է սկիզբը / գումարվել է նաև դուրս հոսածը |
| takeaway card | Մակերեսի ֆունկցիան՝ վերևում պլյուս, ներքևում մինուս / Եթե f-ն ինտեգրելի է [a, b] հատվածում և անընդհատ է x կետում / Եթե f-ն անընդհատ է [a, b] հատվածում, և Φ-ն նրա նախնականն է |
| closing card | Մի հարց տանը մտածելու համար / g՝ փոխված ֆունկցիան / 1. Կփոխվի՞ մակերեսի ֆունկցիան / 2. Ճի՞շտ է այս հավասարությունը / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5641 characters, 8:54 with 50.5 s of pauses and holds and 7.7 s after the beats. That is 44 s in the six stops, 6,5 s of holds (`sweep` 1,5, `formula` 1, `task_answer` 2, `closing` 2) and 0,35 s after every
beat, all on top of the voice at 710 characters a minute. The voiced cut settles it: the two finished standalone videos came out at 711
and 741 characters a minute with their pauses already included. The silent draft is 8:38 long: its placeholder clips count 750 characters a
minute.

Cut from version 1: the sentence about the negative cosine in `read` (the wall and the tangent show it on their way to π), "ten times
smaller" in `strip_answer`, the segment from 0,01 to 1 with the value 99 in `slip_answer`, the spoken wrong answers in `task_answer` (they
stay on the screen). About 11 s of the 24 went into the additions of the review: growth = strip, the left side, the last growth of the sweep.

If the voiced cut runs over, the next things to go: "So our guess was right" in `harvest`, then "If you got zero, one of the minuses was
lost" in `arch_answer` (the panel says it).

## Changed against the brief

1. **Stop 1 asks for the place, not for the property.** The brief: "at π/2 F is 0, highest or lowest?" Naming π/2 gives half of the answer
   away, and "lowest" tempts nobody. Three places (under the top, at the zero, at the end) each carry a real mistake.
2. **The jump is a stop.** In the brief it is told as a counterexample. "f jumps, so F jumps" is a mistake worth making oneself, and the
   student needs the condition again in stop 5.
3. **A new stop 4: the arch of the sine is computed by the student.** In the brief the video computes it. The first use of the formula should be the
   student's, 0 instead of 2 is the classic slip, and the test "positive area" is needed in stop 5. Now six stops instead of four.
4. **Stop 5 names the three steps** of the friend's solution and asks which one is wrong, so that in 8 s the student checks something instead of
   guessing.
5. **The final task is a tank with 3 litres.** "Where is F highest" with other numbers would repeat stop 1. With a starting value the student
   needs both halves of the video, the sign change and the difference of the ends, and nobody says that an integral is meant.
6. **1,1033 and 1,0100 are not shown.** When the strip is discussed there is no formula for F yet, so the numbers would fall from the sky. The
   bounds alone give the limit. The check still verifies them.
7. **Colours of the strip.** The brief has both columns RED. In the Darboux video lower is BLUE and the difference RED; the same here.
8. **The letters f and F are not spoken,** see "Words".
9. **"It is the sine" is first a guess** and is proved in `harvest`, together with x³/3 and 1/3. The brief says it in the sweep.
