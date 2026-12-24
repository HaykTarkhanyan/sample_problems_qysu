# How many cones of water fill the bowl (script, version 2)

The script of the video `ma_volume`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_volume.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding. What
differs from the brief is listed at the end. Coordinates and sizes are decided in the build. Not seen by the owner yet.

`python -I math_analysis/active_videos/volume/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors in both languages, searches plan and narration for listed strings that would give an answer
away before its stop, and checks the stops, the big moves and the length.

**Working title:** «Քանի՞ բաժակ ջրով կլցվի թասը» (How many cups of water fill the bowl?), second line «Մարմնի ծավալը հատույթներով»
(the volume of a body from its sections).

**After the video the student can:**

1. find a volume from the areas of its sections, V = ∫ P(x) dx, and say why this is true (two sums that close in);
2. say why the cone is a third of the cylinder and not a half;
3. compare two volumes without computing them, by comparing sections;
4. choose the cutting plane for a body that has no formula, here two crossed cylinders.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 6.2.3-6.2.4 (PDF pages 180-182): formula (2.2) and its proof, bodies of
revolution, the cone. The book has one small sketch there. Bowl and cup, the slip and the crossed cylinders are ours. The video
works without the book. Sister video: `ma_darboux` (lower and upper sums), same words and same colours for the two sums.

## The thread

The bowl takes two cups. The picture shows it in the first minute, the reason needs the whole video: the sections of the bowl and of
the cylinder without the cone are equal at every height (`rise`), equal sections give equal volumes (`shift`, `integral`), and the
cone is a third (`cone_answer`). The two wrong guesses are answered on the way: three cups fill the cylinder (`cone_answer`), one
and a half is what the view from the side says (`slip_answer`).

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | a section and its area; what is built on a smallest section (the inner cylinders, the sum s); the water, whose surface is a section |
| ORANGE | the outer cylinders and their sum S |
| RED | the difference S - s and nothing else |
| INK | outlines of the bodies with a very light fill, formulas, triangles for a radius, cards, check and cross |
| MUTED | the table, the cutting plane (a pale sheet), the scale of heights, ghosts |

A wrong result gets an INK cross, never RED.

## Fixed places on the screen

- **Left: two places on one table line,** place 1 for the half ball, place 2 for the cylinder. Both bodies have the same scale, so equal
  heights are equal on the screen, and the cutting plane is one sheet through both.
- **The scale of heights** x, between the two places, upwards from the table, marks at every tenth, numbers at 0, 0,6 and 1.
- **Right column:** the two sections **seen from above in their true shape,** disc above, ring below, each with its area. A section always
  gets there in the same way: a copy leaves the body, turns towards us and stops. The question cards take the lower half of the
  column, or all of it when no section is needed.
- **Pause sign with its ring:** the lower right corner, same place and look as in the other videos of the series.
- **Bottom line:** one short caption, usually empty.

## Camera

One position for everything on the table: phi 72, theta -90, **persp 0** (parallel projection, as in the `View` of `ma_two_vars`). The
bodies are round, so a turning camera would show nothing new, and with perspective the same section would look different in place 1
and place 2. The crossed cylinders stand in phi 68, theta -62, also persp 0. **One camera move:** in `guess_answer` the eye sinks to
the height of the rims (phi 90), so that bowl and cup become the half disc and the triangle one compares, and rises again. Otherwise only the
plane, the sections and the layers move. Checked with a throwaway numpy projection of the settled pictures: disc and ring read well at
height 0,6, and at theta -62 both edges of the common body are open curves (at -50 one of them is seen edge-on).

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in the
Armenian text. Words on screen are in single quotes (the Armenian is listed below). **hold n s** is silence after the last word.
At a stop the pause sign comes with its words, **the ring starts after the last syllable and runs for the full pause.**

<!-- beats:ma_volume -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Here is a bowl in the shape of a half ball and a cup in the shape of a cone. Their rims are equal circles, and the depth is the same too. We fill the cup with water and empty it into the bowl. How many cups of water will fill the bowl? | 1. At "a bowl" [կիսագնդաձև թաս] the bowl in place 1, open at the top; the title above.<br>2. At "a cup" [կոնաձև բաժակ] the cup in place 2, tip down.<br>3. At "Their rims" [Դրանց բերանները] both rims light up, an equal arrow across each; at "the depth" [խորությունն] an equal arrow down in each.<br>4. At "We fill the cup" [Բաժակը լցնում ենք] the water rises in the upright cup; at "empty it into the bowl" [դատարկում թասի մեջ] the cup glides over the bowl, **upright, full.** It stops there: no water in the bowl yet.<br>5. At "How many cups" [Քանի՞ բաժակ] a question mark in the bowl. | none |
| `guess_ask` | First option: one and a half. Second: two. Third: three. Do not compute yet, judge by eye and notice what you compare. Pause and think. | 1. At "First option" [Առաջին տարբերակ] the card 'How many cups?' with a and one and a half small cups.<br>2. At "Second: two" [Երկրորդ՝ երկու] b, two cups; at "Third: three" [Երրորդ՝ երեք] c, three cups.<br>3. At "notice what you compare" [նկատեք, թե ինչ եք համեմատում] the line 'What do you compare?' on the card; the bowl and the cup pulse.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `1,5`; `2`; `3` |
| `guess_answer` | Two. After the first cup exactly half of the bowl's volume is filled, after the second one all of it. But a picture is not a proof. Why exactly two, and not a little less? If you compared the view from the side, you probably chose one and a half: the area of the half disc is about one and a half times the area of the triangle. We will come back to this. | 1. At "Two" [Երկու։] the check on b.<br>2. At "After the first cup" [Առաջին բաժակից հետո] the water runs out through the tip of the upright cup in a thin stream, 2 s: the level in the cup falls, the level in the bowl rises, both computed from the same volume; then 'half of the volume'.<br>3. At "after the second one" [երկրորդից հետո] the cup is full again, the same once more, up to the rim.<br>4. At "Why exactly two" [Ինչո՞ւ ճիշտ երկու] the caption 'Why exactly 2, and not a little less?'.<br>5. At "the view from the side" [տեսքը կողքից] the eye sinks to the height of the rims, 1 s: bowl and cup become a half disc and a triangle, without water; at "the area of the half disc" [կիսաշրջանի մակերեսը] both areas and their ratio, at a in the card '≈ 1,57'.<br>6. At "We will come back" [Դրան դեռ կվերադառնանք] a question mark behind it. **hold 1 s** | `1/2`; `π/2`, `1`, `π/2 : 1 ≈ 1,57` |
| `cut` | It is easy to compare flat figures. The inside of the bowl is a half ball. Let us turn it over and put it on the table, and take the radius as one. A plane parallel to the table cuts it at height x above the table. The section is a disc. | 1. At "It is easy" [Հեշտ է համեմատել] the cup and the card leave, the eye is back above.<br>2. At "The inside of the bowl" [Թասի ներսը] the inside becomes a body with an INK outline, the bowl fades.<br>3. At "turn it over" [Շրջենք այն] it turns upside down and comes to rest on the table, 1,6 s.<br>4. At "the radius as one" [շառավիղը վերցնենք մեկ] a radius with 1; the scale of heights grows from 0 to 1.<br>5. At "A plane parallel" [Սեղանին զուգահեռ հարթությունն] the pale sheet comes in from the left through place 1; at "at height x" [սեղանից իքս բարձրության վրա] its height is measured from the table and named x.<br>6. At "The section is a disc" [Հատույթը շրջան է] the BLUE disc in the body, the word 'section'; its copy goes to the right column. | `1`; `0 ≤ x ≤ 1` |
| `ring` | Beside it let us put a cylinder with the same base and the same height and take our cone out of it. The cone stands on its tip and widens evenly, so at height x its radius is x too. The section of the body that is left of the cylinder is a ring. | 1. At "a cylinder with the same base" [նույն հիմքով և նույն բարձրությամբ գլան] the cylinder in place 2; for this moment the sheet is only in place 1.<br>2. At "take our cone out" [դրա միջից հանենք մեր կոնը] the cone lights up in it, rises out of it, 1,5 s, and leaves its hollow.<br>3. At "stands on its tip" [Կոնը կանգնած է] the triangle of the whole cone, legs 1 and 1; at "at height x" [իքս բարձրության վրա] the similar triangle, legs x and r, and beside the picture the proportion.<br>4. At "is a ring" [հատույթն օղակ է] the triangles go, the sheet goes on through place 2; the BLUE ring; its copy goes under the disc. | `r/x = 1/1`, `r = x` |
| `compare_ask` | Let us stop at height zero point six. The radius of the disc is a leg of this right triangle. The radius of the hole of the ring equals the height. Compare the areas of the disc and of the ring. Pause and compute. | 1. At "zero point six" [զրո ամբողջ վեց տասնորդական] the sheet stops at the mark 0,6.<br>2. At "The radius of the disc" [Շրջանի շառավիղն] the triangle in the half ball: from the centre up 0,6, across r, back 1; the same r in the flat disc on the right.<br>3. At "The radius of the hole" [Օղակի անցքի շառավիղը] 0,6 in the hole and 1 to the outer circle, on the flat ring.<br>4. At "Compare the areas" [Համեմատեք շրջանի և օղակի] the question; both figures are true to scale, no area is written.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `x = 0,6`; `1`, `0,6`, `r` |
| `compare_answer` | They are equal: zero point six four pi. For the disc, by the theorem of Pythagoras, we subtract the square of the height from one. For the ring we subtract the hole from the whole disc, and that is the same subtraction. If you got less for the ring, you probably subtracted the radii first and squared afterwards. | 1. At "They are equal" [Հավասար են] the same BLUE number at both figures.<br>2. At "by the theorem of Pythagoras" [Պյութագորասի թեորեմով] the line beside the disc.<br>3. At "For the ring we subtract" [Օղակի դեպքում] the line beside the ring.<br>4. At "the same subtraction" [նույն հանումն է] the common piece is framed in both lines.<br>5. At "subtracted the radii first" [նախ հանել եք շառավիղները] the wrong line with an INK cross. | `πr² = π(1 - 0,6²)`; `π - π·0,6² = π(1 - 0,6²)`; `0,64π`; `π(1 - 0,6)² = 0,16π` |
| `rise` | Is it so only at this height? Let us move the plane and watch the two numbers. At the level of the table both sections are complete discs. Going up, the disc shrinks and the ring gets thinner, but the areas stay equal. At the very top both are zero. At height x both areas are pi, minus pi x squared. | **High point 1.** Only the two bodies, the sheet, the two flat figures and three live numbers: x and the two areas. **They run with the plane:** rounded to two places with ≈ while it moves, exact with = where it rests.<br>1. At "Is it so only" [Միայն ա՞յս] the sheet pulses at 0,6.<br>2. At "Let us move the plane" [Շարժենք հարթությունը] it goes down to the table, 2,6 s; sections and flat figures move with it.<br>3. At "At the level of the table" [Սեղանի մակարդակում] it rests on the table, the hole is closed.<br>4. At "Going up" [Բարձրանալիս] one slow way up from 0 to 1, about 6,5 s, no stop.<br>5. At "the areas stay equal" [մակերեսները մնում են հավասար] an equality sign between the two numbers, the plane goes on.<br>6. At "At the very top" [Ամենավերևում] a point and a bare circle.<br>7. At "At height x" [Իքս բարձրության վրա] the sheet comes back to a middle height without a number; the general area at both figures. **hold 1,5 s** | `x = 0: π, π`; `x = 1: 0, 0`; `x ≈ 0,65: 0,58π`; `π(1 - x²)`, `π - πx² = π(1 - x²)` |
| `slices` | Does it follow that the volumes are equal too? A section has no thickness, its volume is zero. So let us divide the half ball into four layers of equal thickness. In each layer we build the inner cylinder on the smallest section, and on the largest section the outer cylinder. The sum of the volumes of the inner ones is less than the volume of the half ball, that of the outer ones is greater. | 1. At "Does it follow" [Հետևո՞ւմ է] on the right 'equal sections' and, with a question mark, 'equal volumes'.<br>2. At "no thickness" [հաստություն չունի] the BLUE disc rises out of the half ball and turns its edge to us: a line.<br>3. At "four layers" [չորս շերտի] the cylinder leaves, the half ball grows; three cuts, the layers part a little and close again.<br>4. At "the inner cylinder" [ամենափոքր հատույթի վրա] the smallest sections light up and are drawn down into BLUE cylinders, one layer after another, 2,4 s.<br>5. At "on the largest section" [ամենամեծ հատույթի վրա] all four largest sections are drawn up into ORANGE outlines, 1,4 s, and stand.<br>6. At "The sum of the volumes" [Ներսինների ծավալների] the name s and `s < V`; at "that of the outer ones" [դրսիններինը] the name S and `V < S`. In the top layer the smallest section is a point: no inner cylinder there. | `n = 4`; `s < V < S` |
| `gap_ask` | The areas of the bases of the cylinders are written here, and the height of each is one quarter. By how much is the sum of the outer ones greater than the sum of the inner ones? Find the numbers that repeat in the two columns. Pause and think. | 1. At "The areas of the bases" [Գրված են] two columns beside the layers, one row for each layer: ORANGE outer, BLUE inner; the top row has the inner area 0.<br>2. At "the height of each" [յուրաքանչյուրի բարձրությունը] the thickness of one layer.<br>3. At "By how much" [Որքանո՞վ] `S - s = ?`.<br>4. At "Find the numbers" [Գտեք երկու սյունակում] the line 'Which numbers are in both columns?'; the columns stand still.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. Neither sum is written. | outer `π`, `15π/16`, `12π/16`, `7π/16`; inner `15π/16`, `12π/16`, `7π/16`, `0`; `h = 1/4`; `S - s = ?` |
| `shift` | Pi over four. Let us lower the outer cylinders by one layer. They fit the inner ones exactly, because the largest section of a layer is the smallest one of the layer below. Only the lowest cylinder is left over, with area pi and height one quarter. With n layers it is pi over n. | **High point 2.**<br>1. At "Pi over four" [Պի բաժանած չորս] the answer in the place of the question mark.<br>2. At "Let us lower" [Իջեցնենք դրսի գլանները] all four ORANGE cylinders sink by one layer together, 2 s; the lowest one goes under the table. The ORANGE column of numbers sinks by one row with them.<br>3. At "They fit the inner ones" [Դրանք ճիշտ համընկնում են] three pairs of equal numbers are struck out, one after the other, each with its cylinder.<br>4. At "the largest section of a layer" [շերտի ամենամեծ հատույթը] the common section of two layers is lit.<br>5. At "Only the lowest" [Ավելորդ է միայն] the cylinder under the table turns RED, with its number.<br>6. At "With n layers" [Էն շերտի դեպքում] what is left in general: the height times the difference of the lowest and the highest area. **hold 1 s** | `S - s = π/4`; `π · 1/4`; `S - s = h(P(0) - P(1))`, `h = 1/n`, `S - s = π/n` |
| `integral` | With more layers this difference tends to zero. The same is true when the area of the section is a continuous function. Our two sums are the lower and the upper sum of this function, so the volume is its integral. The integral does not see the shape of the body, only the areas of the sections. For our two bodies they are equal, so the volume of the half ball is the difference of the volumes of the cylinder and of the cone. | 1. At "With more layers" [Շերտերը շատացնելիս] 4, then 10, then 40 layers; the RED disc under the table gets thinner.<br>2. At "The same is true" [Նույնը ճիշտ է] in general, on [a, b]: 'P(x): area of the section, continuous on [a, b]' and the estimate of S - s, h is the greatest thickness.<br>3. At "the lower and the upper sum" [ստորին և վերին գումարներն են] both sums; m_i and M_i are the smallest and the largest value of P in the layer.<br>4. At "the volume is its integral" [ծավալը դրա ինտեգրալն է] the two chains: the lower and the upper volume, and the integral, all between the same s and S; then the frame with the formula and, small, 'of any two sections, projected along the axis, one lies in the other'.<br>5. At "does not see the shape" [մարմնի ձևը չի տեսնում] only the frame stays on the right.<br>6. At "For our two bodies" [Մեր երկու մարմնի դեպքում] both bodies with 40 layers side by side: the same s and the same S.<br>7. At "the volume of the half ball" [կիսագնդի ծավալը] the line with the three volumes, each with a small picture instead of a name. | `S - s = π/10`, `S - s = π/40`; `S - s ≤ (b - a) · max(M_i - m_i) → 0`; `s = Σ m_i Δx_i`, `S = Σ M_i Δx_i`; `s ≤ V_* ≤ V^* ≤ S`, `s ≤ ∫_a^b P(x) dx ≤ S`; `V = ∫_a^b P(x) dx`; `V_1 = V_2 - V_3` |
| `cone_ask` | The volume of the cylinder is pi. The cone is left. At height x its section is a disc of radius x. Write the area of this disc and find the volume of the cone with the integral. Pause and compute. | 1. At "The volume of the cylinder" [Գլանի ծավալը] the cylinder in place 1, its volume.<br>2. At "The cone is left" [Մնում է կոնը] the cone in place 2, on its tip.<br>3. At "a disc of radius x" [իքս շառավղով շրջան] the sheet at height x, the BLUE disc with its radius x.<br>4. At "Write the area" [Գրեք այդ շրջանի մակերեսը] `P(x) = ?`; at "find the volume" [գտեք կոնի ծավալը] the integral with the empty place.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `V = π·1²·1 = π`; `P(x) = ?`; `V = ∫_0^1 P(x) dx = ?` |
| `cone_answer` | Pi over three. The area of the section is pi x squared, and on the segment from zero to one the integral of x squared is one third. If you got a half, you probably lost the square. So three cups fill the cylinder, not the bowl. Let us take one out, two are left, and exactly these fill the bowl. Now it is proved. | 1. At "Pi over three" [Պի բաժանած երեք] the volume.<br>2. At "The area of the section" [Հատույթի մակերեսը] `P(x) = πx²`; at "the integral of x squared" [իքս քառակուսու ինտեգրալը] the calculation with its middle step.<br>3. At "If you got a half" [Եթե ստացաք կեսը] one possible mistake, with an INK cross.<br>4. At "three cups fill" [երեք բաժակը լցնում է] the upright cup empties three times into the cylinder, levels at 1/3, 2/3 and 1; under the cylinder '3 cups'; the empty bowl stands in place 1.<br>5. At "take one out" [Մեկը հանենք] the uppermost third leaves, the level falls to 2/3; the subtraction.<br>6. At "exactly these fill the bowl" [հենց դրանք են լցնում] the level in the cylinder falls to 0 while the level in the bowl rises to the rim, the same volume at every moment; under the bowl '2 cups'.<br>7. At "Now it is proved" [Հիմա դա ապացուցված է] the caption 'Why exactly 2?' of the beginning, with a check. **hold 1 s** | `V = π/3`; `P(x) = πx²`; `∫_0^1 πx² dx = [πx³/3]_0^1 = π/3`; `∫_0^1 πx dx = π/2`; `π - π/3 = 2π/3`; `2π/3 = 2 · π/3`; `3`; `2` |
| `slip_ask` | But here is another argument. The triangle is half of the rectangle. Let us turn both about the axis: the rectangle gives the cylinder, the triangle the cone. A half stays a half, so the cone is half of the cylinder. But the integral gave one third. Which step is wrong, and why? Pause and think. | 1. At "another argument" [մի ուրիշ դատողություն] a sheet of paper with room for three lines on the right; on the left two dashed axes.<br>2. At "The triangle is half" [Եռանկյունն ուղղանկյան կեսն է] in place 1 the rectangle at the axis with its diagonal, the triangle at the axis filled; line 1.<br>3. At "Let us turn both" [Երկուսն էլ պտտենք] the triangle goes to place 2; one full turn in both places: at "the cylinder" [կստացվի գլան] the cylinder is swept, at "the triangle the cone" [եռանկյունից՝ կոն] the cone; line 2.<br>4. At "A half stays a half" [Կեսը մնում է կես] line 3 with its conclusion.<br>5. At "the integral gave" [ինտեգրալը տվեց] our result under the paper.<br>6. At "Which step is wrong" [Ո՞ր քայլն է սխալ] the numbers 1, 2, 3 of the lines pulse.<br>7. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `V = π/2 ?`; `V = π/3` |
| `slip_answer` | The third. The triangles are equal, but in a turn the half far from the axis goes a longer way. Let us cut them in the middle: the two segments have the same length. The near one gives a disc with area pi over four when it turns, the far one a ring whose area is three times as large. The view from the side also suggested one and a half to us. | 1. At "The third" [Երրորդը] an INK cross at line 3, checks at lines 1 and 2.<br>2. At "The triangles are equal" [Եռանկյունները հավասար են] the near triangle in place 1, the far one in place 2, each at its axis; at "a longer way" [ավելի երկար ճանապարհ] both start to turn slowly, the outer corner of each leaves its trail.<br>3. At "Let us cut them" [Կտրենք դրանք մեջտեղում] at the height 1/2 a BLUE segment in each, both 1/2 long.<br>4. At "The near one gives" [Մոտիկը պտտվելիս] the near segment sweeps a disc, at "the far one a ring" [հեռուն՝ օղակ] the far one a ring, 1,8 s each; on the right both seen from above, with their areas.<br>5. At "three times as large" [երեք անգամ մեծ] the factor 3 between the two numbers.<br>6. At "The view from the side" [Կողքից երևացող պատկերն] the half disc and the triangle of the beginning, small, with their two ratios: areas and volumes. | `1/2`; `π/4`; `3π/4`; `3`; `areas ≈ 1,57`, `volumes 2` |
| `revolve` | In general let us turn the figure under the graph of a nonnegative function about the x axis. The section is a disc whose radius is the value of the function, so we integrate pi times the square of the function. | Ordinary axes as in the book: x to the right.<br>1. At "In general" [Ընդհանուր դեպքում] the axes with a wavy graph over [a, b] and the pale figure under it, on the right its description.<br>2. At "a nonnegative function" [ոչ բացասական ֆունկցիայի] the condition: f continuous, f(x) ≥ 0. **Only then,** at "the x axis" the figure goes round once, 2 s: a body like a vase lying on its side.<br>3. At "The section is a disc" [Հատույթը շրջան է] a BLUE disc at x with the radius f(x) glides along the axis.<br>4. At "we integrate" [ինտեգրում ենք] the area, then the formula. | `a ≤ x ≤ b, 0 ≤ y ≤ f(x)`; `P(x) = πf(x)²`; `V = π ∫_a^b f(x)² dx` |
| `task_ask` | Now it is your turn, and this body does not come from turning. The axes of two cylinders cross at a right angle, the radius of both is one. Let us cut their common part with a plane parallel to both axes, at height x from the axes. What figure is the section? Pause and think. | 1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "The axes of two cylinders" [Երկու գլանի առանցքները] two axes, a cylinder grows along each; at "the radius of both" [երկուսի շառավիղն] the radius.<br>3. At "their common part" [Դրանց ընդհանուր մասը] the words 'common part: inside both cylinders'. **Both full outlines stay, nothing gets pale,** the common body gets no edges.<br>4. At "parallel to both axes" [երկու առանցքին էլ զուգահեռ] the sheet comes down from above; at "at height x" [առանցքներից իքս բարձրության] x is measured from the plane of the axes, 0 there, up to 1, down to -1. **Where the sheet meets the cylinders nothing is drawn.**<br>5. At "What figure" [Ի՞նչ պատկեր] the question.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `r = 1`; `-1 ≤ x ≤ 1` |
| `square_ask` | A square. This plane cuts a rectangle of the same width out of each cylinder, and they cross at a right angle. A ball of radius one fits into the body: at every height its section is the disc inscribed in the square. The volume of the ball is two bowls, four thirds pi. What is the volume of the whole body? Pause and compute. | 1. At "A square" [Քառակուսի] the word at the question.<br>2. At "cuts a rectangle" [ամեն գլանից կտրում է] the rectangle in one cylinder, then in the other; at "they cross" [դրանք խաչվում են] their common part turns BLUE, its copy goes to the right column. Now the body gets its edges and the cylinders get pale.<br>3. At "A ball of radius one" [մեկ շառավղով գունդ] the ball in the body; at "the disc inscribed" [ներգծված շրջանն է] the circle in the square on the right: radius ρ, side 2ρ.<br>4. At "two bowls" [երկու թաս է] the volume of the ball.<br>5. At "What is the volume" [Որքա՞ն է ամբողջ] `V = ?` and the only hint, 'What part of the square is the disc?'.<br>6. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `ρ`, `2ρ`; `2 · 2π/3 = 4π/3`; `V = ?` |
| `task_answer` | Sixteen thirds. At every height the area of the disc is the area of the square multiplied by the same number, pi over four. So the volumes are related in the same way. We divide the volume of the ball by this number, pi cancels, and there is no pi in the volume of the body. | 1. At "Sixteen thirds" [Տասնվեց երրորդ] the volume.<br>2. At "At every height" [Ամեն բարձրության վրա] the plane goes up and down, 3 s, square and disc shrink and grow together; at "multiplied by the same number" [բազմապատկած նույն թվով] the relation of the two areas for every x from -1 to 1.<br>3. At "the volumes are related" [ծավալներն էլ նույն կապն] the same relation for the volumes (the integral of both sides).<br>4. At "We divide" [բաժանում ենք] the division, both π are struck out. **hold 1,5 s** | `V = 16/3`; `πρ² = π/4 · (2ρ)²`; `P_1(x) = π/4 · P_2(x)`; `4π/3 = π/4 · V`; `V = 4π/3 · 4/π = 16/3` |
| `takeaway` | Let us sum up. The volume is the integral of the area of the section. If at all heights the areas of the sections are equal, the volumes are equal too. In a turn not only the area matters but also the distance from the axis. Choose the plane so that you can find the area of the section. | The takeaway card (below), each line with a small picture at its left; the conditions stand on it from the first frame.<br>1. At "The volume is the integral" [Ծավալը հատույթի մակերեսի] line 1, framed.<br>2. At "If at all heights" [Եթե բոլոր բարձրությունների] line 2.<br>3. At "In a turn" [Պտտելիս կարևոր է] line 3.<br>4. At "Choose the plane" [Հարթությունն ընտրեք] line 4. | `V = ∫_a^b P(x) dx`; `P_1(x) = P_2(x)`, `V_1 = V_2`; `V = π ∫_a^b f(x)² dx` |
| `closing` | A question to think about at home, write the answer in the comments. A cylindrical hole through the centre of a ball has been drilled. The length of the hole is six centimetres. What is the volume of the body that is left, and is this number enough to find it? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gets smaller, moves to the left and **stays there to the last frame,** effective size at least 20.<br>2. At "A cylindrical hole" [գլանաձև անցք] on the right the ball, half see-through, with the hole along a dashed axis through its centre.<br>3. At "six centimetres" [վեց սանտիմետր] a double arrow along the wall of the hole, from rim to rim.<br>4. At "What is the volume" [Որքա՞ն է մնացած] the question in one line.<br>5. **hold 2 s.** Last frame: the card, the ball, the question, 'write the answer in the comments', the credit line. One ball only, no radius, no cutting plane, no second size. | `6` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

<!-- stops:ma_volume -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `guess_ask` | 27 | 6 | guesses by eye how many cups fill the bowl and notices what is being compared | 1,5: the half disc has about 1,57 times the area of the triangle; areas of side views are not volumes, the reason comes at stop 5. 3: one remembers "a third" from school; that is a third of the cylinder, not of the bowl | `guess_answer` names what one compares for 1,5; the wrong guesses come back in `cone_answer` and `slip_answer` |
| 2 | `compare_ask` | 80 | 8 | computes both areas at height 0,6: 1 - 0,36 on both sides | the ring smaller, 0,16π: radii subtracted, then squared, (1 - 0,6)² instead of 1² - 0,6². The disc smaller: its radius taken as 1 - 0,6, as if the ball had straight sides like the cone. "The ring is larger, it lies further out": the eye measures the outer circle and forgets the hole | `rise`: the student's number is the first one, then the plane leaves it and the equality stays |
| 3 | `gap_ask` | 98 | 7 | finds the numbers that stand in both columns and what is left of S - s | π: the height 1/4 forgotten. π/16: the lowest layer taken for all four, 4 · π/16 · 1/4, but the areas differ by 1, 3, 5 and 7 sixteenths. "One has to add everything": right too, 50π/64 - 34π/64, only longer | `shift` shows the one cylinder that is left; with n layers it becomes π/n and goes to 0 in `integral` |
| 4 | `cone_ask` | 70 | 7 | writes the area πx² and integrates it from 0 to 1 | π/2: area πx, the square of the radius lost. π: the section at the top taken for all heights, that is the cylinder. Who argues "bowl = cylinder - cone and bowl = two cones" gets π/3 too, but uses what is still to be proved | `cone_answer`: the cylinder holds three cups, minus one, so two. This closes the question of stop 1 |
| 5 | `slip_ask` | 48 | 7 | finds the wrong line of a short argument and says why it is wrong | line 1: "the triangle is not exactly half"; it is. Line 2: "turning gives something else"; it does not. "The integral is wrong": the picture seems so clear. The slip is line 3: the half far from the axis goes a longer way | `slip_answer`: disc and ring at the height 1/2; `revolve`: the radius counts squared |
| 6 | `task_ask` | 68 | 7 | finds the figure of the section of two crossed cylinders | a circle: one thinks of the cut across a cylinder, but this plane is parallel to its axis. A long rectangle: right for one cylinder, the common part takes only what lies in both | `square_ask`: its side is needed for the volume |
| 7 | `square_ask` | 27 | 8 | finds what part of the square the disc is (the hint on the card) and with it the volume; the integral of 4(1 - x²) leads there too | 8/3: integrated from 0 to 1 only, the upper half. π²/3: the ball multiplied by π/4 instead of divided; the body would be smaller than the ball in it. 16π/3: π written by habit | the final task |

Stops 6 and 7 are the final task in two steps. They follow each other closely on purpose: each is one decision.

## Takeaway card

1. V = ∫ P(x) dx from a to b, P(x) is the area of the section; **'P is continuous on [a, b]'** and, small, 'of any two sections, projected along
   the axis, one lies in the other' (framed; picture: a body with a sheet);
2. 'the areas of the sections are equal', P₁(x) = P₂(x) for every x in [a, b]: V₁ = V₂, 'same conditions' (picture: disc and ring);
3. figure under the graph of f turned about the x axis: V = π ∫ f(x)² dx, 'f is continuous, f(x) ≥ 0' (picture: a graph with its body);
4. choose the plane so that the area can be found (picture: the crossed cylinders with the square).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `square_ask`, `task_answer`)

Two round cylinders of radius 1, their axes cross at a right angle, each reaches at least one unit to both sides of the crossing point. x is
the signed height above the plane of the two axes. In the plane at height x the first cylinder is the strip of half width ρ = √(1 - x²) along its
axis, the second one the same across: a square with side 2ρ. The student needs the main idea twice: choose the section, then carry
P₁(x) = π/4 · P₂(x), true for every x from -1 to 1, over to the volumes (integrate both sides). At x = 1 and x = -1 both areas are 0, so on the
screen it is a product, not a ratio. The ball is two bowls, so the number from the beginning is used again.

## Closing question (not answered in the video)

A ball drilled through its centre, the hole is 6 cm long. The answer is in `BRIEF.md` for us; it is never shown or said. For the build: the
length is that of the wall of the hole, from rim to rim, not that of the drill's way through the full ball. No second ball, no
sheet, no ring section in this picture; the ring of `ring` belongs to a cylinder.

## Rigour, for the build

- **Which height x means** is on the screen before the first formula: from the table upwards, 0 at the flat side of the half ball and at
  the tip of the cone, 1 at the top. In `task_ask` x is the signed height above the plane of the two axes, from -1 to 1.
- **Equal sections, equal volumes** is said as a question in `slices` and as a result in `integral`, after the two sums. For both bodies s and S are
  the same numbers, because their sections have equal areas. The condition of the book stands in the frame: P continuous, and of two
  sections one lies in the other. It holds for all bodies of the video (discs, rings with a growing hole, squares). The voice
  does not say that the formula is proved for every body.
- **Inner and outer cylinders** lie on the smallest and the largest section of the closed layer. In the half ball these are its upper and its
  lower side, because P falls. In the general formula m_i and M_i are the smallest and the largest value of P on the layer.
- **Volume** in the book is where the lower and the upper volume meet. Both lie between s and S (the inner cylinders lie in the body, the outer ones
  cover it), and so does the integral. S - s is at most (b - a) times the greatest M_i - m_i, and this goes to 0 because P is continuous on a
  closed interval (uniform continuity). The voice says one sentence, the screen has the line.
- **A number beside a moving figure is true at that moment:** x and both areas run with the plane, with ≈ and two places; = only at rest.
- **The ring at x = 1** has area 0: a bare circle. The disc there is a point.
- **The level of the water is honest, no vessel is tilted.** Cup: radius = height, so the volume left at level h is πh³/3; it runs out through the
  tip. Bowl: depth d holds πd²(3 - d)/3. The same volume leaves the cup and arrives in the bowl at every moment; after one cup d ≈ 0,653. The
  levels in the cylinder are 1/3, 2/3, 1.
- **The cut at height 1/2:** the near triangle r ≤ x gives the segment from 0 to 1/2, the far one r ≥ x the segment from 1/2 to 1. Same length, areas after one
  turn π/4 and π - π/4 = 3π/4. The factor 3 belongs to this height; the volumes are 1/3 and 2/3 of the cylinder. That the side view
  suggested one and a half is said without a "because": the ratio 1,57 has its own reason (the shape of the half disc).
- **1,57 is rounded,** π/2 : 1; "about one and a half" is said, ≈ is written.

## Notes for the build

- Nothing that shows a square, a cut strip or an edge of the common body before the end of the pause in `task_ask`, and nothing outside the common
  part gets pale: that would draw its outline. The two edges are two ellipses, and the four corners of the section lie on them.
- The volumes π, 2π/3 and π/3 of the brief's table appear only when they are computed (`cone_ask`, `cone_answer`), never side by side before.
- In `gap_ask` neither sum may be written, and the ORANGE cylinders must not move yet.
- `rise` is one path from 0,6 to 0, a rest, and to 1. Sheet, sections, flat figures and the three numbers come from the same x, so nothing can be out
  of step.
- 40 layers are two staircases as outlines, no inner borders.
- A body of revolution needs no sorting of faces: outline, front and back half of each circle, the section between them. What is behind
  the section gets paler.
- The helper that turns a section towards us is used in `cut`, `ring`, `cone_ask` and `square_ask`, always with the same path and time (1,2 s).
- `glowing`, `stroke` and the other shapes are numbers copied into a fixed pool, as in the sister videos.
- The pouring helper is used in `guess_answer` and `cone_answer`: one number, the volume that has run out, gives both levels.

**Settled in the code** (`animations/scenes/ma_volume_narrated.py`, bodies and water in `ma_volume_stage.py`), where it differs from the table:

- One body alone stands larger and nearer to the middle, and makes room when the next one comes: `hook` (bowl and cup in the middle, aside with the
  card of `guess_ask`), `cut` and `slices` to `integral` (the half ball), then back to its place.
- `rise`: the three live numbers stand in the right column, x on top; the sheet comes back to a middle height without a number.
- `shift`: inner cylinders are solid steps, outer ones only outlines, so that BLUE and ORANGE do not mix to grey.
- `integral`: a section with the name P(x) runs up and down through the body while the general case is written.
- `cone_answer`: the cylinder stays in place 1, the bowl comes to place 2, the cup empties above the cylinder. "One out" is a full cup and a
  level of 2/3. The plane leaves before the cone becomes the cup.
- `slip_answer`: the paper leaves at "Let us cut them", the two flat figures take its place.
- `task_ask`: the turned body of `revolve` stays until the words "does not come from turning"; the scale of heights stands at the left corner of
  the sheet. `task_answer`: the plane goes up to 0,93 and down to -0,5, below the axes, so that the sign of x is seen.
- `closing`: first the whole ball, the hole with its word.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Քանի՞ բաժակ ջրով կլցվի թասը / Մարմնի ծավալը հատույթներով |
| `guess_ask` | Քանի՞ բաժակ / ա) մեկուկես / բ) երկու / գ) երեք / Ի՞նչ եք համեմատում / Դադար տվեք և մտածեք |
| `guess_answer`, `cone_answer` | ծավալի կեսը / Ինչո՞ւ ճիշտ 2, և ոչ թե մի փոքր պակաս / մակերեսը / 3 բաժակ / 2 բաժակ |
| `cut`, `ring` | հատույթ / x՝ բարձրությունը սեղանից |
| `compare_ask` | Համեմատեք մակերեսները / Դադար տվեք և հաշվեք |
| `slices` | հավասար հատույթներ / հավասար ծավալնե՞ր / շերտ / s՝ ներսի գլանների գումարը / S՝ դրսի գլանների գումարը |
| `gap_ask` | հիմքերի մակերեսները / դրսի / ներսի / Ո՞ր թվերը կան երկու սյունակում էլ |
| `integral` | P(x)՝ հատույթի մակերեսը, անընդհատ է [a, b] հատվածում / Ցանկացած երկու հատույթից մեկի պրոյեկցիան մյուսի պրոյեկցիայի մեջ է / նույն s-ը և նույն S-ը |
| `cone_ask` | Որքա՞ն է կոնի ծավալը |
| `slip_ask` | 1. Եռանկյունն ուղղանկյան կեսն է / 2. Պտտելիս ստացվում են գլանը և կոնը / 3. Կեսը մնում է կես, ուրեմն կոնը գլանի կեսն է / Ինտեգրալով՝ |
| `slip_answer` | մոտ կեսը / հեռու կեսը / մակերեսները / ծավալները |
| `revolve` | f-ը անընդհատ է [a, b] հատվածում և բացասական չէ |
| task | Ձեր հերթն է / ընդհանուր մասը՝ երկու գլանի էլ ներսում / Ի՞նչ պատկեր է հատույթը / քառակուսի / Որքա՞ն է մարմնի ծավալը / Շրջանը քառակուսու ո՞ր մասն է |
| takeaway card | Ծավալը հատույթի մակերեսի ինտեգրալն է / Հատույթների մակերեսները հավասար են՝ ծավալներն էլ են հավասար / նույն պայմաններով / Պտտման մարմին / Ընտրեք այնպիսի հարթություն, որ հատույթի մակերեսը հնարավոր լինի գտնել |
| closing card | Մի հարց տանը մտածելու համար / Որքա՞ն է մնացած ծավալը, և բավակա՞ն է 6 սմ-ը այն գտնելու համար / 6 սմ / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5564 characters, 8:55 with 58 s of pauses and holds and 7.7 s after the beats. That is 50 s in the
seven stops, 8 s of holds (`guess_answer` 1, `rise` 1,5, `shift` 1, `cone_answer` 1, `task_answer` 1,5, `closing` 2) and 0,35 s after every
beat, all on top of the voice at 710 characters a minute. The voiced cut settles it. The silent draft of 24 December runs 8:43 (its clips count 12,5 characters
a second). Short subtitles, one entry per sentence: `subtitles.py` in this folder.

Cut from version 1 to make room for the continuous P in `integral` and the reason in `slip_answer`: "bodies are hard to compare" in `cut`; the values 0 and 1
of the cone's radius in `ring` (they are on the screen); the two travelling squares; "the body is made of cylinders" in `task_answer`; the
second question of `closing`.

If the voiced cut runs over, the first things to go: the last sentence of `slip_answer`, then the first one of `cut`, then the whole beat `revolve` (its
formula stays as line 3 of the card).

## Changed against the brief

1. **A stop about the two sums** (`gap_ask`). The brief has 2,5 minutes between the comparison of the sections and the slip, with the whole
   proof in between. The student now finds the difference S - s from eight areas; the picture (lower the outer cylinders by one
   layer) is the answer.
2. **The difference π/n gets a motion of its own,** the 3D counterpart of the slide in `ma_darboux`. Exact values in 64ths instead of 1,669
   and 2,454: "exactly π/4" cannot be seen on rounded numbers. The case n = 10 keeps only its difference.
3. **The third of the cone is a stop** (`cone_ask`), so the student computes the number that finishes the proof of the first answer.
4. **The slip is a list of three numbered lines** that contradicts the third the student has just computed. So the task is to name the wrong
   line and the reason, not to say whether the argument is right.
5. **The wrong guess one and a half gets its reason:** half disc to triangle is about 1,57. It is the same slip as triangle and rectangle, so it
   comes back in `slip_answer`.
6. **The final task has two stops,** first the figure, then the volume, and the ball is part of the task, not only a check: the factor π/4 of the
   sections gives the volume without a new integral.
7. **The inner cylinders are BLUE, only the outer ones ORANGE** (the brief has all slices ORANGE): the same colours as the lower and the upper sum in
   `ma_darboux`, and RED is their difference here too.
8. **The water** runs out of upright vessels with computed levels, twice: into the bowl as the answer of stop 1, into the cylinder and from there into
   the bowl as the end of the proof. The two cups are shown early on purpose: "why exactly two" is the question of the whole video.
