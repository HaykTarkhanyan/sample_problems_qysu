# What a microscope shows: derivative and differential (script, version 2)

The script of the video `ma_zoom`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_zoom.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding.

`python -I math_analysis/active_videos/zoom/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Ի՞նչ է ցույց տալիս մանրադիտակը» (What does the microscope show?).

**After the video the student can:**

1. estimate a derivative from an enlarged picture, and say why the exact value needs a limit;
2. say which graphs approach a straight line under the microscope and which never do, and give |x| as the example that continuity is not enough;
3. say what "small compared with the step" means, and use it to tell the tangent from every other line through the point;
4. continue a graph by a straight line without a break and without a corner;
5. compute a value with the tangent and say on which side the error lies.

**Source:** V. Musoyan, *Mathematical analysis*, part 1: 4.1.1 (derivative), 4.1.3 (increment formula, continuity), 4.1.6 (tangent), 4.2.1
(differentiability, differential); PDF pages 94, 97, 100-104. It comes before the mean value theorem and Taylor's formula in the
course and uses nothing from them; no differentiation rule is used either.

## The thread

"The microscope shows ratios to the step." What is seen one step to the right of the point is the increment divided by the step, and the gap between graph
and line is seen divided by the step. The derivative (`quotient`, `definition`), the wrong line of the friend (`line_ask`) and differentiability
(`formula`, `window`) are this one sentence, three times.

The student's own 1/4 of stop 2 computes a root in the next beat; the form y = 1 + k(x - 1) of stop 4 is the tool of stop 5.

## Words

**Step** («քայլ») is the length of the scale bar, the number **s** > 0: always one unit long on the screen, its value is 1; 0,1; 0,01; 0,001. The zoom is 1/s,
«խոշորացնել ... անգամ». **h** («հաշ») is the increment of x and may be negative: h = s one step to the right, h = -s one step to the left. The gap between
graph and line is «տարբերություն»; on the screen once in full, «ուղղաձիգ տարբերություն», because it is measured at the same x. A line is named by its slope with
«որի թեքությունը երեք է», because «երեք թեքությամբ ուղիղ» can be heard as "with three slopes"; the point is «իքս հավասար մեկ կետ», because «մեկ կետ»
is "one point". k, b, A, s and Δx are not spoken («կա» is also "there is").

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the graph of the function |
| ORANGE | the tangent, its slope, the differential |
| RED | the vertical difference between the graph and a straight line, the remainder, nothing else |
| INK | points, the scale bar, stairs, cards, the friend's line and other wrong lines (dashed), checks and crosses |
| MUTED | grid, axes, tick values, secants, ghosts |

## Fixed places on the screen

- **The lens,** left: a window 6 units wide and 6,3 high with rounded edges, the point in its middle. It shows 3 steps to each side and a little more
  up and down. **One step is one unit of the screen in both directions, at every zoom.**
- **The scale, at every lens:** the zoom (`× 100`) above its left corner, the bar with the value of the step under it. In `read_ask` to `root` the
  side of a cell takes the place of both.
- **Panel,** right: formulas and numbers. The pause sign and the ring stand at one place in the whole series, the right lower part of the panel; the
  question cards keep it free.
- **Three small lenses** side by side in `predict_ask` and `predict_answer`, each with its own bar and zoom.

A graph is computed for the window, in steps: for x² at 1 the lens shows the height 2t + s·t² over t. Lines keep their width. A graph is
cut where it leaves the lens. The grid shows the zoom: its lines run outwards from the point and a ten times finer one fades in.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_zoom -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The Earth is round, but on a football pitch we do not notice it. Fifty metres from the centre of the pitch the Earth's surface departs from a straight line by only about zero point two millimetres. And what happens if we put the graph of a function under a microscope? When will it become straight, and what will that line tell us? | 1. At "The Earth is round" [Երկիրը կլոր է] a large BLUE circle; the title above.<br>2. At "on a football pitch" [ֆուտբոլի դաշտում] a small frame on its top; its content opens in a lens beside it: a pitch on ground that looks flat.<br>3. At "Fifty metres" [հիսուն մետր] half of the pitch is measured from its centre; the straight line in ORANGE.<br>4. At "departs from" [ուղիղ գծից շեղվում է] the ground bends, far too much, at the end of the pitch the RED gap with its size; 'not to scale'.<br>5. At "the graph of a function" [ֆունկցիայի գրաֆիկը] the Earth goes, a BLUE curve takes its place, an empty lens glides along it.<br>6. At "When will it become" [Ե՞րբ կդառնա] the first question, at "what will that line" [ի՞նչ կասի մեզ] the second. | `50 m`; `≈ 0,2 mm` |
| `lens` | Let us take x squared and hold the microscope over the point x equal to one. It enlarges equally in both directions. The segment at the bottom is our step. On the screen it is always the same, but when we enlarge it means a smaller and smaller number. | 1. At "x squared" [իքս քառակուսին] the overview on the right: axes and the parabola.<br>2. At "the point x equal to one" [իքս հավասար մեկ կետի] the dot at (1, 1), the frame round it, the lens opens on the left with the same piece of the graph.<br>3. At "equally in both directions" [հավասարապես խոշորացնում է] two arrows of equal length, one across, one up.<br>4. At "The segment at the bottom" [Ներքևի հատվածը] the scale bar with 'step', the letter s and its value.<br>5. At "always the same" [միշտ նույնն է] the bar pulses.<br>6. At "smaller and smaller" [ավելի ու ավելի փոքր] beside the value, MUTED, the values it will have. The graph does not move yet. | `y = x^2`; `x_0 = 1`; `× 1`; `s = 1`; `0,1`; `0,01` |
| `zoom` | Let us enlarge and watch what happens to the curve. Ten times: the curve is still clearly bent. A hundred times: the bend is barely visible. A thousand times: the eye can no longer tell the curve from a straight line. From which line? One step to the right, two steps up. Let us draw that line under the curve. The two seem to have merged. | 1. At "Let us enlarge" [Խոշորացնենք և հետևենք] **the high point: one zoom from 1 to 1000 without a stop,** the same speed all the way. Grid lines run outwards, finer ones fade in, the zoom and the value of the step run along, the frame in the overview shrinks to a dot.<br>2. At "Ten times" [Տասն անգամ] the zoom passes 10.<br>3. At "A hundred times" [Հարյուր անգամ] it passes 100.<br>4. At "A thousand times" [Հազար անգամ] it arrives at 1000 and rests. No tangent so far.<br>5. At "One step to the right" [Մեկ քայլ աջ] INK stairs from the point: one step across, at "two steps up" [երկու քայլ վեր] two up.<br>6. At "Let us draw that line" [Գծենք այդ ուղիղը] the ORANGE line runs through the lens **under** the curve; it is wider, so that it shows as an edge on both sides. **Hold 2 s** on this picture. | `× 10`; `× 100`; `× 1000`; `0,1`; `0,01`; `0,001` |
| `predict_ask` | Now it is your turn. Here are three functions: the modulus of x, x multiplied by the modulus of x, and the cube root of x. We hold the microscope over the point zero. As we enlarge, which graph will approach a straight line that is not vertical: the first, the second, the third, or none? Pause the video and choose. | 1. At "Here are three functions" [Ահա երեք ֆունկցիա] three small lenses at zoom 1, empty, only axes, each with its bar.<br>2. At "the modulus of x" [իքսի մոդուլը] the first formula and graph, at "x multiplied by" [իքսը՝ բազմապատկած] the second, at "the cube root" [իքսի խորանարդ արմատը] the third. **A disc with a question mark covers the middle of each lens,** so that nobody sees what happens at zero.<br>3. At "over the point zero" [զրո կետի վրա] in each lens a mark on the axis one step to the right of zero; the discs pulse.<br>4. At "which graph will approach" [ո՞ր գրաֆիկը կմոտենա] the question under the lenses, with 'none' as the fourth choice, and the hint 'compare the height one step from zero with the step'.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `\|x\|`; `x\|x\|`; `∛x`; `x_0 = 0` |
| `predict_answer` | The second. One step to the right of zero its height is the square of the step, and when we enlarge, the graph lies down on the axis. It is made of two pieces, but it has no corner. The graph of the modulus does not change at all: the corner stays a corner. And the cube root does become straight, but it approaches a vertical line: its slope grows without bound. | 1. At "The second" [Երկրորդը] the check on the second lens; the discs go.<br>2. At "One step to the right" [Զրոյից մեկ քայլ] only the second lens zooms, from 1 to 1000; its height one step from zero, divided by the step, runs along; in the end the horizontal tangent in ORANGE under it.<br>3. At "made of two pieces" [կազմված է երկու կտորից] the two pieces light up one after the other.<br>4. At "The graph of the modulus" [Մոդուլի գրաֆիկն] the first lens zooms from 1 to 1000: the grid and the value of the step run, **the graph stands still**; the slopes on its two arms.<br>5. At "the cube root" [խորանարդ արմատն] the third lens zooms from 1 to 1000, the graph rises towards the vertical; the slope of its secant, one step wide, runs from 1 to 100, with the zoom beside it. After the move the vertical line and the derivative, infinite. INK crosses on the first and the third. **Hold 1 s** with the three pictures side by side. | `s^2/s = s`; `1`; `0,001`; `-1`; `∛s/s`; `100`; `f'(0) = +∞` |
| `quotient` | Back to the parabola. Why was the slope of the line two? Let us denote the increment of x by h. The increment of the function is two h plus h squared. We divide it by h: two plus h. One step to the right this is three at first, at zoom ten two point one. Both from the right and from the left it goes to two. | 1. At "Back to the parabola" [Վերադառնանք պարաբոլին] the large lens at zoom 1; the last picture of `zoom` as a small MUTED thumbnail with its stairs and the 2.<br>2. At "the slope of the line" [ուղղի թեքությունը] a question mark at the 2 of the thumbnail.<br>3. At "the increment of x" [Իքսի աճը] h under the first piece of new stairs in the live lens; small: 'h is the Δx of the course'; at "The increment of the function" [Ֆունկցիայի աճը] the second piece, up to the graph, and the first formula.<br>4. At "We divide it by" [Բաժանենք հաշի] the second formula; the MUTED secant through the two points.<br>5. At "One step to the right" [Մեկ քայլ աջ] the live rise is 3, first column of the table, h = s; at "at zoom ten" [տասն անգամ խոշորացնելիս] the zoom runs on to 1000 and the table fills. The secant always ends one step to the right, only its slope changes.<br>6. At "from the left" [ձախից] the same one step to the left, h = -s: the second row, then the limit. | `f(1 + h) - f(1) = 2h + h^2`; `(2h + h^2)/h = 2 + h`; `2 + h → 2`; `h = s`; `h = -s`; `3`; `2,1`; `2,01`; `2,001`; `1`; `1,9`; `1,99`; `1,999` |
| `definition` | This ratio is the slope of the secant. Its limit, when h goes to zero, is called the derivative at this point. The secant approaches the tangent, and a finite derivative is the slope of the tangent. For our second graph this limit at zero is zero, and for the modulus it does not exist: from the right it is one, from the left minus one. | 1. At "the slope of the secant" [հատողի թեքությունն է] the lens is at zoom 1 again, the secant pulses; the quotient of the increments.<br>2. At "Its limit" [Դրա սահմանը] the limit in front of the quotient.<br>3. At "is called the derivative" [կոչվում է ածանցյալ] the left side; 'f is defined around x₀, h ≠ 0'.<br>4. At "The secant approaches" [Հատողը մոտենում է] the second point slides to the first, the secant turns; at the end the ORANGE tangent, for the parabola the value 2. Nothing is said yet about the whole picture.<br>5. At "For our second graph" [Մեր երկրորդ գրաֆիկի] the second small lens of stop 1 with its quotient, which goes to 0.<br>6. At "for the modulus" [մոդուլի համար] the first small lens; at "from the right" [աջից մեկ է] the quotient on the right arm, at "from the left" [ձախից՝ մինուս] on the left one, 'does not exist'. | `f'(x_0) = lim_{h→0} (f(x_0 + h) - f(x_0))/h`; `f'(1) = 2`; `h\|h\|/h = \|h\| → 0`; `\|h\|/h = 1`; `\|h\|/h = -1` |
| `read_ask` | Here is another graph under the microscope, at the point x equal to four. The side of a cell is one hundredth in both directions. What is the derivative at this point, approximately? Pause the video and compute. | 1. At "another graph" [մեկ ուրիշ գրաֆիկ] the lens with a grid of cells half a unit wide and the BLUE graph, the dot in the middle; no formula, no tangent, the height of the point is not given.<br>2. At "x equal to four" [իքս հավասար չորս] the place of the dot under the lens.<br>3. At "The side of a cell" [Վանդակի կողմը] one cell is framed, its size at both sides.<br>4. At "What is the derivative" [Մոտավորապես որքա՞ն է] the question on the panel.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `x_0 = 4`; `0,01`; `f'(4) ≈ ?` |
| `read_answer` | About one quarter. Four cells to the right, almost one up. The size of a cell plays no part: it cancels in the division. The graph is that of the square root, and when h goes to zero, the slope of the secant goes to exactly one quarter. | 1. At "About one quarter" [Մոտ մեկ քառորդ] the approximate value in place of the question mark.<br>2. At "Four cells to the right" [Չորս վանդակ աջ] stairs from the dot in one motion, four cells across and up to the graph.<br>3. At "plays no part" [դեր չի խաղում] the quotient of the two lengths, 0,01 cancels; small, crossed out in INK: the reversed division, 4.<br>4. At "The graph is that of" [Գրաֆիկը քառակուսի] the formula of the function, the point (4, 2).<br>5. At "when h goes to zero" [երբ հաշը ձգտում է] the quotient and its other form.<br>6. At "exactly one quarter" [ճիշտ մեկ քառորդի] its limit; only now the exact derivative. | `Δy/Δx ≈ 0,01/0,04 = 1/4`; `0,04/0,01 = 4`; `f(x) = √x`; `(4, 2)`; `(√(4 + h) - 2)/h = 1/(√(4 + h) + 2)`; `f'(4) = 1/4` |
| `root` | With this number you can already compute a root, for example the root of four point zero four. From four we go four cells to the right, so the tangent climbs one cell, to two point zero one. Its square is slightly larger, but the error is only about twenty-five millionths. | 1. At "With this number" [Այս թվով] the 1/4 of the student stays, the rest of the panel goes; the lens stays.<br>2. At "the root of four point zero four" [արմատ չորս ամբողջ] the root with a question mark.<br>3. At "From four we go" [Չորսից գնում ենք] the ORANGE tangent, the stairs along it; at "the tangent climbs" [շոշափողը բարձրանում է] exactly one cell up.<br>4. At "to two point zero one" [մինչև երկու ամբողջ] the line of the calculation.<br>5. At "Its square is" [Դրա քառակուսին] the square of 2,01 against 4,04.<br>6. At "the error is only" [սխալանքն ընդամենը] from this, in one line, the exact error, its sign and its size, in RED. | `√4,04 ≈ 2 + 1/4 · 0,04 = 2,01`; `2,01^2 = 4,0401 > 4,04`; `2,01 - √4,04 = 0,0001/(2,01 + √4,04) ≈ 0,000025` |
| `gap` | And what did the microscope hide? Back to the parabola and the line under it. One step to the right their difference is the square of the step. At the start that is a whole step, at zoom ten a tenth of the step, at a hundred a hundredth. That is, the difference goes to zero even compared with the step. | 1. At "what did the microscope hide" [ի՞նչ թաքցրեց մանրադիտակը] the last picture of `zoom` is back: zoom 1000, BLUE on ORANGE.<br>2. At "Back to the parabola" [Վերադառնանք պարաբոլին] **the zoom runs backwards to 1,** and the curve opens away from the line.<br>3. At "their difference is" [դրանց տարբերությունը] a guide at the x one step to the right, on it the RED piece between line and graph, 'vertical difference' (this label once); the first formula.<br>4. At "a whole step" [մի ամբողջ քայլ] on the panel the step and the difference as two bars, one under the other: the same length.<br>5. At "at zoom ten" [տասն անգամ խոշորացնելիս] the zoom runs to 10, at "at a hundred" [հարյուր անգամ] to 100; the RED piece and its bar shrink; the shares stay as a column.<br>6. At "compared with the step" [քայլի համեմատ] difference divided by step, framed. | `(1 + s)^2 - (1 + 2s) = s^2`; `s^2/s = s → 0`; `1`; `0,1`; `0,01` |
| `line_ask` | Now find the slip. My friend draws another line through the same point, one whose slope is three. My friend says: as we approach the point, the difference of these two goes to zero as well, so under the microscope they will merge. Suppose we have enlarged a hundred times. One step to the right, how many steps will this difference be? Pause the video and compute. | 1. At "Now find the slip" [Հիմա գտեք սխալը] the heading; the lens at zoom 1 with the parabola, the tangent goes.<br>2. At "another line" [ուրիշ ուղիղ] the friend's dashed INK line through the point; at this zoom it even meets the parabola one step to the right.<br>3. At "My friend says" [Ասում է] the claim on the panel: 'the difference goes to 0', 'so they merge'.<br>4. At "Suppose we have enlarged" [Ենթադրենք՝ խոշորացրել ենք] **the lens goes and a static card takes its place** (the picture at zoom 1 would show a difference of 0): the zoom, h = 0,01, and one step to the right, in steps: the parabola rises by 2 + h, the line by 3.<br>5. At "how many steps" [քանի՞ քայլ կլինի] 'difference = ? steps'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `× 100`; `h = 0,01`; `2 + h`; `3` |
| `line_answer` | Almost one step: ninety-nine hundredths. The difference does go to zero, but the step goes to zero too, and the microscope shows their ratio. Here it goes to one, and the line parts from the graph. Only the line whose slope is the derivative merges. | 1. At "Almost one step" [Գրեթե մեկ քայլ] the subtraction on the card.<br>2. At "The difference does go" [Տարբերությունն իսկապես] the lens is back at zoom 1 and runs to 100: the meeting point leaves the lens at the top, line and graph part; the RED piece one step to the right grows from 0 to almost the length of the bar, its share runs along: 0; 0,9; 0,99.<br>3. At "their ratio" [դրանց հարաբերությունը] on the claim a check at 'the difference goes to 0', an INK cross at 'so they merge'.<br>4. At "Here it goes to one" [Այստեղ այն ձգտում է] the difference in steps and its limit.<br>5. At "Only the line" [Միաձուլվում է միայն] a line of any slope k: the difference in steps goes to the distance of k from 2; the dashed line turns until it lies under the graph and is ORANGE. **Hold 1 s** on it. | `3 - 2,01 = 0,99`; `3 - (2 + s) = 1 - s → 1`; `0`; `0,9`; `0,99`; `\|(2 + s) - k\| → \|2 - k\|` |
| `formula` | In general a function is called differentiable at a point if its increment consists of two parts: some constant times h, and a remainder that goes to zero even compared with h. We divide by h: the ratio goes to the constant, so it is exactly the derivative. And conversely: it is enough that the derivative is finite. The first part is called the differential. | 1. At "a function is called differentiable" [ֆունկցիան կոչվում է դիֆերենցելի] a graph of any function in the lens, 'f is differentiable at x₀, if'.<br>2. At "its increment consists" [աճը կազմված է] the increment, the stairs up to the graph; at "some constant times" [ինչ-որ հաստատուն] the ORANGE part A·h with its piece of the stairs, at "a remainder" [մնացորդ, որը] the RED part with its piece; under it that α goes to 0. A is only a number so far.<br>3. At "We divide by h" [Բաժանենք հաշի] the same line divided by h; the ratio goes to A.<br>4. At "it is exactly the derivative" [այն հենց ածանցյալն է] A is the derivative, framed.<br>5. At "And conversely" [Եվ հակառակը] with a finite derivative take this as α: it goes to 0; an arrow in both directions.<br>6. At "The first part" [Առաջին մասը] the name differential under the ORANGE part. | `f(x_0 + h) - f(x_0) = A·h + α(h)·h`; `α(h) → 0`; `(f(x_0 + h) - f(x_0))/h = A + α(h) → A`; `A = f'(x_0)`; `α(h) = (f(x_0 + h) - f(x_0))/h - f'(x_0) → 0`; `df(x_0) = f'(x_0)·h` |
| `window` | At all points of the window the remainder goes to zero compared with the step; that is why the whole picture merges. Both parts of the increment go to zero, so a differentiable function is continuous at this point. The converse is not true: the modulus is continuous at zero, but has a corner. | 1. At "At all points of the window" [Պատուհանի բոլոր կետերում] the RED area between graph and tangent over the whole window; the gap over the place t, in steps.<br>2. At "goes to zero" [ձգտում է զրոյի, դրա] the zoom runs from 1 to 1000 and the area closes everywhere at once.<br>3. At "Both parts of" [Աճի երկու մասն] the formula of `formula`, both parts go to 0.<br>4. At "is continuous at this point" [այդ կետում անընդհատ է] 'differentiable ⇒ continuous'.<br>5. At "The converse is not true" [Հակառակը ճիշտ չէ] the arrow back with an INK cross, beside it the small lens of the modulus. | `\|t·α(st)\| → 0`; `\|t\| <= 3`; `A·h + α(h)·h → 0` |
| `glue_ask` | Now you build a graph. To the left of one we keep the parabola, and on the right we continue with a straight line. At the joining point there must be neither a break nor a corner, even under the microscope. What is the equation of this line? Pause the video and compute. | 1. At "Now you build" [Հիմա դուք կառուցեք] a plot with axes in the place of the lens.<br>2. At "we keep the parabola" [թողնենք պարաբոլը] the BLUE parabola up to the dot at (1, 1); the right side is empty.<br>3. At "with a straight line" [ուղիղ գծով] the two lines of g on the card, for x ≤ 1 and for x > 1; at the right only a question mark, no line.<br>4. At "neither a break" [ո՛չ խզում] '1. no break', at "nor a corner" [ո՛չ անկյուն] '2. no corner'.<br>5. At "the equation of this line" [այդ ուղղի հավասարումը] the two unknown numbers.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. **Neither the slope of the parabola at 1 nor an equation for k and b is on the card.** | `g(x) = x^2`; `g(x) = kx + b`; `(1, 1)`; `k = ?`; `b = ?` |
| `glue_answer` | Two x minus one. First, there must be no break: the line passes through the joining point, where the value is one. Then, there must be no corner: from the left the slope is two, so from the right it has to be two as well. The line y equal to x leaves a corner, and with two x the graph breaks. | 1. At "Two x minus one" [Երկու իքս հանած մեկ] the equation; the ORANGE line grows from the dot to the right.<br>2. At "there must be no break" [խզում չպետք է] a check at 1; the line through the point with any slope: it turns about the dot.<br>3. At "there must be no corner" [անկյուն չպետք է] a check at 2; the slopes from the left and from the right, k is 2; the line stops at the right slope.<br>4. At "The line y equal to x" [Իգրեկ հավասար իքսն] this line instead, dashed; a small lens at the joining point shows the corner; INK cross.<br>5. At "with two x" [երկու իքսի դեպքում] this line instead; the break between 1 and 2; INK cross. At the end the ORANGE line is back with its name: 'the tangent'. | `y = 2x - 1`; `y = 1 + k(x - 1)`; `k = 2`; `y = x`; `y = 2x` |
| `task_ask` | The last problem. Compute the cube of one point zero two with the tangent drawn at the point x equal to one. The brackets are already opened on the screen. What do you get, and will it be smaller than the exact value, or larger? Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the heading; the plot goes.<br>2. At "the cube of" [Մեկ ամբողջ երկու] the power with a question mark, the increment h.<br>3. At "the tangent drawn at" [իքս հավասար մեկ կետում] the function, and the line through (1, 1) from the last beat with its unknown slope.<br>4. At "The brackets" [Փակագծերն] the expansion in powers of h; all in INK, no part marked.<br>5. At "smaller than the exact value" [փո՞քր կլինի] the two choices 'smaller' and 'larger'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. No graph of the cube. | `1,02^3 ≈ ?`; `h = 0,02`; `f(x) = x^3`; `y = 1 + k(x - 1)`; `(1 + h)^3 = 1 + 3h + 3h^2 + h^3` |
| `task_answer` | One point zero six, and that is smaller than the exact value. We divide the increment by h: when h goes to zero, the three is left. So the tangent is one plus three h. The remainder is three h squared plus h cubed, and it is positive. We were wrong by exactly that much. | 1. At "One point zero six" [Մեկ ամբողջ վեց] the number, a check at 'smaller'.<br>2. At "We divide the increment" [Աճը բաժանենք] the quotient of the increments and its limit, 3.<br>3. At "So the tangent is" [Ուրեմն շոշափողը] 1 + 3h turns ORANGE in the expansion, the calculation.<br>4. At "The remainder is" [Մնացորդը երեք հաշ] 3h² + h³ turns RED; at "it is positive" [այն դրական է] greater than 0.<br>5. At "We were wrong" [Հենց այդքան էլ] the exact value minus the answer. **Hold 2 s** on this line. | `(f(1 + h) - f(1))/h = 3 + 3h + h^2 → 3`; `1 + 3·0,02 = 1,06`; `3h^2 + h^3 > 0`; `1,061208 - 1,06 = 0,001208` |
| `takeaway` | Let us sum up. The derivative is the limit of the ratio of the increments when the increment of x goes to zero. If the derivative is finite, under the microscope the graph merges with the tangent: the remainder goes to zero even compared with the step. That is why near the point we can compute with the tangent. Continuity alone is not enough. | The takeaway card (below); each line appears when it is named.<br>1. At "The derivative is" [Ածանցյալն աճերի] line 1.<br>2. At "If the derivative is finite" [Վերջավոր ածանցյալի դեպքում] line 2, at "the remainder goes" [մնացորդը ձգտում է] its RED part.<br>3. At "we can compute" [կարելի է հաշվել] line 3.<br>4. At "Continuity alone" [Միայն անընդհատությունը] line 4 with the small corner. | `f'(x_0) = lim_{h→0} (f(x_0 + h) - f(x_0))/h`; `f(x_0 + h) = f(x_0) + A·h + α(h)·h`; `α(h) → 0`; `A = f'(x_0)`; `f(x_0 + h) ≈ f(x_0) + f'(x_0)·h` |
| `closing` | A question to think about at home, write the answer in the comments. Let us multiply x squared by the sine of one over x, and at the point zero take zero. Near zero this function swings infinitely many times. Does its derivative exist at the point zero, and what will the microscope show? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there, readable, to the last frame**.<br>2. At "Let us multiply" [Իքս քառակուսին] the two lines of the function, for x ≠ 0 and at 0. **Formula only, no graph.**<br>3. At "Near zero" [Զրոյի մոտ] an empty small lens over 0 with a question mark.<br>4. At "Does its derivative" [Գոյություն ունի՞] the first question, at "what will the microscope" [ի՞նչ ցույց կտա] the second; 'write the answer in the comments' and the credit line. **Hold 2 s**, nothing moves. | `f(x) = x^2 sin(1/x)`; `f(0) = 0` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_zoom -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `predict_ask` | 92 | 7 | compares heights with the step and predicts which of three graphs approaches a straight line that is not vertical at 0 | none: "a modulus makes a corner"; here both pieces arrive with slope 0. 3: "no modulus, no corner, so it is smooth"; it does become straight, but vertical. 1: "each half is a straight line already"; the two halves are not one line | `definition`: the limit is 0 for the second graph and does not exist for the first |
| 2 | `read_ask` | 97 | 7 | counts cells and divides: about 1 up over 4 across | 4: across divided by up. 0,0025: the slope multiplied by the size of the cell once more, "because it is so small". 0,01: only the rise. 1: one cell up, not divided | `root`, the next beat: with this number the root of 4,04 |
| 3 | `line_ask` | 93 | 8 | subtracts two rises, in steps, and so finds the slip: the friend did not compare with the step | 0, or "too small to see": the difference itself is 0,0099; it is the friend's own slip, because the step is just as small. 1: h dropped, right in the limit, not exact | `line_answer`; the exact word for it, differentiable, in `formula` |
| 4 | `glue_ask` | 95 | 8 | builds a line from two conditions, value and slope | y = x: only the value, it leaves a corner (slopes 2 and 1). y = 2x: only the slope, it leaves a break (values 1 and 2) | y = 1 + k(x - 1) on the card of stop 5 |
| 5 | `task_ask` | 41 | 8 | finds the new k in an increment, computes the value, decides by the sign of the rest | larger: "with the root it came out too large". 1,0612: also takes 3h², which is not on the tangent. 1,02: the slope taken as 1. 1,04: the slope of the last beat | the final task |

