# One delta for all points: uniform continuity (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_uniform.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what differs from the brief is listed at the end. Coordinates and sizes are decided in the build.

`check_numbers.py` computes every number of the last column and every number the voice says, compares beats and anchors in
both languages, and checks the stops, their times and the length.

**Working title:** «Մեկ դելտա՝ բոլոր կետերի համար» (One delta for all the points), second line «Հավասարաչափ անընդհատություն».
Other candidate: «Հավասարաչափ անընդհատություն՝ խաղի երրորդ փուլը» (Uniform continuity: the third round of the game).

**After the video the student can:**

1. say the difference between continuity at all points and uniform continuity by the place of "there exists a delta";
2. show with bad pairs that a function is not uniformly continuous: one eps, and for every delta a pair;
3. use Cantor's theorem, and say which step of its proof needs the closed segment and which needs a bounded one.

**Source:** Musoyan, part 1, section 3.2.4 (PDF pages 82-85): definition, 1/x on (0, 1), theorem 2.6 (Cantor) with its proof.
The game, the values of delta, the four numbered steps, the root and the final task are ours. The book's limit point x_0 is
called c here, because "x_0" next to "the pairs tend to 0" is misheard.

## The thread: who moves when

The viewer has the same part as in the two published videos: **the viewer chooses eps (and now also points), we answer.** A strip
of three chips under the title shows the order of the moves, and the quantifiers later stand in exactly this order.

| | first chip | second chip | third chip |
|---|---|---|---|
| continuity at all points | eps (you) | point x' (you) | delta (we) |
| uniform continuity | eps (you) | **delta (we)** | points x', x'' (you) |

## Colours

eps and the band ORANGE. delta, the window and the graph BLUE. Everything that fails RED: the frame of the window where the
graph leaves the band, bad pairs, the cross on a wrong answer. Points, chips of "you", cards, checks and the point c INK. Axes, ghosts,
the part that is cut off MUTED. **Values of delta are written as decimals or in BLUE, points as fractions in INK**, because 1/10
occurs as both (the delta of the point 1/2, and a point).

## Fixed places on the screen

- Under the title: the strip of three chips.
- Left: the main plot. Its x axis is 0 to 1 until `break_answer`, its height is 0 to 4 at first and grows to 12 in `own_delta`.
- Right, top: the readouts `eps`, `delta`, `x'`, 'largest difference in the window'. They run whenever the window moves.
- Right, below: one of three things, never two: the list of the own deltas, the lens, or the card with the four steps.
- Bottom: one line for a formula or a caption, often empty.

**The window** is centred at x' and reaches delta to each side; its frame has the height of the band, f(x') - eps to f(x') + eps. It is
BLUE as long as the graph leaves it only through the sides, RED when it leaves through the top or the bottom. While it slides,
its centre passes through all points, so all pairs closer than delta are tested, not only pairs with one fixed point.

**The lens** is the same frame, enlarged to a fixed size (needed from delta = 1/210 on, where the real window is a hairline).

**The curve of the own deltas** is a small second plot: over each point x' the largest delta that suits it (F2). It touches 0 at 0,
with a hollow dot. It comes twice: in `one_answer` (no smallest value) and in `segment` (cut off at 1/10: now there is one).

## Formulas on screen (TeX, outside the table because of the bars)

- F1: `|x'' - x'| < \delta \Rightarrow |f(x'') - f(x')| < \varepsilon`
- F2: `\delta(\varepsilon, x') = \frac{\varepsilon x'^2}{1 + \varepsilon x'}`, from `\frac{1}{x' - \delta} = \frac{1}{x'} + \varepsilon`
- F3 (upper line): `\forall \varepsilon > 0 \;\; \forall x' \in X \;\; \exists \delta > 0 \;\; \forall x'' \in X :\;` F1
- F4 (lower line): `\forall \varepsilon > 0 \;\; \exists \delta > 0 \;\; \forall x' \in X \;\; \forall x'' \in X :\;` F1
- F5 (the negation of F4): `\exists \varepsilon > 0 \;\; \forall \delta > 0 \;\; \exists x', x'' \in [a, b] :\; |x'' - x'| < \delta,\; |f(x'') - f(x')| \ge \varepsilon`
- F6: `|x''_n - x'_n| < \frac1n,\quad |f(x''_n) - f(x'_n)| \ge \varepsilon`
- F7: `x'_{n_k} \to c,\; x''_{n_k} \to c;\quad f(x'_{n_k}) \to f(c),\; f(x''_{n_k}) \to f(c)`
- F8: `|\sqrt{x''} - \sqrt{x'}| \le \sqrt{|x'' - x'|}`
- F9: `|x''^2 - x'^2| = |x'' + x'| \cdot |x'' - x'| \le 20\,|x'' - x'|` on [0, 10]

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, the texts are listed below).

