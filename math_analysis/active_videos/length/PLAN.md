# How long is a curve? The staircase and the diagonal (script, version 1)

The script of the video `ma_length`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_length.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`. Coordinates and sizes are decided in the build. Not seen by the owner yet.

`python -I math_analysis/active_videos/length/check_numbers.py` (about 1 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the big moves and the length.

**Working title:** «Որքա՞ն է կորի երկարությունը» (How long is a curve?). The catchier one, «Սանդուղքը, որն «ապացուցում» է, որ
արմատ երկուսը երկու է» (The staircase that "proves" that the root of two is two), gives away the answer of stop 1. No title
stands on the screen before `paradox`.

**After the video the student can:**

1. say why curves that come close to each other need not have lengths that come close, and what the staircase does wrong;
2. define the length of a curve by inscribed broken lines and say which condition no staircase satisfies;
3. derive the length of a small piece, √(1 + slope²) times its width, and from it the integral;
4. compute a length with the integral and check it against the chord and the staircase.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 6.3 (printed pages 182-186): length by inscribed broken lines, theorem
3.1, formula (3.3) for a graph, second definition by the exact upper bound. The video works without the book.

## The thread

One word runs through the video: **direction.** The staircase gets the place right and the direction never (`lens`). A chord takes
its direction from the curve (`slope`). An area does not ask for the direction (`slip_answer`). And one false rule runs along with
it: the staircase is what you get when you write √(a² + b²) = a + b (`piece_ask`, `task_check`).

## Colours

The curve and the diagonal INK, chords and inscribed broken lines BLUE, the staircase RED, the measuring arrows of a piece (Δx, Δy)
ORANGE. MUTED: axes, the square, ghosts of moved pieces. RED is the staircase and nothing else, so a wrong option gets an INK
cross and the right one an INK check.

## Fixed places on the screen

- **Plot,** left: the unit square; later the quarter circle in the same square, then the graph of the task.
- **The ruler of lengths,** a vertical number line from 1 to 2 right of the plot, with ticks at 1 and 2. Marks on it: the diagonal
  and the arc INK, the broken line BLUE, the staircase RED. It carries the video: the RED mark never moves, the BLUE one climbs.
- **Panel,** far right: the number of steps n and the live length in large digits; the question cards take its place.
- **One line at the bottom** for a condition or a definition, usually empty.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_length -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | From one corner of a square we have to get to the opposite one. The side is one. Along the diagonal the way is the root of two, about one point four one. Along the sides it is two. Now let us turn more often: two steps, then four. The staircase comes closer and closer to the diagonal. And its length? | 1. At "one corner of a square" [մի գագաթից] the MUTED square with INK dots at (0, 0) and (1, 1).<br>2. At "The side is one" [Կողմը մեկ է] the 1 at two sides.<br>3. At "Along the diagonal" [Անկյունագծով] the INK diagonal is drawn; its mark on the ruler.<br>4. At "Along the sides" [Կողմերով] a RED way along the bottom and up the right side, the number 2 beside it.<br>5. At "two steps" [երկու աստիճան] the RED way is replaced (cross-fade, no pieces in motion) by two steps, at "then four" [հետո չորս] by four. The 2 is gone.<br>6. At "closer and closer" [ավելի է մոտենում] a short INK arrow from a far corner to the diagonal with its length for n = 1, 2, 4.<br>7. At "And its length" [Իսկ երկարությո՞ւնը] a question mark at the ruler. | `1`, `√2 ≈ 1,41`, `2`; distance: `0,71`, `0,35`, `0,18` |
| `stairs_ask` | Imagine one thousand and twenty-four steps. With the eye you can no longer tell this staircase from the diagonal. How long is it? First option: almost the root of two. Second: exactly two. Third: some number between them. Pause and think. | 1. At "one thousand and twenty-four" [հազար քսանչորս] `n = 1024` on the panel; the plot keeps the four steps, the long staircase is not drawn.<br>2. At "How long is it" [Որքա՞ն է նրա] the question card; it is laid along the ruler.<br>3. At "First option" [Առաջին տարբերակ] a) at the height of √2.<br>4. At "Second: exactly" [Երկրորդ՝ ճիշտ] b) at the height of 2.<br>5. At "Third: some number" [Երրորդ՝ դրանց] c) between them. No RED mark on the ruler.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `n = 1024`; `√2`, `2` |
| `stairs_answer` | Exactly two. Let us move the corner of the staircase inside: we raise the horizontal piece and carry the vertical one to the left. The pieces are the same, only their places have changed, so the length is the same too. And there are twice as many steps. Let us do the same with every corner, again and again. | 1. At "Exactly two" [Ճիշտ երկու] the check on b, the card leaves; back to one step, the RED mark at 2.<br>2. At "we raise the horizontal piece" [հորիզոնական կտորը բարձրացնենք] the right half of the bottom side glides up by 1/2, a MUTED ghost stays; at "carry the vertical one" [ուղղաձիգը տանենք ձախ] the lower half of the right side glides left by 1/2. 1,4 s each. The pieces keep their length on the way, so the live number stands still all the time.<br>3. At "The pieces are the same" [Կտորները նույնն են] the four pieces pulse, each with its length.<br>4. At "twice as many" [կրկնակի շատ] n goes from 1 to 2.<br>5. At "every corner" [ամեն անկյան հետ] both corners at once, n = 4. | `n = 1`, `n = 2`, `n = 4`; `2,000`; `1/2 + 1/2 + 1/2 + 1/2 = 2` |
| `stairs_run` | Eight steps. Sixteen. Watch only the number. | **The high point.**<br>1. At "Eight steps" [Ութ աստիճան] n = 8, all corners move inside at once.<br>2. At "Sixteen" [Տասնվեց] n = 16.<br>3. At "Watch only the number" [Հետևեք միայն թվին] a thin frame around the live length; n = 32, 64, 128, 256, 512, 1024, one after another, 1 s down to 0,6 s each. The RED line becomes the diagonal for the eye, the number and the RED mark on the ruler do not move. **6 s of silence belong to this beat; the last 1,5 s of them stand still.** | `n = 8`, `n = 16`, `n = 32`, `n = 64`, `n = 128`, `n = 256`, `n = 512`, `n = 1024`; `2,000` |
| `paradox` | The eye already sees a diagonal, but the number is still two. So the root of two is two? Of course not. The staircases really do tend to the diagonal: even the farthest corner can be as close to it as we like. But we silently assumed that the lengths come close to each other too. That was wrong. | 1. At "The eye already sees" [Աչքն արդեն] the RED line and the live number pulse once.<br>2. At "the root of two is two" [արմատ երկուսը երկո՞ւ է] in large signs `√2 = 2` with a question mark; at "Of course not" [Իհարկե՝ ոչ] an INK cross.<br>3. At "really do tend" [իրոք ձգտում են] line 1, 'the staircases tend to the diagonal', with a check; at "the farthest corner" [ամենահեռու անկյունը] beside it the greatest distance and its limit.<br>4. At "we silently assumed" [լռելյայն ենթադրեցինք] line 2, 'the lengths tend to the length of the diagonal', an arrow with 'so' from line 1 to line 2.<br>5. At "That was wrong" [Դա սխալ էր] an INK cross on the arrow and on line 2. | `√2 = 2`; `1/(n√2) → 0`; `n = 1024`: `≈ 0,0007` |
| `lens` | Let us look at the staircase through a magnifying glass. It is the same right angle as at the beginning. The step goes to the right, then up, but it never goes in the direction of the diagonal. That is why it is always the root of two times longer than the corresponding piece of the diagonal. Refining corrects the place, but not the direction. | 1. At "through a magnifying glass" [խոշորացույցով] a round lens over the plot, one step of n = 1024 in it; the lens stays, n runs back to 64 and 4: the picture in the lens does not change, only the length of the leg beside it.<br>2. At "as at the beginning" [ինչ սկզբում] next to it, small, the square with the one step of the hook: the same shape.<br>3. At "to the right, then up" [աջ, հետո վեր] two RED arrows along the legs, at "the direction of the diagonal" [անկյունագծի ուղղությամբ] the INK arrow along the diagonal.<br>4. At "always the root of two times" [միշտ արմատ երկու անգամ] the two lengths and their ratio, n cancels.<br>5. At "Refining corrects" [Մանրացնելն ուղղում է] two words with a check and a cross: 'place', 'direction'. | legs: `1/4`, `1/64`, `1/1024`; `2/n : √2/n = √2` |
| `arc` | Now let us take a real curve, a quarter of a circle of radius one. All the steps together go one unit to the right and one unit down, so the length of the staircase is again two. The length of the arc we know from school: pi over two, about one point five seven. The staircase does not tell an arc from a straight line. | 1. At "a real curve" [իսկական կոր] the lens and the diagonal leave, the INK arc from (0, 1) to (1, 0) with its radius 1; a RED staircase of four steps above it, each step first right, then down.<br>2. At "one unit to the right" [մեկ միավոր աջ] all horizontal pieces drop onto the lower side and fill it; at "one unit down" [մեկ միավոր ներքև] all vertical ones glide onto the left side and fill it. 1,2 s each, all four together. Ghosts stay.<br>3. At "is again two" [դարձյալ երկու է] the sum, the RED mark at 2 pulses.<br>4. At "we know from school" [դպրոցից գիտենք] a quarter of the whole circle's length, the INK mark of the arc on the ruler.<br>5. At "does not tell an arc" [աղեղն ուղղից չի տարբերում] the diagonal in thin INK beside the arc; both have their own mark, one RED mark for both. | `1 + 1 = 2`; `2π/4 = π/2`; `π/2 ≈ 1,57` |
| `rule_ask` | The staircase is a broken line, but not every broken line can measure a curve. Which condition does no staircase satisfy, however fine it is? First: all pieces are shorter than one thousandth. Second: the distance from the curve is less than one thousandth. Third: all vertices are on the curve. Pause and think. | 1. At "is a broken line" [բեկյալ է] the four steps on the arc again; every vertex gets a dot, **all dots alike** (INK, hollow); 'broken line: made of segments'.<br>2. At "Which condition" [Ո՞ր պայմանին] the question card; at "however fine" [որքան էլ այն մանր] these words are framed: the four steps in the picture are only an example.<br>3. At "First: all pieces" [Առաջին՝ բոլոր] a), at "Second: the distance" [Երկրորդ՝ կորից] b), at "Third: all vertices" [Երրորդ՝ բոլոր] c). The picture does not move.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | a), b): `0,001` |
| `rule_answer` | The third. The one thousand and twenty-four steps on the diagonal satisfied the first two, but the length stayed two. And however much we refine the staircase, every second vertex of it is not on the curve. Let us remove these vertices and join the others in order. In place of each step one chord is left. | 1. At "The third" [Երրորդին] the check on c.<br>2. At "satisfied the first two" [բավարարում էր առաջին երկուսին] beside a) the length of one piece, beside b) the greatest distance, both below 0,001, with 'the diagonal, n = 1024'; at "the length stayed two" [երկարությունը մնաց երկու] the 2 for both. The card shrinks.<br>3. At "every second vertex" [ամեն երկրորդ գագաթը] the four outer dots turn RED and pulse, the five on the arc turn BLUE.<br>4. At "Let us remove" [Հեռացնենք] the RED dots vanish; at "join the others" [մնացածները հերթով] the two legs of each step are replaced by the BLUE hypotenuse, from left to right, 0,6 s each.<br>5. At "one chord is left" [մնաց մեկ լար] 'chord: joins two points of the curve'. | diagonal, n = 1024: a) `1/1024 < 0,001`; b) `1/(1024√2) ≈ 0,0007 < 0,001`; both: `2048 · 1/1024 = 2` |
| `grow` | This is an inscribed broken line. Let us begin with one chord: the root of two. Let us add one more vertex on the arc. Instead of one side of the triangle we go along the other two, so the way becomes longer. Two chords, four, eight. The length grows, but it does not reach two, because every chord is shorter than its step. | 1. At "inscribed broken line" [ներգծած բեկյալ] the name with its three conditions: 'vertices on the curve, in order, from end to end'.<br>2. At "one chord" [մեկ լարից] one BLUE chord from A to B, p on the ruler.<br>3. At "one more vertex" [ևս մեկ գագաթ] the point M on the arc; at "Instead of one side" [Եռանկյան մեկ կողմի փոխարեն] the chord AB becomes a ghost, AM and MB are drawn, the inequality.<br>4. At "Two chords, four" [Երկու լար, չորս] p for two, then four and eight chords (0,8 s each), the BLUE mark climbs; the four numbers stay in a column.<br>5. At "it does not reach two" [երկուսին չի հասնում] the RED mark at 2 pulses; at "shorter than its step" [իր աստիճանից կարճ] one chord with its two RED legs a and b. | `√2 ≈ 1,4142`; `≈ 1,5307`; `≈ 1,5607`; `≈ 1,5683`; `AB < AM + MB`; `√(a² + b²) < a + b`; `2` |
| `definition` | Let us take the lengths of all inscribed broken lines. If their exact upper bound is finite, we say that the curve has a length, and it is exactly this bound. For our arc it is pi over two. And any broken line inscribed in the diagonal has exactly the length root of two. The staircase will not deceive us any more. | 1. At "the lengths of all" [բոլոր ներգծած] many BLUE marks on the ruler, 'p: length of an inscribed broken line'.<br>2. At "their exact upper bound" [դրանց ճշգրիտ վերին եզրը] the bound as a line above them; the definition in one frame at the bottom, 'the curve has a length' and, small, 'rectifiable curve'.<br>3. At "exactly this bound" [հենց այդ եզրն է] `l = sup p` in the frame.<br>4. At "For our arc" [Մեր աղեղի համար] the BLUE marks press against the INK mark of the arc from below; the length with n equal chords and its limit.<br>5. At "inscribed in the diagonal" [անկյունագծին ներգծած] the diagonal with four BLUE pieces of different lengths exactly on it, one mark at √2.<br>6. At "will not deceive us" [այլևս մեզ չի խաբի] the RED mark at 2 fades out. | `sup p < +∞`, `l = sup p`; `2n·sin(π/(4n)) → π/2`; diagonal: `p = √2`, `l = √2` |
| `piece_ask` | But how do we compute this bound? Let us put the magnifying glass on a small piece of the arc. Here the chord goes three thousandths to the right and four thousandths down. How long is the chord, and how much will the staircase count here? Pause and compute. | 1. At "how do we compute" [ինչպե՞ս հաշվել] the arc alone, a question mark at `l`.<br>2. At "the magnifying glass" [Խոշորացույցը] the lens on the point (0,8; 0,6); in it the arc is straight for the eye, the BLUE chord lies on it.<br>3. At "three thousandths to the right" [երեք հազարերորդական աջ] the ORANGE arrow Δx, at "four thousandths down" [չորս հազարերորդական ներքև] the ORANGE arrow Δy; along them the RED step.<br>4. At "How long is the chord" [Որքա՞ն է լարի] 'chord = ?' BLUE, at "how much will the staircase" [որքա՞ն կհաշվի] 'staircase = ?' RED.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `(0,8; 0,6)`; `Δx = 0,003`, `Δy = -0,004` |
| `piece_answer` | The chord is five thousandths, by the theorem of Pythagoras. The staircase adds three and four and gets seven. In the formula for the chord let us take the growth of x out from under the root. There one plus the square of the slope is left. Here the slope is minus four thirds, the root is five thirds. Let us multiply by three thousandths, and again we get five thousandths. | 1. At "The chord is five" [Լարը հինգ] the BLUE line of the panel; at "The staircase adds" [Սանդուղքը գումարում է] the RED one.<br>2. At "In the formula for the chord" [Լարի բանաձևում] the RED line leaves; the general root of the squares; at "out from under the root" [հանենք արմատի տակից] Δx moves out in front, 'Δx > 0'.<br>3. At "the square of the slope" [թեքության քառակուսին] the fraction Δy/Δx pulses, 'slope of the chord'.<br>4. At "Here the slope is" [Այստեղ թեքությունը] the slope, at "the root is" [արմատը՝] the root with its value.<br>5. At "Let us multiply" [Բազմապատկենք] the product; it stands under the first result, both are framed. | `√(0,003² + 0,004²) = 0,005`; `0,003 + 0,004 = 0,007`; `√(Δx² + Δy²) = √(1 + (Δy/Δx)²)·Δx`; `Δy/Δx = -4/3`; `√(1 + 16/9) = 5/3`; `5/3 · 0,003 = 0,005` |
| `slope` | And where does the slope of the chord come from? By Lagrange's theorem it is the derivative at some point c of this piece. There the tangent is parallel to the chord. This is what the staircase lacked: the chord takes its direction from the curve itself. | 1. At "where does the slope" [որտեղի՞ց է] the fraction Δy/Δx with a question mark.<br>2. At "By Lagrange's theorem" [Լագրանժի թեորեմով] the equality with the derivative, 'c is inside the piece'; the arc now visibly curved: the lens has moved back to a larger piece with the same middle.<br>3. At "the tangent is parallel" [շոշափողը զուգահեռ է] the INK tangent at c, parallel to the BLUE chord, equal small marks on both; for the arc this c is 0,8.<br>4. At "what the staircase lacked" [ինչ էր պակասում սանդուղքին] the RED legs of the step appear once more, their two directions are the axes; at "from the curve itself" [հենց կորից] they leave and the chord and the tangent pulse. | `Δy/Δx = f'(c)`; `f(x) = √(1 - x²)`: `f'(0,8) = -4/3` |
| `integral` | Let us add up all the chords. We get a Riemann sum. If the derivative is continuous on the whole segment, then as we refine the division these sums tend to an integral. This is the length of the graph. And we integrate the root under which there is one plus the square of the derivative. | 1. At "add up all the chords" [Գումարենք բոլոր լարերը] another graph, smooth, over [a, b], not the arc; six BLUE chords, the sum p.<br>2. At "a Riemann sum" [Ռիմանի գումար] the frame around the sum, on every part a small mark c_i.<br>3. At "the derivative is continuous" [ածանցյալն անընդհատ է] the condition at the bottom, on [a, b].<br>4. At "as we refine" [տրոհումը մանրացնելիս] 12, 24, 48 chords, the arrow to the integral under the sum; small beside it 'a new vertex makes p only longer, so p never passes l'.<br>5. At "the length of the graph" [գրաֆիկի երկարությունն է] the formula in a frame.<br>6. At "under which there is" [որի տակ] the root lights up. **1,5 s of silence after the voice.** | `p = Σ √(1 + f'(c_i)²)·Δx_i`; `λ = max Δx_i → 0`; `l = ∫_a^b √(1 + f'(x)²) dx`; `p ≤ l` |
| `slip_ask` | A student says: the error of a step tends to zero, and with the staircase the area comes out right, so the length must come out right too. Let us check it on the diagonal, with n steps. The two errors of one step are on the screen. Multiply each by the number of steps. Pause and compute. | 1. At "A student says" [Ուսանողն ասում է] a speech frame with the claim in two lines; at "the area comes out right" [մակերեսը սանդուղքով] in the plot the columns under the RED staircase, under the diagonal.<br>2. At "so the length" [ուրեմն երկարությունն էլ] the word 'so' between the lines pulses; heading 'Where is the slip?'.<br>3. At "on the diagonal" [անկյունագծի վրա] n steps, one step enlarged: the small triangle between the step and the diagonal is shaded (MUTED), beside it the step and its piece of the diagonal.<br>4. At "The two errors" [Մեկ աստիճանի երկու] two lines, area and length.<br>5. At "Multiply each" [Յուրաքանչյուրը բազմապատկեք] two empty places `n · ... = ?`.<br>6. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | area: `1/(2n²)`; length: `(2 - √2)/n ≈ 0,59/n` |
| `slip_answer` | The whole error of the area is one over two n, and it tends to zero. The error of the length is the same for any n, about zero point five nine. The error of one step becomes smaller, but the steps become more. For the area it is enough to be close, for the length the direction matters too. | 1. At "The whole error of the area" [Մակերեսի ամբողջ] the product with its limit.<br>2. At "The error of the length" [Իսկ երկարության սխալանքը] the second product, n cancels.<br>3. At "The error of one step" [Մեկ աստիճանի սխալանքը] a small table for 10 and 100 steps: one step, all steps, for both.<br>4. At "the steps become more" [աստիճաններն էլ են շատանում] the last column pulses: one number falls, the other stands; an INK cross on 'so' in the speech frame.<br>5. At "it is enough to be close" [մոտ լինելը բավական է] 'area: place', at "the direction matters too" [կարևոր է նաև ուղղությունը] 'length: place and direction'. | `n · 1/(2n²) = 1/(2n) → 0`; `n · (2 - √2)/n = 2 - √2 ≈ 0,59`; n = 10: `0,005`, `0,05`, `≈ 0,059`, `≈ 0,59`; n = 100: `0,00005`, `0,005`, `≈ 0,0059`, `≈ 0,59` |
| `task_ask` | Now it is your turn. Let us take the function x times the root of x on the segment from zero to four thirds. Its derivative is on the screen. What stands under the root in the integral for the length? Simplify this expression. Pause and compute. | 1. At "it is your turn" [ձեր հերթն է] the task card and new axes.<br>2. At "x times the root of x" [իքս անգամ արմատ իքս] the INK graph from (0, 0) to its end, the formula in both forms; at "from zero to four thirds" [զրոյից չորս երրորդ] the segment on the axis.<br>3. At "Its derivative" [Ածանցյալն էկրանին է] the derivative, 'continuous on the segment'.<br>4. At "What stands under the root" [ի՞նչ է գրված արմատի տակ] the general formula of `integral`, below it the integral with its limits and an empty box under the root.<br>5. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. | `f(x) = x√x = x^(3/2)`; `0 ≤ x ≤ 4/3`; `f'(x) = (3/2)√x`; `l = ∫_a^b √(1 + f'(x)²) dx`; `l = ∫_0^(4/3) √( ? ) dx` |
| `task_answer` | One plus nine quarters x. If you got three halves in place of nine quarters, you forgot to square the coefficient. At the beginning of the segment there is one under the root, at the end four. The integral is fifty-six twenty-sevenths, about two point zero seven. | 1. At "One plus nine quarters" [Մեկ գումարած ինը քառորդ] the expression falls into the box.<br>2. At "three halves in place" [երեք երկրորդ] the square of the derivative step by step, the coefficient pulses.<br>3. At "At the beginning" [Հատվածի սկզբում] the substitution u with its two ends, on the graph the two end points.<br>4. At "The integral is" [Ինտեգրալը հիսունվեց] the integral in u, then its value.<br>5. At "about two point zero seven" [մոտ երկու ամբողջ յոթ] the rounded number in a frame. **1,5 s of silence after the voice.** | `((3/2)√x)² = (9/4)x`; `1 + (9/4)x`; `u = 1 + (9/4)x`, `dx = (4/9) du`; `x = 0: u = 1`, `x = 4/3: u = 4`; `(4/9)∫_1^4 √u du = (8/27)(8 - 1) = 56/27`; `56/27 ≈ 2,07` |
| `task_check` | Let us check with the picture. The chord that joins the ends is about two point zero four, the curve is a little longer. And if we took the root of each summand separately, we would get just the length of the staircase, about two point eight seven. The root of a sum is not the sum of the roots, just as the chord is not its step. | 1. At "The chord that joins" [Ծայրերը միացնող լարը] the BLUE chord under the graph, a ruler from 2 to 3 with its mark; at "a little longer" [մի քիչ երկար է] the INK mark just above it.<br>2. At "of each summand separately" [ամեն գումարելիից առանձին] the false root with an INK cross and its integral.<br>3. At "just the length of the staircase" [հենց սանդուղքի երկարությունը] a RED staircase on the graph; its horizontal pieces drop onto the axis, the vertical ones onto the right side: 4/3 and f(4/3). The RED mark far above the other two.<br>4. At "The root of a sum" [Գումարի արմատն] the inequality of `grow`, at "the chord is not its step" [լարն իր աստիճանը չէ] one BLUE chord with its two RED legs beside it. | `√(112/27) ≈ 2,04`; `2,04 < 2,07 < 2,87`; `∫_0^(4/3) (1 + (3/2)√x) dx = 4/3 + f(4/3) ≈ 2,87`; `√(a² + b²) < a + b` |
| `takeaway` | Let us sum up. Curves close to each other can have very different lengths. We measure the length with inscribed broken lines: all vertices are on the curve. And if the derivative is continuous on the segment, we compute the length of the graph with an integral. | The takeaway card (below), each line with a small picture at its left.<br>1. At "Curves close to each other" [Իրար մոտ կորերը] line 1, picture: the staircase on the diagonal, RED 2 and INK √2.<br>2. At "inscribed broken lines" [ներգծած բեկյալներով] line 2, framed; picture: three chords in the arc.<br>3. At "the derivative is continuous" [ածանցյալն անընդհատ է] line 3 with its condition first, then the formula. | `2`, `√2`; `l = sup p`; `l = ∫_a^b √(1 + f'(x)²) dx` |
| `closing` | A question to think about at home, write the answer in the comments. Here is a function, its formula is on the screen. It is continuous on the segment from zero to one, and its graph stays between two straight lines. Does this curve have a length? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**; at the right the open question with its own axes.<br>2. At "Here is a function" [Ահա ֆունկցիա] the formula in two lines.<br>3. At "It is continuous" [Այն անընդհատ է] the graph is drawn from x = 1 to the left, 3 s, down to about x = 0,02, then three dots and the filled origin; no solid wedge.<br>4. At "between two straight lines" [երկու ուղղի միջև] the two MUTED lines y = x and y = -x.<br>5. At "have a length" [ունի՞ երկարություն] the question in words, 'write the answer in the comments' and the credit line; 2 s of silence. No chords, no numbers for lengths, no ruler, nothing that answers. | `f(x) = x·sin(π/(2x)), 0 < x ≤ 1`; `f(0) = 0`; `-x ≤ f(x) ≤ x` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute, with holds and 0,35 s after each beat. "Used": where the answer is needed next.

**The pause itself, the same in the whole series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on
the screen.

<!-- stops:ma_length -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `stairs_ask` | 44 | 6 | **predicts** the length of a staircase that the eye takes for the diagonal | a) almost √2: what looks the same should be equally long; that is the whole point, close in place says nothing about length. c) in between: "it goes down slowly"; the sum of the horizontal pieces is 1 and of the vertical ones 1, at any n | `stairs_run`, `paradox`: with 2 the conclusion √2 = 2 must be faced |
| 2 | `rule_ask` | 130 | 7 | **chooses the condition** that no staircase satisfies, by testing each one on a fine one | a) short pieces: "finer is more exact", or judged by the four coarse steps in the picture; with 1024 steps the pieces are 1/1024 long, and still 2. b) close: the mistake of stop 1 once more; ≈ 0,0007, and still 2 | `rule_answer`: removing the bad vertices makes the chords; `definition` |
| 3 | `piece_ask` | 91 | 7 | **computes** the chord and the step of one small piece | 0,007 for the chord: √(a² + b²) = a + b, the most common mistake with roots, and exactly what the staircase does. 0,000025 or 25 thousandths: the root forgotten. 0,05: a decimal place lost | `piece_answer`: 5/3 · 0,003 must give the same number |
| 4 | `slip_ask` | 94 | 8 | **finds the slip:** multiplies two errors by the number of steps and sees that one of them does not go away | both go to zero, because each single one does: n terms that go to zero need not have a sum that goes to zero. Both stay: n is cancelled against n² | `slip_answer`: 1/(2n) against 0,59, the difference between area and length |
| 5 | `task_ask` | 45 | 8 | **final task:** sets up the length of a new graph, 1 + (9/4)x | 1 + (3/2)x: the coefficient is not squared. (9/4)x: the 1 forgotten, that would be the length of the vertical way alone. 1 + (3/2)√x: not squared at all | `task_answer`, `task_check`: the integral, then the check between chord and staircase |

