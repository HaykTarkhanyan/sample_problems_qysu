# In which direction is the climb steepest? (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_gradient.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding.
What differs from the brief is listed at the end. `check_numbers.py` recomputes everything in the last column, looks up every
anchor in both languages and measures the stops, the holds, the big moves and the length. In this file abs(v) stands for the
length of a vector (or the modulus), because a bar would break the table; on screen it is the usual two bars.

**Working title:** «Ո՞ր ուղղությամբ է վերելքն ամենակտրուկը» (In which direction is the climb steepest?), second line «Ուղղությամբ
ածանցյալ և գրադիենտ» (directional derivative and gradient). The title of the brief, "the steepest way does not lead to the top", would answer
stop 1.

**After the video the student can:**

1. compute the slope in any direction from the two partial derivatives, with a direction vector of length 1;
2. name the direction of the steepest climb, its slope, and the direction of slope 0;
3. say why the gradient stands across the level line, and why it need not look at the top;
4. say when the formula is right, and give an example where the partial derivatives alone are not enough.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 8.1.8 (PDF pages 234-236): theorem 1.6 (for a differentiable function the derivative in
the direction of a vector of length 1 exists and is the sum in (1.12')), its definition as a two-sided limit, formulas (1.13') and (1.13''), the
gradient. The book has no figure here and says nothing about level lines. The hill, the walker, the friend's claim and the tasks are ours.

**One thread:** one arrow of length 1 that turns on the map, and above it the slope of the ground **at this one point.** Third of the surface videos: in
`two_vars/` a line turned round a point, in `saddle/` a section turned and gave the coefficient of r². Here the first power of the step
decides; where the gradient is zero no direction stands out, and that is where `saddle/` goes on (one line on the screen in `theorem`).

**Slope is a limit, not the climb of a whole step.** One unit to the east this walker gains 1, not 2, and even in the direction of slope 0 a whole unit
loses 1,2. So the picture keeps three things apart: the **real step** lies on the BLUE ground, the **straight climb** lies on the
tangent plane (ORANGE), and the **direction arrow** of length 1 lies on the map and looks different from both.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the ground: piece of the slope, hill, net and thin skin, see-through |
| ORANGE | climb: the slope arrow on the tangent plane where it goes up, the graph of the slope above 0, and **the gradient** (always on the map) |
| RED | descent: the slope arrow where it goes down, the graph below 0; in `slip_answer` the values that break the claim |
| INK | the walker (dot with a soft glow), the direction arrow v on the map, a real step on the ground, the slope arrow while it is level, the level line of the walker, formulas, cards, checks and crosses |
| MUTED | the map (floor), axes, posts, the other level lines, angles, ticks, the compass words, the edge of the tangent plane |

Same meaning as in `saddle/`: ORANGE goes up, RED goes down, INK is level.

## Fixed places on the screen

- **Left:** the picture, the walker at about (-3,4; 0,4). Below is the map (the floor with the axes x to the east and y to the north and the two words),
  above it the ground. **v and the gradient lie on the map, the slope arrow starts at the walker, above v;** posts join the tips. So the gradient is never drawn
  on the hill.
- **Lengths:** on the piece of the slope the unit of the picture is the length of v: the circle on the map has the radius 1. A vector of any length is called w.
  The gradient is drawn shortened, 1 : 3 on the piece of the slope and 1 : 5 on the map of the hill, with a MUTED note each time.
- **Right, top:** the function. Under it the working lines, one under the other.
- **Right, middle:** the calculation of the beat, one line under the other. The three options of stop 1 stay there as small lines until they are decided. In `largest_ask` everything but
  one line gets pale, so that this line stands alone during the pause.
- **Right column, low: the pause sign with its ring** on the right of it, the same place and look as in all videos of the series.
- **Bottom line:** one short caption, usually empty.

## Camera

| name | phi, theta | used for |
|------|-----------|----------|
| M | 56, -68 | the piece of the slope, the hill, the surface of the claim; the view of `two_vars` and `saddle` |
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
| `hook` | It is foggy. A walker stands on the side of a hill and sees only a few steps around. From the map they know that the top is exactly to the north-east. They want to go in the direction in which, at this very point, the climb is steepest. Which way should they go? | Camera M. No ground.<br>1. At "It is foggy" [Մառախուղ է] the map, very pale, with its axes and the words 'east' and 'north'; the title.<br>2. At "A walker stands" [Ճանապարհորդը կանգնած է] the walker as an INK dot with a soft glow above the map, a MUTED post down to the place on the map.<br>3. At "only a few steps around" [միայն մի քանի քայլ] a circle on the map around this place, the fog gets thinner. **No ground:** its slope could be read off.<br>4. At "the top is exactly" [գագաթը ճիշտ հյուսիս-արևելքում է] a MUTED dashed line on the map from there to the north-east, at its end a dot, 'top'.<br>5. At "at this very point" [հենց այս կետում] rings run out from the walker.<br>6. At "Which way" [Ո՞ր կողմ] a '?' above the walker. | none |
| `slopes` | Let us write the height as a function: ten minus x squared, minus two y squared. Both coordinates of the walker are minus one, the height is seven. At this point we already know two slopes: they are the partial derivatives. To the east the slope is two, to the north four. | 1. At "the height as a function" [Բարձրությունը գրենք] title and question mark go; the function at the top right, term by term.<br>2. At "Both coordinates" [երկու կոորդինատն էլ] the place on the map gets its name, the height as a line.<br>3. At "the partial derivatives" [մասնակի ածանցյալներն են] the two derivatives as formulas, then at P₀; caption 'the slope is the limit of change in height / step when the step goes to 0'.<br>4. At "To the east" [Դեպի արևելք] on the map the direction arrow of length 1 to the east, above it from the walker an ORANGE slope arrow with a small triangle: 1 along, 2 up; the line 'to the east' at the right.<br>5. At "to the north" [դեպի հյուսիս] the same to the north, 4 up; second line. **No ground is shown yet: only what has been measured is known.** | `f(x, y) = 10 - x² - 2y²`; `P₀ = (-1, -1)`, `f(P₀) = 10 - 1 - 2 = 7`; `f'_x = -2x`, `f'_y = -4y`; `f'_x(P₀) = 2`, `f'_y(P₀) = 4` |
| `predict_ask` | In which direction is the climb steepest here? First option: to the north, because four is greater than two. Second: straight to the top, to the north-east. Third: between these two. Pause the video and choose. | 1. At "In which direction" [Ո՞ր ուղղությամբ] the question card 'Where is the climb steepest?'; the function stays above it.<br>2. At "First option" [Առաջին տարբերակ] option a, its arrow to the north lights up on the map; at "Second" [Երկրորդ] b, the dashed line to the top; at "Third" [Երրորդ] c, an arc between the two. **None of the three is brighter than the others.**<br>3. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | none new |
| `plane` | Let us check your choice by calculation. Let us put this piece of the slope under a microscope: the more we magnify it, the more it is like a plane. On a plane a step can be split into two: first in the direction of the x axis, then of the y axis. The changes in height add up, with their signs. | The card shrinks to its three lines and stays, all three open.<br>1. At "this piece of the slope" [Լանջի այս կտորը] the BLUE piece of ground around the walker; it bends away below the MUTED edge of a plane; an INK step on the ground, above it the ORANGE straight climb of the same step: a visible gap, 'deviation'.<br>2. At "the more we magnify" [որքան խոշորացնում ենք] a zoom number runs from 1 to 10, the piece keeps its size on the screen and settles on the plane, the gap closes; right the live number 'deviation / step'.<br>3. At "a step can be split" [քայլը կարելի է բաժանել] the step on the map as a thick INK piece, then its two legs: at "of the x axis" [իքսերի առանցքի] a, at "then of the y axis" [հետո՝ իգրեկների] b.<br>4. At "The changes in height" [Բարձրության փոփոխությունները] the same two legs on the plane: first 2a up, then 4b up; right the exact line, 'plane' under its first part, 'deviation' under the rest.<br>5. At "with their signs" [իրենց նշաններով] 'a, b may be negative'. | `deviation / step: 1,2 → 0,12`; `f(-1 + a, -1 + b) = 7 + 2a + 4b - (a² + 2b²)` |
| `formula` | We give a direction by a unit vector, an arrow whose length is one. We count the first coordinate to the east, the second to the north, and a minus means the opposite side. So the slope is two times the first coordinate plus four times the second. When the step goes to zero, the deviation from the plane plays no part. This limit is called the derivative in that direction. | 1. At "a unit vector" [միավոր վեկտորով] the arrow v on the map, thin, with a head, from the walker's place to the circle of radius 1; the step stays as the short thick piece on it.<br>2. At "We count the first coordinate" [Առաջին կոորդինատը հաշվում] v₁ and v₂ beside its two sides, the vector and its length on the right.<br>3. At "So the slope is" [Ուրեմն թեքությունը] the step is t·v: its legs are tv₁ and tv₂; the quotient, first line; 2v₁ + 4v₂ is framed.<br>4. At "goes to zero" [ձգտում է զրոյի] the thick step on the map and on the ground shrinks to a point, **v keeps its length**; the last term becomes pale.<br>5. At "This limit is called" [Այս սահմանը կոչվում է] the definition, with t → 0 from both sides, and its value; it stays until `turn`. | `v = (v₁, v₂)`, `abs(v) = √(v₁² + v₂²) = 1`; `(f(P₀ + tv) - f(P₀))/t = 2v₁ + 4v₂ - t(v₁² + 2v₂²)`, `t ≠ 0`; `∂f/∂v(P₀) = lim (f(P₀ + tv) - f(P₀))/t = 2v₁ + 4v₂`, `t → 0` |
| `compute_ask` | Now let us take a direction between the north and the north-east: three fifths to the east, four fifths to the north. What is the slope in this direction? Pause the video and compute. | 1. At "a direction between" [մի ուղղություն հյուսիսի] the arrow v turns into the arc of option c and rests there; the arrows of a and b stay MUTED on the map.<br>2. At "three fifths" [երեք հինգերորդ] its coordinates, then the check of its length.<br>3. At "What is the slope" [Որքա՞ն է թեքությունն] 'the slope in the direction v = ?'; the formula pulses. **No slope arrow.**<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `v = (3/5, 4/5)`, `9/25 + 16/25 = 1` |
| `compute_answer` | Twenty-two fifths, that is, four point four. This is steeper than to the north. And to the top? The vector one, one looks there. The sum is six, but the length of the vector is not one but root two. Let us divide: about four point two four is left. So the first two options are not right. The third still has to be checked. | 1. At "Twenty-two fifths" [Քսաներկու հինգերորդ] the calculation; the ORANGE slope arrow above v.<br>2. At "steeper than to the north" [ավելի կտրուկ է, քան] 4,4 > 4; an INK cross at a.<br>3. At "The vector one, one" [Այնտեղ է նայում] the vector w on the map: it sticks out of the circle; its coordinates beside it.<br>4. At "The sum is six" [Գումարը վեց է] the sum, at "root two" [արմատ երկու] its length.<br>5. At "Let us divide" [Բաժանենք] w shrinks to the circle, the quotient, a slope arrow above it.<br>6. At "the first two options" [առաջին երկու տարբերակը] a cross at b as well; at "still has to be checked" [դեռ պետք է ստուգել] a '?' at c, the arc on the map pulses. | `2·(3/5) + 4·(4/5) = 22/5 = 4,4`; `4,4 > 4`; `w = (1, 1): 2 + 4 = 6`, `abs(w) = √2`; `6/√2 = 3√2 ≈ 4,24 < 4,4` |
| `largest_ask` | From the two slopes let us make a vector: two, four. Our sum is the scalar product of this vector and the arrow. The length of the arrow is one, so the slope is the length of the vector multiplied by the cosine of the angle between them. What is the largest value of the slope, without rounding? Pause the video and compute. | Calculations and the three options go.<br>1. At "let us make a vector" [կազմենք վեկտոր] the vector g with 2 and 4 out of the two partial derivatives. **It is not drawn on the map yet.**<br>2. At "the scalar product" [սկալյար արտադրյալն է] the sum as (g, v).<br>3. At "The length of the arrow" [Սլաքի երկարությունը] the product of the lengths and the cosine; the length of v is struck out; at "the cosine of the angle" [անկյան կոսինուսով] a small separate sketch: two arrows from one point with the angle φ between them.<br>4. At "the largest value" [ամենամեծ արժեքը] only one line stays bright, abs(g)·cos φ, under it 'the largest slope = ?', 'without rounding'.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. abs(g) stands there as a letter, without its value. | `g = (2, 4)`; `∂f/∂v(P₀) = 2v₁ + 4v₂ = (g, v)`; `(g, v) = abs(g)·abs(v)·cos φ = abs(g)·cos φ` |
| `gradient` | Root twenty: about four point four seven. The cosine is at most one, and that only when the arrow has the same direction as our vector. This vector is called the gradient. On the map it shows the direction of the steepest climb, and the largest slope is the length of the gradient. The arrow is between the north and the north-east: the third option is right. | 1. At "Root twenty" [Արմատ քսան] the length of g.<br>2. At "The cosine is at most one" [Կոսինուսն ամենաշատը] the bound; g is drawn on the map for the first time, ORANGE, note '1 : 3'; at "only when the arrow" [միայն երբ սլաքը] v turns from (3/5, 4/5) onto it, the slope arrow goes with it, the live number runs from 4,4 to its largest value and stops.<br>3. At "is called the gradient" [կոչվում է գրադիենտ] name and sign, with the numbers of P₀.<br>4. At "the largest slope is the length" [ամենամեծ թեքությունը գրադիենտի] the ORANGE arrow on the map pulses, then the slope arrow with its number.<br>5. At "between the north" [Սլաքը հյուսիսի] the arc of option c on the map with the arrow inside it; the three options come back with their marks, at "the third option" [երրորդ տարբերակը] the check at c. | `abs(g) = √(2² + 4²) = √20 ≈ 4,47`; `cos φ ≤ 1`, `cos φ = 1: φ = 0°`; `grad f(P₀) = (f'_x(P₀), f'_y(P₀)) = (2, 4)`; `4 < 3√2 < 4,4 < √20` |
| `zero_ask` | The walker is tired and now wants neither to climb nor to go down. In which direction is the slope at this point zero? Find the coordinates of such a vector; here its length does not matter. Pause the video and compute. | 1. At "The walker is tired" [Ճանապարհորդը հոգնել է] slope arrow, v, arc and options go; the gradient stays on the map.<br>2. At "In which direction" [Ո՞ր ուղղությամբ] the slope along a vector w of any length, '= 0'.<br>3. At "Find the coordinates" [Գտեք այդպիսի] an empty vector w = ( ? ; ? ).<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. No angle, no line, no graph. | `(g, w)/abs(w) = 0`, `g = (2, 4)`, `w ≠ (0, 0)` |
| `turn` | For example two and minus one: four minus four is zero. The other right answers lie on this line too. The line is perpendicular to the gradient. Now let us make one full turn with the arrow. In the direction of the gradient the climb is steepest, in the perpendicular position the slope is zero, on the opposite side it is the descent that is steepest, then it is zero again. The slope draws the graph of a cosine. | **High point: one full turn, about 14 s.**<br>1. At "two and minus one" [երկու և մինուս մեկ] the vector on the map, INK, and the sum.<br>2. At "The other right answers" [Մյուս ճիշտ պատասխաններն] the whole line through the walker's place, to both sides, all answers as one formula.<br>3. At "is perpendicular" [ուղղահայաց է] the right angle between line and gradient.<br>4. At "let us make one full turn" [սլաքով մեկ լրիվ պտույտ] the axes of the graph at the right: θ from 0° to 360°, 'θ: the turn from the gradient'; v lies on the gradient again, the slope arrow above it.<br>5. At "In the direction of the gradient" [Գրադիենտի ուղղությամբ] the turn starts at θ = 0°, counter-clockwise; the slope arrow turns with it, **the graph is always drawn exactly up to the angle of the arrow,** the live number runs.<br>6. At "in the perpendicular position" [ուղղահայաց դիրքում] 90°: the slope arrow is level and INK, then RED.<br>7. At "on the opposite side" [հակառակ կողմում] 180°, the lowest point; at "zero again" [նորից զրո է] 270°, INK, then ORANGE.<br>8. At "the graph of a cosine" [կոսինուսի գրաֆիկ] 360°, the graph is complete and pulses. **hold 0,5 s** | `2·2 + 4·(-1) = 0`; `w = (2s, -s), s ≠ 0`; `∂f/∂v(P₀) = √20·cos θ`; `θ = 0°: √20`, `θ = 90°: 0`, `θ = 180°: -√20`, `θ = 270°: 0`, `θ = 360°: √20` |
| `level` | The fog lifts, and the whole hill can be seen. Let us look from above, as on a map. The points of the same height form a level line. The walker's line is an ellipse. Going along this line the height stays seven, so in the direction of the tangent the slope is zero. This is the direction you found: the gradient is perpendicular to the level line. | 1. At "The fog lifts" [Մառախուղը ցրվում է] the picture dissolves (0,5 s) into the hill in M, large in the middle of the screen, in fog: first the piece at the walker's place, the BLUE net grows from there over the whole hill while the fog goes; the top gets its name.<br>2. At "look from above" [Նայենք վերևից] **camera M to T,** the hill moves to the left, the heights sink into the map.<br>3. At "of the same height" [Նույն բարձրության կետերը] the MUTED level lines with their heights, one for each unit of height; the net goes; right 'level line' with its formula.<br>4. At "is an ellipse" [էլիպս է] the walker's line becomes INK, its equation at the right.<br>5. At "Going along this line" [Այս գծով գնալիս] the walker's dot goes a piece along the line and back; right the line as a path γ, its height as a function of s is constant, so its derivative is 0.<br>6. At "the tangent" [շոշափողի ուղղությամբ] the tangent at P₀; at "you found" [ձեր գտած ուղղությունն է] on it the vector of `turn`.<br>7. At "is perpendicular" [գրադիենտն ուղղահայաց է] the ORANGE gradient, note '1 : 5', and the right angle. | `f(x, y) = c`; `c = 3, 4, ..., 9`; `c = 7: x² + 2y² = 3`; `γ(0) = P₀, f(γ(s)) = 7`; `0 = (f∘γ)'(0) = (grad f(P₀), γ'(0))` |
| `map` | At the other points it is the same. If the hill were round, the lines would be circles, and at every point except the top the gradient would look at the top. But our hill is stretched, and the straight line of the gradient passes beside the top. The gradient speaks about one point only: at another point it is different. | Camera T rests.<br>1. At "At the other points" [Մյուս կետերում] gradients at four more points on two level lines, each with its right angle; **none at (-2, -1) or at a mirror image of it.**<br>2. At "were round" [կլոր լիներ] a small second map at the right: circles, six arrows, all straight to the middle, with its function; '(x, y) ≠ (0, 0)'.<br>3. At "is stretched" [ձգված է] the second map gets pale; at "passes beside the top" [անցնում է գագաթի կողքով] the gradient at P₀ is prolonged as a dashed **straight** line, it passes the top at the side.<br>4. At "at another point" [ուրիշ կետում] the arrows at the other points pulse one after the other. **Nothing moves along the arrows, no path.** **hold 0,5 s** | `10 - x² - y²: grad = -2·(x, y)` |
| `slip_ask` | Now let us check my friend's claim. Here is another function: the numerator is x times y, the denominator x squared plus y squared, and at the origin the value is zero. My friend says: there both partial derivatives are zero, so in all directions the slope is zero. Compute the values on the line where y equals x. Is my friend right? Pause the video and compute. | 1. At "check my friend's claim" [ստուգենք ընկերոջս պնդումը] everything goes, the heading 'My friend's claim'.<br>2. At "Here is another function" [Ահա ուրիշ ֆունկցիա] left a new map in M with empty axes; right the function; at "at the origin" [սկզբնակետում արժեքը] the value there, the walker's dot at height 0.<br>3. At "My friend says" [Նա ասում է] on both axes INK lines at height 0, right the two derivatives; at "so in all directions" [ուրեմն բոլոր ուղղություններով] the claim in quotation marks.<br>4. At "Compute the values" [Հաշվեք արժեքներն] the line y = x on the map, INK, and `h(x, x) = ?`, x ≠ 0.<br>5. At "Is my friend right" [Ճի՞շտ է ընկերս] the question under the claim.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. **No surface, and nothing about a condition.** | `h(x, y) = xy/(x² + y²)`, `h(0, 0) = 0`; `h(x, 0) = 0`, `h(0, y) = 0`; `h'_x(0, 0) = h'_y(0, 0) = 0`; `h(x, x) = ?`, `x ≠ 0` |
| `slip_answer` | My friend is not right. On this line the value is one half, but at the origin itself zero. However small the step is, the height changes by one half, and in this direction the derivative does not exist. The partial derivatives look only in the direction of the two axes, and that is not enough. | 1. At "is not right" [Ընկերս ճիշտ չէ] an INK cross at the claim.<br>2. At "the value is one half" [արժեքը մեկ երկրորդ է] the calculation; over the line y = x two RED straight pieces at the height 1/2 with a hole over the origin; at "at the origin itself" [հենց սկզբնակետում] the walker's dot at height 0 pulses.<br>3. At "However small" [Որքան էլ փոքր] a second dot on the RED line comes nearer to the hole, the step gets shorter, the gap 1/2 does not; the quotient at the right, 'for t > 0 already'; at "does not exist" [ածանցյալ գոյություն չունի] its limit.<br>4. At "The partial derivatives look" [Մասնակի ածանցյալները նայում] the BLUE surface comes in between the lines, the two axes at height 0 light up. | `h(x, x) = x²/(2x²) = 1/2`, `x ≠ 0`; `v = (1, 1)/√2: (h(tv) - h(0, 0))/t = 1/(2t)`; `t → 0+: 1/(2t) → +∞` |
| `theorem` | But if the function is differentiable at the point, the formula is right in any direction. Differentiable means: under the microscope the surface approaches the tangent plane. And if the gradient is zero, as at the top, the slope is zero in all directions, and no direction stands out. | The card takes the right column, row by row.<br>1. At "is differentiable at the point" [կետում դիֆերենցելի է] the frame, 'Theorem 1.6', first row 'if f is differentiable at P₀'; left the walker's piece of ground in M again (dissolve, 0,5 s).<br>2. At "the formula is right" [բանաձևը ճիշտ է] the formula with 'then'.<br>3. At "under the microscope" [մանրադիտակի տակ] the piece settles on its plane once more; right why: the quotient with its rest.<br>4. At "if the gradient is zero" [եթե գրադիենտը զրո է] the piece dissolves (0,4 s) into the curved top of the hill with its level tangent plane; the last row, and a level INK arrow goes round once; at "stands out" [չի առանձնանում] a small MUTED line 'minimum, maximum or saddle: the video on extrema'. | `∂f/∂v(P₀) = (grad f(P₀), v)`, `abs(v) = 1`; `(f(P₀ + tv) - f(P₀))/t = (grad f(P₀), v) + ε(t)`, `t → 0: ε(t) → 0`; `grad f(P₀) = (0, 0): ∂f/∂v(P₀) = 0` |
| `task_ask` | Now it is your turn. Back to our hill. This time the walker is at another point: x is minus two, y is minus one. In which direction is the climb steepest there, and what is the slope? Does this direction lead straight to the top? Pause the video and solve. | 1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "Back to our hill" [Վերադառնանք մեր բլրին] the map in T: axes with ticks, the top at the origin, the function and its two partial derivatives at the right. **No level line, no arrow.**<br>3. At "at another point" [ուրիշ կետում է] the walker's dot at P₁.<br>4. At "In which direction" [Ո՞ր ուղղությամբ] two empty places, the gradient and its length, 'without rounding'; at "Does this direction" [Արդյո՞ք այդ ուղղությունը] the second question.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `f(x, y) = 10 - x² - 2y²`, `f'_x = -2x`, `f'_y = -4y`; `P₁ = (-2, -1)`; `grad f(P₁) = ( ? ; ? )`, `abs(grad f(P₁)) = ?` |
| `task_answer` | To the north-east, but not to the top. The gradient is four, four, and the slope is root thirty-two. But from here the top is two units to the east and only one unit to the north. At the first point the north-east led to the top, but it was not the steepest. Here it is the other way round. | 1. At "To the north-east" [Դեպի հյուսիս-արևելք] the ORANGE gradient at P₁, at "not to the top" [ոչ դեպի գագաթ] prolonged as a dashed straight line that passes the top.<br>2. At "The gradient is" [Գրադիենտը չորս] the first place is filled, at "the slope is" [թեքությունը՝ արմատ] the second.<br>3. At "two units to the east" [երկու միավոր դեպի արևելք] the two legs from P₁ to the top and a MUTED arrow, beside (4, 4).<br>4. At "At the first point" [Առաջին կետում] the old place P₀ with its own gradient and its way to the top; a small table of two rows: 'north-east' at P₀ and at P₁, 'to the top', 'the steepest', with checks and crosses; at "the other way round" [Այստեղ հակառակն է] the second row. **hold 0,5 s** | `grad f(P₁) = (4, 4)`; `abs(grad f(P₁)) = √32 = 4√2 ≈ 5,66`; `(0, 0) - P₁ = (2, 1)` |
| `takeaway` | Let us sum up. If the function is differentiable at the point and the gradient is not zero, it shows the steepest climb. Perpendicular to it the slope is zero: that is the direction of the tangent of the level line. But the gradient speaks about one point only and may not look at the top. | The takeaway card; **its top line with the full conditions is there from the first frame,** line 1 as well.<br>1. At "differentiable at the point" [կետում դիֆերենցելի է] and "is not zero" [գրադիենտը զրո չէ] the two conditions light up.<br>2. At "the steepest climb" [ամենակտրուկ վերելքը] line 2 with a small picture: arrow across level lines.<br>3. At "Perpendicular to it" [Դրան ուղղահայաց] line 3, in the picture the tangent.<br>4. At "about one point only" [միայն մեկ կետի մասին] line 4, in the picture the top beside the arrow. **hold 1 s** | `grad f(P₀) ≠ (0, 0)`; `∂f/∂v(P₀) = (grad f(P₀), v) = abs(grad f(P₀))·cos φ`, `abs(v) = 1` |
| `closing` | A question to think about at home, write the answer in the comments. The walker returns to the first point and from there goes at every moment in the direction of the gradient of that moment. On what curve on the map will they reach the top? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gives way to its smaller version at the left (words of size 22), it stays to the end; on the right the closing card.<br>2. At "returns to the first point" [վերադառնում է առաջին կետ] the start; at "at every moment" [ամեն պահի] the rule: 'at every point in the direction of the gradient there', the gradient at any point.<br>3. At "On what curve" [ի՞նչ կորով] the question in full and 'Justify your answer'. **No picture: no path, no arrows, no curve.** **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `P₀ = (-1, -1)`; `grad f(x, y) = (-2x, -4y)` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds and 0,35 s after each beat (`check_numbers.py` prints
them). They are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `predict_ask` | predict | 1:00 | 1:00 | 6 s | chooses between the larger of two known slopes, the way to the top, and something between them |
| 2 | `compute_ask` | compute | 2:18 | 1:11 | 8 s | computes the slope in one direction between the two |
| 3 | `largest_ask` | compute | 3:20 | 0:54 | 7 s | finds the largest slope from the length of (2, 4) and the cosine, exactly |
| 4 | `zero_ask` | compute | 4:15 | 0:48 | 7 s | finds a vector of any length in whose direction the slope is 0 |
| 5 | `slip_ask` | check a claim | 6:13 | 1:51 | 7 s | computes the values on one line and judges a rule used without its condition |
| 6 | `task_ask` | final task | 7:30 | 1:10 | 8 s | finds gradient and slope at another point and compares the direction with that of the top |

**What each answer is used for, and the likely wrong answers:**

1. Right: c. **a** is tempting because only two slopes are known and 4 is the larger one, as if the ground knew only the two axes. **b** is the real
   mistake: "up" and "towards the top" sound the same; on a round hill they are the same (`map` says so). The verdict comes in two parts: the student's own 4,4
   at stop 2 crosses out a and b, c stays open (beating two directions does not prove where the best one is), and it is ticked in `gradient`, when the arrow
   lands inside the arc.
2. 22/5 = 4,4. Likely wrong: **22** (3 and 4 put in without the fifths: a vector of length 5), **3** (the mean of 2 and 4). Used at once against the
   options a and b. The same slip with (1, 1) gives 6 and is taken up in the answer: the arrow must have length 1.
3. √20. Likely wrong: **6** (2 + 4, both slopes at once: a vector of length √2 again), **4,4** (the largest number so far), **20** (the
   root forgotten). Used at once: the vector (2, 4) is the gradient, and v turns onto it.
4. Every (2s, -s) with s ≠ 0. Likely wrong: **(-2, -4)** (the opposite direction is the steepest descent, not level), **(-1, 2)** (swapped,
   but the wrong sign for this order: the sum is 6), **"there is none on a slope"**. Used at once: the line is perpendicular to the gradient, the full turn passes it twice, and in
   `level` it is the tangent of the level line.
5. 1/2, and the friend is not right. Likely wrong: **"1/2 on the whole line, so the slope along it is 0"** (constant, except at the one point where the
   walk starts), **"right, 2·0 and 4·0 give 0"** (the formula used without its condition). Used at once: `theorem` says when the formula is right.
6. (4, 4) and √32, to the north-east; the top lies in the direction (2, 1), so no. Likely wrong: **"yes"** (at the first point the north-east did lead to the top),
   **"the direction (2, 1), because the top is there"** (option b of stop 1 again), **"the north"** (option a). It needs the main idea, the gradient and the way to the top are two
   things, and turns stop 1 round: the same direction, there right for the top and not the steepest, here the steepest and not to the top.

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'Where is the climb steepest?' a) 'to the north' b) 'straight to the top (north-east)' c) 'between these two' |
| `slip_ask` | '«Both partial derivatives are 0, so every slope is 0»' 'Is my friend right?' |
| `task_ask` | 'grad f(P₁) = ( ? ; ? )' 'its length = ?' 'Does it lead straight to the top?' |

