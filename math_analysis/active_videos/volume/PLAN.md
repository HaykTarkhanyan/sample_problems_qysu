# How many cones of water fill the bowl (script, version 1)

The script of the video `ma_volume`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_volume.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what differs from the brief is listed at the end. Coordinates and sizes are decided in the build. Not reviewed and not
seen by the owner yet.

`python -I math_analysis/active_videos/volume/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors in both languages, and checks the stops, that no answer stands on the screen
before its stop, the big moves and the length.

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
- **The scale of heights** x, left of place 1, upwards from the table, marks at every tenth, numbers at 0, 0,6 and 1.
- **Right column:** the two sections **seen from above in their true shape,** disc above, ring below, each with its area. A section always
  gets there in the same way: a copy leaves the body, turns towards us and stops. The question cards take the lower half of the
  column, or all of it when no section is needed.
- **Pause sign with its ring:** the lower right corner, same place and look as in the other videos of the series.
- **Bottom line:** one short caption, usually empty.

## Camera

One position for everything on the table: phi 72, theta -90, **persp 0** (parallel projection, as in the `View` of `ma_two_vars`). The
bodies are round, so a turning camera would show nothing new, and with perspective the same section would look different in place 1
and place 2. The crossed cylinders stand in phi 68, theta -62, also persp 0. **No camera move in the whole video**: what moves is the
plane, the sections and the layers. Checked with a throwaway numpy projection of the settled pictures: disc and ring read well at
height 0,6, and at theta -62 both edges of the common body are open curves (at -50 one of them is seen edge-on).

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in the
Armenian text. Words on screen are in single quotes (the Armenian is listed below). **hold n s** is silence after the last word.
At a stop the pause sign comes with its words, **the ring starts after the last syllable and runs for the full pause.**

<!-- beats:ma_volume -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Here is a bowl in the shape of a half ball and a cup in the shape of a cone. Their rims are equal circles, and the depth is the same too. We fill the cup with water and empty it into the bowl. How many cups of water will fill the bowl? | 1. At "a bowl" [կիսագնդաձև թաս] the bowl in place 1, open at the top, drawn from the rim downwards.<br>2. At "a cup" [կոնաձև բաժակ] the cup in place 2, tip down.<br>3. At "Their rims" [Դրանց բերանները] both rims light up, two equal arrows across; at "the depth" [խորությունն] two equal arrows down.<br>4. At "We fill the cup" [Բաժակը լցնում ենք] the water rises in the cup; at "empty it into the bowl" [դատարկում թասի մեջ] the cup glides over the bowl and starts to tilt. **It stops there: no water in the bowl yet.**<br>5. At "How many cups" [Քանի՞ բաժակ] a question mark in the bowl. | none |
| `guess_ask` | First option: one and a half. Second: two. Third: three. Do not compute yet, judge by eye and remember your answer. Pause and think. | 1. At "First option" [Առաջին տարբերակ] the card 'How many cups?' with a and one and a half small cups.<br>2. At "Second: two" [Երկրորդ՝ երկու] b, two cups; at "Third: three" [Երրորդ՝ երեք] c, three cups.<br>3. At "judge by eye" [գնահատեք աչքաչափով] the bowl and the cup pulse side by side.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `1,5`; `2`; `3` |
| `guess_answer` | Two. After the first cup exactly half of the bowl's volume is filled, after the second one all of it. But a picture is not a proof. Why exactly two, and not a little less? One and a half is no accident either: from the side one sees a half disc and a triangle, and the area of the half disc is about one and a half times as large. We will come back to this. | 1. At "Two" [Երկու։] the check on b; the card shrinks to its three letters.<br>2. At "After the first cup" [Առաջին բաժակից հետո] the cup empties into the bowl, 2 s, the levels are computed; at rest two marks: 'half of the volume' and, small, 'depth ≈ 0,65'.<br>3. At "after the second one" [երկրորդից հետո] a second full cup, 1,8 s, up to the rim.<br>4. At "a picture is not a proof" [նկարն ապացույց չէ] the caption 'Why exactly 2?'.<br>5. At "from the side one sees" [կողքից երևում են] under the vessels their flat pictures, half disc and triangle, no water; at "the area of the half disc" [կիսաշրջանի մակերեսը] both areas and their ratio.<br>6. At "We will come back" [Դրան դեռ կվերադառնանք] the flat pictures fade. **hold 1 s** | `1/2`; `depth ≈ 0,65`; `π/2`, `1`, `π/2 : 1 ≈ 1,57` |
| `cut` | Bodies are hard to compare, flat figures are easy. The inside of the bowl is a half ball. Let us turn it over and put it on the table, and take the radius as one. A plane parallel to the table cuts it at height x above the table. The section is a disc. | 1. At "Bodies are hard" [Մարմինները դժվար է] the cup leaves; the full bowl stays.<br>2. At "The inside of the bowl" [Թասի ներսը] the water becomes a body with an INK outline, the bowl fades.<br>3. At "turn it over" [Շրջենք այն] it turns upside down and comes to rest on the table line, 1,6 s.<br>4. At "the radius as one" [շառավիղը վերցնենք մեկ] `R = 1`, the scale of heights grows from 0 to 1.<br>5. At "A plane parallel" [Սեղանին զուգահեռ հարթությունն] the pale sheet comes in from the left through place 1; at "at height x" [սեղանից իքս բարձրության վրա] its height is measured from the table and named x.<br>6. At "The section is a disc" [Հատույթը շրջան է] the BLUE disc in the body, the word 'section'; its copy goes to the right column. | `R = 1`; `0 ≤ x ≤ 1` |
| `ring` | Beside it let us put a cylinder with the same base and the same height and take our cone out of it. The cone stands on its tip: at the level of the table its radius is zero, at the top one, and at height x it is x. The section of the body that is left of the cylinder is a ring. | 1. At "a cylinder with the same base" [նույն հիմքով և նույն բարձրությամբ գլան] the cylinder in place 2; for this moment the sheet is only in place 1.<br>2. At "take our cone out" [դրա միջից հանենք մեր կոնը] the cone of the cup lights up in it, rises out of it, 1,5 s, and leaves its hollow; a MUTED ghost of its outline stays.<br>3. At "stands on its tip" [Կոնը կանգնած է] the ghost pulses at the tip; at "its radius is zero" [դրա շառավիղը զրո է] a dot, at "at the top one" [վերևում՝ մեկ] the radius of the rim, at "at height x" [իսկ իքս բարձրության վրա] the radius in between: a right triangle with two equal legs x.<br>4. At "is a ring" [հատույթն օղակ է] the sheet goes on through place 2; the BLUE ring; its copy goes under the disc. | `r(0) = 0`, `r(1) = 1`, `r(x) = x` |
| `compare_ask` | Let us stop at height zero point six. On the left the radius of the disc is a leg of this right triangle. On the right the radius of the hole equals the height. Compare the areas of the disc and of the ring. Pause and compute. | 1. At "zero point six" [զրո ամբողջ վեց տասնորդական] the sheet stops at the mark 0,6.<br>2. At "the radius of the disc" [Ձախում շրջանի շառավիղն] the triangle in the half ball: from the centre up 0,6, across r, back 1; the same r in the disc on the right.<br>3. At "the radius of the hole" [Աջում անցքի շառավիղը] 0,6 at the hole, 1 at the outer circle, also on the right.<br>4. At "Compare the areas" [Համեմատեք շրջանի և օղակի] the question under the two figures; both are drawn true to scale, no area is written.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `x = 0,6`; `1`, `0,6`, `r = ?` |
| `compare_answer` | They are equal: zero point six four pi. On the left, by the theorem of Pythagoras, we subtract the square of the height from one. On the right we subtract the area of the hole from the area of the whole disc, and that is the same subtraction. If you got less for the ring, you probably subtracted the radii first and squared afterwards. | 1. At "They are equal" [Հավասար են] the same BLUE number at both figures.<br>2. At "by the theorem of Pythagoras" [Պյութագորասի թեորեմով] the line for the disc.<br>3. At "On the right we subtract" [Աջում ամբողջ շրջանի] the line for the ring: the whole disc, then the hole is cut out of it.<br>4. At "the same subtraction" [նույն հանումն է] the piece `1 - 0,36` is framed in both lines.<br>5. At "subtracted the radii first" [նախ հանել եք շառավիղները] the wrong line with an INK cross. | `r² = 1 - 0,6² = 0,64`, `0,64π`; `π - π·0,6² = 0,64π`; `1 - 0,36`; `π(1 - 0,6)² = 0,16π` |
| `rise` | Is it so only at this height? Let us move the plane and watch the two numbers. At the level of the table both sections are complete discs. Going up, the disc shrinks and the ring gets thinner, but the areas stay equal. At the very top both are zero. At height x both areas are pi, minus pi x squared. | **High point 1.** Everything but the two bodies, the sheet and the two figures is gone.<br>1. At "Is it so only" [Միայն ա՞յս] the sheet pulses at 0,6.<br>2. At "Let us move the plane" [Շարժենք հարթությունը] it goes down to the table, 2,6 s. Bodies, sections and the figures on the right move together. **The number is that of the last tenth passed,** its mark is lit on the scale: it is exact.<br>3. At "At the level of the table" [Սեղանի մակարդակում] it rests on the table, the hole is closed.<br>4. At "Going up" [Բարձրանալիս] one slow way up from 0 to 1, about 7 s, no stop.<br>5. At "the areas stay equal" [մակերեսները մնում են հավասար] the two numbers are joined by an equality sign, the plane goes on.<br>6. At "At the very top" [Ամենավերևում] a point on the left, a bare circle on the right.<br>7. At "At height x" [Իքս բարձրության վրա] the sheet comes back to the middle; the general area at both figures. **hold 1,5 s** | `x = 0: π, π`; `x = 1: 0, 0`; `0,99π`, `0,96π`, `0,91π`, `0,84π`, `0,75π`, `0,64π`, `0,51π`, `0,36π`, `0,19π`; `π - πx²` |
| `slices` | Does it follow that the volumes are equal too? A section has no thickness, its volume is zero. So let us divide the half ball into four layers of equal thickness. In each layer we build the inner cylinder on the smallest section and the outer one on the largest. The sum of the volumes of the inner cylinders is less than the volume of the half ball, that of the outer ones is greater. | 1. At "Does it follow" [Հետևո՞ւմ է] between the bodies 'equal sections' and, with a question mark, 'equal volumes'.<br>2. At "no thickness" [հաստություն չունի] one BLUE disc is lifted out and shown from its edge: a line.<br>3. At "four layers" [չորս շերտի] place 2 gets pale; three cuts through the half ball, the layers part a little and close again.<br>4. At "the inner cylinder" [ներսի գլանը] in the second layer: its upper section lights up and is drawn down into a BLUE cylinder; at "the outer one" [դրսինը] its lower section is drawn up into an ORANGE outline. Then all layers at once, 1,5 s.<br>5. At "The sum of the volumes" [Ներսի գլանների ծավալների գումարը] the names s and S and the inequality. In the top layer the smallest section is a point: no inner cylinder there. | `n = 4`; `s < V < S` |
| `gap_ask` | The areas of the bases of all cylinders are written here, and the height of each is one quarter. By how much is the sum of the outer ones greater than the sum of the inner ones? You do not have to compute everything. Pause and think. | 1. At "The areas of the bases" [Գրված են] two columns beside the layers, one row for each layer: ORANGE outer, BLUE inner; the top row has the inner area 0.<br>2. At "the height of each" [յուրաքանչյուրի բարձրությունը] the thickness of one layer.<br>3. At "By how much" [Որքանո՞վ] `S - s = ?`.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. Neither sum is written. | outer `π`, `15π/16`, `12π/16`, `7π/16`; inner `15π/16`, `12π/16`, `7π/16`, `0`; `h = 1/4`; `S - s = ?` |
| `shift` | Pi over four. Let us lower the outer cylinders by one layer. They fit the inner ones exactly, because the largest section of a layer is the smallest one of the layer below. Only the lowest cylinder is left over, with area pi and height one quarter. With n layers it is pi over n. | **High point 2.**<br>1. At "Pi over four" [Պի բաժանած չորս] the answer in the place of the question mark.<br>2. At "Let us lower" [Իջեցնենք դրսի գլանները] all four ORANGE cylinders sink by one layer together, 2 s; the lowest one goes under the table line. The ORANGE column of numbers sinks by one row with them.<br>3. At "They fit the inner ones" [Դրանք ճիշտ համընկնում են] three pairs flash, in the picture and in the columns; the equal numbers are struck out.<br>4. At "the largest section of a layer" [շերտի ամենամեծ հատույթը] the common section of two layers is lit.<br>5. At "Only the lowest" [Ավելորդ է միայն] the cylinder under the table turns RED, with its area and height.<br>6. At "With n layers" [Էն շերտի դեպքում] the general difference; for a check the two sums, small. **hold 1 s** | `S - s = π/4`; `π · 1/4`; `50π/64 - 34π/64 = 16π/64`; `S - s = π/n` |
| `integral` | With more layers this difference tends to zero. Our two sums are the lower and the upper sum of the area of the section, so the volume is the integral of the area of the section. The integral does not see the shape of the body, only the areas of the sections. For our two bodies they are equal, so the volume of the half ball equals the difference of the volumes of the cylinder and of the cone. | 1. At "With more layers" [Շերտերը շատացնելիս] 4, then 10, then 40 layers; the RED disc under the table gets thinner.<br>2. At "the lower and the upper sum" [ստորին և վերին գումարներն են] both sums; m_i and M_i are the smallest and the largest value of P in the layer.<br>3. At "the volume is the integral" [ծավալը հատույթի մակերեսի ինտեգրալն է] first the two chains, V and the integral lie between the same s and S, then the frame with the formula; in it 'P is continuous on [a, b]' and, small, 'of any two sections, projected along the axis, one lies in the other'.<br>4. At "does not see the shape" [մարմնի ձևը չի տեսնում] the outline of the half ball gets pale, the BLUE sections stay.<br>5. At "For our two bodies" [Մեր երկու մարմնի դեպքում] place 2 comes back with 40 layers of its own, rings: under both bodies the same s and the same S.<br>6. At "the volume of the half ball" [կիսագնդի ծավալը] the line with the three volumes, each with a small picture instead of a name. | `S - s = π/10`, `S - s = π/40`; `s = Σ m_i Δx_i`, `S = Σ M_i Δx_i`; `s ≤ V ≤ S`, `s ≤ ∫_a^b P(x) dx ≤ S`; `V = ∫_a^b P(x) dx`; `V_1 = V_2 - V_3` |
| `cone_ask` | The volume of the cylinder is pi. The cone is left. At height x its section is a disc of radius x. Write the area of this disc and find the volume of the cone with the integral. Pause and compute. | 1. At "The volume of the cylinder" [Գլանի ծավալը] the cylinder alone in place 1, its volume.<br>2. At "The cone is left" [Մնում է կոնը] the cone in place 2, on its tip.<br>3. At "a disc of radius x" [իքս շառավղով շրջան] the sheet at height x, the BLUE disc, its copy with the radius x on the right.<br>4. At "Write the area" [Գրեք այդ շրջանի մակերեսը] `P(x) = ?`; at "find the volume" [գտեք կոնի ծավալը] the integral with the empty place.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `π·1²·1 = π`; `r = x`; `P(x) = ?`; `V = ∫_0^1 P(x) dx = ?` |
| `cone_answer` | Pi over three. The area of the section is pi x squared, and on the segment from zero to one the integral of x squared is one third. If you got a half, you lost the square. So three cups fill the cylinder, not the bowl. Let us take one out, two are left, and exactly these fill the bowl. Now it is proved. | 1. At "Pi over three" [Պի բաժանած երեք] the volume.<br>2. At "The area of the section" [Հատույթի մակերեսը] `P(x) = πx²`; at "the integral of x squared" [իքս քառակուսու ինտեգրալը] the calculation.<br>3. At "If you got a half" [Եթե ստացաք կեսը] the wrong line with an INK cross.<br>4. At "three cups fill" [երեք բաժակը լցնում է] three cups go into the cylinder, 1,1 s each, levels at 1/3, 2/3 and 1; the first card is back in small and c gets its cross.<br>5. At "take one out" [Մեկը հանենք] one cup is dipped in and lifted out, at "two are left" [կմնա երկուսը] the subtraction.<br>6. At "exactly these fill the bowl" [հենց դրանք են լցնում] the rest flows into the bowl, up to the rim.<br>7. At "Now it is proved" [Հիմա դա ապացուցված է] the caption 'Why exactly 2?' comes back with a check. **hold 1 s** | `V = π/3`; `P(x) = πx²`; `∫_0^1 πx² dx = π/3`; `∫_0^1 πx dx = π/2`; `π - π/3 = 2π/3`; `2π/3 = 2 · π/3` |
| `slip_ask` | But here is another argument. The triangle is half of the rectangle. Let us turn both about the axis: the rectangle gives the cylinder, the triangle the cone. A half stays a half, so the cone is half of the cylinder. But the integral gave one third. Where is the slip? Pause and think. | 1. At "another argument" [մի ուրիշ դատողություն] a sheet of paper with room for three lines on the right; on the left a dashed axis.<br>2. At "The triangle is half" [Եռանկյունն ուղղանկյան կեսն է] a square with side 1 at the axis (it is the rectangle), its diagonal, the triangle at the axis filled; line 1.<br>3. At "Let us turn both" [Երկուսն էլ պտտենք] one full turn: at "the cylinder" [կստացվի գլան] the rectangle has swept the cylinder, at "the triangle the cone" [եռանկյունից՝ կոն] the triangle the cone; line 2.<br>4. At "A half stays a half" [Կեսը մնում է կես] line 3 with its conclusion.<br>5. At "the integral gave" [ինտեգրալը տվեց] our result under the paper.<br>6. At "Where is the slip" [Որտե՞ղ է սխալը] the numbers 1, 2, 3 of the lines pulse.<br>7. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `1/2`; `V = π/2 ?`; `V = π/3` |
| `slip_answer` | In a turn a half does not stay a half. The diagonal gives two equal triangles, but one is near the axis, the other far. Let us take two equal squares, at one quarter and at three quarters from the axis. During one turn the second goes a way three times as long and gives three times the volume. That is also why the view from the side suggested one and a half. | 1. At "does not stay a half" [կեսը կես չի մնում] an INK cross at line 3; lines 1 and 2 get a check.<br>2. At "two equal triangles" [երկու հավասար եռանկյուն] both triangles, each with its area; at "near the axis" [առանցքին մոտ է] the first pulses, at "the other far" [մյուսը՝ հեռու] the second.<br>3. At "two equal squares" [երկու հավասար քառակուսի] two small squares, one in each triangle, the distances of their centres from the axis.<br>4. At "During one turn" [Մեկ պտույտի ընթացքում] both go round once, 3 s, and leave two rings; the lengths of their ways.<br>5. At "three times the volume" [երեք անգամ մեծ ծավալ] the ratio; then the volumes of the two whole triangles: together the cylinder.<br>6. At "the view from the side" [կողքից երևացող պատկերը] the half disc and the triangle of `guess_answer` with the ratio of the areas and, under it, the ratio of the volumes; a of the first card gets its cross. | `1/2`, `1/2`; `1/4`, `3/4`; `2π·1/4 = π/2`, `2π·3/4 = 3π/2`; `3`; `π/3 + 2π/3 = π`; `areas ≈ 1,57`, `volumes 2` |
| `revolve` | In general let us turn the figure under the graph of a function about the x axis. The section is a disc whose radius is the value of the function, so we integrate pi times the square of the function. | Ordinary axes as in the book: x to the right.<br>1. At "In general" [Ընդհանուր դեպքում] the axes with a wavy graph over [a, b] and the pale figure under it.<br>2. At "let us turn" [պտտենք] the figure goes round once, 2 s, a body like a vase lying on its side.<br>3. At "The section is a disc" [Հատույթը շրջան է] a BLUE disc at x with the radius f(x), it glides along the axis and grows and shrinks.<br>4. At "we integrate" [ինտեգրում ենք] the area, then the formula; small 'f is continuous on [a, b], f(x) ≥ 0'. | `P(x) = πf(x)²`; `V = π ∫_a^b f(x)² dx` |
| `task_ask` | Now it is your turn, and this body does not come from turning. The axes of two cylinders cross at a right angle, the radius of both is one. Let us cut their common part with a plane parallel to both axes, at distance x from the axes. What figure is the section? Pause and think. | 1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "The axes of two cylinders" [Երկու գլանի առանցքները] two axes, a cylinder grows along each; at "a right angle" [ուղիղ անկյան տակ] the angle mark, at "the radius of both" [երկուսի շառավիղն] the radius.<br>3. At "their common part" [Դրանց ընդհանուր մասը] everything outside it gets pale. No edges of the common body are drawn.<br>4. At "parallel to both axes" [երկու առանցքին էլ զուգահեռ] the sheet comes in above the axes; at "at distance x" [առանցքներից իքս հեռավորության] x is measured. **Where it meets the cylinders nothing is drawn.**<br>5. At "What figure" [Ի՞նչ պատկեր] the question.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `r = 1`; `-1 ≤ x ≤ 1` |
| `square_ask` | A square. This plane cuts a rectangle of the same width out of each cylinder, and they cross at a right angle. A ball of radius one fits into the body: at every height its section is the disc inscribed in the square. The volume of the ball is two bowls, four thirds pi. What is the volume of the whole body? Pause and compute. | 1. At "A square" [Քառակուսի] the word at the question.<br>2. At "cuts a rectangle" [ամեն գլանից կտրում է] the rectangle in one cylinder, then in the other; the right triangle of `compare_ask` gives half of the width; at "they cross" [դրանք խաչվում են] their common part turns BLUE, its copy goes to the right column with the length of its side. Now the body gets its edges.<br>3. At "A ball of radius one" [մեկ շառավղով գունդ] the ball in the body; at "the disc inscribed" [ներգծված շրջանն է] the circle in the square on the right.<br>4. At "two bowls" [երկու թաս է] the volume of the ball.<br>5. At "What is the volume" [Որքա՞ն է ամբողջ] `V = ?`.<br>6. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. No area is written, no ratio. | `2√(1 - x²)`; `-1 ≤ x ≤ 1`; `2 · 2π/3 = 4π/3`; `V = ?` |
| `task_answer` | Sixteen thirds. The ratio of the areas of the disc and of the square is pi over four, the same at all heights. So the ratio of the volumes is the same too. We divide, and pi cancels: the body is made of cylinders, but there is no pi in its volume. | 1. At "Sixteen thirds" [Տասնվեց երրորդ] the volume.<br>2. At "The ratio of the areas" [Շրջանի և քառակուսու մակերեսների] the two areas, one as a part of the other; at "the same at all heights" [բոլոր բարձրությունների վրա] the plane goes from the middle to the top and down again, 2,5 s; the square and the disc shrink and grow together.<br>3. At "the ratio of the volumes" [ծավալների հարաբերությունը] the same line for the volumes.<br>4. At "We divide" [Բաժանում ենք] the division, both π are struck out.<br>5. At "there is no pi" [ծավալում պի չկա] the second way: the integral with the same result, and the two rounded volumes. **hold 1,5 s** | `V = 16/3`; `P_1 = π(1 - x²)`, `P_2 = 4(1 - x²)`, `P_1 = π/4 · P_2`; `4π/3 = π/4 · V`; `∫_{-1}^{1} 4(1 - x²) dx = 16/3`; `16/3 ≈ 5,33`, `4π/3 ≈ 4,19` |
| `takeaway` | Let us sum up. The volume is the integral of the area of the section. If at all heights the areas of the sections are equal, the volumes are equal too. In a turn not only the area matters but also the distance from the axis. Choose the plane so that you can find the area of the section. | The takeaway card (below), each line with a small picture at its left; the conditions stand on it from the first frame.<br>1. At "The volume is the integral" [Ծավալը հատույթի մակերեսի] line 1, framed.<br>2. At "If at all heights" [Եթե բոլոր բարձրությունների] line 2.<br>3. At "In a turn" [Պտտելիս կարևոր է] line 3.<br>4. At "Choose the plane" [Հարթությունն ընտրեք] line 4. | `V = ∫_a^b P(x) dx`; `P_1(x) = P_2(x)`, `V_1 = V_2`; `V = π ∫_a^b f(x)² dx` |
| `closing` | A question to think about at home, write the answer in the comments. A cylindrical hole through the centre of a ball has been drilled. The length of the hole is six centimetres. What is the volume of the body that is left? And does one have to know the radius of the ball? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gets smaller, moves to the left and **stays there to the last frame.**<br>2. At "A cylindrical hole" [գլանաձև անցք] on the right the ball, half see-through, with the hole along a dashed axis through its centre.<br>3. At "six centimetres" [վեց սանտիմետր] a double arrow along the wall of the hole, from rim to rim.<br>4. At "What is the volume" [Որքա՞ն է մնացած] 'V = ?'; at "the radius of the ball" [գնդի շառավիղը] 'R = ?' at the ball.<br>5. **hold 2 s.** Last frame: the card, the ball, both questions, 'write the answer in the comments', the credit line. One ball only, no cutting plane, no second size. | `6`; `V = ?`; `R = ?` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

<!-- stops:ma_volume -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `guess_ask` | 26 | 6 | guesses by eye how many cups fill the bowl | 1,5: the half disc has about 1,57 times the area of the triangle; areas of side views are not volumes, the reason comes at stop 5. 3: one remembers "a third" from school; that is a third of the cylinder, not of the bowl | `guess_answer`, and both wrong guesses come back in `cone_answer` and `slip_answer` |
| 2 | `compare_ask` | 82 | 8 | computes both areas at height 0,6: 1 - 0,36 on both sides | the ring smaller, 0,16π: radii subtracted, then squared, (1 - 0,6)² instead of 1² - 0,6². The disc smaller: its radius taken as 1 - 0,6, as if the ball had straight sides like the cone. "The ring is larger, it lies further out": the eye measures the outer circle and forgets the hole | `rise`: the student's number is the first one, then the plane leaves it and the equality stays |
| 3 | `gap_ask` | 96 | 7 | finds S - s from two columns of areas without adding them up | π: the height 1/4 forgotten. π/16: the lowest layer taken for all four, 4 · π/16 · 1/4, but the areas differ by 1, 3, 5 and 7 sixteenths. "One has to add everything": right too, 50π/64 - 34π/64, only longer | `shift` shows the one cylinder that is left; with n layers it becomes π/n and goes to 0 in `integral` |
| 4 | `cone_ask` | 67 | 7 | writes the area πx² and integrates it from 0 to 1 | π/2: area πx, the square of the radius lost. π: the section at the top taken for all heights, that is the cylinder. Who argues "bowl = cylinder - cone and bowl = two cones" gets π/3 too, but uses what is still to be proved | `cone_answer`: the cylinder holds three cups, minus one, so two. This closes the question of stop 1 |
| 5 | `slip_ask` | 46 | 7 | finds the wrong line of a short argument and says why it is wrong | line 1: "the triangle is not exactly half"; it is. Line 2: "turning gives something else"; it does not. "The integral is wrong": the picture seems so clear. The slip is line 3: pieces far from the axis go a longer way | `slip_answer`: explains the guess 1,5; `revolve`: the radius counts squared |
| 6 | `task_ask` | 70 | 7 | finds the figure of the section of two crossed cylinders | a circle: one thinks of the cut across a cylinder, but this plane is parallel to its axis. A long rectangle: right for one cylinder, the common part takes only what lies in both | `square_ask`: its side is needed for the volume |
| 7 | `square_ask` | 27 | 8 | finds the volume, by the ratio disc to square or by the integral of 4(1 - x²) | 8/3: integrated from 0 to 1 only, the upper half. π²/3: the ball multiplied by π/4 instead of divided; the body would be smaller than the ball in it. 16π/3: π written by habit | the final task |

Stops 6 and 7 are the final task in two steps. They follow each other closely on purpose: each is one decision.

## Takeaway card

1. V = ∫ P(x) dx from a to b, P(x) is the area of the section; **'P is continuous on [a, b]'** and, small, 'of any two sections, projected along
   the axis, one lies in the other' (framed; picture: a body with a sheet);
2. P₁(x) = P₂(x) for every x in [a, b]: V₁ = V₂, 'same conditions' (picture: disc and ring);
3. figure under the graph of f turned about the x axis: V = π ∫ f(x)² dx, 'f is continuous, f(x) ≥ 0' (picture: a square near the axis and one far from it);
4. choose the plane so that the area can be found (picture: the crossed cylinders with the square).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `square_ask`, `task_answer`)

Two round cylinders of radius 1, long enough (longer than 2), their axes cross at a right angle. The plane is parallel to both axes, at distance x. A
point of the plane is in the first cylinder when its distance from the first axis plane is at most √(1 - x²), and the same for the second:
a square with side 2√(1 - x²). The student needs the main idea twice: choose the section, then carry the ratio of the sections, π/4, over to
the volumes. The ball is two bowls, so the number from the beginning is used again.

## Closing question (not answered in the video)

A ball drilled through its centre, the hole is 6 cm long. The answer is in `BRIEF.md` for us; it is never shown or said. For the build: the
length is that of the wall of the hole, from rim to rim, not that of the drill's way through the full ball. No second ball, no
sheet, no ring section in this picture; the ring of `ring` belongs to a cylinder.

## Rigour, for the build

- **Which height x means** is on the screen before the first formula: from the table upwards, 0 at the flat side of the half ball and at
  the tip of the cone, 1 at the top. In `task_ask` x is the distance from the plane of the two axes, from -1 to 1.
- **Equal sections, equal volumes** is said as a question in `slices` and as a result in `integral`, after the two sums. For both bodies s and S are
  the same numbers, because their sections have equal areas. The condition of the book stands in the frame: P continuous, and of two
  sections one lies in the other. It holds for all bodies of the video (discs, rings with a growing hole, squares). The voice
  does not say that the formula is proved for every body.
- **Inner and outer cylinders** lie on the smallest and the largest section of the closed layer. In the half ball these are its upper and its
  lower side, because P falls. In the general formula m_i and M_i are the smallest and the largest value of P on the layer.
- **The ring at x = 1** has area 0: a bare circle. The disc there is a point.
- **The level of the water is honest.** Cup: radius = height, so the volume left at level h is πh³/3. Bowl: depth d holds πd²(3 - d)/3. The
  same volume leaves the cup and arrives in the bowl at every moment; after one cup d ≈ 0,6527. The levels in the cylinder are
  1/3, 2/3, 1.
- **The two small squares:** side 1/5, centres (1/4; 3/4) and (3/4; 1/4), each inside its triangle. A square whose centre is at distance d sweeps
  exactly 2πd times its area, so the ratio of the volumes is exactly 3, not only of the ways.
- **1,57 is rounded,** π/2 : 1; "about one and a half" is said, ≈ is written.

## Notes for the build

- Nothing that shows a square or an edge of the common body before the end of the pause in `task_ask`; the two edges are two
  ellipses, and the four corners of the section lie on them.
- The volumes π, 2π/3 and π/3 of the brief's table appear only when they are computed (`cone_ask`, `cone_answer`), never side by side before.
- In `gap_ask` neither sum may be written, and the ORANGE cylinders must not move yet.
- `rise` is one path from 0,6 to 0, a rest, and to 1; the readout changes only when the sheet passes a mark. Body, section and figure on
  the right come from the same x, so nothing can be out of step.
- 40 layers are two staircases as outlines, no inner borders.
- A body of revolution needs no sorting of faces: outline, front and back half of each circle, the section between them. What is behind
  the section gets paler.
- The helper that turns a section towards us is used in `cut`, `ring`, `cone_ask` and `square_ask`, always with the same path and time (1,2 s).
- The pouring helper is used in `guess_answer` and `cone_answer`; the cup tilts, the water in it stays a level disc.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Քանի՞ բաժակ ջրով կլցվի թասը / Մարմնի ծավալը հատույթներով |
| `guess_ask` | Քանի՞ բաժակ / ա) մեկուկես / բ) երկու / գ) երեք / Դադար տվեք և մտածեք |
| `guess_answer`, `cone_answer` | ծավալի կեսը / խորությունը ≈ 0,65 / Ինչո՞ւ ճիշտ 2 / մակերես |
| `cut`, `ring` | հատույթ / x՝ բարձրությունը սեղանից |
| `compare_ask` | Համեմատեք մակերեսները / Դադար տվեք և հաշվեք |
| `slices` | հավասար հատույթներ / հավասար ծավալնե՞ր / շերտ / s՝ ներսի գլանների գումարը / S՝ դրսի գլանների գումարը |
| `gap_ask` | հիմքերի մակերեսները / դրսի / ներսի / շերտի հաստությունը |
| `integral` | P(x)՝ հատույթի մակերեսը / P-ն անընդհատ է [a, b] հատվածում / Ցանկացած երկու հատույթից մեկի պրոյեկցիան մյուսի պրոյեկցիայի մեջ է / նույն s-ը և նույն S-ը |
| `cone_ask` | Որքա՞ն է կոնի ծավալը |
| `slip_ask` | Որտե՞ղ է սխալը / 1. Եռանկյունն ուղղանկյան կեսն է / 2. Պտտելիս ուղղանկյունից ստացվում է գլան, եռանկյունից՝ կոն / 3. Կեսը մնում է կես, ուրեմն կոնը գլանի կեսն է / Ինտեգրալով՝ |
| `slip_answer` | առանցք / մոտ / հեռու / ճանապարհ / ծավալ / կողքից՝ մակերեսները / իրականում՝ ծավալները |
| `revolve` | f-ը անընդհատ է [a, b] հատվածում |
| task | Ձեր հերթն է / Ի՞նչ պատկեր է հատույթը / քառակուսի / Որքա՞ն է մարմնի ծավալը / Ինտեգրալով՝ |
| takeaway card | Ծավալը հատույթի մակերեսի ինտեգրալն է / Հավասար հատույթներ՝ հավասար ծավալներ / նույն պայմաններով / Պտտման մարմին / Ընտրեք այնպիսի հարթություն, որ հատույթի մակերեսը հնարավոր լինի գտնել |
| closing card | Մի հարց տանը մտածելու համար / Որքա՞ն է մնացած մարմնի ծավալը / Պե՞տք է իմանալ գնդի շառավիղը / 6 սմ / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5548 characters, 8:54 with 58 s of pauses and holds and 7.7 s after the beats. That is 50 s in the
seven stops, 8 s of holds (`guess_answer` 1, `rise` 1,5, `shift` 1, `cone_answer` 1, `task_answer` 1,5, `closing` 2) and 0,35 s after every
beat, all on top of the voice at 710 characters a minute. The voiced cut settles it.

If the voiced cut runs over, the first things to go: the last sentence of `slip_answer` (the picture says it), then "Bodies are hard to
compare, flat figures are easy" in `cut`, then the whole beat `revolve` (its formula stays as line 3 of the card).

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
6. **The final task has two stops,** first the figure, then the volume, and the ball is part of the task, not only a check: the ratio π/4 of the
   sections gives the volume without a new integral. The integral stands beside it as the second way.
7. **The inner cylinders are BLUE, only the outer ones ORANGE** (the brief has all slices ORANGE): the same colours as the lower and the upper sum in
   `ma_darboux`, and RED is their difference here too.
8. **The water** is poured twice, with computed levels: into the bowl as the answer of stop 1, into the cylinder and back as the end of the
   proof.
