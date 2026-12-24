# In which direction is the climb steepest? (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_gradient.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from `BRIEF.md`;
what differs from the brief is listed at the end. `check_numbers.py` recomputes everything in the last column, looks up every
anchor in both languages and measures the stops, the holds, the big moves and the length. In this file abs(v) stands for the
length of a vector (or the modulus), because a bar would break the table; on screen it is the usual two bars.

**Working title:** «Ո՞ր ուղղությամբ է վերելքն ամենակտրուկը» (In which direction is the climb steepest?), second line «Ուղղությամբ
ածանցյալ և գրադիենտ» (directional derivative and gradient). The title of the brief, "the steepest way does not lead to the top", would answer
stop 1.

**After the video the student can:**

1. compute the slope in any direction from the two partial derivatives, with a direction vector of length 1;
2. name the direction of the steepest climb, its slope, and the direction of slope 0;
3. say why the gradient stands across the level line, and why it need not look at the top;
4. say which condition the formula needs, and what goes wrong without it.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 8.1.8 (PDF pages 234-236): theorem 1.6 (the derivative in the direction of a
vector of length 1 exists for a differentiable function and is the sum in (1.12')), formulas (1.13') and (1.13''), the gradient. The book has no
figure here and says nothing about level lines. The hill, the walker, the friend's slip and the tasks are ours.

**One thread:** one arrow of length 1 that turns on the map, and above it the slope of the ground. Third of the surface videos: in `two_vars/` a line
turned round a point, in `saddle/` a section turned and gave the coefficient of r². Here the first power of the step decides; where the
gradient is zero it says nothing, and that is where `saddle/` takes over (one line on the screen in `theorem`).

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the ground: piece of the slope, hill, net and thin skin, see-through |
| ORANGE | climb: the slope arrow on the ground where it goes up, the graph of the slope above 0, and **the gradient** (always on the map) |
| RED | descent: the slope arrow where it goes down, the graph below 0; in `slip_answer` the piece of the surface that breaks the claim |
| INK | the walker (dot with a soft glow), the arrow v on the map, the slope arrow while it is level, the level line of the walker, formulas, cards, checks and crosses |
| MUTED | the map (floor), axes, posts, the other level lines, angles, ticks, the compass words |

Same meaning as in `saddle/`: ORANGE goes up, RED goes down, INK is level.

## Fixed places on the screen

- **Left:** the picture, origin at about (-3,3; 0,2). Below is the map (the floor with the axes x to the east and y to the north, a small compass with the
  two words), above it the ground. **v and the gradient lie on the map, the slope arrow lies on the ground above v,** a post joins the two tips. So the
  gradient is never drawn on the hill.
- **Lengths:** on the piece of the slope the unit of the picture is the length of v: the circle around the walker has the radius 1, and the slope arrow above v goes up by the slope in the same
  unit. So height over step is read off correctly at any zoom. The gradient is drawn shortened, 1 : 3 on the piece of the slope and 1 : 5 on the map of the hill, with a
  MUTED note each time. Heights are drawn smaller than they are (about 0,15 of their size in the piece of the slope, 0,3 on the hill).
- **Right, top:** the function. Under it the working lines, one under the other.
- **Right, middle: the table of directions,** two columns, 'direction' and 'slope'. Every direction that has been computed leaves one row; it is
  the memory of the video (as the table of ways in `two_vars/`). In `turn` the graph of the slope takes its place.
- **Right column, low: the pause sign with its ring** on the right of it, the same place and look as in all videos of the series.
- **Bottom line:** one short caption, usually empty.

## Camera

| name | phi, theta | used for |
|------|-----------|----------|
| M | 56, -68 | the piece of the slope, the hill, the surface of the slip; the view of `two_vars` and `saddle` |
| T | 0, -90, persp 0 | from above: the hill as a map, the final task |

**One move in the whole video:** M to T in `level`, 2,3 s, when nothing else moves. Back to M with the dissolve at the start of `slip_ask`, to T with a
dissolve at the start of `task_ask`. In all other beats the camera rests. The walker stands at (-1, -1), on the side of the hill that is turned to
the eye in M; that is one reason for the sign (see "Changed against the brief").

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below). **hold n s** is silence
after the last word of the beat; every hold is counted in the length, and 0,35 s after each beat. At a stop the pause sign comes
with its words, **the ring starts after the last syllable and runs for the full pause,** and the card stands still until it is empty.