## Takeaway card

Top line, from the first frame: f is differentiable at P₀, grad f(P₀) ≠ (0, 0).

1. ∂f/∂v = (grad f, v) = abs(grad f)·cos φ, abs(v) = 1;
2. along the gradient: the steepest climb, its slope is abs(grad f);
3. perpendicular to it: slope 0, the tangent of the (smooth) level line;
4. it speaks about one point only and may not look at the top.

## Final task

P₁ = (-2, -1) on the same hill, height 4. The two partial derivatives are given as formulas, the student puts in the point: gradient (4, 4), slope √32 = 4√2 ≈ 5,66, to the
north-east. The top is at (2, 1) from there; comparing (4, 4) with (2, 1) is enough. In `map` no gradient is shown at this point or at (2, 1), (2, -1), (-2, 1).

## Closing question (not answered in the video)

The way of steepest climb from (-1, -1), drawn on the map. The answer for this starting point is computed in `check_numbers.py`; it is never shown
or said, and it does not stand in this file. For the build: no path anywhere in the video, and nothing ever moves along a gradient.

## Words on screen (Armenian)

They stand together at the top of `animations/scenes/ma_gradient_narrated.py` (the dictionary `W` and the lists under it). Letters and signs (f, v, w,
P₀, φ, θ, grad f) are formulas on the screen; the voice names none of them.

