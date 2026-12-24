# A surface under the microscope: differentiable in two variables, tangent plane (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_plane.hy.json`, same keys) and what happens on screen at which words. Version 1, written on 2026-12-24 from
`BRIEF.md`; what differs from the brief is listed at the end. `check_numbers.py` recomputes everything in the last column, looks up every
anchor in both languages and measures the stops, the holds, the big moves and the length. In this file abs(v) stands for the
modulus, because a bar would break the table; on screen it is the usual two bars.

**Working title:** «Մակերևույթը մանրադիտակի տակ» (A surface under the microscope), second line «Դիֆերենցելիություն և շոշափող
հարթություն» (differentiability and tangent plane). The title of the brief, "two slopes are not yet a plane", would answer stop 2.

**After the video the student can:**

1. write the plane that two partial derivatives give, and estimate a value with it from the increments;
2. say what differentiable means in two variables: the error is small even compared with the distance, however one approaches;
3. test a function at a point in three steps, and say why one bad direction is enough for "no" but not one good direction for "yes";
4. name the condition that is enough (continuous partial derivatives) and a function that shows why existence is not.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 8.1.2-8.1.4 (PDF pages 224-229): the example x²y/(x² + y²), definition (1.4), A and B are the
partial derivatives, theorem 1.3, the example x²·sin(1/x), the tangent plane and condition (1.5). The bowl, the estimate, the friend's claim with its three
repairs, and the final task are ours. The section has one figure, a bowl on its plane; the example that breaks it is only computed there.

**One thread:** the microscope shows the error as a share of the distance. For the first surface the share goes to 0 and the picture becomes flat; for the
second it stays 0,354 on one line and the picture never changes; for the third, almost the same formula, it goes to 0 again.

**Sister videos:** `zoom/` is this question in one variable (its number A is here A and B). `two_vars/` shows that x²y/(x² + y²) has the limit 0 at the origin; here
this is one line in `claim`, and the next question is asked. `gradient/` uses xy/(x² + y²), which is not even continuous; the example here is, so the slip is another one.
Nothing in this video needs them.

## Letters

z is the height of the surface, Z the height of the plane, E = z - Z the error, ρ the distance in the (x; y) plane, s > 0 the step (the value of the scale bar;
the zoom is 1/s), h > 0 the coordinate of the point on the line y = x. The voice says "height", "error", "distance"; of the letters it names only x, y and h.

## Colours

As in `zoom/`:

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the surface: a net and a thin see-through skin |
| ORANGE | the plane: its see-through sheet, the two slopes that span it, its formula and its values |
| RED | the error: the vertical piece between surface and plane, its number and its share of the distance; nothing else |
| INK | points, the two axis sections of the second surface, the line y = x, the distance, the scale bar, cards, checks and crosses |
| MUTED | axes, the cover of the second surface with its question marks, guides, tick values |

## Fixed places on the screen

- **The lens,** left: one window 5 units wide and 6,2 high with rounded edges, middle at (-4,1; 0), the same for all three surfaces. The point P₀ is
  always at the same place in it, a little below the middle. The surface is drawn over a disc of radius one step. **One step is 1,65 units of the screen at every zoom.**
- **The scale, at every lens:** the zoom (`× 100`) above its left corner, the bar with the value of the step under it.
- **Heights:** in the lens of the first surface they are drawn 1 : 2, with the note 'heights 1 : 2', because its plane is steep; true to scale in the other two. The zoom
  itself is always the same factor for all three axes.
- **How a zoom is seen when the shape does not change:** the net has rays and circles, and the circles run outwards while finer ones come in at the middle; the number and
  the value of the bar run along.
- **Right, top:** the function. Under it the working lines. **Right column, low: the pause sign with its ring** on the right of it, the same place and look as in all
  videos of the series.
- **Bottom line:** one short caption, usually empty.

## Camera

| name | phi, theta | used for |
|------|-----------|----------|
| M | 56, -68 | everything; the view of `two_vars`, `saddle`, `gradient` |
| S | 84, -68 | the end of `microscope`: the plane almost as a line, the surface above and below it |

**One move in the whole video:** M to S in `microscope`, 2,3 s, when the zoom has stopped. Back to M with the dissolve at the start of `definition`.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below). **hold n s** is silence
after the last word of the beat; every hold is counted in the length, and 0,35 s after each beat. At a stop the pause sign comes
with its words, **the ring starts after the last syllable and runs for the full pause,** and the card stands still until it is empty.

