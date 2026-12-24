# Up on all four sides: is it a minimum? (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_saddle.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what differs from the brief is listed at the end. `check_numbers.py` recomputes everything in the last column, looks up
every anchor in both languages and measures the stops, the holds, the big moves and the length. In this file abs(k) stands for the
modulus, because a bar would break the table; on screen it is the usual two bars.

**Working title:** «Չորս կողմում վերելք է. ուրեմն մինիմո՞ւմ է» (Up on all four sides: is it a minimum?), second line «Երկու փոփոխականի
ֆունկցիայի էքստրեմումը» (extremum of a function of two variables). A title that says "and still no minimum" would answer stop 1.

**After the video the student can:**

1. say why going up along both axes does not make a minimum, and find the direction that goes down;
2. read a surface near a point through its sections: value = square of the distance times a coefficient of the direction;
3. decide with a₁₁, a₁₂, a₂₂ between minimum, maximum and no extremum;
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

- **Left:** the picture, one `Picture` of `scenes/ma_two_vars_stage.py`, origin of the plane at about (-2,9; -0,4). The floor disc has the
  radius 1,5 (so that the point (1; -1) lies on it), 1,75 screen units for 1. **Heights are drawn at 0,28 of their size in the whole
  video,** otherwise the saddle is a needle; there is no axis of heights.
