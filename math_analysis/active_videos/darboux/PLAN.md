# An area caught between two sums (script, version 1)

The script of the video `ma_darboux`, written on 2026-12-24 from `BRIEF.md`: what is said (complete English narration; the
Armenian text that will be voiced is `animations/narration/ma_darboux.hy.json`, same keys) and what happens on screen at which
words. Coordinates and sizes are decided in the build. Not reviewed and not seen by the owner yet.

`python -I math_analysis/active_videos/darboux/check_numbers.py` (about 2 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the big moves and the length.

**Working title:** «Մակերեսը՝ բռնված երկու գումարի միջև» (An area caught between two sums).

**After the video the student can:**

1. build the lower and the upper sum of a function for a given division;
2. say why every lower sum is at most every upper one, also for two different divisions;
3. read the difference of the two sums as one column for a monotone function, and choose the number of parts for a given error;
4. decide with this difference whether a function is integrable, and give a bounded function that is not.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 5.2-5.3: Darboux sums and their two properties, theorem 2.2 (the
criterion), theorem 3.4 (monotone functions). Theorem numbers stand small on the screen; the video works without the book.

## The thread

Every red rectangle becomes smaller when we refine, but there are more of them. Who wins? The question is asked before the
high point (`gap_ask`), answered by the slide for an increasing function, lost by Dirichlet's function (narrower, not lower)
and won again by the one spike and by the function with infinitely many jumps, there with the same slide.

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
| `hook` | How large is the area under the graph of x squared on the segment from zero to one? The top is a curved line, the formula for a rectangle does not help. But we can catch it between two numbers, by filling it from inside and covering it from outside with columns. How close can we bring these two numbers? And does a function exist for which this does not succeed? | 1. At "How large is the area" [Որքա՞ն է] the plot with the graph and `y = x²`, the area fills from left to right.<br>2. At "The top is a curved line" [Վերևում կոր գիծ է] the graph pulses; a rectangle frame tries to fit under it, leaves a gap, goes.<br>3. At "filling it from inside" [ներսից լցնելով] eight BLUE columns grow from the axis.<br>4. At "covering it from outside" [դրսից ծածկելով] eight ORANGE ones come down behind them.<br>5. At "How close" [Որքա՞ն կարող ենք մոտեցնել] the scale with the two marks; both move a little towards each other and stop.<br>6. At "does a function exist" [գոյություն ունի՞ ֆունկցիա] the columns fade, a question mark beside the scale. No red, no numbers yet. | `y = x²` |
| `lower` | Let us divide the segment into four equal parts. In each part let us take the smallest value of the function and build a column of that height. Our function increases, so the smallest value is at the left end of the part. The sum of the areas of the columns is the lower sum, about zero point two two. | 1. At "four equal parts" [չորս հավասար մասի] three ticks cut the segment.<br>2. At "the smallest value of the function" [ֆունկցիայի ամենափոքր արժեքը] over the last part a dot runs along the graph and stops at the lowest place.<br>3. At "build a column" [կառուցենք այդ բարձրությամբ սյուն] the four BLUE columns, one by one; the first has height 0 and is only a thick line on the axis.<br>4. At "at the left end" [մասի ձախ ծայրում է] dots on the four left ends, the heights over the columns.<br>5. At "The sum of the areas" [Սյուների մակերեսների գումարը] the heights fly into the sum on the panel.<br>6. At "about zero point two two" [մոտ զրո ամբողջ] the BLUE mark goes onto the scale. | `0`, `1/16`, `4/16`, `9/16`; `(0 + 1/16 + 4/16 + 9/16) · 1/4 = 14/64`; `14/64 ≈ 0,22` |
| `upper` | Now let us take the largest values, at the right ends. The columns already cover the whole area, and the upper sum is about zero point four seven. The area is between these two numbers. These are Darboux's sums. In general we build them not with the values at the ends of a part, but with the exact lower and upper bounds. | 1. At "the largest values" [ամենամեծ արժեքները] dots on the four right ends.<br>2. At "cover the whole area" [ծածկում են ամբողջ մակերեսը] four ORANGE columns behind the BLUE ones, the sum on the panel.<br>3. At "about zero point four seven" [մոտ զրո ամբողջ] the ORANGE mark on the scale.<br>4. At "between these two numbers" [այս երկու թվի միջև] a pale mark for the area between the two, without a number.<br>5. At "These are Darboux's sums" [Սրանք Դարբուի գումարներն են] the names 's: lower sum' and 'S: upper sum' at the scale.<br>6. At "not with the values at the ends" [ոչ թե մասի ծայրերի արժեքներով] an inset: one part of another, wavy graph whose lowest and highest places are inside; the values at its ends are crossed out in INK.<br>7. At "exact lower and upper bounds" [ճշգրիտ ստորին և վերին եզրերով] a BLUE and an ORANGE level touch the graph, `m_i = inf f` and `M_i = sup f`. | `(1/16 + 4/16 + 9/16 + 16/16) · 1/4 = 30/64`; `30/64 ≈ 0,47`; `m_i = inf f`, `M_i = sup f` |
| `point_ask` | Let us add one more point of division, wherever you want. What will happen to the two sums? First option: both will grow, because there are more columns. Second: the lower one will not fall, the upper one will not grow. Third: it can also be the other way round, depending on the place of the point. Pause and think. | 1. At "one more point" [ևս մեկ կետ] a loose tick with a question mark wanders under the axis and does not settle.<br>2. At "What will happen" [Ի՞նչ կլինի] the question card.<br>3. At "First option" [Առաջին տարբերակ] option a: two arrows up.<br>4. At "Second: the lower one" [Երկրորդ՝ ստորինը] option b: BLUE up or equal, ORANGE down or equal.<br>5. At "Third: it can also" [Երրորդ՝ կարող է] option c: arrows both ways with the wandering tick.<br>6. At "Pause and think" [Դադար տվեք] the pause sign with its ring, 6 s. | none |
| `point_answer` | The second is right. Let us take the crudest division, one part. The sums are zero and one. Let us add the point in the middle. In the right half the smallest value went up, in the left half the largest came down: one eighth and five eighths. Wherever we put the point, the smallest value on a piece cannot be lower than on the whole part. And the new columns stand in the place of the old one, not beside it. | 1. At "The second is right" [Ճիշտ է երկրորդը] the check on b; the card shrinks to its three letters.<br>2. At "the crudest division" [ամենակոպիտ տրոհումը] all ticks go; one part, the BLUE column has height 0, the ORANGE one is the whole square.<br>3. At "The sums are zero and one" [Գումարները զրո և մեկ են] the marks go to the two ends of the scale.<br>4. At "the point in the middle" [մեջտեղի կետը] a tick at 1/2.<br>5. At "In the right half" [Աջ կեսում] the right BLUE half rises to 1/4; at "in the left half" [ձախ կեսում] the left ORANGE half drops to 1/4.<br>6. At "one eighth and five eighths" [մեկ ութերորդ և հինգ ութերորդ] both sums on the panel, the marks have moved towards each other.<br>7. At "Wherever we put the point" [Որտեղ էլ դնենք կետը] the tick glides to 1/4, to 3/4 and back, the columns and marks follow live; neither mark ever crosses its old place, which stays as a MUTED line. An INK cross on c.<br>8. At "in the place of the old one" [հին սյան տեղում են] the outline of the old column round the two new ones; an INK cross on a. | `0`, `1`; `1/2 · 1/4 = 1/8`, `1/2 · 1/4 + 1/2 · 1 = 5/8`; at 1/4: `s = 3/64`, `S = 49/64`; at 3/4: `s = 9/64`, `S = 43/64` |
| `any_two` | So no lower sum is greater than any upper one, even for different divisions. Let us unite the points of the two divisions. The lower one will not fall, the upper one will not grow, and for the same division the lower one is not greater than the upper one. On the scale the lower sums are below, the upper ones above. | 1. At "no lower sum is greater" [ոչ մի ստորին գումար մեծ չէ] two rulers under the plot: three equal parts with the BLUE columns of `s_1`, four equal parts with the ORANGE columns of `S_2`.<br>2. At "Let us unite the points" [Միավորենք] the ticks of both rulers drop onto one, seven points, six parts.<br>3. At "The lower one will not fall" [Ստորինը չի փոքրանա] `s_1 ≤ s`, at "the upper one will not grow" [վերինը չի մեծանա] `S ≤ S_2`.<br>4. At "for the same division" [նույն տրոհման դեպքում] the middle link `s ≤ S` closes the chain.<br>5. At "On the scale" [Սանդղակի վրա] many BLUE marks of other divisions appear low on the scale, many ORANGE ones high; a clean gap between them. | `s_1 ≤ s ≤ S ≤ S_2`; `s_1 ≈ 0,185`, `s ≈ 0,243`, `S = 0,4375`, `S_2 ≈ 0,469` |
| `gap_ask` | The difference of the two sums is the area of the red rectangles, exactly one quarter. Now let us halve every part. The rectangles will be narrower and lower, but twice as many. What will the red area become? First option: it stays one quarter. Second: one eighth. Third: one sixteenth. Pause and think. | 1. At "The difference of the two sums" [Երկու գումարների տարբերությունը] back to four parts; the pieces between the BLUE and the ORANGE tops turn RED, on the scale the piece between the marks.<br>2. At "exactly one quarter" [ճիշտ մեկ քառորդ] the exact subtraction on the panel.<br>3. At "let us halve every part" [յուրաքանչյուր մասը կիսենք] four new MUTED ticks; **the rectangles do not change yet.**<br>4. At "narrower and lower" [ավելի նեղ և ավելի ցածր] on the panel 'width', 'height' with arrows down, at "twice as many" [կրկնակի շատ] 'number × 2'. No small rectangles: a picture of one split rectangle shows the answer.<br>5. At "What will the red area" [Որքա՞ն կդառնա] the question card.<br>6. At "First option" [Առաջին տարբերակ] a, at "Second: one eighth" [Երկրորդ՝ մեկ ութերորդ] b, at "Third: one sixteenth" [Երրորդ՝ մեկ տասնվեցերորդ] c.<br>7. At "Pause and think" [Դադար տվեք] the pause sign, 7 s. | `30/64 - 14/64 = 16/64`, `16/64 = 1/4`; `1/4`, `1/8`, `1/16` |
| `slide` | One eighth. And this can be seen without computing. The function increases, that is why each red rectangle starts at the height where the one before it ended. Let us slide them to the left, one after another. The first is already in place. The second stands on it, the third on the second, and so on up to the last. | **The high point.**<br>1. At "One eighth" [Մեկ ութերորդ] the check on b; eight parts, eight RED rectangles; the BLUE and ORANGE columns pale to outlines.<br>2. At "where the one before it ended" [որտեղ վերջացավ նախորդը] short dashed levels run from the top of each rectangle to the bottom of the next one.<br>3. At "Let us slide them to the left" [Սահեցնենք դրանք ձախ] an empty column outline over the first part, from 0 to 1.<br>4. At "The first is already" [Առաջինն արդեն] the first rectangle pulses, it does not move.<br>5. At "The second stands on it" [Երկրորդը կանգնում է] the second glides left, 1,6 s, and lands; a MUTED ghost stays behind. At "the third on the second" [երրորդը՝ երկրորդի վրա] the third, 1,6 s.<br>6. At "and so on" [և այդպես մինչև վերջինը] the other five, about 0,85 s each. **The voice is over before they are: 3 s of silence belong to this beat.** | `204/512 - 140/512 = 64/512`, `64/512 = 1/8` |
| `column` | No empty place is left and nothing overlaps: the eight rectangles became one column. Its width is that of one part, and its height is the whole growth of the function, from zero to one. When we halve the parts, the width is halved, the height is not. If the rectangles only became narrower, one quarter would remain. And the third option forgets that there are twice as many of them. With n equal parts the difference is exactly one over n. | 1. At "No empty place" [Ո՛չ բաց տեղ մնաց] the seams light up and vanish, one RED column.<br>2. At "Its width" [Դրա լայնությունը] a brace below, `1/8`; at "its height" [իսկ բարձրությունը] a brace at the left from f(0) to f(1).<br>3. At "When we halve the parts" [Մասերը կիսելիս] the finished column of four parts beside it for comparison: width 1/4, height 1, then 1/8, height 1.<br>4. At "only became narrower" [միայն նեղանային] on the panel one RED rectangle becomes two of the same height: the area is the same; an INK cross on a.<br>5. At "And the third option" [Իսկ երրորդ տարբերակը] one old RED rectangle with the two new ones inside it: half as wide, their heights add up to the old one, together exactly half of it; the count under c; an INK cross on c.<br>6. At "With n equal parts" [Էն հավասար մասի դեպքում] ten parts, the rectangles slide all at once into a column of width 1/10; the frame `S - s = 1/n`. | `1/4 · 1 = 1/4`, `1/8 · 1 = 1/8`; `4 · 1/16 = 1/4`, `8 · 1/64 = 1/8`; n = 10: `s = 0,285`, `S = 0,385`, `S - s = 1/10`; `S - s = 1/n` |
| `parts_ask` | Now you compute. At least how many equal parts are needed for the difference to be less than one hundredth? Pause and compute. | 1. At "Now you compute" [Հիմա հաշվեք դուք] everything but `S - s = 1/n` dims.<br>2. At "how many equal parts" [քանի՞ հավասար մաս] `n = ?`, at "less than one hundredth" [մեկ հարյուրերորդից փոքր] the condition.<br>3. At "Pause and compute" [Դադար տվեք] the pause sign, 5 s. | `S - s = 1/n`, `S - s < 1/100` |
| `parts_answer` | One hundred and one. With a hundred parts the difference is exactly one hundredth, and it has to be less. With many parts we can make it as small as we like. | 1. At "One hundred and one" [Հարյուր մեկ] `n = 101`.<br>2. At "With a hundred parts" [Հարյուր մասի դեպքում] the plot with n = 100: the two staircases as outlines without inner borders, the RED band almost a line; both sums on the panel.<br>3. At "it has to be less" [պետք է ավելի փոքր] the two lines for 100 and 101 under each other.<br>4. At "as small as we like" [որքան ասես փոքր] on the scale the RED piece shrinks towards one point; the two marks never meet. | `n = 101`; `s = 0,32835`, `S = 0,33835`; `1/100 = 1/100`, `1/101 < 1/100` |
| `criterion` | Here is the general rule for a bounded function. We refine the division so that the length of the longest part tends to zero. If the difference of the two sums also tends to zero, exactly one number remains between them: the definite integral. If it does not, the integral does not exist. In our example the area is one third. | 1. At "the general rule" [ընդհանուր կանոնը] a card, 'f is bounded on [a, b]'.<br>2. At "the longest part" [ամենաերկար մասի] an uneven division of the axis; its longest part is lit and named `λ`; points are added, each time the longest part is cut and the light jumps to the new longest one.<br>3. At "the difference of the two sums" [երկու գումարների տարբերությունն] the formula, built in three pieces, 'theorem 2.2' small beside it.<br>4. At "exactly one number" [ճիշտ մեկ թիվ] on the scale the RED piece closes round one point, then the sign of the integral.<br>5. At "the integral does not exist" [ինտեգրալը գոյություն չունի] the second line of the card.<br>6. At "one third" [մեկ երրորդ] back on the plot: two short lines say why, and the hook's question mark on the scale becomes 1/3. | `lim (S - s) = 0, λ → 0`; `s = 1/3 - 1/(2n) + 1/(6n²)`, `S = s + 1/n`; `1/3` |
| `between` | If in the parts we take the values of the function at any points, the resulting Riemann sum will also be between the same two sums and will tend to the same number. | 1. At "the values of the function" [ֆունկցիայի արժեքները] four parts, a point in each, columns with INK outline through the graph; the points move about inside their parts.<br>2. At "Riemann sum" [Ռիմանի գումարն] an INK mark `σ` on the scale moves with them, always between the BLUE and the ORANGE one; the points stop at the middles.<br>3. At "will tend to" [կձգտի] the marks close and carry it along. | `s ≤ σ ≤ S`; `σ = 21/64`, `21/64 ≈ 0,33` |
| `dirichlet_ask` | Dirichlet's function is one at rational points and zero at irrational points. Let us divide the segment from zero to one into a thousand equal parts. What are the lower and the upper sum equal to? And if we refine further? Pause and think. | 1. At "Dirichlet's function" [Դիրիխլեի ֆունկցիան] the plot is empty; its graph as two rows of INK dots, at height 1 and at height 0, with the two-line formula.<br>2. At "a thousand equal parts" [հազար հավասար մասի] a comb of ticks and `n = 1000`; no columns.<br>3. At "What are the lower" [Ինչի՞ են հավասար] `s = ?`, `S = ?`; the scale is empty.<br>4. At "if we refine further" [եթե ավելի մանրացնե՞նք] 'and with more parts?' under them.<br>5. At "Pause and think" [Դադար տվեք] the pause sign, 7 s. | `χ(x) = 1`, `χ(x) = 0`; `n = 1000` |
| `dirichlet_answer` | The lower one is zero, the upper one is one, however much we refine. Every part contains both rational and irrational points. The red rectangles become narrower but not lower, and together they always fill the whole square. The function is bounded, but its integral does not exist. | 1. At "The lower one is zero" [Ստորինը զրո է] the BLUE mark at 0, at "the upper one is one" [վերինը՝ մեկ] the ORANGE mark at 1, the whole scale between them RED.<br>2. At "Every part contains" [Ցանկացած մասում կան] a lens over one narrow part: a dot above and a dot below in it.<br>3. At "The red rectangles become narrower" [Կարմիր ուղղանկյունները նեղանում են] ten, twenty, forty rectangles of full height; the scale does not move.<br>4. At "fill the whole square" [լցնում են ամբողջ քառակուսին] they stand side by side, the square is RED; the count on the panel. No slide here: there is nothing to stack.<br>5. At "The function is bounded" [Ֆունկցիան սահմանափակ է] 'bounded' with a check, at "does not exist" [գոյություն չունի] 'integrable' with an INK cross. | `s = 0`, `S = 1`; `1000 · 1/1000 · 1 = 1`; `S - s = 1` |
| `slip_ask` | Now find the slip. A student says: Dirichlet's function is not continuous and is not integrable, so no function with a discontinuity is integrable. Find a counterexample. Pause and think. | 1. At "find the slip" [գտեք սխալը] the heading 'Find the slip'.<br>2. At "A student says" [Ուսանողն ասում է] the claim in a speech frame, in two lines; the word 'so' [ուրեմն] between them pulses when it is said.<br>3. At "a counterexample" [հակաօրինակ] empty axes with a pencil sign.<br>4. At "Pause and think" [Դադար տվեք] the pause sign, 7 s. | none |
| `spike` | One example does not make a rule. Let us take a function that is one at one point and zero at all others. The lower sum is zero, and in the upper one only the columns of the parts that contain this point remain, two at most. When we refine, they become narrower, and the difference tends to zero. There is a discontinuity, but the function is integrable. | 1. At "One example" [Մեկ օրինակից] the word 'so' of the claim is crossed out in INK.<br>2. At "one at one point" [մեկ կետում մեկ է] the graph: the axis with a hole at 1/2 and a dot at height 1.<br>3. At "The lower sum is zero" [Ստորին գումարը զրո է] the BLUE mark at 0.<br>4. At "only the columns of the parts" [միայն այդ կետը պարունակող մասերի] five parts: one column of width 1/5.<br>5. At "two at most" [ամենաշատը երկուսը] twenty parts: the point is a common end, two columns; the bound with 2λ.<br>6. At "they become narrower" [դրանք նեղանում են] a hundred parts; the ORANGE mark comes down to the BLUE one.<br>7. At "There is a discontinuity" [Խզում կա] an INK check at 'integrable'; small under it 'not the only counterexample', for everybody who thought of a jump. | `s = 0`; n = 5: `S = 1/5`; n = 20: `S = 2/20`; n = 100: `S = 2/100`; `S - s ≤ 2λ` |
| `jumps` | And if there are infinitely many discontinuities? This increasing function has infinitely many jumps, and the parts are not equal either. But again each rectangle starts where the one before it ended. Let us slide them to the left: all fit into a column as wide as the longest part. When we refine, it becomes narrower. So any function increasing on a segment is integrable. | 1. At "infinitely many discontinuities" [խզումներն անվե՞րջ շատ են] the staircase `f(x) = 1/[1/x]`: 1 on (1/2, 1], 1/2 on (1/3, 1/2], 1/3 on (1/4, 1/3], ..., smaller and smaller steps towards 0.<br>2. At "the parts are not equal" [մասերն էլ հավասար չեն] the division 0; 0,1; 0,22; 0,3; 0,45; 0,75; 1, the longest part lit as λ, the RED rectangles.<br>3. At "where the one before it ended" [որտեղ վերջացավ նախորդը] the dashed levels of `slide` return.<br>4. At "Let us slide them to the left" [Սահեցնենք ձախ] a frame of width λ and height f(b) - f(a) at the left; four rectangles glide into it, about 1,2 s each. They are left-aligned and do not fill it: that is why the sign is 'at most'.<br>5. At "as wide as the longest part" [ամենաերկար մասի լայնությամբ] the width of the frame and the longest part pulse together; the inequality.<br>6. At "it becomes narrower" [այն նեղանում է] the longest parts are cut, the frame narrows.<br>7. At "any function increasing" [աճող ցանկացած ֆունկցիա] 'theorem 3.4' at the bottom. | `S - s ≤ λ(f(b) - f(a))`; `S - s ≈ 0,21`, `λ = 0,3`, `0,21 < 0,3` |
| `task_ask` | Now it is your turn. Let us take the function one over x on the segment from one to two. At least how many equal parts are needed for the difference of the upper and lower sums to be less than one tenth? Pause and think. | 1. At "your turn" [ձեր հերթն է] the task card and new axes.<br>2. At "one over x" [մեկ բաժանած իքս] the falling graph from (1, 1) to (2, 1/2); the area under it is pale.<br>3. At "how many equal parts" [քանի՞ հավասար մաս] `n = ?`, at "less than one tenth" [մեկ տասներորդից փոքր] the condition; below it 'the sums need not be computed'.<br>4. At "Pause and think" [Դադար տվեք] the pause sign, 7 s. | `f(x) = 1/x`, `f(1) = 1`, `f(2) = 1/2`; `S - s < 1/10` |
| `task_answer` | Six. This function decreases, so we slide the rectangles to the right. The width of the column is one over n, its height is one minus one half. You get eleven if you take the height as one. With five parts the difference is exactly one tenth, with six it is already less. The area is caught, although we do not have a formula for it yet. | 1. At "Six" [Վեց] `n = 6`.<br>2. At "This function decreases" [Այս ֆունկցիան նվազում է] six parts with their RED rectangles.<br>3. At "to the right" [սահեցնում ենք աջ] five of them glide to the right, 0,8 s each; the lowest one is already in place over the last part.<br>4. At "The width of the column" [Սյան լայնությունը] the braces: `1/n`, at "its height" [բարձրությունը] the height.<br>5. At "You get eleven" [Տասնմեկ կստանաք] the wrong line with an INK cross.<br>6. At "With five parts" [Հինգ մասի դեպքում] the lines for 5, at "with six" [վեցի դեպքում] for 6.<br>7. At "The area is caught" [Մակերեսը բռնված է] the scale with both sums, held 1,5 s. | `1 - 1/2 = 1/2`; `S - s = 1/(2n)`; `1/11 < 1/10`; `1/(2·5) = 1/10`, `1/(2·6) = 1/12`, `1/12 < 1/10`; `s ≈ 0,653`, `S ≈ 0,737` |
| `takeaway` | Let us sum up. When a point is added, the lower and upper sums do not move apart. If their difference tends to zero when we refine, the integral exists. For a monotone function this difference fits into one narrow column. Being bounded is not enough, and being continuous is not necessary. | The takeaway card (below), each line with a small moving picture at its left.<br>1. At "When a point is added" [Կետ ավելացնելիս] line 1.<br>2. At "If their difference" [Եթե մանրացնելիս] line 2, framed.<br>3. At "For a monotone function" [Մոնոտոն ֆունկցիայի] line 3; its picture is the slide in small.<br>4. At "Being bounded" [Սահմանափակ լինելը] line 4, at "being continuous" [անընդհատ լինելն] line 5. | `S - s → 0, λ → 0`; `λ(f(b) - f(a))` |
| `closing` | A question to think about at home, write the answer in the comments. The function is zero at irrational points. We write a rational point as an irreducible fraction and replace the numerator by one: at the point two thirds the value is one third. This function is discontinuous at all rational points. Is it integrable? | 1. At "A question to think about" [Մի հարց տանը] the card moves to the left half and stays; the question at the right.<br>2. At "zero at irrational points" [իռացիոնալ կետերում զրո է] the axis from 0 to 1.<br>3. At "replace the numerator" [համարիչը փոխարինում] dots appear for the denominators 2, 3, 4, ... from the highest down.<br>4. At "at the point two thirds" [երկու երրորդ կետում] the dot of 2/3 is lit with its guides.<br>5. At "at all rational points" [բոլոր ռացիոնալ կետերում] all dots pulse once.<br>6. At "Is it integrable" [Ինտեգրելի՞ է այն] a question mark; 'write the answer in the comments' and the credit line, held 2 s. No columns, no scale, nothing that answers. | `f(p/q) = 1/q`; `f(2/3) = 1/3`; `f(1/2) = 1/2` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the next pause sign, at 710 characters a
minute. "Used": where the answer is needed next.

<!-- stops:ma_darboux -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `point_ask` | 100 | 6 | predicts what one more point does to both sums | a) both grow: more columns look like more area, but the new ones stand in the place of the old one. c) anything can happen: how much changes does depend on the point, the direction does not | `any_two`: only with b can two divisions be compared |
| 2 | `gap_ask` | 79 | 7 | predicts the red area for eight parts instead of four | a) 1/4: smaller but more, so it seems to balance; true only if the heights stayed (Dirichlet's function later). c) 1/16: right for one rectangle on average, forgets that there are twice as many | `slide`: the column shows why |
| 3 | `parts_ask` | 71 | 5 | computes the number of parts for less than 1/100 | 100: gives exactly 1/100, not less. 11: from 1/n², the area of one rectangle instead of all n | `parts_answer`, `criterion`: as small as we like |
| 4 | `dirichlet_ask` | 68 | 7 | writes down both sums for a thousand parts and says what refining does | both about 1/2, "half of the points": the sums ask for the lowest and highest value, not for how many points. "They come closer", because it was so for x²: there the rectangles became lower too | `slip_ask`: the student in it argues from this function |
| 5 | `slip_ask` | 37 | 7 | finds a discontinuous function whose gap closes | "the claim is right": from one example a rule was made. A function with a jump as a counterexample is right too | `spike`, `jumps` |
| 6 | `task_ask` | 70 | 7 | carries the column over to a decreasing function on another segment | 11: height taken as 1, as for x². 5: gives exactly 1/10. "Not possible, no formula for the area": the difference does not need one | the final task |

Stop 5 comes soon after stop 4 on purpose: the claim is about the function that is still in the head.

## Takeaway card

1. one more point: s does not fall, S does not grow;
2. S - s goes to 0 when the longest part goes to 0: the integral exists (framed; "if and only if" on the card);
3. monotone function: the whole difference fits into one column, at most λ·|f(b) - f(a)|;
4. bounded: not enough (Dirichlet's function);
5. continuous: not necessary (the spike, the jumps).

## Final task (`task_ask`, `task_answer`)

1/x on [1, 2], difference below 1/10. The student has to turn the picture round: the function falls, the rectangles slide to
the right, the column is 1 - 1/2 high and 1/n wide. So 1/(2n) < 1/10 and n = 6. With six parts the sums are about 0,653 and
0,737; this area has no formula in the course yet at this point (Newton-Leibniz comes in 5.6), and still it is caught.

## Closing question (not answered in the video)

1/q at p/q, 0 at irrational points. The answer is in `BRIEF.md` for us; it is never shown or said. The function has a removable
discontinuity at every rational point, not a jump, so voice and screen say "discontinuous" («խզվում է»), not «թռիչք».

## Rigour, for the build

- **inf and sup.** For x², 1/x and the staircase the exact bounds on a closed part are the values at its ends, because the functions
  are monotone; `upper` says that this is not so in general, and Dirichlet's function needs it.
- **Why the pieces fit.** Rectangle i reaches from f(x_i) to f(x_(i+1)), the next one starts at f(x_(i+1)). On the way to the left
  it crosses nothing: all ORANGE columns left of it end at f(x_i) or lower. For 1/x the same to the right.
- **Equal parts and the criterion.** The slide of `slide` and `column` is for equal parts. The criterion asks for every way of
  refining with λ → 0. For x² this is settled in `jumps`: S - s ≤ λ(f(b) - f(a)) for any increasing function and any division.
  Before that nothing is claimed about unequal parts of x².
- **"Exactly one number remains":** every s is at most every S (`any_two`), so there is a number between all of them; with a
  difference that goes to 0 there cannot be two. The other half of theorem 2.2 (no limit 0, no integral) is stated, not
  proved: with a fixed division the Riemann sums come as close as we like to s and to S (book, 5.2).
- **S and s of x² never meet.** On the scale the marks come close, they are never equal; the readout is not rounded to equality.
- **The spike on a common end** touches two closed parts, therefore 2λ.

## Notes for the build

- The slide appears for the first time in `slide`. The hook, `gap_ask` and the ghosts of the options must not show a column of
  stacked rectangles. The same helper draws it in `slide`, `column` (all at once), `jumps` and, mirrored, `task_answer`.
- In `slide` only the rectangles move. Ghosts stay as thin MUTED outlines, so that at the end the empty row and the full column
  are seen together; hold that picture.
- n = 100 is an outline of the two staircases, no inner borders; the comb of 1000 ticks is a texture, not 1000 lines.
- The staircase of `jumps` is drawn down to a step of about 1/25, below that a short solid wedge; three dots at 0. Its value at
  a jump is the lower one (filled dot at the right end of a step).
- Pause sign: a ring that runs out, in the same place in all six stops.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Մակերեսը՝ բռնված երկու գումարի միջև |
| scale | s՝ ստորին գումար / S՝ վերին գումար |
| `point_ask` | Եվս մեկ կետ. ի՞նչ կլինի / ա) երկուսն էլ կմեծանան / բ) s-ը չի փոքրանա, S-ը չի մեծանա / գ) կարող է և հակառակը լինել / Դադար տվեք և մտածեք |
| `gap_ask` | լայնությունը / բարձրությունը / քանակը × 2 / Որքա՞ն կդառնա կարմիր մակերեսը |
| `parts_ask` | Առնվազն քանի՞ մաս / Դադար տվեք և հաշվեք |
| `criterion` | f-ը սահմանափակ է [a, b] հատվածում / λ՝ ամենաերկար մասի երկարությունը / այն և միայն այն դեպքում, երբ / Թեորեմ 2.2 / Հակառակ դեպքում ինտեգրալը գոյություն չունի |
| `between` | σ՝ Ռիմանի գումար |
| `dirichlet_ask`, `dirichlet_answer` | Դիրիխլեի ֆունկցիան / ռացիոնալ / իռացիոնալ / Իսկ եթե մասերն ավելի շատ լինե՞ն / սահմանափակ է / ինտեգրելի չէ |
| `slip_ask` | Գտեք սխալը / Դիրիխլեի ֆունկցիան անընդհատ չէ և ինտեգրելի չէ / ուրեմն / խզում ունեցող ոչ մի ֆունկցիա ինտեգրելի չէ |
| `spike` | Խզում կա, բայց ինտեգրելի է / Սա միակ հակաօրինակը չէ |
| `jumps` | Թեորեմ 3.4. հատվածում մոնոտոն ֆունկցիան ինտեգրելի է |
| `task_ask` | Ձեր հերթն է / Գումարները հաշվել պետք չէ |
| takeaway card | Նոր կետ՝ s-ը չի փոքրանում, S-ը չի մեծանում / Ինտեգրալը գոյություն ունի այն և միայն այն դեպքում, երբ / Մոնոտոն ֆունկցիա՝ ամբողջ տարբերությունը մեկ նեղ սյան մեջ է / Սահմանափակ լինելը բավարար չէ / Անընդհատ լինելն անհրաժեշտ չէ |
| closing card | Մի հարց տանը մտածելու համար / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5870 characters, 8:58 with 42 s of silence (39 s in the six stops, 3 s in `slide`), counted at 710 characters a
minute for the voice alone. The two finished standalone videos came out at 711 and 741 characters a minute with all their
pauses included; at those rates this one takes 8:15 or 7:55.

If the voiced cut runs over, the first things to go: "If the rectangles only became narrower, one quarter would remain" in
`column` (the screen says it), then the last sentence of `parts_answer`.

## Changed against the brief

1. **A new stop 2 right before the high point:** four parts give exactly 1/4, what do eight give? The brief goes straight into the
   slide. The question sets smaller against more, its two wrong options are real mistakes, and the slide becomes the answer to
   something the viewer has just decided. So there are six stops instead of five.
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
8. **The value 1/3 gets a reason** on the screen: s = 1/3 - 1/(2n) + 1/(6n²), S = s + 1/n.
