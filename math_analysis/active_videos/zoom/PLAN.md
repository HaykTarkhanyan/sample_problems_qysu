# What a microscope shows: derivative and differential (script, version 1)

The script of the video `ma_zoom`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_zoom.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`. Coordinates and sizes are decided in the build. Not reviewed and not seen by the owner yet.

`python -I math_analysis/active_videos/zoom/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Ի՞նչ է ցույց տալիս մանրադիտակը» (What does the microscope show?), small under it «Ածանցյալ և դիֆերենցիալ».

**After the video the student can:**

1. read a derivative off an enlarged picture, whatever the zoom is;
2. say which graphs become a straight line under the microscope and which never do, and give |x| as the example that continuity is not enough;
3. say what "small compared with the step" means, and use it to tell the tangent from every other line through the point;
4. continue a graph by a straight line without a break and without a corner;
5. compute a value with the tangent and say on which side the error lies.

**Source:** V. Musoyan, *Mathematical analysis*, part 1: 4.1.1 (derivative), 4.1.3 (increment formula, continuity), 4.1.6 (tangent), 4.2.1
(differentiability, differential); PDF pages 94, 97, 100-104. It comes before the mean value theorem and Taylor's formula in the
course and uses nothing from them; no differentiation rule is used either.

## The thread

"The microscope divides by h." Enlarging 1/h times turns the step h into one step on the screen, so what is seen one step to the right is
the quotient of the increments, and the gap between graph and tangent is seen divided by h. The derivative (`quotient`, `definition`), the wrong
line of the friend (`line_ask`) and differentiability (`formula`) are this one sentence, three times.

The student's own 1/4 of stop 2 computes a root half a minute later; the slope 2 of the zoom comes back in stop 4.

## Words

