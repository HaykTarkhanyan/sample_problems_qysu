# Skew lines: script, version 1 (2026-12-22)

What is said and what happens on the screen, from `BRIEF.md`. The Armenian narration is
`animations/narration/skew_lines.hy.json` (same keys); every number is checked by `check_numbers.py`, which also checks
that every anchor phrase below is in its beat. Exact coordinates and sizes are decided in the build.

**Working title:** «Խաչվող ուղիղների հեռավորությունը» (the distance between skew lines). Other candidates are in the
list for the owner at the end.

**After the video the student can**

1. say why a crossing seen from one side does not show that two lines in space meet;
2. find the shortest segment between two skew lines, and say why it is perpendicular to both;
3. explain why a view that makes the lines parallel shows their true distance, and find such a view;
4. compute the distance with `|AC·n| / |n|`, `n = d1 × d2`.

**Source:** V. Mikaelian, exercise E.2.13 part 2 (with the parametrizations of part 1), page 37; the way with two
equations is the hint of the book (solution on pages 435-436). Problems 87, 91 and 92 are from a second problem book,
printed page 45, whose title is still unknown.

## Colours and signs

Line 1 is BLUE, line 2 ORANGE, with their shadows (dimmer) and their direction vectors in the same colours. A segment
between the lines is INK. RED is only for wrong: the cross on a wrong option. The pause card, the thinking ring and the
check mark are INK (as in the Penney video), because ORANGE is a line here. The floor, the axes and secondary formulas are
MUTED. The three segments of the question are called 1, 2 and 3 and not by the letters ա, բ, գ, because the point A is read «ա կետ».

## Views

All proof views are without perspective. The corner gizmo with x, y, z stays for the whole 3D part; the axis that shrinks
to a point is the coordinate the view drops.

| name | direction | what it shows |
|------|-----------|---------------|
| FRONT | along y (phi 90, theta -90) | the false crossing; y is not seen |
| SIDE | the resting view of the test shot (phi 60, theta -196), slight perspective | the lines apart, shadows on the floor |
| EQUAL | phi 80, theta -135, only for the question | the segments 1, 2, 3 look equally long: 2,15; 2,14; 2,12 on the screen |
| ABOVE | along z (phi 0, theta -225: the lines lie level on the screen) | parallel lines, true gap; z is not seen |
| TURNTABLE | from ABOVE, turning about MC | the lines stay parallel and the gap stays, while the space turns |

The camera goes round only one way, from FRONT past theta = -135 to SIDE: then the lines cross on the screen once, at the
false crossing. The other way round the apparent crossing slides down both lines and back up during the rise, and the
picture seems to say that they do meet somewhere (measured in the first draft of the test shot).

## Beats

Anchors are copied from the Armenian text of the beat. The words on the screen are in the table after this one, numbered
W1, W2, ...