<!-- beats:ma_gradient -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | It is foggy. A walker stands on the side of a hill and sees only one step around. From the map they know that the top is exactly to the north-east. They want to climb as much as possible with one step. Which way should they go? | Camera M. No surface.<br>1. At "It is foggy" [Մառախուղ է] the map, very pale, with its axes and the compass words 'east' and 'north'; over it a MUTED haze.<br>2. At "A walker stands" [Ճանապարհորդը կանգնած է] the walker as an INK dot with a soft glow above the map, a MUTED post down to the walker's place on the map.<br>3. At "only one step around" [միայն մեկ քայլ իր շուրջը] a circle of radius one step on the map around this place, the haze opens inside it.<br>4. At "the top is exactly" [գագաթը ճիշտ հյուսիս-արևելքում է] a MUTED dashed arrow on the map from there to the north-east, 'top' at its end, outside the circle.<br>5. At "Which way" [Ո՞ր կողմ] the INK arrow v with a '?' at its tip; it stands still, to the east. | none |
| `slopes` | Let us write the height as a function: ten minus x squared, minus two y squared. Both coordinates of the walker are minus one, the height is seven. Two slopes we already know: they are the partial derivatives. To the east the slope is two, to the north four. | 1. At "the height as a function" [Բարձրությունը գրենք] the question mark goes; the function at the top right, term by term.<br>2. At "Both coordinates" [երկու կոորդինատն էլ] the place on the map gets its name, the height stands at the post.<br>3. At "the partial derivatives" [մասնակի ածանցյալներն են] the two derivatives as formulas, then at P₀.<br>4. At "To the east" [Դեպի արևելք] an ORANGE slope arrow from the walker to the east, over one unit of the map it goes up by 2; caption 'slope: climb for one unit of the map'; first row of the table, 'east'.<br>5. At "to the north" [դեպի հյուսիս] the same to the north, it goes up by 4; second row, 'north'. **No ground is shown yet: only what has been measured is known.** | `f(x, y) = 10 - x² - 2y²`; `P₀ = (-1, -1)`, `f(P₀) = 10 - 1 - 2 = 7`; `f'_x = -2x`, `f'_y = -4y`; `f'_x(P₀) = 2`, `f'_y(P₀) = 4` |
| `predict_ask` | In which direction is the climb steepest? First option: to the north, because four is greater than two. Second: straight to the top, to the north-east. Third: between these two. Pause the video and choose. | 1. At "In which direction" [Ո՞ր ուղղությամբ] the question card 'Where is the climb steepest?'; function and table stay above it.<br>2. At "First option" [Առաջին տարբերակ] option a, on the map a short MUTED arrow to the north; at "Second" [Երկրորդ] b, a MUTED arrow to the north-east; at "Third" [Երրորդ] c, a MUTED arc between the two, without an arrow.<br>3. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | none new |
| `plane` | Let us check your choice by calculation. Let us put this piece of the slope under a microscope: the more we magnify it, the more it is like a plane. And on a plane any step can be replaced by two: first to the east, then to the north. The climbs add up. | The answer is not given yet: the card shrinks to its three lines and stays, without a mark.<br>1. At "this piece of the slope" [Լանջի այս կտորը] the BLUE piece of ground around the walker, a disc; it bends visibly.<br>2. At "the more we magnify" [որքան խոշորացնում ենք] a zoom number runs from 1 to 10, the disc keeps its size on the screen and becomes flat; under it a MUTED plane that it settles on.<br>3. At "on a plane any step" [հարթության վրա ցանկացած քայլ] a slanted step on the map (about 30° from the east, no numbers) and above it the climb on the ground.<br>4. At "first to the east" [նախ դեպի արևելք] the leg a to the east with its climb 2a, at "then to the north" [հետո դեպի հյուսիս] the leg b to the north with its climb 4b.<br>5. At "The climbs add up" [Վերելքները գումարվում են] both ORANGE heights are put on top of each other and give the height at the end of the slanted step; right the exact line, its rest MUTED: 'far smaller than the step'. | `f(-1 + a, -1 + b) = 7 + 2a + 4b - (a² + 2b²)`; plane: `z = 7 + 2a + 4b` |
| `formula` | We give a direction by an arrow whose length is one; it is called a unit vector. The first coordinate shows how far we go to the east, the second how far to the north. So the slope is two times the first coordinate plus four times the second. When the step goes to zero, the deviation from the plane plays no part. This is called the derivative of the function in that direction. | 1. At "whose length is one" [որի երկարությունը մեկ է] the arrow v on the map, INK, same slanted direction, from the walker's place to the circle; its length as a formula, at "a unit vector" [միավոր վեկտոր] the name.<br>2. At "The first coordinate" [Առաջին կոորդինատը ցույց] v₁ under the east leg, at "the second how far" [երկրորդը՝ դեպի հյուսիս] v₂ at the north leg.<br>3. At "So the slope is" [Ուրեմն թեքությունը] the quotient for a step of length t: climb divided by t, first line; the sum 2v₁ + 4v₂ is framed.<br>4. At "goes to zero" [ձգտում է զրոյի] t → 0, the last term becomes pale and goes.<br>5. At "This is called" [Սա կոչվում է] the name and the sign of the derivative in the direction v; the row stays at the top right until `turn`. | `v = (v₁, v₂)`, `abs(v) = √(v₁² + v₂²) = 1`; `(f(P₀ + tv) - f(P₀))/t = 2v₁ + 4v₂ - t(v₁² + 2v₂²)`, `t → 0`; `∂f/∂v(P₀) = 2v₁ + 4v₂` |
| `compute_ask` | Now let us take a direction between the north and the north-east: three fifths to the east, four fifths to the north. What is the slope in this direction? Pause the video and compute. | 1. At "a direction between" [մի ուղղություն հյուսիսի] the arrow v turns into the arc of option c and rests there; the options a and b stay MUTED on the map.<br>2. At "three fifths" [երեք հինգերորդ] its coordinates, then the check of its length.<br>3. At "What is the slope" [Որքա՞ն է թեքությունն] a new empty row in the table, framed, 'slope ?'; the formula pulses. **No slope arrow on the ground.**<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `v = (3/5, 4/5)`, `9/25 + 16/25 = 1` |
| `compute_answer` | Twenty-two fifths, that is, four point four. This is steeper than to the north. And to the top? For the vector one, one we would get six, but its length is not one but root two. Let us divide: about four point two four is left. So the first two options are not right, the third is left. | 1. At "Twenty-two fifths" [Քսաներկու հինգերորդ] the calculation, the row is filled; the ORANGE slope arrow above v.<br>2. At "steeper than to the north" [ավելի կտրուկ է, քան] the rows 'north' and v side by side, 4,4 > 4; an INK cross at a.<br>3. At "And to the top" [Իսկ դեպի գագա՞թ] the MUTED arrow to the north-east gets a row with '?'.<br>4. At "we would get six" [կստացվեր վեց] the sum for (1, 1), at "its length is not one" [երկարությունը մեկ չէ] this vector on the map: it sticks out of the circle of radius 1, its length beside it.<br>5. At "Let us divide" [Բաժանենք] it shrinks to the circle, the 6 becomes 3√2, the row is filled.<br>6. At "the first two options" [առաջին երկու տարբերակը] a cross at b as well; at "the third is left" [մնում է երրորդը] a check at c. | `2·(3/5) + 4·(4/5) = 22/5 = 4,4`; `4,4 > 4`; `(1, 1): 2 + 4 = 6`, `abs((1, 1)) = √2`; `6/√2 = 3√2 ≈ 4,24`; `4 < 3√2 < 4,4` |
| `largest_ask` | But perhaps there is an even steeper direction. From the two slopes let us make a vector: two, four. Our sum is the scalar product of this vector and the arrow: the product of the lengths, multiplied by the cosine of the angle between them. The length of the arrow is one. How large can the slope be at most? Pause the video and compute. | The card of the options goes, the table stays with its four rows.<br>1. At "an even steeper direction" [ավելի կտրուկ ուղղություն] a fifth row, empty, framed: 'the largest slope ?'.<br>2. At "let us make a vector" [կազմենք վեկտոր] the numbers 2 and 4 fly from the rows 'east' and 'north' into the vector g. **It is not drawn on the map yet.**<br>3. At "the scalar product" [սկալյար արտադրյալն է] the sum as (g, v), at "the product of the lengths" [երկարությունների արտադրյալը] the two lengths, at "the cosine" [անկյան կոսինուսով] the cosine; a small separate sketch: two arrows from one point with the angle φ between them, not to scale.<br>4. At "The length of the arrow" [Սլաքի երկարությունը] abs(v) = 1.<br>5. At "How large" [Ամենաշատը որքա՞ն] the empty row pulses.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. abs(g) stands there as a letter, without its value. | `g = (2, 4)`; `2v₁ + 4v₂ = (g, v) = abs(g)·abs(v)·cos φ`; `abs(v) = 1` |
| `gradient` | Root twenty: about four point four seven. The cosine is never greater than one, and it is one only when the arrow has the same direction as our vector. This vector is called the gradient. It lies on the map and shows the direction of the steepest climb, and its length is the largest slope. And it does not look at the top. | 1. At "Root twenty" [Արմատ քսան] the length of g, the fifth row is filled.<br>2. At "never greater than one" [մեկից մեծ չի լինում] the bound of the cosine; at "only when the arrow" [միայն այն դեպքում] g is drawn on the map for the first time, ORANGE, note '1 : 3'; v swings from its place at (3/5, 4/5) over it to the north and back onto it, the slope arrow goes with it, the live number (with ≈ while it runs) goes 4,4; 4,47; 4; 4,47 and stops at its largest value.<br>3. At "is called the gradient" [կոչվում է գրադիենտ] name and sign, general, with the numbers of P₀ under it.<br>4. At "It lies on the map" [Այն քարտեզի վրա է] the ORANGE arrow on the map pulses, at "its length is" [դրա երկարությունն ամենամեծ] the slope arrow on the ground, with the number.<br>5. At "does not look at the top" [գագաթին չի նայում] the dashed MUTED arrow to the top beside it, the angle between the two; on the right the chain of the four slopes. | `abs(g) = √(2² + 4²) = √20 ≈ 4,47`; `cos φ ≤ 1`, `cos φ = 1: φ = 0°`; `grad f(P₀) = (f'_x(P₀), f'_y(P₀)) = (2, 4)`; `v = (1, 2)/√5`; `4 < 3√2 < 4,4 < √20` |
| `zero_ask` | The walker is tired and now wants neither to climb nor to go down. In which direction is the slope zero? Find the coordinates of such a vector; here its length does not matter. Pause the video and compute. | 1. At "The walker is tired" [Ճանապարհորդը հոգնել է] the slope arrow, v and the dashed arrow fade; the gradient stays on the map, the formula with the sum and the one with the cosine stay at the right.<br>2. At "In which direction" [Ո՞ր ուղղությամբ] the question 'slope = 0 ?'.<br>3. At "Find the coordinates" [Գտեք այդպիսի] an empty vector `( ? ; ? )`, 'not the zero vector'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. No angle, no line, no graph. | `v ≠ (0, 0)` |
| `turn` | For example two and minus one: four minus four is zero. The other right answers lie on this line too. The line is perpendicular to the gradient. Now let us make one full turn with the arrow. In the direction of the gradient the climb is steepest, in the perpendicular position the slope is zero, on the opposite side it is the descent that is steepest, then it is zero again. The slope draws the graph of a cosine. | **High point: one full turn, about 14 s.**<br>1. At "two and minus one" [երկու և մինուս մեկ] the vector on the map, INK, and the sum.<br>2. At "The other right answers" [Մյուս ճիշտ պատասխաններն] the whole line through the walker's place, to both sides, all answers as one formula.<br>3. At "is perpendicular" [ուղղահայաց է] the right angle between line and gradient.<br>4. At "let us make one full turn" [սլաքով մեկ լրիվ պտույտ] the table goes, the axes of the graph take its place: φ from 0° to 360°, the slope from -√20 to √20; v lies on the gradient again, the slope arrow above it.<br>5. At "In the direction of the gradient" [Գրադիենտի ուղղությամբ] the turn starts at φ = 0°, counter-clockwise; the slope arrow on the ground turns with it, **the graph is always drawn exactly up to the angle of the arrow,** the live number runs.<br>6. At "in the perpendicular position" [ուղղահայաց դիրքում] 90°: the slope arrow is level and INK for a moment, then RED.<br>7. At "on the opposite side" [հակառակ կողմում] 180°, the lowest point; at "zero again" [նորից զրո է] 270°, INK, then ORANGE.<br>8. At "the graph of a cosine" [կոսինուսի գրաֆիկ] 360°, the graph is complete and pulses. **hold 0,5 s** | `2·2 + 4·(-1) = 0`; `(2s, -s), s ≠ 0`; `∂f/∂v(P₀) = √20·cos φ`; `φ = 0°: √20`, `φ = 90°: 0`, `φ = 180°: -√20`, `φ = 270°: 0`, `φ = 360°: √20` |
| `level` | The fog lifts. Let us look at the hill from above, as on a map. The points of the same height form a level line. The walker's line is an ellipse, and on it the height is seven everywhere. Going along this line we neither climb nor go down, so in the direction of the tangent the slope is zero. Here is the direction you found: the gradient is perpendicular to the level line. | 1. At "The fog lifts" [Մառախուղը ցրվում է] the picture dissolves (0,5 s) into the whole hill in M: first the small piece at the walker's place, the BLUE net grows from it over the hill; the top gets its name.<br>2. At "from above" [վերևից՝ ինչպես] **camera M to T**, the heights sink into the map.<br>3. At "of the same height" [Նույն բարձրության կետերը] the MUTED level lines with their heights, one line for each unit of height.<br>4. At "is an ellipse" [էլիպս է, և] the walker's line becomes INK, its equation at the right.<br>5. At "Going along this line" [Այդ գծով գնալիս] the walker's dot goes a piece along the line and back, the height stays 7.<br>6. At "the tangent" [շոշափողի ուղղությամբ] the tangent at P₀, at "you found" [ձեր գտած ուղղությունը] on it the vector of `turn`.<br>7. At "is perpendicular" [գրադիենտն ուղղահայաց է] the ORANGE gradient and the right angle. | `f = 2, 3, ..., 9`; `f = 7: x² + 2y² = 3`; `(grad f(P₀), (2, -1)) = 0` |
| `map` | At the other points it is the same. Where the lines are denser, the gradient is longer. If the hill were round, the lines would be circles, and all gradients would look at the top. But our hill is stretched, and the arrow passes beside the top. The gradient speaks about one point only: a few steps later it is different. | Camera T rests.<br>1. At "At the other points" [Մյուս կետերում] gradients at four more points on three level lines, each with its right angle; **none at (-2, -1) or at a mirror image of it.**<br>2. At "Where the lines are denser" [Որտեղ գծերն ավելի խիտ] of these two on the line of height 4: in the south the lines are dense and the arrow is long, in the west it is the other way round; the two lengths.<br>3. At "were round" [կլոր լիներ] a small second map at the right: circles, five arrows, all to the middle, with its function.<br>4. At "is stretched" [ձգված է] the second map gets pale; at "passes beside the top" [անցնում է գագաթի կողքով] the gradient at P₀ is prolonged as a dashed line, it passes the top at the side.<br>5. At "a few steps later" [մի քանի քայլ հետո] the first arrow gets pale, a second INK dot goes a short straight piece on the dashed line and gets its own gradient, turned against the first. **One step only, no path.** **hold 0,5 s** | `(1, -√(5/2)): abs(grad f) = √44 ≈ 6,63`, `(-√6, 0): abs(grad f) = 2√6 ≈ 4,90`; `10 - x² - y²: grad = -2·(x, y)`; `(-1, -1) + 0,3·(1, 2) = (-0,7; -0,4)`, `grad f(-0,7; -0,4) = (1,4; 1,6)` |
| `slip_ask` | Now find the slip. Here is another function: the numerator is x times y, the denominator x squared plus y squared, and at the origin the value is zero. My friend says: there both partial derivatives are zero, so in all directions the slope is zero. Compute the values on the line where y equals x. Is my friend right? Pause the video and compute. | 1. At "find the slip" [գտեք սխալը] everything goes, the heading 'Find the slip'.<br>2. At "Here is another function" [Ահա ուրիշ ֆունկցիա] left a new map in M with empty axes and the walker at the origin; right the function, numerator, denominator, at "at the origin" [սկզբնակետում արժեքը] the value there.<br>3. At "My friend says" [Ընկերս ասում է] the claim in quotation marks: '«Both partial derivatives are 0, so every slope is 0»'; over it the heights on the two axes and the two derivatives.<br>4. At "Compute the values" [Հաշվեք արժեքներն] the line y = x on the map, INK, and `h(x, x) = ?` for x ≠ 0.<br>5. At "Is my friend right" [Ճի՞շտ է ընկերս] the question under the claim.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. **No surface, and nothing about a condition.** | `h(x, y) = xy/(x² + y²)`, `h(0, 0) = 0`; `h(x, 0) = 0`, `h(0, y) = 0`; `h'_x(0, 0) = h'_y(0, 0) = 0`; `h(x, x) = ?`, `x ≠ 0` |
| `slip_answer` | Not right. On this line the value is one half, but at the origin itself it is zero. However small the step is, the height changes by one half, and in this direction the derivative does not exist. The partial derivatives look only in the direction of the two axes, and under the microscope this surface does not become a plane. | 1. At "Not right" [Ճիշտ չէ] an INK cross at the claim.<br>2. At "the value is one half" [արժեքը մեկ երկրորդ է] the calculation; over the line y = x a RED straight line at the height 1/2, on both sides, with a hole over the origin; at "at the origin itself" [հենց սկզբնակետում] the walker's dot at height 0 pulses, the gap 1/2 as an arrow.<br>3. At "However small" [Որքան էլ փոքր] a second dot on the RED line comes nearer to the hole, the step gets shorter, the gap does not; the quotient at the right grows, at "does not exist" [ածանցյալ գոյություն չունի] its limit.<br>4. At "in the direction of the two axes" [երկու առանցքի ուղղությամբ] the two axes light up, at height 0.<br>5. At "under the microscope" [մանրադիտակի տակ այս] the BLUE surface comes in, the zoom number runs from 1 to 10: the picture gets steeper, not flatter. | `h(x, x) = x²/(2x²) = 1/2`, `x ≠ 0`; `v = (1, 1)/√2: (h(tv) - h(0, 0))/t = 1/(2t)`; `t → 0+: 1/(2t) → +∞` |
| `theorem` | So the formula has a condition: the function must be differentiable at the point. Then under the microscope the surface approaches the tangent plane, and in any direction the slope is the scalar product of the gradient and the unit vector. But if the gradient is zero, all slopes are zero, and there is no steepest direction. | The card takes the right column, row by row; left the walker's piece of the hill in M again (dissolve, 0,5 s).<br>1. At "has a condition" [պայման ունի] the frame, 'Theorem 1.6', first row 'f is differentiable at P₀'.<br>2. At "the tangent plane" [շոշափող հարթությանը] the piece settles on its MUTED plane as in `plane`; right the increment with its small rest.<br>3. At "in any direction" [ցանկացած ուղղությամբ] the formula, framed, with 'v: unit vector'.<br>4. At "if the gradient is zero" [եթե գրադիենտը զրո է] the piece dissolves (0,5 s) into the one at the top of the hill, a level plane; the last row, under it MUTED: 'then look at the second derivatives'. | `f(P₀ + tv) - f(P₀) = t·(grad f(P₀), v) + t·ε`, `t → 0: ε → 0`; `∂f/∂v(P₀) = (grad f(P₀), v)`; `grad f(P₀) = (0, 0): ∂f/∂v(P₀) = 0` |
| `task_ask` | Now it is your turn. Back to our hill. This time the walker is at another point: x is minus two, y is minus one. In which direction is the climb steepest, and does it lead straight to the top? Pause the video and solve. | 1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "Back to our hill" [Վերադառնանք մեր բլրին] the map in T: axes with ticks, the top at the origin, the function and its two partial derivatives as formulas at the right. **No level line, no arrow.**<br>3. At "at another point" [ուրիշ կետում է] the walker's dot at P₁.<br>4. At "In which direction" [Ո՞ր ուղղությամբ] the first question, at "does it lead" [արդյո՞ք այն տանում] the second.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `f(x, y) = 10 - x² - 2y²`, `f'_x = -2x`, `f'_y = -4y`; `P₁ = (-2, -1)` |
| `task_answer` | To the north-east, but not to the top. The gradient is four, four, and the slope is about five point six six. But from here the top is two units to the east and only one unit to the north. At the first point the north-east led to the top, but it was not the steepest. Here it is the steepest, but it does not lead to the top. | 1. At "To the north-east" [Դեպի հյուսիս-արևելք] the ORANGE gradient at P₁, at "not to the top" [ոչ դեպի գագաթ] prolonged as a dashed line that passes the top.<br>2. At "The gradient is" [Գրադիենտը չորս] the calculation, at "the slope is" [թեքությունը՝ մոտ] its length.<br>3. At "two units to the east" [երկու միավոր դեպի արևելք] the two legs to the top and the MUTED arrow to it, with its smaller slope.<br>4. At "At the first point" [Առաջին կետում] the level lines and the old place P₀ with its gradient and its arrow to the top: two pictures of the same north-east.<br>5. At "Here it is the steepest" [Այստեղ ամենակտրուկն է] P₁ pulses. **hold 0,5 s** | `grad f(P₁) = (4, 4)`; `abs(grad f(P₁)) = √32 = 4√2 ≈ 5,66`; `(0, 0) - P₁ = (2, 1)`; `(4·2 + 4·1)/√5 = 12/√5 ≈ 5,37 < 5,66` |
| `takeaway` | Let us sum up. If the function is differentiable at the point and the gradient is not zero, it shows the steepest climb. Perpendicular to it the slope is zero: that is how the level line runs. But the gradient speaks about one point only and may not look at the top. | The takeaway card; **its top line with the full conditions is there from the first frame,** line 1 as well.<br>1. At "the steepest climb" [ամենակտրուկ վերելքը] line 2 with a small picture: arrow across level lines.<br>2. At "Perpendicular to it" [Դրան ուղղահայաց] line 3, in the picture the tangent.<br>3. At "about one point only" [միայն մեկ կետի մասին] line 4, in the picture the top beside the arrow. **hold 1 s** | `grad f(P₀) ≠ (0, 0)`; `∂f/∂v(P₀) = (grad f(P₀), v) = abs(grad f(P₀))·cos φ`, `abs(v) = 1` |
| `closing` | A question to think about at home, write the answer in the comments. The walker returns to the first point and from there goes at every moment in the direction of the gradient of that moment. On what curve on the map will they reach the top? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gives way to its smaller version at the left (words of size 22), it stays to the end; on the right the closing card.<br>2. At "returns to the first point" [վերադառնում է առաջին կետ] the point and the gradient at any point.<br>3. At "On what curve" [ի՞նչ կորով] the question in full and 'Justify your answer'. **No picture: no path, no arrows, no curve.** **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `P₀ = (-1, -1)`; `grad f(x, y) = (-2x, -4y)` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds and 0,35 s after each beat (`check_numbers.py` prints
them). They are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `predict_ask` | predict | 0:56 | 0:56 | 6 s | chooses between the larger of two known slopes, the way to the top, and something between them |
| 2 | `compute_ask` | compute | 2:11 | 1:08 | 8 s | computes the slope in one direction between the two |
| 3 | `largest_ask` | compute | 3:12 | 0:53 | 7 s | finds the largest slope from the length of (2, 4) and the cosine |
| 4 | `zero_ask` | compute | 4:05 | 0:45 | 7 s | finds a vector in whose direction the slope is 0 |
| 5 | `slip_ask` | find the slip | 6:06 | 1:54 | 7 s | computes the values on one line and judges a rule used without its condition |
| 6 | `task_ask` | final task | 7:25 | 1:12 | 8 s | finds the steepest direction at another point and compares it with the direction of the top |