<!-- beats:ma_plane -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | With one variable the derivative can be seen under a microscope: the graph approaches a straight line. And what will happen to a surface? Let us enlarge. Ten times: the bend is still slightly visible. A hundred times: the eye can no longer tell the surface from a plane. Which plane is this, and how can we find it? | 1. At "With one variable" [Մեկ փոփոխականի] the title; in the lens a BLUE curve through an INK dot, 'if the derivative is finite'.<br>2. At "under a microscope" [մանրադիտակի տակ] it zooms from 1 to 100 and gets straight.<br>3. At "what will happen to a surface" [ի՞նչ կլինի մակերևույթի] the title goes; the same lens at zoom 1 with a piece of a BLUE bowl, the net with rays and circles, the dot in the middle. No formula, no plane.<br>4. At "Let us enlarge" [Խոշորացնենք] **high point 1: one zoom from 1 to 100 without a stop,** constant speed; the circles run outwards, the number and the bar run along.<br>5. At "Ten times" [Տասն անգամ] it passes 10, at "A hundred times" [Հարյուր անգամ] it arrives at 100 and rests.<br>6. At "Which plane is this" [Ո՞ր հարթությունն է] the caption 'Which plane is this?'. | `× 1`, `× 10`, `× 100`; `s = 1`, `s = 0,1`, `s = 0,01` |
| `candidate` | The height of this surface is x squared plus y squared. At our point both coordinates are one, the height is two. The partial derivatives are the slopes in the directions of the two axes; here both are two. With such slopes only one plane passes through our point. Its height is two plus twice the increments of x and of y. | The lens is back at zoom 1 (dissolve, 0,5 s), 'heights 1 : 2'.<br>1. At "The height of this surface" [Այս մակերևույթի բարձրությունը] the function at the top right, 'z: height of the surface'.<br>2. At "At our point" [Մեր կետում] the dot gets its name and its height.<br>3. At "The partial derivatives" [Մասնակի ածանցյալները] the two derivatives as formulas.<br>4. At "here both are two" [այստեղ երկուսն էլ] their values; through the dot two short straight ORANGE pieces, one along each axis, each with a small stair: one step along, two up.<br>5. At "only one plane" [միայն մեկ հարթություն] the ORANGE sheet opens between the two pieces; it lies under the bowl and touches it at the dot.<br>6. At "Its height is two" [Դրա բարձրությունը երկու է] its formula, 'Z: height of the plane', the two increments under it. | `z = x² + y²`; `P₀ = (1; 1)`, `z₀ = 1 + 1 = 2`; `z'_x = 2x`, `z'_y = 2y`; `z'_x(P₀) = 2`, `z'_y(P₀) = 2`; `Δx = x - 1`, `Δy = y - 1`; `Z = 2 + 2Δx + 2Δy` |
| `estimate_ask` | With the plane it is easier to compute. Let us take a point nearby: x is one point one, y is one point two. The exact height there is two point six five. What does the plane give, and how large is the error? Pause the video and compute. | 1. At "With the plane" [Հարթությամբ] the formula of Z pulses.<br>2. At "a point nearby" [մոտակա մի կետ] the zoom goes from 1 to 4; a MUTED vertical guide at the place of the new point, P with its coordinates at the right. **No dot on the plane, no RED.**<br>3. At "The exact height" [Ճշգրիտ բարձրությունն] the line for z.<br>4. At "What does the plane give" [Ի՞նչ է տալիս] `Z = ?`, at "how large is the error" [որքա՞ն է սխալանքը] `z - Z = ?`.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `P = (1,1; 1,2)`; `z = 1,21 + 1,44 = 2,65`; `Z = 2 + 2Δx + 2Δy`; `Z = ?`, `z - Z = ?`; `× 4`, `s = 0,25` |
| `estimate_answer` | Two point six. We put in not the coordinates but the increments. The error is five hundredths. Here it is always the sum of the squares of the increments: the square of the distance between the two points. | 1. At "Two point six" [Երկու ամբողջ վեց] the calculation, an ORANGE dot on the plane at the guide.<br>2. At "not the coordinates" [ոչ թե կոորդինատները] the two increments with their values; small and crossed out in INK the calculation with the coordinates.<br>3. At "The error is" [Սխալանքը հինգ] the RED piece on the guide from the plane up to the surface, its value.<br>4. At "the sum of the squares" [աճերի քառակուսիների] the difference for any increments, then with our numbers.<br>5. At "the square of the distance" [հեռավորության քառակուսին] a small flat map: the two points, the legs Δx and Δy, the INK hypotenuse ρ, 'distance in the (x; y) plane'. | `Δx = 0,1`, `Δy = 0,2`; `Z = 2 + 0,2 + 0,4 = 2,6`; `2 + 2·1,1 + 2·1,2 = 6,6`; `z - Z = 2,65 - 2,6 = 0,05`; `z - Z = Δx² + Δy² = ρ²`; `0,01 + 0,04 = 0,05`; `ρ = √(Δx² + Δy²)` |
| `ratio` | When the distance gets ten times smaller, the error gets a hundred times smaller. The microscope enlarges everything only ten times, and that is why the surface merges with the plane. That is, the ratio of the error to the distance goes to zero. | 1. At "the distance gets ten times smaller" [հեռավորությունը փոքրանում է] a table 'distance', 'error', 'error / distance'; first row our point, second row the point ten times nearer.<br>2. At "a hundred times smaller" [հարյուր անգամ] its error.<br>3. At "The microscope enlarges" [Մանրադիտակն ամեն ինչ] the zoom goes from 4 to 40: the nearer point arrives exactly where the first one stood, its RED piece is ten times shorter there.<br>4. At "merges with the plane" [միաձուլվում է հարթությանը] the zoom runs on to 400, the RED between net and sheet closes over the whole window.<br>5. At "the ratio of the error" [սխալանքի և հեռավորության] the last column, then its general line, framed at "goes to zero" [ձգտում է զրոյի]. | `ρ ≈ 0,22: E = 0,05, E/ρ ≈ 0,22`; `P = (1,01; 1,02)`; `ρ ≈ 0,022: E = 0,0005, E/ρ ≈ 0,022`; `× 40`, `× 400`; `E = z - Z`; `E/ρ = ρ²/ρ = ρ → 0` |
| `predict_ask` | Now another surface, which is still covered. We only know that on the two axes the height is zero, so at the origin both partial derivatives are zero. What will the microscope show there? First option: certainly a horizontal plane. Second: a tilted plane is possible too. Third: either a horizontal plane, or there will be no plane. Pause the video and choose. | 1. At "another surface" [ուրիշ մակերևույթ] dissolve (0,5 s): the same lens at zoom 1, in it a round MUTED cover with a '?' on each quarter. **No formula.**<br>2. At "on the two axes" [երկու առանցքների վրա] two straight INK lines at height 0 along the axes, in two slits of the cover.<br>3. At "both partial derivatives are zero" [երկու մասնակի ածանցյալն էլ] the two derivatives at the right.<br>4. At "What will the microscope show" [Ի՞նչ ցույց կտա] the question card.<br>5. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | `f(x; 0) = 0`, `f(0; y) = 0`; `f'_x(0; 0) = 0`, `f'_y(0; 0) = 0` |
| `predict_answer` | The third is right. In the direction of at least one axis a tilted plane would have a slope different from zero. So the only candidate is the horizontal plane. But in the other directions we have not checked the surface yet. | 1. At "The third is right" [Ճիշտ է երրորդը] a check at c.<br>2. At "In the direction of at least one axis" [գոնե մեկ առանցքի] a thin tilted sheet through the origin: it leaves the INK line of one axis; an INK cross at b.<br>3. At "the only candidate" [միակ թեկնածուն] the sheet turns until both INK lines lie in it and is ORANGE: Z = 0.<br>4. At "in the other directions" [մյուս ուղղություններով] the four '?' on the cover pulse; an INK cross at a, beside it 'not certain'. | `Z = 0 + A·Δx + B·Δy`; `A = 0, B = 0: Z = 0` |
| `diagonal_ask` | Here is the formula: the numerator is x squared times y, the denominator x squared plus y squared. On the line where y equals x let us take a point both of whose coordinates are h. Its distance from the origin is h times root two. What is the height there, and does the ratio of the height to the distance go to zero? Pause the video and compute. | The card goes, the lens stays, still covered.<br>1. At "Here is the formula" [Ահա բանաձևը] the function with an empty fraction; at "the numerator" [համարիչը] and "the denominator" [հայտարարը] its two parts.<br>2. At "On the line where" [Այն ուղղի վրա] the line y = x in INK on the ORANGE plane.<br>3. At "both of whose coordinates" [երկու կոորդինատն էլ] a point on it with its two legs h.<br>4. At "Its distance" [Դրա հեռավորությունը] the INK hypotenuse and its length.<br>5. At "What is the height" [Որքա՞ն է այնտեղ] the first empty place, at "does the ratio" [բարձրության ու հեռավորության] the second one, 'when h → 0'. Over the point a '?', no height.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `f(x; y) = x²y/(x² + y²)`, `f(0; 0) = 0`; `(h; h), h > 0`; `ρ = √(h² + h²) = h√2`; `f(h; h) = ?`; `f(h; h)/ρ → 0 ?` |
| `diagonal_answer` | It does not. The height is half of h, the ratio about thirty-five hundredths, however small h is. The height goes to zero, but the distance does so too, at the same speed. And the height of the candidate is zero, so this is exactly its error. | 1. At "It does not" [Չի ձգտում] an INK cross at the second question.<br>2. At "half of h" [հաշի կեսն է] the first calculation; over the point a RED post, over the line a thin INK line from the origin to its top.<br>3. At "about thirty-five hundredths" [մոտ երեսունհինգ] the second calculation, h struck out.<br>4. At "however small" [որքան էլ փոքր] h runs from 1 to 0,01: the RED and INK triangle shrinks and keeps its shape; three rows of a table, the last column always the same.<br>5. At "at the same speed" [նույն արագությամբ] two bars, height and distance, shrink together.<br>6. At "the height of the candidate" [թեկնածուի բարձրությունը] the error in letters; the last column gets the name 'error / distance' of the first table. | `f(h; h) = h³/(2h²) = h/2`; `f(h; h)/ρ = (h/2)/(h√2) = 1/(2√2) = √2/4 ≈ 0,354`; `h = 1: 0,5`; `h = 0,1: 0,05`; `h = 0,01: 0,005`; `E = f(h; h) - 0` |
| `microscope` | Let us uncover the surface and put it under the same microscope. Ten times. A hundred times. A thousand times. The numbers change, but the picture does not: when the distance gets ten times smaller, the height too gets exactly ten times smaller. A stronger microscope will not help: no plane comes out. The partial derivatives spoke about two directions only. | **High point 2, in the same frame as high point 1.**<br>1. At "Let us uncover" [Բացենք մակերևույթը] the cover opens, the BLUE net grows from the two axes; plane, line y = x and RED post stay.<br>2. At "the same microscope" [նույն մանրադիտակի] the frame of the lens pulses; at the right a small picture of the first surface at zoom 100, flat.<br>3. At "Ten times" [Տասն անգամ] the zoom starts and passes 10, at "A hundred times" [Հարյուր անգամ] 100, at "A thousand times" [Հազար անգամ] 1000; the circles run outwards, the bar runs along, **the shape stands still.**<br>4. At "The numbers change" [Թվերը փոխվում են] it runs on and stops at 10 000 with "the picture does not" [իսկ պատկերը՝ ոչ].<br>5. At "the height too" [բարձրությունն էլ է] why: one line for any t.<br>6. At "A stronger microscope" [Ավելի ուժեղ մանրադիտակը] **camera M to S:** the plane is almost a line, the net stands out above and below it.<br>7. At "spoke about two directions" [խոսում էին միայն երկու] the two axis lines pulse: they lie in the plane; beside them the RED post with its share. **hold 1 s** | `× 10`, `× 100`, `× 1000`, `× 10 000`; `f(tx; ty) = t·f(x; y), t > 0`; `E/ρ ≈ 0,354` |
| `definition` | Let us say this precisely. A function is called differentiable at a point if its increment consists of three parts: some number times the increment of x, some number times the increment of y, and an error that goes to zero even compared with the distance, however we approach the point. | Dissolve (0,5 s) to the first surface at zoom 1 in M, without numbers: it stands for any function. The card takes the right column, piece by piece.<br>1. At "A function is called" [Ֆունկցիան կետում կոչվում է] 'f is defined around P₀ and is called differentiable at P₀ if there are numbers A, B with'.<br>2. At "its increment" [աճը կազմված է] the increment; in the lens a point P, the height from P₀ to the surface.<br>3. At "some number times the increment of x" [ինչ-որ թիվ անգամ իքսի] the first ORANGE part with its stair, at "some number times the increment of y" [ինչ-որ թիվ անգամ իգրեկի] the second one, up to the plane.<br>4. At "an error" [սխալանք, որը] the RED part, from the plane to the surface.<br>5. At "even compared with the distance" [նույնիսկ հեռավորության] the limit under it, 'written: E = o(ρ)'.<br>6. At "however we approach" [ինչպես էլ մոտենանք] an INK disc around P₀ shrinks, the RED over all of it gets small; 'for all points near P₀'. | `P₀ = (x₀; y₀)`; `Δz = f(x₀ + Δx; y₀ + Δy) - f(x₀; y₀) = A·Δx + B·Δy + E`; `ρ = √(Δx² + Δy²)`; `ρ → 0: E/ρ → 0`; `E = o(ρ)` |
| `tangent` | When we move in the direction of an axis, one of the increments is zero, so these two numbers are exactly the partial derivatives. And the plane that has these slopes is called the tangent plane. | 1. At "in the direction of an axis" [Առանցքի ուղղությամբ] P moves onto the line through P₀ parallel to the x axis; at "one of the increments is zero" [աճերից մեկը զրո է] the second ORANGE part is struck out, the rest is divided by Δx.<br>2. At "exactly the partial derivatives" [հենց մասնակի ածանցյալներն] A, and in the same way B.<br>3. At "And the plane" [Իսկ այդ թեքություններն] the ORANGE sheet pulses with its formula, at "is called the tangent plane" [կոչվում է շոշափող] its name. | `Δy = 0: Δz/Δx = A + E/Δx → A`; `A = f'_x(P₀)`, `B = f'_y(P₀)`; `Z = z₀ + A·Δx + B·Δy` |
| `claim` | My friend claims: if a function is continuous at a point and both partial derivatives exist, then it is differentiable. Our second function refutes this: at the origin it is continuous, it has partial derivatives, but it is not differentiable. | 1. At "My friend claims" [Ընկերս պնդում է] the claim in quotation marks: two conditions, one below the other, and the conclusion.<br>2. At "Our second function" [Մեր երկրորդ ֆունկցիան] the lens with the second surface in M (dissolve, 0,5 s), its formula.<br>3. At "it is continuous" [այն անընդհատ է] the bound, a check at the first condition.<br>4. At "it has partial derivatives" [մասնակի ածանցյալներ ունի] a check at the second one.<br>5. At "but it is not differentiable" [բայց դիֆերենցելի չէ] the RED post with its share, an INK cross at the conclusion. | `abs(f(x; y)) = abs(y)·x²/(x² + y²) ≤ abs(y) → 0 = f(0; 0)`; `f'_x(0; 0) = 0`, `f'_y(0; 0) = 0`; `E/ρ = 1/(2√2)` |
| `condition_ask` | What should we add so that the claim becomes right? First option: the partial derivatives exist at all nearby points as well. Second: the slope exists in all directions. Third: the partial derivatives are continuous at the point. If our function satisfies a condition, that condition does not help. Pause the video and choose. | 1. At "What should we add" [Ի՞նչ ավելացնենք] between the two conditions and the conclusion an empty line opens: 'and ... ?'. The checks and the cross go.<br>2. At "First option" [Առաջին տարբերակ] a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>3. At "If our function satisfies" [Եթե մեր ֆունկցիան] the hint 'our function satisfies it: it does not help'; formula and net pulse. **No formula of a derivative outside the origin.**<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `f(x; y) = x²y/(x² + y²)`, `f(0; 0) = 0` |
| `condition_answer` | The third. Outside the origin the denominator is not zero, and the partial derivatives exist. On every line through the origin the surface is a straight line, so the slope exists too. But the derivative in x is one half on our line, and zero at the origin itself: it is not continuous. | 1. At "The third" [Երրորդը] a check at c.<br>2. At "the denominator is not zero" [հայտարարը զրո չէ] one of the two derivatives as a formula; at "the partial derivatives exist" [մասնակի ածանցյալները գոյություն ունեն] an INK cross at a.<br>3. At "On every line through" [Սկզբնակետով անցնող ամեն] an INK line in the plane turns half round the origin, over it the straight line in the net; at "so the slope exists too" [ուրեմն թեքությունն էլ] its slope as a formula, an INK cross at b.<br>4. At "the derivative in x" [ըստ իքսի ածանցյալը] the line y = x with the values of the derivative on it, all the same.<br>5. At "at the origin itself" [հենց սկզբնակետում] the value there.<br>6. At "it is not continuous" [այն անընդհատ չէ] the two numbers with ≠ between them; option c moves into the empty line of the claim. | `(x; y) ≠ (0; 0): f'_x = 2xy³/(x² + y²)²`; `v₁² + v₂² = 1: f(tv₁; tv₂)/t = f(v₁; v₂)`; `f'_x(h; h) = 2h⁴/(4h⁴) = 1/2`; `f'_x(0; 0) = 0` |
| `theorem` | Here is the theorem: if the partial derivatives exist around a point and are continuous at the point, then the function is differentiable there. The condition is sufficient, but not necessary: if it is violated, we check by the definition. | 1. At "Here is the theorem" [Ահա թեորեմը] the claim becomes a framed card, 'Theorem 1.3'.<br>2. At "exist around a point" [գոյություն ունեն կետի շրջակայքում] row 1, 'finite', at "are continuous at the point" [կետում անընդհատ են] row 2, at "the function is differentiable" [ֆունկցիան այնտեղ] row 3 with an arrow.<br>3. Still there: the first function with its derivatives, a check at every row, 'at all points'.<br>4. At "but not necessary" [բայց ոչ անհրաժեշտ] the arrow back, crossed out in INK; small and MUTED an example that is differentiable at the origin although one derivative is not continuous there.<br>5. At "we check by the definition" [ստուգում ենք սահմանումով] the line of the definition, small, under the card. | `z'_x = 2x`, `z'_y = 2y`; `x²·sin(1/x)`, `0 for x = 0`; `E/ρ → 0` |
| `steps` | This check has three steps. First: we find the partial derivatives at the point. Second: we write down the equation of the only candidate. Third: we divide the error by the distance. To say «no», one bad direction is enough; to say «yes», we need a bound, for all nearby points at once. | 1. At "This check has three steps" [Այդ ստուգումը երեք քայլ] the card with three numbered rows, empty.<br>2. At "First" [Առաջին՝] row 1, small behind it 'one of them is missing or not finite: not differentiable'.<br>3. At "Second" [Երկրորդ՝] row 2.<br>4. At "Third" [Երրորդ՝] row 3 with a question mark.<br>5. At "To say «no»" [«Ոչ» ասելու համար] under row 3: 'no: one direction', beside it the RED share of the second surface.<br>6. At "to say «yes»" [«այո» ասելու համար] 'yes: a bound for all points near P₀', beside it the share of the first surface. | `f'_x(P₀)`, `f'_y(P₀)`; `Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy`; `E/ρ → 0 ?`; `E/ρ = 1/(2√2)`; `E/ρ = ρ → 0` |
| `task_ask` | Now it is your turn. The formula is almost the same, but the numerator is x squared times y squared. At the origin the value is zero again. Does this surface have a tangent plane at that point? Pause the video and solve. | The card of the three steps stays, smaller, its rows empty again.<br>1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'; in the lens only the two axes. **No surface, no plane.**<br>2. At "almost the same" [գրեթե նույնն է] the second function small and MUTED, under it the new one with an empty numerator.<br>3. At "the numerator is" [համարիչը իքս քառակուսի] the numerator, at "At the origin" [Սկզբնակետում արժեքը] the value there.<br>4. At "Does this surface have" [ունի՞ շոշափող] the question.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `p(x; y) = x²y²/(x² + y²)`, `p(0; 0) = 0`; `ρ = √(x² + y²)`; `Z = ?`; `E/ρ → 0 ?` |
| `task_answer` | Yes, the horizontal plane. On the axes the height is zero again, and the candidate is the same. X squared is not greater than the denominator, so the height is not greater than y squared, and that not greater than the square of the distance. Let us divide by the distance: the ratio is not greater than the distance and goes to zero. Under the microscope this surface flattens. | 1. At "Yes, the horizontal plane" [Այո՝ հորիզոնական] the BLUE net and the ORANGE plane in the lens, a check at the question.<br>2. At "On the axes" [Առանցքների վրա] row 1 is filled, at "the candidate is the same" [թեկնածուն նույնն է] row 2.<br>3. At "is not greater than the denominator" [հայտարարից մեծ չէ] the fraction with x² alone, at most 1.<br>4. At "not greater than y squared" [մեծ չէ իգրեկի քառակուսուց] the first link of the chain, at "the square of the distance" [հեռավորության քառակուսուց] the second.<br>5. At "Let us divide" [Բաժանենք հեռավորության] row 3 with the bound, at "goes to zero" [ձգտում է զրոյի] its limit, a check.<br>6. At "Under the microscope" [Մանրադիտակի տակ] **high point 3, the same frame again:** the zoom from 1 to 100, the net sinks into the plane; right why, one line for any t. **hold 1 s** | `p(x; 0) = 0`, `p(0; y) = 0`; `Z = 0`; `0 ≤ x²/(x² + y²) ≤ 1`; `p = y²·x²/(x² + y²) ≤ y² ≤ ρ²`; `0 ≤ E/ρ ≤ ρ²/ρ = ρ → 0`; `p(tx; ty) = t²·p(x; y)`; `× 1`, `× 100` |
| `takeaway` | Let us sum up. From the partial derivatives we get only a candidate. It is the tangent plane if the error goes to zero even compared with the distance, however we approach the point. For this it is enough that the partial derivatives are continuous at the point. | The takeaway card; **its top line with the conditions is there from the first frame.**<br>1. At "From the partial derivatives" [Մասնակի ածանցյալներից ստանում] line 1, ORANGE.<br>2. At "It is the tangent plane if" [Այն շոշափող հարթություն է] line 2, its RED part at "the error goes to zero" [սխալանքը ձգտում է].<br>3. At "For this it is enough" [Դրա համար բավական է] line 3; at "are continuous" [կետում անընդհատ լինեն] under it line 4 with the small picture of the second surface. **hold 1 s** | `Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy`; `E = z - Z`; `ρ → 0: E/ρ → 0`; `x²y/(x² + y²)` |
| `closing` | A question to think about at home, write the answer in the comments. The numerator is x cubed times y, the denominator x to the fourth plus y squared. At the origin the value is zero, and the slope in all directions is zero too. Is the horizontal plane a tangent plane there? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gives way to its smaller version at the left (words of size 22), it stays to the end; on the right the closing card.<br>2. At "The numerator" [Համարիչը] the numerator, at "the denominator" [հայտարարը] the denominator.<br>3. At "At the origin" [Սկզբնակետում արժեքը] the value, at "the slope in all directions" [բոլոր ուղղություններով] the slope.<br>4. At "Is the horizontal plane" [Արդյո՞ք հորիզոնական] the question in full and 'Justify your answer'. **Formulas only: no surface, no way, no curve.** **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `q(x; y) = x³y/(x⁴ + y²)`, `q(0; 0) = 0`; `v₁² + v₂² = 1: q(tv₁; tv₂)/t → 0`; `Z = 0 ?` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds and 0,35 s after each beat (`check_numbers.py` prints
them). They are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `estimate_ask` | compute | 1:19 | 1:19 | 8 s | puts the increments into the formula of the plane and finds the error |
| 2 | `predict_ask` | predict | 2:36 | 1:09 | 6 s | decides what two slopes equal to 0 allow one to say about a covered surface |
| 3 | `diagonal_ask` | compute | 3:31 | 0:48 | 8 s | computes the height on the line y = x and its share of the distance |
| 4 | `condition_ask` | repair a claim | 5:52 | 2:12 | 8 s | finds the missing hypothesis by testing three conditions on the counterexample |
| 5 | `task_ask` | final task | 7:24 | 1:24 | 8 s | goes through the three steps for a new function and decides |