**Step** («քայլ») is the length of the scale bar, the number h. On the screen it is always one unit long; its value is 1, 0,1, 0,01, 0,001. "Zoom" is
«խոշորացնել ... անգամ». A line is named by its slope with «որի թեքությունը երեք է», because «երեք թեքությամբ ուղիղ» can be heard as
"with three slopes"; the point is «իքս հավասար մեկ կետ», because «մեկ կետ» is "one point". k, b and Δx are not spoken («կա» is also "there
is"); in the course's formulas h is Δx, said once on the screen.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the graph of the function |
| ORANGE | the tangent, its slope, the differential |
| RED | the vertical gap between the graph and a straight line, the remainder, nothing else |
| INK | points, the scale bar, stairs, cards, the friend's line and other wrong lines (dashed), checks and crosses |
| MUTED | grid, axes, tick values, secants, ghosts |

## Fixed places on the screen

- **The lens,** left: a window 6 units wide and 6,6 high with thin rounded edges, the point in its middle. It shows 3 steps to each side and 3,3 up
  and down. **One step is one unit of the screen in both directions, at every zoom.**
- **The scale, in every lens:** the bar with the value of the step at the bottom, the zoom (`× 100`) in the upper left corner. In `read_ask` and `root`
  the side of a cell takes the place of both.
- **Panel,** right: formulas and numbers; the question cards take its place. In `lens` and `zoom` its upper part holds the overview: the whole parabola,
  not moving, with a frame that shows what the lens sees.
- **Three small lenses** side by side in `predict_ask` and `predict_answer`, each 4,1 units wide, each with its own bar and zoom.
- **One line at the bottom** for a condition, usually empty. The pause sign with its ring stands on the panel under the card.

A graph is computed for the window, in steps: for x² at 1 the lens shows the height 2t + h·t² over t. Lines keep their width. A graph is
cut where it leaves the lens. The grid shows the zoom: its lines run outwards from the point and a ten times finer one fades in.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_zoom -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The Earth is round, but on a football pitch we do not notice it. Fifty metres from the centre of the pitch the Earth's surface departs from a straight line by only about zero point two millimetres. And what happens if we put the graph of a function under a microscope? When will it become straight, and what will that line tell us? | 1. At "The Earth is round" [Երկիրը կլոր է] a large BLUE circle.<br>2. At "on a football pitch" [ֆուտբոլի դաշտում] a small frame on its top; its content grows in a lens beside it: a pitch on a line that looks straight.<br>3. At "Fifty metres" [հիսուն մետր] half of the pitch is measured from its centre; the tangent in ORANGE.<br>4. At "departs from a straight line" [ուղիղ գծից շեղվում է] at the end of the pitch the RED gap with its size; 'not to scale'.<br>5. At "the graph of a function" [ֆունկցիայի գրաֆիկը] the circle goes, a BLUE curve takes its place, the lens slides over it. The lens is empty.<br>6. At "When will it become" [Ե՞րբ կդառնա] the two questions as a short list, then the title. | `50 m`; `≈ 0,2 mm` |
| `lens` | Let us take the function x squared and hold the microscope over the point x equal to one. It enlarges equally in both directions, and the point stays in the middle. The segment at the bottom is our step, h. On the screen its length does not change, but when we enlarge, the step means a smaller and smaller number. | 1. At "x squared" [իքս քառակուսի] the overview with axes and the parabola.<br>2. At "the point x equal to one" [իքս հավասար մեկ կետի] the dot at (1, 1), the frame round it, the lens opens on the left with the same piece of the graph.<br>3. At "equally in both directions" [հավասարապես խոշորացնում է] two short arrows of equal length, one across, one up.<br>4. At "stays in the middle" [մնում է մեջտեղում] the dot in the lens pulses.<br>5. At "The segment at the bottom" [Ներքևի հատվածը] the scale bar with 'step', the letter h and its value.<br>6. At "On the screen its length" [Էկրանին դրա երկարությունը] a bracket of fixed length on the bar; at "smaller and smaller" [ավելի ու ավելի փոքր] two MUTED ghosts of the bar under it, the same length, with the values it will have. The graph does not move yet. | `y = x^2`; `x_0 = 1`; `× 1`; `1`; `0,1`; `0,01` |
| `zoom` | Let us enlarge and watch what happens to the curve. Ten times: the curve is still clearly bent. A hundred times: the bend is barely visible. A thousand times: the eye can no longer tell the curve from a straight line. From which line? One step to the right, two steps up. Let us draw that line under the curve. The two seem to have merged. | 1. At "Let us enlarge" [Խոշորացնենք և հետևենք] **the high point: one zoom from 1 to 1000 without a stop,** about 3,7 s for each factor of ten. Grid lines run outwards, finer ones fade in, the zoom and the value of the step run along, the frame in the overview shrinks to a dot.<br>2. At "Ten times" [Տասն անգամ] the zoom passes 10, the number pulses.<br>3. At "A hundred times" [Հարյուր անգամ] it passes 100.<br>4. At "A thousand times" [Հազար անգամ] it arrives at 1000 and rests. No tangent so far.<br>5. At "One step to the right" [Մեկ քայլ աջ] INK stairs from the point: one step across, at "two steps up" [երկու քայլ վեր] two up.<br>6. At "Let us draw that line" [Գծենք այդ ուղիղը] the ORANGE line runs through the lens **under** the curve; it is wider, so that it shows as an edge on both sides. **Hold 2 s** on this picture. | `× 10`; `× 100`; `× 1000`; `0,1`; `0,01`; `0,001` |
| `predict_ask` | Now it is your turn. Here are three functions: the modulus of x, x multiplied by the modulus of x, and the cube root of x. We hold the microscope over the point zero. Which graph will become a straight line that is not vertical: the first, the second, the third, or none? Pause the video and choose. | 1. At "Here are three functions" [Ահա երեք ֆունկցիա] three small lenses at zoom 1, empty, only axes.<br>2. At "the modulus of x" [իքսի մոդուլը] the first formula and graph, at "x multiplied by" [իքսը՝ բազմապատկած] the second, at "the cube root" [իքսի խորանարդ արմատը] the third. **A disc with a question mark covers the middle of each lens,** so that nobody sees what happens at zero.<br>3. At "over the point zero" [զրո կետի վրա] the three discs pulse.<br>4. At "Which graph will become" [Ո՞ր գրաֆիկը կդառնա] the question under the lenses: 'Which one becomes a straight line that is not vertical?'; the numbers 1, 2, 3 at the lenses and 'none' as the fourth choice.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `\|x\|`; `x\|x\|`; `∛x`; `x_0 = 0` |
| `predict_answer` | The second. One step from zero its height is, in absolute value, the square of the step, and when we enlarge, the graph lies down on the axis. It is made of two pieces, but it has no corner. The graph of the modulus does not change at all: however much we enlarge, the corner stays a corner. And the cube root does become straight, but it turns vertical: its slope grows without bound. | 1. At "The second" [Երկրորդը] the check on the second lens; the discs go.<br>2. At "One step from zero" [Զրոյից մեկ քայլ] only the second lens zooms, from 1 to 1000; its height one step from zero, in steps, runs along; the graph is flat at the end, the tangent under it in ORANGE.<br>3. At "made of two pieces" [կազմված է երկու կտորից] the two pieces light up one after the other, then the point between them.<br>4. At "The graph of the modulus" [Մոդուլի գրաֆիկն] the first lens zooms from 1 to 1000: the grid runs, the value of the step runs, **the graph stands still**; the slopes on its two arms.<br>5. At "the cube root" [խորանարդ արմատն] the third lens zooms from 1 to 1000, the graph turns until it stands; its slope one step from zero runs from 1 to 100; 'not finite'. An INK cross on the first and the third at the end. **Hold 1 s** with the three pictures side by side. | `h^2/h = h`; `0,1`; `0,001`; `1`; `-1`; `∛h/h`; `100` |
| `quotient` | Back to the parabola. Why was the slope of the line two? One step to the right the increment of the function is two h plus h squared. We divide it by the step: two plus h. At zoom ten this is two point one, at a hundred two point zero one, and it goes to two. | 1. At "Back to the parabola" [Վերադառնանք պարաբոլին] the large lens with the parabola at zoom 1.<br>2. At "the slope of the line" [ուղղի թեքությունը] a question mark beside the 2 of the stairs.<br>3. At "the increment of the function" [ֆունկցիայի աճը] the second point one step to the right, the stairs up to it, the first formula; small: 'h is the Δx of the course'.<br>4. At "We divide it by" [Բաժանենք քայլի վրա] the second formula; the MUTED secant through the two points.<br>5. At "At zoom ten" [Տասն անգամ] the zoom runs to 10 and the table fills: at 1, at 10, then at "at a hundred" [հարյուր անգամ] at 100, last without words at 1000; in a second column, small, one step to the **left**. The secant one step wide always ends on the screen one step to the right, only its slope changes. | `(1 + h)^2 - 1 = 2h + h^2`; `(2h + h^2)/h = 2 + h`; `3`; `2,1`; `2,01`; `2,001`; `1,9`; `1,99` |
| `definition` | This ratio is the slope of the secant. Its limit, when h goes to zero, is called the derivative of the function at this point. If the derivative is finite, under the microscope the graph merges with the line that has exactly this slope, the tangent. And for the modulus of x at zero this limit does not exist: from the right it is one, from the left minus one. | 1. At "the slope of the secant" [հատողի թեքությունն է] the secant pulses, 'slope of the secant'; at the bottom 'f is defined around x₀, h ≠ 0'.<br>2. At "Its limit" [Դրա սահմանը] the general quotient, then the limit in front of it; the secant turns into the tangent.<br>3. At "the derivative of the function" [ֆունկցիայի ածանցյալ] the left side of the formula, framed; for the parabola the value 2.<br>4. At "is finite" [վերջավոր է] 'finite' is framed.<br>5. At "the tangent" [շոշափողին] the line turns ORANGE with its name; small: 'the slope of the tangent is the derivative'.<br>6. At "for the modulus of x" [իքսի մոդուլի համար] the small first lens of stop 1 comes back; at "from the right" [աջից մեկ է] the quotient on the right arm, at "from the left" [ձախից՝ մինուս] on the left one; the limit sign gets an INK cross. | `f'(x_0) = lim_{h→0} (f(x_0 + h) - f(x_0))/h`; `f'(1) = 2`; `\|h\|/h = 1`; `\|h\|/h = -1` |
| `read_ask` | Here is another graph under the microscope, at the point x equal to four. The side of a cell is one hundredth in both directions. What is the derivative at this point, approximately? Pause the video and compute. | 1. At "another graph" [մեկ ուրիշ գրաֆիկ] the lens with a grid of cells half a unit wide and the BLUE graph, the dot in the middle; no formula, no tangent, the height of the point is not given.<br>2. At "x equal to four" [իքս հավասար չորս] the place of the dot on the lower edge.<br>3. At "The side of a cell" [Վանդակի կողմը] one cell is framed, its size at both sides.<br>4. At "What is the derivative" [Մոտավորապես որքա՞ն է] the question on the panel.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `x_0 = 4`; `0,01`; `f'(4) ≈ ?` |
| `read_answer` | One quarter. Four cells to the right, one cell up. The size of a cell plays no part: it cancels in the division. If you got four, you divided in the opposite order. This is the square root of x, and computing the limit gives exactly the same: one quarter. | 1. At "One quarter" [Մեկ քառորդ] the number in place of the question mark.<br>2. At "Four cells to the right" [Չորս վանդակ աջ] stairs from the dot, four cells counted one by one, at "one cell up" [մեկ վանդակ վեր] one up, back on the graph.<br>3. At "plays no part" [դեր չի խաղում] the quotient of the two lengths, 0,01 cancels.<br>4. At "If you got four" [Եթե ստացաք չորս] 4 with an INK cross: across divided by up.<br>5. At "the square root of x" [իքսի քառակուսի արմատն է] the formula of the function; the height 2 of the dot.<br>6. At "computing the limit" [սահմանը հաշվելիս] the quotient and its other form; the denominator goes to 4. | `0,01/0,04 = 1/4`; `f(x) = √x`; `(√(4 + h) - 2)/h = 1/(√(4 + h) + 2)`; `f'(4) = 1/4` |
| `root` | With the number you found we can already compute a root without a calculator. For example, the root of four point zero four. From four we go four cells to the right, so the tangent climbs one cell: from two to two point zero one. The true value is smaller, but only by about twenty-five millionths. Why is the error so small? | 1. At "With the number you found" [Ձեր գտած թվով] the 1/4 of the student moves to the middle of the panel, the lens stays.<br>2. At "the root of four point zero four" [արմատ չորս ամբողջ] the root with a question mark.<br>3. At "From four we go" [Չորսից գնում ենք] the ORANGE tangent, the stairs once more, now along it; at "climbs one cell" [բարձրանում է մեկ վանդակ] one up.<br>4. At "to two point zero one" [մինչև երկու ամբողջ] the line of the calculation.<br>5. At "The true value is smaller" [Իրական արժեքն ավելի փոքր է] first the square of 2,01, a little more than 4,04, then the true value and the difference in RED; 'the tangent is above the graph'.<br>6. At "Why is the error" [Ինչո՞ւ է սխալանքն] the RED number is framed, a question mark. | `√4,04 ≈ 2 + 1/4 · 0,04 = 2,01`; `2,01^2 = 4,0401`; `√4,04 ≈ 2,009975`; `0,000025` |
| `gap` | Let us see what the microscope hides. Back to the parabola and the line under it. One step to the right their distance is h squared. At the start that is a whole step, at zoom ten a tenth of the step, at a hundred a hundredth. That is, the distance goes to zero even compared with the step. | 1. At "what the microscope hides" [ինչ է թաքցնում] the last picture of `zoom` is back: zoom 1000, BLUE on ORANGE.<br>2. At "Back to the parabola" [Վերադառնանք պարաբոլին] **the zoom runs backwards to 1,** and the curve opens away from the line.<br>3. At "their distance is" [դրանց հեռավորությունը] one step to the right the RED piece between line and graph; the height of the graph minus the height of the line.<br>4. At "a whole step" [մի ամբողջ քայլ] the RED piece beside the bar: the same length.<br>5. At "at zoom ten" [տասն անգամ խոշորացնելիս] the zoom runs to 10, the piece shrinks to a tenth of the bar, at "at a hundred" [հարյուր անգամ] to a hundredth; the three shares stay as a column.<br>6. At "compared with the step" [քայլի համեմատ] distance divided by step, framed, and that it goes to 0; beside it, small, the error of the root divided by its step 0,04. | `(1 + h)^2 - (1 + 2h) = h^2`; `h^2/h = h`; `1`; `0,1`; `0,01`; `0,000025/0,04 ≈ 0,0006` |
| `line_ask` | Now find the slip. My friend draws another line through the same point, one whose slope is three. My friend says: as we approach the point, its distance goes to zero too, so under the microscope it will also merge with the parabola. Suppose we have enlarged a hundred times. One step to the right, how many steps will this distance be? Pause the video and compute. | 1. At "Now find the slip" [Հիմա գտեք սխալը] the heading; the lens at zoom 1 with the parabola, the tangent goes.<br>2. At "another line" [ուրիշ ուղիղ] the friend's dashed INK line through the point; at this zoom it even meets the parabola one step to the right.<br>3. At "My friend says" [Ասում է] the claim on a speech card, in two lines: 'the distance goes to 0', 'so it merges'.<br>4. At "a hundred times" [հարյուր անգամ] the step h = 0,01 on the task card. The lens does not zoom.<br>5. At "how many steps" [քանի՞ քայլ կլինի] the data: one step to the right the parabola rises by 2h + h², the line by 3h; 'distance = ? steps'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `h = 0,01`; `2h + h^2`; `3h` |
| `line_answer` | Almost one step: ninety-nine hundredths. The distance does go to zero, but the step goes to zero too, and the microscope shows their ratio. Here it goes to one, and the line parts from the graph. Only the line whose slope is the derivative merges. | 1. At "Almost one step" [Գրեթե մեկ քայլ] 0,99 on the card.<br>2. At "The distance does go" [Հեռավորությունն իսկապես] the zoom runs from 1 to 100: the meeting point leaves the lens at the top, line and graph part; the RED piece one step to the right grows from 0 to almost the length of the bar, its share runs along: 0; 0,9; 0,99.<br>3. At "their ratio" [դրանց հարաբերությունը] distance divided by step; on the claim an INK cross at 'so it merges', a check at 'the distance goes to 0'.<br>4. At "Here it goes to one" [Այստեղ այն ձգտում է] 1 - h goes to 1.<br>5. At "Only the line" [Միաձուլվում է միայն] for a line of any slope k: the share goes to the distance of k from 2; a few ghosts fan out, only the ORANGE tangent lies on the graph. **Hold 1 s** on it. | `3h - (2h + h^2) = h - h^2`; `(h - h^2)/h = 1 - h`; `0`; `0,9`; `0,99`; `\|(2 + h) - k\| → \|2 - k\|` |
| `formula` | If the derivative is finite, the increment of the function always has two parts: the derivative times the step, and a remainder that goes to zero even compared with the step. Such a function is called differentiable at this point, and the first part is the differential. Both parts go to zero, so a differentiable function is continuous at this point. The converse is not true: remember the modulus of x. | 1. At "the derivative is finite" [ածանցյալը վերջավոր է] this condition as the first line; at "the increment of the function" [ֆունկցիայի աճը] the left side, in the lens the stairs up to the graph.<br>2. At "the derivative times" [ածանցյալն անգամ քայլը] the ORANGE part and the piece of the stairs up to the tangent.<br>3. At "a remainder" [մնացորդ, որը] the RED part and the RED piece; under it that α goes to 0 as h goes to 0. One line lower the same for the parabola, in the same colours: there α is h, the share seen in `gap`.<br>4. At "is called differentiable" [կոչվում է դիֆերենցելի] 'f is differentiable at x₀' as the name of the whole line; small: 'if this holds with any number A in place of f'(x₀), then A is the derivative'.<br>5. At "the first part" [առաջին մասը՝] the differential under the ORANGE part.<br>6. At "Both parts go to zero" [Երկու մասն էլ] arrows to 0 under both parts, then 'differentiable ⇒ continuous'.<br>7. At "The converse is not true" [Հակառակը ճիշտ չէ] the arrow back with an INK cross, beside it the corner of the modulus. | `f(x_0 + h) - f(x_0) = f'(x_0)·h + α(h)·h`; `α(h) → 0`; `A = f'(x_0)`; `df(x_0) = f'(x_0)·h`; `2h + h^2 = 2·h + h·h` |
| `glue_ask` | Now you build a graph. To the left of one we keep the parabola, and on the right we continue with a straight line. At the joining point there must be neither a break nor a corner, even under the microscope. What is the equation of this line? Pause the video and compute. | 1. At "Now you build" [Հիմա դուք կառուցեք] a plot from -0,5 to 2,5 in the place of the lens.<br>2. At "we keep the parabola" [թողնենք պարաբոլը] the BLUE parabola up to the dot at (1, 1); the right side is empty.<br>3. At "with a straight line" [ուղիղ գծով] the two lines of g on the card, for x ≤ 1 and for x > 1; at the right only a question mark, no line.<br>4. At "neither a break" [ո՛չ խզում] 'no break', at "nor a corner" [ո՛չ անկյուն] 'no corner' as two boxes to tick.<br>5. At "the equation of this line" [այդ ուղղի հավասարումը] the two unknown numbers.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. **The slope of the parabola at 1 is not on the card:** remembering it is the task. | `g(x) = x^2`; `g(x) = kx + b`; `(1, 1)`; `k = ?`; `b = ?` |
| `glue_answer` | Two x minus one. The slope has to be two, otherwise a corner appears. And so that there is no break, the line has to pass through the joining point, where the value is one. The line y equal to x passes through this point but leaves a corner. The slope of two x is right, but the graph breaks. The answer is exactly the tangent of the parabola. | 1. At "Two x minus one" [Երկու իքս հանած մեկ] the equation; the ORANGE line grows from the dot to the right.<br>2. At "The slope has to be" [Թեքությունը պետք է] k, a check at 'no corner'.<br>3. At "pass through the joining point" [անցնի միացման կետով] b from the value at the point, a check at 'no break'.<br>4. At "The line y equal to x" [Իգրեկ հավասար իքս] this line instead, dashed; a small lens at the joining point shows the corner; INK cross.<br>5. At "The slope of two x" [Երկու իքսի թեքությունը] this line instead; the break between 1 and 2 at the joining point; INK cross.<br>6. At "exactly the tangent" [հենց պարաբոլի շոշափողն] the ORANGE line is back, its left half dashed under the parabola: the tangent, with its general equation. | `y = 2x - 1`; `k = 2`; `1 = 2·1 + b`; `b = -1`; `y = x`; `y = 2x`; `y = f(x_0) + f'(x_0)(x - x_0)` |
| `task_ask` | The last problem. Compute the cube of one point zero two with the tangent drawn at the point x equal to one. The brackets are already opened on the screen. What do you get, and will it be smaller than the exact value, or larger? Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the task card; the plot goes.<br>2. At "the cube of" [Մեկ ամբողջ երկու] the power with a question mark, the step.<br>3. At "the tangent drawn at" [իքս հավասար մեկ կետում] the function and the point.<br>4. At "The brackets" [Փակագծերն] the expansion in powers of h; all in INK, no part marked.<br>5. At "smaller than the exact value" [փո՞քր կլինի] the two choices 'smaller' and 'larger'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. No graph of the cube on the card. | `1,02^3 ≈ ?`; `h = 0,02`; `f(x) = x^3`; `x_0 = 1`; `(1 + h)^3 = 1 + 3h + 3h^2 + h^3` |
| `task_answer` | One point zero six, and that is smaller than the exact value. The tangent is one plus three h, and three h is six hundredths. The remainder is three h squared plus h cubed, and it is positive. With the root the tangent was above the graph, here it is below. | 1. At "One point zero six" [Մեկ ամբողջ վեց] the number, a check at 'smaller'.<br>2. At "The tangent is one plus" [Շոշափողը մեկ գումարած] 1 + 3h turns ORANGE in the expansion, the derivative 3; at "three h is six" [երեք հաշը վեց] the calculation.<br>3. At "The remainder is" [Մնացորդը երեք հաշ] 3h² + h³ turns RED; at "it is positive" [այն դրական է] greater than 0.<br>4. At "With the root" [Արմատի դեպքում] two small pictures side by side: the root with its tangent above, at "here it is below" [այստեղ՝ ներքև] the cube with its tangent below, drawn at a zoom at which the bend is seen; after the last word the exact value and the error in RED. **Hold 1 s** on them. | `1 + 3·0,02 = 1,06`; `f'(1) = 3`; `3h^2 + h^3 > 0`; `1,02^3 = 1,061208`; `0,001208` |
| `takeaway` | Let us sum up. The derivative is the limit of the ratio of the increments when the step goes to zero. If it is finite, under the microscope the graph merges with the tangent: the remainder goes to zero even compared with the step. That is why near the point we can compute with the tangent. Continuity alone is not enough: the corner of the modulus stays a corner. | The takeaway card (below); each line appears when it is named.<br>1. At "The derivative is" [Ածանցյալն աճերի] line 1.<br>2. At "If it is finite" [Եթե այն վերջավոր է] line 2 with a small lens, at "the remainder goes" [մնացորդը ձգտում է] its RED part.<br>3. At "we can compute" [կարելի է հաշվել] line 3.<br>4. At "Continuity alone" [Միայն անընդհատությունը] line 4 with the small corner. | `f'(x_0) = lim_{h→0} (f(x_0 + h) - f(x_0))/h`; `f(x_0 + h) = f(x_0) + f'(x_0)h + α(h)h`; `α(h) → 0`; `f(x_0 + h) ≈ f(x_0) + f'(x_0)h` |
| `closing` | A question to think about at home, write the answer in the comments. Let us multiply x squared by the sine of one over x, and at the point zero take zero. Near zero this function swings infinitely many times. Does its derivative exist at the point zero, and what will the microscope show? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**.<br>2. At "Let us multiply" [Իքս քառակուսին] the two lines of the function, for x ≠ 0 and at 0.<br>3. At "Near zero" [Զրոյի մոտ] its BLUE graph away from zero; a disc with a question mark covers the middle, as in stop 1. No other curve, no zoom, no tangent.<br>4. At "Does its derivative" [Գոյություն ունի՞] the question, at "what will the microscope" [ի՞նչ ցույց կտա] the disc pulses; 'write the answer in the comments' and the credit line. **Hold 2 s**, nothing moves. | `f(x) = x^2 sin(1/x)`; `f(0) = 0` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_zoom -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `predict_ask` | 96 | 7 | predicts which of three graphs becomes a straight line that is not vertical at 0 | none: "a modulus makes a corner"; here both pieces arrive with slope 0. 3: "no modulus, no corner, so it is smooth"; it does become straight, but vertical. 1: "each half is a straight line already"; the two halves are not one line | `definition`: the modulus as the limit that does not exist; `formula`: continuity is not enough |
| 2 | `read_ask` | 99 | 7 | counts cells and divides: 1 up over 4 across | 4: across divided by up. 0,0025: the slope multiplied by the size of the cell once more, "because it is so small". 0,01: only the rise. 1: one cell up, not divided | `root`, the next beat: with this number the root of 4,04 |
| 3 | `line_ask` | 100 | 8 | computes (3h - 2h - h²) : h for h = 0,01 and so finds the slip: the friend did not divide by the step | 0, or "too small to see": the distance itself is 0,0099; it is the friend's own slip, because the step is just as small. 1: h² dropped, right in the limit, not exact. 0,0099: the distance as a number, not in steps | `line_answer`; the exact word for it, differentiable, in `formula` |
| 4 | `glue_ask` | 74 | 8 | builds a line from two conditions, value and slope | y = x: only the value, it leaves a corner (slopes 2 and 1). y = 2x: only the slope, it leaves a break (values 1 and 2) | `glue_answer`: the general equation of the tangent, the tool of stop 5 |
| 5 | `task_ask` | 46 | 8 | splits an increment into the part with h and the rest, computes the first, decides by the sign of the second | larger: "with the root it came out too large". 1,0612: also takes 3h², which is not on the tangent. 1,02: the slope taken as 1 | the final task |

Stops 4 and 5 are close together on purpose: the last third belongs to the student. `closing` asks a sixth question, without an answer.

## Takeaway card

f is defined around x₀.

1. f'(x₀) is the limit of (f(x₀ + h) - f(x₀))/h as h → 0;
2. it is finite exactly when f(x₀ + h) = f(x₀) + f'(x₀)h + α(h)h with α(h) → 0 as h → 0: under the microscope graph and tangent merge (framed, α(h)h in
   RED);