Stops 4 and 5 are close together on purpose: the last third belongs to the student. `closing` asks a sixth question, without an answer.

## Takeaway card

f is defined around x₀.

1. f'(x₀) is the limit of (f(x₀ + h) - f(x₀))/h as h → 0;
2. finite derivative ⇔ f(x₀ + h) = f(x₀) + A·h + α(h)·h with α(h) → 0 as h → 0, and then A = f'(x₀): graph and tangent merge under the microscope
   (α(h)·h in RED);
3. for h near 0: f(x₀ + h) ≈ f(x₀) + f'(x₀)·h;
4. differentiable at x₀ ⇒ continuous at x₀, not the other way round: |x| at 0.

It stays, small but readable (effective text size at least 20), beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

1,02³ with the tangent of x³ at 1. No rule for the derivative of a cube is needed: the expansion (1 + h)³ = 1 + 3h + 3h² + h³ is on the card with the line
y = 1 + k(x - 1) of the last stop, again through (1, 1). The student has to find the new k: the increment divided by h is 3 + 3h + h² and goes to 3. So 1 + 3·0,02 = 1,06.
The rest, 3h² + h³, is positive for h = 0,02, so 1,06 is too small; exactly 1,061208, the error is 0,001208.

## Closing question (not answered in the video)

x²·sin(1/x), 0 at 0. The answer is in `BRIEF.md` for us; nothing in the video says or shows it. In the build: the formula only, no graph, no bounding
curves; the small lens stays empty.

