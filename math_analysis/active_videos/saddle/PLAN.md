# Up on all four sides: is it a minimum? (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_saddle.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding.
What differs from the brief is listed at the end. `check_numbers.py` recomputes everything in the last column, looks up
every anchor in both languages and measures the stops, the holds, the big moves and the length. In this file abs(k) stands for the
modulus, because a bar would break the table; on screen it is the usual two bars.

**Working title:** «Չորս կողմում վերելք է. ուրեմն մինիմո՞ւմ է» (Up on all four sides: is it a minimum?), second line «Երկու փոփոխականի
ֆունկցիայի էքստրեմումը» (extremum of a function of two variables). A title that says "and still no minimum" would answer stop 1.

**After the video the student can:**

1. say why going up along both axes does not make a minimum, and find the direction that goes down;
2. read a surface near a point through its sections: value = square of the distance times a coefficient of the direction;
3. decide with a₁₁, a₁₂, a₂₂ between minimum, maximum and no extremum, and say why the small rest does not change the answer;
4. say what the rule does not decide (determinant 0) and that a minimum speaks only about near points.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 8.4.1-8.4.2 (PDF pages 251-254): definition of a minimum point with ≥, theorem
4.1 (first derivatives 0), formula (4.4) (the increment in polar form), theorem 4.2 and its proof by completing the square. The
book has no figure here. The family x² + bxy + y², the friend's slip and the tasks are ours.

**One thread:** one section that turns. It draws the saddle, it gives the coefficient, it lies flat at b = 2, and completing the square
names a direction in which only one of two squares is left. This is the sequel of `two_vars/`, where a line turned round the origin.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the surface: net and thin skin, see-through |
| ORANGE | a section that goes up, and the coefficient k where it is positive |
| RED | a section that goes down, and the coefficient where it is negative; the points found below the origin |
| INK | the walker (dot with a soft glow), a section while it lies flat (k = 0), formulas, the number b and its slider, cards, checks and crosses |
| MUTED | floor, axes, the turning vertical plane, angles, ticks |

## Fixed places on the screen

- **Left:** the picture, origin of the plane at about (-2,9; -0,4), the floor disc always 2,6 units wide on each side. It shows the plane up to
  the distance 1,5 (`square_answer`: 2; x⁴: 1,4; the task: 0,8, the second point a little higher on the screen); a surface of degree 2 looks the same at any of these sizes, so nothing
  jumps. **Heights are drawn at about 0,28 of their size,** otherwise the saddle is a needle; there is no axis of heights.
- **Right, top:** the function. Under it the working lines, one under the other.
- **Right, middle:** the slider of b (`family_ask`, `bend`); below it the graph of the coefficient k against the angle, from 0° to
  180° (`coefficient`, `bend`, `slip_answer`), always in the same place and the same scale.
- **Right column, low: the pause sign with its ring** on the right of it, the same place and look as in all videos of the series.
- **Bottom line:** one short caption, usually empty.

## Camera

| name | phi, theta | used for |
|------|-----------|----------|
| C | 62, -100 | everything: the section over y = -x is seen from its side, so one can see it open, lie flat and turn over |
| M | 56, -68 | the view of `two_vars`; from here the finished surface looks like a saddle |

**One move in the whole video:** C to M at the end of `turn`, 2,5 s, when nothing else moves. Back to C with the dissolve at the start of
`family_ask`. In all other beats the camera rests. Checked with a throwaway numpy projection (same formulas as `View`): in C the
lowest section reads as a curve for b = 0, 1, 2, 3, and every surface of the video stays inside the left part (`check_numbers.py`).

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below). **hold n s** is silence
after the last word of the beat; every hold is counted in the length, and 0,35 s after each beat. At a stop the pause sign comes
with its words, **the ring starts after the last syllable and runs for the full pause,** and the card stands still until it is empty.