## Notes for the build

- The drawing layer is `scenes/ma_gradient_stage.py`; shapes, strokes, net, dots and tags are copied from `ma_saddle_stage.py` and `ma_two_vars_stage.py` (state of
  24 December). New here: a map that lies lower than the ground, arrows on the map with a third one above them, the tangent plane, level lines, an oval piece of a
  surface, a plot of the slope against θ.
- **The piece of the slope** (`hook` to `turn`, `theorem`) in units of v: the ground over p = (p₁, p₂) is 2p₁ + 4p₂ - c(p₁² + 2p₂²), where c is how much of the real map one unit shows.
  This is the quotient of `formula` with t = c, so the microscope and the limit are the same move. c runs from 0,8 to 0,08 (zoom 1 to 10). At c = 0,8 the ground bends away from the
  plane visibly, and the top, at the distance √2, lies just outside the piece.
- **The fog** (`hook`, start of `level`) is one see-through picture made of soft clouds with a clear place around the walker; many soft discs on top of each other turn violet and
  green, because 8-bit colours are rounded at every layer.
- **Between the steps of the table the picture answers the voice** (round of 24 December, 07:50: nothing stands still for long while the voice explains). No new words and no new
  numbers. `slopes`: from the top one unit west and one south to the walker, the height runs up the post. `predict_ask`: each option lights up once when it is named. `plane`: the
  tangent plane, then the two axes. `formula`: east, north, the opposite sides; the two climbs 2v₁ and 4v₂ and the slope arrow over v. `compute_answer`: the slope arrow to the
  north beside 4,4, the way to the top, the climb 6 over w, the piece of w outside the circle,
  the two ways that fell, the arc that is left. `largest_ask`: the circle of radius 1. `gradient`: the legs 2 and 4 of the root, the map, the
  slope arrow. `map`: a circle is stretched into the walker's oval, the line to the top turns onto the gradient, then only P₀ is lit, then the other points. `slip_ask`: x, y and the distance of one
  point, which turns away from y = x. `takeaway`: line by line, the tangent turns into its place.
