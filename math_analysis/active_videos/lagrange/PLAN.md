# The moment of the average speed: Rolle and Lagrange (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_lagrange.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was
done with each finding. What was changed against the brief is listed at the end.

`check_numbers.py` proves the formulas of the last column, looks up the numbers spoken in words, checks that beats and anchors
stand in both texts in the same order, that the stops are close enough to each other and that the moves have enough words over them.

**Working title:** «Միջին արագության պահը» (The moment of the average speed).

**After the video the student can:**

1. state Lagrange's theorem with its two conditions and "at least one inner point", and break it by dropping either condition;
2. compute c for a given function, and say why it is not the midpoint in general;
3. explain the proof: subtract the line of the chord, then the ends are at the same height and Rolle's theorem applies;
4. turn a bound on the derivative into a bound on the change of the function.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, theorems 4.1-4.3 (PDF pages 109-111). The examples are ours.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the function and its graph, also after it has been lowered |
| ORANGE | the chord, the line that slides, the parallel tangent, the slope k: everything that has the slope of the chord. In `task_answer` the ceiling lines 1 + 2x and 70t (the steepest chord allowed) |
| INK | the touching point c (small dot with a glow), words, formulas, the thin secants in `rolle_ask` |
| RED | only what fails: the corner, the jump, the missing 30 km, the cross on a wrong answer |
| MUTED | axes, ticks, guides, ghosts of a former position |

**The glowing dot is only ever a point c** (x₀ in Rolle's argument). The two points where the sliding line meets the graph are small
hollow INK rings.

## Fixed places on the screen

The plot stands on the left (about 60 % of the width), one plot at a time. The right column holds at most one block: a formula, a
card, or in a stop the question. The pause sign with its ring always stands in the caption line at the bottom of the right column. The two
conditions of the theorem come back in `break_ask` at the place where they stood in `theorem`.

## The curves (exact)

| where | function | why this one |
|-------|----------|--------------|
| road | s(t) = 152t - 36t² + 4t³ on [0, 3] | s(0) = 0, s(3) = 240, the speed falls from 152 to 44 and is never negative; above the chord, so it slides **up**; one c, at 3 - √3 ≈ 1,27, not at the middle, so `middle_answer` is not spoiled; largest height above the chord 24√3 ≈ 41,6 km |
| hill, pit | 2 + x(3 - x)(6 - x)/6 and 2 - x(3 - x)(6 - x)/6 on [0, 3] | the same two ends, one inner extremum at 3 - √3, slopes at the ends 3 and -1,5 (pit: the opposite), so clearly not 0. Shown with the letters a, b, x₀ only; the constant function is the same formula without its second term |
| rounded corner | √(0,96x² + 0,04) on [-1, 1] | passes through the same two ends (height 1) as the modulus, lowest at 0 with height 0,2 |
| final task | 1 + 2x - x²/3 | an admissible graph: starts at 1, derivative at most 2, ends at 4; the ceiling is 1 + 2x |

The axes of the road run from 0 to 3 h and to 290 km (the line ends at 240 + 41,6 ≈ 281,6 km when it touches), with ticks 1, 2, 3 and
80, 160, 240. The axes of x³ reach from -12 to 28, because the lowered graph goes down to -6√3 ≈ -10,39.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, the texts are listed below).

