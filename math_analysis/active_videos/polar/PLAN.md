# A fan instead of columns: area in polar coordinates (script, version 2)

The script of the video `ma_polar`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_polar.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding. What
differs from the brief is listed at the end. Coordinates and sizes are decided in the build. Not seen by the owner yet.

`python -I math_analysis/active_videos/polar/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors in both languages, searches plan and narration for listed strings that would give
an answer away before its stop, and checks the stops, the big moves and the length.

**Working title:** «Մակերեսը հովհարով, ոչ թե սյուներով» (An area by a fan, not by columns).

**After the video the student can:**

1. say why the area swept by a turning segment is ½∫r² dθ and not ∫r dθ;
2. catch such an area between an inner and an outer fan of sectors, and say how far apart the two are;
3. test a proposed formula with a second example, instead of trusting the first one that fits;
4. choose the right angles: only those for which the distance exists, and at most one turn.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 6.1.5 (PDF pages 175-177): the sector with m_i and M_i, the two brackets (1.6) and (1.7),
formula (1.8), Archimedes' spiral, the lemniscate. The book writes the two sums down, with one still figure of a sector. The guesses, the fan that
closes, the match with the parabola and the friend's rule are ours. The video works without the book. Sister video: `ma_darboux`
(sums from below and above), same words, same colours, the same 14/64 and 30/64.

## The thread

Three guesses for the spiral: a half, a third, a quarter of the disc. They are not decoration, each one is a real way of thinking: a half is
the mean distance, a quarter is the square of the mean distance, a third is the mean of the squares. The fans throw them out one by
one: four sectors exclude the half (30/64 < 32/64), eight sectors exclude the quarter (140/512 > 128/512). What is left is not proved by
being left; the parabola proves it. Then the same question, why the square, is asked about a general curve.

## Colours

As in `ma_darboux`: the inner fan, its columns and its sum s BLUE, the outer fan, its columns and its sum S ORANGE, their difference RED and
nothing else. INK: the ray, the segment, the point that glows at its end, the curves, formulas, cards; the area of a figure is a pale INK fill.
MUTED: the circle of the disc, axes, the rays that divide the turn, ghosts, a ray that has no point. A wrong option gets an INK cross, a right one
an INK check, never RED.

**Ray and segment.** The *ray* only turns. What covers area and has a length is the *segment* from the centre to the point («հատված»).

## Fixed places on the screen

- **Left: the unit disc,** centre and circle, the angle 0 to the right, turning against the clock.
- **The scale,** a vertical number line from 0 to 1 right of the disc, as high as the disc, 'part of the disc': three ticks for the guesses
  (a = 1/2, b = 1/3, c = 1/4), a BLUE mark at s, an ORANGE mark at S. It is the scale of `ma_darboux`; s and S are parts of the disc there, the areas are
  πs and πS. In `formula` s and S are the areas themselves, and the scale is not on the screen.
- **Panel,** right: question cards and sums; in `match` and `third` the graph of x² on [0, 1].
- **Pause sign with its ring:** left edge of the panel at y = -2.1, same look as in the other videos of the series (`task_ask` of
  `skew_lines_narrated.py`).
- **One line at the bottom** for a condition, usually empty.

Everything is flat (2D).

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian is listed below). **hold n s** is silence after the last word.
At a stop the pause sign comes with its words, **the ring starts after the last syllable and runs for the full pause.**

<!-- beats:ma_polar -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Imagine a radar screen. The ray turns evenly about the centre, and a point moves away along it from the centre, evenly too. In one full turn it reaches the circle. The path of the point is a spiral. What part of the disc does the segment joining the point to the centre cover? | 1. At "a radar screen" [ռադարի էկրան] the MUTED circle, its centre and the INK ray, pointing to the right; the title.<br>2. At "The ray turns evenly" [Ճառագայթը հավասարաչափ] one full turn, 9 s: the point runs outward along the ray, the segment from the centre to it is bright, the spiral is drawn and the pale INK area grows behind the segment. **One turn only.**<br>3. At "The path of the point" [Կետի հետագիծը] the spiral pulses, the word 'spiral'.<br>4. At "What part of the disc" [Շրջանի ո՞ր մասն է] a question mark in the area. | none |
| `guess_ask` | First option: a half. Second: one third. Third: one quarter. Remember your answer, we will test all three. Pause and think. | 1. At "First option" [Առաջին տարբերակ] the card 'What part of the disc is covered?' with a.<br>2. At "Second: one third" [Երկրորդ՝ մեկ երրորդը] b; at "Third: one quarter" [Երրորդ՝ մեկ քառորդը] c.<br>3. At "we will test all three" [երեքն էլ կստուգենք] the scale from 0 to 1 comes in, 'part of the disc', with the three ticks a, b, c.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 5 s. | `1/2`; `1/3`; `1/4` |
| `share_ask` | Instead of columns let us take sectors. Let us take the radius of the disc as one and divide the turn into four equal parts. In the last part the distance of the point from the centre is at least three quarters, so this sector is covered completely. What part of the disc is it? Pause and compute. | 1. At "let us take sectors" [վերցնենք սեկտորներ] the card leaves, disc and scale stay.<br>2. At "the radius of the disc as one" [Շրջանի շառավիղը] a radius with its length.<br>3. At "four equal parts" [չորս հավասար մասի] four MUTED rays divide the turn.<br>4. At "In the last part" [Վերջին մասում] the ray runs through the last part, 2,5 s; where the part begins the distance is marked, 3/4, and from there the segment only gets longer.<br>5. At "this sector" [այս սեկտորն ամբողջությամբ] the BLUE sector of radius 3/4 in this part.<br>6. At "What part of the disc" [Շրջանի ո՞ր մասն է այն] the question on the panel, 'What part of the disc is the blue sector?'.<br>7. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The scale has no mark yet. | `r = 1`; `n = 4`; `r = 3/4` |
| `share_answer` | Nine sixty-fourths. Area is proportional to the square of the radius. The full disc of radius three quarters is nine sixteenths of the big disc, and the sector is a quarter of it. If you got three sixteenths, you forgot the square. | 1. At "Nine sixty-fourths" [Ինը վաթսունչորսերորդը] the number in the sector.<br>2. At "the square of the radius" [շառավղի քառակուսուն] the first line on the panel.<br>3. At "The full disc" [լրիվ շրջանը] the sector opens to a whole BLUE disc of radius 3/4, 1,2 s; the number in it changes to 9/16.<br>4. At "a quarter of it" [դրա քառորդը] it closes to the quarter again, 9/64 is back; the second line.<br>5. At "three sixteenths" [երեք տասնվեցերորդ] the wrong line with an INK cross. | `9/64`; `(3/4)² = 9/16`; `9/16 · 1/4 = 9/64`; `3/4 · 1/4 = 3/16` |
| `fan` | Let us do the same for the whole turn. In each part we take the smallest distance. The fan of the inner sectors is fourteen sixty-fourths of the disc. With the largest distances we get the outer fan, thirty sixty-fourths. The covered part is between these two numbers. But a half is thirty-two sixty-fourths, so the first option is wrong. | **High point 1 begins.** The covered area stays filled from the centre to the spiral the whole time.<br>1. At "the whole turn" [ամբողջ պտույտի համար] the ray goes back to the angle 0.<br>2. At "In each part" [Ամեն մասում] the ray turns once, 5 s, and leaves a fan: in each part a BLUE sector whose radius is the distance at the beginning of the part. The first one has radius 0. Below: 'The distance grows: the smallest is at the beginning of a part, the largest at its end'.<br>3. At "fourteen sixty-fourths" [տասնչորս վաթսունչորսերորդն] the sum, the student's 9/16 pulses in it; s and its BLUE mark on the scale.<br>4. At "With the largest distances" [Ամենամեծ հեռավորություններով] the ray turns again, 3,8 s, and leaves the outlines of the ORANGE sectors.<br>5. At "thirty sixty-fourths" [երեսուն վաթսունչորսերորդ] the second sum; S and its ORANGE mark.<br>6. At "between these two numbers" [այս երկու թվի միջև] on the scale the stretch between s and S lights up with P/π in it, 'P: the covered area'; the inequality. **Nothing is filled between the fans.**<br>7. At "a half is thirty-two" [Իսկ կեսը] tick a pulses, it lies above the ORANGE mark; the comparison.<br>8. At "the first option is wrong" [առաջին տարբերակը սխալ է] an INK cross on a. | `(0 + 1/16 + 4/16 + 9/16) · 1/4 = 14/64`; `(1/16 + 4/16 + 9/16 + 16/16) · 1/4 = 30/64`; `s = 14/64 ≈ 0,22`, `S = 30/64 ≈ 0,47`; `14/64 < P/π < 30/64`; `1/2 = 32/64`, `32/64 > 30/64` |
| `red_ask` | Let us halve the parts, that makes eight sectors. The difference of the outer and the inner fan is the red pieces. Each piece starts at the distance where the one before it ends. In your mind, turn them all back to the first sector. What part of the disc are the pieces together? Pause and think. | 1. At "Let us halve the parts" [Մասերը կիսենք] both fans with eight sectors; **the sums and the two marks on the scale leave,** they would give the answer.<br>2. At "The difference of the outer" [Դրսի և ներսի հովհարների] the eight pieces between the BLUE and the ORANGE arcs turn RED, the covered area fades.<br>3. At "Each piece starts" [Ամեն կտոր սկսվում է] seven INK arcs, one after another: each runs along the outer edge of a piece and the inner edge of the next one; beside one of them its distance, 5/8.<br>4. At "turn them all back" [հետ պտտեք] a MUTED arrow bends from the last part back to the first one, the two rays of the first part light up. **The pieces do not move.**<br>5. At "What part of the disc" [Շրջանի ո՞ր մասն են] the question, 'What part of the disc are the red pieces together?'.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The arcs stay. | `n = 8`; `5/8` |
| `fold` | One eighth. Let us close the fan. The first piece is already in place. The second stands on it, the third on the second, the others together. We have got one full sector, one of eight. With n equal parts the difference is one over n. | **High point 1.**<br>1. At "One eighth" [Մեկ ութերորդը] the number on the panel; the BLUE and ORANGE sectors pale to outlines, the arcs go.<br>2. At "Let us close the fan" [Փակենք հովհարը] an empty outline of the first part, from the centre to the circle.<br>3. At "The first piece" [Առաջին կտորն] the first piece pulses, it does not move.<br>4. At "The second stands on it" [Երկրորդը կանգնում է] the second piece turns back about the centre, 1,2 s, and lands; a MUTED ghost stays behind. At "the third on the second" [երրորդը՝ երկրորդի վրա] the third, 1,2 s.<br>5. At "the others together" [մյուսները՝ միասին] the other five at once, 1,4 s.<br>6. At "one full sector" [մեկ լրիվ սեկտոր] the seams vanish: no gap from the centre to the circle; the subtraction on the panel.<br>7. At "With n equal parts" [Էն հավասար մասի դեպքում] sixteen parts, all pieces turn back at once, 1,6 s: a sector half as wide; the frame. **hold 1,5 s** | `1/8`; `204/512 - 140/512 = 64/512`, `64/512 = 1/8`; `S - s = 1/n`; `n = 16`, `1/16` |
| `quarter_out` | The inner fan alone is already about twenty-seven hundredths of the disc, and that is more than a quarter. The third option is wrong too. One third is left. But this is not a proof yet: between the two fans there are other numbers as well. | 1. At "The inner fan alone" [Ներսի հովհարն արդեն] back to eight parts, the covered area under both fans; the marks s and S come onto the scale.<br>2. At "more than a quarter" [քառորդից մեծ է] tick c pulses, it lies below the BLUE mark; the comparison.<br>3. At "The third option" [Երրորդ տարբերակն էլ] an INK cross on c.<br>4. At "One third is left" [Մնաց մեկ երրորդը] tick b pulses, it lies between the marks.<br>5. At "other numbers" [ուրիշ թվեր] three small ticks beside b, between the marks, and their numbers on the panel with a question mark. | `s = 140/512 ≈ 0,27`, `S = 204/512 ≈ 0,40`; `1/4 = 128/512`, `128/512 < 140/512`; `0,3`, `0,35`, `0,38` |
| `match` | The proof will come from the graph of x squared. x is the part of the turn already made, and the distance of the point is x too. To your sector corresponds this column: its width is one quarter, its height nine sixteenths. Whatever part of the disc the sector is, so large is the area of the column: nine sixty-fourths. Now let us take eight parts and turn the ray. In front of each sector its column stands up. The shapes are different, the numbers equal. | **High point 2.** The disc at the left, the plot at the right, the scale between them. Under the disc the readout 'part of the disc', under the plot the readout 'area of the column'; **both labels stay until the end of `third`.**<br>1. At "the graph of x squared" [իքս քառակուսու գրաֆիկը] the graph on [0, 1] in the panel.<br>2. At "x is the part of the turn" [Իքսը պտույտի անցած մասն է] the ray runs to three quarters of the turn, in the plot an INK line from 0 to 3/4 at the same time; at "the distance of the point" [կետի հեռավորությունն] r = x.<br>3. At "To your sector" [Ձեր սեկտորին] the BLUE sector of `share_ask` and, in the same moment, a BLUE column over the last quarter of the axis. **Nothing flies from one to the other.**<br>4. At "its width is one quarter" [լայնությունը մեկ քառորդ է] an arrow below, at "its height" [բարձրությունը] one at the side.<br>5. At "Whatever part of the disc" [Շրջանի ինչ մաս է] the readout under the disc, at "so large is the area" [այնքան է սյան մակերեսը] the one under the plot, both with their labels.<br>6. At "eight parts" [ութ մաս] both pictures are empty again, the turn and the axis in eight parts.<br>7. At "turn the ray" [պտտենք ճառագայթը] one turn, 4,4 s, the line in the plot goes with it: in each part a BLUE sector and its BLUE column open together, with the ORANGE outlines of the outer ones; both readouts run with the last part passed. It is over before the next cue.<br>8. At "The shapes are different" [Ձևերը տարբեր են] the last pair pulses; at "the numbers equal" [թվերը՝ հավասար] an equality sign between the two readouts. **hold 1,5 s** | `y = x²`; `x = θ/(2π)`, `r = x`; `1/4 · 9/16 = 9/64`; `n = 8`; `1/8 · (i/8)² = i²/512`; `1/8 · 49/64 = 49/512` |
| `third` | The two fans give the lower and upper sums of x squared. When there are more parts, both tend to the area under the parabola, one third. Exactly one third of the disc is covered. The mean distance of the point is indeed half of the radius, but for the area we need the mean of the squares. And one quarter is the square of the mean. | 1. At "the lower and upper sums" [ստորին և վերին գումարները] all sectors and columns; under the disc 'part of the disc', under the plot 'area', each with the same two numbers s and S; above the plot their names 'lower sum' and 'upper sum'; the marks return to the scale.<br>2. At "When there are more parts" [Մասերը շատացնելիս] n runs from 8 to 64 in both pictures at once, 5 s; the two marks close in on tick b. **They do not meet.**<br>3. At "one third" [մեկ երրորդի] the integral under the plot, P/π under the disc, both with their labels and both between s_n and S_n.<br>4. At "Exactly one third" [շրջանի ճիշտ մեկ երրորդը] an INK check on b; both readouts end at 1/3, 'part of the disc' on the left, 'area' on the right; then the area of the spiral.<br>5. At "The mean distance" [Կետի միջին հեռավորությունն] three lines instead of the plot: a, 'mean of r', and in the disc a dashed circle with this radius; at "the mean of the squares" [քառակուսիների միջինը] b, 'mean of r²'; at "the square of the mean" [միջինի քառակուսին] c, and the disc of that circle is filled: a quarter of the unit disc. | `s = 140/512`, `S = 204/512`; `n = 8`, `n = 64`; `s_n < P/π < S_n`; `s_n < ∫_0^1 x² dx < S_n`; `∫_0^1 x² dx = 1/3`; `P/π = 1/3`, `P = π/3`; `1/2`; `1/3`; `(1/2)² = 1/4` |
| `slip_ask` | My friend proposes a rule for any curve: integrate the distance over the angle. They test it on a disc whose radius is two. The full turn is two pi, that gives four pi, and the area of the disc is four pi too. Is the rule right? Choose another radius and test it. Pause and compute. | 1. At "My friend proposes" [Ընկերս կանոն է առաջարկում] the plot leaves, the spiral stays; 'My friend's rule'.<br>2. At "integrate the distance" [ինտեգրել հեռավորությունն] the rule in its frame; at the left the turn leaves many thin segments from the centre to the curve, side by side: the sum of the lengths.<br>3. At "whose radius is two" [որի շառավիղը երկու է] at the left the disc of radius 2, the same turn in it, all segments of length 2; a table with three columns: r, 'the rule', 'the area'.<br>4. At "The full turn is two pi" [Ամբողջ պտույտը երկու պի է] the first cell of the row r = 2, at "the area of the disc" [շրջանի մակերեսն] the second one; an INK check between them: here they agree.<br>5. At "Is the rule right" [Ճի՞շտ է կանոնը] the heading.<br>6. At "Choose another radius" [Ընտրեք ուրիշ շառավիղ] an empty row, 'your radius', with its condition.<br>7. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `P = ∫_0^{2π} r dθ`; `r = 2`; `2 · 2π = 4π`; `π · 2² = 4π`; `r = ?`; `r > 0` |
| `slip_answer` | It is wrong. For example, if the radius is one, we get two pi, but the area is pi. Your radius will not save the rule either. What we get here is the length of the circle, and it equals the area only in the case when the radius is two. One right example does not prove a rule. | 1. At "It is wrong" [Սխալ է] an INK cross on the rule.<br>2. At "if the radius is one" [եթե շառավիղը մեկ է] the row r = 1, the circle at the left shrinks to radius 1.<br>3. At "Your radius" [Ձեր շառավիղն էլ] the empty row becomes the general one, 2πr and πr²; the radius runs from 1 to 3, and two live numbers under the disc run with it.<br>4. At "the length of the circle" [շրջանագծի երկարությունը] the circle lights up, not the inside.<br>5. At "when the radius is two" [երբ շառավիղը երկու է] the radius rests at 2, the live numbers are equal; the equation with its one solution.<br>6. At "One right example" [Մեկ ճիշտ օրինակը] this sentence as a line at the bottom. | `r = 1: 2π, π`; `r: 2πr, πr²`; `2πr = πr², r > 0: r = 2`; `r = 3: 6π, 9π`; `r = 2: 4π, 4π` |
| `why_square` | If a column is twice as high, its area is twice as large too. But a segment twice as long gives, in the same angle, the same sector, enlarged both in length and in width. The area is four times as large. A sector is the same part of the disc as the angle is of two pi. Pi cancels, and half of the square of the radius remains, times the angle, which we measure in radians. | 1. At "a column is twice as high" [սյունը երկու անգամ բարձր է] a column, a second equal one grows on it.<br>2. At "a segment twice as long" [երկու անգամ երկար հատվածը] beside it a small sector with its angle.<br>3. At "enlarged both in length" [մեծացրած և՛ երկարությամբ] the same sector is enlarged about its tip to twice its size, 1,4 s; the angle stays, the small one stays visible in it.<br>4. At "four times as large" [չորս անգամ մեծ է] the factor under it, as two times two.<br>5. At "the same part of the disc" [Սեկտորը շրջանի նույն մասն է] the big sector in its whole disc, the product on the panel.<br>6. At "Pi cancels" [Պին կրճատվում է] the two π are crossed out; at "half of the square" [շառավղի քառակուսու կեսը] the result, framed.<br>7. At "in radians" [ռադիաններով] 'angle in radians' under it. | `× 2`; `2² = 4`, `× 4`; `πr² · Δθ/(2π) = ½r²Δθ` |
| `region` | Now the general curve. It is given in polar coordinates, by the angle and the distance. The distance is a continuous function of the angle and is not negative. The figure is the segments from the centre to the curve, taken over at most one turn, so that the parts do not cover each other. | 1. At "the general curve" [ընդհանուր կորը] a curve between the rays α and β.<br>2. At "by the angle and the distance" [անկյունով և հեռավորությամբ] a point on it with θ and r, the words 'polar coordinates'.<br>3. At "a continuous function" [անընդհատ ֆունկցիա] the first two conditions on the panel.<br>4. At "The figure is the segments" [Պատկերը կենտրոնից] one segment from the centre to the curve turns from α to β, 3 s, and leaves the pale INK figure; the figure as a set.<br>5. At "at most one turn" [ոչ ավելի, քան մեկ պտույտում] the last condition, and under it 'the parts have no common area'. | `r = r(θ)`, `r(θ) ≥ 0`; `0 ≤ ρ ≤ r(θ)`, `α ≤ θ ≤ β`; `β - α ≤ 2π` |
| `formula` | In each part the smallest and the largest distance give the inner and the outer sector. The area of the figure is between these two sums. Between the same two sums is also the integral of half the square of the distance. When we refine the parts, the difference tends to zero, so the area and the integral are equal. | 1. At "the smallest and the largest distance" [ամենափոքր և ամենամեծ հեռավորությունները] five parts; the middle one lights up: its largest distance is **inside** the part, not at its end. The BLUE and the ORANGE sector there, then those of the other parts; the two sums on the panel.<br>2. At "between these two sums" [այս երկու գումարի միջև է] the first inequality, for P.<br>3. At "Between the same two sums" [Նույն երկու գումարի միջև] the second one, for the integral, under it; the common bounds stand exactly one under the other.<br>4. At "When we refine the parts" [Մասերը մանրացնելիս] more and more parts, up to 48, 4 s, the RED pieces between the fans vanish; the condition with the largest angle.<br>5. At "so the area and the integral" [ուրեմն մակերեսն] the formula, framed. **hold 1 s** | `s = ½ Σ m_i² Δθ_i`, `S = ½ Σ M_i² Δθ_i`; `m_i = min r on [θ_i, θ_{i+1}]`, `M_i = max r on [θ_i, θ_{i+1}]`; `s ≤ P ≤ S`; `s ≤ ½ ∫_α^β r(θ)² dθ ≤ S`; `S - s → 0, max Δθ_i → 0`; `P = ½ ∫_α^β r(θ)² dθ` |
| `task_ask` | Now it is your turn. The square of the distance equals the cosine of twice the angle. Let us find the area of the figure bounded by this curve. Let us begin with the angles. During one turn, for which angles does such a distance exist? Pause and think. | 1. At "your turn" [ձեր հերթն է] the task card; at the left the empty unit disc with the ray, no point on it.<br>2. At "The square of the distance" [Հեռավորության քառակուսին] the equation, 'r is a real number' and its condition.<br>3. At "the area of the figure" [պատկերի մակերեսը] `P = ?`.<br>4. At "with the angles" [Սկսենք անկյուններից] eight ticks with their angles round the circle, the turn starts and ends on the ray of -π/4; the interval of θ on the card.<br>5. At "for which angles" [ո՞ր անկյունների դեպքում] the question 'For which angles does such an r exist?'.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. **No curve, no graph of the cosine.** | `r² = cos 2θ`, `r ≥ 0`; `P = ?`; `-π/4 ≤ θ ≤ 7π/4`; `-π/4`, `0`, `π/4`, `π/2`, `3π/4`, `π`, `5π/4`, `3π/2` |
| `draw` | From minus pi over four to pi over four, and the same on the opposite side. There the cosine of twice the angle is not negative. At the other angles it is negative, and a square is never negative. If you went as far as pi over two, you looked at the cosine of the angle, not of twice the angle. This curve is the lemniscate, the infinity sign. | 1. At "From minus pi over four" [Մինուս պի քառորդից] a pale sheet over this part of the turn, at "the opposite side" [հակառակ կողմում] over the opposite one; both intervals on the panel.<br>2. At "There the cosine" [Այնտեղ կրկնակի անկյան] the ray starts at -π/4 and turns to π/4, 3 s; the point leaves the centre, draws the right petal and comes back to it; the first condition, and that r = 0 at the ends belongs to it.<br>3. At "At the other angles" [Մյուս անկյունների դեպքում] the ray goes on, MUTED, dashed and **without a point,** 1,2 s, the second condition; then the left petal, 3 s; then the last empty part, 1,2 s.<br>4. At "If you went as far" [Եթե հասել եք] the outline of the wrong range from -π/2 to π/2; at "you looked at the cosine" [նայել եք անկյան] the wrong condition with an INK cross; at "not of twice" [ոչ թե կրկնակի անկյան] the outline goes, the two right ranges pulse.<br>5. At "the lemniscate" [լեմնիսկատն է] both petals pulse, the name; at "the infinity sign" [անվերջության նշանը] a small ∞ beside it. | `-π/4 ≤ θ ≤ π/4`, `3π/4 ≤ θ ≤ 5π/4`; `cos 2θ ≥ 0`; `cos 2θ = 0: r = 0`; `cos 2θ < 0`; `cos θ ≥ 0` |
| `area_ask` | Half a turn later the distance is the same, so the two petals are equal. The integral for the right petal and the antiderivative are written down. What is the area of the whole figure? Pause and compute. | 1. At "Half a turn later" [Կես պտույտից հետո] the segment in the right petal and the one opposite, two equal lengths, turn together through both petals, 2,4 s; the symmetry on the panel.<br>2. At "The integral for the right petal" [Աջ թերթիկի ինտեգրալը] the right petal lights up, its integral with the limits, not computed; at "the antiderivative" [նախնականը] the hint.<br>3. At "the area of the whole figure" [ամբողջ պատկերի մակերեսը] both petals are filled, the question.<br>4. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `r(θ + π) = r(θ)`; `P_1 = ½ ∫_{-π/4}^{π/4} cos 2θ dθ`; `(½ sin 2θ)' = cos 2θ`; `P = ?` |
| `area_answer` | One. The right petal is one half, both together one, exactly as much as the unit square, and there is no pi. But the integral over the whole turn is zero: the negative parts of the cosine cancel the positive ones, although there is no figure there. First the angles, then the integral. | 1. At "One" [Մեկ։] the result.<br>2. At "The right petal is one half" [Աջ թերթիկը] the integral is finished; at "both together" [երկուսը միասին] it is doubled.<br>3. At "the unit square" [միավոր քառակուսու] a square of side 1 beside the disc, in the same scale.<br>4. At "the integral over the whole turn" [ամբողջ պտույտի ինտեգրալը] in the panel the graph of cos 2θ from -π/4 to 7π/4: two humps above the axis with a plus, two below it, MUTED, with a minus; at "the negative parts" [կոսինուսի բացասական մասերը] the humps below pulse, then the zero, 'in the integral over the whole turn'; at "there is no figure" [պատկեր չկա] the two empty parts of the disc pulse.<br>5. At "First the angles" [Նախ անկյունները] this sentence as a line at the bottom. **hold 1 s** | `P = 1`; `P_1 = ¼(1 - (-1)) = 1/2`; `P = 2 · 1/2 = 1`; `½ ∫_{-π/4}^{7π/4} cos 2θ dθ = 0` |
| `takeaway` | Let us sum up. The turning segment covers sectors, so the area is the integral of half the square of the distance. A segment twice as long covers four times the area, that is why the square is there. We take only the angles for which the distance exists, and at most one turn. | The takeaway card (below), each line with a small picture at its left that moves while the line is read (the fan opens, the sector is enlarged, the ray draws the lemniscate); the conditions stand on it from the first frame.<br>1. At "covers sectors" [սեկտորներ է ծածկում] line 1, framed.<br>2. At "A segment twice as long" [Երկու անգամ երկար] line 2.<br>3. At "only the angles" [միայն այն անկյունները] line 3. | `P = ½ ∫_α^β r(θ)² dθ`; `r(θ) ≥ 0`, `β - α ≤ 2π`; `× 2`, `× 4` |
| `closing` | A question to think about at home, write the answer in the comments. In the unit disc let us draw two flowers. For the first one the distance is the absolute value of the cosine of twice the angle, for the second one, of three times the angle. Compare the areas of these two flowers. | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame;** at "write the answer" [պատասխանը գրեք] these words.<br>2. At "two flowers" [երկու ծաղիկ] at the right two empty unit discs side by side, in the same scale.<br>3. At "For the first one" [Առաջինի դեպքում] a ray draws the first flower, 2,6 s; at "for the second one" [երկրորդի դեպքում] the second one, 2,2 s; each with its equation. The petals may be seen, **nothing points at their number.**<br>4. At "Compare the areas" [Համեմատեք] the question in words, the credit line. Nothing that answers: no sectors, no scale, no number. **hold 2 s** | `r = abs(cos 2θ)`, `r = abs(cos 3θ)` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