<!-- beats:ma_uniform -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The third round of our game begins. In the first one we answered epsilon with a big N, in the second with a delta. Now one delta has to suit all the points. The window slides along the graph of one over x, its width does not change. But close to zero the graph leaves the band, and the window turns red. And what if we take a narrower window? | 1. At "The third round" [Սկսվում է մեր խաղի] the title and, from the first words, the axes with the graph of 1/x on (0, 1], a filled dot at 1; to the left it runs out of the top of the plot.<br>2. At "In the first one" [Առաջինում էպսիլոնին] a small tile 'round 1: eps, N' with the band and points of the first video; at "in the second" [երկրորդում՝ դելտայով] the tile 'round 2: eps, delta' with the window at 0 of the second.<br>3. At "Now one delta" [Հիմա մեկ դելտան] the third tile 'round 3: one delta', the first two fade to MUTED and all go.<br>4. At "The window slides" [Պատուհանը սահում է] the window with its orange band at x' = 0,90; it slides left at an even pace to 0,35, all four readouts run.<br>5. At "its width does not change" [նրա լայնությունը] the double arrow for delta to both sides, it moves along.<br>6. At "leaves the band" [դուրս է գալիս շերտից] x' passes 0,50; the frame turns RED, the piece of the graph outside the band becomes thick RED.<br>7. At "narrower window" [ավելի նեղ պատուհան] the red window becomes narrower in place until it is BLUE, then a question mark at its left. It does not slide on. | `1/2 = 0,5`, δ: `1/10 = 0,1`; at 0,90: `1/(0,9 - 0,1) - 1/0,9 ≈ 0,14`; at 0,50: `1/(0,5 - 0,1) - 1/0,5 = 0,5`; at 0,35: `1/(0,35 - 0,1) - 1/0,35 ≈ 1,14` |
| `game` | Let us recall the rules. You choose epsilon, for example one half, and a point. We answer with a delta. Around that point, at a distance less than delta, the values have to differ from the value at the point by less than epsilon. That is the orange band. | 1. At "recall the rules" [Հիշենք կանոնները] window and band go, the graph stays; the strip of three empty chips.<br>2. At "You choose epsilon" [Դուք ընտրում եք էպսիլոնը] the ORANGE chip 'you: eps'; at "one half" [մեկ երկրորդ] the readout of eps.<br>3. At "and a point" [և մի կետ] the INK chip 'you: x'', a point drops from the x axis onto the graph.<br>4. At "We answer" [Մենք պատասխանում ենք] the BLUE chip 'we: delta'.<br>5. At "Around that point" [Այդ կետի շուրջը] the window opens from the point to both sides, with the arrows of length delta.<br>6. At "the values have to differ" [արժեքները կետի արժեքից] a hollow second point x'' runs inside the window, its value is measured against f(x'); F1 at the bottom, its parts light up with the voice.<br>7. At "the orange band" [նարնջագույն շերտն է] the band at f(x') - eps to f(x') + eps, with arrows of length eps. | `1/2 = 0,5` |
| `at_one` | Let us take the interval from zero to one: zero is out, one is in. We start right at one. The value is one, the upper edge of the band is three halves. The graph reaches it at the point two thirds, so the largest delta that suits is one third. | 1. At "from zero to one" [զրոյից մեկ միջակայքը] the interval lights up on the x axis, (0, 1] at its side; a hollow dot at "zero is out" [զրոն դուրս է], a filled one at "one is in" [մեկը՝ ներսում].<br>2. At "right at one" [հենց մեկից] x' glides to 1, the window has only its left half.<br>3. At "The value is one" [Արժեքը մեկ է] f(1) = 1 on the y axis; at "three halves" [երեք երկրորդ] the upper edge gets its number.<br>4. At "The graph reaches it" [Գրաֆիկը դրան հասնում է] the crossing of graph and upper edge glows, a dashed line down to 2/3.<br>5. At "the largest delta" [ամենամեծ հարմար դելտան] the left half of the window grows to 2/3 and stops; the first row of the list: 1, 1/3. | `1 + 1/2 = 3/2`; `1/(2/3) = 3/2`; `1 - 2/3 = 1/3` |
| `own_delta` | Now you choose the point one half. The old delta is too large, we make it smaller, down to zero point one. And at the point one tenth the largest delta that suits is already about five thousandths. A delta exists for any epsilon and any point, so the function is continuous. But every point has its own delta. | 1. At "the point one half" [մեկ երկրորդ կետը] the chip of x' pulses, the window glides to 1/2 with delta 1/3.<br>2. At "The old delta" [Հին դելտան] the frame is RED, the outside piece thick RED, difference 4.<br>3. At "we make it smaller" [փոքրացնում ենք] delta runs down until the frame is BLUE at 0,1; the second row of the list.<br>4. At "at the point one tenth" [մեկ տասներորդ կետում] the height of the plot grows from 4 to 12, the window glides to 1/10 and shrinks to a hairline; the lens opens beside it: the graph runs from the centre of the frame exactly into its upper left corner.<br>5. At "five thousandths" [հինգ հազարերորդական] the third row of the list; the lens closes.<br>6. At "A delta exists" [Դելտա գոյություն ունի] F2 at the bottom, with the line it comes from.<br>7. At "its own delta" [ունի իր դելտան] the three rows of the list pulse one after the other. | at 1/2 with the old delta: `1/(1/2 - 1/3) - 2 = 4`; `2 + 1/2 = 5/2`, `1/(2/5) = 5/2`, `1/2 - 2/5 = 1/10`; at 1/10: `10 + 1/2 = 21/2`, `1/(2/21) = 21/2`, `1/10 - 2/21 = 1/210`, `1/210 ≈ 0,0048` |
| `one_ask` | Now let us change the order: we say delta, and only then you choose the point. Does one delta exist that suits all the points? First option: yes, let us take the smallest of the deltas. Second: yes, because the function is continuous at all points. Third: no. Pause the video and think. | 1. At "change the order" [փոխենք հերթականությունը] the chips of delta and x' trade places, in a slow arc.<br>2. At "Does one delta exist" [Գոյություն ունի՞ մեկ դելտա] the question card on the right, the list stays visible above it.<br>3. At "First option" [Առաջին տարբերակ] option a; at "Second" [Երկրորդ՝ այո] option b; at "Third" [Երրորդ՝ ոչ] option c.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time (ring). Nothing else moves. | none new |
| `one_answer` | No. With a finite number of points the first option would be right. But here there are infinitely many points, and a smallest delta does not exist. At the point one hundredth delta is about one twenty-thousandth, and as we approach zero the deltas tend to zero. And from the second option it only follows that every point has its own delta. | 1. At "No" [Ոչ] the check on option c.<br>2. At "a finite number" [Վերջավոր քանակով] the three rows of the list are framed, the smallest one, 1/210, lights up.<br>3. At "infinitely many points" [անվերջ շատ են] the card shrinks away; the curve of the own deltas grows under the main plot: the three known values first, then all the points between them.<br>4. At "a smallest delta" [ամենափոքր դելտա] a cross on option a; a horizontal line 'our delta' comes down in steps, each time the curve is below it near 0 (that part RED).<br>5. At "one hundredth" [Մեկ հարյուրերորդ կետում] the fourth row of the list.<br>6. At "tend to zero" [ձգտում են զրոյի] a dot runs down the curve to the hollow dot at 0.<br>7. At "from the second option" [երկրորդ տարբերակից] option b returns with F3's order in chips: eps, point, delta. | from F2 at 1/100: `(1/2 * 1/100^2)/(1 + 1/2 * 1/100) = 1/20100`; `1/(1/100 - 1/20100) - 100 = 1/2`, `1/20100 ≈ 0,00005` |
| `pair_ask` | Let us check it in the game. We say: delta is zero point zero one. It is your move: find two points whose distance is less than delta, but the values differ by at least one half. Hint: look for points where the values are natural numbers. Pause the video and compute. | 1. At "in the game" [խաղով] the strip: eps, delta, points; the main plot with height 12.<br>2. At "delta is" [դելտան զրո ամբողջ] the BLUE chip gets 0,01.<br>3. At "your move" [Ձեր քայլն է] the last chip pulses; the task card with two conditions: distance at "less than delta" [դելտայից փոքր է], values at "at least one half" [առնվազն մեկ երկրորդով].<br>4. At "natural numbers" [բնական թվեր են] horizontal guide lines at the heights 1 to 11, no points yet.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `1/100 = 0,01` |
| `pair_answer` | For example, one tenth and one eleventh. The values are ten and eleven, and the distance is one over one hundred and ten, less than delta. One ninth and one tenth were not close enough yet. Let us call what we found a bad pair. However small delta is, near zero you will find a new bad pair: the values will again differ by one. You win. | 1. At "one tenth and one eleventh" [մեկ տասներորդը և մեկ տասնմեկերորդը] two RED points on the graph, the lens over them.<br>2. At "ten and eleven" [տասը և տասնմեկ] the two heights; at "one over one hundred" [մեկ հարյուր տասներորդ] the distance and the comparison, both conditions of the card get their check.<br>3. At "One ninth" [Մեկ իններորդն] a MUTED pair 1/9, 1/10 with its distance and a cross at the first condition.<br>4. At "a bad pair" [վատ զույգ] this name at the RED pair.<br>5. At "However small" [Որքան էլ փոքր] delta runs down; each time it is smaller than the distance, the pair jumps to the next neighbours, the formula with n at the bottom.<br>6. At "You win" [Դուք հաղթում եք] the chip 'you' gets a frame, the strip a check. | `1/(1/10) = 10`, `1/(1/11) = 11`, `11 - 10 = 1`; `1/10 - 1/11 = 1/110`, `1/110 < 0,01`; `1/9 - 1/10 = 1/90`, `1/90 > 0,01`; `1/n - 1/(n+1) = 1/(n(n+1))`, `(n+1) - n = 1` |
| `order_ask` | Let us write the definition of continuity at all points. For any positive epsilon and any first point there exists a positive delta such that if the second point is at a distance less than delta, then the values differ by less than epsilon. But we need one delta for all the points. It is enough to move one piece. Which one, and where to? Pause the video and think. | 1. At "write the definition" [Գրենք բոլոր կետերում] the plot moves up and becomes small, the line F3 starts below it, piece by piece with a moving frame and short glosses.<br>2. At "any positive epsilon" [Ցանկացած դրական էպսիլոնի] the band lights up; at "any first point" [ցանկացած առաջին կետի] x' runs along the interval and stops.<br>3. At "there exists a positive delta" [գոյություն ունի դրական դելտա] the window opens at x'.<br>4. At "the second point" [երկրորդ կետը] the hollow x'' runs inside it; at "the values differ" [արժեքները տարբերվում են] it stays in the band.<br>5. At "But we need one delta" [Իսկ մեզ պետք է մեկ դելտա] the four quantifier pieces become movable cards on a rail; below it an empty second rail with four places.<br>6. At "Which one" [Ո՞րը] a question mark on the rail.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 5 s of thinking time. | none new |
| `order_answer` | We move the piece 'there exists a delta' in front of the point, but behind epsilon. For any positive epsilon there exists a positive delta that suits any two points of the set. This is uniform continuity. If we moved it to the very front, the same delta would have to suit all epsilons. | 1. At "We move the piece" [կտորը տեղափոխում ենք] the BLUE card lifts off, passes over the card of x' and settles: the second rail is F4; the two lines stand one under the other, only this card is at another place.<br>2. At "For any positive epsilon" [Ցանկացած դրական էպսիլոնի] a frame moves over F4 piece by piece; at "any two points" [ցանկացած երկու կետի] x' and x'' are framed together.<br>3. At "This is uniform continuity" [Սա հավասարաչափ] the name at the lower line, 'continuity at all points' at the upper one.<br>4. At "to the very front" [ամենասկիզբ] a ghost of the BLUE card goes to the first place and gets a cross; small beside it f(x) = x with one fixed delta, eps half of it, and a pair at three quarters of it. The ghost returns. | with delta 1 as an example: `1/2 * 1 = 1/2`, `3/4 < 1`, `3/4 > 1/2` |
| `segment` | Now let us cut off the part near zero and leave the segment from one tenth to one. The window slides to the left and stops at the end. Here the smallest delta exists, the one of the endpoint, and it suits all the points. On the segment the function is uniformly continuous. Is that an accident? | 1. At "cut off the part" [կտրենք զրոյի մոտ մասը] the plot is large again, the part left of 1/10 becomes MUTED and slides off; filled dots at both ends.<br>2. At "The window slides" [Պատուհանը սահում է] the window with delta 1/210 slides from 1 to 1/10, the lens with it: the graph in the frame turns steeper and steeper but stays inside; the readout of the largest difference runs.<br>3. At "stops at the end" [կանգ է առնում] at 1/10; the left half of the lens is empty (cut off), the frame is BLUE.<br>4. At "the smallest delta exists" [ամենափոքր դելտան գոյություն ունի] the curve of the own deltas returns, cut at 1/10, its lowest point is a filled dot; option a of the first card flashes with a check.<br>5. At "it suits all the points" [հարմար է բոլոր կետերին] a horizontal line at this height, the curve is nowhere below it.<br>6. At "uniformly continuous" [հավասարաչափ անընդհատ է] the check at F4 for [1/10, 1].<br>7. At "Is that an accident" [Պատահակա՞ն է] the question alone. | `1/210 ≈ 0,0048`; the largest difference at 1: `1/(1 - 1/210) - 1 ≈ 0,005`, at 1/2: `1/(1/2 - 1/210) - 2 ≈ 0,019`, at 1/10: `10 - 1/(1/10 + 1/210) ≈ 0,455` |
| `cantor` | No. Cantor's theorem says: a function continuous on a segment is uniformly continuous. Let us prove it in four steps. First step. Suppose the opposite: there exists an epsilon for which, for any delta, there exists a bad pair: the distance of the points is less than delta, but the values differ by at least epsilon. Let us take delta one, one half, one third: the points of the pair come closer and closer to each other. | 1. At "Cantor's theorem" [Կանտորի թեորեմն] the theorem in one line, 'Theorem 2.6 (Cantor)'; it stays at the top until `task_answer`.<br>2. At "in four steps" [չորս քայլով] the card on the right with four empty numbered rows.<br>3. At "First step" [Առաջին քայլ] row 1; on the left a **schematic** segment [a, b] with its filled ends and, beside it, a vertical axis for values. No graph: a continuous function with such pairs does not exist.<br>4. At "Suppose the opposite" [Ենթադրենք հակառակը] F5 at the bottom, under F4 in MUTED, so that every changed sign can be compared.<br>5. At "a bad pair" [վատ զույգ] the first RED pair on the segment, its two values on the vertical axis with a bracket of length eps between them.<br>6. At "one, one half, one third" [մեկ, մեկ երկրորդ, մեկ երրորդ] pairs 1, 2, 3 in rows one under the other, each narrower than its delta; F6 for the n-th. | the deltas `1/1 = 1`, `1/2 < 1`, `1/3 < 1/2` |
| `gather` | Second step. By the Bolzano-Weierstrass lemma we choose a subsequence whose pairs tend to some point c. Third step. The point c is in the segment, because the segment contains its ends. Fourth step. At this point the function is continuous, so the values of the pair tend to the same number. Their difference tends to zero, but it is always at least epsilon. A contradiction. | 1. At "Second step" [Երկրորդ քայլ] row 2 of the card.<br>2. At "we choose a subsequence" [ընտրում ենք ենթահաջորդականություն] some rows of pairs become MUTED, the chosen ones stay RED; at "some point c" [մի ցե կետի] arrows from them to a dashed vertical at c; both points of a pair, because they come together (first line of F7).<br>3. At "Third step" [Երրորդ քայլ] row 3; at "contains its ends" [պարունակում է իր ծայրերը] c glides as a test to the end a and is still a filled dot, then back.<br>4. At "Fourth step" [Չորրորդ քայլ] row 4; at "tend to the same number" [ձգտում են նույն թվին] on the vertical axis both values are drawn to f(c) (second line of F7).<br>5. At "tends to zero" [ձգտում է զրոյի] the bracket would have to close; at "at least epsilon" [առնվազն էպսիլոն է] it springs back to its length eps, RED.<br>6. At "A contradiction" [Հակասություն] the assumption F5 is crossed out, F4 gets its check. | none new |
| `break_ask` | Try the same proof for one over x on the interval from zero to one. You already know the bad pairs. At which step does the proof stop? Pause the video and think. | 1. At "Try the same proof" [Նույն ապացույցը] the card with the four steps stays and loses its checks; on the left the schematic segment becomes (0, 1] with a hollow dot at 0.<br>2. At "the bad pairs" [Վատ զույգերն] the RED pairs 1/n, 1/(n+1), n = 1 to 6, without arrows.<br>3. At "At which step" [Ո՞ր քայլում] a question mark runs over the four rows.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 5 s of thinking time. | `1/n - 1/(n+1) = 1/(n(n+1))` |
| `break_answer` | At the third step. The pairs tend to zero, and zero does not belong to our set. The second step is right, although the values are unbounded: we apply the lemma to the points, and they are between zero and one. | 1. At "At the third step" [Երրորդ քայլում] checks on rows 1 and 2, a RED cross on row 3, row 4 MUTED.<br>2. At "tend to zero" [ձգտում են զրոյի] the pairs run together to the left, c is the hollow dot at 0; at "does not belong" [չի պատկանում] a RED ring on it.<br>3. At "The second step is right" [Երկրորդ քայլը ճիշտ է] row 2 is framed; the graph of 1/x appears faintly, its values run out of the top.<br>4. At "to the points" [կետերի համար] the points on the x axis pulse; at "between zero and one" [զրոյի և մեկի միջև] a bracket over the interval. | none new |
| `slip_ask` | Now find the slip. Let us take the square root on the segment from zero to one. Here is an argument: at zero the graph is vertical, so one delta for all the points does not exist. Where is the slip, and which delta suits when epsilon is one half? Pause the video and compute. | 1. At "find the slip" [գտեք սխալը] the heading 'Find the slip'; the old picture goes.<br>2. At "the square root" [քառակուսի արմատը] axes 0 to 1 with the graph, BLUE, filled dots at both ends.<br>3. At "at zero the graph is vertical" [զրոյում գրաֆիկն ուղղաձիգ է] a short vertical line at 0 touches the graph; the argument in quotes on a card, in two halves: 'the graph is vertical at 0' and, at "so one delta" [ուրեմն մեկ դելտա], 'so one delta does not exist'.<br>4. At "Where is the slip" [Որտե՞ղ է սխալը] a question mark at the card; at "which delta" [ո՞ր դելտան] the readouts eps = 1/2 and delta = ?.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. | `1/2 = 0,5` |
| `slip_answer` | One quarter suits. The worst place is zero, but even there the root reaches one half only at the point one quarter. In general we can take delta to be epsilon squared. The slip is the word 'so': being vertical does not decide anything yet. What matters is how much the values change in a narrow window. | 1. At "One quarter suits" [Հարմար է մեկ քառորդը] the readout gets 1/4 ('or any smaller one'), the line of Cantor's theorem at the top pulses, the window opens at 0: only its right half.<br>2. At "The worst place" [Ամենավատ տեղը] the graph runs from the centre of the frame exactly into its upper right corner.<br>3. At "at the point one quarter" [մեկ քառորդ կետում] dashed lines to 1/4 and 1/2. Then the window slides to 1 and stays BLUE all the way; the largest difference never exceeds 0,5 (it is 0,5 at 0 and, for the same two points, at 1/4).<br>4. At "In general" [Ընդհանուր դեպքում] F8 at the bottom, then delta = eps squared.<br>5. At "The slip is the word" [Սխալը] the word 'so' on the card turns RED and is crossed out.<br>6. At "What matters" [Կարևոր է] two small frames side by side, each with a window that gets narrower at 0: the root (the difference falls to 0) and 1/x (the graph always leaves through the top, RED). | `sqrt(1/4) = 1/2`, `(1/2)^2 = 1/4`; at 0: `sqrt(0 + 1/4) - sqrt(0) = 0,5`, at 1: `sqrt(1) - sqrt(1 - 1/4) ≈ 0,13` |
| `task_ask` | The last problem. Let us take x squared on three sets: on the segment from zero to ten, on the open interval from zero to one, and on the whole number line. Where is it uniformly continuous? And where it is not, find bad pairs. Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the task card.<br>2. At "x squared" [իքսի քառակուսին] a parabola in the middle, small; three rows appear with the voice: "the segment" [զրոյից տասը հատվածում] [0, 10], "the open interval" [զրոյից մեկ բաց միջակայքում] (0, 1), "the whole number line" [ամբողջ թվային առանցքի վրա] R, each with a picture of the set and an empty box.<br>3. At "Where is it" [Որտե՞ղ է այն] the empty boxes blink; at "find bad pairs" [գտեք վատ զույգեր] a line 'bad pairs: x' = ?, x'' = ?' under the rows.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | none new |
| `task_answer` | On the segment yes, by Cantor's theorem. On the open interval also yes: it is a part of the same segment, and the same delta suits. The theorem does not say that on an open interval the answer is always no. On the line no. Let us take the natural point n and the one that is one over n to the right of it. The distance tends to zero, but the squares differ by more than two. Here the proof stops at the second step: the pairs do not tend to any point. | 1. At "On the segment yes" [Հատվածում՝ այո] the check in row 1 and F9 with delta = eps/20.<br>2. At "On the open interval" [Բաց միջակայքում՝ նույնպես] the check in row 2; at "a part of the same segment" [հատվածի մասն է] the picture of (0, 1) slides into the one of [0, 10].<br>3. At "The theorem does not say" [Թեորեմը չի ասում] the theorem's arrow, 'segment, continuous: uniformly continuous'; the arrow back gets a cross.<br>4. At "On the line no" [Առանցքի վրա՝ ոչ] the cross in row 3; the parabola grows to x from 0 to 4.<br>5. At "the natural point n" [բնական էն կետը] the RED pairs for n = 1, 2, 3 on the graph, one after the other, with distance and difference.<br>6. At "The distance tends to zero" [Հեռավորությունը ձգտում է զրոյի] the distances 1, 1/2, 1/3; at "more than two" [երկուսից ավելի մեծ չափով] the formula with n.<br>7. At "at the second step" [երկրորդ քայլում] the card with the four steps, a RED cross on row 2; the pairs run off to the right. | `1/2 * 1/20 = 1/40`, `20 * 1/40 = 1/2`; `(1 + 1)^2 - 1 = 3`, `(2 + 1/2)^2 - 4 = 2,25`, `(3 + 1/3)^2 - 9 ≈ 2,11`; `(n+1/n)^2 - n^2 = 2 + 1/n^2`, `2 + 1/n^2 > 2` |
| `takeaway` | Let us sum up. If delta is chosen after the point, that is continuity, and if before the point, uniform continuity. To disprove it, one epsilon and bad pairs for any delta are enough. And on a segment continuity is enough. | The takeaway card (below).<br>1. At "after the point" [կետից հետո] line 1 with its three chips; at "before the point" [կետից առաջ] line 2, the BLUE chip moves as in `one_ask`.<br>2. At "To disprove it" [Հերքելու համար] line 3 with a RED pair.<br>3. At "on a segment" [հատվածում բավական է] line 4, framed. Held to the end of the beat. | none new |
| `closing` | A question to think about at home, write the answer in the comments. The sine of x squared is bounded and continuous on the whole line. Is it uniformly continuous? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the closing card, 'write the answer in the comments'.<br>2. At "The sine of x squared" [Իքսի քառակուսու սինուսը] the formula f(x) = sin(x squared), x in R. **No graph**: its picture gives the answer away.<br>3. At "bounded" [սահմանափակ է] the line -1 to 1 beside it.<br>4. At "Is it uniformly" [Հավասարաչափ անընդհա՞տ] the question. Held 3 s, unanswered. | none new |