**What each answer is used for, and the likely wrong answers:**

1. Right: c. **a** is tempting because only two slopes are known and 4 is the larger one, as if the ground knew only the two axes. **b** is the real
   mistake: "up" and "towards the top" sound the same; on a round hill they are the same (`map` says so). The verdict comes with stop 2, on purpose: the
   student's own number decides it, 4,4 is more than 4 and more than 3√2, so neither a nor b can be the steepest.
2. 22/5 = 4,4. Likely wrong: **22** (3 and 4 put in without the fifths: a vector of length 5), **3** (the mean of 2 and 4). Used at once against the
   options a and b. The same slip with (1, 1) gives 6 and is taken up in the answer: the arrow must have length 1.
3. √20 ≈ 4,47. Likely wrong: **6** (2 + 4, both slopes at once: a vector of length √2 again), **4,4** (the largest number so far), **20** (the
   root forgotten). Used at once: the vector (2, 4) is the gradient, and v clicks onto it.
4. Every (2s, -s) with s ≠ 0. Likely wrong: **(-2, -4)** (the opposite direction is the steepest descent, not level), **(-1, 2)** (swapped,
   but the wrong sign for this order: the slope sum is 6), **"there is none on a slope"**. Used at once: the line is perpendicular to the gradient, the full turn passes it twice, and in
   `level` it is the tangent of the level line.
