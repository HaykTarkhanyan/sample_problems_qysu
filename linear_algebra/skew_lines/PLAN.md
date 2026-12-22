# Skew lines: script, version 2 (2026-12-22)

What is said and what happens on the screen, from `BRIEF.md`. Version 2 follows the independent review
`reviews/2026-12-22_codex_script.md` (its table says what was done with each finding). The Armenian narration is
`animations/narration/skew_lines.hy.json` (same keys). `check_numbers.py` checks every formula below in its own beat, the
anchor phrases and the length. Exact coordinates and sizes are decided in the build.

**Working title:** «Խաչվող ուղիղների հեռավորությունը» (the distance between skew lines).

**After the video the student can**

1. say why a crossing seen from one side does not prove that two lines in space meet;
2. show that two lines are skew: no common point, and direction vectors that are not proportional;
3. say why the shortest segment between them is perpendicular to both, and find it;
4. compute the distance with `|AC·n| / |n|`, `n = d1 × d2`, and say why this works for any two skew lines;
5. find a direction of view that shows this distance.

**Source:** V. Mikaelian, *Linear Algebra, Theory and Algorithms*, exercise E.2.13 part 2 (with the parametrizations of
part 1), page 37; `system` is the way of the book's hint (solution on pages 435-436).

## Colours and signs

Line 1 is BLUE, line 2 ORANGE, with their shadows (dimmer) and direction vectors in the same colours. A segment between the
lines and the vector n are INK. RED is only for wrong. The pause card, the thinking ring and the check marks are INK, because
ORANGE is a line here. The floor, the axes and secondary formulas are MUTED. The three segments of the question are called
1, 2 and 3 and not by the letters ա, բ, գ, because the point A is read «ա կետ». The shortest segment is MC.

A small **eye sign** with a sight line marks a direction of view when the picture itself is seen from another side.

## Views

Every view is without perspective; only SIDE has a slight one, for depth, and only up to `triangle` (from `shadow` on it has
none, because there lengths are compared in the picture). The corner axes x, y, z stay during the whole 3D part; the
axis that shrinks to a point is the coordinate the view drops.

| name | direction | what it shows |
|------|-----------|---------------|
| FRONT | phi 90, theta -90 (along y) | the false crossing; y is not seen |
| SIDE | phi 60, theta -196, the resting view of the test shot | the lines apart, threads and shadows |
| ABOVE | phi 0 (along z); in the hook theta -225, the lines lie level on the screen; from `skew` on theta -90, x to the right and y up, so that `y = x + 2`, the 45° and the steps in x and y are read as on paper | parallel lines, the true gap; z is not seen |
| EQUAL | phi 55, theta 63 (= -297), only for the question | segments 1, 2, 3 look almost equally long (2,05; 2,14; 2,05), the lines are 12 degrees apart, no option is nearer than 25 degrees to a right angle |
| FACE-ON | from (-1, -1, 1), then from (-7, -2, 3) | the triangles A, M, C and A, K, C with true right angles |
| TURNTABLE | from the chosen direction (phi 58, theta -135) to ABOVE, turning about MC | the lines stay parallel, the gap stays, the space turns |

From FRONT the camera goes only one way round, past theta = -135 to SIDE: then the lines cross on the screen once, at the
false crossing. On the way between SIDE and EQUAL the apparent crossing would run along the lines, so they are dimmed to a
quarter while the camera moves there and back.

Why this EQUAL and not the review's (phi 67, theta 103): there the segments are only 1,33 long on the screen and the lines
cross in the middle of the picture, right after the video has shown that they do not meet. Here the segments are half as long
again, the crossing is outside the picture if the lines fade out below z = 9, and the condition of the review holds: the lines are clearly not parallel and no
option looks perpendicular.

## Beats

Phrases in « » are anchors, copied from the Armenian text of the beat. W1, W2, ... are the words on the screen (next table).