## Table of the stops

Times are from the start, at 710 characters a minute, thinking time of the earlier stops included; "gap" is counted from the
end of the stop before.

| # | beat | at | gap | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|----|-----|-----------------------|-----------------------------------------------|-------|
| 1 | `one_ask` | 1:57 | 117 s | **predicts:** is there one delta for (0, 1]? | a) "take the smallest": right for finitely many points, but the deltas come as close to 0 as you like and none is the smallest; b) "it is continuous everywhere": that gives a delta for each point, not one for all | 6 s |
| 2 | `pair_ask` | 2:52 | 49 s | **computes:** beats delta = 0,01 with two points | 1/9 and 1/10: the distance 1/90 is still larger than 1/100; two points near 1: the values differ by almost nothing there; a pair with a distance of exactly 1/100 | 8 s |
| 3 | `order_ask` | 3:58 | 58 s | **decides** which piece of the definition moves, and where to | delta to the very front: then it could not depend on eps, and even f(x) = x would fail; swapping eps and x' changes nothing (two "for any" side by side) | 5 s |
| 4 | `break_ask` | 6:06 | 124 s | **finds the step** of the proof that fails on (0, 1] | step 2, "because 1/x is unbounded": the lemma is about the points, and they are bounded; step 4, "1/x is not continuous at 0": it comes too late, 0 is not even in the set | 5 s |
| 5 | `slip_ask` | 6:50 | 38 s | **finds the slip** and computes the delta of the root for eps = 1/2 | "nothing is wrong, 1/x was steep too": steepness is not the reason, Cantor's theorem holds here; delta = 1/2: the root is already 0,7 at the point 1/2 | 6 s |
| 6 | `task_ask` | 7:41 | 45 s | **decides** for three sets and finds the bad pairs on the line | (0, 1) "no, the interval is open": Cantor's theorem gives a sufficient condition only; the line "yes, x squared is continuous": bad pairs; pairs n and n + 1: the distance does not get small | 8 s |

