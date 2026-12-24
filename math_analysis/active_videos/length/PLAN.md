# How long is a curve? The staircase and the diagonal (script, version 2)

The script of the video `ma_length`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_length.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was
done with each finding. Coordinates and sizes are decided in the build. Not seen by the owner yet.

`python -I math_analysis/active_videos/length/check_numbers.py` (about 1 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the big moves and the length.

**Working title:** «Որքա՞ն է կորի երկարությունը» (How long is a curve?). The catchier one, «Սանդուղքը, որն «ապացուցում» է, որ
արմատ երկուսը երկու է» (The staircase that "proves" that the root of two is two), gives away the answer of stop 1. No title
stands on the screen.

**After the video the student can:**

1. say why curves that come close to each other need not have lengths that come close, and what the staircase does wrong;
2. define the length of a curve by inscribed broken lines and say which condition a staircase on the arc never satisfies;
3. derive the length of a small piece, √(1 + slope²) times its width, and from it the integral;
4. tell the integral that measures the curve from the one that measures the staircase, and compute it.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 6.3 (printed pages 182-186): length by inscribed broken lines, theorem
3.1, formula (3.3) for a graph, second definition by the exact upper bound. The video works without the book.

## The thread

One word runs through the video: **direction.** The staircase gets the place right and the direction never (`lens`). A chord takes
its direction from the curve (`slope`). And one false rule runs along with it: the staircase is what you get when you write
√(a² + b²) = a + b (`piece_ask`, `task_ask`, `task_check`).

## Colours

The curve and the diagonal INK, chords and inscribed broken lines BLUE, the staircase RED, the measuring arrows of a piece (Δx, Δy)
ORANGE. MUTED: axes, the square, ghosts of moved pieces, the error triangle. RED is the staircase and nothing else, so a wrong option
gets an INK cross and the right one an INK check.

## Fixed places on the screen

- **Plot,** left: the unit square; later the quarter circle in the same square, then the graph of the task.
- **The ruler of lengths,** a vertical number line from 1 to 2 right of the plot, with ticks at 1 and 2. Marks on it: the diagonal
  and the arc INK, the broken line BLUE, the staircase RED. The RED mark never moves, the BLUE one climbs.
- **The lens,** a circle at the place of the ruler; when it comes, the ruler goes. A small ring on the curve shows where it looks.
- **Panel,** far right: live numbers, formulas, question cards; the pause sign with its ring at the bottom of it, always the same spot.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_length -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | From one corner of a square we have to get to the opposite one. The side is one. Along the diagonal the way is the root of two, about one point four one. Along the sides it is two. Now let us turn more often: two steps, then four. The staircase comes closer and closer to the diagonal. And its length? | 1. At "one corner of a square" [մի գագաթից] the MUTED square with INK dots at (0, 0) and (1, 1).<br>2. At "The side is one" [Կողմը մեկ է] the 1 at two sides.<br>3. At "Along the diagonal" [Անկյունագծով] the INK diagonal is drawn, its number and its mark on the ruler.<br>4. At "Along the sides" [Կողմերով] a RED way along the bottom and up the right side, its mark at 2.<br>5. At "two steps" [երկու աստիճան] the RED way is replaced (cross-fade, no pieces in motion) by two steps, at "then four" [հետո չորս] by four, each with its n. The RED mark is gone.<br>6. At "closer and closer" [ավելի է մոտենում] a short INK arrow from a far corner to the diagonal; its lengths for n = 1, 2, 4 in a small column.<br>7. At "And its length" [Իսկ երկարությո՞ւնը] a question mark at the ruler. | `1`, `√2 ≈ 1,41`, `2`; distance: `0,71`, `0,35`, `0,18`; `n = 2`, `n = 4` |
| `stairs_ask` | Imagine one thousand and twenty-four steps: with the eye you can no longer tell this staircase from the diagonal. What happens to the length as the steps become more and more? First option: it tends to the root of two. Second: it stays exactly two. Third: it tends to some number between them. Pause and think. | 1. At "one thousand and twenty-four" [հազար քսանչորս] on the question card 'n = 4, 8, ..., 1024, ...'; the plot keeps the four steps with their own label.<br>2. At "What happens to the length" [Ի՞նչ է լինում] the question.<br>3. At "First option" [Առաջին տարբերակ] a) at the height of √2 on the ruler.<br>4. At "Second: it stays" [Երկրորդ՝ մնում] b) at the height of 2.<br>5. At "Third: it tends" [Երրորդ՝ ձգտում] c) at the open piece between the two. No RED mark on the ruler. The options exclude each other.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `n = 4`; `n = 1024`; `→ √2`, `= 2`, `√2 < L < 2` |
| `stairs_answer` | It stays exactly two. Let us move the corner of the staircase inside: we raise the horizontal piece and carry the vertical one to the left. The pieces are the same, only their places have changed, so the length is the same too. And there are twice as many steps. Let us do the same with every corner, again and again. Watch only the number. | **The high point.**<br>1. At "It stays exactly two" [Մնում է ճիշտ երկու] the check on b, the card leaves; back to one step, the RED mark at 2.<br>2. At "we raise the horizontal piece" [հորիզոնական կտորը բարձրացնենք] the right half of the bottom side glides up by 1/2, a MUTED ghost stays; at "carry the vertical one" [ուղղաձիգը տանենք ձախ] the lower half of the right side glides left by 1/2. The live number on the panel is 'all pieces together', so it is true also while the way is broken up.<br>3. At "The pieces are the same" [Կտորները նույնն են] the four pieces with their lengths.<br>4. At "twice as many" [կրկնակի շատ] the way is whole again, only now n goes from 1 to 2.<br>5. At "every corner" [ամեն անկյան հետ] both corners at once, n = 4, then 8.<br>6. At "Watch only the number" [Հետևեք միայն թվին] a frame around the live number; n = 16, 32, 64, 128, 256, 512, 1024. The RED line becomes the diagonal for the eye, the number and the RED mark do not move. **6 s of silence belong to this beat; the last 1,5 s of them stand still.** | `n = 1`, `n = 2`, `n = 4`, `n = 8`, `n = 16`, `n = 32`, `n = 64`, `n = 128`, `n = 256`, `n = 512`, `n = 1024`; `2,000`; `1/2 + 1/2 + 1/2 + 1/2 = 2` |
| `paradox` | The eye already sees a diagonal, but the number is still two. So the root of two is two? Of course not. The staircases really do tend to the diagonal: the distance tends to zero. But we silently assumed that the lengths come close to each other too. That was wrong. | 1. At "The eye already sees" [Աչքն արդեն] the RED line pulses once; 'length of the staircase' = 2.<br>2. At "the root of two is two" [արմատ երկուսը երկո՞ւ է] in large signs `√2 = 2` with a question mark; at "Of course not" [Իհարկե՝ ոչ] an INK cross.<br>3. At "really do tend" [իրոք ձգտում են] line 1, 'the staircases tend to the diagonal', with a check; at "the distance tends" [հեռավորությունը ձգտում է] the greatest distance and its limit.<br>4. At "we silently assumed" [լռելյայն ենթադրեցինք] line 2, 'the lengths too', an arrow from line 1 to line 2.<br>5. At "That was wrong" [Դա սխալ էր] an INK cross on the arrow and on line 2. | `√2 = 2`; `1/(n√2) → 0`; `n = 1024`: `≈ 0,0007` |
| `lens` | Let us look at the staircase through a magnifying glass. The step goes to the right, then up, but it never goes in the direction of the diagonal. That is why it is the root of two times longer than the corresponding piece of the diagonal, however much we refine. | 1. At "through a magnifying glass" [խոշորացույցով] the lens comes at the place of the ruler, a small ring on the diagonal; back to four steps; in the lens one of them with its leg 1/n and its piece of the diagonal.<br>2. At "to the right, then up" [աջ, հետո վեր] two RED arrow heads run along the legs, at "the direction of the diagonal" [անկյունագծի ուղղությամբ] an INK one along the diagonal.<br>3. At "the root of two times" [արմատ երկու անգամ] on the panel the two lengths and their ratio, n cancels.<br>4. At "however much we refine" [որքան էլ մանրացնենք] n runs from 4 to 1024: in the plot the corners move inside and the ring shrinks, the picture in the lens does not change. | `1/n`; `2/n : √2/n = √2`; `n = 4`, `n = 1024` |
| `arc` | Now let us take a real curve, a quarter of a circle of radius one. All the steps together go one unit to the right and one unit down, so the length of the staircase is again two. The length of the arc we know from school: pi over two, about one point five seven. | 1. At "a real curve" [իսկական կոր] the lens and the diagonal leave, the INK arc from (0, 1) to (1, 0); a RED staircase of four steps above it, each step first right, then down.<br>2. At "one unit to the right" [մեկ միավոր աջ] all horizontal pieces drop onto the lower side and fill it; at "one unit down" [մեկ միավոր ներքև] all vertical ones glide onto the left side and fill it. 1,2 s each, all four together. Ghosts stay.<br>3. At "is again two" [դարձյալ երկու է] the sum, the RED mark at 2 on the ruler.<br>4. At "we know from school" [դպրոցից գիտենք] a quarter of the whole circle's length, the INK mark of the arc on the ruler. | `1 + 1 = 2`; `2π/4 = π/2`; `π/2 ≈ 1,57` |
| `rule_ask` | The staircase is a broken line, but not every broken line can measure a curve. Which condition will our staircase never satisfy, however much we refine it? First: all pieces are shorter than one thousandth. Second: the distance from the curve is less than one thousandth. Third: all vertices are on the curve. Pause and think. | 1. At "is a broken line" [բեկյալ է] the four steps on the arc again; every vertex gets a dot, **all dots alike** (INK, hollow).<br>2. At "Which condition" [Ո՞ր պայմանին] the question, about our staircase on this arc.<br>3. At "First: all pieces" [Առաջին՝ բոլոր] a), at "Second: the distance" [Երկրորդ՝ կորից] b), at "Third: all vertices" [Երրորդ՝ բոլոր] c). The picture does not move, no vertex is marked.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | a), b): `0,001` |
| `rule_answer` | The third. With two thousand and forty-eight steps the first two conditions already hold, but the length is again two. And every second vertex is always off the curve. Let us remove these vertices and join the others in order. In place of each step one chord is left. | 1. At "The third" [Երրորդին] the check on c.<br>2. At "two thousand and forty-eight" [Երկու հազար քառասունութ] the staircase on the arc is refined, corners inside, n = 8 ... 2048; at "the first two conditions" [առաջին երկու պայմանն] the longest piece beside a), the greatest distance beside b), both below 0,001; at "the length is again two" [երկարությունը դարձյալ երկու է] the 2.<br>3. At "every second vertex" [ամեն երկրորդ գագաթը] back to four steps: the four outer dots are RED and pulse, the five on the arc are BLUE.<br>4. At "Let us remove" [Հեռացնենք] the RED dots vanish; at "join the others" [մնացածները հերթով] the two legs of each step give way to the BLUE hypotenuse, from left to right, 0,6 s each.<br>5. At "one chord is left" [մնաց մեկ լար] 'chord'. | n = 2048: `≈ 0,0008 < 0,001`, `≈ 0,0004 < 0,001`; `2` |
| `grow` | This is an inscribed broken line. Let us begin with one chord: the root of two. Let us add one more vertex on the arc. Instead of one side of the triangle we go along the other two, so the way becomes longer. Two chords, four, eight. The length grows, but it does not reach two, because every chord is shorter than its step. | 1. At "inscribed broken line" [ներգծած բեկյալ] the name with its conditions: 'vertices on the curve, in order, from end to end'.<br>2. At "one chord" [մեկ լարից] one BLUE chord from A to B, its number and its mark on the ruler.<br>3. At "one more vertex" [ևս մեկ գագաթ] the point M on the arc; at "Instead of one side" [Եռանկյան մեկ կողմի փոխարեն] the chord AB becomes a ghost, the middle of the BLUE line is pulled out to M, the live length climbs; the inequality.<br>4. At "Two chords, four" [Երկու լար, չորս] the numbers for two, four and eight chords in a column, each time the middles are pulled onto the arc, the BLUE mark climbs.<br>5. At "it does not reach two" [երկուսին չի հասնում] the 2 on the ruler; at "shorter than its step" [իր աստիճանից կարճ] one chord with its two RED legs a and b. | `√2 ≈ 1,4142`; `≈ 1,5307`; `≈ 1,5607`; `≈ 1,5683`; `AB < AM + MB`; `√(a² + b²) < a + b`; `2` |
| `definition` | If the exact upper bound of the lengths of all inscribed broken lines is finite, we say that the curve has a length, and it is exactly this bound. For our arc it is pi over two: every chord is shorter than its arc, but as we refine, the difference tends to zero. And any broken line inscribed in the diagonal has exactly the length root of two. | While the beat begins, the vertices of an inscribed line slide along the arc, its BLUE mark goes up and down and leaves a trace of all its lengths.<br>1. At "the exact upper bound" [ճշգրիտ վերին եզրը] the INK mark at the upper end of the trace, 'p: length of an inscribed broken line' and the condition; at "has a length" [կորն ունի երկարություն] these words, small under them 'rectifiable curve'; at "exactly this bound" [հենց այդ եզրն է] `l = sup p`, a frame around both lines.<br>2. At "For our arc" [Մեր աղեղի համար] the arc with an uneven broken line of four chords and its radii.<br>3. At "every chord is shorter" [ամեն լար իր աղեղից] the bound for ANY division: chord by chord with the angles.<br>4. At "as we refine" [մանրացնելիս] n equal chords, n = 4, 8, 16, 32, and their limit; the BLUE mark comes up to the INK one.<br>5. At "inscribed in the diagonal" [անկյունագծին ներգծած] the diagonal with four BLUE pieces of different lengths exactly on it, its mark at √2. | `sup p < +∞`, `l = sup p`; `p = Σ 2·sin(Δθ_i/2) < Σ Δθ_i = π/2`; `2n·sin(π/(4n)) → π/2`; `l = π/2`; diagonal: `p = √2`, `l = √2` |
| `piece_ask` | But how do we compute this bound? Let us put the magnifying glass on a small piece of the arc. Here the chord goes three thousandths to the right and four thousandths down. How long is the chord, and how much will the staircase count here? Pause and compute. | 1. At "how do we compute" [ինչպե՞ս հաշվել] the arc alone.<br>2. At "the magnifying glass" [Խոշորացույցը] the lens on the point (0,8; 0,6): the arc as a broad pale band, straight for the eye, on it the thin BLUE chord with its two ends.<br>3. At "three thousandths to the right" [երեք հազարերորդական աջ] the ORANGE arrow Δx, at "four thousandths down" [չորս հազարերորդական ներքև] the ORANGE arrow Δy; along them the RED step.<br>4. At "How long is the chord" [Որքա՞ն է լարի] 'chord = ?' BLUE, at "how much will the staircase" [որքա՞ն կհաշվի] 'staircase = ?' RED.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `(0,8; 0,6)`; `Δx = 0,003`, `Δy = -0,004` |
| `piece_answer` | The chord is five thousandths, by the theorem of Pythagoras. The staircase adds three and four and gets seven. In the formula for the chord let us take the growth of x out from under the root. There one plus the square of the slope is left. Here the slope is minus four thirds, the root is five thirds. The product is again five thousandths. | 1. At "The chord is five" [Լարը հինգ] the BLUE line of the panel; at "The staircase adds" [Սանդուղքը գումարում է] the RED one.<br>2. At "In the formula for the chord" [Լարի բանաձևում] the RED line leaves; the general root of the squares; at "out from under the root" [հանենք արմատի տակից] Δx moves out, 'Δx > 0'.<br>3. At "the square of the slope" [թեքության քառակուսին] the fraction Δy/Δx pulses, 'slope of the chord'.<br>4. At "Here the slope is" [Այստեղ թեքությունը] the slope, at "the root is" [արմատը՝] the root with its value.<br>5. At "The product is" [Արտադրյալը] the product; the two results are framed. | `√(0,003² + 0,004²) = 0,005`; `0,003 + 0,004 = 0,007`; `√(Δx² + Δy²) = √(1 + (Δy/Δx)²)·Δx`; `Δy/Δx = -4/3`; `√(1 + 16/9) = 5/3`; `5/3 · 0,003 = 0,005` |
| `slope` | And where does the slope of the chord come from? By Lagrange's theorem it is the derivative at some point c between the ends of the chord. There the tangent is parallel to the chord. This is what the staircase lacked: the chord takes its direction from the curve itself. | 1. At "where does the slope" [որտեղի՞ց է] the fraction Δy/Δx with a question mark; the lens keeps the same chord with the same two ends.<br>2. At "By Lagrange's theorem" [Լագրանժի թեորեմով] the equality with the derivative and its conditions, small: 'f is continuous between the ends and has a derivative inside'.<br>3. At "between the ends" [ծայրերի միջև] c with its two bounds, its place on the x axis of the plot.<br>4. At "the tangent is parallel" [շոշափողը զուգահեռ է] in the plot, not in the lens, the long INK tangent at (c, f(c)); equal marks on it and on the chord in the lens.<br>5. At "what the staircase lacked" [ինչ էր պակասում սանդուղքին] the RED legs in the lens light up; at "from the curve itself" [հենց կորից] they leave, chord and tangent pulse. | `Δy/Δx = f'(c)`; `x_1 < c < x_2`; `x_1 ≈ 0,7985`, `x_2 ≈ 0,8015`; `f(x) = √(1 - x²)`: `f'(0,8) = -4/3` |
| `integral` | Let us add up all the chords. We get a Riemann sum. If the derivative is continuous on the whole segment, then as we refine the division it tends to this integral. When we refine, no broken line becomes shorter, so the length of none of them is greater than the integral. It is exactly the exact upper bound, the length of the graph. | 1. At "add up all the chords" [Գումարենք բոլոր լարերը] another graph, smooth, over [a, b], not the arc; three BLUE chords P, the sum p.<br>2. At "a Riemann sum" [Ռիմանի գումար] on every part a small mark c_i.<br>3. At "the derivative is continuous" [ածանցյալն անընդհատ է] the condition.<br>4. At "as we refine" [տրոհումը մանրացնելիս] 6, 12, 24 chords, the middles are pulled onto the graph; the arrow from the sum to the integral, it is called I.<br>5. At "no broken line becomes shorter" [ոչ մի բեկյալ չի կարճանում] two short lines: P and its refinements P_k, then the limit; the line P itself comes back pale.<br>6. At "is greater than the integral" [ինտեգրալից մեծ չէ] what follows for every P.<br>7. At "the exact upper bound" [ճշգրիտ վերին եզրն է] `sup p = I`, framed with the integral: the length of the graph. **1,5 s of silence after the voice.** | `p = Σ √(1 + f'(c_i)²)·Δx_i`; `λ = max Δx_i → 0`; `I = ∫_a^b √(1 + f'(x)²) dx`; `p(P) ≤ p(P_k)`; `p(P_k) → I`; `p(P) ≤ I`; `l = sup p = I` |
| `slip_ask` | A student says: the error of one step tends to zero. For the area this is enough, so it is enough for the length too. The two errors of one step are on the screen. Multiply by the number of steps. Which total error is halved when we double n, and which does not change? Pause and compute. | 1. At "A student says" [Ուսանողն ասում է] the claim in one frame at the top, growing with the voice; the diagonal with four steps comes back.<br>2. At "For the area" [Մակերեսի համար] the columns under the RED staircase, the MUTED triangles that are missing.<br>3. At "The two errors" [Մեկ աստիճանի երկու] one step in the lens: the triangle between the step and the diagonal, the legs and the piece of the diagonal; two lines, area and length.<br>4. At "Multiply by the number" [Բազմապատկեք աստիճանների] two empty places after `n ·`.<br>5. At "Which total error" [Ո՞ր ընդհանուր] the question with 'n → 2n'.<br>6. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | area: `1/(2n²)`; length: `(2 - √2)/n` |
| `slip_answer` | The total error of the area is halved, and it tends to zero. But the error of the length does not change: for any n it is about zero point five nine. The error of one step becomes smaller, but the steps become more. What matters is their sum. | 1. At "The total error of the area" [Կկիսվի մակերեսի] the product; two bars stand up, the left one for the area.<br>2. At "But the error of the length" [Իսկ երկարության սխալանքը] the second product, n cancels; the right bar.<br>3. At "for any n" [ցանկացած էն-ի դեպքում], "The error of one step" [Մեկ աստիճանի սխալանքը] and "the steps become more" [աստիճաններն էլ են] n doubles from 4 to 8, 16, 32: the staircase is refined, the left bar halves each time, the right one stands; each bar carries its amount.<br>4. At "What matters is their sum" [Կարևորը դրանց գումարն է] in the claim 'enough' gets an INK cross. | `n · 1/(2n²) = 1/(2n)`; `n · (2 - √2)/n = 2 - √2 ≈ 0,59`; `n = 4`, `n = 8`, `n = 16`, `n = 32`; on the bar: `1/8`, `1/16`, `1/32`, `1/64` |
| `task_ask` | Now it is your turn. Let us take the function x times the root of x on the segment from zero to four thirds. Its derivative is on the screen. Of the two given functions the integral of one is the length of the curve, that of the other the length of the staircase. Which is the curve's? Pause and think. | 1. At "it is your turn" [ձեր հերթն է] the heading and new axes.<br>2. At "x times the root of x" [իքս անգամ արմատ իքս] the INK graph from (0, 0) to its end, the formula; at "from zero to four thirds" [զրոյից չորս երրորդ] the segment on the axis.<br>3. At "Its derivative" [Ածանցյալն էկրանին է] the derivative; near the graph one small piece, enlarged, with its ORANGE legs dx and f'(x) dx.<br>4. At "Of the two given functions" [Տրված երկու ֆունկցիայից] 1) and 2), both INK, side by side.<br>5. At "Which is the curve's" [Ո՞րն է կորինը] the question.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. Neither of the two numbers is shown. | `f(x) = x√x`; `0 ≤ x ≤ 4/3`; `f'(x) = (3/2)√x`; `1 + (3/2)√x`; `√(1 + (9/4)x)` |
| `task_answer` | The second. The chord is the hypotenuse, so under the root there is one plus the square of the derivative. The first adds the legs, to the right and up, so it measures the staircase. | 1. At "The second" [Երկրորդը] the check on 2), 'the curve'.<br>2. At "The chord is the hypotenuse" [Լարը ներքնաձիգն է] in the enlarged piece the BLUE hypotenuse; at "the square of the derivative" [ածանցյալի քառակուսին] the square of the derivative step by step.<br>3. At "The first adds the legs" [Իսկ առաջինը գումարում է] 1) turns RED together with the two legs, 'the staircase'. | `1 + ((3/2)√x)² = 1 + (9/4)x` |
| `task_number` | Let us compute the length of the curve. Let us take what stands under the root as a new variable: at the beginning of the segment it is one, at the end four. What remains is the integral of the root from one to four, multiplied by four ninths. We get fifty-six twenty-sevenths, about two point zero seven. | 1. At "Let us compute" [Հաշվենք կորի] the integral with its limits.<br>2. At "a new variable" [նոր փոփոխական] first screen: u and du; at "at the beginning" [հատվածի սկզբում] the two new bounds. It is held.<br>3. At "What remains is" [Մնում է արմատի] second screen: the integral in u and its antiderivative with the two bounds.<br>4. At "We get fifty-six" [Ստանում ենք] the value; at "about two point zero seven" [մոտ երկու ամբողջ յոթ] the rounded number in a frame. **1 s of silence after the voice.** | `l = ∫_0^(4/3) √(1 + (9/4)x) dx`; `u = 1 + (9/4)x`, `dx = (4/9) du`; `x = 0: u = 1`, `x = 4/3: u = 4`; `l = (4/9)∫_1^4 √u du = (8/27)·u√u, u from 1 to 4`; `(8/27)(8 - 1) = 56/27`; `56/27 ≈ 2,07` |
| `task_check` | Let us check with the picture. The chord that joins the ends is about two point zero four, the curve is a little longer. And the integral of the first function is exactly the length of the staircase, about two point eight seven. The root of a sum is not the sum of the roots, just as the chord is not its step. | 1. At "The chord that joins" [Ծայրերը միացնող լարը] the BLUE chord between the ends, **above** the graph, a ruler from 2 to 3 with its mark; at "a little longer" [մի քիչ երկար է] the INK mark just above it.<br>2. At "the integral of the first" [առաջին ֆունկցիայի ինտեգրալը] a RED staircase on the graph; its horizontal pieces drop onto the axis, the vertical ones onto the right side; the integral with its value.<br>3. At "about two point eight seven" [մոտ երկու ամբողջ ութսունյոթ] the RED mark far above the other two.<br>4. At "The root of a sum" [Գումարի արմատն] the inequality of `grow`, at "the chord is not its step" [լարն իր աստիճանը չէ] one BLUE chord with its two RED legs beside it. | `√(112/27) ≈ 2,04`; `2,04 < 2,07 < 2,87`; `∫_0^(4/3) (1 + (3/2)√x) dx = 4/3 + f(4/3) ≈ 2,87`; `√(a² + b²) < a + b` |
| `takeaway` | Let us sum up. Curves close to each other can have very different lengths. The length of a curve is the exact upper bound of the lengths of the inscribed broken lines, if it is finite. And if the derivative is continuous on the segment, we compute the length of the graph with an integral. | The takeaway card (below), each line with a small picture at its left.<br>1. At "Curves close to each other" [Իրար մոտ կորերը] line 1, picture: the staircase on the diagonal, RED 2 and INK √2.<br>2. At "The length of a curve" [Կորի երկարությունը ներգծած] line 2: three chords in the arc, 'in order, from end to end'; `sup p < +∞` stands directly above `l = sup p`.<br>3. At "the derivative is continuous" [ածանցյալն անընդհատ է] line 3: the condition with 'this is enough', then the formula. | `2`, `√2`; `sup p < +∞`; `l = sup p`; `l = ∫_a^b √(1 + f'(x)²) dx` |
| `closing` | A question to think about at home, write the answer in the comments. Here is a function, its formula is on the screen. It is continuous on the segment from zero to one, and its graph stays between two straight lines. Does this curve have a length? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame, readable** (letters of size 20 or more); at the right the open question.<br>2. At "Here is a function" [Ահա ֆունկցիա] the formula in two lines.<br>3. At "It is continuous" [Այն անընդհատ է] the graph is drawn from x = 1 to the left, down to about x = 0,02, then a filled origin; no solid wedge.<br>4. At "between two straight lines" [երկու ուղղի միջև] the two MUTED lines y = x and y = -x.<br>5. At "have a length" [ունի՞ երկարություն] the question in words, 'write the answer in the comments' and the credit line; 2 s of silence. No chords, no numbers for lengths, no ruler. | `f(x) = x·sin(π/(2x)), 0 < x ≤ 1`; `f(0) = 0`; `-x ≤ f(x) ≤ x` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute, with holds and 0,35 s after each beat. "Used": where the answer is needed next.