<!-- beats:ma_saddle -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | It is night. A walker stands among the hills. To the east the ground rises, to the west too. To the north it rises, to the south too. The rest is in the dark. Can the walker be sure that there is no lower place nearby? | Camera C, the picture in the middle of the screen under the title. No surface.<br>1. At "It is night" [Գիշեր է] the floor and its two axes, very pale; the walker as an INK dot with a soft glow in the middle.<br>2. At "To the east" [Դեպի արևելք] a short ORANGE piece of ground (r ≤ 0,8) grows from the walker along the x axis and rises, at "to the west" [դեպի արևմուտք] the opposite one, at "To the north" [Դեպի հյուսիս] and "to the south" [դեպի հարավ] the two along the y axis.<br>3. At "The rest" [Մնացածը] an INK '?' in each of the four empty quarters.<br>4. At "Can the walker be sure" [Կարո՞ղ է նա] the caption 'Is there no lower place nearby?'. | none |
| `cross` | Let us write the height as a function: x squared, plus three x y, plus y squared. The walker is at the origin, at height zero. On the x axis x squared is left, on the y axis y squared. Both curves are parabolas with their arms up. | 1. At "the height as a function" [Բարձրությունը գրենք] question marks, title and caption go, the picture slides to its place at the left, the axes get their names x and y.<br>2. At "x squared, plus" [իքս քառակուսի, գումարած] the function at the top right, term by term with the voice.<br>3. At "at the origin" [սկզբնակետում է] rings run out from the walker, the value 0 on the right.<br>4. At "On the x axis" [Իքսերի առանցքի վրա] the piece along the x axis grows to the rim, first row; at "on the y axis" [իգրեկների առանցքի վրա] the other one, second row.<br>5. At "their arms up" [ճյուղերը դեպի վեր] both ORANGE curves pulse. **Nothing else of the surface is shown: only what has been walked is known.** | `f(x, y) = x² + 3xy + y²`; `f(0, 0) = 0`; `y = 0: f = x²`, `x = 0: f = y²` |
| `predict_ask` | Let us compare the origin with the other points. First option: there is no lower point anywhere. Second: there is none nearby, but far away there is one. Third: there are lower points as near to the origin as you like. Pause the video and choose. | 1. At "compare the origin" [Սկզբնակետը համեմատենք] the question card 'Is there a point lower than the origin?'; the function stays above it.<br>2. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>3. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | none new |
| `find_ask` | Let us check your choice by calculation. Is there a point where the function is negative? The squares are never negative, so only the product can help. Take x as one, choose y yourself and compute the value. Pause the video and compute. | The answer to the first question is not given yet: the card shrinks to its three lines and stays, without a mark.<br>1. At "Is there a point" [Գոյություն ունի՞ կետ] the question `f(x, y) < 0 ?`.<br>2. At "The squares" [Քառակուսիները] the two squares pulse, at "only the product" [միայն արտադրյալը] the term 3xy gets a frame.<br>3. At "Take x as one" [Իքսը վերցրեք մեկ] the value for x = 1 with your y.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. In the picture nothing is marked. | `f(x, y) < 0 ?`; `x² ≥ 0`, `y² ≥ 0`; `f(1, y) = 1 + 3y + y²` |
| `find_answer` | Yes. For example, when y is minus one: one minus three plus one is minus one. Let us bring this point, or the one you found, closer to the origin: if we multiply the coordinates by a positive number t, the value is multiplied by t squared, and the sign does not change. So the third is right, and the origin is not a minimum point. | 1. At "when y is minus one" [երբ իգրեկը մինուս մեկ է] on the floor the point (1, -1) with a post downwards to a RED dot; at "one minus three" [մեկ հանած երեք] the sum with its value; an INK cross at a.<br>2. At "closer to the origin" [մոտեցնենք սկզբնակետին] the RED dot goes along its way towards the walker and leaves the RED section behind it, on both sides of the origin; it stops short of the origin (t = 1/5).<br>3. At "by t squared" [տե քառակուսով] the general line, `0 < t < 1`, 'the same with your point'.<br>4. At "the third is right" [ճիշտ է երրորդը] a check at c, a cross at b.<br>5. At "not a minimum point" [մինիմումի կետ չէ] the definition, 'for every point P of some disc around P₀', and it fails here: in every disc there is f < 0. It stays on the screen until the third sentence of `turn`. | `f(1, -1) = 1 - 3 + 1 = -1`; `f(tx, ty) = t²·f(x, y)`, `0 < t < 1`; `∃δ > 0: f(P) ≥ f(P₀)` for every `P ∈ B(P₀, δ)` |
| `turn` | Let us turn on the light. Take a vertical plane through the origin and turn it. Let us call the curve in which it meets the surface a section. On the x axis the section goes up. It becomes steep, then gentle again, and we reach the y axis. And now it opens, lies down and turns over. The point you found is in this part. Then it lies down again and rises. We have got a saddle, and the origin is called a saddle point. | **High point 1: one half turn, about 17 s.** The card and the RED section go; right only the function and the angle φ as a running number.<br>1. At "a vertical plane" [ուղղաձիգ հարթություն] a see-through MUTED plane stands over the x axis.<br>2. At "a section" [հատույթ] the ORANGE curve in it pulses and gets its name; at the right the same section seen from the front, in its own plane, so its shape is never foreshortened.<br>3. At "It becomes steep" [Կտրուկ է դառնում] the plane starts to turn; **the BLUE net is always exactly where the section has already been,** on both sides of the origin. Steepest at 45°.<br>4. At "we reach the y axis" [հասնում ենք իգրեկների] it comes to the y axis; at "And now it opens" [Իսկ հիմա բացվում] it passes 90°.<br>5. At "lies down" [պառկում] the section is a straight line at height 0 and INK, at about 110,9°; at "turns over" [շրջվում վար] it becomes RED.<br>6. At "The point you found" [Ձեր գտած կետն] it passes 135°; the two parts of the floor between the flat directions are pale RED, the point (1, -1) and the one opposite are back.<br>7. At "lies down again" [նորից պառկում է] about 159,1°, INK, then ORANGE; at "We have got a saddle" [Ստացվեց թամբ] it is at 180°, the surface is complete, the plane fades, **camera C to M**.<br>8. At "a saddle point" [կոչվում է թամբի կետ] the word at the walker. **hold 0,5 s** | `φ = 0°`, `φ = 45°`, `φ = 90°`, `φ ≈ 110,9°`, `φ = 135°`, `φ ≈ 159,1°`, `φ = 180°` |
| `coefficient` | The value is the square of the distance from the origin, multiplied by a coefficient that depends only on the direction. It is one plus one and a half times the sine of the double angle. Where the coefficient is positive the section goes up, where it is negative, down. On both axes it is one: that is why the axes did not show the saddle. | Camera M rests.<br>1. At "The value is" [Արժեքը] on the floor a point with its distance r and its angle φ; right `x = r cos φ`, `y = r sin φ`.<br>2. At "the square of the distance" [հեռավորության քառակուսին] the value as r² times k, at "a coefficient" [մի գործակցով] k is framed.<br>3. At "one plus" [մեկ գումարած] the line with the sines.<br>4. At "Where the coefficient" [Որտեղ գործակիցը] the section makes the same half turn again, evenly, and the graph of k is drawn at the same angle: ORANGE above 0, RED below.<br>5. At "On both axes" [Երկու առանցքի վրա] the points at 0° and 90° on the graph, both at 1; at "that is why" [ահա թե ինչու] the half turn is finished, the third point at 180°. | `f = r²·k(φ)`; `k(φ) = cos²φ + 3 cos φ sin φ + sin²φ = 1 + (3/2)·sin 2φ`; `k(0°) = 1`, `k(45°) = 5/2`, `k(90°) = 1`, `k(135°) = -1/2` |
| `family_ask` | When is the minimum lost? In place of three let us put a number b that grows from zero. At the beginning the surface is a round bowl, and the origin is a minimum point. After that, at the same distance, the lowest points are always on this line: y equals minus x. Substitute and find after which value of b the origin will no longer be a minimum point. Pause the video and compute. | 1. At "When is the minimum lost" [Ե՞րբ է կորչում] the picture dissolves (0,8 s) into camera C, the graph of k goes.<br>2. At "a number b" [բե թիվ] in the function the 3 becomes b; under it the slider from 0 to 3, the knob at 0.<br>3. At "a round bowl" [կլոր թաս] the BLUE bowl of b = 0.<br>4. At "at the same distance" [նույն հեռավորության վրա] the coefficient for the family, its sine smallest at 135°; a MUTED circle on the floor (one distance r) and the line y = -x. **No section on the bowl, the knob stays at 0.**<br>5. At "Substitute" [Տեղադրեք] `f(x, -x) = ?`, under it 'minimum point up to b = ?'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. | `f(x, y) = x² + bxy + y²`, `b ≥ 0`; `b = 0: f = x² + y²`; `k(φ) = 1 + (b/2)·sin 2φ`; `sin(2·135°) = -1`; `y = -x` |
| `bend` | After two. On this line the value is two minus b, multiplied by x squared. Look: b grows, and the lowest section opens. At one it still goes up. At two it lies down: the whole line is at height zero, but there is still no lower point. And after that the section turns down. The bowl has become a saddle. | **High point 2: b runs from 0 to 3 while the surface bends.** The camera rests.<br>1. At "After two" [Երկուսից հետո] a ring at 2 on the slider.<br>2. At "On this line" [Այս ուղղի վրա] the line of the calculation; over y = -x the ORANGE section glows on the bowl; right below, the graph of k, still flat at 1.<br>3. At "Look: b grows" [Նայեք՝ բե-ն աճում է] the knob starts; bowl, section and the wave of k follow it. At "At one" [Մեկի դեպքում] it rests at 1; x², y² and bxy pulse: two squares against one product. Then it goes on.<br>4. At "At two" [Երկուսի դեպքում] the section is a straight line, INK, and the bowl is a trough; at "no lower point" [ավելի ցածր կետ դեռ չկա] the perfect square.<br>5. At "And after that" [Իսկ հետո] the knob goes on, the section turns RED and down, the lowest point of the wave of k sinks below 0.<br>6. At "a saddle" [դարձավ թամբ] the knob is at 3; the result in words, minimum up to 2, saddle point after it. **hold 1,5 s** | `f(x, -x) = x² - bx² + x² = (2 - b)x²`; `k(135°) = 1 - b/2`; `b = 1: k(135°) = 1/2`, `b = 2: f = (x + y)² ≥ 0`, `b = 3: k(135°) = -1/2` |
| `general` | And with another function? At a minimum point the first partial derivatives are zero. But at our saddle point they are zero too: the condition is necessary, but not sufficient. Near such a point the increment of the function is again the square of the distance, multiplied by a coefficient, and a very small rest. The coefficient is made of the second derivatives: a one one, a one two, a two two. | The saddle stays on the left; slider and graph go.<br>1. At "And with another function" [Իսկ ուրիշ ֆունկցիայի] the setup of the book: 'P₀ an inner point, f differentiable near P₀ and twice differentiable at P₀'.<br>2. At "the first partial derivatives" [առաջին կարգի մասնակի] 'P₀ a minimum point' ⇒ both derivatives 0.<br>3. At "at our saddle point" [Բայց մեր թամբի կետում] the two derivatives of our function, both 0 at the origin; at "not sufficient" [բավարար չէ] the same line read backwards with a crossed arrow.<br>4. At "the increment" [ֆունկցիայի աճը] on the floor the horizontal distance r from P₀ to P; right the increment; at "a very small rest" [շատ փոքր մնացորդ] the ε gets a frame.<br>5. At "the second derivatives" [երկրորդ ածանցյալներից] an empty row of three places, at "a one one" [ա մեկ մեկ] the three second derivatives one by one, with the numbers of our family. **hold 0,5 s** | `f'_x(P₀) = f'_y(P₀) = 0`; `f'_x = 2x + 3y`, `f'_y = 3x + 2y`; `Δf = f(P) - f(P₀) = r²·(k(φ) + ε)`, `r → 0: ε → 0`; `r = √(Δx² + Δy²)`; `a₁₁ = f''_xx(P₀)`, `a₁₂ = f''_xy(P₀)`, `a₂₂ = f''_yy(P₀)` |
| `square_ask` | What does the sign of the coefficient depend on? Let us return to our saddle and complete the square. The function is the square of the sum of x and one and a half y, minus five quarters of y squared. Choose a point different from the origin where the first square is zero. What sign does the value have there? Pause the video and compute. | 1. At "the sign of the coefficient" [գործակցի նշանը] the lines of `general` go, the question 'the sign of k(φ)?' stays.<br>2. At "to our saddle" [մեր թամբին] the function with b = 3.<br>3. At "The function is the square" [Ֆունկցիան իքսի] the completed square, at "minus five quarters" [հանած հինգ քառորդ] its second term.<br>4. At "Choose a point" [Ընտրեք սկզբնակետից] a row with empty places for x and y, `(x, y) ≠ (0, 0)`; at "the first square is zero" [առաջին քառակուսին զրո է] the first square is framed, `= 0` beside it.<br>5. At "What sign" [Ի՞նչ նշան] the question 'f > 0 or f < 0 ?'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. No direction is marked. | `f = (x + (3/2)y)² - (5/4)y²` |
| `square_answer` | Negative. For example one and a half and minus one: the first square is zero, and minus five quarters is left. At your point, too, the sign is the same. In general, too, two squares come out, and the sign of the second one depends on one number: a one one times a two two, minus the square of a one two. It is called the determinant, and here it really does determine. | 1. At "Negative" [Բացասական] `f < 0`; in the picture the line x = -(3/2)y on the floor and its RED section.<br>2. At "one and a half and minus one" [մեկուկես և մինուս մեկ] the row is filled, the RED dot at this point.<br>3. At "minus five quarters is left" [մնում է մինուս հինգ քառորդ] the calculation; at "the sign is the same" [նշանը նույնն է] every point of this line.<br>4. At "In general" [Ընդհանուր դեպքում] the coefficient in full; at "two squares come out" [ստացվում է երկու քառակուսի] the same, multiplied by 2a₁₁, for a₁₁ ≠ 0, with an empty frame in the place of the coefficient of sin²φ.<br>5. At "a one one times" [ա մեկ մեկ անգամ] the frame is filled, a₁₁a₂₂ - a₁₂²; at "the determinant" [կոչվում է որոշիչ] this gets its name and its letter D.<br>6. At "it really does determine" [իսկապես որոշում է] what is left when the first square is 0. | `(3/2) + (3/2)·(-1) = 0`; `f(3/2, -1) = -5/4`; `x = -(3/2)y, y ≠ 0: f = -(5/4)y² < 0`; `2k(φ) = a₁₁cos²φ + 2a₁₂cos φ sin φ + a₂₂sin²φ`; `2a₁₁·k(φ) = (a₁₁cos φ + a₁₂sin φ)² + D·sin²φ`; `D = a₁₁a₂₂ - a₁₂²`; `a₁₁cos φ + a₁₂sin φ = 0: k(φ) = D·sin²φ/(2a₁₁)` |
| `rule` | Here is the rule. If the determinant is positive, the coefficient does not become zero in any direction, and near the point the small rest does not change its sign. If a one one is positive, it is a minimum, if it is negative, a maximum. If the determinant is negative, one section goes up, another goes down, and there is no extremum. In our example the determinant is four minus b squared. | The rule card takes the right column, row by row; left the bowl of b = 1.<br>1. At "Here is the rule" [Ահա կանոնը] the frame, 'Theorem 4.2', with the full conditions, they stay: 'f differentiable near P₀, twice differentiable at P₀', first derivatives 0.<br>2. At "the determinant is positive" [որոշիչը դրական է] `D > 0`; at "does not become zero" [ոչ մի ուղղությամբ զրո] the smallest abs(k) over all directions is a positive number m; at "near the point" [կետի մոտ փոքր] the second line: closer than some δ the rest is below m.<br>3. At "a minimum" [մինիմում է] the row with a₁₁ > 0, at "a maximum" [մաքսիմում] the row with a₁₁ < 0; the bowl turns upside down and back.<br>4. At "the determinant is negative" [որոշիչը բացասական է] `D < 0` 'no extremum: a saddle point', left the saddle with an ORANGE section along x and a RED one where the first square is 0; the two values of k; MUTED: the same for a₁₁ = 0.<br>5. At "In our example" [Մեր օրինակում] under the picture the determinant of the family, the surface goes to b = 2, the trough; the last row of the card, `D = 0`, stays empty. **hold 0,5 s** | `m = min abs(k(φ)) > 0`; `0 < r < δ: abs(ε) < m`; `D < 0: k(0) = a₁₁/2`, `k = D·sin²φ/(2a₁₁)`; `a₁₁ = 0: a₁₂ ≠ 0, directions (1, t) and (1, -t)`; `a₁₁ = 2, a₁₂ = b, a₂₂ = 2: D = 4 - b²`; `b = 2: D = 0` |
| `slip_ask` | And what can one say when the determinant is zero? My friend says: if b is two, the function is the square of the sum of x and y, it is never negative, so with a zero determinant there is always a minimum. Let us add x to the fourth to this square, and then subtract it: the determinant is zero again. What will be left in the two cases if y is minus x, and is my friend right? Pause the video and compute. | 1. At "when the determinant is zero" [երբ որոշիչը զրո է] the empty row of the card pulses, then the card goes; left the trough of b = 2.<br>2. At "My friend says" [Ընկերս ասում է] the claim in quotation marks, '«D = 0: always a minimum»', over it the square.<br>3. At "Let us add" [Այդ քառակուսուն գումարենք] the function g, at "subtract it" [հանենք այն] the function h.<br>4. At "the determinant is zero again" [որոշիչը դարձյալ զրո է] under both the same second derivatives at the origin.<br>5. At "What will be left" [Ի՞նչ կմնա] `g(x, -x) = ?` and `h(x, -x) = ?`.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. **Neither surface is shown.** | `b = 2: f = (x + y)² ≥ 0`; `g = (x + y)² + x⁴`, `h = (x + y)² - x⁴`; `(0, 0): a₁₁ = a₁₂ = a₂₂ = 2, D = 0` |
| `slip_answer` | Not right. The square disappears. In the first case x to the fourth is left: the function is not negative anywhere, and it is a minimum. In the second case, minus x to the fourth, and there is no minimum. When the determinant is zero, in at least one direction the coefficient is zero, and on that line the sign is given by the small rest. | Camera C rests.<br>1. At "Not right" [Ճիշտ չէ] an INK cross at the claim; at "The square disappears" [Քառակուսին անհետանում է] the row 'y = -x: (x + y)² = 0'.<br>2. At "x to the fourth is left" [մնում է իքսի չորրորդ աստիճանը] the first value; the INK line in the trough bends up and becomes ORANGE, the surface goes with it.<br>3. At "not negative anywhere" [ոչ մի տեղ բացասական չէ] g ≥ 0 beside it.<br>4. At "In the second case" [Երկրորդ դեպքում] the surface dissolves (0,8 s) into that of h; plane, axes and line stay: at "minus x to the fourth" [մինուս իքսի չորրորդ աստիճանը] the section is RED and bends down, the second value pulses.<br>5. At "in at least one direction" [առնվազն մի ուղղությամբ] the graph of k for b = 2, it touches 0 at 135°.<br>6. At "the sign is given" [նշանը տալիս է] the increment on this line; the verdict 'D = 0: the rule does not decide'. | `g(x, -x) = x⁴`, `h(x, -x) = -x⁴ < 0`, `x ≠ 0`; `g ≥ 0 = g(0, 0)`; `b = 2: k(135°) = 0`; `Δf = r²·(0 + ε)` |
| `task_example` | Now let us take x cubed minus three x plus y squared. The first derivatives are zero at two points: y is zero, and x is one or minus one. When x is one, the determinant is twelve, and a one one is six. It is a local minimum: only among the near points. | 1. At "let us take x cubed" [վերցնենք իքս խորանարդ] everything goes; the function u at the top right, left the empty plane.<br>2. At "The first derivatives" [Առաջին ածանցյալները] both, at "at two points" [երկու կետում] the two points, also as dots in the plane.<br>3. At "When x is one" [Երբ իքսը մեկ է] left the floor around (1, 0) and the three second derivatives; the determinant and a₁₁ with the voice.<br>4. At "It is a local minimum" [Սա լոկալ մինիմում է] the BLUE bowl of u around (1, 0), its value.<br>5. At "only among the near points" [միայն մոտ կետերի մեջ] a lower value far to the left. | `u(x, y) = x³ - 3x + y²`; `u'_x = 3x² - 3`, `u'_y = 2y`; `(1, 0)`, `(-1, 0)`; `a₁₁ = 6x, a₁₂ = 0, a₂₂ = 2`; `D = 6·2 - 0² = 12`, `a₁₁ = 6`; `u(1, 0) = -2`; `u(-3, 0) = -18 < -2` |
| `task_ask` | The other point is yours. On the screen are the increments of the function in the direction of x and of y. Decide their sign near the point. What is there: a minimum, a maximum, or is there no extremum? Pause the video and solve. | 1. At "The other point is yours" [Մյուս կետը ձերն է] the surface goes, the plane moves up a little and now lies around (-1, 0): **no surface, no section**; the numbers of (1, 0) go.<br>2. At "On the screen" [Էկրանին ֆունկցիայի] the increment Δu of a step (s, y) from the point, and its two forms along x and along y.<br>3. At "Decide their sign" [Որոշեք դրանց նշանը] a place for a sign behind each, 's and y small, not 0'.<br>4. At "What is there" [Ի՞նչ կա այնտեղ] the three options.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. D is not on the screen. | `u(-1 + s, 0) - u(-1, 0) = s²(s - 3)`; `u(-1, y) - u(-1, 0) = y²` |
| `task_answer` | There is no extremum. In the direction of x the increment is negative, in the direction of y positive: it is a saddle point. The determinant confirms it: minus twelve. Whoever said maximum looked in one direction only, as with one variable. | 1. At "There is no extremum" [Էքստրեմում չկա] a check at the third option.<br>2. At "the increment is negative" [աճը բացասական է] `< 0` behind the first, the RED section along x; at "positive" [դրական] `> 0` behind the second, the ORANGE section along y.<br>3. At "a saddle point" [սա թամբի կետ է] the BLUE net between them.<br>4. At "The determinant" [Որոշիչը հաստատում] D at (-1, 0).<br>5. At "Whoever said maximum" [Ով ասաց մաքսիմում] an INK cross at the second option, the RED section pulses. **hold 0,5 s** | `0 < abs(s) < 3: s²(s - 3) < 0`; `y ≠ 0: y² > 0`; `D = -6·2 - 0² = -12` |
| `takeaway` | Let us sum up. Going up along two axes is not yet a minimum: one has to look in all directions. When the first derivatives are zero, the determinant does it for us. But if the determinant is zero, the rule says nothing. | The takeaway card; **its top line with the full conditions is there from the first frame.**<br>1. At "Going up along two axes" [Երկու առանցքով վերելքը] line 1 with a small saddle; at "one has to look" [պետք է նայել բոլոր] its second row, and the small saddle gets its RED section.<br>2. At "the determinant does it" [դա մեր փոխարեն] the formula of D and lines 2 and 3 with their small pictures.<br>3. At "if the determinant is zero" [եթե որոշիչը զրո է] line 4 with the trough. **hold 1 s** | `f'_x(P₀) = f'_y(P₀) = 0`; `D = a₁₁a₂₂ - a₁₂²`; `D > 0`, `a₁₁ > 0`, `a₁₁ < 0`, `D < 0`, `D = 0` |
| `closing` | A question to think about at home, write the answer in the comments. Let us multiply y minus x squared by y minus two x squared. On every line through the origin the origin is a local minimum point. So is it a minimum point of the whole function? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gives way to its smaller version at the left (words of size 22), it stays to the end; on the right the closing card.<br>2. At "y minus x squared" [Իգրեկ հանած իքս քառակուսին] the first bracket, at "by y minus two" [իգրեկ հանած երկու իքս] the second.<br>3. At "On every line" [ցանկացած ուղղի վրա] the words 'on every line through (0, 0): a local minimum at (0, 0)'. **No picture of this function: no line, no surface, no curve, no value.**<br>4. At "So is it a minimum point" [Ուրեմն այն ամբողջ] the question in full and 'Justify your answer'. **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `w(x, y) = (y - x²)(y - 2x²)` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds and 0,35 s after each beat (`check_numbers.py` prints
them). They are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `predict_ask` | predict | 1:01 | 1:01 | 6 s | compares the origin with near and far points from the formula and the two axes |
| 2 | `find_ask` | choose and compute | 1:28 | 0:20 | 8 s | looks for a y that makes the value at (1, y) negative |
| 3 | `family_ask` | compute | 3:29 | 1:52 | 7 s | finds the last b for which the origin is a minimum point |
| 4 | `square_ask` | choose and compute | 5:00 | 1:24 | 8 s | finds a point where the first square vanishes, and the sign there |
| 5 | `slip_ask` | find the slip | 6:34 | 1:26 | 7 s | computes two values on one line and judges a rule made from one example |
| 6 | `task_ask` | final task | 7:44 | 1:03 | 8 s | decides from two sections between minimum, maximum and no extremum |