5. 1/2, and the friend is not right. Likely wrong: **"1/2 on the whole line, so the slope along it is 0"** (constant, except at the one point where the
   walk starts), **"right, 2·0 and 4·0 give 0"** (the formula used without its condition, the slip itself). Used at once: it names
   the condition of theorem 1.6.
6. The gradient is (4, 4), so to the north-east; the top lies in the direction (2, 1). Likely wrong: **"yes"** (at the first point the north-east did lead to the top),
   **"the direction (2, 1), because the top is there"** (option b of stop 1 again), **"the north"** (option a). It needs the main idea, the gradient and the way to the top are two
   things, and turns stop 1 round: the same direction, there right for the top and not the steepest, here the steepest and not to the top. How steep it is comes in the answer only.

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'Where is the climb steepest?' a) 'to the north' b) 'straight to the top (north-east)' c) 'between these two' |
| `slip_ask` | '«Both partial derivatives are 0, so every slope is 0»' 'Is my friend right?' |
| `task_ask` | 'Where is the climb steepest at P₁?' 'Does this direction lead straight to the top?' |

## Takeaway card

Top line, from the first frame: f is differentiable at P₀, grad f(P₀) ≠ (0, 0).

1. ∂f/∂v = (grad f, v) = abs(grad f)·cos φ, abs(v) = 1;
2. along the gradient: the steepest climb, its slope is abs(grad f);
3. perpendicular to it: slope 0, the direction of the level line;
4. it speaks about one point only and may not look at the top.