## Takeaway card

1. eps, point, **delta**: continuity at all points;
2. eps, **delta**, points: uniform continuity;
3. to disprove: one eps, and for every delta a bad pair;
4. continuous on a segment [a, b]: uniformly continuous (Cantor) (framed).

The card stays short; that a steep graph decides nothing and that the converse of line 4 is false was said in the answers to
stops 5 and 6. **Nothing on the card speaks about bounded functions**, because the closing question is about one.

## Final task (`task_ask`, `task_answer`)

One function, three sets, so the answer can only come from the set. [0, 10]: Cantor, or directly delta = eps/20. (0, 1): it lies
inside [0, 10], the same delta suits. The line: n and n + 1/n are 1/n apart, their squares 2 + 1/n^2; with eps = 2 every delta
fails. The proof stops at step 2 here (nothing to tend to), on (0, 1] it stopped at step 3: the two halves of "closed and bounded".

## Closing question (not answered in the video)

f(x) = sin(x^2) on the whole line: bounded, continuous. For us: not uniformly continuous; the points sqrt(2 pi k) and
sqrt(2 pi k + pi/2) come together, the values are 0 and 1. Never shown or said, no graph.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մեկ դելտա՝ բոլոր կետերի համար / Հավասարաչափ անընդհատություն |
| `hook` | Փուլ 1 / Փուլ 2 / Փուլ 3 |
| chips | Դուք / Մենք |
| readout | ամենամեծ տարբերությունը պատուհանում |
| lists | կետը / իր դելտան |
| question card | Դադար տվեք և մտածեք / Գոյություն ունի՞ մեկ դելտա բոլոր կետերի համար / ա) այո, վերցնենք ամենափոքրը / բ) այո, քանի որ ֆունկցիան անընդհատ է բոլոր կետերում / գ) ոչ |
| `pair_ask` | Ձեր քայլն է / կետերի հեռավորությունը / արժեքների տարբերությունը / վատ զույգ |
| glosses | ցանկացած / գոյություն ունի / եթե / ապա |
| `order_answer` | անընդհատ է բոլոր կետերում / հավասարաչափ անընդհատ է |
| theorem | Թեորեմ 2.6 (Կանտոր)՝ հատվածում անընդհատ ֆունկցիան հավասարաչափ անընդհատ է |
| four steps | 1. Ենթադրենք՝ վատ զույգեր կան ցանկացած դելտայի համար / 2. Ենթահաջորդականությունը ձգտում է c կետի / 3. c-ն պատկանում է բազմությանը / 4. c-ում ֆունկցիան անընդհատ է՝ հակասություն |
| `slip_ask` | Գտեք սխալը / «Զրոյում գրաֆիկն ուղղաձիգ է, / ուրեմն մեկ դելտա գոյություն չունի» / կամ ավելի փոքր |
| `task_ask` | Վերջին խնդիրը / վատ զույգեր |
| takeaway card | դելտան կետից հետո՝ անընդհատություն / դելտան կետից առաջ՝ հավասարաչափ անընդհատություն / Հերքել՝ մեկ էպսիլոն և վատ զույգ ցանկացած դելտայի համար / Հատվածում անընդհատ է՝ ուրեմն հավասարաչափ անընդհատ է (Կանտոր) |
| closing card | Մի հարց տանը մտածելու համար / Պատասխանը գրեք մեկնաբանություններում |