## Rigour, for the build

- **What "merges" means.** Enlarged 1/s times, the graph over the window is t ↦ (f(x₀ + st) - f(x₀))/s for |t| ≤ 3, and its vertical difference from the line
  A·t is |t·α(st)|, at most 3 times the largest |α| on [-3s, 3s]. So all of the picture, not only the point one step to the right,
  approaches the line A·t exactly when α → 0, that is when f'(x₀) = A is finite. `definition` only says that the secant approaches the tangent; the claim
  about the whole picture comes in `window`, after `formula`. In `zoom` the voice says "seem to have merged" and "the eye can no longer tell".
- **A comes first.** Differentiable means: with some number A the remainder is small compared with h. Dividing by h shows that A is the derivative; conversely,
  with a finite derivative α(h) := Δf/h - f'(x₀) goes to 0.
- **What the eye can see** (`check_numbers.py`): inside the lens the largest vertical gap between parabola and tangent, both halves, is 33 pixels at zoom 10, 3,3 at
  100 and 0,3 at 1000 (1080p). That is why the zoom goes to 1000 and why the tangent is drawn only there.
- **s > 0 is the step, h = ±s the increment.** The table of `quotient` has a row for each side.
- **`read_ask`** asks for an approximate value: four cells to the right the graph is 0,0025 cell below the corner of the grid. The limit makes the 1/4 exact.
- **Infinite derivatives.** In the course a derivative may be +∞ (4.1.1), and then the tangent is vertical (4.1.6). So nobody says that the cube root has no
  derivative at 0. The number 100 is the slope of the secant at zoom 1000, the +∞ stands beside the limiting line.