3. so for h near 0: f(x₀ + h) ≈ f(x₀) + f'(x₀)h;
4. differentiable at x₀ ⇒ continuous at x₀, not the other way round: |x| at 0.

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

1,02³ with the tangent of x³ at 1. No rule for the derivative of a cube is needed: the expansion (1 + h)³ = 1 + 3h + 3h² + h³ is on the card, and the
student has to say which part belongs to the tangent. That is the content of `formula`, not a new number in the calculation of the root. 1 + 3·0,02 = 1,06.
The rest, 3h² + h³, is positive for h = 0,02, so 1,06 is too small; exactly 1,061208, the error is 0,001208.

## Closing question (not answered in the video)

x²·sin(1/x), 0 at 0. The answer is in `BRIEF.md` for us; nothing in the video says or shows it. In the build: no bounding curves, no zoom, the
middle stays covered, and the graph is drawn only away from zero.

## Rigour, for the build

- **What "merges" means.** Enlarged 1/h times, the graph over the window is t ↦ (f(x₀ + ht) - f(x₀))/h for |t| ≤ 3, and its distance from the line
  A·t is |t·α(ht)|, at most 3 times the largest |α| on [-3h, 3h]. So all of the picture, not only the point one step to the right,
  approaches the line A·t exactly when α → 0, that is when f'(x₀) = A is finite. The voice says "merges" for this limit; at a fixed zoom it says
  "seem to have merged" and "the eye can no longer tell".