Stop 5 comes 45 s after stop 4: both belong to the last part, and the task needs nothing new.

## Takeaway card

1. curves close to each other can have very different lengths (the staircase: 2 and √2);
2. length of a curve: the exact upper bound of the lengths of the inscribed broken lines, all vertices on the curve (framed);
3. f' continuous on [a, b]: the length of the graph is the integral of √(1 + f'(x)²).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`, `task_check`)

x√x on [0, 4/3]. The derivative is given (it is looked up), the student does the step that matters: square it, add 1, simplify. The
video does the integral with u = 1 + (9/4)x, from 1 to 4: 56/27 ≈ 2,07. Then the main idea is used as a check that needs no
formula: the length must be above the chord (≈ 2,04) and below the staircase (≈ 2,87). The false root √(1 + f'²) = 1 + f' gives the
staircase to the last digit, because ∫(1 + f') dx = Δx + Δy for an increasing function.

Who wants more stops the video and does the integral alone; the answer does not depend on it.

## Closing question (not answered in the video)

x·sin(π/(2x)), 0 at 0, on [0, 1]. The answer is in `BRIEF.md` for us; it is never shown or said. «ունի երկարություն» has an exact
meaning since `definition`: the exact upper bound is finite.

## Rigour, for the build

- **The staircases do tend to the diagonal.** Never say or show that they do not: the greatest distance is 1/(n√2). What does not
  follow is the statement about the lengths. In `paradox` the cross stands on the arrow and on line 2, line 1 keeps its check.
- **Moving a corner inside** is a motion of two pieces that keep their length; the way is broken up while they move. Do not morph the
  polygon (its drawn length would shrink on the way and the live number 2,000 would be false) and do not fold it over.
- **Every second vertex:** a staircase of n steps has n + 1 vertices on the curve and n outside. For the arc the four steps stand
  over equal angles, so that the chords of `rule_answer` are the four chords of `grow` (≈ 1,5607).
- **Inscribed** means: vertices on the curve, in the order of the curve, the first and the last at its ends. All three on the screen in
  `grow`; without the order the bound would be infinite for every curve.
- **p < 2 for the arc** is why the exact upper bound exists: every chord is shorter than the two legs of its step, and the legs add up
  to 1 + 1. That it equals π/2: n equal chords give 2n·sin(π/(4n)) < π/2 with the limit π/2, and no other inscribed line is longer than
  π/2 (each chord is shorter than its arc).
- **The two definitions of the book** (limit for λ → 0; exact upper bound) are not both on the screen. For a graph with continuous f'
  `integral` settles it: the sums tend to the integral; a new vertex never makes p shorter; so p ≤ l for every p and l = sup p.
- **The arc is not the example for the formula.** f(x) = √(1 - x²) has a vertical tangent at x = 1, f' is not continuous on [0, 1].
  The small piece around 0,8 is fine; `integral` shows another graph. If somebody asks: the book takes the arc with a parameter.
- **c = 0,8 exactly:** the ends of the chord are t·(0,8; 0,6) -/+ h·(0,6; -0,8) with h = 0,0025 and t² + h² = 1. Both lie on the circle,
  Δx = 2h · 0,6 = 0,003, Δy = -2h · 0,8 = -0,004, and the radius at (0,8; 0,6) is perpendicular to the chord. In general c is
  somewhere inside, not in the middle.
- **Δx > 0** stands beside the line where Δx leaves the root.
- **`slip_ask`:** the staircase of the diagonal lies under it, so its columns are the lower sum; the area under it is 1/2 - 1/(2n).
- **"Close is enough for the area":** for graphs over the same segment, |difference of the areas| ≤ greatest distance · width. Not
  on the screen.

## Notes for the build

- The staircase helper takes the vertices on the curve and the side (below the diagonal, above the arc). n = 1024 is one polyline of
  2049 points; for n ≥ 64 the pieces need not be separate objects, only for the moves up to n = 32 they are visible as motion.
- In `hook` the change from one to two and four steps is a cross-fade: the move inside would answer stop 1.
- The RED mark on the ruler is absent from the third event of `stairs_ask` until `stairs_answer`.
- The lens of `lens`: the picture in it is one object that is not redrawn, only the number of the leg changes.
- The live length is written with three decimals, `2,000`: it is exact, so no ≈.
- The four numbers of `grow` carry ≈; π/2 ≈ 1,57 in `arc`, the last BLUE number is 1,5683, so the mark of the arc is visibly above it.
- A new, narrower ruler (2 to 3) in `task_check`; the difference between 2,04 and 2,07 must be seen, otherwise put both under the lens.

## Words on screen (Armenian)

| where | text |
|-------|------|
| fixed | աստիճանների քանակը / երկարությունը |
| `stairs_ask` | Որքա՞ն է սանդուղքի երկարությունը / ա) գրեթե √2 / բ) ճիշտ 2 / գ) դրանց միջև / Դադար տվեք և մտածեք |
| `paradox` | Սանդուղքները ձգտում են անկյունագծին / ուրեմն / Երկարությունները ձգտում են անկյունագծի երկարությանը / ամենամեծ հեռավորությունը |
| `lens` | տեղը / ուղղությունը |
| `arc` | շրջանագծի երկարության քառորդը |
| `rule_ask`, `rule_answer` | բեկյալ՝ հատվածներից կազմված գիծ / Ո՞ր պայմանին չի բավարարում ոչ մի սանդուղք, որքան էլ մանր լինի / ա) բոլոր կտորները 0,001-ից կարճ են / բ) կորից հեռավորությունը 0,001-ից փոքր է / գ) բոլոր գագաթները կորի վրա են / անկյունագիծ, n = 1024 / լար՝ միացնում է կորի երկու կետ |
| `grow` | ներգծած բեկյալ / գագաթները կորի վրա են՝ կորի ուղղությամբ, մի ծայրից մյուսը |
| `definition` | p՝ ներգծած բեկյալի երկարությունը / կորն ունի երկարություն / ուղղելի կոր |
| `piece_ask`, `piece_answer` | լարը / սանդուղքը / լարի թեքությունը / Դադար տվեք և հաշվեք |
| `slope`, `integral` | Լագրանժի թեորեմ / c-ն կտորի ներսում է / f'-ն անընդհատ է [a, b] հատվածում / Ռիմանի գումար / նոր գագաթից p-ն միայն երկարում է |
| `slip_ask`, `slip_answer` | Որտե՞ղ է սխալը / Սանդուղքով մակերեսը ճիշտ է ստացվում / ուրեմն / երկարությունն էլ պետք է ճիշտ ստացվի / մեկ աստիճանի սխալանքը / բոլոր աստիճաններինը / մակերես՝ տեղը / երկարություն՝ տեղը և ուղղությունը |
| `task_ask` | Ձեր հերթն է / Ի՞նչ է գրված արմատի տակ / f'-ն անընդհատ է այս հատվածում |
| takeaway card | Իրար մոտ կորերը կարող են շատ տարբեր երկարություններ ունենալ / Կորի երկարությունը՝ ներգծած բեկյալների երկարությունների ճշգրիտ վերին եզրը / f'-ն անընդհատ է [a, b] հատվածում |
| closing card | Մի հարց տանը մտածելու համար / Այս կորն ունի՞ երկարություն / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5640 characters, 8:51 with 47 s of pauses and holds and 7.7 s after the beats. That is 36 s in the five stops, 11 s of
holds (`stairs_run` 6, `integral` 1,5, `task_answer` 1,5, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710
characters a minute. The voiced cut settles it.

If the voiced cut runs over, the first things to go: the sentence about three halves in `task_answer`, then the last sentence of
`definition`, then the last one of `arc`.

## Changed against the brief

1. **Stop 1 stands before the staircase becomes finer,** and the hook gives the length only for one step. In the brief the hook says
   "still 2" and the stop asks for it afterwards. The title "proves that √2 = 2" is off the screen for the same reason.
2. **A motion that shows why it stays 2:** the corner moves inside, two pieces keep their length and n doubles. The high point is this
   move repeated, not a cross-fade of pictures.
3. **Stop 2 is another one:** which condition does no staircase satisfy? The brief asks for the lengths with one and with two chords. The
   second needs 2·√(2 - √2) ≈ 1,53, too much for seven seconds, and "a new corner makes the way longer" is guessed at once. The
   numbers are still shown, in `grow`. The new stop needs what was just understood, and its answer makes the chords: remove the
   vertices that are not on the curve.
4. **A computing stop at the small piece** (stop 3): 0,003 and 0,004 at the point (0,8; 0,6) of the arc, chord 0,005, step 0,007. The
   same numbers then test the formula √(1 + slope²)·Δx.
5. **Stop 4 computes the slip** instead of only naming it. "Area does not feel the direction" is true but says little about why;
   n · 1/(2n²) against n · 0,59/n shows it. Five stops instead of four.
6. **The false root and the staircase are the same mistake,** 1 + f' instead of √(1 + f'²). It connects stop 3, the check of the final
   task and the last sentence before the takeaway.
7. **The definition uses the exact upper bound** (the book's second definition). It makes "has a length" an exact phrase, and the closing
   question needs that. The limit comes with the integral.