<!-- beats:skew_lines -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Look at these two lines. From the front they seem to meet. Now let us slowly go round them. These are two different points; from the front one was just behind the other. They are three apart. And from above the lines seem parallel. But they neither meet nor are they parallel: such lines are called skew. Which is the shortest segment that joins them, and from which side do you have to look to see it in its true length? | The test shot, stopped at 23.6 s, before the shortest segment appears.<br>1. «Նայեք այս երկու ուղղին» both lines are drawn upwards, their heads level.<br>2. «թվում է, թե դրանք հատվում են» the heads meet, the crossing lights up; W1.<br>3. «դանդաղ պտտվենք» the camera starts, FRONT to SIDE.<br>4. «երկու տարբեր կետ» the two lights, one in each colour, are apart.<br>5. «հեռավորությունը երեք է» `3` on the dashed segment.<br>6. «վերևից» the rise to ABOVE.<br>7. «զուգահեռ են թվում» W2.<br>8. «կոչվում են խաչվող» the title W3, the word for "skew" lit up.<br>9. «ամենակարճ հատվածը» a pale segment with a question mark slides between the lines.<br>10. «ո՞ր կողմից» the eye sign circles the lines once. | `3` |
| `data` | Here are the lines in coordinates. The blue one goes through the points A and B, its direction vector is one, one, two. We add it t times to the point A. The orange one goes through C and D, its direction vector is two, two, six. We add it r times to the point C. | The picture on the left, formulas on the right, the credit W18 small at the top right.<br>1. «Կապույտն անցնում է» `A = (1, 3, 1)`, `B = (2, 4, 3)` on the blue line and on the right.<br>2. «մեկ, մեկ, երկուսն է» the blue arrow from A to B, `d1 = (1, 1, 2)`.<br>3. «Ա կետին» a point runs from A along the blue line; `A + t d1 = (1 + t, 3 + t, 1 + 2t)`, the left side first.<br>4. «Նարնջագույնն անցնում է» `C = (0, -1, -4)`, `D = (2, 1, 2)`.<br>5. «երկու, երկու, վեցն է» the orange arrow, `d2 = (2, 2, 6)`.<br>6. «Ցե կետին» the same from C; `C + r d2 = (2r, -1 + 2r, -4 + 6r)`. | both lines |
| `front` | Why did the lines seem to meet from the front? Because from the front the y coordinate is not seen. When t is two, the point of the blue line is three, five, five. When r is one and a half, the point of the orange one is three, two, five. Only the y's differ, by three. | 1. «Ինչո՞ւ էր դիմացից» the camera goes to FRONT, the crossing lights up.<br>2. «իգրեկ կոորդինատը չի երևում» in the corner axes y is a point; it swells; W4.<br>3. «Երբ տեն երկու է» `t = 2: (3, 5, 5)` in blue.<br>4. «Երբ էռը մեկուկես է» `r = 3/2: (3, 2, 5)` in orange, right under it.<br>5. «Տարբերվում են միայն իգրեկները» the equal x and z dim, the middle numbers swell, `5 - 2 = 3`; the camera turns a little and the two points come apart. | the two points |
| `skew` | And from above z is not seen: we see the shadows of the lines on the floor. On the blue shadow y is always greater than x by two, on the orange one it is always smaller by one. So the shadows have no common point, and neither do the lines. | 1. «վերևից չի երևում զետը» the rise to ABOVE; z shrinks to a point; W5.<br>2. «ստվերները հատակին» the lines fade to half, the shadows light up.<br>3. «մեծ է երկուսով» a point runs along the blue shadow, `y = x + 2` beside it.<br>4. «փոքր է մեկով» the same on the orange one, `y = x - 1`.<br>5. «ընդհանուր կետ չունեն» both formulas pulse; W6 with a check. | two formulas |
| `parallel` | And are the lines parallel? For that one direction vector would have to be the other one multiplied by a number. The first coordinates are one and two, so the number can only be two. But then the third coordinate would be four, and it is six. Only the shadows are parallel. | 1. «ուղիղները զուգահեռ են» back to SIDE, both direction arrows from one point, the vectors on the right.<br>2. «մի թվով բազմապատկելով» `d2 = k d1`.<br>3. «Առաջին կոորդինատները» the first coordinates light up, `2 = k · 1`.<br>4. «միայն երկուսը» `k = 2`, the blue arrow grows to twice its length.<br>5. «երրորդ կոորդինատը կլիներ չորս» the third coordinates light up, `2 · 2 = 4 ≠ 6`; the two arrow tips are apart.<br>6. «միայն ստվերները» the two shadows pulse; W7 with a check. | k = 2; 4 and 6 |
| `distance` | Take a point on the blue line, a point on the orange one, and join them with a segment. There are infinitely many such segments, and their lengths can be different. The length of the shortest one is called the distance of the lines. | SIDE.<br>1. «կապույտ ուղղի վրա» a point on the blue line.<br>2. «միացնենք դրանք հատվածով» a point on the orange one, the segment grows between them.<br>3. «անվերջ շատ են» both ends run along the lines and leave about twelve pale copies.<br>4. «Ամենակարճի երկարությունը» the copies fade; W8 with an empty frame for the number. | none before the question |
| `ask` | Here are three segments, and one of them is the shortest of all possible ones. The first joins the two points that were one behind the other from the front. The second is the perpendicular from A to the orange line. The third goes from C to the blue line. From here all three look almost equal. Which one is the shortest? Pause and think. | The camera goes to EQUAL and stays there: a turn would give the answer away.<br>1. «Ահա երեք հատված» the three grow at their true places.<br>2. «Առաջինը միացնում է» plate 1.<br>3. «Երկրորդը ա կետից» plate 2. No right-angle mark in the picture: from here it would not look right; the card says it in words.<br>4. «Երրորդը ցե կետից» plate 3.<br>5. «գրեթե հավասար են երևում» the three pulse together.<br>6. «Ո՞րն է ամենակարճը» the question card.<br>7. «Դադար տվեք» the pause sign. The clip ends, then the thinking ring, 6 s, with the card in view. | none |
| `answer` | The third. The first one's length is three. The second one's is about two point three seven: from A there is no shorter one, but one can also start at another point. The third one's is about two point one two. And how do we know that there is no shorter segment? | EQUAL stays.<br>1. «Երրորդը» the check on 3, the card fades.<br>2. «Առաջինի երկարությունը» a copy of segment 1 leaves the picture and turns into the plane of the screen: a bar of true length, `3`.<br>3. «երեսունյոթ հարյուրերորդ» the same with segment 2, `≈ 2,37`.<br>4. «նաև այլ կետից» segment 2 stays as it is; a faint segment without a number or an angle appears from another blue point to K, and fades.<br>5. «տասներկու հարյուրերորդ» the third bar, `≈ 2,12`.<br>6. «ավելի կարճ հատված չկա» W9. | three lengths |
| `slide` | Leave one end of the segment at C and slide the other along the blue line, starting from A. The length is about six and a half at first, then it goes down to about two point one two and starts to grow again. In the shortest position the segment is perpendicular to the blue line. | SIDE.<br>1. «ցե կետում» segments 1 and 2 fade; the segment CA.<br>2. «սահեցնենք կապույտ ուղղով» its end X starts from A; the length runs live beside it.<br>3. «մոտ վեց ու կես» `≈ 6,48` holds for a moment.<br>4. «տասներկու հարյուրերորդ» X slows down at M, `≈ 2,12`.<br>5. «նորից սկսում աճել» X goes on to t = -14/5, still above the floor, `≈ 2,24`, and returns to M.<br>6. «ուղղահայաց է կապույտ ուղղին» the right angle at M. | live length |
| `triangle` | That is no accident. From C drop a perpendicular to the blue line. We get a right triangle: the old segment is the hypotenuse, the new one is a leg, and a leg is shorter. Now leave the point A where it is and move the other end along the orange line to the foot of the perpendicular: the segment gets shorter again. So the shortest segment must be perpendicular to both lines. | FACE-ON for the triangle A, M, C.<br>1. «ուղղահայաց իջեցնենք կապույտ ուղղին» the slanted segment CA; the perpendicular from C falls to M.<br>2. «ուղղանկյուն եռանկյուն» the triangle fills pale INK, the right angle at M.<br>3. «ներքնաձիգն է» W10 along CA.<br>4. «նորը՝ էջը» W11 along CM.<br>5. «ա կետը թողնենք տեղում» CA alone again; the camera turns to face the triangle A, K, C, and A pulses.<br>6. «մինչև ուղղահայացի հիմքը» the end C slides along the orange line to K; the triangle and the right angle at K.<br>7. «երկու ուղղին էլ» both lines pulse; W12. | none |
| `shadow` | And how short can a segment be? Look from the side at a segment and at its shadow on the floor. The shadow is equal to the horizontal leg of this triangle, and the segment is the hypotenuse: so the segment is not shorter than the shadow. And the shadow joins two parallel lines, so it is not shorter than their distance. | SIDE.<br>1. «որքա՞ն կարճ» one slanted segment between the lines.<br>2. «Կողքից նայենք հատվածին» its shadow on the floor and the two drop lines. The segment and its shadow do not move from now on.<br>3. «հորիզոնական էջին» the horizontal leg from the lower end of the segment, right above the shadow and equal to it; the vertical leg; the right angle.<br>4. «ստվերից կարճ չէ» the hypotenuse swells; W13.<br>5. «երկու զուգահեռ ուղիղ» the two shadow lines light up.<br>6. «դրանց հեռավորությունից» a pale perpendicular between them; W14. | none |
| `gap` | Let us compute it, looking from above. The first segment is horizontal, and it is seen in its true length, three. It is parallel to the y axis, and on the two shadows x and y grow equally, so the angle is forty-five degrees. So the legs of the triangle are equal, the hypotenuse is three, and the distance is three over root two, about two point one two. There is no segment shorter than this. | 1. «նայելով վերևից» the rise to ABOVE.<br>2. «երևում է իր իսկական երկարությամբ» segment 1 with `3`.<br>3. «զուգահեռ է իգրեկների առանցքին» its direction `(0, 1)`.<br>4. «իքսն ու իգրեկը հավասարապես են աճում» one step along the grid on a shadow, equal in x and y, `(1, 1)`.<br>5. «քառասունհինգ աստիճան» `45°`.<br>6. «եռանկյան էջերը հավասար են» the perpendicular leg, then the second one, with equal marks; `s² + s² = 3²`.<br>7. «երեք բաժանած արմատ երկու» `s = 3/√2 ≈ 2,12`.<br>8. «Սրանից կարճ հատված չկա» `length ≥ shadow ≥ 3/√2`, built from left to right. | the lower bound |
| `lift` | And is there a segment whose length is exactly that? It has to be horizontal, so that it is equal to its shadow, and the shadow has to be perpendicular to the parallels. The first segment is horizontal, but its shadow is slanted. Let us lower the segment, always keeping it horizontal: the shadow turns and gets shorter. | Two pictures of the same moment: SIDE on the left, ABOVE on the right.<br>1. «պետք է հորիզոնական լինի» W15.<br>2. «ուղղահայաց լինի զուգահեռներին» W16.<br>3. «Առաջին հատվածը հորիզոնական է» segment 1 in both pictures, `z = 5`, `3`; a check at W15.<br>4. «ստվերը թեք է» a RED cross at W16.<br>5. «Իջեցնենք հատվածը» it goes down between the lines like a lift; height and length run live.<br>6. «պտտվում է ու կարճանում» on the right the shadow turns; the lift pauses on the way at `z = -1`, the shadow is still slanted. | live z and length |
| `stop` | Where do we stop? From one end of the shadow to the other, x and y change. If the sum of these changes is zero, the shadow is perpendicular to the parallels. That happens when z is minus four. Here the point on the orange line is C, and on the blue one it is M. So the shortest is the segment MC, and the distance of the lines is three over root two. | 1. «Որտե՞ղ կանգ առնենք» the lift still pauses at z = -1; the right picture gets larger.<br>2. «փոխվում են իքսը և իգրեկը» the two steps of the shadow, along x and along y, and `Δx + Δy = 1 - 2 = -1`; small under it `(Δx, Δy) · (1, 1)`, the scalar product with the direction of the parallels.<br>3. «գումարը զրո է» the segment goes on down, the sum runs live to `Δx + Δy = 3/2 - 3/2 = 0`.<br>4. «զետը մինուս չորս է» it stops, `z = -4`; both right angles; the check at W16.<br>5. «ցե կետն է» `-4 + 6r = -4`, `r = 0`, `C = (0, -1, -4)`.<br>6. «էմ կետը» `1 + 2t = -4`, `t = -5/2`, `M = (-3/2, 1/2, -4)`.<br>7. «ամենակարճը էմ ցե հատվածն է» MC lights up in both pictures; it is the third segment of the question.<br>8. «երեք բաժանած արմատ երկու» one picture again; `d = 3/√2 ≈ 2,12` goes into the empty frame of W8. | z = -4, M, C, d |
| `system` | The computation gives the same. Take one point on each line and require that the scalar product of the vector joining them with both direction vectors is zero. We get two equations, and their solution gives the same segment. | 1. «վերցնենք մեկ կետ» X on the blue line, Y on the orange one, `XY = (2r - t - 1, 2r - t - 4, 6r - 2t - 5)`.<br>2. «սկալյար արտադրյալը» `XY · d1 = 0`, then `XY · d2 = 0`, each with its right angle in the picture.<br>3. «երկու հավասարում» `-6t + 16r = 15`, `-4t + 11r = 10` (the second divided by 4).<br>4. «տալիս է նույն հատվածը» `r = 0, t = -5/2`; X slides to M, Y to C. | the system |
| `general` | It is so for any two skew lines. Call the vector product of the direction vectors n: it is perpendicular to both lines. Split the vector that joins the lines into two parts: one has the direction of n, the other lies in the plane of the direction vectors. By sliding the ends we can make the second part zero, and the first never changes. So a shortest segment always exists, and it is exactly the first part. | Two lines without numbers, in the same colours; the numbers of the example are gone.<br>1. «ցանկացած երկու խաչվող ուղղի» the lines tilt through two or three other positions and stop.<br>2. «նշանակենք էն» `n = d1 × d2`, the INK arrow from a common origin of the direction arrows.<br>3. «բաժանենք երկու մասի» a joining vector and its two parts, `w = a d1 + b d2 + c n`.<br>4. «հարթության մեջ է» the pale plane of the two direction vectors at one end; the part in it as a blue and an orange arrow.<br>5. «Ծայրերը սահեցնելով» the blue end slides by a, the blue arrow is used up; the orange end slides back by b, the orange arrow is used up.<br>6. «երբեք չի փոխվում» the n part has kept its length and direction all the time; it pulses. In a pale copy of the start the joining vector is the hypotenuse and the n part a leg: no joining segment is shorter than it.<br>7. «միշտ գոյություն ունի» only it is left between the lines, with both right angles. | the general split |
| `formula` | Let us compute the length of this part. Take the vector that goes from A to C and divide the absolute value of its scalar product with n by the length of n. In our example the numerator is six and the denominator two root two. Again we get three over root two. | Our two lines again.<br>1. «այդ մասի երկարությունը» the n part gets a bracket with d.<br>2. «ա կետից ցե կետ» `AC = (-1, -4, -5)`, and `n = (2, -2, 0)`.<br>3. «սկալյար արտադրյալի մոդուլը» the numerator of `d = \|AC · n\| / \|n\|`.<br>4. «էնի երկարության վրա» its denominator.<br>5. «համարիչը վեց է» `AC · n = -2 + 8 + 0 = 6`.<br>6. «երկու արմատ երկու» `\|n\| = 2√2`.<br>7. «Նորից ստանում ենք» `6/(2√2) = 3/√2`, a check. | n, AC, 6, 2√2 |
| `zero` | The product in the numerator can also be written as a determinant of these three vectors. If the lines are not parallel and the determinant is zero, then they lie in one plane and meet. | The numbers of our example go away; two generic lines without names.<br>1. «որպես որոշիչ» the determinant in letters, without a value: the coordinate differences in the first row, the two direction rows under it.<br>2. «Եթե ուղիղները զուգահեռ չեն» the two directions pulse; they stay fixed.<br>3. «որոշիչը զրո է» `det[x2 - x1, y2 - y1, z2 - z1; d1; d2] = 0`; one line moves towards the other together with its pale plane, until the planes are one.<br>4. «նույն հարթության մեջ են» this common plane lights up.<br>5. «հատվում են» the common point lights up. | the criterion |
| `any` | And from which side should we look to see the distance at once? In the plane of the direction vectors choose a direction that is not parallel to either line, and look along it, without perspective. n is perpendicular to our line of sight. So the shortest segment is seen in its true length and at right angles to both lines. Looking from above was such a case. | The high point: few words on the screen, one long calm move.<br>1. «ո՞ր կողմից նայենք» the eye sign and our two lines, MC between them.<br>2. «հարթության մեջ ընտրենք» both direction arrows from one point and their pale plane; the eye sign moves inside this plane.<br>3. «զուգահեռ չէ ուղիղներից ոչ մեկին» the two forbidden sight lines in the plane, blue and orange, dashed.<br>4. «նայենք այդ ուղղությամբ» the plane comes apart into two parallel ones, one through each line; the camera takes the place of the eye, both planes are seen edge-on and become two parallel lines.<br>5. «առանց հեռանկարի» W17.<br>6. «Էնն ուղղահայաց է» n lies in the plane of the screen.<br>7. «իր իսկական երկարությամբ» MC lights up with `3/√2`.<br>8. «երկու ուղղին էլ ուղղահայաց» both right angles. Now the TURNTABLE: the space turns about MC, the floor tilts away, the two lines and MC do not move.<br>9. «Վերևից նայելն» the turn ends in ABOVE; small: `d2 - 2 d1 = (0, 0, 2)`. | the gap |
| `takeaway` | To sum up. If from one side two lines seem to meet, that does not yet prove that they meet. The shortest segment that joins skew lines is perpendicular to both. And when we look without perspective and skew lines seem parallel, we see their true distance. | The takeaway card, three rows, each with a small live picture (FRONT, MC with its right angles, ABOVE).<br>1. «Եթե մեկ կողմից» row 1.<br>2. «ամենակարճ հատվածն» row 2.<br>3. «առանց հեռանկարի» the heading of row 3, W17, stays to the end.<br>4. «զուգահեռ են երևում» row 3, and on a line of its own `d = \|AC · n\| / \|n\|`, `n = d1 × d2`. | the formula |
| `task_ask` | Now it is your turn. Here are two more skew lines. First find one direction of view in which they seem parallel, then compute their distance. Pause and think. | 1. «ձեր հերթը» W19.<br>2. «ևս երկու խաչվող ուղիղ» `(9, -2, 0) + t(4, -3, 1)` in blue, `(0, -7, 2) + r(-2, 9, 2)` in orange; the picture turns slowly, phi 70, theta from 200 to 160, far from every direction that shows the distance.<br>3. «դիտման մի ուղղություն» task line 1, W20.<br>4. «հաշվեք դրանց հեռավորությունը» task line 2, W21.<br>5. «Դադար տվեք» the pause sign. The clip ends, then the thinking ring, 6 s, with the lines and both task lines in view. | the two lines |
| `task_view` | Let us try to find a horizontal direction. The third coordinates of the direction vectors are one and two, so take the second away from twice the first: we get ten, minus fifteen, zero. We look along this direction, and the lines seem parallel. | 1. «հորիզոնական ուղղություն» `u = (4, -3, 1)`, `v = (-2, 9, 2)`.<br>2. «մեկ և երկու են» the third coordinates light up.<br>3. «հանենք երկրորդը» `2u - v = (10, -15, 0)`.<br>4. «Նայում ենք այս ուղղությամբ» the camera swings from (70, 160) to (90, 123.7), without perspective: parallel lines and an empty gap. | the direction |
| `task_answer` | Now let us compute the distance. The vector product is five times the vector minus three, minus two, six. We only need the direction, so take this short vector: its length is seven. Its scalar product with the vector that joins the given points is forty-nine. Divide forty-nine by seven: the distance is seven. | 1. «Վեկտորական արտադրյալը» `u × v = (-15, -10, 30)`, then at «հնգապատիկն է» `= 5 · (-3, -2, 6)`.<br>2. «կարճ վեկտորը» `m = (-3, -2, 6)`, the arrow m in the gap.<br>3. «երկարությունը յոթ է» `\|m\| = 7`.<br>4. «քառասունինն է» `(-9, -5, 2) · m = 27 + 10 + 12 = 49`.<br>5. «բաժանում ենք յոթի» `49/7 = 7`.<br>6. «հեռավորությունը յոթ է» the shortest segment grows in the gap with its right angles. | 7 |
| `question` | And a question to think about at home; write the answer in the comments. Find the distance of these two lines and one direction of view in which this distance is seen. | The end card. Nothing that gives the answer: no gap, no number; the picture stands still at phi 60, theta 120.<br>1. «Եվ մի հարց» W22 and the two lines `(-3, 6, 3) + t(4, -3, 2)`, `(4, -1, -7) + r(8, -3, 3)`, which stay to the end.<br>2. «պատասխանը գրեք մեկնաբանություններում» W23.<br>3. «այս երկու ուղղի հեռավորությունը» prompt 1, W21.<br>4. «դիտման մի ուղղություն» prompt 2, W24. After the voice the credit W26, small at the bottom. | the two lines |
<!-- /beats -->