- **What the eye can see** (`check_numbers.py`): inside the lens the largest gap between parabola and tangent is 32 pixels at zoom 10, 3,6 at 100 and 0,4
  at 1000 (1080p). That is why the zoom goes to 1000 and why the tangent is drawn only there.
- **h may be negative.** The zoom is 1/|h|; the table of `quotient` has a column for the left side, where the quotient is 2 + h with h < 0.
- **Infinite derivatives.** In the course a derivative may be +∞ (4.1.1), and then the tangent is vertical (4.1.6). So the voice never says that the cube
  root has no derivative at 0, only that its slope grows without bound; the screen says 'not finite'.
- **|x|:** |ht|/h = |t| for every h > 0, therefore its lens shows exactly the same picture at every zoom.
- **`hook`:** a sphere with radius 6371 km; 50 m from the touching point it is 0,196 mm below the tangent line. The picture is not to scale and says so.
- **`read_ask`** asks for an approximate value: four cells to the right the graph is 0,0025 cell below the corner of the grid. The limit in `read_answer`
  makes the 1/4 exact.
- **`root`:** (2 + h/4)² = 4 + h + h²/16, so the tangent is above the root for every h ≠ 0. On screen the square of 2,01 is enough.
- **`line_ask`:** at zoom 1 the friend's line is the secant through (1, 1) and (2, 4). One step to the right its distance from the parabola is 0
  there; that is why the task names the zoom 100.