## Final task

P₁ = (-2, -1) on the same hill, height 4. The two partial derivatives are given as formulas, the student puts in the point: gradient (4, 4), slope 4√2 ≈ 5,66, to the
north-east. The top is at (2, 1) from there, with the slope 12/√5 ≈ 5,37. In `map` no gradient is shown at this point or at (2, 1), (2, -1), (-2, 1).

## Closing question (not answered in the video)

The way of steepest climb from (-1, -1), drawn on the map. The answer for this starting point is computed in `check_numbers.py`; it is never shown
or said, and it does not stand in this file. For the build: no path anywhere in the video. In `map` the second dot goes one
short **straight** piece in the direction of the first gradient, and the point where it stops does not lie on the curve of the answer.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Ո՞ր ուղղությամբ է վերելքն ամենակտրուկը / Ուղղությամբ ածանցյալ և գրադիենտ |
| map | արևելք / հյուսիս / գագաթ |
| table of directions | ուղղություն / թեքություն / արևելք / հյուսիս / դեպի գագաթ / ամենամեծ թեքությունը |
| question cards | Դադար տվեք և ընտրեք / Դադար տվեք և հաշվեք / Դադար տվեք և լուծեք |
| `predict_ask` | Ո՞ր կողմում է վերելքն ամենակտրուկը / ա) դեպի հյուսիս / բ) ուղիղ դեպի գագաթ (հյուսիս-արևելք) / գ) այդ երկուսի միջև |
| `plane` | խոշորացում / քայլից շատ ավելի փոքր |
| `slopes` | թեքություն՝ վերելքը քարտեզի մեկ միավորի վրա |
| `formula` | միավոր վեկտոր / ածանցյալ v վեկտորի ուղղությամբ |
| `gradient` | գրադիենտ / սլաքը՝ 1 : 3 / սլաքները՝ 1 : 5 |
| `zero_ask` | թեքությունը 0 է / ոչ զրոյական վեկտոր |
| `level`, `map` | մակարդակի գիծ / կլոր բլուր |
| `slip_ask` | Գտեք սխալը / «Երկու մասնակի ածանցյալն էլ 0 են, ուրեմն բոլոր թեքությունները 0 են» / Ճի՞շտ է ընկերս |
| `theorem` | Թեորեմ 1.6 / f-ը դիֆերենցելի է P₀ կետում / ապա նայեք երկրորդ ածանցյալներին |
| task | Ձեր հերթն է / Ո՞ր ուղղությամբ է վերելքն ամենակտրուկը / Այդ ուղղությունը տանո՞ւմ է ուղիղ դեպի գագաթ |
| takeaway card | f-ը դիֆերենցելի է P₀ կետում / գրադիենտի ուղղությամբ՝ ամենակտրուկ վերելքը / դրան ուղղահայաց՝ թեքությունը 0 է, այդպես է անցնում մակարդակի գիծը / խոսում է միայն մեկ կետի մասին, կարող է գագաթին չնայել |
| closing card | Մի հարց տանը մտածելու համար / Ի՞նչ կորով է ճանապարհորդը հասնում գագաթին / Հիմնավորեք պատասխանը / Պատասխանը գրեք մեկնաբանություններում |