<!-- beats:skew_lines -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Look at these two lines. From the front they seem to meet, right here. Now let us slowly go round them. The one point has split into two: one is on the blue line, the other on the orange one, and they are three apart. Let us go on and look from above. Now the lines seem parallel. But in fact they neither meet nor are they parallel. | The test shot, up to the view from above.<br>1. «Նայեք այս երկու ուղղին» both lines are drawn upwards, their heads level.<br>2. «թվում է, թե դրանք հատվում են» the heads meet and the crossing lights up; W1.<br>3. «դանդաղ պտտվենք» the camera starts, FRONT to SIDE; floor, shadows and threads appear.<br>4. «Մեկ կետը բաժանվեց երկուսի» the light is two lights, one in each colour.<br>5. «հեռավորությունը երեք է» `3` on the dashed segment.<br>6. «նայենք վերևից» the rise to ABOVE.<br>7. «զուգահեռ են թվում» W2.<br>8. «ո՛չ հատվում են» W2 changes to W3. | 3 |
| `promise` | Such lines are called skew. How far apart are they? Stay to the end and you will see how the distance shows at a glance, if you look from the right side. | 1. «կոչվում են խաչվող» the picture goes back towards SIDE and the title W4 appears, the word for "skew" lit up.<br>2. «Որքա՞ն է» a pale INK segment with `?` slides between the lines.<br>3. «եթե նայում եք ճիշտ կողմից» the small eye sign that marks a viewing direction for the rest of the video circles the lines once. | none |
| `data` | Here are the lines in coordinates. The blue one goes through the points A and B, its direction vector is one, one, two. The orange one goes through C and D, its direction vector is two, two, six. Call the parameters t and r. | The picture moves to the left, the right side is for formulas.<br>1. «ա և բե կետերով» A = (1, 3, 1) and B = (2, 4, 3) on the blue line and on the right.<br>2. «մեկ, մեկ, երկուսն է» the blue arrow from A to B, `d1 = (1, 1, 2)`.<br>3. «ցե և դե կետերով» C = (0, -1, -4), D = (2, 1, 2).<br>4. «երկու, երկու, վեցն է» the orange arrow, `d2 = (2, 2, 6)`.<br>5. «Պարամետրերը նշանակենք» `(1+t, 3+t, 1+2t)` in blue and `(2r, -1+2r, -4+6r)` in orange. They stay until `system`. | A, B, C, D, d1, d2, both parametrizations |
| `front` | Why did they seem to meet from the front? Because from the front the y coordinate is not seen. When t is two, the point of the blue line is three, five, five. When r is one and a half, the point of the orange one is three, two, five. x is the same, z is the same, and the y's differ by three. These are different points, one is just behind the other. | 1. «Ինչո՞ւ էր դիմացից» the camera goes to FRONT, the crossing lights up again.<br>2. «իգրեկ կոորդինատը չի երևում» in the gizmo y is a point; it swells; W5.<br>3. «Երբ տեն երկու է» `t = 2: (3, 5, 5)` in blue.<br>4. «Երբ էռը մեկուկես է» `r = 3/2: (3, 2, 5)` in orange, right under it.<br>5. «Իքսը նույնն է» frames round the two 3s, then the two 5s in the last place.<br>6. «տարբերվում են երեքով» the middle numbers 5 and 2 swell, `5 - 2 = 3`.<br>7. «մեկը մյուսի հետևում է» the camera turns a little and the two points come apart. | t = 2, r = 3/2, (3, 5, 5), (3, 2, 5), 3 |
| `skew` | And from above z is not seen: what is left is the shadows of the lines on the floor. At any point of the blue line y is greater than x by two, at any point of the orange one it is smaller by one. So there is no common point, and the lines do not meet. Are they parallel, then? No: doubling one, one, two gives two, two, four, not two, two, six. Only the shadows are parallel. | 1. «վերևից չի երևում զետը» the rise to ABOVE; z shrinks to a point in the gizmo; W6.<br>2. «ուղիղների ստվերները» the lines fade to half, the shadows light up.<br>3. «մեծ է երկուսով» a point runs along the blue shadow, `y = x + 2` beside it.<br>4. «փոքր է մեկով» the same on the orange one, `y = x - 1`.<br>5. «ընդհանուր կետ չկա» both formulas side by side, `x + 2 ≠ x - 1`.<br>6. «արդյո՞ք զուգահեռ են» back to SIDE, both direction arrows from one point.<br>7. «կրկնապատկելիս» the blue arrow grows to twice its length, `2 d1 = (2, 2, 4)`; `d2 = (2, 2, 6)` beside it, the 4 and the 6 swell; the tips are not together.<br>8. «միայն ստվերները» the two shadows pulse. | y = x + 2, y = x - 1, 2 d1 = (2, 2, 4), d2 = (2, 2, 6) |
| `distance` | What is the distance of such lines? Take a point on the blue line, a point on the orange one, and join them with a segment. There are infinitely many such segments, and their lengths are different. The length of the shortest one is the distance of the lines. | SIDE.<br>1. «կապույտ ուղղի վրա» a point on the blue line.<br>2. «նարնջագույնի, և միացնենք» a point on the orange one, the segment grows between them.<br>3. «անվերջ շատ են» both ends run along the lines and leave pale copies, about twelve.<br>4. «Ամենակարճի երկարությունն» the copies fade; W7 with an empty frame for the number. | none (no lengths before the question) |
| `ask` | Here are three segments, and one of them is the shortest of all possible ones. The first joins the two points that seemed to be one from the front. The second is the perpendicular from A to the orange line. The third goes from C to the blue line. Which one is the shortest? Pause and think. | View EQUAL; the three are drawn at their true places, thick, with the plates 1, 2, 3. From here they look equally long.<br>1. «Առաջինը միացնում է» segment 1.<br>2. «Երկրորդը ա կետից» segment 2 with its right angle at the orange line.<br>3. «Երրորդը ցե կետից» segment 3, without any angle mark.<br>4. «Ո՞րն է ամենակարճը» the question card.<br>5. «Դադար տվեք» the pause sign, then the thinking ring, 6 s. The camera does not move: a turn would give the answer away. | none |
| `answer` | The third. The first one's length is three. The second one's is about two point three seven: it is the shortest of the segments drawn from A, but a segment may also start at another point. The third one's is about two point one two. And how do we know that there is no shorter one? | 1. «Երրորդը» the check on 3, the card fades, the camera turns from EQUAL to SIDE and the segments change on the screen.<br>2. «Առաջինի երկարությունը» `3` on segment 1.<br>3. «երեսունյոթ հարյուրերորդ» `≈ 2,37` on segment 2; A pulses.<br>4. «նաև այլ կետից» its free end moves a little along the blue line.<br>5. «տասներկու հարյուրերորդ» `≈ 2,12` on segment 3; three bars of true length side by side at the right.<br>6. «ավելի կարճ հատված չկա» W8. | 3; ≈ 2,37; ≈ 2,12 |
| `slide` | Let us start with an experiment. Leave one end of the segment at C and slide the other along the blue line, starting from A. The length is about six point four eight at first, then it goes down to two point one two and starts to grow again. In the shortest position the segment is perpendicular to the blue line. | 1. «ցե կետում» segments 1 and 2 fade; the segment AC.<br>2. «սահեցնենք կապույտ ուղղով» its end X slides from A towards M, the length runs live, and a point draws the curve of the length over t on small axes at the right.<br>3. «երկու ամբողջ տասներկու» the slide slows down at M, the lowest point of the curve.<br>4. «նորից սկսում աճել» past M the length grows (t to -4), then X returns to M.<br>5. «ուղղահայաց է կապույտ» the right angle at M. | ≈ 6,48 to ≈ 2,12; t = -5/2 |
| `triangle` | That is no accident. If a segment is not perpendicular to a line, drop a perpendicular to that line from its other end. We get a right triangle: the old segment is the hypotenuse, the new one is a leg, and a leg is always shorter than the hypotenuse. The same can be done with the other end. So the shortest segment must be perpendicular to both lines. | The camera turns until the triangle A, M, C is seen face-on, so its right angle looks right.<br>1. «ուղղահայաց չէ ուղղին» the slanted segment CA, the angle at A marked as not right.<br>2. «ուղղահայաց իջեցնենք» the perpendicular from C falls to M.<br>3. «ուղղանկյուն եռանկյուն» the triangle fills pale INK.<br>4. «հին հատվածը ներքնաձիգն է» W9 along CA; «նորը՝ էջը» W10 along CM.<br>5. «մյուս ծայրի հետ» the same picture at the orange line, small, for a second.<br>6. «պետք է ուղղահայաց լինի» the segment with both right angles; W11. | none |
| `system` | These two conditions give two equations with the unknowns t and r. Solving them, we get that t is minus two and a half and r is zero. That is exactly the third segment. But the answer can also be seen. | 1. «երկու հավասարում» `XY · d1 = 0`, `XY · d2 = 0` turn into `-6t + 16r = 15`, `-16t + 44r = 40`.<br>2. «Լուծելով դրանք» `t = -5/2`, `r = 0`.<br>3. «երրորդ հատվածն է» the ends of segment 3 light up: `M = (-3/2, 1/2, -4)` and `C`.<br>4. «կարելի է նաև տեսնել» the formulas fade, the eye sign returns. | the system; t = -5/2, r = 0; M |
| `shadow` | Look from above again. Every segment has its shadow on the floor, and a shadow is never longer than the segment. The ends of the shadow are on two parallel lines, so it cannot be shorter than the distance of those lines. And how much is that? The first segment is seen from above in its true length, three, and it makes an angle of forty-five degrees with the parallels. So the distance of the parallels is three over the root of two, about two point one two. There is no segment shorter than this. | 1. «հատակին ունի իր ստվերը» SIDE: a slanted segment, its shadow and the two drop lines.<br>2. «ստվերը երբեք հատվածից երկար չէ» the segment turns down until it is level: its shadow stays, the segment shrinks to it; W12.<br>3. «երկու զուգահեռ ուղիղների» the rise to ABOVE, the shadow lines light up; the shadow's end slides, never shorter than the gap.<br>4. «Առաջին հատվածը վերևից» segment 1 with `3`.<br>5. «քառասունհինգ աստիճանի» the angle `45°` and the right triangle with the hypotenuse 3.<br>6. «երեք բաժանած արմատ երկու» `3/√2 ≈ 2,12` on its leg.<br>7. «Սրանից կարճ հատված չկա» `length ≥ shadow ≥ 3/√2`, built from left to right. | 3; 45°; 3/√2 ≈ 2,12 |
| `lift` | And is there a segment whose length is exactly that? It has to be level, so that it is equal to its shadow, and the shadow has to be perpendicular to the parallels. The first segment is level, but its shadow is slanted. Let us lower it, always keeping it level: the shadow turns and gets shorter. At the height minus four it is perpendicular. Here the point of the orange line is C, and that of the blue line is M: one plus two t equals minus four, so t is minus two and a half. So the distance of the lines is three over the root of two. | Two pictures of the same moment: SIDE on the left, ABOVE on the right.<br>1. «պետք է հորիզոնական լինի» W13, first condition; «ուղղահայաց լինի զուգահեռներին» the second.<br>2. «Առաջին հատվածը հորիզոնական է» segment 1 in both pictures; the first condition gets a check, the second a red cross.<br>3. «Իջեցնենք այն» the segment goes down between the lines like a lift; on the right its shadow turns; height and length run live, `z: 5 to -4`, `3 to 2,12`.<br>4. «Մինուս չորս բարձրության վրա» it stops, both right angles appear, the second check.<br>5. «կետը ցեն է» C lights up; «կապույտինը՝ էմը» M; `1 + 2t = -4`, `t = -5/2`.<br>6. «Ուրեմն ուղիղների հեռավորությունը» one picture again; `d = 3/√2 ≈ 2,12` goes into the empty frame of `distance`. | z from 5 to -4; 3 to ≈ 2,12; t = -5/2; 3/√2 |
| `any` | Why did it help to look exactly from above? Take twice the first direction vector away from the second: zero, zero, two is left, a vertical vector. So the vertical direction lies in the plane of the two direction vectors. Whatever direction of that plane we look along, except the directions of the lines themselves, they look parallel, with the same distance between them. The distance of any two skew lines can be seen in the same way. | 1. «հենց վերևից» the eye sign over the lines, SIDE.<br>2. «հանենք առաջինի կրկնապատիկը» both arrows from one point, two blue arrows taken off the orange one: `d2 - 2 d1 = (0, 0, 2)`.<br>3. «ուղղորդ վեկտորների հարթության մեջ» a pale plane through the arrows, the eye sign in it.<br>4. «ցանկացած ուղղությամբ նայելիս» TURNTABLE: from ABOVE the space turns about MC by about 70 degrees, away from the directions of the lines; the two lines stay level, the gap with `3/√2` does not change, the floor tilts away under them. An inset shows the eye moving in the plane.<br>5. «բացի հենց ուղիղների» in the inset the two forbidden directions, blue and orange.<br>6. «ցանկացած երկու խաչվող ուղղի» W14. | d2 - 2 d1 = (0, 0, 2); 3/√2 |
| `formula` | And how do we compute it without looking? Call the vector product of the direction vectors n: it is perpendicular to both lines. Take any vector that joins the lines, for example from A to C. When its ends slide along the lines, only multiples of the direction vectors are added to it, and its projection on n does not change. The shortest segment itself has the direction of n, so the length of that projection is the distance: the absolute value of the scalar product divided by the length of n. In our example we get six over two root two, that is, three over the root of two again. | 1. «վեկտորական արտադրյալը» `n = d1 × d2 = (2, -2, 0)`, the INK arrow n at C, perpendicular to both.<br>2. «ա կետից ցե կետ» the vector AC = (-1, -4, -5).<br>3. «ծայրերը սահում են» both ends slide; two pale planes perpendicular to n hold the two lines, and the projection between them keeps its length.<br>4. «ուղղորդ վեկտորների պատիկներ» `AC + r d2 - t d1`, the added parts in their colours.<br>5. «ինքն ունի էնի ուղղությունը» the vector stops as MC, along n.<br>6. «սկալյար արտադրյալի մոդուլը» `d = \|AC · n\| / \|n\|`.<br>7. «վեց բաժանած» `6 / (2√2) = 3/√2`. | n = (2, -2, 0), AC = (-1, -4, -5), 6, 2√2, 3/√2 |
| `zero` | The numerator is the absolute value of the determinant made of the three vectors. If it is zero and the lines are not parallel, they meet. | 1. «կազմված որոշիչի» the determinant with the rows AC, d1, d2, `= 6`, beside the numerator; under it in letters, first row `x2 - x1, y2 - y1, z2 - z1`.<br>2. «Եթե այն զրո է» `= 0` in the letter form; the two pale planes move together and the lines meet in one point.<br>3. «ապա դրանք հատվում են» the point lights up. | the determinant is 6 here |
| `takeaway` | To sum up. If from one side two lines seem to meet, that does not yet mean that they have a common point. The shortest segment that joins skew lines is perpendicular to both. And when we look so that skew lines seem parallel, we see their true distance. | The takeaway card, three rows, each with a small live picture: FRONT, the segment with both right angles, ABOVE.<br>1. «Եթե մեկ կողմից» row 1.<br>2. «ամենակարճ հատվածն» row 2.<br>3. «զուգահեռ են երևում» row 3 with `d = \|AC · n\| / \|n\|`. | none new |
| `task_ask` | Now it is your turn. Here are two more skew lines. First find along which direction you have to look to see them parallel, then compute their distance. Pause and think. | 1. «ձեր հերթը» W15.<br>2. «ևս երկու խաչվող ուղիղ» the lines of problem 91 with their formulas `(9, -2, 0) + t(4, -3, 1)`, `(0, -7, 2) + r(-2, 9, 2)`, the picture turning slowly, on a path that stays away from the direction (2, -3, 0).<br>3. «Նախ գտեք» task line 1; «հետո հաշվեք» task line 2.<br>4. «Դադար տվեք» the pause sign, then the thinking ring, 6 s. | the two lines of problem 91 |
| `task_answer` | Take the second direction vector away from twice the first: we get ten, minus fifteen, zero. We look along this direction, and the lines seem parallel. It remains to compute. The vector minus three, minus two, six is perpendicular to both lines, and its length is seven. Its scalar product with the vector that joins the given points is forty-nine. Divide forty-nine by seven: the distance is seven. | 1. «հանենք երկրորդը» `2(4, -3, 1) - (-2, 9, 2) = (10, -15, 0)`.<br>2. «Նայում ենք այդ ուղղությամբ» the camera swings to the direction (2, -3, 0), without perspective: parallel lines.<br>3. «վեկտորն ուղղահայաց է» `n = (-3, -2, 6)`, `\|n\| = 7`.<br>4. «քառասունինն է» `(-9, -5, 2) · n = 27 + 10 + 12 = 49`.<br>5. «հեռավորությունը յոթ է» the shortest segment from (1, 4, -2) to (-2, 2, 4) grows in the gap, `49/7 = 7`. | (10, -15, 0); (-3, -2, 6); 7; (-9, -5, 2); 49; 7; ends (1, 4, -2), (-2, 2, 4) |
| `question` | And a question to think about at home; write the answer in the comments. What is the distance of these two lines, and along which direction do you have to look to see it? | 1. «Եվ մի հարց» W16; the end card with W17 and the credit.<br>2. «այս երկու ուղղի» the lines of problem 92: `(-3, 6, 3) + t(4, -3, 2)`, `(4, -1, -7) + r(8, -3, 3)`. No answer on the screen. | the two lines of problem 92 |
<!-- /beats -->