## The question card (`ask`)

«Ո՞ր հատվածն է ամենակարճը» with three rows; the digits are also on the segments in the picture.

| option | on the card | length | right? why not |
|--------|-------------|--------|----------------|
| 1 | «ծայրերը դիմացից համընկնում էին» | 3 | It tempts because its ends once seemed to touch. From the front the depth is not seen, and the depth is all of its length. |
| 2 | «A կետից՝ ուղղահայաց նարնջագույնին» | √(62/11) ≈ 2,37 | The shortest of those that start at A, but perpendicular to the orange line only. |
| 3 | «C կետից դեպի կապույտ ուղիղը» | 3/√2 ≈ 2,12 | Right: perpendicular to both lines. |

## The takeaway card

1. «Մեկ կողմից երևացող հատումը կարող է խաբուսիկ լինել»
2. «Ամենակարճ հատվածն ուղղահայաց է երկու ուղղին էլ»
3. heading W17, then «Երբ զուգահեռ են երևում, միջև եղած հեռավորությունն իսկականն է»; the formula on a line of its own

## The final task and the closing question

- **Task.** Many directions are right: every combination of the two direction vectors that is not along one of
  them. The video takes the horizontal one because it is the easiest to find. The vector product is five times
  (-3, -2, 6); the shorter vector gives the same distance, because only the direction of the normal matters.