<!-- stops:ma_polar -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `guess_ask` | 33 | 5 | guesses what part of the disc the spiral covers | a half: the point is half way out on average, true, but area does not follow the distance. A quarter: "half the distance, so a quarter of the area", the square of the mean instead of the mean of the squares | `fan` throws out the half, `quarter_out` the quarter, `third` proves the third and explains both mistakes |
| 2 | `share_ask` | 22 | 7 | computes what part of the disc a sector of radius 3/4 over a quarter of the turn is | 3/16: 3/4 of the radius times 1/4 of the turn, the square forgotten; this is the friend's rule of stop 4 in small. 9/16: the quarter of the turn forgotten | `share_answer`, then it is the last term of the sum 14/64 (`fan`) and the first pair of `match` |
| 3 | `red_ask` | 69 | 7 | turns eight ring pieces together in the head and says what part of the disc they make | 1/4: the difference of the two sums for four parts, 30/64 - 14/64, kept because the pieces are smaller but more. 1/16: both the angle and the width of a piece have halved, so it seems to be a quarter of what it was; the count has doubled | `fold` carries it out; 1/8, then 1/n, closes the fans in `third` |
| 4 | `slip_ask` | 123 | 7 | tests a rule with a radius of their own choice and judges it | "right, it was tested": one example. Radius 1 with the area written as 2π: agrees too, because the length of the circle was taken for the area, the same mistake as in the rule | `slip_answer` puts the student's radius into 2πr and πr²; `why_square` says where the square was lost |
| 5 | `task_ask` | 122 | 8 | finds all angles of one turn for which cos 2θ is the square of a real number | the whole turn, as for the spiral: then the square of a distance would be negative somewhere. From -π/2 to π/2: the sign of cos θ. Only from -π/4 to π/4: the second interval is forgotten, half of the figure is missing | `draw`, then the limits of the integral in `area_ask` |
| 6 | `area_ask` | 41 | 8 | finishes the integral for one petal and doubles it | 1/2: one petal only. 0: sin π/2 - sin(-π/2) taken as 0, the minus lost. 2: the ½ in front of the integral forgotten | the final task |