## The question card (`ask`)

«Ո՞ր հատվածն է ամենակարճը» with three rows; the digits are also on the segments in the picture.

| option | on the card | length | right? why not |
|--------|-------------|--------|----------------|
| 1 | «դիմացից մեկ կետ էր» | 3 | It tempts because its ends once seemed to touch. From the front the depth is not seen, and the depth is all of its length. It is level, but its shadow is slanted. |
| 2 | «ուղղահայաց՝ A կետից» | √(62/11) ≈ 2,37 | The best segment that starts at A, and perpendicular to the orange line only. Let its end at A move along the blue line, and it can still get shorter. |
| 3 | «C կետից դեպի կապույտը» | 3/√2 ≈ 2,12 | Right: perpendicular to both lines. |

The lengths appear only in `answer`. In SIDE the picture would give the answer away (2,91; 2,16; 1,39 on the screen), and
in FRONT the order is reversed, so the question is asked from the view EQUAL. Then `answer` turns to SIDE, and the three
bars have the true lengths.

## The takeaway card

1. «Մեկ կողմից երևացող հատումը դեռ ընդհանուր կետ չէ»
2. «Ամենակարճ հատվածն ուղղահայաց է երկու ուղղին էլ»
3. «Երբ խաչվող ուղիղները զուգահեռ են երևում, երևում է դրանց իսկական հեռավորությունը», with `d = |AC·n| / |n|`,
   `n = d1 × d2`