- **Closing question.** Production note, never shown or said: the distance is 13; one of the directions is
  `2(4, -3, 2) - (8, -3, 3) = (0, -3, 1)`.

## Words on the screen

| | Armenian | meaning |
|-|----------|---------|
| W1 | Դիմացից՝ կարծես հատվում են | from the front: they seem to meet (as in the test shot) |
| W2 | Վերևից՝ կարծես զուգահեռ են | from above: they seem parallel (as in the test shot) |
| W3 | Խաչվող ուղիղների հեռավորությունը | the title |
| W4 | դիմացից y-ը չի երևում | from the front y is not seen |
| W5 | վերևից z-ը չի երևում | from above z is not seen |
| W6 | չեն հատվում | they do not meet |
| W7 | զուգահեռ չեն | they are not parallel |
| W8 | ուղիղների հեռավորությունը | the distance of the lines, with an empty frame |
| W9 | Ինչո՞ւ ավելի կարճը չկա | why is there no shorter one |
| W10, W11 | ներքնաձիգ, էջ | hypotenuse, leg |
| W12 | ուղղահայաց երկու ուղղին էլ | perpendicular to both lines |
| W13 | հատվածը ստվերից կարճ չէ | the segment is not shorter than its shadow |
| W14 | ստվերը զուգահեռների հեռավորությունից կարճ չէ | the shadow is not shorter than the distance of the parallels |
| W15 | 1. հորիզոնական է | 1. it is horizontal |
| W16 | 2. ստվերն ուղղահայաց է | 2. its shadow is perpendicular |
| W17 | ուղղահայաց պրոյեկցիա (առանց հեռանկարի) | orthogonal projection (without perspective) |
| W18 | Վարժություն E.2.13 (մաս 2)՝ Վ. Միքայելյանի գծային հանրահաշվի դասախոսություններից, էջ 37 | the credit of the main example: exercise E.2.13 (part 2), from V. Mikaelian's lectures on linear algebra, page 37 (two lines in `data`) |
| W19 | Ձեր հերթն է | your turn (as in the series) |
| W20 | 1. գտեք դիտման մի ուղղություն | 1. find one direction of view |
| W21 | հաշվեք հեռավորությունը | compute the distance (task line 2, prompt 1) |
| W22 | Մի հարց տանը մտածելու համար | a question for home (A102) |
| W23 | Պատասխանը գրեք մեկնաբանություններում | write the answer in the comments (A102) |
| W24 | գտեք ուղղություն, որով այն երևում է | find a direction in which it is seen |
| W25 | «Ցանկացած երկու խաչվող ուղիղ», «Մեր օրինակը» | any two skew lines; our example: which lines are on the screen, from `general` to `any` |
| W26 | Տեսանյութի հիմնական օրինակը՝ Վ. Միքայելյանի գծային հանրահաշվի դասախոսություններից (վարժություն E.2.13) | the credit on the end card: the main example of the video is from V. Mikaelian's lectures on linear algebra (exercise E.2.13); so the closing question is not taken for his |