Letters and signs (f, v, P₀, φ, grad f) are formulas on the screen; the voice names none of them.

## Notes for the build

- **Take the drawing layer of `saddle`** (`ma_saddle_stage.py`: shapes, strokes, net, levels, sections, `Plot`, `Track`). New here: two arrows on the floor with the third one above them, a floor
  that lies lower than the ground, level lines.
- **The piece of the slope** (`hook` to `turn`): a disc around (-1, -1), 2,2 units wide on each side, v drawn 1,4 units long, heights 0,15 of their size, the map 2,0 units below the walker. The zoom of
  `plane` is one number: the disc shows the ground up to the distance 0,4 at zoom 1 and 0,04 at zoom 10, always at the same size on the screen, with the exact
  f. Its rim then leaves the plane by at most 2·0,4² = 0,32 and 0,0032, that is 0,8 and 0,08 of the disc's radius.
- **The hill** (`level`, `map`, `task_*`): the part with f ≥ 2, so its foot is itself a level line, x² + 2y² = 8; 0,95 units on the screen for 1, heights 0,3 of their size. P₀ is on the
  line 7, P₁ on the line 4. In T the heights go to 0 with the camera.
- **Gradients in `map`:** at (-1, 1) on the line 7, at (√2, 0) on the line 8, at (1, -√(5/2)) and (-√6, 0) on the line 4. Not at 1 : 4: the second coordinate of the gradient is -4y, so all
  tips would lie on the x axis.