## The final task and the closing question

- **Task (problem 91).** First the direction: `2 d1 - d2 = (10, -15, 0)`, so along (2, -3, 0); any other combination of
  the two vectors that is not along one of them is just as right. Then the distance: `n = (-3, -2, 6)` (the vector product
  is five times this), `49 / 7 = 7`.
- **Closing question (problem 92).** Production note, never shown or said: the distance is 13; one of the directions is
  `2(4, -3, 2) - (8, -3, 3) = (0, -3, 1)`; `n = (-3, 4, 12)`.

## Words on the screen

| | Armenian | meaning |
|-|----------|---------|
| W1 | Դիմացից՝ կարծես հատվում են | from the front: they seem to meet |
| W2 | Վերևից՝ կարծես զուգահեռ են | from above: they seem parallel |
| W3 | Ո՛չ հատվում են, ո՛չ զուգահեռ են | they neither meet nor are parallel |
| W4 | Խաչվող ուղիղների հեռավորությունը | the title |
| W5 | դիմացից y-ը չի երևում | from the front y is not seen |
| W6 | վերևից z-ը չի երևում | from above z is not seen |
| W7 | ուղիղների հեռավորությունը՝ ամենակարճ հատվածի երկարությունը | the distance of the lines: the length of the shortest segment |
| W8 | Ինչո՞ւ ավելի կարճը չկա | why is there no shorter one |
| W9, W10 | ներքնաձիգ, էջ | hypotenuse, leg |
| W11 | ուղղահայաց երկու ուղղին էլ | perpendicular to both lines |
| W12 | ստվերը երկար չէ հատվածից | the shadow is not longer than the segment |
| W13 | հորիզոնական է / ստվերն ուղղահայաց է | it is level; its shadow is perpendicular |
| W14 | Նայեք d1-ի և d2-ի հարթության ուղղությամբ | look along a direction in the plane of d1 and d2 |
| W15 | Ձեր հերթն է | your turn (as in the series) |
| W16 | Մի հարց տանը մտածելու համար | a question for home (A102) |
| W17 | Պատասխանը գրեք մեկնաբանություններում | write the answer in the comments (A102) |