- **Right, top:** the function. Under it the working lines, one under the other.
- **Right, middle:** the slider of b (`family_ask`, `bend`, `rule`); below it the graph of the coefficient k against the angle, from 0° to
  180° (`coefficient`, `bend`, `rule`, `slip_answer`), always in the same place and the same scale, from -1 to 3.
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
| `hook` | It is night. A walker stands among the hills. To the east the ground rises, to the west too. To the north it rises, to the south too. The rest is in the dark. Can the walker be sure that there is no lower place nearby? | Camera C. No surface.<br>1. At "It is night" [Գիշեր է] the floor and its two axes, very pale; the walker as an INK dot with a soft glow in the middle.<br>2. At "To the east" [Դեպի արևելք] a short ORANGE piece of ground (r ≤ 0,7) grows from the walker along the x axis and rises, at "to the west" [դեպի արևմուտք] the opposite one, at "To the north" [Դեպի հյուսիս] and "to the south" [դեպի հարավ] the two along the y axis.<br>3. At "The rest" [Մնացածը] a MUTED '?' in each of the four empty quarters.<br>4. At "Can the walker be sure" [Կարո՞ղ է նա] the caption 'Is there no lower place nearby?'. | none |
| `cross` | Let us write the height as a function: x squared, plus three x y, plus y squared. The walker is at the origin, at height zero. On the x axis x squared is left, on the y axis y squared. Both curves are parabolas with their arms up. | 1. At "the height as a function" [Բարձրությունը գրենք] question marks and caption go, the axes get their names x and y.<br>2. At "x squared, plus" [իքս քառակուսի, գումարած] the function at the top right, term by term with the voice.<br>3. At "at the origin" [սկզբնակետում է] the walker pulses, the value 0 beside.<br>4. At "On the x axis" [Իքսերի առանցքի վրա] the piece along the x axis grows to the rim, first row; at "on the y axis" [իգրեկների առանցքի վրա] the other one, second row.<br>5. At "their arms up" [ճյուղերը դեպի վեր] both ORANGE curves pulse. **Nothing else of the surface is shown: only what has been walked is known.** | `f = x² + 3xy + y²`; `f(0; 0) = 0`; `y = 0: f = x²`, `x = 0: f = y²` |
| `predict_ask` | Let us compare the origin with the other points. First option: it is lower than all of them. Second: it is lower only than the near points, and far away there are lower ones. Third: there are lower points as near to it as you like. Pause the video and choose. | 1. At "compare the origin" [Սկզբնակետը համեմատենք] the question card 'The origin is'; function and rows stay above it.<br>2. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>3. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | none new |
| `find_ask` | Let us check your choice by calculation. Is there a point where the function is negative? The squares are never negative, so only the product can help. Choose x and y and compute the value. Pause the video and compute. | The answer to the first question is not given yet: the card shrinks to its three lines and stays, without a mark.<br>1. At "Is there a point" [Գոյություն ունի՞ կետ] the question `f(x; y) < 0 ?`.<br>2. At "The squares" [Քառակուսիները] the two squares are framed, at "only the product" [միայն արտադրյալը] the term 3xy.<br>3. At "Choose x and y" [Ընտրեք իքսն ու իգրեկը] a row with empty places for x, y and f.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. In the picture nothing is marked. | `f(x; y) < 0 ?`; `x² ≥ 0`, `y² ≥ 0` |
| `find_answer` | Yes, for example one and minus one. One minus three plus one is minus one. Halve both numbers: minus one quarter, negative again. Do the same with your point: if we multiply the coordinates by t, the value is multiplied by t squared, and the sign does not change. So the third is right: there are lower points as near as you like, and the origin is not a minimum point. | 1. At "one and minus one" [մեկ և մինուս մեկ] the row is filled, on the floor the point (1; -1) with a post downwards to a RED dot.<br>2. At "One minus three" [Մեկ հանած երեք] the sum with its value; an INK cross at a.<br>3. At "Halve both numbers" [կիսենք] a second RED dot half as far away, its value.<br>4. At "Do the same with your point" [Նույնն արեք ձեր կետի] the row 'your point: f(x; y) < 0', at "by t squared" [տե քառակուսով] the general line.<br>5. At "the sign does not change" [նշանը չի փոխվի] the RED dot runs on towards the walker and leaves the RED section behind it, on both sides of the origin.<br>6. At "the third is right" [ճիշտ է երրորդը] a check at c, a cross at b.<br>7. At "not a minimum point" [մինիմումի կետ չէ] the definition: 'P₀ is a minimum point: in some disc around P₀'. | `f(1; -1) = 1 - 3 + 1 = -1`; `f(1/2; -1/2) = -1/4`; `f(tx; ty) = t²·f(x; y)`; `f(P) ≥ f(P₀)` |
| `turn` | Let us turn on the light. Take a vertical plane through the origin and turn it. Let us call the curve in which it meets the surface a section. On the x axis the section goes up. It becomes steep, then gentle again, and we reach the y axis. And now it opens, lies down and turns over. Your point is in this part. Then it lies down again and rises. What we have got looks like a saddle, and the origin is called a saddle point. | **High point 1: one half turn, about 17 s.** The card and the RED section go; right only the function and the angle φ as a running number.<br>1. At "a vertical plane" [ուղղաձիգ հարթություն] a see-through MUTED plane stands over the x axis.<br>2. At "a section" [հատույթ] the ORANGE curve in it pulses and gets its name.<br>3. At "It becomes steep" [Կտրուկ է դառնում] the plane starts to turn; **the BLUE net is always exactly where the section has already been,** on both sides of the origin. Steepest at 45°.<br>4. At "we reach the y axis" [հասնում ենք իգրեկների] the y axis pulses; at "And now it opens" [Իսկ հիմա բացվում] it passes 90°.<br>5. At "lies down" [պառկում] the section is a straight line at height 0 and INK, at about 110,9°; at "turns over" [շրջվում վար] it becomes RED.<br>6. At "Your point is in this part" [Ձեր կետն այս մասում] it passes 135°; the two parts of the floor between the flat directions are pale RED.<br>7. At "lies down again" [նորից պառկում է] about 159,1°, INK, then ORANGE; at "What we have got" [Ստացվածը] it is at 180°, the surface is complete, the plane fades.<br>8. At "looks like a saddle" [նման է թամբի] **camera C to M**; at "a saddle point" [կոչվում է թամբի կետ] the word at the walker. **hold 0,5 s** | `φ = 0°`, `φ = 45°`, `φ = 90°`, `φ ≈ 110,9°`, `φ = 135°`, `φ ≈ 159,1°`, `φ = 180°` |
| `coefficient` | Why is it so? The value is the square of the distance from the origin, multiplied by a coefficient that depends only on the direction. It is one plus one and a half times the sine of the double angle. Where the coefficient is positive the section goes up, where it is negative, down. On both axes it is one: that is why the axes did not show the saddle. | Camera M rests.<br>1. At "Why is it so" [Ինչո՞ւ է այդպես] on the floor a point with its distance r and its angle φ; right `x = r cos φ`, `y = r sin φ`.<br>2. At "the square of the distance" [հեռավորության քառակուսին] the value as r² times k, at "a coefficient" [մի գործակցով] k is framed.<br>3. At "one plus" [մեկ գումարած] the line with the sines, term under term.<br>4. At "Where the coefficient" [Որտեղ գործակիցը] the plane makes the same half turn again, evenly, and the graph of k is drawn at the same angle: ORANGE above 0, RED below.<br>5. At "On both axes" [Երկու առանցքի վրա] the points at 0° and 90° on the graph, both at 1; at "that is why" [ահա թե ինչու] the half turn is finished, the third point at 180°. | `f = r²·k(φ)`; `k(φ) = cos²φ + 3 cos φ sin φ + sin²φ = 1 + (3/2)·sin 2φ`; `k(0°) = 1`, `k(45°) = 5/2`, `k(90°) = 1`, `k(135°) = -1/2` |
| `family_ask` | When is the minimum lost? In place of three let us put a number b that grows from zero. At the beginning the surface is a round bowl, and the origin is a minimum point. After that the lowest section is always on the same line: y equals minus x. Substitute and find after which value of b the origin will no longer be a minimum point. Pause the video and compute. | 1. At "When is the minimum lost" [Ե՞րբ է կորչում] the picture dissolves (0,8 s) into camera C, the graph of k goes.<br>2. At "a number b" [բե թիվ] in the function the 3 becomes b; under it the slider from 0 to 3, the knob at 0.<br>3. At "a round bowl" [կլոր թաս] the BLUE bowl of b = 0.<br>4. At "the lowest section" [ամենացածր հատույթը] on the floor the line y = -x, MUTED; small: 'b > 0: sin 2φ is smallest at 135°'. **No section on the bowl, the knob stays at 0.**<br>5. At "Substitute" [Տեղադրեք] `f(x; -x) = ?`, under it 'minimum point up to b = ?'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. | `f = x² + bxy + y²`, `b ≥ 0`; `b = 0: f = x² + y²`; `y = -x`; `sin(2·135°) = -1` |
| `bend` | After two. On this line the value is two minus b, multiplied by x squared. Look: b grows, and the lowest section opens. At one it still goes up: against the product there are two squares, not one. At two it lies down: the whole line is at height zero, but there is still no lower point. And after that the section turns down. The bowl has become a saddle. | **High point 2: b runs from 0 to 3 while the surface bends.** The camera rests.<br>1. At "After two" [Երկուսից հետո] a ring at 2 on the slider.<br>2. At "On this line" [Այս ուղղի վրա] the line of the calculation; over y = -x the ORANGE section glows on the bowl; right below, the graph of k, still flat at 1.<br>3. At "Look: b grows" [Նայեք՝ բե-ն աճում է] the knob starts; bowl, section and the wave of k follow it. At "At one" [Մեկի դեպքում] it rests at 1.<br>4. At "against the product" [արտադրյալի դեմ] x², y² and bxy pulse; at "two squares" [երկու քառակուսի կա] the knob goes on to 2.<br>5. At "At two" [Երկուսի դեպքում] the section is a straight line, INK, and the bowl is a trough; at "no lower point" [ավելի ցածր կետ դեռ չկա] the perfect square.<br>6. At "And after that" [Իսկ հետո] the knob goes on, the section turns RED and down, the lowest point of the wave of k sinks below 0.<br>7. At "a saddle" [դարձավ թամբ] the knob is at 3. **hold 1 s** | `f(x; -x) = x² - bx² + x² = (2 - b)x²`; `k(135°) = 1 - b/2`; `b = 1: f(x; -x) = x²`, `b = 2: f = (x + y)² ≥ 0`, `b = 3: f(x; -x) = -x²` |
| `general` | And with another function? At a minimum point the first partial derivatives are zero. But at the saddle point they are zero too: the condition is necessary, but not sufficient. Near such a point the increment of the function is again the square of the distance, multiplied by a coefficient, and a very small rest. The coefficient is made of the second derivatives: a one one, a one two, a two two. | The saddle stays on the left, half as bright; slider and graph go.<br>1. At "And with another function" [Իսկ ուրիշ ֆունկցիայի] 'f is twice differentiable at P₀'.<br>2. At "the first partial derivatives" [առաջին կարգի մասնակի] 'P₀ a minimum point' ⇒ both derivatives 0.<br>3. At "at the saddle point" [Բայց թամբի կետում] the two derivatives of our function, both 0 at the origin; at "not sufficient" [բավարար չէ] the arrow back, crossed out.<br>4. At "the increment" [ֆունկցիայի աճը] the increment, r is the distance of P from P₀; at "a very small rest" [շատ փոքր մնացորդ] the ε is framed.<br>5. At "the second derivatives" [երկրորդ ածանցյալներից] k in full, at "a one one" [ա մեկ մեկ] the three second derivatives one by one. **hold 0,5 s** | `f'_x(P₀) = f'_y(P₀) = 0`; `f'_x = 2x + 3y`, `f'_y = 3x + 2y`; `Δf = f(P) - f(P₀) = r²·(k(φ) + ε)`, `r → 0: ε → 0`; `k(φ) = (a₁₁cos²φ + 2a₁₂cos φ sin φ + a₂₂sin²φ)/2`; `a₁₁ = f''_xx(P₀)`, `a₁₂ = f''_xy(P₀)`, `a₂₂ = f''_yy(P₀)` |
| `square_ask` | What does the sign of the coefficient depend on? Let us return to our saddle and complete the square. The function is the square of the sum of x and one and a half y, minus five quarters of y squared. Choose a point different from the origin where the first square is zero, and compute the value. Pause the video and compute. | 1. At "the sign of the coefficient" [գործակցի նշանը] the general lines shrink upwards, k stays readable.<br>2. At "to our saddle" [մեր թամբին] the picture is bright again; `f` with b = 3.<br>3. At "The function is the square" [Ֆունկցիան իքսի] the completed square, at "minus five quarters" [հանած հինգ քառորդ] its second term.<br>4. At "Choose a point" [Ընտրեք սկզբնակետից] a row with empty places for x, y and f; at "the first square is zero" [առաջին քառակուսին զրո է] the first square is framed, `= 0` over it.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. No direction is marked. | `f = (x + (3/2)y)² - (5/4)y²` |
| `square_answer` | For example three and minus two. The first square is zero, and minus five is left. At another point the number is different, but the sign is the same. In general, too, two squares come out, and the sign of the second one depends on one number: a one one times a two two, minus the square of a one two. It is called the determinant, and here it really does determine. | 1. At "three and minus two" [երեք և մինուս երկու] the row is filled; in the picture this direction on the floor and its RED section (the point itself lies outside the disc).<br>2. At "minus five is left" [մնում է մինուս հինգ] the calculation.<br>3. At "the sign is the same" [նշանը նույնն է] the general point of this line.<br>4. At "two squares come out" [ստացվում է երկու քառակուսի] the general line, for a₁₁ ≠ 0, with an empty frame in the place of the coefficient of sin²φ; at "the sign of the second one" [երկրորդի նշանը] the frame pulses.<br>5. At "a one one times" [ա մեկ մեկ անգամ] the frame is filled, a₁₁a₂₂ - a₁₂²; at "the determinant" [կոչվում է որոշիչ] this gets its name and its letter D. | `3 + (3/2)·(-2) = 0`; `f(3; -2) = 0 - (5/4)·4 = -5`; `y ≠ 0: -(5/4)y² < 0`; `2a₁₁·k(φ) = (a₁₁cos φ + a₁₂sin φ)² + D·sin²φ`; `D = a₁₁a₂₂ - a₁₂²` |
| `rule` | Here is the rule. At the point the first derivatives are zero. If the determinant is positive, no section turns over. If a one one is positive, it is a minimum, if it is negative, a maximum. If the determinant is negative, one section goes up, another goes down, and there is no extremum. In our example the determinant is four minus b squared: when b is two, it is zero. | The rule card takes the right column, row by row.<br>1. At "Here is the rule" [Ահա կանոնը] the frame, 'Theorem 4.2'; at "the first derivatives" [առաջին ածանցյալները] the two conditions, they stay: 'f twice differentiable at P₀', first derivatives 0.<br>2. At "the determinant is positive" [որոշիչը դրական է] `D > 0`; at "no section turns over" [ոչ մի հատույթ չի շրջվում] left the bowl of b = 1, the plane makes one slow half turn that lasts until step 4, small: 'k has one sign, near P₀ ε is too small to change it'.<br>3. At "a minimum" [մինիմում է] the row with a₁₁ > 0 and a small bowl, at "a maximum" [մաքսիմում] the row with a₁₁ < 0 and the bowl upside down.<br>4. At "the determinant is negative" [որոշիչը բացասական է] `D < 0` 'no extremum: a saddle point', left the saddle with one ORANGE and one RED section.<br>5. At "In our example" [Մեր օրինակում] the slider of b returns under the card with the determinant; at "when b is two" [երբ բե-ն երկու է] the knob is at 2; the last row of the card, `D = 0`, is still empty. | `a₁₁ = 2, a₁₂ = b, a₂₂ = 2: D = 4 - b²`; `b = 1: D = 3`, `b = 2: D = 0` |
| `slip_ask` | And what can one say when the determinant is zero? My friend says: if b is two, the function is the square of the sum of x and y, it is never negative, so with a zero determinant there is always a minimum. Let us add x to the fourth to this square, and then subtract it: the determinant is zero again. What will be left in the two cases if y is minus x, and is my friend right? Pause the video and compute. | 1. At "when the determinant is zero" [երբ որոշիչը զրո է] the empty row of the card pulses; left the trough of b = 2.<br>2. At "My friend says" [Ընկերս ասում է] the claim in quotation marks, '«D = 0: always a minimum»', over it the square.<br>3. At "Let us add" [Այդ քառակուսուն գումարենք] the function g, at "subtract it" [հանենք այն] the function h.<br>4. At "the determinant is zero again" [որոշիչը դարձյալ զրո է] under both the same second derivatives at the origin.<br>5. At "What will be left" [Ի՞նչ կմնա] `g(x; -x) = ?` and `h(x; -x) = ?`.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. **Neither surface is shown.** | `b = 2: f = (x + y)² ≥ 0`; `g = (x + y)² + x⁴`, `h = (x + y)² - x⁴`; `(0; 0): a₁₁ = a₁₂ = a₂₂ = 2, D = 0` |
| `slip_answer` | Not right. The square disappears. In the first case x to the fourth is left, and the origin is a minimum point. In the second case, minus x to the fourth, and there is no minimum. When the determinant is zero, in at least one direction the coefficient is zero, and there the small rest decides. | The camera rests in C; the net ends at r = 1,4.<br>1. At "Not right" [Ճիշտ չէ] an INK cross at the claim; at "The square disappears" [Քառակուսին անհետանում է] x - x = 0 under the square.<br>2. At "x to the fourth is left" [մնում է իքսի չորրորդ աստիճանը] the first value; the INK line in the trough bends up and becomes ORANGE, the surface goes with it.<br>3. At "is a minimum point" [մինիմումի կետ է] why it is one.<br>4. At "minus x to the fourth" [մինուս իքսի չորրորդ աստիճանը] the second value; the same section comes back through the flat line, bends down and becomes RED.<br>5. At "in at least one direction" [առնվազն մի ուղղությամբ] the graph of k for b = 2, it touches 0 at 135°.<br>6. At "the small rest decides" [որոշում է փոքր մնացորդը] the increment in this direction; the last row of the card is filled: 'D = 0: the rule does not decide'. | `g(x; -x) = x⁴`, `h(x; -x) = -x⁴`; `g ≥ 0, g = 0 only at (0; 0)`; `b = 2: k(135°) = 0`; `Δf = r²·(0 + ε)` |
| `task_ask` | Now it is your turn. The function is x cubed minus three x plus y squared. The first derivatives are zero at two points: y is zero, and x is one or minus one. The second derivatives are on the screen. What is there at these points: a minimum, a maximum, or is there no extremum? Pause the video and solve. | A cut: the picture and the card go. The function in the middle above, two halves below, left (-1; 0), right (1; 0).<br>1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "The function is x cubed" [Ֆունկցիան իքս խորանարդ] the function u.<br>3. At "The first derivatives" [Առաջին ածանցյալները] both, at "at two points" [երկու կետում] the two points as headings of the halves.<br>4. At "The second derivatives" [Երկրորդ ածանցյալներն] the three of them and the formula of D, without numbers.<br>5. At "What is there" [Ի՞նչ կա այդ կետերում] in both halves three buttons: 'minimum', 'maximum', 'no extremum'.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. No surface. | `u = x³ - 3x + y²`; `u'_x = 3x² - 3`, `u'_y = 2y`; `a₁₁ = 6x, a₁₂ = 0, a₂₂ = 2`; `D = a₁₁a₂₂ - a₁₂²`; `(1; 0)`, `(-1; 0)` |
| `task_answer` | When x is one, the determinant is twelve, and a one one is six. It is a minimum, but only among the near points: far to the left the function is less. When x is minus one, the determinant is minus twelve: a saddle point. Whoever said maximum looked only in the direction of x: there the section really does go down, but in the direction of y, up. | 1. At "When x is one" [Երբ իքսը մեկ է] in the right half the two numbers.<br>2. At "It is a minimum" [Մինիմում է] its button lights up, the small BLUE bowl of u around (1; 0), the value under it.<br>3. At "far to the left" [հեռու ձախում] the lower value; beside it small 'option b of the first question'.<br>4. At "When x is minus one" [Երբ իքսը մինուս մեկ է] in the left half the two numbers; at "a saddle point" [թամբի կետ] the button 'no extremum' lights up, the small saddle of u around (-1; 0).<br>5. At "Whoever said maximum" [Ով ասաց մաքսիմում] an INK cross at the button 'maximum'; at "really does go down" [իսկապես գնում է վար] the RED section along x, at "in the direction of y, up" [իգրեկների ուղղությամբ՝ վեր] the ORANGE one along y. **hold 0,5 s** | `D = 6·2 - 0² = 12`, `a₁₁ = 6`; `u(1; 0) = -2`; `u(-3; 0) = -27 + 9 = -18`, `-18 < -2`; `D = -6·2 - 0² = -12`, `a₁₁ = -6`; `u(-1; 0) = 2`; `u(-1; y) = 2 + y²` |
| `takeaway` | Let us sum up. Going up along two axes is not yet a minimum: one has to look in all directions. When the first derivatives are zero, we compute the determinant. If it is positive, there is an extremum, and which one, the sign of a one one tells. If it is negative, there is no extremum, it is a saddle point. If it is zero, the rule says nothing. | The takeaway card; **its top line with the conditions is there from the first frame.**<br>1. At "Going up along two axes" [Երկու առանցքով վերելքը] line 1 with a small saddle, its two axis sections ORANGE, one RED section.<br>2. At "we compute the determinant" [հաշվում ենք որոշիչը] the formula of D.<br>3. At "If it is positive" [Դրական է] line 2 with the two bowls, at "If it is negative" [Բացասական է] line 3 with the saddle, at "If it is zero" [Զրո է] line 4 with the trough. | `f'_x(P₀) = f'_y(P₀) = 0`; `D = a₁₁a₂₂ - a₁₂²`; `D > 0`, `a₁₁ > 0`, `a₁₁ < 0`, `D < 0`, `D = 0` |
| `closing` | A question to think about at home, write the answer in the comments. Let us multiply y minus x squared by y minus two x squared. On any line through the origin this function has a minimum at the origin. So is the origin a minimum point of the function? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gets smaller and moves to the left; on the right the closing card.<br>2. At "y minus x squared" [Իգրեկ հանած իքս քառակուսին] the first bracket, at "by y minus two" [իգրեկ հանած երկու իքս] the second.<br>3. At "On any line" [ցանկացած ուղղի վրա] a small empty floor with one straight line that turns slowly round the origin; 'on every line: a minimum at (0; 0)'. **No surface, no curve, no value.**<br>4. At "So is the origin" [Ուրեմն սկզբնակետը] the question in full and 'Justify your answer'. **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `w = (y - x²)(y - 2x²)` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds and 0,35 s after each beat (`check_numbers.py` prints
them). They are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `predict_ask` | predict | 1:02 | 1:02 | 6 s | compares the origin with near and far points from the formula and the two axes |
| 2 | `find_ask` | choose and compute | 1:27 | 0:19 | 8 s | looks for a point with a negative value |
| 3 | `family_ask` | compute | 3:33 | 1:58 | 7 s | finds the last b for which the origin is a minimum point |
| 4 | `square_ask` | choose and compute | 5:06 | 1:25 | 8 s | finds a point where the first square vanishes, and the value there |
| 5 | `slip_ask` | find the slip | 6:40 | 1:25 | 7 s | computes two values on one line and judges a rule made from one example |
| 6 | `task_ask` | final task | 7:34 | 0:47 | 8 s | decides at two points between minimum, maximum and no extremum |