**What each answer is used for, and the likely wrong answers:**

1. Z = 2,6 and 0,05. Likely wrong: **6,6** (the coordinates 1,1 and 1,2 put in for the increments; the plane counts from the point), **2,3** (the increments added without the
   slopes), **2,65** (the surface itself computed once more). Used at once: 0,05 = 0,1² + 0,2² is the square of the distance, and the next beat compares exactly this error with the distance.
2. Right: c. **a** is tempting because a minute ago two slopes did give the plane that the microscope showed; but there the surface was known, here only two lines of it are.
   **b** forgets that a tilted plane has a slope along at least one axis, while both are 0. Used at once: only one plane, Z = 0, has to be tested, and it has to be tested in other directions.
3. h/2, the ratio is 1/(2√2), about 0,35, and it does not go to 0. Likely wrong: **"it goes to 0, because the height does"** (the distance goes to 0 just as fast), **1/2** (divided by h, one leg, and
   not by the distance h√2), **"the height is 1/2"** (one h lost when cancelling). Used at once: the picture under the microscope cannot become flat, and the share 0,354 comes back in `claim` and `steps`.
4. Right: c. **a** is tempting because the theorem does ask for derivatives around the point; alone it is not enough. **b** is tempting because the video has just said "two directions only", so all
   directions seem to be the repair. The hint gives the method: our function satisfies a and b and is still not differentiable. Used at once: c becomes the theorem.
