# A fan instead of columns: area in polar coordinates (script, version 1)

The script of the video `ma_polar`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_polar.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what differs from the brief is listed at the end. Coordinates and sizes are decided in the build. Not seen by the
owner yet.

`python -I math_analysis/active_videos/polar/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors in both languages, searches plan and narration for listed strings that would give
an answer away before its stop, and checks the stops, the big moves and the length.

**Working title:** «Մակերեսը հովհարով, ոչ թե սյուներով» (An area by a fan, not by columns).

**After the video the student can:**

1. say why the area swept by a turning ray is ½∫r² dθ and not ∫r dθ;
2. catch such an area between an inner and an outer fan of sectors, and say how far apart the two are;
3. test a proposed formula with a second example, instead of trusting the first one that fits;
4. choose the right angles: only where the curve has points, and no place counted twice.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 6.1.5 (PDF pages 175-177): the sector with m_i and M_i, formula (1.8),
Archimedes' spiral, the lemniscate. The book writes the two sums down, with one still figure of a sector. The guesses, the fan that
closes, the match with the parabola and the friend's rule are ours. The video works without the book. Sister video: `ma_darboux`
(sums from below and above), same words, same colours, the same 14/64 and 30/64.

## The thread

Three guesses for the spiral: a half, a third, a quarter of the disc. They are not decoration, each one is a real way of thinking: a half is
the mean distance, a quarter is the square of the mean distance, a third is the mean of the squares. The fans throw them out one by
one: four sectors exclude the half (30/64 < 32/64), eight sectors exclude the quarter (140/512 > 128/512). What is left is not proved by
being left; the parabola proves it. Then the same question, why the square, is asked about a general curve.

## Colours

As in `ma_darboux`: the inner fan, its columns and its sum s BLUE, the outer fan, its columns and its sum S ORANGE, their difference RED and
nothing else. INK: the ray, the point that glows at its end, the curves, formulas, cards; the area of a figure is a pale INK fill. MUTED:
the circle of the disc, axes, the rays that divide the turn, ghosts, a ray that has no point. A wrong option gets an INK cross, a right one an
INK check, never RED.

## Fixed places on the screen

- **Left: the unit disc,** centre and circle, the angle 0 to the right, turning against the clock. All figures live in this disc.
- **The scale,** a vertical number line from 0 to 1 right of the disc, 'part of the disc': three ticks for the guesses (a = 1/2, b = 1/3,
  c = 1/4), a BLUE mark at s, an ORANGE mark at S. It is the scale of `ma_darboux`; s and S are parts of the disc, the areas are πs and πS.
- **Panel,** right: question cards and sums; in `match` and `third` the graph of x² on [0, 1], as high as the scale.
- **Pause sign with its ring:** the lower right corner, same look as in the other videos of the series.
- **One line at the bottom** for a condition, usually empty.

Everything is flat (2D).

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian is listed below). **hold n s** is silence after the last word.
At a stop the pause sign comes with its words, **the ring starts after the last syllable and runs for the full pause.**

<!-- beats:ma_polar -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Imagine a radar screen. The ray turns evenly about the centre and makes one full turn. Meanwhile a point moves evenly along the ray, from the centre to the circle. Its path is a spiral. What part of the disc does the segment joining the point to the centre cover? | 1. At "a radar screen" [ռադարի էկրան] the MUTED circle, its centre and the INK ray, pointing to the right; the title above.<br>2. At "The ray turns evenly" [Ճառագայթը հավասարաչափ] one full turn, 4 s, with a short afterglow that fades; nothing stays behind.<br>3. At "a point moves evenly" [մի կետ ճառագայթի վրայով] the point starts at the centre and the ray turns again, 6 s: the spiral is drawn, the pale INK area grows behind the segment.<br>4. At "Its path is a spiral" [Դրա հետագիծը գալարագիծ է] the spiral pulses, the word 'spiral'.<br>5. At "What part of the disc" [Շրջանի ո՞ր մասն է] the area pulses, a question mark in it. | none |
| `guess_ask` | First option: a half. Second: one third. Third: one quarter. Remember your answer, we will test all three. Pause and think. | 1. At "First option" [Առաջին տարբերակ] the card 'What part of the disc is covered?' with a.<br>2. At "Second: one third" [Երկրորդ՝ մեկ երրորդը] b; at "Third: one quarter" [Երրորդ՝ մեկ քառորդը] c.<br>3. At "we will test all three" [երեքն էլ կստուգենք] the scale from 0 to 1 comes in, 'part of the disc'; the letters a, b, c go to their ticks on it.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 5 s. | `1/2`; `1/3`; `1/4` |
| `share_ask` | Columns do not suit here: while turning, the ray covers sectors. Let us take the radius of the disc as one and divide the turn into four equal parts. In the last part the distance of the point from the centre is at least three quarters, so this sector is covered completely. What part of the disc is it? Pause and compute. | 1. At "Columns do not suit" [Սյուներն այստեղ] two MUTED columns stand in the area for a moment, the ray runs through them at an angle; they leave.<br>2. At "the ray covers sectors" [ճառագայթը սեկտորներ է ծածկում] the ray turns a little, the narrow sector it leaves lights up.<br>3. At "the radius of the disc as one" [Շրջանի շառավիղը վերցնենք մեկ] a radius with its length.<br>4. At "four equal parts" [չորս հավասար մասի] four MUTED rays divide the turn.<br>5. At "In the last part" [Վերջին մասում] the ray runs through the last part, 2 s; the point is marked where the part begins, at distance 3/4, and the segment only gets longer from there.<br>6. At "this sector" [այս սեկտորն ամբողջությամբ] the BLUE sector of radius 3/4 in this part.<br>7. At "What part of the disc" [Շրջանի ո՞ր մասն է այն] the question on the panel, 'What part of the disc is the blue sector?'.<br>8. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The scale has no mark yet. | `r = 1`; `n = 4`; `r = 3/4` |
| `share_answer` | Nine sixty-fourths. Area is proportional to the square of the radius. The full disc of radius three quarters is nine sixteenths of the big disc, and the sector is a quarter of it. If you got three sixteenths, you forgot the square. | 1. At "Nine sixty-fourths" [Ինը վաթսունչորսերորդը] the number in the sector.<br>2. At "the square of the radius" [շառավղի քառակուսուն] the first line on the panel.<br>3. At "The full disc" [լրիվ շրջանը] the sector goes on round to a whole pale BLUE disc of radius 3/4 inside the unit disc.<br>4. At "a quarter of it" [դրա քառորդը] only the quarter stays; the second line.<br>5. At "three sixteenths" [երեք տասնվեցերորդ] the wrong line with an INK cross. | `9/64`; `(3/4)² = 9/16`; `9/16 · 1/4 = 9/64`; `3/4 · 1/4 = 3/16` |
| `fan` | Let us do the same for the whole turn. In each part we take the smallest distance. The four inner sectors together are fourteen sixty-fourths of the disc. With the largest distances we get the outer sectors, thirty sixty-fourths. The covered part is between these two fans. But a half is thirty-two sixty-fourths, so the first option is wrong. | **High point 1 begins.**<br>1. At "the whole turn" [ամբողջ պտույտի համար] the ray goes back to the angle 0; the area is pale.<br>2. At "In each part" [Ամեն մասում] the ray turns once, 5 s, and leaves a fan: in each part a BLUE sector whose radius is the distance at the beginning of the part. The first one has radius 0, only its point is there. Below: 'The distance grows: the smallest is at the beginning of a part, the largest at its end'.<br>3. At "together are fourteen" [միասին շրջանի] the four squares go into the sum, the last one, the student's, pulses; s and its BLUE mark on the scale.<br>4. At "With the largest distances" [Ամենամեծ հեռավորություններով] the ray turns again, 4 s, and leaves the ORANGE sectors behind the BLUE ones.<br>5. At "thirty sixty-fourths" [երեսուն վաթսունչորսերորդ] the second sum; S and its ORANGE mark.<br>6. At "between these two fans" [այս երկու հովհարի միջև] the area lights up between the fans; the inequality, 'P: the covered area'.<br>7. At "a half is thirty-two" [Իսկ կեսը] tick a pulses, it lies above the ORANGE mark; the comparison.<br>8. At "the first option is wrong" [առաջին տարբերակը սխալ է] an INK cross on a. | `(0 + 1/16 + 4/16 + 9/16) · 1/4 = 14/64`; `(1/16 + 4/16 + 9/16 + 16/16) · 1/4 = 30/64`; `s = 14/64`, `S = 30/64`; `14/64 < P/π < 30/64`; `1/2 = 32/64`, `32/64 > 30/64` |
| `red_ask` | Let us halve the parts, that makes eight sectors. The difference of the outer and the inner fan is the red pieces. In your mind, turn them all back about the centre, to the first sector. What part of the disc are the pieces together? Pause and think. | 1. At "Let us halve the parts" [Մասերը կիսենք] four more MUTED rays, both fans with eight sectors; **the sums and the two marks on the scale leave,** they would give the answer.<br>2. At "The difference of the outer" [Դրսի և ներսի հովհարների] the eight pieces between the BLUE and the ORANGE arcs turn RED.<br>3. At "turn them all back" [հետ պտտեք] a MUTED arrow bends from the last part back to the first one; the first part pulses. **The pieces do not move.**<br>4. At "What part of the disc" [Շրջանի ո՞ր մասն են] the question, 'What part of the disc are the red pieces together?'.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `n = 8` |
| `fold` | One eighth. Each piece starts at the distance where the one before it ended. Let us close the fan. The first piece is already in place. The second stands on it, the third on the second, and so on up to the last. We have got one full sector. It would be one sixteenth if there were not more pieces. With n equal parts the difference is one over n. | **High point 1.**<br>1. At "One eighth" [Մեկ ութերորդը] the number on the panel; the BLUE and ORANGE sectors pale to outlines.<br>2. At "where the one before it ended" [որտեղ վերջացավ նախորդը] short dashed arcs run from the outer end of each piece to the inner end of the next one.<br>3. At "Let us close the fan" [Փակենք հովհարը] an empty outline of the first part, from the centre to the circle.<br>4. At "The first piece" [Առաջինն արդեն] the first piece pulses, it does not move.<br>5. At "The second stands on it" [Երկրորդը կանգնում է] the second piece turns back about the centre, 1,2 s, and lands; a MUTED ghost stays behind. At "the third on the second" [երրորդը՝ երկրորդի վրա] the third, 1,2 s.<br>6. At "and so on" [և այդպես մինչև վերջինը] the other five, 0,6 s each.<br>7. At "one full sector" [մեկ լրիվ սեկտոր] the seams light up and vanish: no gap from the centre to the circle; the subtraction on the panel.<br>8. At "It would be one sixteenth" [Մեկ տասնվեցերորդ կլիներ] on the panel, without motion: a piece has 1/64 on average; four of them would give 1/16 (INK cross), but there are eight (check).<br>9. At "With n equal parts" [Էն հավասար մասի դեպքում] sixteen parts, all pieces turn back at once, 1,6 s: a sector half as wide; the frame. **hold 1,5 s** | `1/8`; `204/512 - 140/512 = 64/512`, `64/512 = 1/8`; `4 · 1/64 = 1/16`, `8 · 1/64 = 1/8`; `S - s = 1/n`; `n = 16`, `1/16` |
| `quarter_out` | The inner fan alone is already about twenty-seven hundredths of the disc, and that is more than a quarter. The third option is wrong too. One third is left. But this is not a proof yet: between the two fans there are other numbers as well. | 1. At "The inner fan alone" [Ներսի հովհարն արդեն] back to eight parts, the pieces are in their old places; the marks s and S come onto the scale.<br>2. At "more than a quarter" [քառորդից մեծ է] tick c pulses, it lies below the BLUE mark; the comparison.<br>3. At "The third option" [Երրորդ տարբերակն էլ] an INK cross on c.<br>4. At "One third is left" [Մնաց մեկ երրորդը] tick b pulses, it lies between the marks.<br>5. At "other numbers" [ուրիշ թվեր] three small MUTED ticks beside b, between the marks. | `s = 140/512 ≈ 0,27`, `S = 204/512 ≈ 0,40`; `1/4 = 128/512`, `128/512 < 140/512`; `0,3`, `0,35`, `0,38` |
| `match` | The proof will come from the graph of x squared. x is the part of the turn already made, and the distance of the point is x too. To your sector corresponds this column: its width is one quarter, its height nine sixteenths, and its area is the same nine sixty-fourths. Now let us take eight parts and turn the ray. Each sector has its column. The shapes are different, the numbers equal. | **High point 2.** The disc at the left, the plot at the right, the scale between them.<br>1. At "the graph of x squared" [իքս քառակուսու գրաֆիկը] the graph on [0, 1] in the panel.<br>2. At "x is the part of the turn" [Իքսը պտույտի անցած մասն է] the ray runs to three quarters of the turn, in the plot an INK line runs from 0 to 3/4 at the same time; at "the distance of the point" [կետի հեռավորությունն] the point on the ray, r = x.<br>3. At "To your sector" [Ձեր սեկտորին] the BLUE sector of `share_ask` and, in the same moment, a BLUE column over the last quarter of the axis. **Nothing flies from one to the other.**<br>4. At "its width is one quarter" [լայնությունը մեկ քառորդ է] a brace, at "its height" [բարձրությունը] another one.<br>5. At "the same nine sixty-fourths" [նույն ինը վաթսունչորսերորդն է] the number in the sector and in the column.<br>6. At "eight parts" [ութ մաս] both pictures are empty again, the turn and the axis in eight parts.<br>7. At "turn the ray" [պտտենք ճառագայթը] one slow turn, 7,2 s; the line in the plot goes with it. In each part a BLUE sector and a BLUE column light up together, with the ORANGE outlines of the outer ones; one running number for both.<br>8. At "the numbers equal" [թվերը՝ հավասար] an equality sign between the two numbers of the last pair. **hold 2,5 s** | `y = x²`; `x = θ/(2π)`, `r = x`; `1/4 · 9/16 = 9/64`; `n = 8`; `1/8 · (i/8)² = i²/512`; `1/8 · 49/64 = 49/512` |
| `third` | So the two fans give the lower and upper sums of x squared. When there are more parts, both tend to the area under the parabola, one third. Exactly one third of the disc is covered. The mean distance of the point is indeed half of the radius, but for the area we need the mean of the squares. And one quarter is the square of the mean. | 1. At "the lower and upper sums" [ստորին և վերին գումարները] the names 's: lower sum' and 'S: upper sum' under the plot.<br>2. At "When there are more parts" [Մասերը շատացնելիս] 16, 32 and 64 parts in both pictures at once, 5 s; the two marks close in on tick b. **They do not meet.**<br>3. At "one third" [մեկ երրորդի] the integral under the plot, the chain of the three.<br>4. At "Exactly one third" [շրջանի ճիշտ մեկ երրորդը] an INK check on b; the part, then the area.<br>5. At "The mean distance" [Կետի միջին հեռավորությունն] beside a 'mean of r'; at "the mean of the squares" [քառակուսիների միջինը] beside b 'mean of r²'; at "the square of the mean" [միջինի քառակուսին] beside c the square. | `n = 16`, `n = 32`, `n = 64`; `s_n < P/π < S_n`; `∫_0^1 x² dx = 1/3`; `P/π = 1/3`, `P = π/3`; `1/2`; `1/3`; `(1/2)² = 1/4` |
| `slip_ask` | My friend proposes a rule for any curve: integrate the distance over the angle. They test it on the disc of radius two. The full turn is two pi, that gives four pi, and the area of the disc is four pi too. Is the rule right? Choose another radius and test it. Pause and compute. | 1. At "My friend proposes" [Ընկերս կանոն է առաջարկում] the spiral and the plot leave; a speech frame.<br>2. At "integrate the distance" [ինտեգրել հեռավորությունն] the friend's rule in the frame, below it 'the sum of the lengths of the rays'; many thin rays stand in a small disc.<br>3. At "of radius two" [երկու շառավղով շրջանի վրա] the disc of radius 2 with one ray, a table with three columns: r, 'the rule', 'the area'.<br>4. At "The full turn is two pi" [Ամբողջ պտույտը երկու պի է] the first cell of the row r = 2, at "the area of the disc" [շրջանի մակերեսն] the second one; an INK check: here they agree.<br>5. At "Is the rule right" [Ճի՞շտ է կանոնը] the heading.<br>6. At "Choose another radius" [Ընտրեք ուրիշ շառավիղ] an empty row, 'your radius'.<br>7. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `P = ∫_0^{2π} r dθ`; `r = 2`; `2 · 2π = 4π`; `π · 2² = 4π`; `r = ?` |
| `slip_answer` | It is wrong. For radius one we get two pi, but the area is pi. For three: six pi, but the area is nine pi. Your radius will not save the rule either. What we get here is the length of the circle, and it equals the area only for radius two. One right example does not prove a rule. | 1. At "It is wrong" [Սխալ է] an INK cross on the rule.<br>2. At "For radius one" [Մեկ շառավղի դեպքում] the row r = 1, at "For three" [Երեքի դեպքում] the row r = 3.<br>3. At "Your radius" [Ձեր շառավիղն էլ] the empty row becomes the general one: 2πr and πr².<br>4. At "the length of the circle" [շրջանագծի երկարությունը] the circle of the disc lights up, not the inside.<br>5. At "only for radius two" [միայն երկու շառավղի դեպքում] the equation for r with its one solution; the row r = 2 pulses.<br>6. At "One right example" [Մեկ ճիշտ օրինակը] this sentence as a line at the bottom. | `r = 1: 2π, π`; `r = 3: 6π, 9π`; `r: 2πr, πr²`; `2πr = πr², r > 0: r = 2` |
| `why_square` | If a column is twice as high, its area is twice as large too. But a ray twice as long covers four times the area in the same angle: the far points travel longer arcs. A sector is the same part of the disc as the angle is of two pi. Pi cancels, and half of the square of the radius remains, times the angle, which we measure in radians. | 1. At "a column is twice as high" [սյունը երկու անգամ բարձր է] a column, a second equal one is put on it.<br>2. At "a ray twice as long" [երկու անգամ երկար ճառագայթը] beside it a small sector; the ray becomes twice as long and turns through the same angle, 1,6 s.<br>3. At "four times the area" [չորս անգամ մեծ մակերես] two rays cut the new outer piece into three pieces, each with the area of the small sector.<br>4. At "longer arcs" [ավելի երկար աղեղ] the two arcs light up with their lengths.<br>5. At "the same part of the disc" [Սեկտորը շրջանի նույն մասն է] the sector in its disc and the product on the panel.<br>6. At "Pi cancels" [Պին կրճատվում է] the two π go; at "half of the square" [շառավղի քառակուսու կեսը] the result, framed.<br>7. At "in radians" [ռադիաններով] 'angles in radians' under it. | `× 2`; `× 4`, `1 + 3 = 4`; `rΔθ`, `2rΔθ`; `πr² · Δθ/(2π) = ½r²Δθ` |
| `formula` | Now the general curve. It is given in polar coordinates, by the angle and the distance. The distance is a continuous function of the angle and is not negative. In each part its smallest and largest values give the inner and the outer sector. The sums of the sectors are the lower and upper sums of half the square of the distance, so the area is its integral. Only let us not take more than a full turn, so that we do not cover the same place twice. | 1. At "the general curve" [ընդհանուր կորը] a curve between the rays α and β, the figure is pale.<br>2. At "by the angle and the distance" [անկյունով և հեռավորությամբ] a point on it with θ and r, the words 'polar coordinates'.<br>3. At "a continuous function" [անընդհատ ֆունկցիա] the conditions as one line at the bottom; it stays.<br>4. At "its smallest and largest values" [դրա ամենափոքր և ամենամեծ արժեքները] five parts; the middle one lights up: its largest distance is **inside** the part, not at its end. The BLUE and the ORANGE sector with m_i and M_i, then those of the other parts.<br>5. At "The sums of the sectors" [Սեկտորների գումարները] the inequality; under the figure the same angle as an ordinary axis from α to β, the graph of ½r² with the BLUE and ORANGE columns.<br>6. At "the area is its integral" [մակերեսը դրա ինտեգրալն է] the formula, framed.<br>7. At "more than a full turn" [լրիվ պտույտից ավելի] the last condition joins the line; a small ray turns past 2π and its place gets a second layer. | `r = r(θ)`, `r(θ) ≥ 0`, `α ≤ θ ≤ β`; `m_i = min r on [θ_i, θ_{i+1}]`, `M_i = max r on [θ_i, θ_{i+1}]`, `Δθ_i = θ_{i+1} - θ_i`; `½ Σ m_i² Δθ_i ≤ P ≤ ½ Σ M_i² Δθ_i`; `P = ½ ∫_α^β r(θ)² dθ`; `β - α ≤ 2π` |
| `task_ask` | Now it is your turn. The square of the distance equals the cosine of twice the angle. We have to find the area of the figure bounded by this curve. Let us begin with the angles. During one turn, at which angles does the curve have points? Pause and think. | 1. At "your turn" [ձեր հերթն է] the task card.<br>2. At "The square of the distance" [Հեռավորության քառակուսին] the equation with its condition.<br>3. At "the area of the figure" [պատկերի մակերեսը] `P = ?`; at the left the empty unit disc with the ray, no point on it.<br>4. At "with the angles" [Սկսենք անկյուններից] eight ticks with their angles round the circle.<br>5. At "at which angles" [ո՞ր անկյունների տակ] the question 'At which angles does the curve have points?'.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. **No curve, no graph of the cosine.** | `r² = cos 2θ`, `r ≥ 0`; `P = ?`; `0`, `π/4`, `π/2`, `3π/4`, `π`, `5π/4`, `3π/2`, `7π/4` |
| `draw` | From minus pi over four to pi over four, and the same on the opposite side. There the cosine of twice the angle is not negative. At the other angles it is negative, and a square is never negative. If you went as far as pi over two, you looked at the cosine of the angle, not of twice the angle. This curve is the lemniscate, the infinity sign. | 1. At "From minus pi over four" [Մինուս պի քառորդից] a pale sheet over this part of the turn, at "the opposite side" [հակառակ կողմում] over the opposite one; both intervals on the panel.<br>2. At "There the cosine" [Այնտեղ կրկնակի անկյան] the ray starts at -π/4 and turns to π/4, 3 s; the point draws the right petal; the first condition.<br>3. At "At the other angles" [Մյուս անկյունների տակ] the ray goes on, MUTED, dashed and without a point, 1,2 s, the second condition; then the left petal, 3 s; then the last empty part, 1,2 s.<br>4. At "If you went as far" [Եթե հասել եք] the wrong condition with an INK cross.<br>5. At "the lemniscate" [լեմնիսկատն է] both petals pulse, the name; at "the infinity sign" [անվերջության նշանը] a small ∞ beside it. | `-π/4 ≤ θ ≤ π/4`, `3π/4 ≤ θ ≤ 5π/4`; `cos 2θ ≥ 0`; `cos 2θ < 0`; `cos θ ≥ 0` |
| `area_ask` | Now find the area of the whole figure. An antiderivative of the cosine of twice the angle is half of the sine of twice the angle. Pause and compute. | 1. At "the area of the whole figure" [ամբողջ պատկերի մակերեսը] both petals are filled, the question; the two intervals stay.<br>2. At "An antiderivative" [նախնականը] the formula of `formula` and the hint.<br>3. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `P = ?`; `P = ½ ∫ r² dθ`; `(½ sin 2θ)' = cos 2θ` |
| `area_answer` | One. The area of one petal is one half, of both one, exactly as much as the unit square, and there is no pi. If you got two, you forgot the half of the formula. And integrating over the whole turn you would get zero: where the curve has no points, the cosine is negative, and those parts are subtracted. First the angles, then the integral. | 1. At "One" [Մեկ։] the result.<br>2. At "The area of one petal" [Մի թերթիկի մակերեսը] the line for the right petal; at "of both one" [երկուսինը՝ մեկ] the sum.<br>3. At "the unit square" [միավոր քառակուսու] a square of side 1 beside the disc, in the same scale.<br>4. At "If you got two" [Եթե ստացաք երկու] the wrong line with an INK cross.<br>5. At "over the whole turn" [ամբողջ պտույտով] in the panel the graph of cos 2θ over one turn: two humps above the axis with a plus, two below it, MUTED, with a minus; the zero.<br>6. At "First the angles" [Նախ անկյունները] this sentence as a line at the bottom. **hold 1 s** | `P = 1`; `½ ∫_{-π/4}^{π/4} cos 2θ dθ = ¼(1 - (-1)) = 1/2`; `1/2 + 1/2 = 1`; `1 + 1 = 2`; `½ ∫_0^{2π} cos 2θ dθ = 0` |
| `takeaway` | Let us sum up. The turning ray covers sectors, so the area is the integral of half the square of the distance. A ray twice as long covers four times the area, that is why the square is there. We take only the angles at which the curve has points, and count no place twice. | The takeaway card (below), each line with a small picture at its left; the conditions stand on it from the first frame.<br>1. At "covers sectors" [սեկտորներ է ծածկում] line 1, framed.<br>2. At "A ray twice as long" [Երկու անգամ երկար] line 2.<br>3. At "only the angles" [միայն այն անկյունները] line 3. | `P = ½ ∫_α^β r(θ)² dθ`; `r(θ) ≥ 0`, `β - α ≤ 2π`; `× 2`, `× 4` |
| `closing` | A question to think about at home, write the answer in the comments. In the unit disc let us draw two flowers. For the first one the distance is the absolute value of the cosine of twice the angle, for the second one, of three times the angle. The first has four petals, the second six. Which one covers the larger part of the disc? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame.**<br>2. At "two flowers" [երկու ծաղիկ] at the right two empty unit discs, one above the other.<br>3. At "For the first one" [Առաջինի դեպքում] a ray draws the first flower, 3 s; at "for the second one" [երկրորդի դեպքում] the second one, 2,2 s; each with its equation.<br>4. At "four petals" [չորս թերթիկ] the petals of the first one pulse in turn, at "the second six" [երկրորդը՝ վեց] those of the second.<br>5. At "Which one covers" [Ո՞րն է շրջանից] the question in words, 'write the answer in the comments', the credit line. Nothing that answers: no sectors, no scale, no number. **hold 2 s** | `r = abs(cos 2θ)`, `r = abs(cos 3θ)` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