## Where this differs from the brief

- **`lift` and `stop` instead of starting at C.** The brief finds M by going from C to the same height on line 1, which looks
  lucky. Here segment 1, which is horizontal already, is lowered; there is exactly one height, z = -4, where its shadow is
  perpendicular, and the video shows why it stops there.
- **The segment is called MC**, not MN: N and C are the same point.
- **`system`** is a short second check, the way of the book's hint.
- **`general` before `any`:** the formula and the rule for the view both rest on the general split, not on the example.
- **Digits 1, 2, 3** for the options.

## What the build does differently

- **`slide`** is already seen face-on, from (-1, -1, 1), and not from SIDE: the length that runs on the screen is then the
  length one sees, and the right angle at M is a right angle in the picture. `triangle` starts in the same view.
- **`skew`:** the axes x and y are drawn on the floor and the shadows are marked where they meet the y axis (2 and -1), so
  that `y = x + 2` and `y = x - 1` can be read off the picture.
- **`answer`:** a check stays beside segment 3 while the lengths come.
- **`ask`:** the pause line stands at the bottom of the card and the thinking ring beside it.
- **`shadow`:** W14 stands in three lines, `task_ask`: W21 in two (the panel is 4,4 units wide).
- **`system`:** XY as a column; X and Y start at M and C, leave them and come back; the two right angles are there only when
  they stand at M and C, because elsewhere they would be false.