5. Yes, Z = 0. Likely wrong: **"no, it is almost the same function"** (the numerator has one more factor y, so the height is of the size ρ², not ρ), **"yes, because both slopes are 0"** (right word, but only step 2:
   the slip of stop 2 again), **"yes, because on y = x the ratio goes to 0"** (it does, h/(2√2); one good direction does not prove it, the bound does).

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'What will the microscope show at the origin?' a) 'certainly a horizontal plane' b) 'a tilted plane is possible too' c) 'a horizontal plane or no plane' |
| `condition_ask` | 'f is continuous at P₀, both partial derivatives exist at P₀, and ... ? Then f is differentiable at P₀.' a) 'they exist at all points near P₀ too' b) 'the slope exists in all directions' c) 'they are continuous at P₀' |
| `task_ask` | 'Is there a tangent plane at the origin?' '1. partial derivatives' '2. candidate Z' '3. E/ρ → 0 ?' |

## Takeaway card

Top line, from the first frame: f is defined around P₀ and has finite partial derivatives at P₀.

1. the only candidate: Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy;
2. it is the tangent plane (f is differentiable) if E/ρ → 0 when ρ → 0, where E = z - Z;
3. enough: the partial derivatives exist around P₀ and are continuous at P₀;
4. not enough: that they exist, see x²y/(x² + y²) at the origin.