**What each answer is used for, and the likely wrong answers:**

1. Right: c. **a** is the real mistake: up along both axes, and every coefficient has a plus sign. **b** is tempting because "near the origin the
   squares win, the product matters only far away": true for terms of different degree, but here all three have degree 2 and shrink
   together. The verdict comes with stop 2, on purpose: the student's own number decides it (a falls with one negative value, b with t²).
2. Every point with opposite signs whose coordinates are not too different: y/x between -(3 + √5)/2 ≈ -2,62 and -(3 - √5)/2 ≈ -0,38. Likely
   wrong: **"there is none"** (the coefficients are positive), **1** at (1; -3) (opposite signs, but too different), **-3** at (1; -1) (the square of
   -1 taken as -1). Used at once with the student's own point: t² times its value, the same sign down to the origin; then `turn` shows
   the part of the surface where all these points lie.
3. 2. Likely wrong: **0** (as soon as b > 0 the product can be negative; but two squares stand against it), **1** (b compared with the coefficient of
   one square; answered in `bend`), **3** (the example taken for the border). Used at once: the slider passes the student's number, and
   there the section lies flat. Again in `rule`: 4 - b² is 0 at the same place.
4. Every (x; y) with x = -(3/2)y, y ≠ 0; the value is -(5/4)y², for (3; -2) it is -5. Likely wrong: **0** (one square is 0, so all is 0), **31** at
   (3; 2) (the same sign: then the first square is 36, not 0), **5** (the minus lost). Used at once: the second square alone gives the sign, and in
   general its sign is that of D.