- **`general`:** the lines go through two other positions without touching (at least 1,8 apart); the arrows d1, d2, n
  stand in front of the lines, in the plane of the blue one; the part of w in that plane is first one dashed segment, so
  that w, c n and it are a right triangle, and then the blue and the orange arrow.
- **`takeaway`:** the small pictures move: the crossing comes apart, the last one turns from phi 55 to ABOVE.
- **`any`:** the turn is phi 58 to 0 and not 70 to 0, and points on the two lines run towards MC, so that one sees that it is
  the space that turns.

- **With the recorded voice** (547,6 s with the first take of `front`, now 548,0 s) the cues follow the pauses of each clip,
  not the share of the characters (`skew_lines_voice.py`; `cue_check.py` lists every picture that is more than 0,4 s off).
  Three beats got more cues: `parallel` (the two vectors when they are named, 6 when it is said), `general` (the plane comes
  with «մյուսն ուղղորդ վեկտորների») and `task_view` (2u, then - v, then the result, then its zero).
- **`any`** ends with a rest of about 4 s after the voice. The lines do not get darker under the floor there, nor in `slide`
  and `triangle`.
- **`general` to `any`:** W25 at the top right says which lines are on the screen. It comes when the letters and the axes go
  in `general`; after that it goes before the lines change and comes back with its new text when they have arrived; in
  `zero` it goes when the two lines come together, because then they are not skew.