- **|x|:** |st|/s = |t| for every s > 0, therefore its lens shows exactly the same picture at every zoom.
- **`hook`:** a sphere with radius 6371 km; 50 m from the touching point it is 0,196 mm below the tangent line. The picture is not to scale and says so.
- **`root`:** (2,01 - √4,04)(2,01 + √4,04) = 4,0401 - 4,04 = 0,0001 gives sign and size of the error at once.
- **`line_ask`:** at zoom 1 the friend's line is the secant through (1, 1) and (2, 4). One step to the right its difference from the parabola is 0
  there; that is why the lens goes before the question is asked.
- **`glue_answer`:** g is continuous at 1 only if k + b = 1; then the slope from the right is k, from the left 2. So k = 2, b = -1 is the only
  answer.
- **"Small compared with the step" is a limit, not a size.** The voice always says "goes to zero compared with".

## Notes for the build

- One helper for the lens: function in steps, zoom, grid, bar, readout. The zoom runs with constant speed in the exponent.
- `zoom`: the three factors of ten take 4,1 s, 3 s and 3,9 s by the voice; one constant speed is calmer than three speeds, the words
  may come half a second beside the numbers.
- The ORANGE line under the BLUE curve must be wide enough to be seen as an edge at 720p.
- `predict_answer`: only one lens moves at a time.
- `gap` and `line_answer` use the same place for the RED piece and the same column for its share, so that 1; 0,1; 0,01 and 0; 0,9; 0,99 can be compared.