- Old words go before new ones come to the same place (`swap` in the scene): two texts never lie on top of each other.
- **The hill** (`level`, `map`, `task_*`): the part with f ≥ 2, so its foot is itself a level line, x² + 2y² = 8. In T the heights go to 0 with the camera.
- **Gradients in `map`:** at (-1, 1) and (√3, 0) on the line 7, at (1, -√(5/2)) and (-√6, 0) on the line 4. Not at 1 : 4: the second coordinate of the gradient is -4y, so all
  tips would lie on the x axis.
- The vector (2, -1) is drawn at half its length in `turn` and in `level` (only its direction matters).
- `turn`: one angle drives v, the slope arrow, the graph and the number. The slope arrow is INK only while the slope is 0; the colour changes at 90° and 270° exactly.
- `slip_answer`: the surface is the first one of `two_vars` (heights true there); it has the value 0 at the origin here, so the walker's dot stands in the hole.
- The three videos use φ for different angles: in `saddle` it is measured from the x axis, here, as in the book's formula (1.13''), it is the angle between two vectors, at most 180°.
  The turn of the arrow has its own letter θ.

## Length

20 beats, 5578 Armenian characters. At 710 characters a minute 7:51 of voice, 43 s of pauses, 4,5 s of holds, 7 s between beats: **8:45.**