**What each answer is used for, and the likely wrong answers:**

1. Right: c. The three options exclude each other and cover everything. **a** is the real mistake: up along both axes, and every coefficient
   has a plus sign. **b** is tempting because "near the origin the squares win, the product matters only far away": true for terms of
   different degree, but here all three have degree 2 and shrink together. The verdict comes with stop 2, on purpose: the student's own number
   decides it (a falls with one negative value, b with t²).
2. Every y between -(3 + √5)/2 ≈ -2,62 and -(3 - √5)/2 ≈ -0,38 gives a negative value. Likely wrong: **"there is none"** (the coefficients are
   positive), **1** at y = -3 (the right sign, but too large), **-3** at y = -1 (the square of -1 taken as -1). Used at once with the student's
   own point: t² times its value, the same sign on the whole way; then `turn` shows the part of the surface where all these points lie.
3. 2. Likely wrong: **0** (as soon as b > 0 the product can be negative; but two squares stand against it), **1** (b compared with the coefficient of
   one square; at b = 1 the slider rests and the three terms pulse), **3** (the example taken for the border). Used at once: the slider passes
   the student's number, and there the section lies flat. Again in `rule`: 4 - b² is 0 at the same place.
4. Negative at every (x, y) with x = -(3/2)y, y ≠ 0. Likely wrong: **"zero"** (one square is 0, so all is 0), **positive** at (3/2, 1) (the same
   sign: then the first square is 9, not 0). Used at once: the second square alone gives the sign, and in general its sign is that of D.