## What the scene settles differently (`animations/scenes/ma_zoom_narrated.py`)

- `zoom`: beside the readout above the lens the zoom runs as one large number under the overview, because it is what the beat is about.
- `predict_answer`: the slopes of the two arms of |x| also stand in words under the lens, for a viewer without sound.
- `glue_answer`: a wrong line is not only crossed out, the list of the two conditions shows which one it breaks: y = x the corner, y = 2x the break.
- `window`: at the end of the zoom the tangent becomes wider, so that it is seen as an edge under the graph, as in `zoom`.
- `line_ask`: the friend's claim stands in quotation marks.
- `gap`: the label 'vertical difference' stands left of the RED piece; on the right it would cross the edge of the lens.
- `takeaway`: line 2 is "finite derivative ⟺ the formula with A", under it A = f'(x₀) and that the graph merges with the tangent.
  The formula comes whole, its RED part pulses at its words: "finite derivative ⟺ f(x₀ + h) = f(x₀) + A·h" alone would be false.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Ի՞նչ է ցույց տալիս մանրադիտակը |
| `hook` | մասշտաբը պահպանված չէ / Ե՞րբ է կորն ուղիղ դառնում / Ի՞նչ է ասում այդ ուղիղը |
| `lens` | քայլ |
| `predict_ask` | Խոշորացնելիս ո՞րն է մոտենում ուղղի, որն ուղղաձիգ չէ / ոչ մեկը / Հուշում՝ զրոյից մեկ քայլ հեռու բարձրությունը համեմատեք քայլի հետ / Դադար տվեք և ընտրեք |
| `predict_answer` | թեքությունը՝ -1 և 1 |
| `quotient` | h-ը դասընթացի Δx-ն է / մեկ քայլ աջ / մեկ քայլ ձախ |
| `definition` | հատող / շոշափող / f-ը որոշված է x₀ կետի շրջակայքում, h ≠ 0 / գոյություն չունի |
| `read_ask` | Մոտավորապես որքա՞ն է / Դադար տվեք և հաշվեք |
| `gap` | ուղղաձիգ տարբերություն / քայլը / տարբերությունը |
| `line_ask` | Գտեք սխալը / «Տարբերությունը ձգտում է զրոյի, ուրեմն կմիաձուլվեն» / թեքությունը՝ 3 / Մեկ քայլ աջ՝ քայլերով / պարաբոլը / ուղիղը / տարբերությունը / քայլ / Դադար տվեք և հաշվեք |
| `formula` | f-ը դիֆերենցելի է x₀ կետում, եթե / մնացորդ / դիֆերենցիալ / Եթե ածանցյալը վերջավոր է |
| `window` | դիֆերենցելի / անընդհատ |
| `glue_ask` | 1. առանց խզման / 2. առանց անկյան / Դադար տվեք և հաշվեք |
| `glue_answer` | ձախից / աջից / շոշափող |
| `task_ask` | Վերջին խնդիրը / ճշգրիտ արժեքից փոքր / ճշգրիտ արժեքից մեծ / Դադար տվեք և լուծեք |
| takeaway card | f-ը որոշված է x₀ կետի շրջակայքում / Ածանցյալը՝ / Վերջավոր ածանցյալ ⟺ / գրաֆիկը միաձուլվում է շոշափողին / Երբ h-ը մոտ է զրոյի՝ / Դիֆերենցելի ⇒ անընդհատ, հակառակը ճիշտ չէ |
| closing card | Մի հարց տանը մտածելու համար / Գոյություն ունի՞ ածանցյալը զրո կետում / Ի՞նչ ցույց կտա մանրադիտակը / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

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
| 8 | մեկ քայլ աջ | s-ի չափով աջ | "step" is both the bar on the screen and the number s |

