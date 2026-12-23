# The moment of the average speed: Rolle and Lagrange (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_lagrange.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what was changed against the brief is listed at the end. Coordinates and sizes are decided in the build.

`check_numbers.py` proves the formulas of the last column, looks up the numbers spoken in words, checks that beats and anchors
stand in both texts in the same order, that the stops are close enough to each other and that the two big moves have enough words
over them.

**Working title:** «Միջին արագության պահը» (The moment of the average speed).

**After the video the student can:**

1. state Lagrange's theorem with its two conditions and "at least one inner point", and break it by dropping either condition;
2. compute c for a given function, and say why it is not the midpoint in general;
3. explain the proof as "lower the picture until the chord is horizontal, then use Rolle's theorem";
4. turn a bound on the derivative into a bound on the change of the function.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, theorems 4.1-4.3 (PDF pages 109-111). The examples are ours.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the function and its graph, also after it has been lowered |
| ORANGE | the chord, the line that slides, the parallel tangent, the slope k: everything that has the slope of the chord. In `task_answer` the ceiling lines 1 + 2x and 70t (the steepest chord allowed) |
| INK | the touching point c (small dot with a glow), words, formulas, the thin secants in `rolle_ask` |
| RED | only what fails: the corner, the jump, the wrong place, the cross on a wrong option |
| MUTED | axes, ticks, guides, ghosts of a former position |

**The glowing dot is only ever a point c.** The two points where the sliding line meets the graph are small hollow INK rings.

## Fixed places on the screen

The plot stands on the left (about 60 % of the width), one plot at a time. The right column holds at most one short formula
block and, in a stop, the question card. One caption line at the bottom, usually empty. The theorem card of `theorem` shrinks to
a strip with its two conditions at the top of the right column; it comes back in `break_ask`, where the conditions are needed.

## The curves (exact)

| where | function | why this one |
|-------|----------|--------------|
| road | s(t) = 140t - 30t² + (10/3)t³ on [0, 3] | s(0) = 0, s(3) = 240, the speed falls from 140 to 50 and is never negative; above the chord, so it slides **up**; one c, at 3 - √3 ≈ 1,27, not at the middle, so `middle_answer` is not spoiled; largest height above the chord 20√3 ≈ 34,6 km |
| another road | 110t - (10/3)t³ | also above the chord, c = √3 ≈ 1,73: visibly another moment |
| hill, pit | 1 + x(3 - x)(6 - x)/5 and 3,1 - x(3 - x)(6 - x)/5 on [0, 3] | equal ends, one inner extremum at 3 - √3, slopes at the ends 3,6 and -1,8 (pit: the opposite), so clearly not 0. Shown with the letters a, b, c only |
| rounded corner | √(0,96x² + 0,04) on [-1, 1] | passes through the same two ends (height 1) as the modulus, lowest at 0 with height 0,2 |
| final task | 1 + 2x - x²/9, 1 + x + sin x, 1 + 2 sin x | all start at 1 with derivative at most 2; at 3 they reach 6, about 4,14 and about 1,28 |

The axes of the road run from 0 to 3 h and 0 to 240 km with ticks 1, 2, 3 and 80, 160, 240. The axes of x³ must reach from
-12 to 28, because the lowered graph goes down to -6√3 ≈ -10,39.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, the texts are listed below).

