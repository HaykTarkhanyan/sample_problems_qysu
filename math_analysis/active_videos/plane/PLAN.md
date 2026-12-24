# A surface under the microscope: differentiable in two variables, tangent plane (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_plane.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding.
What differs from the brief is listed at the end. `check_numbers.py` recomputes everything in the last column, looks up every
anchor in both languages and measures the stops, the holds, the big moves and the length. In this file abs(v) stands for the
modulus, because a bar would break the table; on screen it is the usual two bars.

**Working title:** «Մակերևույթը մանրադիտակի տակ» (A surface under the microscope), second line «Դիֆերենցելիություն և շոշափող
հարթություն» (differentiability and tangent plane). The title of the brief, "two slopes are not yet a plane", would answer stop 2.

**After the video the student can:**

1. write the plane that two partial derivatives give, and estimate a value with it from the increments;
2. say what differentiable means in two variables: the ratio of the error to the distance goes to 0, however one approaches;
3. test a function at a point in three steps, and say why one bad way is enough for "no" but not one good way for "yes";
4. name the condition that is enough (continuous partial derivatives) and show a function where it fails.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 8.1.2-8.1.4 (PDF pages 224-229): the example x²y/(x² + y²), definition (1.4), A and B are the
partial derivatives, theorem 1.3, the tangent plane and condition (1.5). The bowl, the estimate, the friend's claim and the final task are ours. The section has one
figure, a bowl on its plane; the example that breaks it is only computed there.

**One thread:** the microscope shows the error as a share of the distance. For the first surface the share goes to 0 and the picture becomes flat; for the
second it stays 0,354 along one way and the picture never changes; for the third, almost the same formula, it goes to 0 again. **Both errors get small, only the ratio tells them apart.**

**Candidate and tangent plane are two names.** The plane that the partial derivatives give is called "the only candidate" until it has passed the test; only then
it is the tangent plane. The second surface has a candidate and no tangent plane.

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
| RED | the error: the vertical pieces between surface and plane, its number and its share of the distance; nothing else |
| INK | points, the two axis sections of the second surface, the line y = x, the distance, the scale bar, cards, checks and crosses |
| MUTED | axes, the mask of the second surface with its question marks, guides, tick values |

## Fixed places on the screen

- **The lens,** left: one window 5 units wide and 5,6 high with rounded edges, middle at (-4,2; 0,05), the same for all three surfaces. **One step is 0,56 units of the
  screen at every zoom.** The bowl is drawn over a disc of radius 2,3 steps, the other two over 3,8 steps: with less than two steps one does not see that it is a bowl.
- **The scale, above the lens:** at the left the zoom (`× 100`), at the right the bar of one step with its value. Nothing stands below the lens: subtitles.
- **The fence:** RED posts all round the edge of the piece, from the plane up or down to the surface. It shows the error at the edge of the window as a share of the window. Under the
  microscope it goes down for the first and the third surface and stands still for the second.
- **Heights:** in the lens of the first surface they are drawn 1 : 2, with the note 'heights 1 : 2', because its plane is steep; true to scale in the other two. The zoom
  itself is always the same factor for all three axes.
- **How a zoom is seen when the shape does not change:** the circles of the net run outwards while finer ones come in at the middle, four circles for a factor of ten; the number and
  the value of the bar run along.
- **Numbers are read from formulas, not measured in the slanted picture:** the posts show where the gap is, how large it is stands at the right.
- **Right, top:** the function. Under it the working lines. **Right column, low: the pause sign with its ring** on the right of it, the same place and look as in all
  videos of the series.

## Camera

| name | phi, theta | used for |
|------|-----------|----------|
| B | 67, -57 | the bowl: lower and more from the side, so that the bend shows against the plane |
| M | 56, -68 | the second and the third surface; the view of `two_vars`, `saddle`, `gradient` |
| S | 82, -68 | the end of `microscope`: the plane almost as a line, the surface above and below it |

**One move in the whole video:** M to S in `microscope`, 2,3 s, when the zoom has stopped. Every change between B and M falls into a dissolve.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below). **hold n s** is silence
after the last word of the beat; every hold is counted in the length, and 0,35 s after each beat. At a stop the pause sign comes
with its words, **the ring starts after the last syllable and runs for the full pause,** and the card stands still until it is empty.