<!-- stops:ma_polar -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `guess_ask` | 34 | 5 | guesses what part of the disc the spiral covers | a half: the point is half way out on average, true, but area does not follow the distance. A quarter: "half the distance, so a quarter of the area", the square of the mean instead of the mean of the squares | `fan` throws out the half, `quarter_out` the quarter, `third` proves the third and explains both mistakes |
| 2 | `share_ask` | 25 | 7 | computes what part of the disc a sector of radius 3/4 over a quarter of the turn is | 3/16: 3/4 of the radius times 1/4 of the turn, the square forgotten; this is the friend's rule of stop 4 in small. 9/16: the quarter of the turn forgotten | `share_answer`, then it is the last term of the sum 14/64 (`fan`) and the first column of `match` |
| 3 | `red_ask` | 65 | 7 | turns eight ring pieces together in the head and says what part of the disc they make | 1/4: the difference of the two sums for four parts, 30/64 - 14/64, kept because the pieces are smaller but more. 1/16: both the angle and the width of a piece have halved, so it seems to be a quarter of what it was; the count has doubled | `fold` carries it out; 1/8, then 1/n, closes the fans in `third` |
| 4 | `slip_ask` | 129 | 7 | tests a rule with a radius of their own choice and judges it | "right, it was tested": one example. Radius 1 with the area written as 2π: agrees too, because the length of the circle was taken for the area, the same mistake as in the rule | `slip_answer` puts the student's radius into 2πr and πr²; `why_square` says where the square was lost |
| 5 | `task_ask` | 109 | 8 | finds all angles of one turn where cos 2θ is not negative | the whole turn, as for the spiral: then the square of a distance would be negative somewhere. From -π/2 to π/2: the sign of cos θ. Only from -π/4 to π/4: the second interval is forgotten, half of the figure is missing | `draw`, then the limits of the integral in `area_ask` |
| 6 | `area_ask` | 36 | 8 | integrates over the right angles | 1/2: one petal only. 2: the ½ of the formula forgotten. 0: integrated over the whole turn, where the empty parts are subtracted | the final task |