## Final task

p = x²y²/(x² + y²), 0 at the origin. On both axes p = 0, so both partial derivatives are 0 and the candidate is Z = 0. The fraction x²/(x² + y²) is at most 1, so
0 ≤ p ≤ y² ≤ ρ² and 0 ≤ E/ρ ≤ ρ → 0: there is a tangent plane, Z = 0. The trick with the fraction stands on the screen in `claim` already, for another purpose. The sharper bound
ρ²/4 of the brief is not needed. Enlarged t times nearer the surface is t times flatter; the second surface, one factor y less, did not change at all.

## Closing question (not answered in the video)

x³y/(x⁴ + y²), 0 at the origin: the slope is 0 in all directions, is Z = 0 the tangent plane? The answer is in `BRIEF.md` for us and is computed in
`check_numbers.py`; it is never shown or said, and it does not stand in this file. The words that help are in the video: "however we approach the point" and "for all nearby points at
once". For the build: no curved way to the origin anywhere in the video, and the BLUE curve in the lens of `hook` is not one that could serve as a hint (take a piece of a sine).

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերևույթը մանրադիտակի տակ / Դիֆերենցելիություն և շոշափող հարթություն |
| `hook` | եթե ածանցյալը վերջավոր է / Ո՞ր հարթությունն է սա |
| the lens | քայլ / բարձրությունները՝ 1 : 2 |
| `candidate` | մակերևույթի բարձրությունը / հարթության բարձրությունը |
| `estimate_ask` | Դադար տվեք և հաշվեք |
| `estimate_answer` | հեռավորությունը (x; y) հարթության մեջ |
| `ratio`, `diagonal_answer` | հեռավորություն / բարձրություն / սխալանք / սխալանք : հեռավորություն |
| `predict_ask` | Ի՞նչ ցույց կտա մանրադիտակը սկզբնակետում / ա) անպայման հորիզոնական հարթություն / բ) հնարավոր է նաև թեք հարթություն / գ) հորիզոնական հարթություն, կամ հարթություն չի լինի / Դադար տվեք և ընտրեք |
| `predict_answer` | միակ թեկնածուն / պարտադիր չէ |
| `diagonal_ask` | երբ h → 0 / Դադար տվեք և հաշվեք |
| `microscope` | առաջին մակերևույթը |
| `definition` | f-ը որոշված է P₀ կետի շրջակայքում / f-ը դիֆերենցելի է P₀ կետում, եթե գոյություն ունեն A և B թվեր, որ / աճ / սխալանք / P₀ կետին մոտ բոլոր կետերի համար |
| `tangent` | շոշափող հարթություն |
| `claim`, `condition_ask` | «f-ը P₀ կետում անընդհատ է, երկու մասնակի ածանցյալն էլ գոյություն ունեն, ուրեմն f-ը դիֆերենցելի է» / և ... / ա) գոյություն ունեն նաև բոլոր մոտ կետերում / բ) թեքությունը գոյություն ունի բոլոր ուղղություններով / գ) P₀ կետում անընդհատ են / Մեր ֆունկցիան բավարարում է՝ ուրեմն չի օգնում / Դադար տվեք և ընտրեք |
| `theorem` | Թեորեմ 1.3 / Մասնակի ածանցյալները վերջավոր են P₀ կետի շրջակայքում / և անընդհատ են P₀ կետում / f-ը դիֆերենցելի է P₀ կետում / բոլոր կետերում |
| `steps`, `task_ask` | Ստուգում երեք քայլով / 1. մասնակի ածանցյալները P₀ կետում / չկան կամ վերջավոր չեն՝ դիֆերենցելի չէ / 2. միակ թեկնածուն / 3. սխալանքը՝ հեռավորության համեմատ / ոչ՝ մեկ ուղղություն / այո՝ գնահատական P₀ կետին մոտ բոլոր կետերի համար |
| task | Ձեր հերթն է / Սկզբնակետում կա՞ շոշափող հարթություն / Դադար տվեք և լուծեք |
| takeaway card | f-ը որոշված է P₀ կետի շրջակայքում և այդ կետում ունի վերջավոր մասնակի ածանցյալներ / Միակ թեկնածուն / Շոշափող հարթություն է, եթե / Բավական է՝ մասնակի ածանցյալները P₀ կետում անընդհատ են / Բավական չէ՝ միայն գոյություն ունեն |
| closing card | Մի հարց տանը մտածելու համար / Բոլոր ուղղություններով թեքությունը 0 է / Արդյո՞ք Z = 0 հարթությունը շոշափող հարթություն է / Հիմնավորեք պատասխանը / Պատասխանը գրեք մեկնաբանություններում |