<!-- beats:ma_plane -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | With one variable the derivative can be seen under a microscope: the graph approaches a straight line. And what will happen to a surface? Let us enlarge ten times: the bend is still slightly visible. A hundred times: the eye can no longer tell the surface from a plane. Which plane is this, and how can we find it? | From the first frame the title and in the lens a BLUE curve through an INK dot.<br>1. At "With one variable" [Մեկ փոփոխականի] rings run out from the dot.<br>2. At "under a microscope" [մանրադիտակի տակ] it zooms from 1 to 100 and gets straight, 'if the derivative is finite'.<br>3. At "what will happen to a surface" [ի՞նչ կլինի մակերևույթի] the curve goes; the same lens at zoom 1 with a piece of a BLUE bowl, the net with rays and circles, the dot in the middle, one line of the surface stronger and along it a thin straight dashed INK ruler: only against it the bend can be judged. No formula, no plane.<br>4. At "Let us enlarge" [Խոշորացնենք] **high point 1:** the zoom runs to 10 and rests there while the voice speaks about the bend; the circles run outwards, number and bar run along, a large zoom number at the right.<br>5. At "A hundred times" [Հարյուր անգամ] it runs on to 100 and rests.<br>6. At "Which plane is this" [Ո՞ր հարթությունն է] the question 'Which plane is this?' at the right. | `× 1`, `× 10`, `× 100`; `s = 1`, `s = 0,1`, `s = 0,01` |
| `candidate` | The height of this surface is x squared plus y squared. At our point both coordinates are one, the height is two. The partial derivatives are the slopes in the directions of the two axes; here both are two. With such slopes only one plane passes through our point. Its height is two plus twice the increments of x and of y. | The lens is back at zoom 1 (dissolve, 0,5 s), 'heights 1 : 2'.<br>1. At "The height of this surface" [Այս մակերևույթի բարձրությունը] the function at the top right.<br>2. At "At our point" [Մեր կետում] the dot gets its name and its height.<br>3. At "The partial derivatives" [Մասնակի ածանցյալները] the two derivatives as formulas.<br>4. At "here both are two" [այստեղ երկուսն էլ] their values; through the dot two straight ORANGE pieces, one along each axis, each with a small stair: 1 along, 2 up.<br>5. At "only one plane" [միայն մեկ հարթություն] the ORANGE sheet opens between the two pieces; it lies under the bowl and touches it at the dot.<br>6. At "Its height is two" [Դրա բարձրությունը երկու է] its formula and the two increments. | `z = x² + y²`; `P₀ = (1; 1)`, `z₀ = 1 + 1 = 2`; `z'_x = 2x`, `z'_y = 2y`; `z'_x(P₀) = 2`, `z'_y(P₀) = 2`; `Δx = x - 1`, `Δy = y - 1`; `Z = 2 + 2Δx + 2Δy` |
| `estimate_ask` | With the plane it is easier to compute. Let us take a point nearby: x is one point one, y is one point two. The exact height there is two point six five. What does the plane give, and how large is the error? Pause the video and compute. | 1. At "With the plane" [Հարթությամբ] the formula of Z pulses.<br>2. At "a point nearby" [մոտակա մի կետ] the zoom goes from 1 to 10; when it arrives, a MUTED vertical guide at the place of the new point, P with its coordinates at the right. **No dot on the plane, no RED.**<br>3. At "The exact height" [Ճշգրիտ բարձրությունն] the line for z.<br>4. At "What does the plane give" [Ի՞նչ է տալիս] `Z = ?`, at "how large is the error" [որքա՞ն է սխալանքը] `z - Z = ?`.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `P = (1,1; 1,2)`; `z = 1,21 + 1,44 = 2,65`; `Z = 2 + 2Δx + 2Δy`; `Δx = x - 1`, `Δy = y - 1`; `Z = ?`, `z - Z = ?`; `× 10`, `s = 0,1` |
| `estimate_answer` | Two point six. We put in not the coordinates but the increments. The error is five hundredths. Here it is always the sum of the squares of the increments: the square of the distance between the two points. | 1. At "Two point six" [Երկու ամբողջ վեց] the calculation, an ORANGE dot on the plane at the guide.<br>2. At "not the coordinates" [ոչ թե կոորդինատները] the two increments with their values; small and crossed out in INK the calculation with the coordinates.<br>3. At "The error is" [Սխալանքը հինգ] the RED piece on the guide from the plane up to the surface, its value; beside it the two heights as a small flat picture, because 0,05 is only a few pixels in the lens.<br>4. At "the sum of the squares" [աճերի քառակուսիների] the difference for any increments, then with our numbers.<br>5. At "the square of the distance" [հեռավորության քառակուսին] a small flat map: the two points, the legs Δx and Δy, the INK hypotenuse ρ. | `Δx = 0,1`, `Δy = 0,2`; `Z = 2 + 0,2 + 0,4 = 2,6`; `2 + 2·1,1 + 2·1,2 = 6,6`; `z - Z = 2,65 - 2,6 = 0,05`; `z - Z = Δx² + Δy² = ρ²`; `0,01 + 0,04 = 0,05`; `ρ = √(Δx² + Δy²)` |
| `ratio` | When the distance gets ten times smaller, the error gets a hundred times smaller. The microscope enlarges everything only ten times, and that is why the surface merges with the plane. That is, the ratio of the error to the distance goes to zero. | 1. At "the distance gets ten times smaller" [հեռավորությունը փոքրանում է] 'error E = z - Z', 'distance ρ' and a table with ρ, E, E/ρ; first row our point, second row the point ten times nearer.<br>2. At "a hundred times smaller" [հարյուր անգամ] its error.<br>3. At "The microscope enlarges" [Մանրադիտակն ամեն ինչ] the fence comes in at zoom 10, then the zoom goes from 10 to 100: the nearer point arrives exactly where the first one stood, its RED piece and the fence are ten times shorter there.<br>4. At "merges with the plane" [միաձուլվում է հարթությանը] the last column of the table.<br>5. At "the ratio of the error" [սխալանքի և հեռավորության] its general line, framed at "goes to zero" [ձգտում է զրոյի]. | `ρ ≈ 0,22: E = 0,05, E/ρ ≈ 0,22`; `P = (1,01; 1,02)`; `ρ ≈ 0,022: E = 0,0005, E/ρ ≈ 0,022`; `× 100`; `E = z - Z`; `E/ρ = ρ²/ρ = ρ → 0` |
| `predict_ask` | Now another surface, which is still covered. Only the two axes can be seen, and on them the height is zero. So at the origin both partial derivatives are zero. What can be concluded from this alone? First option: under the microscope a horizontal plane will come out. Second: a tilted plane can come out too. Third: if a plane comes out, it is horizontal. Pause the video and choose. | 1. At "another surface" [ուրիշ մակերևույթ] dissolve (0,5 s): the lens at zoom 1 with an opaque MUTED mask in front of it, '?' on its four parts. **A mask on the glass, not a cover on the surface: it shows no shape. No formula.**<br>2. At "Only the two axes" [Երևում են միայն] two slits open in the mask, in each a straight INK line at height 0, the value beside it at "the height is zero" [բարձրությունը զրո է].<br>3. At "both partial derivatives are zero" [երկու մասնակի ածանցյալն էլ] the two derivatives at the right.<br>4. At "What can be concluded" [Ի՞նչ կարելի է եզրակացնել] the question card.<br>5. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | `f(x; 0) = 0`, `f(0; y) = 0`; `f'_x(0; 0) = 0`, `f'_y(0; 0) = 0` |
| `predict_answer` | The third is right. In the direction of at least one axis a tilted plane would have a slope different from zero. So the only candidate is the horizontal plane. But in the other directions we have not checked the surface yet. | 1. At "The third is right" [Ճիշտ է երրորդը] a check at c.<br>2. At "a tilted plane" [Թեք հարթությունը] a thin tilted sheet through the origin in front of the mask: it leaves the INK line of one axis; an INK cross at b.<br>3. At "the only candidate" [միակ թեկնածուն] the sheet turns until both INK lines lie in it and is ORANGE: Z = 0, 'the only candidate'.<br>4. At "in the other directions" [մյուս ուղղություններով] the four '?' pulse; an INK cross at a. | `Z = 0 + A·Δx + B·Δy`; `A = 0, B = 0: Z = 0` |
| `diagonal_ask` | Here is the formula: the numerator is x squared times y, the denominator x squared plus y squared. Let us take a point both of whose coordinates are the same positive h. Its distance from the origin is h times root two. What is the height there, and does the ratio of the height to the distance go to zero? Pause the video and compute. | The card goes, the lens stays, still masked.<br>1. At "Here is the formula" [Ահա բանաձևը] the function with an empty fraction; at "the numerator" [համարիչը] and "the denominator" [հայտարարը] its two parts.<br>2. At "a point both of whose coordinates" [կետ, որի երկու] a third slit opens along y = x, in it only the plane and the point on it with its two legs h.<br>3. At "Its distance" [Դրա հեռավորությունը] the INK hypotenuse and its length.<br>4. At "What is the height" [Որքա՞ն է այնտեղ] the first empty place with h already put in, at "does the ratio" [բարձրության ու հեռավորության] the second one. Over the point a '?', no height.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `f(x; y) = x²y/(x² + y²)`, `f(0; 0) = 0`; `x = y = h > 0`; `ρ = √(h² + h²) = h√2`; `f(h; h) = h²·h/(h² + h²) = ?`; `f(h; h)/ρ → 0 ?`, `h → 0+` |
| `diagonal_answer` | It does not. The height is half of h, the ratio about thirty-five hundredths, however small h is. The height of the candidate is zero, so the error is exactly this height. It goes to zero, but the distance does so too, at the same speed. | 1. At "It does not" [Չի ձգտում] an INK cross at the second question.<br>2. At "half of h" [հաշի կեսն է] the first calculation; over the point a RED post, from the origin to its top a thin INK line.<br>3. At "about thirty-five hundredths" [մոտ երեսունհինգ] the second calculation.<br>4. At "however small" [որքան էլ փոքր] h runs from 2 to 0,2 and on to 0,02: the triangle shrinks and keeps its shape, RED posts stay behind and all end on one straight line; three rows of a table, the last column always the same.<br>5. At "the error is exactly this height" [սխալանքը հենց այս] the error as an equality.<br>6. At "at the same speed" [նույն արագությամբ] the last column pulses. | `f(h; h) = h³/(2h²) = h/2`; `f(h; h)/ρ = (h/2)/(h√2) = 1/(2√2) ≈ 0,354`; `h = 2: 1`; `h = 0,2: 0,1`; `h = 0,02: 0,01`; `E = f(h; h) - 0 = f(h; h)` |
| `microscope` | Let us uncover the surface and put it under the same microscope. Ten times. A hundred times. A thousand times. The numbers change, but the picture does not: the height gets smaller exactly as many times as the distance. No plane comes out. The partial derivatives spoke about two directions only. | **High point 2, in the same frame as high point 1.**<br>1. At "Let us uncover" [Բացենք մակերևույթը] the mask goes, the BLUE net grows from the two axes, then the RED fence; plane and line y = x stay. The marked point stays at the same place of the lens, so at every zoom it is a nearer point: its h runs along at the right.<br>2. At "the same microscope" [նույն մանրադիտակի] the zoom starts; it passes 10 at "Ten times" [Տասն անգամ], 100 at "A hundred times" [Հարյուր անգամ], runs on over "A thousand times" [Հազար անգամ] and "The numbers change" [Թվերը փոխվում են] and rests at 1000 with "but the picture does not" [իսկ պատկերը՝ ոչ]. The large number stands where it stood in `hook`. The circles run outwards, the bar runs along, **surface and fence stand still.**<br>3. At "the height gets smaller" [բարձրությունը փոքրանում է] why: one line for any t.<br>4. At "No plane comes out" [Հարթություն չի ստացվում] **camera M to S:** the plane is almost a line, the net stands out above and below it.<br>5. At "spoke about two directions" [խոսում էին միայն երկու] the two axis lines pulse: they lie in the plane. **hold 1 s** | `× 10`, `× 100`, `× 1000`; `f(tx; ty) = t·f(x; y), t > 0`; `x = y = h > 0: E/ρ ≈ 0,354` |
| `definition` | A function is called differentiable at a point if its increment consists of three parts: some number times the increment of x, some number times the increment of y, and an error that goes to zero even compared with the distance, however we approach the point. | Dissolve (0,5 s) to the first surface at zoom 1 in B, without numbers: it stands for any function. The card takes the right column, piece by piece. In the lens the level of P₀ (a MUTED disc with the two axis directions) and on it P with its distance ρ.<br>1. At "A function is called" [Ֆունկցիան կետում կոչվում է] 'f is defined around P₀ and is called differentiable at P₀ if there are numbers A, B with'.<br>2. At "its increment" [աճը կազմված է] the increment; over P an INK bracket from the level of P₀ to the surface.<br>3. At "some number times the increment of x" [ինչ-որ թիվ անգամ իքսի] the first ORANGE piece over P, at "some number times the increment of y" [ինչ-որ թիվ անգամ իգրեկի] the second one on top of it, up to the plane.<br>4. At "an error" [սխալանք, որը] the RED piece on top, from the plane to the surface.<br>5. At "even compared with the distance" [նույնիսկ հեռավորության] the zoom runs from 1 to 10: P is a nearer point at every moment, **its ρ keeps its length in the lens and the RED piece gets shorter**; the live ratio at the right. This is the ratio, not only the error.<br>6. At "however we approach" [ինչպես էլ մոտենանք] the fence: for this surface the ratio is the distance itself, at every point. | `P₀ = (x₀; y₀)`; `Δz = f(x₀ + Δx; y₀ + Δy) - f(x₀; y₀)`; `Δz = A·Δx + B·Δy + E`; `ρ = √(Δx² + Δy²)`; `ρ → 0: E/ρ → 0`; `E = ρ²: E/ρ = ρ → 0` |
| `tangent` | When we move in the direction of an axis, one of the increments is zero, so these two numbers are exactly the partial derivatives. The candidate is called the tangent plane only if it passes this test. The candidate of the second surface did not. | 1. At "in the direction of an axis" [Առանցքի ուղղությամբ] P moves onto the line through P₀ in the direction of the x axis; the second ORANGE piece shrinks to nothing.<br>2. At "one of the increments is zero" [աճերից մեկը զրո է] the quotient, under it why its last term goes to 0.<br>3. At "exactly the partial derivatives" [հենց մասնակի ածանցյալներն] A, and in the same way B.<br>4. At "The candidate is called" [Թեկնածուն կոչվում է] the sheet with its formula, 'the only candidate'; at "only if it passes this test" [միայն եթե անցնում է] the test in a frame and behind it the name 'tangent plane'.<br>5. At "The candidate of the second" [Երկրորդ մակերևույթի] its line with the way and the ratio, an INK cross. | `Δy = 0, Δx ≠ 0: ρ = abs(Δx)`; `Δz/Δx = A + E/Δx`; `abs(E/Δx) = abs(E)/ρ → 0`; `A = f'_x(P₀)`, `B = f'_y(P₀)`; `Z = z₀ + A·Δx + B·Δy`; `abs(z - Z)/ρ → 0`; `x = y = h > 0: E/ρ = 1/(2√2)` |
| `claim` | My friend claims: if a function is continuous at a point and the partial derivatives exist, then it is differentiable. But the second function is continuous at the origin, has partial derivatives, and is not differentiable. What is missing? | 1. At "My friend claims" [Ընկերս պնդում է] the claim in quotation marks: two conditions, one below the other, and the conclusion.<br>2. At "But the second function" [Բայց երկրորդ ֆունկցիան] the lens with the second surface in M (dissolve, 0,5 s), its formula; at "is continuous at the origin" [սկզբնակետում անընդհատ է] the bound, a check at the first condition.<br>3. At "has partial derivatives" [մասնակի ածանցյալներ ունի] a check at the second one.<br>4. At "is not differentiable" [դիֆերենցելի չէ] an INK cross at the conclusion.<br>5. At "What is missing" [Ի՞նչն է պակասում] between conditions and conclusion an empty line opens: 'and ... ?'. | `abs(f(x; y)) = abs(y)·x²/(x² + y²) ≤ abs(y) → 0 = f(0; 0)`; `f'_x(0; 0) = 0`, `f'_y(0; 0) = 0` |
| `partial_ask` | Let us look at the derivative in x. At the origin it is zero, at the other points it is this fraction. Compute it on the same line, where y equals x. What problem does this derivative have at the origin? Pause the video and compute. | The claim stays as one small line at the top.<br>1. At "the derivative in x" [ըստ իքսի ածանցյալին] its name; at "At the origin it is zero" [Սկզբնակետում այն զրո է] the value there, at "this fraction" [այս կոտորակը] the formula for the other points.<br>2. At "on the same line" [նույն ուղղի վրա] the line y = x in the plane, INK; `x = y = h` with an empty place.<br>3. At "What problem" [Ի՞նչ խնդիր ունի] the question.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `f'_x(0; 0) = 0`; `(x; y) ≠ (0; 0): f'_x = 2xy³/(x² + y²)²`; `f'_x(h; h) = ?`, `h ≠ 0` |
| `partial_answer` | On this line it is one half, however close we come to the origin, and at the origin itself zero. So the derivative is not continuous there. Exactly this condition was missing. | 1. At "it is one half" [այն մեկ երկրորդ է] the calculation; on the line in the lens the values at three points, each nearer than the one before, all the same.<br>2. At "at the origin itself" [հենց սկզբնակետում] the value at the origin, beside the dot.<br>3. At "is not continuous there" [անընդհատ չէ] the two numbers with ≠ between them.<br>4. At "Exactly this condition" [Հենց այս պայմանն] the claim is back, the missing condition moves into its empty line. | `f'_x(h; h) = 2h⁴/(4h⁴) = 1/2`; `1/2 ≠ 0 = f'_x(0; 0)` |
| `theorem` | Here is the theorem: if the partial derivatives exist around a point and are continuous at the point, then the function is differentiable there. The condition is sufficient, but not necessary: if it is violated, we go back to the definition. | 1. At "Here is the theorem" [Ահա թեորեմը] the claim becomes a framed card, 'Theorem 1.3'.<br>2. At "exist around a point" [գոյություն ունեն կետի շրջակայքում] row 1, 'finite', at "are continuous at the point" [կետում անընդհատ են] row 2, at "the function is differentiable" [ֆունկցիան այնտեղ] an arrow and row 3.<br>3. At "The condition is sufficient" [Պայմանը բավարար է] the arrow pulses, at "but not necessary" [բայց ոչ անհրաժեշտ] the arrow back, crossed out in INK.<br>4. At "we go back to the definition" [վերադառնում ենք սահմանմանը] the line of the definition under the card. | `ρ → 0: E/ρ → 0` |
| `steps` | In that case the check has three steps. First: we find the partial derivatives at the point. Second: we write down the equation of the only candidate. Third: we divide the error by the distance. To say «no», one way along which the ratio does not go to zero is enough. To say «yes», we need a bound, for all nearby points at once. | 1. At "the check has three steps" [ստուգումը երեք քայլ] the card with three numbered rows, empty.<br>2. At "First" [Առաջին՝] row 1, small under it 'one of them is missing or infinite: not differentiable'.<br>3. At "Second" [Երկրորդ՝] row 2.<br>4. At "Third" [Երրորդ՝] row 3 with a question mark.<br>5. At "To say «no»" [«Ոչ» ասելու համար] 'no: one way along which it does not go to 0', behind it the way and the ratio of the second surface.<br>6. At "To say «yes»" [«Այո» ասելու համար] 'yes: a bound for all points near P₀', behind it the ratio of the first surface. | `f'_x(P₀)`, `f'_y(P₀)`; `Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy`; `E/ρ → 0 ?`; `x = y = h > 0: E/ρ = 1/(2√2)`; `E/ρ = ρ → 0` |
| `task_ask` | Now it is your turn. The formula is almost the same, but the numerator is x squared times y squared. At the origin the value is zero again. Find the candidate, bound the height and say: does this surface have a tangent plane at the origin? Pause the video and solve. | 1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'; in the lens only the two axes. **No surface, no plane.**<br>2. At "almost the same" [գրեթե նույնն է] the new function with an empty numerator; at "the numerator is" [համարիչը իքս քառակուսի] the numerator, then the same function with y² in front, as a hint; at "At the origin" [Սկզբնակետում արժեքը] the value there.<br>3. At "Find the candidate" [Գտեք թեկնածուն] the first empty place, at "bound the height" [գնահատեք բարձրությունը] the second one, 'for all points', at "does this surface have" [ունի՞ այս մակերևույթը] the question.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. | `p(x; y) = x²y²/(x² + y²)`, `p(0; 0) = 0`; `p = y²·x²/(x² + y²)`; `Z = ?`; `0 ≤ p ≤ ?`; `E/ρ → 0 ?`; `ρ = √(x² + y²)` |
| `task_answer` | Yes, the horizontal plane. On the axes the height is zero again, and the candidate is the same. The fraction is not greater than one, so the height is not greater than y squared, and that not greater than the square of the distance. Let us divide by the distance: the ratio is not greater than the distance and goes to zero. | 1. At "Yes, the horizontal plane" [Այո՝ հորիզոնական] the BLUE net and the ORANGE plane in the lens, a check at the question.<br>2. At "the candidate is the same" [թեկնածուն նույնն է] the first place is filled.<br>3. At "The fraction is not greater" [Կոտորակը մեկից մեծ չէ] the fraction of the hint in a frame, 'at most 1'.<br>4. At "not greater than y squared" [մեծ չէ իգրեկի քառակուսուց] the second place is filled, at "the square of the distance" [հեռավորության քառակուսուց] the chain goes on.<br>5. At "Let us divide" [Բաժանենք հեռավորության] the ratio with its bound; in the lens **high point 3, the same frame again:** the fence, then the zoom from 1 to 100, net and fence sink into the plane.<br>6. At "goes to zero" [ձգտում է զրոյի] the limit, a check, 'tangent plane'. **hold 1 s** | `p(x; 0) = 0`, `p(0; y) = 0`; `Z = 0`; `0 ≤ x²/(x² + y²) ≤ 1`; `0 ≤ p ≤ y² ≤ ρ²`; `0 ≤ E/ρ ≤ ρ²/ρ = ρ → 0`; `× 1`, `× 100` |
| `takeaway` | Let us sum up. From the partial derivatives we get only a candidate. It is the tangent plane if the ratio of the error to the distance goes to zero, however we approach the point. It is enough that the partial derivatives exist around the point and are continuous at the point. | The takeaway card; **its top line with the conditions is there from the first frame.**<br>1. At "From the partial derivatives" [Մասնակի ածանցյալներից ստանում] line 1, ORANGE.<br>2. At "It is the tangent plane if" [Այն շոշափող հարթություն է] line 2, framed at "goes to zero" [ձգտում է զրոյի].<br>3. At "It is enough" [Բավական է, որ] line 3 with both clauses.<br>4. At "are continuous" [կետում անընդհատ լինեն] line 4 with a small picture of the second surface. **hold 1 s** | `Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy`; `E = z - Z`; `ρ → 0: E/ρ → 0`; `x²y/(x² + y²)` |
| `closing` | A question to think about at home, write the answer in the comments. The numerator is x cubed times y, the denominator x to the fourth plus y squared, and at the origin the value is zero. Along any straight line through the origin the slope at that point is zero. Is the horizontal plane a tangent plane there? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gives way to its smaller version at the left (words of size 22), it stays to the end; on the right the closing card.<br>2. At "The numerator" [Համարիչը] the numerator, at "the denominator" [հայտարարը] the denominator, at "at the origin the value" [սկզբնակետում արժեքը] the value.<br>3. At "Along any straight line" [Սկզբնակետով անցնող ցանկացած] the slopes.<br>4. At "Is the horizontal plane" [Արդյո՞ք հորիզոնական] the question in full and 'Justify your answer'. **Formulas only: no surface, no way, no curve.** **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `q(x; y) = x³y/(x⁴ + y²)`, `q(0; 0) = 0`; `v₁² + v₂² = 1: q(tv₁; tv₂)/t → 0`; `Z = 0 ?` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds and 0,35 s after each beat (`check_numbers.py` prints
them). They are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `estimate_ask` | compute | 1:19 | 1:19 | 8 s | puts the increments into the formula of the plane and finds the error |
| 2 | `predict_ask` | conclude | 2:38 | 1:11 | 6 s | decides what two slopes equal to 0 allow one to say about a covered surface |
| 3 | `diagonal_ask` | compute | 3:30 | 0:46 | 8 s | computes the height at (h; h) and its share of the distance |
| 4 | `partial_ask` | compute, find the fault | 5:38 | 1:59 | 8 s | computes a partial derivative on a line and says what is wrong with it at the origin |
| 5 | `task_ask` | final task | 7:08 | 1:22 | 8 s | finds candidate and bound for a new function and decides |