In the test shot also: «Ամենակարճ հատվածն ուղղահայաց է երկուսին էլ» (the shortest segment is perpendicular to both).

## Where this differs from the brief

- **`lift` instead of starting at C.** The brief finds M by going from C to the same height on line 1. That is still said
  and computed, but it looks lucky: why start at C? So the video first lowers segment 1, which is level already, keeping it
  level; its shadow turns, and there is exactly one height, z = -4, where it is perpendicular. The point of line 2 at that
  height is C. (Length² = 9/2 + (z + 4)²/18.) The two steps of F1, nothing shorter and reached, are kept apart.
- **The segment is called MC**, not MN: N and C are the same point, and one point with two names is a needless question
  for a first-semester student.
- **`system`** adds the way of the book's hint in one short beat, because that is how students will do the exercise.
- **Digits 1, 2, 3** for the options, see "Colours and signs".

## Length

| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 338 | 29 |
| `promise` | 162 | 14 |
| `data` | 222 | 19 |
| `front` | 328 | 28 |
| `skew` | 368 | 32 |
| `distance` | 257 | 22 |
| `ask` | 280 | 24 |
| `answer` | 281 | 24 |
| `slide` | 302 | 26 |
| `triangle` | 320 | 27 |
| `system` | 198 | 17 |
| `shadow` | 488 | 42 |
| `lift` | 532 | 46 |
| `any` | 427 | 37 |
| `formula` | 584 | 50 |
| `zero` | 117 | 10 |
| `takeaway` | 289 | 25 |
| `task_ask` | 161 | 14 |
| `task_answer` | 389 | 33 |
| `question` | 156 | 13 |
| thinking rings (`ask`, `task_ask`) | | 12 |
| total | 6199 | 543 = 9:03 |