- **Subtitles:** the render writes one entry per beat, `sentence_srt.py` makes a second file with one entry per sentence.
- **`takeaway`:** the whole card is there from the start, pale; every row lights up with its sentence.
- **A slow drift** (about 3 degrees in 9 s) follows the camera moves of `data`, `parallel`, `distance`, `system`, `general`
  and `formula`, because the depth of the picture is seen from it. Where lengths or right angles are read off (`ask`,
  `slide`, `triangle`, `shadow`, `gap`, `any`) the camera stands still.

## Cut from version 1

`promise` (its question is now in the hook); in `front` "x is the same, z is the same" and "one is just behind the other"
(said in the hook); in `distance` the opening question; in `slide` the small graph of the length and the first sentence; in
`system` the solution read aloud; in `any` the subtraction d2 - 2 d1 as an argument (only shown at the end); the numerical
value of the determinant in `zero`; on the screen the line "neither meet nor parallel".

## Length

| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 416 | 36 |
| `data` | 264 | 23 |
| `front` | 250 | 21 |
| `skew` | 216 | 19 |
| `parallel` | 281 | 24 |
| `distance` | 226 | 19 |
| `ask` | 329 | 28 |
| `answer` | 253 | 22 |
| `slide` | 266 | 23 |
| `triangle` | 341 | 29 |
| `shadow` | 278 | 24 |
| `gap` | 399 | 34 |
| `lift` | 287 | 25 |
| `stop` | 339 | 29 |
| `system` | 229 | 20 |
| `general` | 411 | 35 |
| `formula` | 249 | 21 |
| `zero` | 168 | 14 |
| `any` | 345 | 30 |
| `takeaway` | 284 | 24 |
| `task_ask` | 162 | 14 |
| `task_view` | 239 | 20 |
| `task_answer` | 318 | 27 |
| `question` | 166 | 14 |
| clips | 6716 | 576 |
| with two thinking rings | | 588 = 9:48 |

