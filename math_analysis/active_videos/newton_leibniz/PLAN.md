# The area that draws its own graph (script, version 1)

The script of the video `ma_newton_leibniz`: what is said (complete English narration; the Armenian text that will be voiced
is `animations/narration/ma_newton_leibniz.hy.json`, same keys) and what happens on screen at which words. Written on
2026-12-24 from `BRIEF.md`. Coordinates and sizes are decided in the build. Not reviewed and not seen by the owner yet.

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
area. "Column", "lower", "upper", "exact bounds" are the words of the Darboux video.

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
- **Lower plot,** directly below it: F over the axis x. Both plots have the same horizontal scale and the same left edge, so that
  one vertical MUTED guide at the wall runs through both. The point on F hangs on this guide.
- **Panel,** right: formulas and numbers; the question cards take its place. In the strip beats the lens (the strip enlarged) has the
  upper half of the panel, the numbers or the card the lower half.
- **One line at the bottom** for a condition or a theorem, usually empty. The pause sign with its ring stands on the panel under the card.

## The curves (exact)

| where | function | area function |
|-------|----------|---------------|
| `hook`, `strip_ask` to `thinner`, `harvest` | t² | x³/3; on [0, 1], in the strip beats up to 1,2 |
| `rule` to `read`, `harvest` | cos t on [0, 2π] | sin x |
| `theorem`, `constant`, `formula` | 1 + 0,8 sin(1,5t) on [0, 4], letters only | x + (8/15)(1 - cos(1,5x)); Φ is the same graph 1 higher. The strip: x = 1,6, h = 0,6, there f falls from 1,54 to 0,87 |
| `jump_ask`, `jump_answer` | 1 on [0, 1), 3 on [1, 2] | x, then 3x - 2 |
| `arch_ask`, `arch_answer` | sin t on [0, π] | 1 - cos x |
| `slip_answer` | 1/t², plot cut off at height 8 | none across 0 |
| `task_ask`, `task_answer` | straight lines through (0, 0), (1, 2), (2, 0), (3, -1), (4, 0) | V = 3 + area: 3, 4, 5, 4,5, 4 at 0, 1, 2, 3, 4 |

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_newton_leibniz -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The area under a parabola can be caught between two sums of columns. But that is a lot of work for one number. Now let us move the right wall. At every moment the area is a number, and below we mark it as the height of a point. In this way the area draws its own graph. Which function is this, and can we find it without columns? | 1. At "The area under a parabola" [Պարաբոլի տակ] the upper plot with the parabola on [0, 1]; at "two sums of columns" [սյուների երկու գումարի] eight columns from below in BLUE outlines and eight from above in INK outlines, as in the Darboux video.<br>2. At "Now let us move" [Հիմա շարժենք] the columns fade; the wall starts at 0 and moves right, the BLUE area behind it.<br>3. At "and below we mark it" [և այն ներքևում] the lower plot; the guide runs from the wall down, on it a glowing point.<br>4. At "the area draws its own graph" [մակերեսը գծում է իր գրաֆիկը] the trace of the point is lit from left to right; the wall reaches 1.<br>5. At "Which function is this" [Ի՞նչ ֆունկցիա է սա] a question mark at the lower curve and one at the height of its last point. No number, no formula for the lower curve. | `y = t²` |
| `rule` | Let us take the cosine on the segment from zero to two pi. Let us denote the place of the wall by x. We will call the area from zero to x the area function. Above the axis we count the area with a plus, below it with a minus. At the start the wall is at the point zero, and the area is zero. | 1. At "Let us take the cosine" [Վերցնենք կոսինուսը] both plots new: the cosine above, an empty lower plot below, ticks at the multiples of π/2.<br>2. At "the place of the wall" [Պատի տեղը] the wall at 0 with the letter x; the axis of the upper plot is named t.<br>3. At "the area from zero to x" [Զրոյից մինչև իքս] the definition on the panel with 'the area function' over it; under the integral the letter t is lit once, 'x is already the place of the wall'.<br>4. At "Above the axis" [Առանցքից վերև] a BLUE plus over the axis, at "below it with a minus" [ներքև՝ մինուս] an ORANGE minus under it. Only the signs, no area is filled yet.<br>5. At "At the start" [Սկզբում պատը] the glowing point stands at the origin of the lower plot. | `f(t) = cos t`; `F(x) = ∫_0^x f(t) dt`; `0 ≤ x ≤ 2π`; `F(0) = 0` |
| `predict_ask` | The wall will go as far as two pi. Where will the area function be largest? First option: at the point zero, under the top of the cosine. Second: at the point pi over two, where the cosine passes through zero. Third: at the point two pi, at the end of the way. Pause and choose. | 1. At "The wall will go" [Պատը կհասնի] a MUTED arrow along the axis from 0 to 2π; the wall does not move.<br>2. At "Where will" [Որտե՞ղ կլինի] the question card.<br>3. At "First option" [Առաջին տարբերակ] option a, a letter a at 0 on the upper axis; at "Second" [Երկրորդ՝ պի] option b at π/2; at "Third" [Երրորդ՝ երկու] option c at 2π. The three letters look alike, nothing is lit.<br>4. At "Pause and choose" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The lower plot is empty but for the point at 0. | `x = 0`; `x = π/2`; `x = 2π` |
| `sweep` | The second is right. Let us move the wall. The cosine is positive, every new strip is added, and the area grows. The strips get lower, and the growth slows down. At the point pi over two there is nothing left to add: this is the highest place. Now the strips are below the axis and are subtracted: the area falls. At the point pi the plus and the minus are equal, the area is zero. It falls as far as three pi over two, then it grows again. At the end it is zero again, as at the start. | **The high point.** The panel is empty but for the definition and one readout of F, so that both plots can be large.<br>1. At "The second is right" [Ճիշտ է երկրորդը] the check on b; the card leaves.<br>2. At "Let us move the wall" [Շարժենք պատը] the wall starts, slowly; BLUE fills, the point below rises and draws. The newest strip is a little brighter than the rest.<br>3. At "The strips get lower" [Շերտերը ցածրանում են] the wall is near π/3; the wall itself is seen shrinking.<br>4. At "At the point pi over two" [Պի երկրորդ կետում] the wall has arrived and rests until step 5, about 5 s: it has no height left; below a short horizontal mark at the point and its value.<br>5. At "Now the strips" [Հիմա շերտերն] the wall goes on, ORANGE hangs under the axis, the point comes down.<br>6. At "At the point pi" [Պի կետում] the wall rests 1 s at π; the BLUE and the ORANGE region pulse together, the point stands on the axis.<br>7. At "It falls as far as" [Նվազում է մինչև] on to 3π/2; at "then it grows again" [հետո նորից աճում] BLUE again.<br>8. At "At the end it is zero" [Վերջում դարձյալ] the wall comes in at 2π with the last word; crosses on a and c at the two ends of the lower graph. 2 s of silence with the whole picture. | `F(π/2) = 1`; `F(π) = 0`; `F(3π/2) = -1`; `F(2π) = 0` |
| `read` | The lower graph looks like a sine. Where the cosine is large, the graph rises steeply. Where it is zero, the tangent is horizontal. Where it is negative, the graph falls. It looks as if the height above is the slope below. But is this exact? | 1. At "looks like a sine" [նման է սինուսի] 'sine?' at the lower graph, with the question mark.<br>2. At "Where the cosine is large" [Որտեղ կոսինուսը մեծ է] the guide jumps to π/6: the wall as a BLUE height, below a BLUE tangent; the height on the panel.<br>3. At "Where it is zero" [Որտեղ զրո է] the guide glides to π/2, height 0, the tangent turns horizontal.<br>4. At "Where it is negative" [Որտեղ բացասական է] on to π, the wall and the tangent are ORANGE, the tangent goes down.<br>5. At "the height above" [վերևի բարձրությունը] the two pulse together; between 'height above' and 'slope below' an equals sign with a question mark over it. | `cos(π/6) ≈ 0,87`; `cos(π/2) = 0`; `cos π = -1` |
| `strip_ask` | Let us check on the parabola. x is one. Let us shift the wall to the right by one tenth. The narrow strip that is added is caught between two columns, a lower and an upper one. Divide the area of the strip by its width. Between which two numbers will the answer be? Pause and compute. | 1. At "on the parabola" [Ստուգենք պարաբոլի] both plots with the parabola and its area up to 1, the axis reaches 1,2; at "x is one" [Իքսը մեկ է] the wall there.<br>2. At "Let us shift the wall" [Պատը տեղաշարժենք] a new strip of width h; the lens opens on it, in the upper half of the panel.<br>3. At "caught between two columns" [բռնված է երկու սյան միջև] in the lens the lower column in BLUE, on it the RED piece up to the upper column; the graph crosses the RED piece. The width is written below, at the two heights stand question marks.<br>4. At "Divide the area" [Շերտի մակերեսը բաժանեք] the quotient with its two empty places on the card, its numerator named 'area of the strip'.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `f(t) = t²`; `x = 1`; `h = 0,1`; `? < (F(1,1) - F(1))/0,1 < ?` |
| `strip_answer` | Between one and one point two one. The width cancels, and the heights of the columns remain: the values of the parabola at the two ends of the strip. If your numbers are ten times smaller, you forgot to divide. | 1. At "Between one" [Մեկի և] the two question marks in the lens become heights, the two empty places are filled.<br>2. At "The width cancels" [Լայնությունը կրճատվում է] two lines, lower and upper column, the width crossed out above and below.<br>3. At "the values of the parabola" [պարաբոլի արժեքները] the left end of the strip is lit, then the right end with its square.<br>4. At "ten times smaller" [տասն անգամ փոքր] the two areas with a small INK cross, 'these are the areas of the columns'. | `1 · 0,1 / 0,1 = 1`; `1,21 · 0,1 / 0,1 = 1,21`; `1,1² = 1,21`; `1 < (F(1,1) - F(1))/0,1 < 1,21`; `1 · 0,1 = 0,1`; `1,21 · 0,1 = 0,121` |
| `thinner` | Let us make the strip narrower. With a step of one hundredth the upper number is already about one point zero two. When the step tends to zero, both numbers tend to one, to the value of the parabola at this point. So the quotient tends to one too. From the left it is the same. And this limit is the derivative of the area function. | 1. At "make the strip narrower" [Շերտը նեղացնենք] h shrinks; the lens zooms in with it, so the strip looks as wide as before and **only the RED piece gets lower**.<br>2. At "already about" [վերին թիվն արդեն] h = 0,01, the new line under the old one.<br>3. At "When the step tends to zero" [Երբ քայլը ձգտում է] the RED piece goes to a line; at "both numbers tend to one" [երկու թիվն էլ] arrows from both bounds to the height of the wall.<br>4. At "So the quotient" [Ուրեմն մեկի է] the middle of the line gets its own arrow; in the lower plot the secant through the two points of F turns into the tangent.<br>5. At "From the left" [Ձախից նույնն է] one line for a step to the left.<br>6. At "And this limit" [Իսկ այդ սահմանը] the limit as F'(1), the wall and the tangent both BLUE. | `h = 0,01`; `1 < (F(1,01) - F(1))/0,01 < 1,0201`; `1,0201 ≈ 1,02`; `h = -0,1: 0,81 < (F(0,9) - F(1))/(-0,1) < 1`; `F'(1) = lim (F(1+h) - F(1))/h = 1 = f(1)` |
| `theorem` | In general the quotient is caught between the exact lower and upper bounds of the function on the strip. If the function is continuous at the point x, both bounds tend to its value. So the derivative of the area function at this point is the value of the function. The height above is the slope below. | 1. At "In general" [Ընդհանուր դեպքում] a general graph, letters instead of numbers; 'f is integrable on [a, b]' in the bottom line. The strip over I_h, the closed segment between x and x + h.<br>2. At "the exact lower and upper bounds" [ճշգրիտ ստորին և վերին եզրերի] the two levels m_h and M_h in the lens with their definitions, then the chain.<br>3. At "If the function is continuous" [Եթե ֆունկցիան իքս կետում] the condition is added in the bottom line and framed; at "both bounds tend" [երկու եզրն էլ] the levels close in on f(x).<br>4. At "So the derivative" [Ուրեմն մակերեսի] the framed result, 'theorem 5.2' small beside it.<br>5. At "The height above" [Վերևի բարձրությունը] wall and tangent pulse together; the question mark of `read` falls off its equals sign. | `m_h = inf f on I_h`; `M_h = sup f on I_h`; `m_h ≤ (F(x+h) - F(x))/h ≤ M_h`; `m_h → f(x), M_h → f(x), h → 0`; `F'(x) = f(x)` |
| `jump_ask` | And if the function is not continuous? In the left half of the segment it is one, in the right half three. What will happen to the area function in the middle? First option: it will have a jump too. Second: it will not have a jump, but a corner. Third: it will stay smooth. Pause and think. | 1. At "And if the function" [Իսկ եթե ֆունկցիան] a question mark over the condition of `theorem`; new upper plot.<br>2. At "In the left half" [Հատվածի ձախ կեսում] the two steps, hollow dot at the left one, filled dot at the right one. No area, the lower plot is empty.<br>3. At "What will happen" [Ի՞նչ կլինի] the card and a MUTED guide at 1 through both plots.<br>4. At "First option" [Առաջին տարբերակ] a, 'a jump'; at "Second" [Երկրորդ՝ թռիչք] b, 'a corner'; at "Third" [Երրորդ՝ կմնա] c, 'smooth: no jump, no corner'. In words, no small pictures.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `f(t) = 1, 0 ≤ t < 1`; `f(t) = 3, 1 ≤ t ≤ 2` |
| `jump_answer` | The second. Here too a narrow strip has a small area, at most three times its width, so there is no jump. But from the left the slope is one, from the right three, and no derivative exists. For an integrable function the area function is always continuous, but the derivative is guaranteed only at points of continuity. | 1. At "The second" [Երկրորդը] the check on b.<br>2. At "a narrow strip has a small area" [Նեղ շերտի մակերեսն] a narrow strip right of 1, its bound on the panel; it gets narrower and goes to nothing; cross on a.<br>3. At "But from the left" [Բայց ձախից] the wall sweeps from 0 to 2 and draws the two straight pieces; at "from the right three" [աջից՝ երեք] both slopes at the corner; cross on c.<br>4. At "For an integrable function" [Ինտեգրելի ֆունկցիայի] line 1 of a small card, 'F is continuous', 'theorem 5.1'; at "but the derivative" [իսկ ածանցյալը] line 2, 'f is continuous at x' and the derivative. | `0 ≤ F(1+h) - F(1) ≤ 3h, h > 0`; `F(x) = x, 0 ≤ x ≤ 1`; `F(x) = 3x - 2, 1 ≤ x ≤ 2`; `F'_-(1) = 1`; `F'_+(1) = 3`; `F'(x) = f(x)` |
| `constant` | Let us assume that the function is continuous on the whole segment. Then the derivative of the area function is our function everywhere. Such a function is called an antiderivative. And the others? The difference of two antiderivatives has the derivative zero, and by Lagrange's theorem the difference is constant. So the others are the same graph, shifted up or down. | 1. At "continuous on the whole segment" [անընդհատ է ամբողջ հատվածում] the general graph of `theorem` again; the condition on [a, b] in the bottom line, it stays there until the end of `formula`.<br>2. At "Then the derivative" [Այդ դեպքում] the derivative with 'for every x in [a, b]'.<br>3. At "is called an antiderivative" [կոչվում է նախնական] the word at the lower graph.<br>4. At "And the others" [Իսկ մյուսնե՞րը] a second letter, Φ, with a question mark.<br>5. At "The difference of two" [Երկու նախնականի] the derivative of the difference; at "the difference is constant" [տարբերությունը հաստատուն է] the constant C.<br>6. At "the same graph" [նույն գրաֆիկն են] copies of the lower graph slide up and down; three vertical arrows of equal length C to one of them. | `F'(x) = f(x)`; `(Φ - F)' = f - f = 0`; `Φ(x) = F(x) + C` |
| `formula` | Let us take any one of them. At the left end the area is zero, and the value of the antiderivative is just the shift. At the right end it is the area plus the same shift. From the right one we subtract the left one: the area remains. So the integral is the difference of the values of an antiderivative at the two ends. This is the Newton-Leibniz formula. | 1. At "any one of them" [որևէ մեկը] all copies but one leave: Φ, thin, above F.<br>2. At "At the left end" [Ձախ ծայրում] at a: the point of F on the axis, the arrow C up to Φ.<br>3. At "At the right end" [Աջ ծայրում] at b: a BLUE bar as high as F, it is the area, and on it the same arrow C.<br>4. At "From the right one" [Աջից հանենք] the left arrow glides to b onto the right one and both go out; the BLUE bar stands alone.<br>5. At "So the integral" [Ուրեմն ինտեգրալը] the framed formula on the panel, under it the two conditions: 'f is continuous on [a, b]' and the derivative of Φ on [a, b].<br>6. At "Newton-Leibniz" [Նյուտոն-Լայբնիցի] the name over it, 'theorem 6.1' small. | `F(a) = 0`; `Φ(a) = C`; `Φ(b) = F(b) + C`; `∫_a^b f(t) dt = Φ(b) - Φ(a)`; `Φ'(t) = f(t)` |
| `harvest` | Let us go back to the parabola. t cubed divided by three is an antiderivative of t squared. At the right end it is one third, at the left end zero. The area is one third, and no column was needed. And the sine is that antiderivative of the cosine which is zero at the point zero. That is why the area drew exactly the sine. | 1. At "back to the parabola" [Վերադառնանք պարաբոլին] the last picture of `hook` with its two question marks.<br>2. At "t cubed" [տե խորանարդը] the derivative that checks it.<br>3. At "At the right end" [Աջ ծայրում] the subtraction, one end after the other; at "The area is one third" [Մակերեսը մեկ երրորդ է] the number takes the place of the question mark.<br>4. At "And the sine" [Իսկ սինուսը] the last picture of `sweep` with 'sine?'; the line on the panel.<br>5. At "That is why" [Ահա թե ինչու] the question mark after 'sine' goes; the formula runs along the lower graph. | `(t³/3)' = t²`; `1³/3 - 0³/3 = 1/3`; `(sin t)' = cos t`; `F(x) = sin x - sin 0 = sin x` |
| `arch_ask` | Now you compute. How large is the area under one arch of the sine, on the segment from zero to pi? Minus cosine is an antiderivative of the sine. Pause and compute. | 1. At "Now you compute" [Հիմա հաշվեք դուք] the two plots clear.<br>2. At "one arch of the sine" [սինուսի մեկ կամարի] the arch in the upper plot, pale BLUE below it, the integral with a question mark.<br>3. At "Minus cosine" [Սինուսի նախնական է] the antiderivative and the two values of the cosine; the formula of `formula` in one line above.<br>4. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The lower plot stays empty. | `∫_0^π sin t dt = ?`; `(-cos t)' = sin t`; `cos 0 = 1`; `cos π = -1`; `∫_a^b f(t) dt = Φ(b) - Φ(a)` |
| `arch_answer` | Exactly two. At the right end minus cosine is one, at the left end minus one. From one we subtract minus one. If you got zero, one of the minuses was lost. But the arch is above the axis, its area cannot be zero. | 1. At "Exactly two" [Ճիշտ երկու] the number in the arch.<br>2. At "At the right end" [Աջ ծայրում] the first value, at "at the left end" [ձախում՝ մինուս մեկ] the second with its brackets, then the result.<br>3. At "If you got zero" [Եթե ստացաք զրո] the wrong line with an INK cross, the lost minus is ringed.<br>4. At "But the arch is above" [Բայց կամարն] the wall sweeps the arch once, the lower graph climbs from 0 to 2 and never comes down. | `-cos π - (-cos 0) = 1 - (-1) = 2`; `1 - 1 = 0` |
| `slip_ask` | Now find the slip. One over t squared is positive, but with the formula my friend got minus two on the segment from minus one to one. First option: the differentiation is wrong. Second: the subtraction is wrong. Third: the formula may not be used here. Pause and check. | 1. At "Now find the slip" [Հիմա գտեք սխալը] the heading 'My friend's solution'; no plot.<br>2. At "One over t squared" [Մեկ բաժանած տե] the function with its sign; at "my friend got" [ընկերս բանաձևով] the friend's two lines, one under the other, the result framed.<br>3. At "First option" [Առաջին տարբերակ] a, tied to line 1; at "Second" [Երկրորդ՝ սխալ է] b, tied to line 2; at "Third" [Երրորդ՝ բանաձևն] c.<br>4. At "Pause and check" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. No graph and no condition on the screen: they would answer. | `1/t² > 0`; `(-1/t)' = 1/t²`; `-1/1 - (-1/(-1)) = -1 - 1 = -2` |
| `slip_answer` | The third. The differentiation and the subtraction are right. But at the point zero the function is not defined, and near it it is not bounded either. And the condition of our formula is continuity on the whole segment. From one hundredth to one it gives ninety-nine. As the left end comes close to zero, the area grows without bound. On the whole segment the integral does not exist. | 1. At "The third" [Երրորդը] the check on c; at "are right" [ճիշտ են] checks on the two lines, 't is not 0' beside the first.<br>2. At "But at the point zero" [Բայց զրո կետում] the graph in the upper plot, two branches, a hollow place at 0; at "it is not bounded" [սահմանափակ չէ] both leave the plot through the top.<br>3. At "the condition of our formula" [մեր բանաձևի պայմանն] the formula with its condition; the point 0 inside [-1, 1] breaks it, INK cross.<br>4. At "From one hundredth to one" [Մեկ հարյուրերորդից մեկ] a left wall at 0,01, BLUE up to 1; the line with the result.<br>5. At "As the left end" [Ձախ ծայրը զրոյին] the left wall glides towards 0, the general line for δ.<br>6. At "the integral does not exist" [ինտեգրալը գոյություն չունի] the friend's integral is crossed out, not only its value. | `t ≠ 0`; `∫_0,01^1 dt/t² = -1 + 100 = 99`; `∫_δ^1 dt/t² = 1/δ - 1 → +∞, δ → 0+` |
| `task_ask` | The last problem. There are three litres of water in a tank. The graph shows how many litres flow in per minute; below the axis the water flows out. At most how many litres of water will there be in the tank during the four minutes? Pause and solve. | 1. At "The last problem" [Վերջին խնդիրը] the card; at "three litres of water" [երեք լիտր ջուր] a tank at the right with its level at 3.<br>2. At "The graph shows" [Գրաֆիկը ցույց է տալիս] the upper plot, axes 'minutes' and 'litres per minute', the broken line with its ticks; 'the function is continuous on [0, 4]'.<br>3. At "below the axis" [առանցքից ներքև] 'flows in' over the axis, 'flows out' under it. No area is filled.<br>4. At "At most how many" [Ամենաշատը քանի՞] the question.<br>5. At "Pause and solve" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. The level does not move, the lower plot is empty. | `V(0) = 3`; `0 ≤ t ≤ 4`; `2`; `-1` |
| `task_answer` | Five. As long as the graph is above the axis, the water increases. The area of the first triangle is two, three plus two is five. Then one litre flows out, four remain. Whoever said two forgot the start, and whoever said six added the second triangle too. | 1. At "Five" [Հինգ] the number at the question.<br>2. At "above the axis" [առանցքից վերև] the wall goes from 0 to 2, BLUE; the level of the tank rises, the lower graph starts at height 3 and climbs with it.<br>3. At "The area of the first triangle" [Առաջին եռանկյան] the two lines; the top of the lower graph stands under the zero of the upper one, the guide runs through both.<br>4. At "Then one litre" [Հետո մեկ լիտր] the wall goes on to 4, ORANGE, the level falls to 4.<br>5. At "Whoever said two" [Ով ասաց երկու] the two wrong answers with INK crosses, the general line under them. 1 s of silence. | `1/2 · 2 · 2 = 2`; `3 + 2 = 5`; `1/2 · 2 · 1 = 1`; `5 - 1 = 4`; `3 + 2 + 1 = 6`; `V(x) = V(0) + ∫_0^x f(t) dt` |
| `takeaway` | Let us sum up. The area with a moving wall is a new function. Where the original function is continuous, the derivative of the new one is the original one. And if the original one is continuous on the whole segment, the integral is the difference of the values of any antiderivative at the two ends. | The takeaway card (below), each line with a small picture at its left.<br>1. At "with a moving wall" [Շարժվող պատով] line 1, its picture is the sweep in small.<br>2. At "Where the original function" [Որտեղ սկզբնական] line 2, framed; condition first, then the formula.<br>3. At "And if the original one" [Իսկ եթե սկզբնականն] line 3, framed; again the condition first. | `F(x) = ∫_a^x f(t) dt`; `F'(x) = f(x)`; `∫_a^b f(t) dt = Φ(b) - Φ(a)` |
| `closing` | A question to think about at home, write the answer in the comments. Let us change the value of a continuous function at only one point. What will happen to the area function? Is its derivative at this point still equal to the value of the function? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**; at the right the open question.<br>2. At "Let us change the value" [Անընդհատ ֆունկցիայի արժեքը] a small graph; one dot is lifted off it at c, a hollow place stays behind.<br>3. At "What will happen" [Ի՞նչ կլինի] question 1, at "Is its derivative" [Այդ կետում դրա] question 2; 'write the answer in the comments' and the credit line. 2 s of silence after the voice. No area, no lower plot, nothing that answers. | `F'(c) = f(c) ?` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on
the screen.