**What each answer is used for, and the likely wrong answers:**

1. Z = 2,6 and 0,05. Likely wrong: **6,6** (the coordinates 1,1 and 1,2 put in for the increments; the plane counts from the point), **2,3** (the increments added without the
   slopes), **2,65** (the surface itself computed once more). Used at once: 0,05 = 0,1² + 0,2² is the square of the distance, and the next beat compares exactly this error with the distance.
2. Right: c. **a** is tempting because a minute ago two slopes did give the plane that the microscope showed; but there the surface was known, here only two lines of it are.
   **b** forgets that a tilted plane has a slope along at least one axis, while both are 0. Used at once: only one plane, Z = 0, has to be tested, and it has to be tested in other directions.
3. h/2, the ratio is 1/(2√2), about 0,35, and it does not go to 0. Likely wrong: **"it goes to 0, because the height does"** (the distance goes to 0 just as fast), **1/2** (divided by h, one leg, and
   not by the distance h√2), **"the height is 1/2"** (one h lost when cancelling). Used at once: the picture under the microscope cannot become flat; the ratio comes back, always with its way
   x = y = h > 0, in `tangent` and `steps`.
4. 1/2 everywhere on the line, 0 at the origin: the derivative is not continuous there. Likely wrong: **"nothing is wrong, both exist"** (that is the friend's claim again), **0** ("the numerator goes to 0": the denominator does so
   just as fast, both are of degree 4), **"it does not exist at the origin"** (it does, the value is given). Used at once: the condition that was missing in the claim, then the theorem.