- **`glue_answer`:** g is continuous at 1 only if k + b = 1; then the slope from the right is k, from the left 2. So k = 2, b = -1 is the only
  answer.
- **"Small compared with the step" is a limit, not a size.** The voice always says "goes to zero compared with the step".

## Notes for the build

- One helper for the lens: function in steps, zoom, grid, bar, readout. The zoom runs with constant speed in the exponent. The readout has at most
  two significant digits while it runs, so that few formulas are typeset, and stands exactly at 1, 10, 100, 1000 when these are named.
- `zoom`: the three factors of ten take 4,1 s, 3 s and 3,9 s by the voice; one constant speed of 3,7 s each is calmer than three
  speeds, the pulses may come half a second beside the words.
- The ORANGE line under the BLUE curve must be wide enough to be seen as an edge at 720p.
- `predict_answer`: only one lens moves at a time.
- `line_ask`: the lens stays at zoom 1. If it zoomed, the answer would be on the screen.
- `gap` and `line_answer` use the same place for the RED piece and the same column for its share, so that 1; 0,1; 0,01 and 0; 0,9; 0,99 can be compared.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Ի՞նչ է ցույց տալիս մանրադիտակը / Ածանցյալ և դիֆերենցիալ |
| `hook` | մասշտաբը պահպանված չէ / Ե՞րբ է կորը դառնում ուղիղ / Ի՞նչ է ասում այդ ուղիղը |
| `lens` | քայլ |
| `predict_ask` | Ո՞րը կդառնա ուղիղ, որն ուղղաձիգ չէ / 1 / 2 / 3 / ոչ մեկը / Դադար տվեք և ընտրեք |
| `predict_answer` | վերջավոր չէ |
| `quotient` | h-ը դասընթացի Δx-ն է / խոշորացումը / մեկ քայլ աջ / մեկ քայլ ձախ |
| `definition` | հատողի թեքությունը / վերջավոր / շոշափող / f-ը որոշված է x₀ կետի շրջակայքում, h ≠ 0 / շոշափողի թեքությունն ածանցյալն է |
| `read_ask` | վանդակի կողմը / Դադար տվեք և հաշվեք |
| `root` | շոշափողը գրաֆիկից վերև է |
| `gap` | հեռավորությունը / հեռավորությունը՝ քայլերով |
| `line_ask` | Գտեք սխալը / Հեռավորությունը ձգտում է զրոյի / Ուրեմն ուղիղը կմիաձուլվի / պարաբոլի աճը / ուղղի աճը / հեռավորությունը քանի՞ քայլ է / Դադար տվեք և հաշվեք |
| `formula` | ֆունկցիայի աճը / մնացորդ / դիֆերենցիալ / f-ը դիֆերենցելի է x₀ կետում / եթե սա ճիշտ է որևէ A թվով, ապա A-ն ածանցյալն է / դիֆերենցելի ⇒ անընդհատ |
| `glue_ask` | առանց խզման / առանց անկյան / Դադար տվեք և հաշվեք |
| `glue_answer` | շոշափողի հավասարումը |
| `task_ask` | Վերջին խնդիրը / ճշգրիտ արժեքից փոքր / ճշգրիտ արժեքից մեծ / Դադար տվեք և լուծեք |
| `task_answer` | շոշափող / մնացորդ / սխալանքը |
| takeaway card | f-ը որոշված է x₀ կետի շրջակայքում / Ածանցյալը / Վերջավոր ածանցյալ՝ գրաֆիկը և շոշափողը միաձուլվում են / Երբ h-ը մոտ է զրոյի / Դիֆերենցելի ⇒ անընդհատ, հակառակը ճիշտ չէ |
| closing card | Մի հարց տանը մտածելու համար / Գոյություն ունի՞ f'(0)-ն / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Wordings for the owner