**The pause itself, the same in the whole series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on
the screen.

<!-- stops:ma_length -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `stairs_ask` | 50 | 6 | **predicts** what the length does when the staircase becomes finer | a) it tends to √2: what looks the same in the end should be equally long; close in place says nothing about length. c) in between: "it goes down slowly"; the sum of the horizontal pieces is 1 and of the vertical ones 1, at any n | `stairs_answer`, `paradox`: with 2 the conclusion √2 = 2 must be faced |
| 2 | `rule_ask` | 117 | 7 | **chooses the condition** that our staircase never satisfies, by imagining it finer and finer | a) short pieces: judged by the four coarse steps in the picture; with 2048 steps no piece is longer than ≈ 0,0008. b) close: the mistake of stop 1 once more; ≈ 0,0004, and the length is still 2 | `rule_answer`: removing the vertices that fail makes the chords; `definition` |
| 3 | `piece_ask` | 92 | 7 | **computes** the chord and the step of one small piece | 0,007 for the chord: √(a² + b²) = a + b, the most common mistake with roots, and exactly what the staircase does. 0,000025: the root forgotten. 0,05: a decimal place lost | `piece_answer`: 5/3 · 0,003 must give the same number |
| 4 | `slip_ask` | 96 | 8 | **finds the slip:** multiplies two errors by the number of steps and compares what doubling n does to them | both are halved, because each single one becomes smaller: the number of steps is forgotten. Neither changes: n is cancelled against n² | `slip_answer`: the two bars; why "the error of one step tends to 0" is not enough |
| 5 | `task_ask` | 41 | 8 | **final task:** says which of two functions measures the curve and which the staircase | the first: √(1 + f'²) read as 1 + f', the root taken from each summand; that is the step, not the chord. "Both, they are the same": the same mistake | `task_number` integrates the second, `task_check` the first |

Stop 5 comes 41 s after stop 4: both belong to the last part, and the task needs nothing new.

## Takeaway card

1. curves close to each other can have very different lengths (the staircase: 2 and √2);
2. inscribed broken lines: vertices on the curve, in order, from end to end; if sup p < +∞, then l = sup p;
3. f' continuous on [a, b] (this is enough): the length of the graph is the integral of √(1 + f'(x)²).