- The vector (2, -1) is drawn at half its length in `turn` and in `level` (only its direction matters).
- `turn`: one angle drives v, the slope arrow, the graph and the number. The slope arrow is the point of the tangent plane above v. It is INK only while the slope is
  0; colour changes at 90° and 270° exactly.
- `slip_answer`: the surface is the first one of `two_vars` (heights true there); it has the value 0 at the origin here, so the walker's dot stands in the hole. h does not change under
  zoom in the plane, so magnified in height as well it becomes steeper: height factor 1 to 3 is enough to see it (the number on screen is the zoom, 1 to 10, with the surface cut off at the frame).
- The three videos use φ for different angles: in `saddle` it is measured from the x axis, here, as in the book's formula (1.13''), from the gradient. It is defined on the
  screen when it comes in `largest_ask`.

## Length

20 beats, 5560 Armenian characters. At 710 characters a minute 7:49 of voice, 43 s of pauses, 4,5 s of holds, 7 s between beats: **8:44.**

If it runs over, the first things to go: "here is the direction you found" in `level`, then the last sentence of `slip_answer` after "the two axes".

## Changed against the brief

1. **The walker stands at (-1, -1), not at (1, 1).** The hill is symmetric, so all slopes keep their size, but the gradient is (2, 4) instead of (-2, -4): the two known
   slopes are climbs, the student computes without minus signs, and the walker stands on the side of the hill that camera M sees. The task point becomes (-2, -1).
2. **Stop 1 has concrete options:** north, straight to the top, between the two. "Something else" would be chosen by everyone who has seen such a question
   before; "one of the two axis directions" was one option for two different things.
3. **The number of stop 2 decides stop 1.** The direction (3/5, 4/5) lies between the north and the north-east, and 4,4 beats both 4 and 4,24. In the brief the comparison
   came only after the cosine.
4. **One more stop,** the largest slope (stop 3). It makes the student meet the 6 = 2 + 4, the most tempting wrong number, and without it more than two minutes would lie between stops 2 and 4.
5. **The full turn comes after the stop about slope 0,** not before: a turning arrow with its graph would show the zero first.
6. **The angle φ is the one between arrow and gradient** (as in the book), so the graph is a plain cosine that starts at its highest point; cos t and sin t for the direction are not needed.
7. **The condition comes after the slip.** For our hill the formula follows from an exact calculation, no theorem is needed; the slip then shows why the general statement needs
   "differentiable", and `theorem` gives it.
8. **The final task asks two things,** direction and top, and gives the slope only in the answer. Its point is the contrast with stop 1.
9. New in `map`: the round hill, where the tempting answer is right.
10. New in `theorem`: gradient zero, the door to `saddle/`.