Stops 5 and 6 are the final task in two steps, one decision and one short calculation, so they follow each other closely on purpose.
**The answer to stop 1 is not given at once,** the only exception in this video: the voice says that all three options will be tested, the
first one falls a little more than a minute after the pause. An answer right away would leave nothing to test.

## Takeaway card

1. P = ½∫r(θ)² dθ from α to β (framed; picture: a small fan); under it, from the first frame of the card, the conditions: r continuous on [α, β], r(θ) ≥ 0,
   β - α ≤ 2π, angle in radians;
2. the segment twice as long, the area four times as large, 'for the same angle', with an arrow from the first to the second (picture: a sector enlarged twice);
3. only the angles for which r exists, at most one turn (picture: the lemniscate with its two empty parts).

It stays, small, beside the open question on the last frame, its texts at an effective size of at least 20.

## Final task (`task_ask` to `area_answer`)

The lemniscate r² = cos 2θ, r ≥ 0. The student has to decide on the angles before there is anything to integrate, and the spiral's answer, the whole
turn, is wrong here: that integral is 0. One petal ½∫cos 2θ dθ from -π/4 to π/4 is 1/2, both are 1, the unit square. A figure inside the unit disc
without a π.

## Closing question (not answered in the video)

The flowers r = abs(cos 2θ) and r = abs(cos 3θ): compare their areas. The answer is in `BRIEF.md` for us; it is never shown or said. Both have the absolute
value, so that r ≥ 0; without it the second flower would have only three petals. For the build: the same pale fill in both, no comparison sign, no
equal labels, no counting of petals.