It stays, small but readable, beside the open question on the last frame.

## Final task (`task_ask` to `task_check`)

x√x on [0, 4/3]. The derivative is given (it is looked up), and two functions stand side by side: 1 + (3/2)√x and √(1 + (9/4)x). The
student decides which one adds the legs and which one is the hypotenuse; the small enlarged piece with dx and f'(x) dx is all that is
needed. Then the video integrates the curve's function with u = 1 + (9/4)x, from 1 to 4: 56/27 ≈ 2,07. The other one gives the
staircase to the last digit, because ∫(1 + f') dx = Δx + Δy for an increasing function: ≈ 2,87. The length lies between the
chord (≈ 2,04) and the staircase.

## Closing question (not answered in the video)

x·sin(π/(2x)), 0 at 0, on [0, 1]. The answer is in `BRIEF.md` for us; it is never shown or said. «ունի երկարություն» has an exact
meaning since `definition`: the exact upper bound is finite.

## Rigour, for the build

- **The staircases do tend to the diagonal.** Never say or show that they do not: the greatest distance is 1/(n√2). What does not
  follow is the statement about the lengths. In `paradox` the cross stands on the arrow and on line 2, line 1 keeps its check.
- **Moving a corner inside** is a motion of two pieces that keep their length; the way is broken up while they move, so the live number
  is called 'all pieces together' and n changes only when the way is whole again. Do not morph the polygon (its drawn length
  would shrink on the way) and do not fold it over.
- **Every second vertex:** a staircase of n steps has n + 1 vertices on the curve and n outside. The four steps on the arc stand
  over equal angles, so that the chords of `rule_answer` are the four chords of `grow` (≈ 1,5607). With n = 2048 the longest leg is
  sin(π/4096) ≈ 0,0008 and the greatest distance ≈ 0,0004.
- **Stop 2 speaks about our staircase on this arc,** not about every staircase: a staircase can itself be the curve.
- **Inscribed** means: vertices on the curve, in the order of the curve, the first and the last at its ends. All of it on the screen in
  `grow` and on the card; without the order the bound would be infinite for every curve.
- **π/2 is the exact upper bound for the arc:** for any division by angles Δθ_i the chord is 2·sin(Δθ_i/2) < Δθ_i, so p < π/2; n equal
  chords give 2n·sin(π/(4n)) → π/2, so no smaller bound exists.
- **sup p = I for a graph with continuous f'.** Take any inscribed line P and refinements P_k of it with λ → 0. By the triangle
  inequality p(P) ≤ p(P_k), and p(P_k) → I because they are Riemann sums. So p(P) ≤ I for every P, and the lengths come as close to I
  as we like: I is the exact upper bound. "≤", not "<": on a straight piece a new vertex changes nothing.
- **The arc is not the example for the formula.** f(x) = √(1 - x²) has a vertical tangent at x = 1, f' is not continuous on [0, 1].
  The small piece around 0,8 is fine; `integral` shows another graph. If somebody asks: the book takes the arc with a parameter.
- **c = 0,8 exactly:** the ends of the chord are t·(0,8; 0,6) -/+ h·(0,6; -0,8) with h = 0,0025 and t² + h² = 1. Both lie on the circle,
  Δx = 2h · 0,6 = 0,003, Δy = -2h · 0,8 = -0,004, and the radius at (0,8; 0,6) is perpendicular to the chord. c is a value of x; the
  tangent touches at (c, f(c)). In general c is somewhere inside, not in the middle.
- **The gap between chord and arc cannot be seen in the lens** (3 · 10^-6 for a chord of 5 · 10^-3), so it is not drawn larger than it is:
  the arc is a broad pale band with the thin chord on it, and the tangent stands in the plot, where it can be long.
- **Δx > 0** stands beside the line where Δx leaves the root.
- **`slip_ask`:** the staircase of the diagonal lies under it, so its columns are the lower sum; the area under it is 1/2 - 1/(2n).
- **The chord of x√x lies above the graph** (convex). Shorter does not mean lower: the ruler compares the lengths.

## Settled in the code

`animations/scenes/ma_length_narrated.py`, drawing layer `ma_length_stage.py`; where the picture differs from the table or says more:

- **A cross-fade keeps the old n until its middle,** then the new one; in a refinement n changes when the way is whole again.
- **`stairs_ask`:** the question stands over the whole width, the options lie at their heights along the ruler, c at a bracket between √2 and 2.
- **`lens`:** the beat starts with four steps, not with 1024; at "however much we refine" n runs up to 1024. The lens picture is one still object.
- **`definition`:** three sliding vertices between the fixed ends, five divisions one after another (their lengths are 1,4771 to 1,5607); the last one serves for the angles Δθ_i.
- **`piece_answer`:** the result 0,005 moves to the top before the general formula comes, so that the two equal results stand above and below it.
- **`slip_answer`:** both bars have one scale; the left one is at every moment the grey area in the plot, also while the legs move.
- **`task_ask`:** the enlarged piece shows dx and f'(x) dx and no hypotenuse; it comes only with the answer.
- **The card** is drawn once with letters of size 22 and shown 1,32 times larger in `takeaway`; at the end it has its own size.

## Words on screen (Armenian)

They stand together at the top of `animations/scenes/ma_length_narrated.py` (the dictionary `W`).

## Length

22 beats, 5697 characters, 8:55 with 46.5 s of pauses and holds and 7.7 s after the beats. That is 36 s in the five stops, 10,5 s of
holds (`stairs_answer` 6, `integral` 1,5, `task_number` 1, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710
characters a minute. The voiced cut settles it.

Cut from version 1 to make room: the comparison with the opening square and the sentence about place and direction in `lens`, the last
sentence of `arc`, the table for 10 and 100 steps and the general sentence about area and length in `slip_answer`, the sentence about
three halves in the task, "the staircase will not deceive us any more". `stairs_run` became the end of `stairs_answer`.

If the voiced cut runs over, the first things to go: the sentence about the tangent in `slope`, then the last one of `task_check`.

## Changed against the brief

1. **Stop 1 stands before the staircase becomes finer,** and the hook gives the length only for one step. In the brief the hook says
   "still 2" and the stop asks for it afterwards. The title "proves that √2 = 2" is off the screen for the same reason.
2. **A motion that shows why it stays 2:** the corner moves inside, two pieces keep their length and n doubles. The high point is this
   move repeated, not a cross-fade of pictures.
3. **Stop 2 is another one:** which condition does our staircase never satisfy? The brief asks for the lengths with one and with two
   chords. The second needs 2·√(2 - √2) ≈ 1,53, too much for seven seconds, and "a new corner makes the way longer" is guessed at
   once. The numbers are still shown, in `grow`. The answer of the new stop makes the chords: remove the vertices that fail.
4. **A computing stop at the small piece** (stop 3): 0,003 and 0,004 at the point (0,8; 0,6) of the arc, chord 0,005, step 0,007. The
   same numbers then test the formula √(1 + slope²)·Δx.
5. **Stop 4 computes the slip** instead of only naming it: 1/(2n) against 0,59. Five stops instead of four.
6. **The false root and the staircase are the same mistake,** 1 + f' instead of √(1 + f'²). It connects stop 3, the final task and the
   last sentence before the takeaway.
7. **The definition uses the exact upper bound** (the book's second definition). It makes "has a length" an exact phrase, and the closing
   question needs that. The limit comes with the integral.