5. x⁴ and -x⁴; the friend is not right. Likely wrong: **"right, D is the same in all three"** (the slip itself), **"the square is larger near the
   origin, so both have a minimum"** (it is, except on the one line where it is 0). Used at once for the last row of the rule.
6. (1; 0) minimum, (-1; 0) no extremum. Likely wrong: **maximum at (-1; 0)** (a₁₁ < 0, as with one variable; D not computed),
   **minimum at both** (only the direction of y). It needs the main idea again: at (-1; 0) the two axes themselves disagree.

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'The origin is' a) 'lower than all other points' b) 'lower only than the near points' c) 'not: lower points are as near as you like' |
| `slip_ask` | '«D = 0: always a minimum»' 'Is my friend right?' |
| `task_ask` | under each point the buttons 'minimum' / 'maximum' / 'no extremum' |

## Takeaway card

Top line, from the first frame: f is twice differentiable at P₀, f'_x(P₀) = f'_y(P₀) = 0.

1. up along both axes: not yet a minimum (picture: saddle);
2. D = a₁₁a₂₂ - a₁₂² > 0: a₁₁ > 0 minimum, a₁₁ < 0 maximum;
3. D < 0: no extremum, a saddle point;
4. D = 0: the rule does not decide.

The voice says "one has to look in all directions" (necessary). **Neither voice nor card may say that looking along all lines is enough:**
that is what the closing question is about.