## Rigour, for the build

- **What "the microscope shows a plane" means.** Enlarged 1/s times, the surface over the window is (f(P₀ + s·(u; v)) - z₀)/s for u² + v² ≤ 1, and its vertical difference from the plane is abs(E)/s ≤ abs(E)/ρ at every
  point of the window. So the whole picture approaches the plane exactly when E/ρ → 0. "Becomes flat" is always said of what the eye sees or of a limit; no finite zoom makes the bowl a plane.
- **The error is vertical, the distance is taken in the (x; y) plane.** This is condition (1.5) of the source. Its definition of the tangent plane uses the perpendicular distance to the plane and the distance in
  space; for a plane that is not vertical the two are equivalent (shown there, pages 228-229). The video keeps the vertical one and does not mention the other.
- **"The only candidate"** rests on `tangent`: if A and B exist at all, they are the partial derivatives. In `predict_answer` it is said of the picture: a surface that approaches a tilted plane would have a slope different from 0 along an axis.
- **Slopes are finite.** In the course a derivative may be infinite; then there is no candidate of the form Z and f is not differentiable. The cards say 'finite'.
- **Along every line through the origin the second surface is straight,** also along y = x. It is not bent there, it only does not lie in the plane that the axes ask for.
- **`diagonal_ask` takes h > 0** so that the distance is h√2; for h < 0 height and ratio change the sign, and the ratio does not go to 0 either.
- **"Not differentiable" is not "not continuous":** `claim` shows both for the same function at the same point.
- **Theorem 1.3 is enough, not necessary:** x²·sin(1/x) (0 for x = 0) has E ≤ x² ≤ ρ², but its derivative in x has no limit at the origin.