<!-- stops:ma_newton_leibniz -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `predict_ask` | 67 | 7 | predicts from the graph of f alone where the area function is largest | a) at 0, under the top: mixes the height of f with the amount of area; there the area has not even begun. c) at 2π: "area only piles up", true for the parabola of the hook; here a part is subtracted and at the end nothing is left | `sweep` shows it; `task_ask` needs the same idea without help |
| 2 | `strip_ask` | 76 | 8 | squares 1,1 and sees that the width cancels | 0,1 and 0,121: the areas of the columns, not divided. 1 and 1,1: the ends of the strip instead of the heights, the square forgotten | `thinner`: the upper number 1,21 becomes 1,0201 and goes to 1 |
| 3 | `jump_ask` | 88 | 6 | predicts what a jump of f does to F | a) a jump too: the picture of f is carried over to F, but a narrow strip has almost no area. c) smooth: "the area always runs smoothly"; the slope is the height of f, and it jumps from 1 to 3 | `jump_answer` and the condition in `constant` |
| 4 | `arch_ask` | 112 | 7 | first use of the formula, three minuses in one line | 0: 1 - 1, the minus of the antiderivative at the left end is lost. -2: left minus right | `arch_answer`: positive function, so the area cannot be 0; with the same test the student doubts the -2 of `slip_ask` |
| 5 | `slip_ask` | 38 | 8 | checks a derivative and a subtraction, both short, and so finds that the condition is broken | a) or b): the answer -2 is impossible, so one looks for a slip in the calculation; both lines are right | `slip_answer`; the condition stands on the takeaway card |
| 6 | `task_ask` | 46 | 8 | reads the highest place off a graph without a formula, takes one area and adds the start | 2: the area without the 3 litres at the start. 6: both triangles added, "area is always positive". 4: the amount at the end, not the largest | the final task |