At 700 characters a minute (the Penney video: 13 422 characters in 18:52), plus two thinking rings of 6 s after the clips of
`ask` and `task_ask`. The recorded clips will settle it. If it has to be shorter: `zero` (it stands between the formula and
the high point), then `system`.

## Wordings for the owner

"Decide" = I am not sure, or it is used often; "fine unless he objects" = my choice, with a reason or a source.

| ID | in the script | other form or reason | |
|----|---------------|----------------------|-|
| S20 | Title «Խաչվող ուղիղների հեռավորությունը» | «Երկու ուղիղ, որոնք չեն հանդիպում»; «Հատվո՞ւմ են, թե՞ ոչ» | **decide** |
| S3 | «ուղիղների հեռավորությունը» in the voice and in the title | the books write «ուղիղների միջև ընկած / եղած հեռավորությունը» | **decide** |
| S6 | 3/√2 is read «երեք բաժանած արմատ երկու», 2√2 «երկու արմատ երկու» | like A99 («լոգարիթմ երկու»); or «երեքը բաժանած երկուսի արմատի վրա» | **decide** |
| S21 | «առանց հեռանկարի» = without perspective; on the screen «ուղղահայաց պրոյեկցիա (առանց հեռանկարի)» | not in the glossary | **decide** |
| S9 | letters in the voice: «տեն», «էռը», «էնը», «ա կետ», «ցե կետ», «էմ ցե հատվածը» | is «էմ ցե հատվածը» clear as "the segment MC"? | **decide** |
| S22 | «դիտման մի ուղղություն» = one direction of view | «նայելու մի ուղղություն» | **decide** |
| S23 | the spelling «Վ. Միքայելյան» in the credit | his page at YSU | confirmed |
| S1 | «խաչվող ուղիղներ» = skew lines | G. Ghazaryan, «Վերլուծական երկրաչափություն և գծային հանրահաշիվ», YSU 2015, problem 3.6 | fine unless he objects |
| S2 | «ուղղորդ վեկտոր» = direction vector | the same book, page 50 | fine unless he objects |
| S4 | «ստվեր» = the shadow of a line or a segment on the floor | the glossary term «պրոյեկցիա» is on the screen in W17 | fine unless he objects |
| S5 | «հատակ» = the floor of the picture | everyday word on purpose | fine unless he objects |
| S7 | «մոդուլը բաժանենք էնի երկարության վրա» | now a full verb, so the mix with S6 is gone | fine unless he objects |
| S8 | «կապույտ ուղղի կետը երեք, հինգ, հինգն է» | coordinates read as a noun | fine unless he objects |
| S10 | «մոտ վեց ու կես» for 6,48, with the exact digits on the screen | shorter by ear | fine unless he objects |
| S11 | «ո՛չ հատվում են, ո՛չ էլ զուգահեռ են» | «... ո՛չ էլ զուգահեռ» | fine unless he objects |
| S12 | «կարծես» in the two captions of the test shot | he has seen the shot | fine unless he objects |
| S13 | «զուգահեռ են երևում» = are seen as parallel | «զուգահեռ են թվում» only in the hook, where it is an illusion | fine unless he objects |
| S14 | «իսկական երկարություն» = true length | «իրական» | fine unless he objects |
| S16 | «դանդաղ պտտվենք դրանց շուրջը» | «շրջանցենք դրանք» | fine unless he objects |
| S17 | «ստվերը թեք է» = not perpendicular | | fine unless he objects |
| S19 | «իջեցնենք հատվածը» (lower) and «ուղղահայաց իջեցնենք» (drop) | three beats apart now | fine unless he objects |
| S24 | «Մեկ կողմից երևացող հատումը կարող է խաբուսիկ լինել» (takeaway, row 1) | | fine unless he objects |
| S25 | «միացնող վեկտոր» = the vector joining the two lines, «երկու մասի բաժանենք» = split into components | the glossary has «բաղադրիչ»; «մաս» is simpler for the ear | fine unless he objects |

Dropped with their sentences: S15 («մեկ հայացքից») and S18 («պատիկներ»). Lint hints left on purpose: -ը before a spoken letter
(«իգրեկը իքսից», «Երկրորդը ա կետից», «ամենակարճը էմ ցե»), because -ն there is heard as part of the letter (owner,
2026-12-04).