## Rigour, for the build

- **What is covered:** all points at distance ρ from the centre on the ray with the angle θ, 0 ≤ ρ ≤ r(θ), 0 ≤ θ ≤ 2π, with r = θ/(2π).
- **s and S are parts of the disc** in the spiral, the areas are πs and πS. The first inner sector has radius 0; do not draw a hairline there that looks like a sector.
- **9/64 is two different things** (`match`): a part of the disc on the left, an area on the right. The sector's area is 9π/64. Each readout carries its
  label from `match` to `third`; the equality sign stands between two labelled numbers, never between two figures.
- **Smallest and largest distance.** For the spiral they are at the beginning and the end of a part, because r grows; the line at the
  bottom of `fan` says so. In `formula` the example curve has its largest distance inside the middle part. Its function:
  r(θ) = 0,75 + 0,15 cos 4θ from π/6 to 5π/6, five equal parts, the largest value 0,9 at π/2.
- **Why the pieces fit.** Piece i lies between the distances i/8 and (i+1)/8, the next one begins at (i+1)/8. On the way back to the first part it
  crosses no other piece and no inner or outer sector: those before it end at i/8 or nearer. So they turn back, against the ray, not
  forward. The last five may turn together: each keeps its own distances, so they never touch.
- **"Not a proof yet"** (`quarter_out`): between 140/512 and 204/512 lie infinitely many numbers.
- **The match.** A sector over 1/n of the turn with radius x is x²/n of the disc; the column over a part of length 1/n with height x² has the area x²/n. Equal
  numbers, different shapes: **no sector is ever bent or morphed into a column,** and nothing flies across.