5. Z = 0, 0 ≤ p ≤ y² (or ρ², or ρ²/4), and yes. Likely wrong: **"no, it is almost the same function"** (the numerator has one more factor y, so the height is of the size ρ², not ρ), **"yes, because both slopes are 0"** (right word, but only
   step 2), **"yes, because at (h; h) the ratio goes to 0"** (it does, h/(2√2); one good way does not prove it, the bound does).

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'What can be concluded from this alone?' a) 'a horizontal plane will come out' b) 'a tilted plane can come out too' c) 'if a plane comes out, it is horizontal' |
| `partial_ask` | 'f'_x(h; h) = ?' 'What problem does f'_x have at the origin?' |
| `task_ask` | '1. the candidate: Z = ?' '2. for all points: 0 ≤ p ≤ ?' '3. Is there a tangent plane at the origin?' |

## Takeaway card

Top line, from the first frame: f is defined around P₀ and has finite partial derivatives at P₀.

1. the only candidate: Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy;
2. it is the tangent plane (f is differentiable) if E/ρ → 0 when ρ → 0, where E = z - Z;
3. enough: the partial derivatives exist around P₀ and are continuous at P₀;
4. not enough: that they exist, see x²y/(x² + y²) at the origin.

Lines 1 to 3 with all their clauses stand on the small card of the last frame as well.