The silent draft (clips of 750 characters a minute) is 8:32 long.

**Cut against version 1:** the swing to the north and back in `gradient`; the second microscope in `slip_answer`; "where the lines are denser, the gradient is longer" with its
two lengths, and the step along the first gradient, in `map`; the slope towards the top and the spoken decimal in `task_answer`; the scalar product read out in `theorem`.

If it runs over, the first things to go: "this is the direction you found" in `level`, then "as at the top" in `theorem`.

## Changed against the brief

1. **The walker stands at (-1, -1), not at (1, 1).** The hill is symmetric, so all slopes keep their size, but the gradient is (2, 4) instead of (-2, -4): the two known
   slopes are climbs, the student computes without minus signs, and the walker stands on the side of the hill that camera M sees. The task point becomes (-2, -1).
2. **Stop 1 has concrete options:** north, straight to the top, between the two. "Something else" would be chosen by everyone who has seen such a question
   before; "one of the two axis directions" was one option for two different things.
3. **The number of stop 2 decides a and b of stop 1.** The direction (3/5, 4/5) lies between the north and the north-east, and 4,4 beats both 4 and 4,24.
4. **One more stop,** the largest slope (stop 3). It makes the student meet the 6 = 2 + 4, the most tempting wrong number, and without it more than two minutes would lie between stops 2 and 4.
5. **The full turn comes after the stop about slope 0,** not before: a turning arrow with its graph would show the zero first.
6. **The angle is the one between arrow and gradient** (as in the book), so the graph is a plain cosine that starts at its highest point; cos t and sin t for the direction are not needed.
7. **The condition comes after the claim.** For our hill the formula follows from an exact calculation, no theorem is needed; the claim then shows that partial derivatives alone
   are not enough, and `theorem` says when the formula is right.
8. **The final task** has its point in the contrast with stop 1.
9. New in `map`: the round hill, where the tempting answer is right.
10. New in `theorem`: gradient zero, the door to `saddle/`.