## Length

21 beats, 5677 characters, 8:53 with 46 s of pauses and holds and 7.3 s after the beats. That is 38 s in the five stops, 8 s of holds (`zoom` 2, `predict_answer` 1, `line_answer` 1, `task_answer` 2, `closing`
2) and 0,35 s after every beat, all on top of the voice at 710 characters a minute.

Nine minutes are passed only if the voice is slower than about 700 characters a minute. If the voiced cut runs over, the next things to go: the last sentence of
`task_answer` (the screen says it), then in `takeaway` "the remainder goes to zero even compared with the step" (it stands on the card).

**Cut from version 1:** "the size of the error" as a question at the end of `root`, 2,01 at zoom 100 in `quotient` and 4 as a spoken wrong answer in `read_answer` (all on the
screen), "the answer is exactly the tangent" in `glue_answer`, the comparison with the root and its two pictures in `task_answer`, the graph in `closing`, the
corner in `takeaway`, "the point stays in the middle" in `lens`.

## Changes against the brief

1. **The cube root instead of √x in stop 1.** √x is defined on one side of 0 only, so its picture is half a line and one would have to speak of a
   one-sided derivative. The cube root approaches a whole vertical line, so "straight, but vertical" is seen at once. √x comes in stop 2, at 4.
2. **Stop 2 reads the slope off a grid of cells, for √x at 4,** not from four numbers for x² at 3. The window of the brief is 0,02 wide and 0,12 high: with the same
   zoom in both directions it is a strip six times as high as wide, and four decimals to subtract are a calculation, not reading a picture.
   1/4 is then used by the next beat for the root of 4,04, with the student's own number.
3. **Another slip in stop 3.** "Every graph without a gap becomes straight" is answered by |x| in stop 1. The new slip, "the difference of my line goes to 0 too",
   needs the sentence the video is about: compare with the step. The brief's point about continuity is kept in `window`.
4. **A new stop 4: continue the parabola by a straight line.** Each wrong answer forgets one of the two conditions, continuity or slope, and the answer is
   the tangent, which the last task needs. Five stops instead of four.
5. **The root comes before the remainder,** with its own exact error.
6. **The hook has a number:** 0,2 mm on half a pitch.
7. **The brief's "small compared with h" became a statement about the lens:** the gap in steps is α, and this is what the eye sees.

**Left out for length:** vertical tangents in general, one-sided derivatives, the invariance of the differential, a second reading task with a
negative slope (good for the site page).