5. x⁴ and -x⁴; the friend is not right. Likely wrong: **"right, D is the same in all three"** (the slip itself), **"the square is larger near the
   origin, so both have a minimum"** (it is, except on the one line where it is 0). Used at once for the last row of the rule.
6. No extremum: s²(s - 3) < 0 for small s, y² > 0. Likely wrong: **maximum** (only the direction of x, as with one variable), **minimum**
   (only y², or the sign of s taken for the sign of s - 3). It needs the main idea, sections with different signs; D = -12 confirms it.

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'Is there a point lower than the origin?' a) 'no, nowhere' b) 'not nearby, but far away' c) 'yes, as near as you like' |
| `slip_ask` | '«D = 0: always a minimum»' 'Is my friend right?' |
| `task_ask` | 'What is there at (-1, 0)?' a) 'a minimum' b) 'a maximum' c) 'no extremum' |

## Takeaway card

Top line, from the first frame: P₀ is an inner point, f is differentiable near P₀ and twice differentiable at P₀, f'_x(P₀) = f'_y(P₀) = 0.

1. up along both axes: not yet a minimum, one has to look in all directions (picture: saddle; the second half only on the large card);
2. D = a₁₁a₂₂ - a₁₂² > 0: a₁₁ > 0 minimum, a₁₁ < 0 maximum;
3. D < 0: no extremum, a saddle point;
4. D = 0: the rule does not decide.