## Final task

p = x²y²/(x² + y²), 0 at the origin. On both axes p = 0, so both partial derivatives are 0 and the candidate is Z = 0. The hint on the card is p = y²·x²/(x² + y²); the fraction is at most 1, so
0 ≤ p ≤ y² ≤ ρ² and 0 ≤ E/ρ ≤ ρ → 0: there is a tangent plane, Z = 0. The sharper bound ρ²/4 of the brief is not needed. Enlarged t times nearer the surface is t times flatter; the second surface, one factor
y less, did not change at all.

## Closing question (not answered in the video)

x³y/(x⁴ + y²), 0 at the origin: along every straight line through the origin the slope at the origin is 0, is Z = 0 the tangent plane? The answer is in `BRIEF.md` for us and is computed in
`check_numbers.py`; it is never shown or said, and it does not stand in this file. The words that help are in the video and on the card beside the question: "however we approach the point", E/ρ → 0. For the
build: no curved way to the origin anywhere in the video, and the BLUE curve in the lens of `hook` is a piece of a sine.

## Words on screen (Armenian)

They stand together at the top of `animations/scenes/ma_plane_narrated.py` (the dictionary `W` and the lists under it). Letters and signs (z, Z, E, ρ, P₀, A, B) are formulas on the screen; the voice names none of them.