- **Exactly one third:** for every n the part P/π and the integral of x² from 0 to 1 lie between the same s_n and S_n, and S_n - s_n = 1/n. The marks never meet.
- **The friend's rule** gives 2πr for a circle, its length, which is said "here" («այստեղ»). For other curves ∫r dθ is not the length either.
  The two agree for r > 0 only at r = 2; r = 0 is excluded on the card.
- **`why_square`:** enlarging twice about the tip keeps the angle and multiplies every length by 2, so the area by 2² = 4. No pieces, no counting of arcs.
- **The general figure:** 0 ≤ ρ ≤ r(θ), α ≤ θ ≤ β. With β - α ≤ 2π two parts have no common area; the centre and the edges they share have area 0.
- **The general formula:** the area P lies between the two fans (they lie in the figure and cover it). The integral of ½r² lies between the same two
  numbers, because these are the lower and the upper sum of ½r² (r ≥ 0, so r² is smallest and largest where r is). S - s goes to 0 when the largest Δθ_i goes to
  0, because ½r² is continuous on [α, β]. So the two are equal.
- **The lemniscate:** the question is for which θ a real r ≥ 0 with r² = cos 2θ exists. Every ray contains the centre, so "where are points of the curve"
  would be the wrong question. At ±π/4 and at 3π/4, 5π/4 r = 0 exists and belongs to the curve; in the empty parts there is no r at all, and no point is drawn.
  The turn is counted from -π/4 to 7π/4, so that neither petal is cut.