The voice says "one has to look in all directions" (necessary). **Neither voice nor card may say that looking along all lines is enough:**
that is what the closing question is about.

## Final task

u = x³ - 3x + y². First derivatives 3x² - 3 and 2y, zero at (1, 0) and (-1, 0). (1, 0) is worked out: D = 12, a₁₁ = 6, minimum -2, local only
(u(-3, 0) = -18). (-1, 0) is the student's: from the increments s²(s - 3) and y² to "no extremum"; D = -12, value 2.

## Closing question (not answered in the video)

(y - x²)(y - 2x²). On y = kx with k ≠ 0 it is x²(k - x)(k - 2x), positive near 0; on y = 0 it is 2x⁴, on x = 0 it is y²: on every line a local
minimum, not a global one. The answer is in `BRIEF.md` for us; it is never shown or said. For the build: no picture on the closing card. At
the origin D = 0, so the rule of the video really is silent there; the takeaway card may stay as it is.

## Words on screen (Armenian)

They stand together at the top of `animations/scenes/ma_saddle_narrated.py` (the dictionary `W` and the lists under it).

## Notes for the build

- The drawing layer is `scenes/ma_saddle_stage.py`; shapes, strokes, net and levels are taken over from `ma_two_vars_stage.py` (worktree of
  `two_vars`, state of 24 December), in coordinates of the function instead of the picture. A number that runs (b in `bend`, the factor c of
  x⁴) is a Track read inside the function. `sweep` draws the net of `turn` behind the section, both halves, from 0° to 180°.