## Rigour, for the build

- **What "the microscope shows a plane" means.** Enlarged 1/s times, the surface over the window is (f(P₀ + s·(u; v)) - z₀)/s for u² + v² ≤ R² (R = 2,3 or 3,8), and its vertical difference from the plane is abs(E)/s ≤ R·abs(E)/ρ at every
  point of the window. So the whole picture approaches the plane exactly when E/ρ → 0. "Becomes flat" is always said of what the eye sees or of a limit; no finite zoom makes the bowl a plane.
- **The raw error goes to 0 for the second surface too.** Every picture that is meant to show differentiability shows the ratio: the distance keeps its length in the lens, the RED piece gets shorter.
- **The error is vertical, the distance is taken in the (x; y) plane.** This is condition (1.5) of the source. Its definition of the tangent plane uses the perpendicular distance to the plane and the distance in
  space; for planes of the form Z = z₀ + A·Δx + B·Δy (not vertical) the two are equivalent (shown there, pages 228-229). All statements about existence are about planes of this form; the formula of Z stands beside them.
- **"The only candidate"** rests on `tangent`: if A and B exist at all, they are the partial derivatives. In `predict_answer` it is said of the picture: a surface that approaches a tilted plane would have a slope different from 0 along an axis.
- **Every time the ratio 1/(2√2) stands on the screen its way x = y = h > 0 stands with it.** On the axes the ratio is 0, on the other half of the line it is -1/(2√2).
- **Slopes are finite.** In the course a derivative may be infinite; then there is no candidate of the form Z and f is not differentiable. The cards say 'finite'.
- **"Not differentiable" is not "not continuous":** `claim` shows both for the same function at the same point.
- **Theorem 1.3 is enough, not necessary.** The voice says it, no example is shown (the source has one on page 226).