- **The integral over the whole turn** is 0 because its negative parts cancel the positive ones. There is no area with a minus sign in the figure.
- **Radians** are said once (`why_square`) and stand on the card.

## Notes for the build

- Before `fan` no picture may show a division into sectors with both colours; before the end of the pause of `red_ask` no full RED sector and no
  sums for n = 8; before `draw` nothing that looks like ∞ or a petal, and no wedge lit between ±π/4.
- One helper: the ray with a rule for what it leaves (the area, inner sectors, outer sectors).
- In `match` the ray, the line in the plot, the opening sector, the opening column and the two readouts come from the same x.
- From 16 parts on the fans are two outlines with the RED band between them, no inner borders.
- The disc of `slip_ask` is a drawing of its own with its own unit, not the unit disc; its radius carries its number.
- In `area_answer` the unit square has the side of the disc's radius.

**Settled in the code** (`animations/scenes/ma_polar_narrated.py`, pictures in `ma_polar_stage.py`, which takes its shapes, trackers and the scene
base from `ma_darboux_stage.py`), where it differs from the table or says more:

- The scale pales during `match`, where only the two pictures count, and comes back in `third`.
- `match`: the running readouts show the last part that is passed, i²/512 on both sides; the ray, both openings and the line in the plot share one
  linear play.