- New there: sections that go from ORANGE over INK to RED with the sign of k, the MUTED vertical plane, the graph of k, the slider. The
  walker's dot stands where `two_vars` has a hollow ring: here the origin belongs to the surface.
- `turn`: the angle follows the anchors (0° at rest, 90°, 110,9°, 135°, 159,1°, 180°), one smooth path over several plays; the net never runs
  ahead of the section.
- `coefficient`: one even half turn for section and graph, driven by the same angle.
- `bend`: one number b drives bowl, section, slider, wave of k and the numbers. At b = 1 and b = 2 it rests. INK exactly at b = 2 only.
- `task_*`: local coordinates around each point, u(1 + s, y) + 2 = 3s² + s³ + y² and u(-1 + s, y) - 2 = -3s² + s³ + y², distance up to 0,8.
- In `square_answer` and `rule` the determinant of b = 3 (it is -5) is **not** shown: it would look like the 5 of -5/4, and the two have
  nothing to do with each other.

## Length

20 beats, 5645 Armenian characters. At 710 characters a minute 7:57 of voice, 44 s of pauses, 6,5 s of holds, 7 s between beats: **8:54.**

**Cut against version 1** (review, F14): the halved point, the reason why b = 1 is wrong (now only a pulse of the three terms), "why is it so?" in
`coefficient`, "at the point the first derivatives are zero" and "when b is two, it is zero" in `rule` (both on the screen), the comparison with a
far point (on the screen), the second reading of the rule in `takeaway`.