## Notes for the build

- **The bowl** at (1; 1) in steps: 2u + 2v + s(u² + v²), drawn at half height. The gap at the edge of the window is 5,3·s steps: about 184 pixels at zoom 1, 18 at 10 and 2 at 100 (1080p). That is why the eye still
  sees the bend at 10 and not at 100.
- **The estimate** stands in the lens at zoom 10, at the place (1; 2) in steps, where the error 0,05 is half a step and so visible. At zoom 100 the point (1,01; 1,02) stands at the same place.
- **The second surface** in steps is f(u; v) at every zoom. The marked point is (2; 2) in steps, so h = 2s: 2 at zoom 1, 0,2 at 10. The circles of the net stand at the true distances 10^(k/4); at 1, 10, 100 and 1000 the net is
  therefore exactly the same picture.
- **The third surface** in steps is s·p(u; v).
- The plane lies under the bowl and the third surface everywhere, and the camera is above it, so it is painted before them; for the second surface the net is cut at the height 0 and painted below, plane, above.
- The names 10, 100 and 1000 are keyframes of one smooth zoom (`legs`), taken from the clip.
- **The picture answers the voice** (round of 24 Dec, after the first full version; no words, numbers or places changed). A quiet light (`lamp`) stands behind the line that is spoken and moves on with the voice: before stop 1, theorem, steps,
  takeaway, closing question. In the lens: a line turns through all directions between the axes (predict_answer); each condition of the claim shows itself at its words, point, two axes, plane (claim); a neighbourhood opens and the
  conditions go out for a moment (theorem); the point walks in on y = x and error : distance stays, then all near points at once (steps); the height, its distance, and under the zoom the height goes while the distance stays (task_answer).