On screen the letters eps, delta, N, c, x', x'' are formulas, never Armenian words inside MathTex; the words «էպսիլոն» and «դելտա»
in this table are for lines without a formula nearby.

## Notes for the build

- The window is **open**: at x' = 1/2 with delta = 0,1 the difference at its edge is exactly eps and the frame is still BLUE. Rule for the
  colour: RED only when the difference at an edge is larger than eps. In `hook` the frame turns RED just after 0,50.
- `hook`: the window stays clear of x' = 1 (it starts at 0,90), so both halves are in the domain; it ends at 0,35, where the graph
  reaches the height 4 at the left edge. In `at_one` and at the end of `segment` one half lies outside the set: draw it MUTED and empty.
- `segment`: 1/210 suits all points of [1/10, 1] and is the value found for 1/10 on (0, 1]. After the cut 1/10 has no left half,
  so on the segment alone even 1/190 would do. Voice and screen say "suits", not "the largest".
- `cantor`, `gather`: a schematic picture only, never a graph (such a function does not exist).
- `order_ask`, `order_answer`: the two lines have the same four cards in the same sizes; only the BLUE one changes its place.
- During a pause nothing moves except the ring.
- Moves with the most to show: the slide in `hook` (about 11 s of voice from "The window slides" to "turns red"), the slide in
  `segment` (about 4 s), the change of height in `own_delta` (about 5 s). `check_numbers.py` tests them.