- `third`: the fans and the columns have 8 to 64 parts, both as exact outlines; the marks are 0,326 and 0,341 at the end.
- `slip_ask`: the thin segments fill the spiral first, then the disc of radius 2.
- `takeaway`: the small pictures are the helpers of the video in small; when their line is read, a still copy with the same look takes their place,
  so that the card can shrink in `closing`.
- The letter r in an Armenian line is the italic r of the formulas.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերեսը հովհարով, ոչ թե սյուներով |
| `hook` | գալարագիծ |
| `guess_ask` | Շրջանի ո՞ր մասն է ծածկված / ա) կեսը / բ) մեկ երրորդը / գ) մեկ քառորդը / շրջանի մասը / Դադար տվեք և մտածեք |
| `share_ask` | Շրջանի ո՞ր մասն է կապույտ սեկտորը / Դադար տվեք և հաշվեք |
| `fan` | Հեռավորությունն աճում է. ամենափոքրը մասի սկզբում է, ամենամեծը՝ վերջում / ներսի հովհար / դրսի հովհար / P՝ ծածկված մակերեսը |
| `red_ask` | Շրջանի ո՞ր մասն են կարմիր կտորները միասին |
| `match`, `third` | շրջանի մասը / սյան մակերեսը / ստորին գումար / վերին գումար / r-ի միջինը / r²-ու միջինը / միջինի քառակուսին |
| `slip_ask` | Ընկերոջս կանոնը / Ճի՞շտ է կանոնը / կանոնը / մակերեսը / Ձեր շառավիղը |
| `slip_answer` | շրջանագծի երկարությունը / Մեկ ճիշտ օրինակը կանոն չի ապացուցում |
| `why_square` | մակերեսը / անկյունը՝ ռադիաններով |
| `region`, `formula` | բևեռային կոորդինատներ / r-ն անընդհատ է [α, β] հատվածում / Մասերն ընդհանուր մակերես չունեն |
| `task_ask`, `area_ask` | Ձեր հերթն է / r-ն իրական թիվ է / Ո՞ր անկյունների դեպքում այդպիսի r գոյություն ունի / Որքա՞ն է ամբողջ պատկերի մակերեսը |
| `draw`, `area_answer` | լեմնիսկատ / r գոյություն չունի / միավոր քառակուսի / ամբողջ պտույտի ինտեգրալը / Նախ անկյունները, հետո՝ ինտեգրալը |
| takeaway card | r-ն անընդհատ է [α, β] հատվածում / անկյունը՝ ռադիաններով / Նույն անկյան տակ՝ հատվածը × 2, մակերեսը × 4 / Միայն այն անկյունները, որոնց դեպքում r գոյություն ունի / Ոչ ավելի, քան մեկ պտույտ |
| closing card | Մի հարց տանը մտածելու համար / Համեմատեք երկու ծաղկի մակերեսները / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