If it runs over, the first things to go: "the square disappears" in `slip_answer`, then "at your point, too, the sign is the same".

**The silent draft** (clips of 12,5 characters a second) runs 8:40.

## What the scene does differently from version 2 of the script

- `hook` stands in the middle of the screen; the picture slides to the left at the start of `cross`.
- `turn` shows the section twice: in space, and from the front in its own plane at the right.
- In `square_answer`, `rule`, `slip_answer` and the task only the surface is exchanged, plane and axes stay; `square_answer` needs no exchange, because
  the saddle looks the same up to the distance 2.
- The slider of b is not repeated in `rule`; the determinant of the family stands under the picture.

## Changed against the brief

1. **Stop 1 has other options.** "We cannot say yet" is always a safe answer when a formula is given. Now: no lower point anywhere, none nearby,
   some as near as you like. All three occur in this video: the bowl, u at (1, 0), the saddle.
2. **At stop 2 the student chooses the point** (1, y) instead of being given (1, -1), and it decides stop 1 as well; so the verdict of stop 1 waits
   about 50 s. (t, -t) became t times the student's own point.
3. **The light and the turning cut are one move:** the section draws the surface. It also saves a camera move and a beat.
4. **Stop 3 asks "after which b"**, not "at which b the lowest direction stops going up": in the book a minimum point needs only ≥, so
   at b = 2 the origin still is one.
5. **One more stop,** completing the square (stop 4). Without it there would be more than two minutes between stops 3 and 5, and the determinant would
   fall from the sky.
6. **The slip is a friend's rule made from the example b = 2,** where the origin really is a minimum; "a flat minimum" alone would have
   been half true.
7. **In the final task (1, 0) is the worked example,** and the student decides (-1, 0) from its two sections: that needs the main idea, and it
   fits into 8 s.
8. The determinant uses whole second derivatives everywhere (2, b, 2; 4 - b²), as the book does; 1 - b²/4 does not occur.