## Length

21 beats, 5914 Armenian characters: 8:19 of voice at 710 characters a minute, **8:57 with the 38 s of thinking time**. The two
finished standalone videos came out at 711 and 741 characters a minute with their pauses included, so this is the upper end.

If it runs over, the first things to go: the last sentence of `order_answer` (its picture stays), then "One ninth and one tenth were
not close enough yet" in `pair_answer`, then "The theorem does not say ..." in `task_answer` (its picture stays).

## Changes against the brief

1. **Six stops instead of four.** Between the bad pair and the root lie the definitions, the segment and the whole proof, more than three
   minutes. The two new ones carry the goals of the video: which piece of the definition moves, and which step fails on (0, 1].
2. **The final task is new.** Of the four functions in the brief, 1/x on (0, 1] and the root on [0, 1] have been answered minutes before. Now
   it is x^2 on three sets. (0, 1) is there because "open, so no" is the likely mistake after 1/x.
3. **The viewer attacks, we answer.** The brief's opponent says delta = 1/100; here "we" say it, because in the two published videos the
   viewer chooses eps and we answer with N or delta.
4. **The hook slides a window with delta = 0,1**, not 1/3: with 1/3 it fails at once to the left of 1; with 0,1 it is fine for half of the way.
5. **The curve of the own deltas** (F2) is added as a second small picture: it shows why there is no smallest delta on (0, 1] and
   why there is one on [1/10, 1].
6. **The negation** is not a beat of its own: it is step 1 of the proof (F5), and the bad pairs of 1/x are its example.
7. The root's slip asks for a number too (delta for eps = 1/2), otherwise "it is wrong" could be guessed.

## Questions for the owner

1. The title (two candidates above).
2. «վատ զույգ» for two points that are close while their values are far apart.
3. The other wordings listed in the report of 2026-12-24.