Used in the script first, then the alternative. None of them is decided.

| # | used | alternative | why it is a question |
|---|------|-------------|----------------------|
| 1 | մանրադիտակ | խոշորացույց | the picture of the whole video and its title; both words are common |
| 2 | գրաֆիկը միաձուլվում է շոշափողին | գրաֆիկը ձուլվում է շոշափողին | «համընկնում է» would be false, they only cannot be told apart |
| 3 | ձգտում է զրոյի նույնիսկ քայլի համեմատ | ավելի արագ է ձգտում զրոյի, քան քայլը | the first says what the lens shows, the second is the usual phrase |
| 4 | ծռվածությունը հազիվ է երևում | կորությունը հազիվ է երևում | «կորություն» is the term for curvature, which is not meant |
| 5 | գրաֆիկը պառկում է առանցքի վրա | գրաֆիկը մոտենում է առանցքին | picture against plain word |
| 6 | անկյունը մնում է անկյուն | բեկման կետը մնում է բեկման կետ | the corner of a graph |
| 7 | արմատ չորս ամբողջ չորս հարյուրերորդական | չորս ամբողջ չորս հարյուրերորդականի արմատը | read like «լոգարիթմ երկու» (A99) |
| 8 | մեկ քայլ աջ | հաշ-ի չափով աջ | "step" is both the bar on the screen and the number h |