Stops 4, 5 and 6 are close together on purpose: the last third of the video belongs to the student.

## Takeaway card

1. F(x), the integral from a to x: above the axis plus, below it minus;
2. f is integrable on [a, b] and continuous at the point x of [a, b]: F'(x) = f(x) (framed);
3. f is continuous on [a, b], Φ' = f on [a, b]: the integral is Φ(b) - Φ(a) (framed).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

Only the graph is given: up to 2 and back to 0 in the first two minutes, down to -1 and back in the next two. The amount of water has this
graph as its derivative, so it is largest where the graph goes from plus to minus, at the second minute: 3 + 2 = 5 litres. At the end 4.
The same data as in the brief (F(2) = 2 highest, F(4) = 1) with a starting value of 3.

## Closing question (not answered in the video)

One value of a continuous function is changed. The answer, for us: the area function does not change, so its derivative at c is still the
old value and not the new one; F'(c) exists although f is not continuous there. Nothing in the video says or shows it. That is why
`jump_answer` says "guaranteed only at points of continuity" and never "exists only there".

## Rigour, for the build

- **"Area" is signed** from `rule` on: plus above, minus below. For f ≥ 0 it is the area in the ordinary sense.
- **F is a function of the wall,** a ≤ x ≤ b; t is the letter under the integral. The upper axis is named t, the lower one x.
- **The bounds of `theorem`** are taken on I_h, the closed segment between x and x + h; for h < 0 it is [x + h, x] and the quotient is still
  the mean of f over it, so the chain holds with the same signs. At the ends a and b only one side exists, and F' is one-sided there.