<!-- beats:ma_lagrange -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | There are two cameras on a road, two hundred and forty kilometres apart. A car covered this road in three hours. At most seventy kilometres an hour is allowed. But nobody measured the speed in between. Can the driver be fined? | 1. At "two cameras" [երկու տեսախցիկ] a straight road from left to right with a camera at each end, small and plain.<br>2. At "two hundred and forty" [երկու հարյուր քառասուն] the length arrow under the road.<br>3. At "in three hours" [երեք ժամում] a BLUE dot runs along the road while a clock over it goes from 0 to 3 h.<br>4. At "At most seventy" [Թույլատրված է] a round sign with 70.<br>5. At "nobody measured" [ոչ ոք չի չափել] the road between the cameras is covered by a dark strip with '?'.<br>6. At "Can the driver be fined" [Կարելի՞ է տուգանել] the question at the bottom; it stays until the next beat. | 240 km, 3 h, 70 km/h |
| `chord` | Let us draw the distance covered against time. We do not know the real graph; perhaps it is like this. The segment that joins the ends is called a chord. The slope of the chord is two hundred and forty divided by three: eighty. This is the average speed. And the instantaneous speed is the derivative: the slope of the tangent. Assume that it is always defined. Is there a tangent parallel to the chord? | 1. At "Let us draw" [Պատկերենք անցած] the road turns up and becomes the vertical axis, the clock becomes the horizontal one; only the two end points are marked.<br>2. At "perhaps it is like this" [գուցե այսպիսին է] two MUTED ghost graphs flash between the ends, then the BLUE one is drawn and stays.<br>3. At "called a chord" [կոչվում է լար] the ORANGE chord.<br>4. At "two hundred and forty divided" [երկու հարյուր քառասուն բաժանած] the slope triangle with 3 and 240, then the quotient.<br>5. At "the average speed" [միջին արագությունն է] the words under the quotient.<br>6. At "the slope of the tangent" [շոշափողի թեքությունը] a short tangent (thin, INK) runs once along the graph from left to right.<br>7. At "parallel to the chord" [լարին զուգահեռ շոշափող] the chord pulses; a question mark over the graph. | `240 / 3 = 80`, s'(t) |
| `slide` | Let us look for it with the help of the chord. We extend the chord at both ends and slowly slide it up, parallel to itself. The slope is eighty all the time. The line meets the graph at two points. The higher it goes, the closer these points come to each other. Closer. Even closer. And now, of two points one is left. | **High point 1: one move, about 14 s.**<br>1. At "We extend the chord" [Երկարացնենք լարը] the chord grows into a line across the plot; a MUTED ghost of the chord stays in its place.<br>2. At "slide it up" [սահեցնենք վեր] the line starts to move. Nothing else moves until the end of the beat.<br>3. At "The slope is eighty" [միշտ ութսուն է] the tag with the slope rides along on the line.<br>4. At "at two points" [հատում է երկու կետում] two hollow rings on the graph; they follow the line.<br>5. At "Even closer" [Էլ ավելի մոտ] the rings nearly touch, the graph between them is lit.<br>6. At "one is left" [մնաց մեկը] the rings become one glowing dot. The voice is silent, held 2 s. | `k = 80` |
| `touch` | This is the last position. If the line crossed the graph here, a part of it would still be above the line, and we would slide further. But nothing is left above. So the line touches the graph, and at that moment the speed was exactly eighty. For another graph the moment would be another one, but there would be one. | 1. At "If the line crossed" [Եթե այստեղ ուղիղը հատեր] a small inset at the right: a line that crosses a graph, the part above it lit, an arrow "up".<br>2. At "nothing is left above" [ոչինչ չմնաց] the half-plane above the real line lights up faintly and is empty; the inset gets its cross.<br>3. At "the line touches" [ուղիղը շոշափում է] the line shortens to a tangent segment; chord and tangent get the same parallel marks.<br>4. At "exactly eighty" [ճիշտ ութսուն] a speedometer dial with its needle at 80, a dashed guide down to c on the time axis, the formula.<br>5. At "For another graph" [Ուրիշ գրաֆիկի դեպքում] the graph changes into the other road, dot, tangent and c go with it to their new place; then back. | `s'(c) = 80` |
| `count_ask` | And how many such points can there be? Let us take the sine, from zero to three pi. The chord is horizontal. At how many points is the tangent parallel to the chord: one, two or three? Pause the video and think. | 1. At "how many such points" [քանի՞ այդպիսի կետ] the road goes; empty axes with the ticks 0, π, 2π, 3π.<br>2. At "Let us take the sine" [Վերցնենք սինուսը] the graph is drawn.<br>3. At "The chord is horizontal" [Լարը հորիզոնական է] the ORANGE chord on the axis. **Nothing slides, no point is marked.**<br>4. At "At how many points" [Քանի՞ կետում] the question card with its three options.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s (ring). | `f(x) = sin x`, `k = 0` |
| `count_answer` | At three points. Let us slide the chord up: it touches two tops at once. Whoever stopped here got two. But the chord can also be slid down, and there is one more point there. So one is guaranteed, but there can be more. | 1. At "At three points" [Երեք կետում] the check on option 3.<br>2. At "slide the chord up" [Սահեցնենք լարը վեր] the line goes up from 0 to 1; at "two tops at once" [երկու գագաթը] two glowing dots with short tangents.<br>3. At "got two" [ստացավ երկու] the cross on option 2.<br>4. At "slid down" [սահեցնել նաև ներքև] the line goes back through the chord and down to -1; at "one more point" [այնտեղ էլ կա մեկ կետ] the third dot.<br>5. At "one is guaranteed" [մեկը երաշխավորված է] 'at least 1' in place of the options. | `cos c = 0`; π/2, 3π/2, 5π/2 |
| `theorem` | This is Lagrange's theorem. If a function is continuous on the segment a, b and has a finite derivative at every inner point, then there exists at least one inner point c where the derivative equals the slope of the chord. On the left is the instantaneous speed, on the right the average one. | The card is built piece by piece; the picture on the left is the road again with a, b instead of 0, 3.<br>1. At "is continuous" [անընդհատ է] condition 1, the graph lights up with both ends.<br>2. At "a finite derivative" [ունի վերջավոր ածանցյալ] condition 2, the short tangent runs over the inside, the ends stay dark.<br>3. At "at least one" [առնվազն մեկ] 'there exists at least one c' and the dot c.<br>4. At "the derivative equals" [ածանցյալը հավասար է] the formula: left side with the tangent, right side with the chord.<br>5. At "On the left" [Ձախում] 'instantaneous' under the left side, at "on the right" [աջում] 'average' under the right one. | `a < c < b`, `f'(c) = (f(b) - f(a)) / (b - a)` |
| `middle_ask` | Now it is your turn. Take the function x squared on the segment from one to five. First find the slope of the chord, then the point c. Pause the video and compute these two numbers. | 1. At "x squared" [իքս քառակուսի] axes 0 to 5 and 0 to 25, the parabola on [1, 5], the ends with 1 and 25.<br>2. At "the slope of the chord" [լարի թեքությունը] the chord and 'k = ?', at "the point c" [ցե կետը] 'c = ?' at the axis, without a mark on it.<br>3. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | `f(x) = x^2`, [1; 5] |
| `middle_answer` | The slope is six, the point c is three. The value grew by twenty-four, and the length of the segment is four. Whoever got twenty-four forgot to divide by four. The derivative is two x, so two c equals six, and c equals three. And look: three is exactly in the middle of the segment. | 1. At "The slope is six" [Թեքությունը վեց է] both question marks are filled, 6 on the chord and 3 on the axis: **different places**.<br>2. At "by twenty-four" [քսանչորսով] the rise 24 in the slope triangle, at "is four" [չորս է] the run 4, then the quotient.<br>3. At "forgot to divide" [մոռացավ բաժանել] 24 alone with a cross.<br>4. At "two c equals six" [երկու ցեն հավասար է վեցի] the equation; the line slides **down** from the chord and touches at (3, 9).<br>5. At "exactly in the middle" [ճիշտ մեջտեղում է] two equal arrows of length 2 from 3 to 1 and to 5. | `(25 - 1) / (5 - 1) = 6`, `2c = 6`, `c = 3` |
| `cube` | Is that an accident? For a parabola, no: the point c is always the midpoint. But take x cubed, on the segment from zero to three. The slope of the chord is nine, the derivative is three x squared. They are equal at root three, at about one point seven three. And the midpoint is one and a half. | 1. At "For a parabola, no" [Պարաբոլի համար՝ ոչ] the calculation in one line; the ends of the segment move twice, c stays between them.<br>2. At "take x cubed" [վերցնենք իքս խորանարդը] the new plot: x³ on [0, 3], axis from -12 to 28 (the place below is needed in `tilt`).<br>3. At "is nine" [ինը է] the chord with its slope.<br>4. At "at root three" [արմատ երեքում] the line slides down and touches; the glowing dot, c on the axis.<br>5. At "about one point seven three" [մոտավորապես մեկ] the approximate value.<br>6. At "the midpoint" [միջնակետը] a MUTED tick at 1,5, visibly to the left of c. | `(b^2 - a^2) / (b - a) = a + b`, `2c = a + b`; `(27 - 0) / (3 - 0) = 9`, `3c^2 = 9`, `c = √3 ≈ 1,73`; 1,5 |
| `rolle_ask` | Why does c always exist? Let us start with the easy case: the ends are at the same height. Rolle's theorem says: inside there exists a point where the derivative is zero. Take the highest point; by Weierstrass's theorem it exists. The slopes of the secants from the left are not negative, from the right not positive, so the derivative is zero. There is a gap in this argument. Keep the conditions and draw a graph for which it is wrong. Pause the video and think. | 1. At "at the same height" [նույն բարձրության վրա են] the hill, chord horizontal; the two conditions and the third one in the strip.<br>2. At "the derivative is zero" [ածանցյալը զրո է] 'Rolle: f'(c) = 0' in the right column.<br>3. At "the highest point" [ամենաբարձր կետը] the dot at the top, M beside it; the caption 'Weierstrass: M exists'.<br>4. At "from the left" [Ձախից հատողների] three secants from points on the left to the top turn as the point comes closer, with the sign of the slope, at "from the right" [աջից] the same on the right.<br>5. At "so the derivative is zero" [ուրեմն ածանցյալը զրո է] both signs meet at 0.<br>6. At "a gap" [բաց կա] the whole argument gets a frame and a question mark.<br>7. At "draw a graph" [գծեք գրաֆիկ] the hill fades, the two ends at equal height and the strip with the three conditions stay.<br>8. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | `f(a) = f(b)`; `(f(x) - f(c)) / (x - c) >= 0` for x < c, `(f(x) - f(c)) / (x - c) <= 0` for x > c; `f'(c) = 0` |
| `slip_answer` | For example, a pit. We had pictured a hill, but the highest points of a pit are the ends, and there the derivative may be other than zero. But the lowest point is inside, and the same argument is right for it. And if both are at the ends, the greatest and the least value are equal: the function is constant, the derivative is zero everywhere. | 1. At "a pit" [փոս] the pit is drawn between the two ends.<br>2. At "the highest points of a pit" [փոսի ամենաբարձր կետերը] M at both ends; short tangents there, clearly slanted: at an end there are secants from one side only.<br>3. At "the lowest point is inside" [ամենացածր կետը ներսում է] the glowing dot at the bottom with its horizontal tangent; the signs of `rolle_ask` come back, exchanged.<br>4. At "if both are at the ends" [եթե երկուսն էլ ծայրերում են] the graph is pressed flat onto the chord.<br>5. At "is constant" [հաստատուն է] the horizontal segment, every point of it lights up. The argument now has three lines: M inside, m inside, M = m. | `M = m`, `f'(c) = 0` |
| `tilt_ask` | Now the general case, with the example of x cubed. The chord is slanted. Let us straighten the picture: we lower each point of the graph by as much as the chord is high there. The chord will lie down on the axis. Where will the lowest point of the new graph be: at zero, at one and a half, or at root three? Pause the video and think. | 1. At "x cubed" [իքս խորանարդի] the picture of `cube` returns: graph, chord, dot and tangent at √3, the tick at 1,5.<br>2. At "we lower each point" [յուրաքանչյուր կետ իջեցնենք] at 1, 2, 3 a down arrow from the **chord** to the axis (9, 18, 27); only the one at 3 also touches the graph and shows the rule: this end will land on the axis. The new heights at 1 and 2 are **not** shown, they would give the answer away. Nothing moves.<br>3. At "will lie down" [կպառկի առանցքի վրա] a dashed ghost of the chord on the axis.<br>4. At "Where will the lowest point" [Որտե՞ղ կլինի] the card with the three places; the same three places are marked on the axis.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s. | `f(x) = x^3`, `k = 9`; 9, 18, 27 |
| `tilt` | At root three. The chord goes down, and the graph goes down with it. The points move only down, not right, not left. The tangent tilts too, but stays parallel to the chord. And now the chord has lain down on the axis, and the tangent is horizontal too. Zero did not move, but the inner points went below it. And at one and a half the graph is still going down. | **High point 2: one move, about 12 s.**<br>1. At "At root three" [Արմատ երեքում] the check on the third place; card away, arrows away, everything else still.<br>2. At "The chord goes down" [Լարն իջնում է] the shear starts: graph, chord, tangent and dot together.<br>3. At "only down" [միայն ներքև] thin vertical guides through 0,5; 1; ... 3 and small dots of the graph running down on them.<br>4. At "stays parallel" [մնում է լարին զուգահեռ] parallel marks on chord and tangent, both slopes run from 9 to 0 with one number.<br>5. At "has lain down" [պառկեց առանցքի վրա] **the move ends**; the dot is at the bottom, the dashed guide to √3 has not moved.<br>6. At "Zero did not move" [Զրոն տեղից չշարժվեց] a cross on option 0.<br>7. At "at one and a half" [Իսկ մեկուկեսում] a lens over 1,3 to 2: the short RED tangent at 1,5 still falls, the one at √3 is horizontal. Held 2 s. | `6,75 - 9 = -2,25` |
| `tilt_why` | The new function is the original one minus the line of the chord. At the ends it is zero, so by Rolle's theorem there exists a point c where its derivative is zero. That is, at this point the original derivative equals the slope of the chord. Lagrange's theorem is Rolle's theorem on a slanted picture. | The lowered graph stays on the left, the lines appear on the right, one under the other.<br>1. At "minus the line of the chord" [հանած լարի ուղիղը] the general formula, under it the example `φ(x) = x^3 - 9x`.<br>2. At "At the ends it is zero" [Ծայրերում այն զրո է] the ends light up, the second line; two small checks: continuous, has a derivative.<br>3. At "by Rolle's theorem" [Ռոլի թեորեմով] the dot, the third line.<br>4. At "the original derivative equals" [սկզբնական ածանցյալը հավասար է] the last line, framed.<br>5. At "on a slanted picture" [թեք նկարի վրա] the move runs back once, quickly (2 s): the horizontal tangent becomes the parallel one. | `φ(x) = f(x) - f(a) - k(x - a)`, `φ(x) = x^3 - 9x`, `φ(a) = φ(b) = 0`, `φ'(c) = f'(c) - k = 0`, `f'(c) = k` |
| `break_ask` | Now try to break the theorem. Here are two points at the same height. Join them with a graph that has no horizontal tangent anywhere. Which condition did you break? Pause the video and draw. | 1. At "break the theorem" [խախտել թեորեմը] the strip with the two conditions grows, empty boxes before them.<br>2. At "two points" [երկու կետ] two dots at the same height with the dashed chord.<br>3. At "no horizontal tangent" [հորիզոնական շոշափող չունի] a short horizontal ORANGE segment, crossed out.<br>4. At "Which condition" [Ո՞ր պայմանը] both conditions pulse.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | none new |
| `break_answer` | There are two ways out. The first is a corner: the modulus of x. To the left of zero the derivative is minus one, to the right one, and at zero it does not exist. Round the corner off, and at once a horizontal tangent appears there. The second is a jump at the end. Inside, the derivative is one everywhere, but at the last point the value falls to zero. That is why continuity is needed at the ends too. | Two small plots side by side, the first alone at the beginning.<br>1. At "The first is a corner" [Առաջինն անկյունն է] the modulus on [-1, 1] in BLUE, the chord at height 1.<br>2. At "minus one" [մինուս մեկ է] the slope on the left, at "to the right one" [աջ՝ մեկ] on the right.<br>3. At "it does not exist" [գոյություն չունի] the corner RED, a cross at condition 2.<br>4. At "Round the corner off" [Կլորացնենք անկյունը] the graph becomes the rounded one, the horizontal tangent and the glowing dot appear at once; then the corner comes back.<br>5. At "a jump at the end" [թռիչքն է ծայրում] the second plot: x on [0, 1), hollow ring at (1, 1), the dot (1, 0).<br>6. At "the derivative is one everywhere" [ածանցյալն ամենուր մեկ է] the slope along the graph.<br>7. At "falls to zero" [ընկնում է զրո] a RED dashed line from the ring to the dot, a cross at condition 1.<br>8. At "at the ends too" [նաև ծայրերում] the closed bracket at b in condition 1 pulses. | `f(x) = \|x\|`, `f'(x) = -1` for x < 0, `f'(x) = 1` for x > 0; `f(x) = x` for 0 ≤ x < 1, `f(1) = 0`, `f'(x) = 1` inside |
| `use` | The theorem lets us judge the function by its derivative. If on an interval the derivative is zero everywhere, then any chord is horizontal, and the function is constant. And the slope of any chord of the sine is at most one in modulus, because its derivative is the cosine. | 1. At "judge the function" [ածանցյալից դատել] the formula without the fraction.<br>2. At "zero everywhere" [ամենուր զրո է] its factor f'(c) becomes 0; at "any chord is horizontal" [ցանկացած լար հորիզոնական է] three pairs of points, each pair joined by a horizontal chord; at "is constant" [հաստատուն է] the segment through all of them.<br>3. At "any chord of the sine" [սինուսի ցանկացած լարի] a chord slides along the sine, both ends moving freely; beside it a fan with the slopes -1 and 1, the chord's direction never leaves the fan.<br>4. At "the cosine" [կոսինուսն է] the inequality. | `f(b) - f(a) = f'(c)(b - a)`; `\|cos c\| <= 1`, `\|sin a - sin b\| <= \|a - b\|` |
| `task_ask` | The last problem. At zero the value of the function is one, and its derivative is nowhere greater than two. What is the most that the value at three can be? Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the task card, empty axes 0 to 3 and 0 to 8.<br>2. At "is one" [արժեքը մեկ է] the point (0, 1).<br>3. At "nowhere greater than two" [երկուսից մեծ չէ] the second condition. **No line of slope 2 yet.**<br>4. At "the value at three" [արժեքը երեքում] a vertical dashed line at 3 with '?'.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s. | `f(0) = 1`, `f'(x) <= 2` |
| `task_answer` | Seven. The slope of the chord from zero to three is not greater than two, so the value grows by six at most, but it starts from one. Whoever said six forgot the start. The line one plus two x reaches seven. The driver's problem is the same: never going faster than seventy, in three hours they would cover at most two hundred and ten kilometres. But they covered two hundred and forty. So a fine is possible. | 1. At "Seven" [Յոթ] the 7 at the dashed line.<br>2. At "The slope of the chord" [լարի թեքությունը] a blue graph from (0, 1) with its chord to x = 3, the first formula.<br>3. At "by six at most" [ամենաշատը վեցով] the rise 6, at "starts from one" [սկսում է մեկից] the 1 below it, the second formula.<br>4. At "Whoever said six" [Ով ասաց վեց] 6 with a cross.<br>5. At "reaches seven" [հասնում է յոթի] the ORANGE ceiling 1 + 2x; the three blue graphs under it, none crosses it.<br>6. At "The driver's problem" [Վարորդի խնդիրը] the same picture gets the axes of the road: the ceiling is now 70t.<br>7. At "two hundred and ten" [երկու հարյուր տասը] its end at 210.<br>8. At "they covered two hundred and forty" [անցել է երկու հարյուր քառասուն] the point (3, 240) above the ceiling, the gap 30 in RED.<br>9. At "a fine is possible" [տուգանել կարելի է] the question of `hook` returns with its answer 'yes'. | `(f(3) - 1) / 3 = f'(c) <= 2`, `f(3) <= 1 + 6 = 7`, `f(x) = 1 + 2x`; `70 · 3 = 210`, `210 < 240` |
| `takeaway` | Let us sum up. We slide the chord until it touches the graph: there is the point c. The conditions are two: continuity on the segment and a derivative inside. The proof: we straighten the picture and use Rolle's theorem. And the benefit: from an upper bound of the derivative we get an upper bound of the growth. | The takeaway card (below), each line with a small still picture at its left.<br>1. At "We slide the chord" [Լարը սահեցնում ենք] line 1 with the formula.<br>2. At "The conditions are two" [Պայմանները երկուսն են] line 2.<br>3. At "The proof" [Ապացույցը] line 3.<br>4. At "the benefit" [օգուտը] line 4, framed. | `f'(c) = (f(b) - f(a)) / (b - a)`, `f(b) - f(a) <= M(b - a)` if f' ≤ M |
| `closing` | A question to think about at home, write the answer in the comments. A point goes once round a circle and comes back to the same place. Its velocity was not zero at any moment. Why does this not contradict Rolle's theorem? | 1. At "A question to think about" [Մի հարց տանը] the closing card; the takeaway card stays small at the side.<br>2. At "once round a circle" [պտտվում է շրջանագծով] a dot goes round a circle once and stops at its start. **No axes, no coordinates.**<br>3. At "was not zero" [զրո չի եղել] its velocity arrow, all the way round with the same length.<br>4. At "not contradict" [չի հակասում] the question in full. Held 2 s, unanswered. | none |

## The stops

Times are estimates: 710 characters a minute plus the pauses. Every answer is used in the next minute.

| stop | where | from the last stop | the student | likely wrong answers, and why they are wrong | pause |
|------|-------|--------------------|-------------|------------------------------------------------|-------|
| 1, predict | `count_ask` | 1:53 (from the start) | chooses one, two or three points on the sine | **two:** slid the chord only up, as in the example before; the bottom is touched from below. **one:** the road had one, and "there is a c" sounds like "the c" | 6 s |
| 2, compute | `middle_ask` | 0:54 | the slope of x² on [1, 5], then c | **24:** the growth without dividing by the length 4. **c = 6:** the slope given as the place. **c = √13:** the middle of the values 1 and 25 instead of 2c = 6 | 8 s |
| 3, find the gap | `rolle_ask` | 1:21 | draws a graph that keeps the conditions and for which "take the highest point" fails | **a roof with a sharp top:** has no derivative there, a condition is given up. **a graph without a highest point:** impossible, Weierstrass. **"there is none":** everybody pictures a hill | 8 s |
| 4, predict | `tilt_ask` | 0:50 | chooses where the lowest point will be: 0, 1,5 or √3 | **0:** it is the lowest point now; but it stays, and the inner points go below it. **1,5:** the ends come to equal height, and with the parabola it was the middle; but at 1,5 the slope is 6,75 - 9, still falling | 6 s |
| 5, break a condition | `break_ask` | 1:05 | draws a graph with equal ends and no horizontal tangent, names the broken condition | **a smooth zigzag:** has a horizontal tangent at every turn (`break_answer` rounds the corner to show it). **a loop:** not the graph of a function. **"impossible":** forgets that the theorem has conditions | 8 s |
| 6, final task | `task_ask` | 1:03 | the largest possible f(3) from f(0) = 1 and f' ≤ 2 | **6:** only the growth 2 · 3. **3:** adds the 2 once, as if it were the whole growth. **"cannot be known":** no formula of f is given; the theorem does not need one | 8 s |

## Question cards

- `count_ask`: 'At how many points is the tangent parallel to the chord?' 1 / 2 / 3.
- `tilt_ask`: 'Where will the lowest point be?' 0 / 1,5 / √3.

The other stops have no options: the student computes or draws.

## Takeaway card

1. the chord slides until it touches the graph: f'(c) = (f(b) - f(a)) / (b - a), at least one c in (a, b);
2. conditions: continuous on [a, b], a finite derivative in (a, b);
3. proof: f minus the line of the chord, then Rolle's theorem;
4. f' ≤ M gives f(b) - f(a) ≤ M(b - a) (framed).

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
- `tilt`: the lowered graph is flat near the bottom (-10,125 at 1,5 against -10,39 at √3), without the lens the answer 1,5 looks
  right too. The lens is needed.
- `chord`: "assume that it is always defined" is the differentiability of the road; it is said once, not discussed.
- The voice never says "the point c" before `theorem` and never "the only point".

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Միջին արագության պահը |
| `hook` | 240 կմ / 3 ժամ / Կարելի՞ է տուգանել վարորդին |
| `chord` | միջին արագություն / լար / թեքություն (անկյունային գործակից) |
| `touch` | ակնթարթային արագություն |
| stops | Դադար տվեք և մտածեք / Դադար տվեք և հաշվեք / Դադար տվեք և գծեք / Դադար տվեք և լուծեք |
| `count_ask` | Քանի՞ կետում է շոշափողը զուգահեռ լարին |
| `count_answer` | առնվազն մեկ |
| `theorem` | Լագրանժի թեորեմ (Մուսոյան, 4.3) / 1. անընդհատ է [a, b] հատվածում / 2. ունի վերջավոր ածանցյալ (a, b) միջակայքում / Գոյություն ունի առնվազն մեկ c / ակնթարթային / միջին |
| `rolle_ask` | Ռոլի թեորեմ (Մուսոյան, 4.2) / 3. ծայրերում արժեքները հավասար են / Վայերշտրաս՝ M-ը գոյություն ունի / Որտե՞ղ է բացը |
| `slip_answer` | M-ը ներսում է / m-ը ներսում է / հաստատուն ֆունկցիա |
| `tilt_ask` | Որտե՞ղ կլինի ամենացածր կետը |
| `break_ask` | Ո՞ր պայմանը խախտեցիք |
| `task_ask` | Վերջին խնդիրը / Ամենաշատը որքա՞ն է արժեքը 3 կետում |
| `task_answer` | Այո՛, կարելի է |
| takeaway card | Լարը սահում է, մինչև որ շոշափի գրաֆիկը / Պայմաններ՝ անընդհատ է [a, b] հատվածում, ունի վերջավոր ածանցյալ (a, b) միջակայքում / Ապացույց՝ հանում ենք լարի ուղիղը և կիրառում Ռոլի թեորեմը / Ածանցյալի վերին եզրից՝ աճի վերին եզրը |
| closing card | Մի հարց տանը մտածելու համար / Պատասխանը գրեք մեկնաբանություններում / Ինչո՞ւ սա չի հակասում Ռոլի թեորեմին |

## Length

22 beats, 5809 Armenian characters. At 710 characters a minute that is 8:11 of voice, **8:59 with the 44 s of the six stops and
the 4 s held after the two big moves**.

If it runs over, the first things to go: the last sentence of `touch` (the other road), then the half of `use` about the sine
(its formula can stay on the screen of `takeaway`).

## Changed against the brief

1. **Six stops instead of four.** Without the two new ones there would be about 3:30 between "compute c" and "break a condition",
   the longest and hardest stretch. New: the gap in the proof of Rolle's theorem (stop 3), which carries the brief's trap "both
   at the ends"; and the prediction before the tilt (stop 4), so that the high point answers a question.
2. **The road has an exact graph.** A realistic one with the speed 60 at both cameras stays within 6 km of the chord, and the
   slide could not be seen. So the graph is bent more (from 140 down to 50 km/h), and the voice says "we do not know the
   real graph". The other slides on x² and x³ go down, on the sine both ways.
3. **The driver is answered inside the final task,** as the same argument (70 · 3 = 210 < 240), not as a separate beat.
4. **|sin a - sin b| ≤ |a - b|** is on the screen; the voice says it as "the slope of any chord of the sine is at most one",
   which is the same fact in the language of the picture.
5. **The constant function** comes in the answer to stop 3, together with the pit, as the third case.
6. The brief says that the book has no figure here. It has one, on PDF page 111: a still picture of the tangent parallel to the
   chord. The motion and the tilt are not in the book.