## Length

20 beats, 5661 characters, 8:50 with 45 s of pauses and holds and 7.0 s after the beats. That is 38 s in the five stops, 7 s of holds (`zoom` 2, `predict_answer` 1, `line_answer` 1, `task_answer` 1, `closing`
2) and 0,35 s after every beat, all on top of the voice at 710 characters a minute.

Nine minutes are passed only if the voice is slower than about 696 characters a minute. If the voiced cut runs over, the next things to go: in `takeaway` "the remainder goes to zero even compared with the step" (it stands on the card), then "The answer is exactly the tangent of the
parabola" (the screen says it), then the last sentence of `definition` (the lens of the modulus says it).

## Changes against the brief

1. **The cube root instead of √x in stop 1.** √x is defined on one side of 0 only, so its picture is half a line and one would have to speak of a
   one-sided derivative. The cube root becomes a whole vertical line, so "straight, but vertical" is seen at once. √x comes in stop 2, at 4.
2. **Stop 2 reads the slope off a grid of cells, for √x at 4,** not from four numbers for x² at 3. The window of the brief is 0,02 wide and 0,12 high: with the same
   zoom in both directions it is a strip six times as high as wide, and four decimals to subtract are a calculation, not reading a picture.
   1/4 is then used by the next beat for the root of 4,04, with the student's own number.
3. **Another slip in stop 3.** "Every graph without a gap becomes straight" is answered by |x| in stop 1. The new slip, "the distance of my line goes to 0 too",
   needs the sentence the video is about: compare with the step. The brief's point about continuity is kept in `formula`.
4. **A new stop 4: continue the parabola by a straight line.** Each wrong answer forgets one of the two conditions, continuity or slope, and the answer is
   the equation of the tangent, which the last task needs. Five stops instead of four.
5. **The root comes before the remainder,** as the question "why is the error so small?", and not after it.
6. **The hook has a number:** 0,2 mm on half a pitch.
7. **The brief's "small compared with h" became a statement about the lens:** the gap in steps is α(h), and this is what the eye sees. At zoom 100 it is still 3,6
   pixels, so the tangent waits until 1000.
8. The true root is shown as 2,009975 and not as 2,00998: 2,01 - 2,00998 would be 0,00002, against the error 0,000025 beside it.

**Left out for length:** the infinite derivative and its vertical tangent in general, one-sided derivatives, the invariance of the differential, a
second reading task with a negative slope (good for the site page).