21 beats, 5526 characters, 8:43 with 49 s of pauses and holds and 7.3 s after the beats. That is 42 s in the six
stops, 7 s of holds (`fold` 1,5, `match` 1,5, `formula` 1, `area_answer` 1, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710
characters a minute. At 690 characters a minute it is still under 9:00. The voiced cut settles it.
The silent draft of 24 December runs 8:26 (its clips count 12,5 characters a second). Short subtitles, one entry per sentence or shorter:
`subtitles.py` in this folder.

Cut from version 1 to make room for the labelled readouts, the region and the second bracket: the empty first turn of the radar ray; the columns that the ray
crosses in `share_ask`; "it would be one sixteenth" in `fold`; the row r = 3 in the voice of `slip_answer`; the arcs and the three pieces in `why_square`; the second
plot of `formula`; "if you got two" in `area_answer`; the numbers of petals in `closing`.

If the voiced cut runs over, the first things to go: the sentence about the column in `why_square`, then "If you went as far as pi over two" in `draw`
(the panel says it).

## Changed against the brief

1. **The friend's rule comes before the right formula,** not after it. In the brief's order the frame with ½∫r² dθ is already on the screen when the
   student is asked whether ∫r dθ is right, so the stop is answered before it starts. Now the rule is judged by a test only, and the right formula
   answers it. The student chooses the radius for the test; the answer works for every choice.
2. **The three guesses are tested on the scale, one after another.** Four sectors exclude the half, eight the quarter. The brief lets them rest until the end.
   The three numbers are the mean of r, the mean of r² and the square of the mean, so `third` can say why the wrong ones are tempting.
3. **Stop 2 asks for a sector of the fan** (radius 3/4, a quarter of the turn, 9/64 of the disc) instead of r = 3 and π/3. That number was never used again; this one
   is a term of 14/64 and the first pair of the match, and its wrong answer 3/16 is exactly the lost square. ½r²Δθ is derived after the slip, where
   the reason for the square is given; radians are needed only from there on.
4. **A new stop before the high point** (`red_ask`): what are the red pieces together? Without it there would be more than 3 minutes between two stops, and
   the closing of the fan would answer a question that nobody has asked. It is the slide of `ma_darboux`, done by turning.
5. **The axis under the fan shows x², not ½r².** With x as the part of the turn, the columns are literally those of `ma_darboux`, with the same 14/64 and
   30/64, and no factor has to be explained.
6. **Everything is said in parts of the disc** until the third is proved; π comes in with P = π/3. The brief's 0,687 and 1,473 are not shown.
7. **The final task has two stops:** first the angles, then the area. Both in one pause would be too much for 8 seconds.
8. **The closing question asks to compare the areas** (since version 2), not which flower covers more: that would presuppose a winner.