## Notes for the build

- One helper for the lens: any f and P₀, zoom, net, plane, bar, readout, factor of heights. Net: 24 rays, circles at r = 0,2 · 2^k steps that run with the zoom and fade in at the middle and out at the edge.
  Shapes, strokes and dots as in `ma_two_vars_stage.py` and `ma_gradient_stage.py`.
- **The bowl** at (1; 1) in steps: 2u + 2v + s(u² + v²), drawn at half height. The gap at the edge of the window is s steps: about 92 pixels at zoom 1, 9 at 10 and under 1 at 100 (1080p). That is why the eye still
  sees the bend at 10 and not at 100.
- **The estimate** stands in the lens at zoom 4, at the place (0,4; 0,8) in steps, where the error 0,05 is 0,2 step and so visible. At zoom 40 the point (1,01; 1,02) stands at the same place.
- **The second surface** in steps is f(u; v) at every zoom, its largest height is 2/(3√3) ≈ 0,38 steps. In S it stands out of the plane by about 0,6 units of the screen on each side.
- **Its cover** in `predict_ask` and `diagonal_ask` must not show a shape: a flat MUTED disc a little above the plane, open along the two axes, in `diagonal_ask` also along y = x.
- **The third surface** in steps is s·p(u; v), at most s/4.
- The zoom runs with constant speed in the exponent. In `microscope` the voice names 10, 100 and 1000 faster than one a second and a half; one constant speed over the whole phrase is calmer, the words may come half a second beside the numbers.
- The RED share 0,354 is measured in the lens against the INK hypotenuse; both keep their length in `microscope`.
- `condition_answer`: the line turns once, 180°, both halves; its lift is always straight.