- **In the strip beats f increases,** so its bounds are the values at the two ends. F(1,1) - F(1) is not computed: at this point no
  formula for F is known. (It is 0,331/3, the quotient about 1,1033; with h = 0,01 about 1,0100.)
- **`sweep` and `read`** show F(π/2) = 1 and the tangents before they are proved; the voice says "looks like", and the question marks at
  'sine?' and at the equals sign go only in `harvest` and `theorem`.
- **`jump_answer`:** the general bound is K times the absolute value of h with K = sup of the absolute value of f (theorem 5.1).
- **`constant`:** Φ - F is continuous on [a, b] and has the derivative 0 inside, so by Lagrange's theorem any two of its values are equal.
- **"Not every integrable function has an antiderivative":** the video claims an antiderivative only for continuous f. The function of
  `jump_ask` is integrable and has none; this is not said.
- **`slip_answer`:** theorem 6.2 asks for less than continuity (f integrable, Φ continuous on [a, b], Φ' = f up to finitely many
  points), but it does not save the friend: 1/t² is not bounded near 0, so it is not integrable on [-1, 1] whatever value is given at 0.
  'Integral' means the definite integral of the course; improper integrals come later.
- **`-1/t`** is an antiderivative on each side of 0, not on [-1, 1]. That is why option a speaks of the differentiation, which is right for
  t ≠ 0, and not of the antiderivative.