At about 700 characters a minute (the Penney video: 13 422 characters in 18:52, pauses included).
If it has to be shorter: `zero`, then `system`, then the last sentence of `front`.

## Wordings for the owner

Not settled by the glossary or OWNER_ANSWERS. The narration uses the first form of each row; "attested" names a printed
source, not a decision.

| ID | in the script | question or other form |
|----|---------------|------------------------|
| S1 | «խաչվող ուղիղներ» = skew lines | Not in the glossary. Attested: 10th-grade geometry (imdproc.am), G. Ghazaryan, «Վերլուծական երկրաչափություն և գծային հանրահաշիվ», YSU 2015, problem 3.6 |
| S2 | «ուղղորդ վեկտոր» = direction vector | Not in the glossary (it has «ուղղորդ կոսինուս»). Attested: the same YSU book, page 50 |
| S3 | «ուղիղների հեռավորությունը» | The books write «ուղիղների միջև ընկած / եղած հեռավորությունը». The short form is used about 15 times; is it fine in speech? |
| S4 | «ստվեր» = the shadow of a line or a segment on the floor | The glossary term is «պրոյեկցիա». The script says «ստվեր» for the picture and «պրոյեկցիա» only for the projection on n |
| S5 | «հատակ» = the floor of the picture | Or «հորիզոնական հարթություն» |
| S6 | 3/√2 is read «երեք բաժանած արմատ երկու», 6/(2√2) «վեց բաժանած երկու արմատ երկու» | By analogy with A99 (ln 2 = «լոգարիթմ երկու»). Or «երեքը բաժանած երկուսի արմատի վրա» |
| S7 | «մոդուլը բաժանած էնի երկարության վրա» | «բաժանած ... վրա» here, but no case ending in S6. Is the mix fine? |
| S8 | Coordinates are read as a noun: «կապույտ ուղղի կետը երեք, հինգ, հինգն է», «ուղղորդ վեկտորը մեկ, մեկ, երկուսն է» | Or «(...) կոորդինատներով կետն է» |
| S9 | Letters with glued endings: «տեն», «էռը», «էնը», «էնի», «ցեն», «էմը», «իքսը», «իգրեկը», «զետը»; the points are «ա, բե, ցե, դե» | As in the derivative videos («դելտան», «տե զրո»). Is «ցեն» clear as "the point C"? |
| S10 | -5/2 is read «մինուս երկուսուկես», 3/2 «մեկուկես», 2,12 «երկու ամբողջ տասներկու հարյուրերորդ» | |
| S11 | «ո՛չ հատվում են, ո՛չ էլ զուգահեռ են» | Or with negative verbs: «ո՛չ հատվում են, ո՛չ էլ զուգահեռ» |
| S12 | «թվում է, թե դրանք հատվում են» in the voice, «կարծես հատվում են» on the screen | Is «կարծես» fine as a caption? |
| S13 | «զուգահեռ են երևում» = are seen as parallel | Or «զուգահեռ են թվում» everywhere |
| S14 | «իսկական երկարություն / հեռավորություն» = true length | Or «իրական» |
| S15 | «ինչպես է այն երևում մեկ հայացքից, եթե նայում եք ճիշտ կողմից» | Does «մեկ հայացքից» (at a glance) sound translated? |
| S16 | «դանդաղ պտտվենք դրանց շուրջը» for the camera going round | Or «շրջանցենք դրանք» |
| S17 | «նրա ստվերը թեք է» = slanted, not perpendicular | |
| S18 | «առաջինի կրկնապատիկը» = 2·d1, «ուղղորդ վեկտորների պատիկներ» = multiples of the vectors | |
| S19 | «Իջեցնենք այն՝ միշտ հորիզոնական պահելով» = lower the segment; «ուղղահայաց իջեցնենք» = drop a perpendicular | The same verb for both within two minutes |
| S20 | Title «Խաչվող ուղիղների հեռավորությունը» | Or «Երկու ուղիղ, որոնք չեն հանդիպում», «Հատվո՞ւմ են, թե՞ ոչ» |

Lint hints left on purpose: «իգրեկը իքսից» and «Երկրորդը ա կետից» keep -ը, because -ն before a spoken letter is heard as
part of it (owner, 2026-12-04).