## Length

21 beats, 5709 Armenian characters. At 710 characters a minute 8:02 of voice, 38 s of pauses, 5 s of holds, 7,35 s between beats: **8:52.** Nine minutes are reached
below 700 characters a minute.

If it runs over, the first things to go: "a stronger microscope will not help" in `microscope`, then "under the microscope this surface flattens" in `task_answer` (the picture says both).

## Changed against the brief

1. **The title** is neutral; "two slopes are not yet a plane" is the answer to stop 2.
2. **The estimate with the plane comes first, not after the example that breaks.** So the measure "error compared with the distance" is there, with the student's own 0,05, before it is needed for the second surface; and the easy
   surface does not come back after the hard one. The first stop is therefore a calculation, the prediction is the second.
3. **Options of stop 1 of the brief changed:** "can we not say yet" would be chosen by everyone who has seen such a question before. Now c is exact (horizontal or none), b is a real mistake, and the surface is covered, so that only the two lines are known.
4. **The plane is ORANGE, not light BLUE:** as the tangent in `zoom/`, and because two blues cannot be told apart just when they merge. RED is only the error; the line y = x is INK.
5. **Stop 4 asks for the missing hypothesis,** with three candidates of which the counterexample satisfies two. The verdict on the friend's claim itself is no question any more: the second surface has just answered it.
6. **The final task uses the bound ρ²** instead of ρ²/4: one step less, and the same trick with the fraction as in `claim`.
7. **Heights of the bowl are drawn 1 : 2.** At (1; 1) the plane rises 2,83 steps on one step. The other two surfaces are true to scale. The zoom is the same for all three axes everywhere.
8. **A third microscope** at the end, the same frame: flat again.
9. **Continuity of the example** is shown with abs(f) ≤ abs(y) instead of abs(x)/2, the bound that `two_vars/` uses too.

## Wordings for the owner

Used in the script first, then the alternative. None of them is decided.

| # | used | alternative | why it is a question |
|---|------|-------------|----------------------|
| 1 | Մակերևույթը մանրադիտակի տակ (title) | Ե՞րբ ունի մակերևույթը շոշափող հարթություն | picture against question |
| 2 | միակ թեկնածուն | միակ հնարավոր հարթությունը | "candidate" for a plane; `two_vars` says it of a number |
| 3 | սխալանքը ձգտում է զրոյի նույնիսկ հեռավորության համեմատ | սխալանքն ավելի արագ է ձգտում զրոյի, քան հեռավորությունը | the same question as in `zoom` (its number 3) |
| 4 | ինչպես էլ մոտենանք կետին | որ կողմից էլ մոտենանք կետին | "from every side" can be heard as "along every line", which is not enough |
| 5 | մակերևույթը հարթվում է | մակերևույթը դառնում է գրեթե հարթ | the third surface under the microscope |
| 6 | մեկ վատ ուղղություն | մեկ ուղղություն, որտեղ դա այդպես չէ | short against exact |
| 7 | թեքությունը գոյություն ունի | թեքություն կա | A83 was given for limits, here it is said of a slope |
| 8 | իքսի և իգրեկի աճերի կրկնապատիկները | երկու անգամ իքսի աճը, գումարած երկու անգամ իգրեկի աճը | short against the reading of the formula |