## Final task

u = x³ - 3x + y². First derivatives 3x² - 3 and 2y, zero at (1; 0) and (-1; 0); the points and the second derivatives are given, the student decides.
At (1; 0): D = 12, a₁₁ = 6, minimum -2, local only (u(-3; 0) = -18). At (-1; 0): D = -12, no extremum, value 2.

## Closing question (not answered in the video)

(y - x²)(y - 2x²). On y = kx with k ≠ 0 it is x²(k - x)(k - 2x), positive near 0; on y = 0 it is 2x⁴, on x = 0 it is y². The answer is in
`BRIEF.md` for us; it is never shown or said. For the build: no curve on the small floor, and no surface. At the origin D = 0, so the rule of
the video really is silent there; the card may stay as it is.

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook` | Մոտակայքում ավելի ցածր տեղ չկա՞ |
| stop 1 | Սկզբնակետը՝ / ա) բոլոր կետերից ցածր է / բ) ցածր է միայն մոտ կետերից / գ) ցածր չէ. որքան ասես մոտ կան ավելի ցածր կետեր / Դադար տվեք և ընտրեք |
| stops 2-5 | Դադար տվեք և հաշվեք |
| `find_ask`, `find_answer` | Ձեր կետը՝ / մինիմումի կետ՝ P₀-ի շուրջ ինչ-որ շրջանում |
| `turn` | հատույթ / թամբի կետ |
| `coefficient` | հեռավորություն / ուղղության գործակից |
| `family_ask`, `bend` | մինիմումի կետ է մինչև՝ / կլոր թաս / թամբ |
| `general` | f-ը P₀ կետում երկու անգամ դիֆերենցելի է / մինիմումի կետ / անհրաժեշտ է, բայց բավարար չէ / փոքր մնացորդ |
| `square_answer` | որոշիչ |
| `rule` | Թեորեմ 4.2 / մինիմում / մաքսիմում / էքստրեմում չկա՝ թամբի կետ / կետի մոտ փոքր մնացորդը նշանը չի փոխում |
| `slip_ask` | «D = 0, ուրեմն միշտ մինիմում է» / Ճի՞շտ է ընկերս |
| `slip_answer` | D = 0՝ կանոնը չի որոշում |
| task | Ձեր հերթն է / մինիմում / մաքսիմում / էքստրեմում չկա / Դադար տվեք և լուծեք |
| takeaway card | Երկու առանցքով վերելքը դեռ մինիմում չէ / մինիմում / մաքսիմում / էքստրեմում չկա՝ թամբի կետ / կանոնը չի որոշում |
| closing card | Մի հարց տանը մտածելու համար / ցանկացած ուղղի վրա՝ մինիմում (0; 0) կետում / Մինիմումի կե՞տ է սկզբնակետը / Հիմնավորեք պատասխանը / Պատասխանը գրեք մեկնաբանություններում |

## Notes for the build

- **The net of `ma_two_vars_stage.py` serves as it is,** with fn(u, v) = 0,28·(5/6)·f(1,2u; 1,2v): its disc of radius 1,25 is then our radius 1,5 and
  its unit 2,1 is our 1,75. A number that runs (b in `bend`, the factor c of x⁴ in `slip_answer`) is a Track read inside fn. `sweep` draws the
  net of `turn` behind the section, both halves, from 0° to 180°; `Way(straight(deg))` at height 1 is the section.
- New there: ways that go from ORANGE over INK to RED with the sign of k (the class knows INK to RED), the MUTED vertical plane (one
  see-through polygon through the line, painted by levels like the skin), and the walker's dot instead of the hollow ring: here the origin
  belongs to the surface, so the small hole (r < 0,06) lies under the dot.
- The surface passes below the floor. The floor is a horizontal plane, so the painting by levels stays exact.
- `turn`: the angle follows the anchors (0° at rest, 90°, 110,9°, 135°, 159,1°, 180°), one smooth path over several plays; the net never runs
  ahead of the section.
- `coefficient`: one even half turn for section and graph, driven by the same angle.
- `bend`: one number b drives bowl, section, slider, wave of k and the numbers. At b = 1 and b = 2 it rests. INK exactly at b = 2 only.
- `slip_answer`: the factor c of x⁴ runs 0 to 1, then 1 to -1 through 0.
- `task_answer`: two small pictures in local coordinates around each point, u(1 + s; y) + 2 = 3s² + s³ + y² and u(-1 + s; y) - 2 = -3s² + s³ + y², discs
  of radius 1, heights at 0,28.
- In `square_answer` D = -5 for b = 3 is **not** shown: it would look like the -5 of the point (3; -2), and the two have nothing to do with each
  other.
- The case a₁₁ = 0 (then D > 0 is impossible, and D < 0 needs its own two lines) is left to the book; the general line says a₁₁ ≠ 0.

## Length

19 beats, 5721 Armenian characters. At 710 characters a minute 8:03 of voice, 44 s of pauses, 4,5 s of holds, 6,65 s between beats: **8:58.**

If it runs over, the first things to go: "Why is it so?" in `coefficient`, then "far to the left the function is less" in `task_answer` (it can stand on
the screen alone).

## Changed against the brief

1. **Stop 1 has other options.** "We cannot say yet" is always a safe answer when a formula is given. Now the three options are lower than all points,
   lower than the near ones only, not even that. All three are true of a surface of this video: the bowl, u at (1; 0), the saddle.
2. **At stop 2 the student chooses the point** instead of being given (1; -1), and it decides stop 1 as well; so the verdict of stop 1 waits about 50 s.
   (t; -t) became t times the student's own point.
3. **The light and the turning cut are one move:** the section draws the surface. It also saves a camera move and a beat.
4. **Stop 3 asks "after which b"**, not "at which b the lowest direction stops going up": in the book a minimum point needs only ≥, so
   at b = 2 the origin still is one.
5. **One more stop,** completing the square (stop 4). Without it there would be about two and a half minutes between stops 3 and 5, and the determinant would
   fall from the sky.
6. **The slip is a friend's rule made from the example b = 2,** where the origin really is a minimum; "a flat minimum" alone would have
   been half true.
7. **The final task gives the two points** and asks for the kind: finding them is routine and does not fit into 8 s together with the decision.
8. The determinant uses whole second derivatives everywhere (2, b, 2; 4 - b²), as the book does; 1 - b²/4 does not occur.