Stops 5 and 6 are the final task in two steps, one decision and one short calculation, so they follow each other closely on purpose.
**The answer to stop 1 is not given at once,** the only exception in this video: the voice says that all three options will be tested, the
first one falls a little more than a minute after the pause. An answer right away would leave nothing to test.

## Takeaway card

1. P = ½∫r(θ)² dθ from α to β (framed; picture: a small fan); under it, from the first frame of the card, the conditions: r continuous on [α, β], r(θ) ≥ 0,
   β - α ≤ 2π, angles in radians;
2. the ray twice as long, the area four times as large, 'for the same angle' (picture: the sector with its 1 + 3 pieces);
3. only the angles at which the curve has points, no place twice (picture: the lemniscate with its two empty parts).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask` to `area_answer`)

The lemniscate r² = cos 2θ. The student has to decide on the angles before there is anything to integrate, and the spiral's answer, the whole
turn, is wrong here: it gives 0. One petal ½∫cos 2θ dθ from -π/4 to π/4 is 1/2, both are 1, the unit square. A figure inside the unit disc
without a π.

## Closing question (not answered in the video)

The flowers r = abs(cos 2θ) and r = abs(cos 3θ). The answer is in `BRIEF.md` for us; it is never shown or said. The number of petals
misleads on purpose. Both have the absolute value, so that r ≥ 0; without it the second flower would have only three petals. For the build:
the same pale fill in both, no comparison sign, no equal labels.

## Rigour, for the build

- **What is covered:** all points at distance at most r(θ) from the centre on the ray with the angle θ, 0 ≤ θ ≤ 2π, with r = θ/(2π). Because r grows
  during the turn, no place is covered twice.
- **s and S are parts of the disc,** the areas are πs and πS. The first inner sector has radius 0; do not draw a hairline there that looks like a sector.
- **Smallest and largest distance.** For the spiral they are at the beginning and the end of a part, because r grows; the line at the
  bottom of `fan` says so. In `formula` the example curve has its largest distance inside the middle part. Its function:
  r(θ) = 0,75 + 0,15 cos 4θ from π/6 to 5π/6, five equal parts, the largest value 0,9 at π/2.
- **Why the pieces fit.** Piece i lies between the distances i/8 and (i+1)/8, the next one begins at (i+1)/8. On the way back to the first part it
  crosses no other piece and no inner or outer sector: those before it end at i/8 or nearer. So they turn back, against the ray, not
  forward.
- **"Not a proof yet"** (`quarter_out`): between 140/512 and 204/512 lie infinitely many numbers.
- **The match.** A sector over 1/n of the turn with radius x is x²/n of the disc; the column over a part of length 1/n with height x² has the area x²/n. Equal
  numbers, different shapes: **no sector is ever bent or morphed into a column,** and nothing flies across.
- **Exactly one third:** for every n the part P/π lies between s_n and S_n, both go to the integral of x² from 0 to 1, that is 1/3. The marks never meet.
- **The friend's rule** gives 2πr for a circle, its length, which is said "here" («այստեղ»). For other curves ∫r dθ is not the length either.
  The two agree for r > 0 only at r = 2 (and at 0).
- **`why_square`:** the outer piece between r and 2r has three times the area of the small sector; cut by two rays into three equal angles, each piece
  is as large as the small sector: ½(4 - 1)r² · Δθ/3 = ½r²Δθ.
- **The general formula:** r is continuous on [α, β] and not negative, so r² has its smallest and largest value on a part where r has them; the two sums
  are the Darboux sums of ½r², and both tend to its integral. β - α ≤ 2π, otherwise a place is counted twice.
- **The lemniscate:** r is defined only where cos 2θ ≥ 0. In the empty parts the ray has no point; do not leave the point at the centre there.
  At ±π/4 the distance is 0, the petals touch the diagonals at the centre.
- **Radians** are said once (`why_square`) and stand on the card.

## Notes for the build

- Before `fan` no picture may show a division into sectors with both colours; before the end of the pause of `red_ask` no full RED sector and no
  sums for n = 8; before `draw` nothing that looks like ∞ or a petal, and no wedge lit between ±π/4.
- The first turn of `hook` leaves nothing, the second one leaves the spiral; `fan` leaves the sectors. One helper: the ray with a rule for what it leaves.
- In `match` the ray, the line in the plot, the lit sector, the lit column and the running number come from the same x.
- 32 and 64 parts are two outlines, no inner borders.
- The disc of radius 2 in `slip_ask` is a drawing of its own, not the unit disc; its radius carries its number.
- In `area_answer` the unit square has the side of the disc's radius.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերեսը հովհարով, ոչ թե սյուներով |
| `hook` | գալարագիծ |
| `guess_ask` | Շրջանի ո՞ր մասն է ծածկված / ա) կեսը / բ) մեկ երրորդը / գ) մեկ քառորդը / շրջանի մասը / Դադար տվեք և մտածեք |
| `share_ask` | Շրջանի ո՞ր մասն է կապույտ սեկտորը / Դադար տվեք և հաշվեք |
| `fan` | Հեռավորությունն աճում է. ամենափոքրը մասի սկզբում է, ամենամեծը՝ վերջում / s՝ ներսի հովհարը / S՝ դրսի հովհարը / P՝ ծածկված մակերեսը |
| `red_ask` | Շրջանի ո՞ր մասն են կարմիր կտորները միասին / առաջին սեկտորը |
| `match`, `third` | s՝ ստորին գումար / S՝ վերին գումար / r-ի միջինը / r²-ու միջինը / միջինի քառակուսին |
| `slip_ask` | Ճի՞շտ է կանոնը / ճառագայթների երկարությունների գումարը / կանոնը / մակերեսը / Ձեր շառավիղը |
| `slip_answer` | շրջանագծի երկարությունը / Մեկ ճիշտ օրինակը կանոն չի ապացուցում |
| `why_square` | մակերեսը / անկյունը՝ ռադիաններով |
| `formula` | բևեռային կոորդինատներ / r-ն անընդհատ է [α, β] հատվածում |
| `task_ask`, `area_ask` | Ձեր հերթն է / Ո՞ր անկյունների տակ կորն ունի կետեր / Որքա՞ն է ամբողջ պատկերի մակերեսը |
| `draw`, `area_answer` | լեմնիսկատ / կորը կետ չունի / միավոր քառակուսի / Նախ անկյունները, հետո՝ ինտեգրալը |
| takeaway card | r-ն անընդհատ է [α, β] հատվածում / անկյունը՝ ռադիաններով / Նույն անկյան տակ՝ ճառագայթը × 2, մակերեսը × 4 / Միայն այն անկյունները, որոնց տակ կորը կետեր ունի / Ոչ մի տեղ երկու անգամ չենք հաշվում |
| closing card | Մի հարց տանը մտածելու համար / Ո՞ր ծաղիկն է շրջանից ավելի մեծ մաս ծածկում / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

20 beats, 5483 characters, 8:39 with 49 s of pauses and holds and 7.0 s after the beats. That is 42 s in the six
stops, 7 s of holds (`fold` 1,5, `match` 2,5, `area_answer` 1, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710
characters a minute. At 680 characters a minute it is still under 9:00. The voiced cut settles it.

If the voiced cut runs over, the first things to go: "If you got two, you forgot the half of the formula" in `area_answer` (the panel says
it), then the sentence about the column in `why_square`.

## Changed against the brief

1. **The friend's rule comes before the right formula,** not after it. In the brief's order the frame with ½∫r² dθ is already on the screen when the
   student is asked whether ∫r dθ is right, so the stop is answered before it starts. Now the rule is judged by a test only, and the right formula
   answers it. The student chooses the radius for the test; the answer works for every choice.
2. **The three guesses are tested on the scale, one after another.** Four sectors exclude the half, eight the quarter. The brief lets them rest until the end.
   The three numbers are the mean of r², the mean of r and its square, so `third` can say why the wrong ones are tempting.
3. **Stop 2 asks for a sector of the fan** (radius 3/4, a quarter of the turn, 9/64 of the disc) instead of r = 3 and π/3. That number was never used again; this one
   is a term of 14/64 and the first pair of the match, and its wrong answer 3/16 is exactly the lost square. ½r²Δθ is derived after the slip, where
   the reason for the square is given; radians are needed only from there on.
4. **A new stop before the high point** (`red_ask`): what are the red pieces together? Without it there would be about 3 minutes between two stops, and
   the closing of the fan would answer a question that nobody has asked. It is the slide of `ma_darboux`, done by turning.
5. **The axis under the fan shows x², not ½r².** With x as the part of the turn, the columns are literally those of `ma_darboux`, with the same 14/64 and
   30/64, and no factor has to be explained. The columns of ½r² over the angle come in `formula`, where they belong.
6. **Everything is said in parts of the disc** until the third is proved; π comes in with P = π/3. The brief's 0,687 and 1,473 are not shown.
7. **The final task has two stops:** first the angles, then the area. Both in one pause would be too much for 8 seconds.
