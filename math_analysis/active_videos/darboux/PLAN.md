# An area caught between two sums (script, version 2)

The script of the video `ma_darboux`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_darboux.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what
was done with each finding. Coordinates and sizes are decided in the build. Not seen by the owner yet.

`python -I math_analysis/active_videos/darboux/check_numbers.py` (about 2 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the big moves and the length.

**Working title:** «Մակերեսը՝ բռնված երկու գումարի միջև» (An area caught between two sums).

**After the video the student can:**

1. build the lower and the upper sum of a function for a given division;
2. say why every lower sum is at most every upper one, also for two different divisions;
3. read the difference of the two sums as one column for a monotone function, and choose the number of parts for a given error;
4. decide with this difference whether a function is integrable, and give a bounded function that is not.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 5.2-5.3: Darboux sums and their two properties, theorem 2.2 (the
criterion), theorem 3.4 (monotone functions, printed page 154). Theorem numbers stand small on the screen; the video works
without the book.

## The thread

Every red rectangle becomes smaller when we refine, but there are more of them. Who wins? The question is asked before the
high point (`gap_ask`), answered by the slide for an increasing function, lost by Dirichlet's function (narrower, not lower)
and won again by the one spike and by the function with infinitely many jumps, there with the same slide. The first question
of the video, how large the area is, is answered as soon as this is proved for every division (`third`).

## Colours

Lower columns and s BLUE, upper columns and S ORANGE, their difference RED, the graph INK. The area under the graph is a pale
INK fill. MUTED: axes, ticks, ghosts of moved rectangles, the parts of a division. RED is the difference and nothing else, so a
wrong option gets an INK cross and the right one an INK check. The column that the rectangles build is RED too: it is the same area.

## Fixed places on the screen

- **Plot,** left: the unit square with the graph, ticks 0 and 1 on both axes, the points of division as ticks on the x axis.
- **The scale,** a vertical number line from 0 to 1 right of the plot, as high as the unit square: a BLUE mark at s, an ORANGE
  mark at S, the piece between them RED. It stays through the whole video: it closes for x², does not move for Dirichlet's
  function, closes down to 0 for the spike. Vertical, so that the lower sum really is below the upper one.
- **Panel,** far right: n, S, s and the difference as lines of numbers; the question cards take its place.
- **One line at the bottom** for a condition or a theorem, usually empty.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_darboux -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | How large is the area under the graph of x squared on the segment from zero to one? We have no formula, but we can catch the area between two numbers, by filling it from inside and covering it from outside with columns. How close can we bring these two numbers? And does a function exist for which this does not succeed? | 1. At "How large is the area" [Որքա՞ն է] the plot with the graph, the area fills from left to right.<br>2. At "We have no formula" [Բանաձև չունենք] a question mark in the area.<br>3. At "filling it from inside" [ներսից լցնելով] eight BLUE columns grow from the axis.<br>4. At "covering it from outside" [դրսից ծածկելով] eight ORANGE ones come down behind them.<br>5. At "How close" [Որքա՞ն կարող ենք մոտեցնել] the scale comes in with two marks standing still, a question mark between them.<br>6. At "does a function exist" [գոյություն ունի՞ ֆունկցիա] the columns and the graph fade, the scale stays. No red, no numbers yet. | `f(x) = x²` |
| `lower` | Let us divide the segment into four equal parts. In each part let us take the smallest value of the function and build a column of that height. Our function increases, so the smallest value is at the left end of the part. The sum of the areas of the columns is the lower sum, about zero point two two. | 1. At "four equal parts" [չորս հավասար մասի] three ticks cut the segment.<br>2. At "the smallest value of the function" [ֆունկցիայի ամենափոքր արժեքը] over the last part a dot runs along the graph and stops at the lowest place.<br>3. At "build a column" [կառուցենք այդ բարձրությամբ սյուն] the four BLUE columns, one by one; the first has height 0 and is only a thick line on the axis.<br>4. At "at the left end" [մասի ձախ ծայրում է] dots on the four left ends, the heights over the columns.<br>5. At "The sum of the areas" [Սյուների մակերեսների գումարը] the heights fly into the sum on the panel.<br>6. At "about zero point two two" [մոտ զրո ամբողջ] the BLUE mark goes onto the scale; the fraction stays beside the rounded number. | `0`, `1/16`, `4/16`, `9/16`; `(0 + 1/16 + 4/16 + 9/16) · 1/4 = 14/64`; `14/64 ≈ 0,22` |
| `upper` | Now let us take the largest values, at the right ends. The columns already cover the whole area, and the upper sum is about zero point four seven. The area is between these two sums. These are Darboux's sums. In general we take in every part the exact lower and upper bounds of the function. | 1. At "the largest values" [ամենամեծ արժեքները] dots on the four right ends.<br>2. At "cover the whole area" [ծածկում են ամբողջ մակերեսը] four ORANGE columns behind the BLUE ones, the sum on the panel.<br>3. At "about zero point four seven" [մոտ զրո ամբողջ] the ORANGE mark on the scale.<br>4. At "between these two sums" [այս երկու գումարի միջև] the area lights up; the inequality with the two fractions, A is 'the area'.<br>5. At "These are Darboux's sums" [Սրանք Դարբուի գումարներն են] the names 's: lower sum' and 'S: upper sum' at the scale.<br>6. At "in every part" [ամեն մասում] an inset: one closed part `I_i = [x_i, x_{i+1}]` of another graph. Its lowest place is inside and reached; at the right end the graph runs up to a hollow dot, its value there is a filled dot lower down.<br>7. At "exact lower and upper bounds" [ճշգրիտ ստորին և վերին եզրերը] a BLUE level at the lowest place with m_i, an ORANGE level at the hollow dot with M_i, 'not reached' beside it.<br>8. In the last words and the hold of 1,5 s the two general sums, s first, then S. | `(1/16 + 4/16 + 9/16 + 16/16) · 1/4 = 30/64`; `30/64 ≈ 0,47`; `14/64 < A < 30/64`; `m_i = inf f on I_i`, `M_i = sup f on I_i`; `s = Σ m_i Δx_i`, `S = Σ M_i Δx_i` |
| `point_ask` | Let us add one more point of division, wherever you want. What will happen to the two sums? First option: both will grow. Second: the lower one will not fall, the upper one will not grow. Third: it can also be the other way round, depending on the place of the point. Pause and think. | 1. At "one more point" [ևս մեկ կետ] a loose tick with a question mark wanders under the axis and does not settle.<br>2. At "What will happen" [Ի՞նչ կլինի] the question card.<br>3. At "First option" [Առաջին տարբերակ] option a: two arrows up, 'more columns'.<br>4. At "Second: the lower one" [Երկրորդ՝ ստորինը] option b: BLUE up or equal, ORANGE down or equal.<br>5. At "Third: it can also" [Երրորդ՝ կարող է] option c: arrows both ways with the wandering tick.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | none |
| `point_answer` | The second is right. Let us take only one part: the sums are zero and one. Let us add the point in the middle. In the right half the smallest value went up, in the left half the largest came down. The lower sum became one eighth, the upper one five eighths. Wherever we put the point, on a piece the smallest value will not be lower than on the whole part, and the largest will not be higher. The new columns are in the place of the old one, not beside it. | 1. At "The second is right" [Ճիշտ է երկրորդը] the check on b; the card shrinks to its three letters.<br>2. At "only one part" [միայն մեկ մաս] all ticks go; the BLUE column has height 0, the ORANGE one is the whole square; at "the sums are zero and one" [գումարները զրո և մեկ են] the marks go to the two ends of the scale.<br>3. At "the point in the middle" [մեջտեղի կետը] a tick at 1/2.<br>4. At "In the right half" [Աջ կեսում] the right BLUE half rises to 1/4; at "in the left half" [ձախ կեսում] the left ORANGE half drops to 1/4; both heights are written at the columns, not on the panel.<br>5. At "The lower sum became" [Ստորին գումարը դարձավ] the lower sum on the panel, its mark rises; at "the upper one five eighths" [վերինը՝ հինգ ութերորդ] the upper one.<br>6. At "Wherever we put the point" [Որտեղ էլ դնենք կետը] the general case, standing still: one part of the wavy graph of `upper` with a point x' anywhere inside. The old BLUE level runs across; at "will not be lower" [ավելի ցածր չի լինի] the two new ones stand on or above it. At "the largest will not" [իսկ ամենամեծը] the same with the ORANGE levels, on or below. An INK cross on c.<br>7. At "in the place of the old one" [հին սյան տեղում են] a brace under the two pieces: their widths add up to the old width; an INK cross on a. | `0`, `1`; `1/2 · 1/4 = 1/8`, `1/2 · 1/4 + 1/2 · 1 = 5/8`; `m' ≥ m_i, m'' ≥ m_i`; `M' ≤ M_i, M'' ≤ M_i`; `Δ' + Δ'' = Δx_i` |
| `any_two` | So no lower sum is greater than any upper one, even for different divisions. Let us unite the points of the two divisions. The lower one will not fall, the upper one will not grow, and for the same division the lower one is not greater than the upper one. | 1. At "no lower sum is greater" [ոչ մի ստորին գումար մեծ չէ] two rulers under the plot: three equal parts with the BLUE columns of s_1, four equal parts with the ORANGE columns of S_2.<br>2. At "Let us unite the points" [Միավորենք] the ticks of both rulers drop onto one, seven points, six parts.<br>3. At "The lower one will not fall" [Ստորինը չի փոքրանա] the first link of the chain, s_1 and s; at "the upper one will not grow" [վերինը չի մեծանա] the last one, S and S_2.<br>4. At "for the same division" [նույն տրոհման դեպքում] the middle link closes the chain; the four marks stand on the scale in this order, BLUE below, ORANGE above. | `s_1 ≤ s ≤ S ≤ S_2`; `s_1 ≈ 0,185`, `s ≈ 0,243`, `S = 0,4375`, `S_2 ≈ 0,469` |
| `gap_ask` | The difference of the two sums is the area of the red rectangles, exactly one quarter. Let us halve every part. The rectangles will be narrower and lower, but twice as many. Will the red area stay one quarter, become one eighth or one sixteenth? Compare the two new heights with the old one. Pause and think. | 1. At "The difference of the two sums" [Երկու գումարների տարբերությունը] back to four parts; the pieces between the BLUE and the ORANGE tops turn RED, on the scale the piece between the marks.<br>2. At "exactly one quarter" [ճիշտ մեկ քառորդ] the exact subtraction on the panel.<br>3. At "Let us halve every part" [Յուրաքանչյուր մասը կիսենք] four new MUTED ticks; **the rectangles do not change yet.**<br>4. At "narrower and lower" [ավելի նեղ և ցածր] on the panel 'width', 'height' with arrows down, at "twice as many" [կրկնակի շատ] 'number × 2'. No small rectangles: they would show the answer.<br>5. At "Will the red area stay" [Կարմիր մակերեսը կմնա] the card with a, at "become one eighth" [կդառնա մեկ ութերո՞րդ] b, at "or one sixteenth" [թե՞ մեկ տասնվեցերորդ] c.<br>6. At "Compare the two new heights" [Համեմատեք երկու նոր] on the last old part three dots on the graph, at its two ends and at its middle, with their three heights; the differences are not written.<br>7. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. The three heights stay. | `30/64 - 14/64 = 16/64`, `16/64 = 1/4`; `1/4`, `1/8`, `1/16`; `f(3/4) = 36/64`, `f(7/8) = 49/64`, `f(1) = 64/64` |
| `slide` | One eighth. And this can be seen without computing. The function increases, that is why each red rectangle starts at the height where the one before it ended. Let us slide them to the left, one after another. The first is already in place. The second stands on it, the third on the second, and so on up to the last. | **The high point.**<br>1. At "One eighth" [Մեկ ութերորդ] the check on b; between the three dots the two new heights and their sum, the old one: half the width, together the same height. Eight parts, eight RED rectangles; the BLUE and ORANGE columns pale to outlines.<br>2. At "where the one before it ended" [որտեղ վերջացավ նախորդը] short dashed levels run from the top of each rectangle to the bottom of the next one.<br>3. At "Let us slide them to the left" [Սահեցնենք դրանք ձախ] an empty column outline over the first part, from 0 to 1.<br>4. At "The first is already" [Առաջինն արդեն] the first rectangle pulses, it does not move.<br>5. At "The second stands on it" [Երկրորդը կանգնում է] the second glides left, 1,6 s, and lands; a MUTED ghost stays behind. At "the third on the second" [երրորդը՝ երկրորդի վրա] the third, 1,6 s.<br>6. At "and so on" [և այդպես մինչև վերջինը] the other five, about 0,85 s each. **The voice is over before they are: 3 s of silence belong to this beat.** | `13/64 + 15/64 = 28/64`; `204/512 - 140/512 = 64/512`, `64/512 = 1/8` |
| `column` | The eight rectangles became one column. Its width is that of one part, and its height is the whole growth of the function, from zero to one. When we halve the parts, only the width is halved. It would be one sixteenth if there were not more rectangles. With n equal parts the difference is exactly one over n. | 1. At "The eight rectangles became" [Ութ ուղղանկյունը դարձավ] the seams light up and vanish: no gap, no overlap, one RED column.<br>2. At "Its width" [Դրա լայնությունը] a brace below, `1/8`; at "its height" [իսկ բարձրությունը] a brace at the left from f(0) to f(1).<br>3. At "When we halve the parts" [Մասերը կիսելիս] the column of four parts beside it: the same height, twice the width.<br>4. At "It would be one sixteenth" [Մեկ տասնվեցերորդ կլիներ] on the panel, without motion: a new rectangle has 1/64 on average; four of them would give 1/16 (INK cross), but there are eight (check).<br>5. At "With n equal parts" [Էն հավասար մասի դեպքում] ten parts, the rectangles slide all at once into a column of width 1/10; the frame `S - s = 1/n`. | `1/4 · 1 = 1/4`, `1/8 · 1 = 1/8`; `4 · 1/64 = 1/16`, `8 · 1/64 = 1/8`; n = 10: `s = 0,285`, `S = 0,385`, `S - s = 1/10`; `S - s = 1/n` |
| `parts_ask` | Now you compute. At least how many equal parts are needed for the difference to be less than one hundredth? Pause and compute. | 1. At "Now you compute" [Հիմա հաշվեք դուք] everything but `S - s = 1/n` dims.<br>2. At "how many equal parts" [քանի՞ հավասար մաս] `n = ?`, at "less than one hundredth" [մեկ հարյուրերորդից փոքր] the condition.<br>3. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 5 s. | `S - s = 1/n`, `S - s < 1/100` |
| `parts_answer` | One hundred and one. With a hundred parts the difference is exactly one hundredth, and it has to be less. Let us keep your division for the general rule. | 1. At "One hundred and one" [Հարյուր մեկ] `n = 101`.<br>2. At "With a hundred parts" [Հարյուր մասի դեպքում] briefly the plot with n = 100, the boundary case: two staircases as outlines without inner borders, the RED band almost a line; both sums and the equality.<br>3. At "it has to be less" [պետք է ավելի փոքր] one part more: the line for 101 under the line for 100.<br>4. At "Let us keep your division" [Պահենք ձեր տրոհումն] the picture with 101 parts, one part under a lens with its length λ; it shrinks to the first row of a new card, 'your division'. | `n = 101`; `s = 0,32835`, `S = 0,33835`; `1/100 = 1/100`; `1/101 < 1/100`; `λ = 1/101` |
| `criterion` | Let us take a bounded function. However we divide the segment, when the length of the longest part tends to zero, the difference of the sums must also tend to zero. In that case, between all lower and all upper sums exactly one number remains: the definite integral. The Riemann sums, which are always between these two, tend to it as well. Otherwise the integral does not exist. | 1. At "a bounded function" [սահմանափակ ֆունկցիա] 'f is bounded on [a, b]' at the left, the row of the student's division at the top of the panel.<br>2. At "However we divide" [Ինչպես էլ տրոհենք] an uneven division of an axis, 'for every division'.<br>3. At "the longest part" [ամենաերկար մասի] its longest part is lit and named λ; points are added, each time the longest part is cut and the light jumps to the new longest one.<br>4. At "the difference of the sums" [գումարների տարբերությունն էլ] the condition as a formula.<br>5. At "between all lower" [բոլոր ստորին և վերին գումարների միջև] on the scale the BLUE marks of many divisions below, the ORANGE ones above; the chain with the four letters as one line, built once.<br>6. At "exactly one number" [ճիշտ մեկ թիվ] one INK mark between them; at "the definite integral" [որոշյալ ինտեգրալը] the frame with the whole statement round the condition, 'theorem 2.2' small.<br>7. At "The Riemann sums" [Ռիմանի գումարները] a mark σ comes to that number.<br>8. At "Otherwise" [Հակառակ դեպքում] the second line. | `λ = 1/101`, `S - s = 1/101 < 1/100`; `S - s → 0, λ → 0`; `s ≤ L ≤ U ≤ S`; `L = sup s`, `U = inf S` |
| `dirichlet_ask` | Dirichlet's function is one at rational points and zero at irrational points. Every part contains both rational and irrational points. Let us divide the segment from zero to one into a thousand equal parts. What are the lower and the upper sum equal to? And if we refine further? Pause and think. | 1. At "Dirichlet's function" [Դիրիխլեի ֆունկցիան] the plot is empty; its graph as two rows of INK dots, at height 1 and at height 0, with the two-line formula.<br>2. At "Every part contains" [Ցանկացած մասում կան] this sentence as a line of the card, it stays during the pause.<br>3. At "a thousand equal parts" [հազար հավասար մասի] a comb of ticks and `n = 1000`; no columns.<br>4. At "What are the lower" [Ինչի՞ են հավասար] `s = ?`, `S = ?`; the scale is empty.<br>5. At "if we refine further" [եթե ավելի մանրացնե՞նք] 'and with more parts?' under them.<br>6. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `χ(x) = 1`, `χ(x) = 0`; `n = 1000` |
| `dirichlet_answer` | The lower one is zero, the upper one is one, however much we refine. When we halve the parts, the red rectangles become narrower but not lower, and they always fill the whole square. The function is bounded, but its integral does not exist. | 1. At "The lower one is zero" [Ստորինը զրո է] the BLUE mark at 0, at "the upper one is one" [վերինը՝ մեկ] the ORANGE mark at 1, the whole scale between them RED.<br>2. At "When we halve the parts" [Մասերը կիսելիս] a lens on one of the thousand parts: its RED rectangle of height 1 with a dot above (rational) and a dot below (irrational). It is cut in two; in each half there is again a dot above and a dot below.<br>3. At "but not lower" [բայց չեն ցածրանում] both halves keep the height 1; the scale has not moved.<br>4. At "fill the whole square" [լցնում են ամբողջ քառակուսին] the lens closes, the square is RED; the two counts on the panel. No slide here: there is nothing to stack.<br>5. At "The function is bounded" [Ֆունկցիան սահմանափակ է] 'bounded' with a check, at "does not exist" [գոյություն չունի] 'integrable' with an INK cross. | `s = 0`, `S = 1`; `1000 · 1/1000 · 1 = 1`, `2000 · 1/2000 · 1 = 1`; `S - s = 1` |
| `slip_ask` | A student says: Dirichlet's function is not continuous and is not integrable, so no function with a discontinuity is integrable. Here is a function that is one at one point and zero at the others. To how many parts at most can this point belong? And does this refute the claim? Pause and think. | 1. At "A student says" [Ուսանողն ասում է] the claim in a speech frame, in two lines; the word 'so' [ուրեմն] between them pulses when it is said. Heading: 'Is the claim right?'.<br>2. At "Here is a function" [Ահա ֆունկցիա] the graph of the spike: the axis with a hole at 1/2 and a dot at height 1.<br>3. At "To how many parts" [Ամենաշատը քանի՞ մասի] question 1, with 'the parts are closed segments'; no division is drawn.<br>4. At "does this refute" [հերքո՞ւմ է սա] question 2.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. Claim, graph and both questions stay. | `f(1/2) = 1`; `[x_i, x_{i+1}]` |
| `spike` | To two at most, when it is their common end. And yes, it does refute it. The lower sum is zero, in the upper one only the columns of these parts remain. When we refine they become narrower, and the difference tends to zero. There is a discontinuity, but the function is integrable. One example does not make a rule. | 1. At "To two at most" [Ամենաշատը երկու մասի] five parts: the point is inside one; then four parts, at "their common end" [դրանց ընդհանուր ծայրն է] it is the end of two, both lit.<br>2. At "it does refute it" [այո, հերքում է] an INK check at question 2.<br>3. At "The lower sum is zero" [Ստորին գումարը զրո է] the BLUE mark at 0; at "only the columns of these parts" [միայն այդ մասերի սյուները] two columns, the bound with 2λ.<br>4. At "they become narrower" [դրանք նեղանում են] twenty, then a hundred parts. The ORANGE mark comes down and **settles at 0,02; the RED piece under it stays visible.**<br>5. At "the difference tends to zero" [տարբերությունը ձգտում է զրոյի] a new state with its own label 'λ → 0', no n any more: the bound goes to 0, the marks come together.<br>6. At "There is a discontinuity" [Խզում կա] 'discontinuous, but integrable'.<br>7. At "One example" [Մեկ օրինակից] the word 'so' of the claim is crossed out in INK; the claim leaves. | n = 4: `S = 2/4`; n = 20: `S = 2/20`; n = 100: `S = 2/100`; `s = 0`; `S - s ≤ 2λ` |
| `jumps` | This increasing function has infinitely many jumps: after one half it is one, after one third one half, and so on, and at zero it is zero. The parts are not equal, but again each rectangle starts where the one before it ended. Let us slide them to the left: all fit into a column as wide as the longest part. When we refine, it becomes narrower. | 1. At "This increasing function" [Այս աճող ֆունկցիան] new axes and the formula in two lines, '[ ] is the integer part'.<br>2. At "after one half" [մեկ երկրորդից հետո] the top step, at "after one third" [մեկ երրորդից հետո] the next one; each step has a hollow left and a filled right end.<br>3. At "and so on" [և այդպես շարունակ] more and more small steps to the left, down to 1/12, then three dots; at "at zero it is zero" [զրոյում զրո է] a filled dot at the origin.<br>4. At "The parts are not equal" [Մասերը հավասար չեն] the division 0; 0,1; 0,22; 0,3; 0,45; 0,75; 1, the longest part lit as λ, the RED rectangles; at "where the one before it ended" [որտեղ վերջացավ նախորդը] the dashed levels of `slide` return.<br>5. At "Let us slide them to the left" [Սահեցնենք ձախ] a frame of width λ and height f(1) - f(0) at the left; four rectangles glide into it, about 1,2 s each. They are left-aligned and do not fill it: that is why the sign is 'at most'.<br>6. At "as wide as the longest part" [սյան մեջ] the width of the frame and the longest part pulse together; the inequality.<br>7. At "it becomes narrower" [այն նեղանում է] the longest parts are cut, the frame narrows. | `f(x) = 1/[1/x], 0 < x ≤ 1`; `f(0) = 0`; `S - s ≤ λ(f(b) - f(a))`; `S - s ≈ 0,21`, `λ = 0,3`, `0,21 < 0,3` |
| `third` | So any function increasing on a segment is integrable, x squared too. When there are more parts, both its sums tend to one third. This is the area we were looking for. | 1. At "any function increasing" [աճող ցանկացած ֆունկցիա] 'theorem 3.4' with its sentence at the bottom.<br>2. At "x squared too" [նաև իքս քառակուսին] the plot of the beginning returns, the question mark still in its area.<br>3. At "both its sums" [դրա երկու գումարն էլ] two short lines: the lower sum with its limit, and the difference from `column`; on the scale the two marks close in on 1/3 without meeting.<br>4. At "the area we were looking for" [մեր փնտրած մակերեսը] the area lights up and the question mark becomes 1/3. | `s_n = (0² + 1² + ... + (n-1)²)/n³ → 1/3`; `S_n - s_n = 1/n`; `1/3` |
| `task_ask` | Now it is your turn. Let us take the function one over x on the segment from one to two. At least how many equal parts are needed for the difference of the upper and lower sums to be less than one tenth? Pause and think. | 1. At "your turn" [ձեր հերթն է] the task card and new axes.<br>2. At "one over x" [մեկ բաժանած իքս] the falling graph from (1, 1) to (2, 1/2); the area under it is pale.<br>3. At "how many equal parts" [քանի՞ հավասար մաս] `n = ?`, at "less than one tenth" [մեկ տասներորդից փոքր] the condition; below it 'the sums need not be computed'.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `f(x) = 1/x`, `f(1) = 1`, `f(2) = 1/2`; `S - s < 1/10` |
| `task_answer` | Six. This function decreases, so we slide the rectangles to the right. The width of the column is one over n, its height is one minus one half. You get eleven if you take the height as one. With five parts the difference is exactly one tenth, with six it is already less. The area is caught, without a formula. | 1. At "Six" [Վեց] `n = 6`.<br>2. At "This function decreases" [Այս ֆունկցիան նվազում է] six parts with their RED rectangles.<br>3. At "to the right" [սահեցնում ենք աջ] five of them glide to the right **together, 1,2 s**; the lowest one is already in place over the last part.<br>4. At "The width of the column" [Սյան լայնությունը] the brace `1/n`, at "its height" [բարձրությունը] the height.<br>5. At "You get eleven" [Տասնմեկ կստանաք] `h = 1` with an INK cross, beside it 'eleven parts are enough, but not the fewest'. No cross on a true inequality.<br>6. At "With five parts" [Հինգ մասի դեպքում] the line for 5, at "with six" [վեցի դեպքում] for 6.<br>7. At "The area is caught" [Մակերեսը բռնված է] the scale with both sums; 1,5 s of silence after the voice. | `1 - 1/2 = 1/2`; `h = 1`, `h = 1/2`; `S - s = 1/(2n)`; `1/11 < 1/10`; `1/(2·5) = 1/10`, `1/(2·6) = 1/12`, `1/12 < 1/10`; `s ≈ 0,653`, `S ≈ 0,737` |
| `takeaway` | Let us sum up. If the difference of the two sums tends to zero when we refine the division, the integral exists. For a monotone function this difference fits into one narrow column. Being bounded is not enough, and being continuous is not necessary. | The takeaway card (below), each line with a small picture at its left.<br>1. At "If the difference" [Եթե տրոհումը] line 1, framed.<br>2. At "For a monotone function" [Մոնոտոն ֆունկցիայի] line 2; its picture is the slide in small.<br>3. At "Being bounded" [Սահմանափակ լինելը] line 3, at "being continuous" [անընդհատ լինելն] line 4. | `S - s → 0, λ → 0`; `S - s ≤ λ·abs(f(b) - f(a))` |
| `closing` | A question to think about at home, write the answer in the comments. The function is zero at irrational points. We write a rational point as an irreducible fraction and replace the numerator by one: at the point two thirds the value is one third. It is discontinuous at all rational points. Is it integrable? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**; at the right the open question with its own axes and '[0, 1]'.<br>2. At "zero at irrational points" [իռացիոնալ կետերում զրո է] the axis from 0 to 1 lights up.<br>3. At "replace the numerator" [համարիչը փոխարինում] first the two dots at 0 and 1, both of height 1, then the inside ones for the denominators 2, 3, 4, ... from the highest down.<br>4. At "at the point two thirds" [երկու երրորդ կետում] the dot of 2/3 is lit with its guides.<br>5. At "at all rational points" [բոլոր ռացիոնալ կետերում] all dots pulse once.<br>6. At "Is it integrable" [Ինտեգրելի՞ է] the question in words stays on the screen, 'write the answer in the comments' and the credit line; 2 s of silence after the voice. No columns, no scale, nothing that answers. | `f(p/q) = 1/q`; `f(0) = f(1) = 1`; `f(1/2) = 1/2`; `f(2/3) = 1/3` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all five videos:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on
the screen.

<!-- stops:ma_darboux -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `point_ask` | 96 | 6 | predicts what one more point does to both sums | a) both grow: more columns look like more area, but the new ones stand in the place of the old one. c) anything can happen: how much changes does depend on the point, the direction does not | `any_two`: only with b can two divisions be compared |
| 2 | `gap_ask` | 77 | 7 | compares three heights of the graph and finds the red area for eight parts | 1/4: smaller but more, so it seems to balance; true only if the heights stayed (Dirichlet's function later). 1/16: a new rectangle is on average a quarter of an old one, so the old total is quartered and the count forgotten: 4 · 1/64 instead of 8 · 1/64 | `slide`: 13/64 + 15/64 = 28/64, then the column |
| 3 | `parts_ask` | 63 | 5 | computes the number of parts for less than 1/100 | 100: gives exactly 1/100, not less. 11: from 1/n², the area of one rectangle instead of all n | `parts_answer`, `criterion`: the division into 101 parts is its first example |
| 4 | `dirichlet_ask` | 65 | 7 | derives both sums for a thousand parts from "every part contains both kinds", and says what refining does | both about 1/2, "half of the points": the sums ask for the lowest and highest value, not for how many points. "They come closer", because it was so for x²: there the rectangles became lower too | `slip_ask`: the student in it argues from this function |
| 5 | `slip_ask` | 41 | 7 | judges a claim with the spike and counts the parts that can touch the point | one part: the common end belongs to two closed parts. "No, one point does not matter for the claim": one function is enough against "no function" | `spike`: the count two gives S - s ≤ 2λ |
| 6 | `task_ask` | 82 | 7 | carries the column over to a decreasing function on another segment | 11: height taken as 1, as for x²; enough, but not the least number. 5: gives exactly 1/10. "Not possible, no formula for the area": the difference does not need one | the final task |

Stop 5 comes soon after stop 4 on purpose: the claim is about the function that is still in the head.

## Takeaway card

1. S - s goes to 0 when the longest part goes to 0: the integral exists (framed; "if and only if" on the card);
2. monotone function: the whole difference fits into one column, at most λ times the absolute value of f(b) - f(a);
3. bounded: not enough (Dirichlet's function);
4. continuous: not necessary (the spike, the jumps).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

1/x on [1, 2], difference below 1/10. The student has to turn the picture round: the function falls, the rectangles slide to
the right, the column is 1 - 1/2 high and 1/n wide. So 1/(2n) < 1/10 and n = 6. With six parts the sums are about 0,653 and
0,737; this area has no formula in the course yet at this point (Newton-Leibniz comes in 5.6), and still it is caught.

## Closing question (not answered in the video)

1/q at p/q, 0 at irrational points of [0, 1]. The answer is in `BRIEF.md` for us; it is never shown or said. The function has a
removable discontinuity at every rational point, not a jump, so voice and screen say "discontinuous" («խզվում է»), not «թռիչք».

## Rigour, for the build

- **inf and sup** are taken on one closed part I_i. For x², 1/x and the staircase they are the values at the ends, because the
  functions are monotone. The inset of `upper` has one bound that is not reached, so nobody takes them for minimum and maximum.
  Its function: (x - 2/5)² + 1/5 on [0, 1), 3/10 at 1; inf = 1/5 is reached at 2/5, sup = 14/25 is not.
- **14/64 and 30/64 stay visible** with the inequality for the area: 0,22 is the lower sum rounded upwards.
- **Why the pieces fit.** Rectangle i reaches from f(x_i) to f(x_(i+1)), the next one starts at f(x_(i+1)). On the way to the left
  it crosses nothing: all ORANGE columns left of it end at f(x_i) or lower. For 1/x the same to the right.
- **Equal parts and the criterion.** The slide of `slide` and `column` is for equal parts. The criterion asks for every way of
  dividing with λ → 0. For x² this is settled in `jumps`: S - s ≤ λ(f(b) - f(a)) for any increasing function and any division.
  Only after that `third` says that x² is integrable and that the area is 1/3; there equal parts are enough.
- **"Exactly one number remains":** L, the exact upper bound of all lower sums, and U, the exact lower bound of all upper sums,
  stand in s ≤ L ≤ U ≤ S for every division (`any_two`). A difference that goes to 0 leaves L = U.
- **The other half of theorem 2.2** (no limit 0, no integral) is stated, not proved. The reason, if somebody asks: when all
  Riemann sums of fine divisions are within ε of a number I, so are their bounds s and S, and S - s ≤ 2ε (book, 5.2).
- **S and s of x² never meet.** On the scale the marks come close, they are never equal; the readout is not rounded to equality.
  The same for the spike: at n = 100 the ORANGE mark is at 0,02. Only a state labelled 'λ → 0' may close the gap.
- **1/[1/x] is not defined at 0:** the value 0 there is part of the definition and stands on the screen.

## Notes for the build

- The slide appears for the first time in `slide`. The hook, `gap_ask` and the options must not show a column of stacked
  rectangles or a split one. The same helper draws it in `slide`, `column` (all at once), `jumps` and, mirrored, `task_answer`.
- In `slide` only the rectangles move. Ghosts stay as thin MUTED outlines, so that at the end the empty row and the full column
  are seen together; hold that picture.
- n = 100 and n = 101 are outlines of the two staircases, no inner borders; the comb of 1000 ticks is a texture, not 1000 lines.
- The staircase of `jumps` is drawn down to the step 1/12, then an ellipsis and the filled origin; no wedge.
- The small graph of `upper` (inset) and of `point_answer` (general case) is the same one.

**Settled in the code** (`animations/scenes/ma_darboux_narrated.py`, pictures in `ma_darboux_stage.py`), where it differs from the table:

- The pause sign and its ring are those of `scenes/skew_lines_narrated.py`: right panel, INK, the ring at the right of the words.
- `parts_answer`: the line for a hundred parts reads n = 100, S - s = 1/100, instead of 1/100 = 1/100.
- `dirichlet_ask`: two dotted levels with their names, no dots at single places. `dirichlet_answer`: the lens opens already at "however
  much we refine", so that the cut falls on "when we halve the parts"; a full dot is a rational point, a hollow one an irrational point.
- `criterion`: cut to what the words need (coordinator, 24 Dec): no marks L and U on the scale, no separate line for σ.
- `jumps`: the frame for the column comes first, then only the lit rectangle moves; the inequality waits until the last one stands.
- `slip_ask`: the claim stands in two long lines over the plot, the heading 'Is the claim right?' over the two questions.
- `slide`: the dashed levels run one after another from the words "each red rectangle" on, so that the picture does not stand still
  while the voice says why the pieces fit.
- `jumps`: the whole staircase is there faintly from the first second, the steps light up as the voice reads them.
  When we refine, the column itself narrows: every part is halved and the new rectangles start as exactly the old picture.
- `slip_ask`: the two dotted levels of Dirichlet's function stay while the claim speaks about him, then the spike comes.
- `third`: the sum of the squares and its limit are two lines.
- `takeaway`: the pictures of lines 1 and 2 move while they are read (the marks close, four rectangles slide into a column).

**The still round** (24 Dec): the picture answers the voice at its words; no text, number, stop or place changed. Still stretches of 6 s
or more outside the beats with a stop (freezedetect, n = 0.0008): 55 s before, 0 s after; the longest one left there is 5.4 s (`slide`).

- `hook`: the segment from 0 to 1 lights up, the area brightens at its name. For the last question the graph comes loose from x² and turns
  into a faster and faster wave; the two marks are the real sums of that curve for 8 parts, so they drift apart. The axes are never empty.
- `lower`: the four parts light up in turn, then in each one a dot runs down the graph to the smallest value.
- `any_two`: the lower columns light up BLUE, the upper ones ORANGE, then the two rulers part by part.
- `slide`, `jumps`: a rectangle lights up, its level runs to the next one, the next one lights up. `slide` first shows the growth (a dot
  climbs the graph) and the place for the column; `jumps` first shows the jumps and the unequal parts.
- `column`: the dot climbs again at "the whole growth of the function".
- `dirichlet_ask`: three parts anywhere light up, then points of both kinds in them.
- `spike`: the one part, then the two parts that share the point; at "the lower sum is zero" the segment on the axis lights up BLUE.
- `takeaway`: a soft light goes from line to line; the named piece of line 1 lights up. `closing`: the points breathe once in the final silence.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերեսը՝ բռնված երկու գումարի միջև |
| scale | s՝ ստորին գումար / S՝ վերին գումար |
| `upper` | A՝ մակերեսը / չի ընդունվում |
| `point_ask` | Եվս մեկ կետ. ի՞նչ կլինի / ա) երկուսն էլ կմեծանան / սյուներն ավելի շատ են / բ) s-ը չի փոքրանա, S-ը չի մեծանա / գ) կարող է և հակառակը լինել / Դադար տվեք և մտածեք |
| `gap_ask` | լայնությունը / բարձրությունը / քանակը × 2 / Որքա՞ն կդառնա կարմիր մակերեսը |
| `parts_ask` | Առնվազն քանի՞ մաս / Դադար տվեք և հաշվեք |
| `parts_answer`, `criterion` | Ձեր տրոհումը / f-ը սահմանափակ է [a, b] հատվածում / ցանկացած տրոհման համար / այն և միայն այն դեպքում, երբ / Թեորեմ 2.2 / σ՝ Ռիմանի գումար / Հակառակ դեպքում ինտեգրալը գոյություն չունի |
| `dirichlet_ask`, `dirichlet_answer` | Դիրիխլեի ֆունկցիան / ռացիոնալ / իռացիոնալ / Ցանկացած մասում կան և՛ ռացիոնալ, և՛ իռացիոնալ կետեր / Իսկ եթե մասերն ավելի շատ լինե՞ն / սահմանափակ է / ինտեգրելի չէ |
| `slip_ask` | Ճի՞շտ է պնդումը / Դիրիխլեի ֆունկցիան անընդհատ չէ և ինտեգրելի չէ / ուրեմն / խզում ունեցող ոչ մի ֆունկցիա ինտեգրելի չէ / 1. Ամենաշատը քանի՞ մասի կարող է պատկանել կետը / 2. Հերքո՞ւմ է սա պնդումը / Մասերը փակ հատվածներ են |
| `spike` | Խզում կա, բայց ինտեգրելի է |
| `jumps`, `third` | [ ]՝ ամբողջ մաս / Թեորեմ 3.4. հատվածում մոնոտոն ֆունկցիան ինտեգրելի է |
| `task_ask`, `task_answer` | Ձեր հերթն է / Գումարները հաշվել պետք չէ / Տասնմեկը բավական է, բայց ամենաքիչը չէ |
| takeaway card | Ինտեգրալը գոյություն ունի այն և միայն այն դեպքում, երբ / Մոնոտոն ֆունկցիա՝ ամբողջ տարբերությունը մեկ նեղ սյան մեջ է / Սահմանափակ լինելը բավարար չէ / Անընդհատ լինելն անհրաժեշտ չէ |
| closing card | Մի հարց տանը մտածելու համար / Ինտեգրելի՞ է այս ֆունկցիան / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5720 characters, 8:58 with 47 s of pauses and holds and 7.7 s after the beats. That is 39 s in the six stops, 8 s of
holds (`upper` 1,5, `slide` 3, `task_answer` 1,5, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710
characters a minute. The voiced cut settles it: the two finished standalone videos came out at 711 and 741 characters a
minute with their pauses already included. The silent draft of 2026-12-24 runs 8:41 (its clips count 12,5 characters a second).
Short subtitles, one entry per sentence: `subtitles.py` in this folder.

Cut from version 1 to make room: the rectangle that tries to fit under the curve and the moving marks in `hook`; the gliding
point with its numbers in `point_answer`; the last sentence of `any_two`; "nothing overlaps" and the two small pictures of the wrong
options in `column`; "with many parts as small as we like" in `parts_answer`; the beat `between` (the Riemann sums are one sentence
of `criterion` now); the example of 10, 20, 40 parts in `dirichlet_answer`; the first line of the takeaway card.

If the voiced cut still runs over, the next things to go: the sentence about one sixteenth in `column` (the panel says it), then
the one about eleven in `task_answer`.

## Changed against the brief

1. **A new stop 2 right before the high point:** four parts give exactly 1/4, what do eight give? The brief goes straight into the
   slide. The question sets smaller against more, its two wrong options are real mistakes, and the slide becomes the answer to
   something the viewer has just worked out. So there are six stops instead of five.
2. **Stop 1 asks about both sums,** not about the lower one alone. "The lower sum can only grow or stay" is guessed at once from
   a picture of columns; "more columns, more area" is the mistake students really make.
3. **The slide is shown with eight rectangles, to the left, onto the first part.** The way is free (nothing is crossed), the first
   rectangle does not have to move, and the column stands at the y axis, where its height reads as f(1) - f(0).
4. **Exact numbers instead of rounded ones:** 14/64 and 30/64 for four parts, 0,32835 and 0,33835 for a hundred (the brief has 0,2188,
   0,4688, 0,3284, 0,3384). "The difference is exactly 1/n" cannot be seen on rounded numbers.
5. **Another final task:** 1/x on [1, 2], below 1/10, six parts, instead of x on [0, 2], 41 parts. The old one puts new numbers
   into the same formula (`README.md` asks for more than that) and catches the area of a triangle that everybody knows. In the
   new one the function falls, so the picture has to be turned round, and the area has no formula yet.
6. **The increasing function with jumps gets unequal parts** and a column as wide as the longest one. That is the whole proof of
   theorem 3.4, it repeats the high point with a new purpose, and it settles x² for every division, not only for equal parts.
7. **"Jumps at every rational point" is not right** for the function of the closing question: its discontinuities are removable.
   Said and written: it is discontinuous there.
8. **The value 1/3 gets a reason and its own beat** (`third`), after the monotone functions, where it is proved.
9. **The spike is given in stop 5** (since version 2): the student judges the claim with it and counts the parts that can touch the
   point, instead of inventing an example in seven seconds.