<!-- beats:ma_lagrange -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | There are two cameras on a road, two hundred and forty kilometres apart. A car covered this road in three hours. At most seventy kilometres an hour is allowed. But nobody measured the speed in between. Can we prove that there was a violation? | 1. At "two cameras" [երկու տեսախցիկ] a straight road from left to right with a camera at each end, small and plain.<br>2. At "two hundred and forty" [երկու հարյուր քառասուն] the length arrow under the road.<br>3. At "A car covered" [Մեքենան այս ճանապարհն] a BLUE dot runs along the road while a clock over it counts from 0 to 3 h.<br>4. At "At most seventy" [Թույլատրված է] a round sign with 70.<br>5. At "nobody measured" [ոչ ոք չի չափել] the road between the cameras is covered by a dark strip with '?'.<br>6. At "Can we prove" [Կարո՞ղ ենք ապացուցել] the question at the bottom. | 240 km, 3 h, 70 km/h |
| `chord` | Let us draw the distance covered against time. We do not know the real graph; perhaps it is like this. The segment that joins the ends is called a chord. The slope of the chord is two hundred and forty divided by three: eighty. This is the average speed. And the instantaneous speed is the derivative: the slope of the tangent. Assume that it is always defined. Is there a tangent parallel to the chord? | 1. At "Let us draw" [Պատկերենք անցած] the axes; only the two end points are marked (small, without glow).<br>2. At "perhaps it is like this" [գուցե այսպիսին է] two MUTED ghost graphs flash between the ends, then the BLUE one is drawn and stays.<br>3. At "called a chord" [կոչվում է լար] the ORANGE chord.<br>4. At "two hundred and forty divided" [երկու հարյուր քառասուն բաժանած] the slope triangle with 3 and 240, then the quotient.<br>5. At "the average speed" [միջին արագությունն է] the words under the quotient.<br>6. At "the slope of the tangent" [շոշափողի թեքությունը] a short thin tangent runs once along the graph from left to right.<br>7. At "it is always defined" [միշտ որոշված է] the assumption about s: continuous on [0, 3], differentiable on (0, 3).<br>8. At "parallel to the chord" [լարին զուգահեռ շոշափող] the chord pulses; a question mark over the graph. | `240 / 3 = 80`, s'(t) |
| `slide` | Let us look for it with the help of the chord. We extend the chord at both ends and slowly slide it up, parallel to itself. The slope is eighty all the time. The line meets the graph at two points. The higher it goes, the closer these points come to each other. Closer. Even closer. And now, of two points one is left. | **High point 1: one move, about 14 s.** The words at the right go and the plot glides to the middle of the screen; it glides back at the beginning of `touch`.<br>1. At "We extend the chord" [Երկարացնենք լարը] the chord grows a little beyond both ends; a MUTED ghost of the chord stays in its place.<br>2. At "slide it up" [սահեցնենք վեր] the line starts to move. Nothing else moves until the end of the beat.<br>3. At "The slope is eighty" [միշտ ութսուն է] the tag with the slope rides along on the line.<br>4. At "at two points" [հատում է երկու կետում] two hollow rings on the graph; they follow the line.<br>5. At "Even closer" [Էլ ավելի մոտ] the rings nearly touch, the graph between them is lit.<br>6. At "one is left" [մնաց մեկը] the rings become one glowing dot. The voice is silent, held 2 s. | `k = 80` |
| `touch` | This is the last position. If the line crossed the graph here, a part of it would still be above the line, and we would slide further. But nothing is left above. So the line touches the graph, and at that moment the speed was exactly eighty. | 1. At "If the line crossed" [Եթե այստեղ ուղիղը հատեր] a small inset at the right: a line that crosses a graph, the part above it lit, an arrow "up".<br>2. At "nothing is left above" [ոչինչ չմնաց] the half-plane above the real line lights up faintly and is empty; the inset gets its cross.<br>3. At "the line touches" [ուղիղը շոշափում է] the line shortens to a tangent segment; chord and tangent get the same parallel marks.<br>4. At "exactly eighty" [ճիշտ ութսուն] a speedometer dial with its needle at 80, a dashed guide down to c on the time axis, the formula. | `s'(c) = 80` |
| `count_ask` | And how many such points can there be? Let us take the sine, from zero to three pi. The chord is horizontal. At how many points is the tangent parallel to the chord: one, two or three? Pause the video and think. | 1. At "how many such points" [քանի՞ այդպիսի կետ] the road goes; empty axes with the ticks 0, π, 2π, 3π.<br>2. At "Let us take the sine" [Վերցնենք սինուսը] the graph is drawn.<br>3. At "The chord is horizontal" [Լարը հորիզոնական է] the ORANGE chord on the axis. **Nothing slides, no point is marked.**<br>4. At "At how many points" [Քանի՞ կետում] the question card with its three options.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s (ring). | `f(x) = sin x`, `k = 0` |
| `count_answer` | At three points. Let us slide the chord up: it touches two tops at once. Whoever stopped here got two. But the chord can also be slid down, and there, too, it touches the graph, at one point. So one is guaranteed, but there can be more. | 1. At "At three points" [Երեք կետում] the check on option 3.<br>2. At "slide the chord up" [Սահեցնենք լարը վեր] the line goes up from 0 to 1; at "two tops at once" [երկու գագաթը] two glowing dots.<br>3. At "got two" [ստացավ երկու] the cross on option 2.<br>4. At "slid down" [սահեցնել նաև ներքև] the line goes back through the chord and down to -1; it lands at "at one point" [մեկ կետում] with the third dot.<br>5. At "one is guaranteed" [մեկը երաշխավորված է] why exactly three: `cos c = 0` and the three places in (0, 3π); 'at least 1' in general. | `cos c = 0`; π/2, 3π/2, 5π/2 |
| `theorem` | This is Lagrange's theorem. If a function is continuous on the segment a, b and has a finite derivative at every inner point, then there exists at least one inner point c where the derivative equals the slope of the chord. On our road this was the moment of the average speed. | The card is built piece by piece; the picture on the left is the road with the letters a, b.<br>1. At "is continuous" [անընդհատ է] condition 1, the graph lights up with both ends.<br>2. At "a finite derivative" [ունի վերջավոր ածանցյալ] condition 2, the short tangent runs over the inside, the ends stay dark.<br>3. At "at least one" [առնվազն մեկ] 'there exists at least one c' and the dot c.<br>4. At "the derivative equals" [ածանցյալը հավասար է] the formula: under its left side 'slope of the tangent', under its right side 'slope of the chord'.<br>5. At "On our road" [Մեր ճանապարհի] **on the plot**, not on the card: a = 0, b = 3, 'average speed: 80 km/h'. | `a < c < b`, `f'(c) = (f(b) - f(a)) / (b - a)` |
| `middle_ask` | Now it is your turn. Take the function x squared on the segment from one to five. First find the slope of the chord, then the point c. Pause the video and compute these two numbers. | 1. At "x squared" [իքս քառակուսի] axes 0 to 5 and 0 to 25, the parabola on [1, 5], the ends with 1 and 25.<br>2. At "the slope of the chord" [լարի թեքությունը] the chord and 'k = ?', at "the point c" [ցե կետը] 'c = ?', without a mark on the axis; under them the derivative.<br>3. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | `f(x) = x^2`, `f'(x) = 2x`, [1; 5] |
| `middle_answer` | The slope is six. The value grew by twenty-four, and the length of the segment is four. Whoever got twenty-four forgot to divide by four. The point c is three: the derivative is two x, and two c must equal six. And look: three is exactly in the middle of the segment. | 1. At "The slope is six" [Թեքությունը վեց է] only k is filled.<br>2. At "by twenty-four" [քսանչորսով] the rise 24 in the slope triangle, at "is four" [չորս է] the run 4, then the quotient.<br>3. At "forgot to divide" [մոռացավ բաժանել] 24 alone with a cross.<br>4. At "The point c is three" [Ցե կետը երեքն է] c is filled; at "two c must equal" [երկու ցեն պետք է] the equation, and the line slides **down** from the chord and touches at (3, 9).<br>5. At "exactly in the middle" [ճիշտ մեջտեղում է] two equal arrows of length 2 from 3 to 1 and to 5. | `(25 - 1) / (5 - 1) = 6`, `2c = 6`, `c = 3` |
| `cube` | Is that an accident? For a parabola, no: the point c is always the midpoint. But take x cubed, on the segment from zero to three. The slope of the chord is nine, the derivative is three x squared. They are equal at root three, and that is to the right of the midpoint. | 1. At "For a parabola, no" [Պարաբոլի համար՝ ոչ] the calculation for **every** parabola px² + qx + r in two lines.<br>2. At "take x cubed" [վերցնենք իքս խորանարդը] the new plot: x³ on [0, 3], axis from -12 to 28 (the place below is needed in `tilt`).<br>3. At "is nine" [ինն է] the chord with its slope, the derivative.<br>4. At "at root three" [արմատ երեքում] the line slides down and touches; the glowing dot, c on the axis, the calculation.<br>5. At "to the right of the midpoint" [միջնակետից աջ] a MUTED tick at 1,5 and a short arrow from it to c. | `p(a + b) + q = 2pc + q`, `c = (a + b) / 2`; `(27 - 0) / (3 - 0) = 9`, `3c^2 = 9`, `c = √3 ≈ 1,73`; 1,5 |
| `rolle_ask` | Why does c always exist? Let us start with the easy case: the ends are at the same height. Rolle's theorem says: inside there exists a point where the derivative is zero. Take the highest point; by Weierstrass's theorem it exists. If it is inside, the slopes of the secants from the left are not negative, from the right not positive, so the derivative is zero. But is the highest point always inside? Pause the video and draw an example. | 1. At "at the same height" [նույն բարձրության վրա են] the hill, chord horizontal, the two conditions and f(a) = f(b).<br>2. At "the derivative is zero" [ածանցյալը զրո է] 'Rolle: f'(c) = 0'.<br>3. At "the highest point" [ամենաբարձր կետը] the dot at the top, its **place** x₀ on the axis, its **value** M at the left; 'Weierstrass'.<br>4. At "from the left" [ձախից հատողների] secants from the left to the top turn as the point comes closer: f'(x₀) ≥ 0; at "from the right" [աջից] the same on the right: f'(x₀) ≤ 0.<br>5. At "so the derivative is zero" [ուրեմն ածանցյալը զրո է] f'(x₀) = 0.<br>6. At "always inside" [միշտ ներսո՞ւմ է] the hill fades; the two ends at equal height, the conditions and the question 'is the highest point always inside?' stay.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | `f(a) = f(b)`; `f'(x₀) >= 0`, `f'(x₀) <= 0`, `f'(x₀) = 0` |
| `rolle_answer` | Not always. For example, the highest points of a pit are the ends, and there the derivative may be other than zero. But then the lowest point is inside, and the argument is the same. And if both are at the ends, the greatest and the least value are equal: the function is constant, the derivative is zero everywhere. | 1. At "Not always" [Ոչ միշտ] 'no' beside the question; the pit is drawn between the two ends.<br>2. At "are the ends" [ծայրերն են] M at the height of both ends; short one-sided tangents there, clearly slanted.<br>3. At "the lowest point" [ամենացածր կետը] the glowing dot at the bottom, its place x₀, its value m, its horizontal tangent; the two bounds exchanged.<br>4. At "if both are at the ends" [եթե երկուսն էլ ծայրերում են] the graph is pressed flat onto the chord: m ≤ f(x) ≤ M with m = M.<br>5. At "is constant" [հաստատուն է] the horizontal segment lights up. | `f'(x₀) <= 0`, `f'(x₀) >= 0`, `f'(x₀) = 0`; `m = M` |
| `tilt_ask` | Now the general case, with the example of x cubed. Here the chord is slanted. At every point of the graph let us subtract the height of the chord. What values will the new function have at the two ends, and which theorem can we use now? Pause the video and think. | 1. At "x cubed" [իքս խորանարդի] graph and chord of `cube` return, without c and without a tangent.<br>2. At "let us subtract" [հանենք լարի բարձրությունը] the new function under the old one; at x = 2 an arrow of length 18 from the chord down to the axis, and the same arrow from the graph downwards. **Only there, not at the ends.**<br>3. At "What values" [Ի՞նչ արժեքներ] the two blanks at 0 and at 3, at "which theorem" [ո՞ր թեորեմը] the question.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s. | `f(x) = x^3`, `φ(x) = x^3 - 9x`, 18 |
| `tilt` | Zero and zero: at the end we subtract twenty-seven from twenty-seven. So we can use Rolle's theorem. Let us see it in the picture. The chord goes down, and the graph goes down with it. The points move only down, not right, not left. The tangent tilts too, but stays parallel to the chord. And now the chord has lain down on the axis, and the tangent is horizontal too. This is exactly the point of Rolle's theorem. | **High point 2: one move, about 12 s.**<br>1. At "Zero and zero" [Զրո և զրո] the blanks are filled one by one; the second one with its subtraction.<br>2. At "Rolle's theorem" [Ռոլի թեորեմը] the name in the place of the question.<br>3. At "in the picture" [Տեսնենք դա նկարում] c and the parallel tangent come back.<br>4. At "The chord goes down" [Լարն իջնում է] the shear starts: graph, chord, tangent and dot together.<br>5. At "only down" [միայն ներքև] small dots of the graph run down on thin vertical guides.<br>6. At "stays parallel" [մնում է լարին զուգահեռ] the one slope number of chord and tangent, running from 9 to 0.<br>7. At "has lain down" [պառկեց առանցքի վրա] **the move ends**; the dot is at the bottom, straight below its old place.<br>8. At "exactly the point" [հենց Ռոլի թեորեմի] a ring spreads from the dot. Held 2 s. | `φ(0) = 0`, `φ(3) = 27 - 27 = 0` |
| `tilt_why` | In the general case, too, we subtract the line of the chord from the function. The new function is also continuous, it has a derivative inside, and at the ends it is zero. By Rolle's theorem there exists an inner point c where its derivative is zero. That is, at this point the original derivative equals the slope of the chord. Lagrange's theorem is Rolle's theorem on a slanted picture. | The lowered graph stays on the left, now with the letters a, b and the names f (faint, in its old place) and φ. The lines appear on the right, one under the other.<br>1. At "we subtract the line" [հանում ենք լարի ուղիղը] the auxiliary function, under it what k is.<br>2. At "is also continuous" [Նոր ֆունկցիան էլ է անընդհատ] 'φ, too, is continuous on [a, b] and has a derivative in (a, b)'.<br>3. At "at the ends it is zero" [ծայրերում զրո է] both values, the second one worked out.<br>4. At "By Rolle's theorem" [Ռոլի թեորեմով] the dot, the third line with c in (a, b).<br>5. At "the original derivative equals" [սկզբնական ածանցյալը հավասար է] the last line, framed.<br>6. At "on a slanted picture" [թեք նկարի վրա] the frame pulses. No reverse move. | `φ(x) = f(x) - f(a) - k(x - a)`, `k = (f(b) - f(a)) / (b - a)`, `φ(a) = 0`, `φ(b) = f(b) - f(a) - k(b - a) = 0`, `φ'(c) = f'(c) - k = 0`, `f'(c) = k` |
| `break_ask` | Now try to break the theorem. Here are two points at the same height. Draw a graph that passes through these points but has no horizontal tangent inside. Keep one of the conditions and say which one you gave up. Pause the video and draw. | 1. At "break the theorem" [խախտել թեորեմը] the two conditions.<br>2. At "two points" [երկու կետ] two dots at the same height with the dashed chord.<br>3. At "no horizontal tangent" [հորիզոնական շոշափող չունի] the wish in the right column.<br>4. At "Keep one" [Պահեք պայմաններից մեկը] both conditions pulse.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | none new |
| `break_answer` | There are two ways out. The first is a corner: the modulus of x. To the left of zero the derivative is minus one, to the right one, and at zero it does not exist. Round the corner off, and at once a horizontal tangent appears. The second is a jump at the end. Inside, the derivative is one everywhere, but at the last point the value falls to zero. That is why continuity is needed at the ends too. | Two small plots side by side, the first alone at the beginning.<br>1. At "The first is a corner" [Առաջինն անկյունն է] the modulus on [-1, 1] in BLUE, the chord at height 1.<br>2. At "minus one" [մինուս մեկ է] the slope on the left, at "to the right one" [աջ՝ մեկ] on the right.<br>3. At "it does not exist" [գոյություն չունի] the corner RED; under the plot condition 1 with a check, condition 2 with a cross.<br>4. At "Round the corner off" [Կլորացնենք անկյունը] the graph becomes the rounded one, the horizontal tangent and the glowing dot appear; then the corner comes back.<br>5. At "a jump at the end" [թռիչքն է ծայրում] the second plot: x on [0, 1), hollow ring at (1, 1), the dot (1, 0).<br>6. At "the derivative is one everywhere" [ածանցյալն ամենուր մեկ է] the slope along the graph.<br>7. At "falls to zero" [ընկնում է զրո] a RED dashed line from the ring to the dot; under this plot condition 1 has the cross.<br>8. At "at the ends too" [նաև ծայրերում] the closed bracket in condition 1 pulses. | `f(x) = \|x\|`, `f'(x) = -1` for x < 0, `f'(x) = 1` for x > 0; `f(x) = x` for 0 ≤ x < 1, `f(1) = 0`, `f'(x) = 1` inside |
| `use` | What does the theorem give us? If on an interval the derivative is zero everywhere, any chord is horizontal, and the function is constant. And the slope of any chord of the sine is at most one in modulus, because the derivative is the cosine. | 1. At "What does the theorem give" [Ի՞նչ է տալիս] the formula without the fraction.<br>2. At "zero everywhere" [ամենուր զրո է] its factor f'(c) becomes 0; at "any chord is horizontal" [ցանկացած լար հորիզոնական է] three pairs of points, each pair joined by a horizontal chord; at "is constant" [հաստատուն է] the segment through all of them.<br>3. At "any chord of the sine" [սինուսի ցանկացած լարի] the sine with three still chords.<br>4. At "the cosine" [կոսինուսն է] the inequality. | `f(b) - f(a) = f'(c)(b - a)`; `\|cos c\| <= 1`, `\|sin b - sin a\| <= \|b - a\|` |
| `task_ask` | The last problem. A function is continuous on the segment from zero to three, at zero its value is one, and inside its derivative is not greater than two. What is the most that the value at three can be? Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] empty axes 0 to 3 and 0 to 8.<br>2. At "is continuous" [անընդհատ է] the first condition.<br>3. At "its value is one" [արժեքը մեկ է] the point (0, 1) and the second.<br>4. At "not greater than two" [երկուսից մեծ չէ] the third. **No line of slope 2 yet.**<br>5. At "the value at three" [արժեքը երեքում] a vertical dashed line at 3 with '?'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | `f(0) = 1`, `f'(x) <= 2` for 0 < x < 3 |
| `task_answer` | Seven. The slope of the chord is the derivative at an inner point, so it is not greater than two. The value grows by six at most, but it starts from one. Whoever said six forgot the start. The line one plus two x reaches seven. The driver's problem is the same: never going faster than seventy, in three hours they would cover at most two hundred and ten kilometres. But they covered two hundred and forty. So at some moment the speed was greater than seventy. | The three conditions stay in the right column.<br>1. At "Seven" [Յոթ] the 7 at the dashed line.<br>2. At "The slope of the chord" [Լարի թեքությունը] a blue graph from (0, 1) with its chord to x = 3, the first formula.<br>3. At "by six at most" [ամենաշատը վեցով] the rise of this graph, labelled '≤ 6'; at "starts from one" [սկսում է մեկից] the second formula.<br>4. At "Whoever said six" [Ով ասաց վեց] 6 with a cross.<br>5. At "reaches seven" [հասնում է յոթի] the ORANGE ceiling 1 + 2x with the exact rise 6; the blue graph lies under it.<br>6. At "The driver's problem" [Վարորդի խնդիրը] the same picture gets the axes of the road: the ceiling is now 70t.<br>7. At "two hundred and ten" [երկու հարյուր տասը] its end at 210.<br>8. At "they covered two hundred and forty" [անցել է երկու հարյուր քառասուն] the point (3, 240) above the ceiling, the gap 30 in RED.<br>9. At "at some moment" [ինչ-որ պահի] 'proved: at some moment s'(c) > 70'. | `(f(3) - 1) / 3 = f'(c) <= 2`, `f(3) <= 1 + 6 = 7`, `f(x) = 1 + 2x`; `70 · 3 = 210`, `210 < 240`, `s'(c) > 70` |
| `takeaway` | Let us sum up. If a function is continuous on a segment and has a derivative inside, then at least at one inner point the tangent is parallel to the chord. We saw it by sliding the chord, and proved it by straightening the picture and with Rolle's theorem. And the benefit: from an upper bound of the derivative we get an upper bound of the growth. | The takeaway card (below).<br>1. At "is continuous" [անընդհատ է] the conditions.<br>2. At "at least at one" [առնվազն մեկ] the result with its small picture and formula.<br>3. At "by sliding the chord" [լարը սահեցնելով] line 2, at "by straightening" [նկարն ուղղելով] line 3, each with a small still picture.<br>4. At "the benefit" [օգուտը] line 4, framed. | `f'(c) = (f(b) - f(a)) / (b - a)`, `f(b) - f(a) <= M(b - a)` if f' ≤ M inside |
| `closing` | A question to think about at home, write the answer in the comments. A point makes one turn on a circle and appears at the same place. Its velocity is not zero at any moment. Why does this not contradict Rolle's theorem? | 1. At "A question to think about" [Մի հարց տանը] the closing card and the circle with the dot, from now to the last frame at one steady speed. **No axes, no coordinates.**<br>2. At "A point makes" [Կետը շրջանագծով] the dot passes its mark, a small tick at an oblique place, and one turn later, at "at the same place" [նույն տեղում], again; it **goes on, it never stops**.<br>3. At "Its velocity" [արագությունը] the arrow of the velocity, always of the same length.<br>4. At "not contradict" [չի հակասում] the question in full. Held 2 s, the dot still moving, unanswered. | none |

## The stops

Times are estimates: 710 characters a minute plus the pauses. Every answer is used in the next minute.

| stop | where | from the last stop | the student | likely wrong answers, and why they are wrong | pause |
|------|-------|--------------------|-------------|------------------------------------------------|-------|
| 1, predict | `count_ask` | 1:50 (from the start) | chooses one, two or three points on the sine | **two:** slid the chord only up, as in the example before; the bottom is touched from below. **one:** the road had one, and "there is a c" sounds like "the c" | 6 s |
| 2, compute | `middle_ask` | 0:56 | the slope of x² on [1, 5], then c; f' = 2x is given | **24:** the growth without dividing by the length 4. **c = 6:** the slope given as the place. **c = √13:** the middle of the values 1 and 25 instead of 2c = 6 | 8 s |
| 3, find the gap | `rolle_ask` | 1:13 | draws a graph with equal ends whose highest point is not inside | **"always inside":** everybody pictures a hill. **a graph without a highest point:** impossible, Weierstrass. **a roof with a sharp top:** its top is inside, and it has no derivative there | 8 s |
| 4, find the proof | `tilt_ask` | 0:44 | the values of x³ - 9x at 0 and 3, and the theorem that applies now | **0 and 27:** forgets to subtract at the end. **0 and 18:** takes the arrow drawn at 2. **"Lagrange":** that is what we are proving; the ends are at the same height now, so Rolle is enough | 6 s |
| 5, break a condition | `break_ask` | 1:15 | draws a graph through both points without a horizontal tangent inside, keeps one condition and names the other | **a smooth zigzag:** has a horizontal tangent at every turn (`break_answer` rounds the corner to show it). **a loop:** not the graph of a function. **"impossible":** forgets that the theorem has conditions | 8 s |
| 6, final task | `task_ask` | 1:02 | the largest possible f(3) from f(0) = 1 and f' ≤ 2 | **6:** only the growth 2 · 3. **3:** adds the 2 once, as if it were the whole growth. **"cannot be known":** no formula of f is given; the theorem does not need one | 8 s |

## Takeaway card

1. f continuous on [a, b], finite derivative in (a, b): at least one c in (a, b) where the tangent is parallel to the chord,
   f'(c) = (f(b) - f(a)) / (b - a);
2. we saw it: the chord slides until it touches (on these graphs; not a recipe: on x³ it has to slide down, and on a straight line there
   is nothing to slide);
3. we proved it: f minus the line of the chord, then Rolle's theorem;
4. if also f' ≤ M in (a, b): f(b) - f(a) ≤ M(b - a) (framed).

## Closing question (not answered in the video)

The answer is in `BRIEF.md` for us. Neither the voice nor the screen may say or show it: no axes, no highlighted top, bottom, left
or right point of the circle, no projections.

## Notes for the build

- `slide`: drive the move by the **left meeting point**, evenly from t = 0 to c, and compute the height from it,
  h = s(t) - 80t. Driven evenly by the height, the two rings would stand nearly still and rush together in the last instant.
  The right ring is the second solution of s(t) - 80t = h.
- The line slides to the last contact on one side. It finds the highest or lowest point of f minus the chord, **not every c**; the
  voice says "at least one", never "all of them".
- `tilt`: one number u from 0 to 1, the graph is x³ - 9ux, the chord 9(1 - u)x, the slope of both chord and tangent at √3 is
  9(1 - u). A shear, **not a rotation**: a rotation would move the points sideways. The lowest point of the graphs in between
  wanders from 0 to √3 (it is at √(3u)): do not mark it during the move.
- `tilt_ask`: nothing on the screen may show the value at 3 or the horizontal position of the chord.
- `chord`: "assume that it is always defined" is the differentiability of the road; it is said once, not discussed.
- The voice never says "the point c" before `theorem` and never "the only point".

## Words on screen (Armenian)

They stand together at the top of `animations/scenes/ma_lagrange_narrated.py` (the dictionary `W`).

## Length

22 beats, 5790 Armenian characters. At 710 characters a minute that is 8:09 of voice, **8:59 with the 44 s of the six stops and
the 6 s held after the two big moves and at the end**.

Cut from version 1: the other road in `touch` (its sentence was also not true for every graph), the spoken decimal of √3, the
reverse move in `tilt_why`, the moving chord on the sine in `use`, the lens and the three places in `tilt`, two of the three blue graphs in
`task_answer`.

## As built (silent draft of 2026-12-24)

Scene `animations/scenes/ma_lagrange_narrated.py` (class `MaLagrangeNarrated`), drawing layer `ma_lagrange_stage.py`. What differs from the
table above:

- `chord`: the road does not turn into the axis, the picture changes by a cross-fade; no question mark over the graph, the question stands at
  the right.
- `touch`: the needle of the speedometer falls from 152 (the speed at the start of this graph) to 80.
- `cube`: for the general parabola the numbers 1 and 5 on the axis give way to the letters a, c, b, which move with the segment.
- `break_answer`: while the corner is rounded off, the name |x| and the marks under the plot are away, because they do not hold for that graph.
- `task_answer`: the assumption stands as 'if s'(t) ≤ 70 all the time, then', so that 240 > 210 contradicts something.
- `closing`: the hold at the end is 1,7 s plus up to a quarter of a turn, so that the video stops with an oblique arrow. A level or an upright
  arrow on the last frame would be half the answer.

## Changed against the brief

1. **Six stops instead of four.** Without the two new ones there would be about 3:30 between "compute c" and "break a condition",
   the longest and hardest stretch. New: the gap in the proof of Rolle's theorem (stop 3), which carries the brief's trap "both
   at the ends"; and "what are the new values, which theorem applies now?" before the tilt (stop 4), so the student finds the
   proof and the high point shows it.
2. **The road has an exact graph.** A realistic one with the speed 60 at both cameras stays within 6 km of the chord, and the
   slide could not be seen. So the graph is bent more (from 152 down to 44 km/h), and the voice says "we do not know the
   real graph". The other slides on x² and x³ go down, on the sine both ways.
3. **The driver is answered inside the final task,** as the same argument (70 · 3 = 210 < 240), not as a separate beat. The claim is
   mathematical: at some moment the speed was above 70. No verdict about a fine.
4. **|sin b - sin a| ≤ |b - a|** is on the screen; the voice says it as "the slope of any chord of the sine is at most one",
   which is the same fact in the language of the picture.
5. **The constant function** comes in the answer to stop 3, together with the pit, as the third case.
6. The brief says that the book has no figure here. It has one, on PDF page 111: a still picture of the tangent parallel to the
   chord. The motion and the tilt are not in the book.