## Notes for the build

- One helper for the pair of plots with wall, area, guide and point; it is used in `hook`, `sweep`, `jump_answer`, `arch_answer`, `task_answer`.
- `sweep`: the four quarters of the way take about 10,4 s, 5,5 s, 6,6 s and 5 s, with rests of 5,3 s at π/2 and 1 s at π. Inside a quarter
  the speed is constant. F must be computed as sin x, not summed up.
- The lens of `strip_ask` shows heights from the axis up, both scales fixed: the RED piece is 0,21 high on a column of 1. In `thinner` only the
  horizontal scale changes.
- The columns of `hook` are the ones of the Darboux video for eight parts.
- The tank is a plain rectangle with a level line and the ticks 3, 4, 5; it is as high as the lower plot, so level and graph move at the
  same height.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերեսը գծում է իր գրաֆիկը |
| `rule` | մակերեսի ֆունկցիա / x-ն արդեն պատի տեղն է |
| `predict_ask` | Որտե՞ղ է մակերեսի ֆունկցիան ամենամեծը / ա) զրո կետում / բ) π/2 կետում / գ) 2π կետում / Դադար տվեք և ընտրեք |
| `read` | սինո՞ւս / վերևի բարձրությունը / ներքևի թեքությունը |
| `strip_ask` | Ո՞ր երկու թվի միջև է / շերտի մակերեսը / Դադար տվեք և հաշվեք |
| `strip_answer` | Սրանք սյուների մակերեսներն են |
| `theorem` | f-ն ինտեգրելի է [a, b] հատվածում / f-ն անընդհատ է x կետում / Թեորեմ 5.2 |
| `jump_ask` | Ի՞նչ կլինի մեջտեղում / ա) թռիչք / բ) անկյուն / գ) ողորկ՝ ո՛չ թռիչք, ո՛չ անկյուն / Դադար տվեք և մտածեք |
| `jump_answer` | F-ն անընդհատ է / Թեորեմ 5.1 |
| `constant`, `formula` | f-ն անընդհատ է [a, b] հատվածում / նախնական / ցանկացած x-ի համար / Նյուտոն-Լայբնիցի բանաձև / Թեորեմ 6.1 |
| `arch_ask` | Հաշվեք մակերեսը / Դադար տվեք և հաշվեք |
| `slip_ask` | Ընկերոջս լուծումը / ա) սխալ է ածանցումը / բ) սխալ է հանումը / գ) բանաձևն այստեղ կիրառել չի կարելի / Դադար տվեք և ստուգեք |
| `slip_answer` | f-ը սահմանափակ չէ զրոյի մոտ / Ինտեգրալը գոյություն չունի |
| `task_ask` | Վերջին խնդիրը / րոպե / լիտր/րոպե / լցվում է / դուրս է հոսում / Ֆունկցիան անընդհատ է [0, 4] հատվածում / Ամենաշատը քանի՞ լիտր / Դադար տվեք և լուծեք |
| takeaway card | Մակերեսի ֆունկցիան՝ առանցքից վերև պլյուս, ներքև՝ մինուս / Եթե f-ն ինտեգրելի է [a, b] հատվածում և անընդհատ է x կետում / Եթե f-ն անընդհատ է [a, b] հատվածում, և Φ-ն նրա նախնականն է |
| closing card | Մի հարց տանը մտածելու համար / 1. Ի՞նչ կլինի մակերեսի ֆունկցիայի հետ / 2. Ճի՞շտ է այս հավասարությունը c կետում / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5689 characters, 8:57 with 49 s of pauses and holds and 7.7 s after the beats. That is 44 s in the six stops, 5 s of holds (`sweep` 2, `task_answer` 1, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710 characters a minute.
The voiced cut settles it: the two finished standalone videos came out at 711 and 741 characters a minute with their pauses already included.

If the voiced cut runs over, the next things to go: in `read` "Where it is negative, the graph falls" (the sweep has just shown it), then the
last sentence of `strip_answer` (the panel says it).

## Changed against the brief

1. **Stop 1 asks for the place, not for the property.** The brief: "at π/2 F is 0, highest or lowest?" Naming π/2 gives half of the answer
   away, and "lowest" tempts nobody. Three places (under the top, at the zero, at the end) each carry a real mistake.
2. **The jump is a stop.** In the brief it is told as a counterexample. "f jumps, so F jumps" is a mistake worth making oneself, and the
   student needs the condition again in stop 5.
3. **A new stop 4: the arch of the sine is computed by the student.** In the brief the video computes it. The first use of the formula should be the
   student's, 0 instead of 2 is the classic slip, and the test "above the axis, so not 0" prepares stop 5. Now six stops instead of four.
4. **Stop 5 has three options** and the friend's two lines on the screen, so that in 8 s the student checks something instead of guessing. New in the
   answer: from 0,01 to 1 the formula is fine and gives 99. That shows what goes wrong at 0 better than "not bounded" alone.
5. **The final task is a tank with 3 litres.** "Where is F highest" with other numbers would repeat stop 1. With a starting value the student
   needs both halves of the video, the sign change and the difference of the ends, and nobody says that an integral is meant.
6. **1,1033 and 1,0100 are not shown.** When the strip is discussed there is no formula for F yet, so the numbers would fall from the sky. The
   bounds alone give the limit. The check still verifies them.
7. **Colours of the strip.** The brief has both columns RED. In the Darboux video lower is BLUE and the difference RED; the same here.
8. **The letters f and F are not spoken,** see "Words".
9. **"It is the sine" is first a guess** and is proved in `harvest`, together with 1/3. The brief says it in the sweep.