## Length

21 beats, 5512 Armenian characters. At 710 characters a minute 7:45 of voice, 38 s of pauses, 5 s of holds, 7,35 s between beats: **8:36.** Nine minutes are reached
below 676 characters a minute.

If it runs over, the first things to go: "the candidate of the second surface did not" in `tangent`, then "again" and "the candidate is the same" in `task_answer`.

**Cut against version 1:** "a stronger microscope will not help" and the run to 10 000 in `microscope`; the two shrinking bars in `diagonal_answer`; "let us say this precisely" in `definition`; the three candidate conditions of the old stop 4 with their two
refutations; the derivatives of the bowl and the example for "not necessary" in `theorem`; "under the microscope this surface flattens" in `task_answer` (the picture says it); the zoom on to 400 in `ratio`.

## Changed against the brief

1. **The title** is neutral; "two slopes are not yet a plane" is the answer to stop 2.
2. **The estimate with the plane comes first, not after the example that breaks.** So the measure "error compared with the distance" is there, with the student's own 0,05, before it is needed for the second surface; and the easy
   surface does not come back after the hard one. The first stop is therefore a calculation, the prediction is the second.
3. **Stop 1 of the brief asks for a conclusion now,** not for an outcome that the evidence does not decide. "Can we not say yet" would be chosen by everyone who has seen such a question before; c is exact, b is a real mistake, and the surface is masked.
4. **The plane is ORANGE, not light BLUE:** as the tangent in `zoom/`, and because two blues cannot be told apart just when they merge. RED is only the error; the line y = x is INK.
5. **The slip became a claim with a hole.** The second surface has just refuted "continuous and partial derivatives, therefore differentiable", so this is no question any more. The student computes the derivative on y = x and finds what is missing.
6. **The final task uses the bound y² ≤ ρ²** instead of ρ²/4: one step less.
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
| 5 | եթե հարթություն ստացվի, այն հորիզոնական է | եթե ընդհանրապես հարթություն կա, այն հորիզոնական է | option c of stop 2 |
| 6 | երկու կոորդինատն էլ նույն դրական հաշն է | երկու կոորդինատն էլ հավասար են հաշի, հաշը դրական է | short against slow |
| 7 | Թեկնածուն կոչվում է շոշափող հարթություն, միայն եթե անցնում է այս ստուգումը | միայն այն դեպքում, երբ | a plane that "passes a test" |
| 8 | իքսի և իգրեկի աճերի կրկնապատիկները | երկու անգամ իքսի աճը, գումարած երկու անգամ իգրեկի աճը | short against the reading of the formula |
