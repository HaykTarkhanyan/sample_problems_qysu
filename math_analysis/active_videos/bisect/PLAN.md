# A root we can catch without a formula: Bolzano-Cauchy (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_bisect.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`; what was changed against the brief is listed at the end. Not reviewed and not seen by the owner yet. Coordinates and sizes
are decided in the build.

`python -I math_analysis/active_videos/bisect/check_numbers.py` (about 1 s) computes every number of the last column and the numbers
spoken in words, looks up all anchors in both texts, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Ինչպե՞ս բռնել արմատն առանց բանաձևի» (How to catch a root without a formula). Other candidate, closer to the
brief: «Արմատ, որը կարող ենք բռնել, բայց չենք կարող անվանել» (A root we can catch but not name).

**After the video the student can:**

1. prove that an equation has a root in a segment, and catch it by halving: keep the half with different signs at its ends;
2. say how many halvings a given error needs;
3. explain why a root exists at all: nested segments, continuity, "not positive" from the left and "not negative" from the right;
4. break the theorem by dropping continuity or the line without gaps;
5. turn "two things must meet" into a zero of a difference.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, theorems 2.1 and 2.2 of 3.2.1, the first proof (PDF pages 76-78). The examples are
ours. The book has no figure here.

## The thread

At first we see no graph, only values, so only signs can decide. The student makes two halvings blind; then the graph is uncovered and
the same halvings run again through a magnifier. The same process then meets a graph with a jump and a line with a gap, and catches what is
missing there. In the end the student gets two functions instead of one and has to make one out of them.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | minus: a negative value, its sign, the part of a graph below the axis, the end of a segment where the value is negative |
| ORANGE | plus: the same for positive values |
| INK | words, formulas, the segment, the root; also curves whose sign is not the subject (the two days of the hiker, cos x and x) |
| RED | only what is broken: the jump, the missing value of 1/x, the gap at √2, the cross on a wrong answer |
| MUTED | axes, ticks, guides, the grey sheet that covers a graph, ghosts |

**A graph changes its colour where it crosses the axis,** so a root is the place where BLUE meets ORANGE. When the axis moves (`between`), the
graph is coloured anew. **A glow means "the value here is zero", proved or found:** the common point c is a hollow INK ring until
`limit_answer` fills it. During a stop all values stand in INK.

## Fixed places on the screen

- **The window,** left, about 60 % of the width: the plot with its axis. In the halvings it is the magnifier: whatever segment we keep, it
  fills the window.
- **The ruler,** a thin line under the window: always the whole first segment, the kept piece as a thick INK bar on it. So nobody gets lost
  in the magnifier.
- **The right column:** one block at a time: values, a card, or in a stop the question. The pause sign with its ring stands at the bottom
  of this column.

**The pause, the same in all videos of the series:** the sign comes with the words "Pause the video", the ring starts after the last
syllable and runs the full length. During it nothing moves but the ring, and everything the task needs is on the screen.

## The curves (exact)

| where | function | why this one |
|-------|----------|--------------|
| halving | f(x) = x³ + x - 1 on [0, 1] | -1 and 1 at the ends, increasing, one root ≈ 0,68233, irrational, so no midpoint ever hits it |
| free graph: `pen`, `theorem`, `between` | g(x) = 0,9 sin(2,2x) + (x - 2)/2 on [0, 4] | starts at -1, ends at ≈ 1,53, three zeros; halving catches the one at ≈ 2,68. Shown without numbers, with the letters a, b |
| same signs | (x - 1/2)² - 1/16 and (x - 1/2)² + 1/16 on [0, 1] | the same parabola, moved up by 1/8: two zeros, no zero |
| jump | -1 for x < 0,3 and 1 for x ≥ 0,3 on [-1, 1] | the jump is not at a midpoint, so the halving really has to run |
| hiker, day 1 | line through (8; 0), (11; 3/5), (12; 3/5), (18; 1) | a rest from 11 to 12; the path has the length 1 |
| hiker, day 2 | line through (8; 1), (10; 9/10), (13; 3/10), (14; 3/10), (18; 0) | slow, fast, a rest, slow; the two meet once, at 11:30 at 3/5 of the path, during the rest of day 1. Neither the middle of the day nor of the path |

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below).

<!-- beats:ma_bisect -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | A hiker leaves a village at eight in the morning and at six in the evening reaches a hut on the mountain. The next day, at the same hours, they come down by the same path. Is there a moment of the day at which the hiker is at the same place on both days? First option: always. Second: only if the speed is the same. Third: it depends on where they rested. Pause the video and choose. | 1. At "at eight in the morning" [առավոտյան ութին] a slope with one path, the village below, the hut above; a filled dot leaves the village, a clock shows 8:00.<br>2. At "reaches a hut" [հասնում լեռան տնակ] the dot arrives, the clock shows 18:00; the dot fades.<br>3. At "The next day" [Հաջորդ օրը] a hollow dot goes from the hut to the village, the clock runs from 8:00 to 18:00 again. **The two dots are never on the screen together.**<br>4. At "a moment of the day" [օրվա այնպիսի պահ] the question; the picture stands still from here on.<br>5. At "First option" [Առաջին տարբերակ] option 1, at "Second" [Երկրորդ] option 2, at "Third" [Երրորդ] option 3.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 6 s. | 8:00, 18:00 |
| `pen` | Keep your answer, we will check it near the end. This graph starts below the axis, ends above it, and the pen does not leave the paper. It seems that it must cross the axis. But why, and how do we find a crossing point? | 1. At "Keep your answer" [Պահեք ձեր պատասխանը] the question of the hook shrinks into a small tag in the corner and goes at the end of the beat.<br>2. At "starts below the axis" [սկսվում է առանցքից] the axis; a pen point draws the free graph from left to right, BLUE below the axis, ORANGE above it.<br>3. At "does not leave" [գրիչը թղթից] the pen is in the middle of the graph; 'continuous'. It arrives at the right end with the last word of the sentence.<br>4. At "must cross" [անպայման հատում է] hollow rings at the three crossings.<br>5. At "But why" [Բայց ինչո՞ւ] 'Why?', at "how do we find" [ինչպե՞ս գտնել] 'How do we find one?' | none |
| `equation` | Take the function x cubed plus x minus one. Where is it zero? We have no simple formula at hand, but we can compute values: when x is zero, we get minus one, when x is one, we get one. Let us assume that the root is in this segment, and catch it. | 1. At "x cubed" [իքս խորանարդ] the formula, under it 'continuous'.<br>2. At "Where is it zero" [Որտե՞ղ է այն զրո] the equation; 'root: a point where f is zero'. In the window the axis from 0 to 1 under a grey sheet with '?': the graph is covered.<br>3. At "no simple formula" [Պարզ բանաձև] 'x = ?'.<br>4. At "minus one, when" [մինուս մեկ, երբ] on the sheet the BLUE point (0, -1) with its minus.<br>5. At "we get one" [է՝ մեկ] the ORANGE point (1, 1) with its plus.<br>6. At "Let us assume" [Ենթադրենք] 'assumption: the root is between 0 and 1', with a dashed frame that stays until `nested`. | `f(x) = x^3 + x - 1`, `x^3 + x = 1`, `f(0) = -1`, `f(1) = 1` |
| `first_half` | The midpoint is one half, the value there is minus three eighths. At the ends of the left half there are two minuses, at the ends of the right half a minus and a plus. We keep the half with different signs, the right one, and stretch it to the full width. | 1. At "The midpoint" [Միջնակետը] a tick at 1/2, 'midpoint'.<br>2. At "minus three eighths" [մինուս երեք ութերորդ] the BLUE point with its minus and the calculation; under it, small: 'if the value at a midpoint is zero, the root is found'.<br>3. At "two minuses" [երկու մինուս է] a bracket over the left half with its two signs, at "a minus and a plus" [մինուս և պլյուս] over the right half.<br>4. At "the right one" [աջը] the left half goes dark.<br>5. At "stretch it" [ձգում ամբողջ] the right half grows to the full width of the window, still under the sheet; the ruler comes in with the bar on [1/2, 1]. | `(0 + 1) / 2 = 1/2`, `f(1/2) = 1/8 + 1/2 - 1 = -3/8` |
| `halve_ask` | Now halve twice yourselves. The values are on the screen. After the second halving, which half will you keep, the left or the right one? And after the third? Pause the video and choose. | 1. At "halve twice" [երկու անգամ կիսեք] two empty lines: 'halving 2: ?', 'halving 3: ?'. The segment [1/2, 1] fills the window with - and + at its ends.<br>2. At "The values are on the screen" [Արժեքներն էկրանին են] a small table with the three possible midpoints, **all in INK, not drawn in the window.**<br>3. At "the left or the right one" [ձա՞խը, թե՞ աջը] 'left or right?' beside both lines.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 8 s. | `f(5/8) = -67/512`, `f(3/4) = 11/64`, `f(7/8) = 279/512` |
| `zoom` | The left one, then the right one. Whoever began with the right one kept two pluses. Now let us uncover the graph and look from the beginning, through a magnifier. At one half there is a minus: the kept right half stretches to the full width. At three quarters there is a plus, we keep the left one. At five eighths there is a minus, we keep the right one. And once more. The graph looks more and more like a straight line. | **High point 1: one run, about 16 s.**<br>1. At "The left one" [Ձախը] 'left' on the first line, at "then the right one" [հետո՝ աջը] 'right' on the second; the values they used get their colours.<br>2. At "two pluses" [երկու պլյուս] the piece [3/4, 1] with two pluses and a cross.<br>3. At "uncover the graph" [բացենք գրաֆիկը] the window goes back to [0, 1], the sheet is pulled away, the graph is there, BLUE and ORANGE.<br>4. At "At one half" [Մեկ երկրորդում] the point, its sign, the left half goes dark, the right half grows to the full width. The same at "At three quarters" [Երեք քառորդում] and at "At five eighths" [Հինգ ութերորդում]. The bar on the ruler halves with every step.<br>5. At "And once more" [Եվ ևս մեկ անգամ] the fourth step, at 11/16: plus, the left half.<br>6. At "like a straight line" [նմանվում ուղղի] the chord appears for a moment as a thin MUTED line on the graph. Held 2 s. | `f(1/2) < 0`, `f(3/4) > 0`, `f(5/8) < 0`, `f(11/16) = 51/4096 > 0` |
| `count_ask` | The length of the segment became one half, then one quarter, and so on. The root is inside, so the error is smaller than this length. At least how many halvings are needed for the segment to be shorter than one thousandth? Pause the video and compute. | 1. At "became one half" [դարձավ մեկ երկրորդ] a table 'halvings, length' with the four lines we have; dots under it. **No general formula.**<br>2. At "the error is smaller" [սխալանքը փոքր է] in the window an arbitrary point of the segment with an arrow to the crossing: 'we may name any point of the segment as the root: error < length'.<br>3. At "how many halvings" [քանի՞ կիսում] 'at least how many halvings?', at "one thousandth" [մեկ հազարերորդից] 'length < 1/1000'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 8 s. | `1/2`, `1/4`, `1/8`, `1/16`, `1/1000` |
| `count_answer` | Ten. Two to the tenth power is one thousand and twenty-four, to the ninth only five hundred and twelve. Five hundred steps are not needed: each time what is left is halved. Let us go on to the tenth halving, looking only at the signs. And now the root is caught without a formula: about zero point six hundred and eighty-two. | 1. At "Ten" [Տասը] 10 in the place of the question.<br>2. At "one thousand and twenty-four" [հազար քսանչորս] the general length and the line for ten, at "five hundred and twelve" [հինգ հարյուր տասներկու] the line for nine with its cross.<br>3. At "Five hundred steps" [Հինգ հարյուր քայլ] 'n = 500' with a cross.<br>4. At "Let us go on" [Շարունակենք] the magnifier runs again: halvings 5 to 10, one a second, with a counter; the graph is almost straight, the bar on the ruler is a point.<br>5. At "is caught" [բռնված է] both ends of the last segment, exact and as decimals, the crossing glows.<br>6. At "about zero point" [մոտ զրո ամբողջ] the root. Held 2 s. | `1/2^n`, `2^10 = 1024`, `1/1024 < 1/1000`, `2^9 = 512`, `1/512 > 1/1000`; `698/1024 ≈ 0,68164`, `699/1024 ≈ 0,68262`, `x ≈ 0,682` |
| `nested` | Until now we assumed that the root exists. Let us prove it. The segments lie inside one another, their length tends to zero. By the lemma on nested segments they have exactly one common point, c, and both ends tend to this point. | 1. At "we assumed" [ենթադրում էինք] the dashed frame with the assumption comes back and pulses.<br>2. At "Let us prove" [Ապացուցենք] the frame opens; the general case: 'f continuous on [a, b]', the signs at the ends; small: 'no midpoint is a zero, otherwise we are done'.<br>3. At "inside one another" [մեկը մյուսի մեջ] the segments as bars under each other, BLUE left ends, ORANGE right ends; at "tends to zero" [ձգտում է զրոյի] the length.<br>4. At "exactly one common point" [ճիշտ մեկ ընդհանուր կետ] a thin vertical line through all bars, on the axis the hollow INK ring c; the name of the lemma.<br>5. At "both ends tend" [երկու ծայրն էլ] the ends run along the axis to c. **No graph near c and no value there.** | `f(a) < 0 < f(b)`, `b_n - a_n = (b - a) / 2^n`, `a_n → c`, `b_n → c` |
| `limit_ask` | At the left ends the values are negative. The function is continuous, so they tend to the value at the point c. What can we say about this value? First: it is negative. Second: it is not positive. Third: nothing. Pause the video and choose. | 1. At "the values are negative" [արժեքները բացասական են] BLUE points over the left ends a_n, all below the axis. The strip around c is covered by the grey sheet.<br>2. At "The function is continuous" [Ֆունկցիան անընդհատ է] the reason with its arrow; the points walk towards the sheet and disappear under it.<br>3. At "What can we say" [Ի՞նչ կարող ենք ասել] 'f(c) = ?'.<br>4. At "First" [Առաջին] option 1, at "Second" [Երկրորդ] option 2, at "Third" [Երրորդ] option 3.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 6 s. | `f(a_n) < 0`, `f(a_n) → f(c)`; `f(c) < 0`, `f(c) <= 0` |
| `limit_answer` | The second. The limit of negative numbers can also be zero. And at the right ends the values are positive, so the same number is not negative either. Neither positive nor negative: at the point c the value is zero. | 1. At "The second" [Երկրորդը] the check on option 2.<br>2. At "can also be zero" [կարող է և զրո լինել] an example: BLUE points climb to the axis and never reach it; the cross on option 1.<br>3. At "at the right ends" [աջ ծայրերում] ORANGE points over the right ends b_n, the same argument from above.<br>4. At "Neither positive" [Ո՛չ դրական] both inequalities side by side, at "the value is zero" [արժեքը զրո է] the result; the sheet goes, the ring c is filled and glows. | `-1/n < 0`, `-1/n → 0`; `f(b_n) > 0`, `f(c) >= 0`, `f(c) <= 0`, `f(c) = 0` |
| `theorem` | This is the first theorem of Bolzano and Cauchy. If a function is continuous on the segment a, b and takes values of different signs at the ends, then there exists at least one inner point c where it is zero. Halving catches one of these points. And if the signs are equal, the theorem says nothing. | The card is built piece by piece beside the free graph of `pen` with the letters a, b.<br>1. At "the first theorem" [առաջին թեորեմն է] the name.<br>2. At "is continuous" [անընդհատ է] condition 1, the graph lights up; at "of different signs" [տարբեր նշանի] condition 2, the two ends.<br>3. At "at least one inner point" [առնվազն մեկ ներքին] 'there exists at least one', c in the open interval, the three zeros glow one after another; at "it is zero" [այն զրո է] the value; small: 'c is not an end, the values there are not zero'.<br>4. At "Halving catches" [Կիսումը բռնում է] the bars of the halving shrink to the third zero only.<br>5. At "if the signs are equal" [նույն նշանների դեպքում] a small second plot: a parabola with a plus at both ends and two zeros; it moves up a little: no zero. | `f(a) · f(b) < 0`, `a < c < b`, `f(c) = 0`; `(x - 1/2)^2 - 1/16`, `(x - 1/2)^2 + 1/16` |
| `break_ask` | Now try to break the theorem. On the segment from minus one to one the value at the left end is minus one, at the right end one. Draw a graph that is not zero at any point, and mark where the condition is broken. Pause the video and draw. | 1. At "break the theorem" [խախտել թեորեմը] the two conditions of the card, nothing crossed out.<br>2. At "from minus one to one" [Մինուս մեկից մեկ] empty axes; at "is minus one" [արժեքը մինուս մեկ է] the BLUE point (-1, -1), at "at the right end one" [աջում՝ մեկ] the ORANGE point (1, 1).<br>3. At "not zero at any point" [ոչ մի կետում զրո չէ] the wish.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 8 s. | `f(-1) = -1`, `f(1) = 1`, `f(x) ≠ 0` |
| `break_answer` | At the marked place the graph breaks, for example it has a jump. Let us halve this segment too. At the left ends there is always minus one, at the right ends one, and the segments shrink around the point of the jump. Halving caught not a root but a point of discontinuity. One divided by x also has the same values at the ends, but at zero it is not defined. | 1. At "the graph breaks" [գրաֆիկը խզվում է] the jump graph, 'for example', the gap as a RED dashed line.<br>2. At "Let us halve" [Կիսենք] the bars of the halving under the plot, one after another.<br>3. At "always minus one" [միշտ մինուս մեկ է] the values at the left ends, at "at the right ends one" [աջում՝ մեկ] at the right ends.<br>4. At "around the point of the jump" [թռիչքի կետի շուրջ] the bars close in on the RED ring.<br>5. At "a point of discontinuity" [խզման կետ] 'the two limits are different: f is not continuous there'.<br>6. At "One divided by x" [Մեկ բաժանած իքսն] a second plot, the branches BLUE and ORANGE; at "not defined" [որոշված չէ] RED at 0: 'not defined at 0, so not continuous on [-1, 1]'. | `[-1, 1]`, `[0, 1]`, `[0, 1/2]`, `[1/4, 1/2]`, `[1/4, 3/8]`; `f(a_n) = -1`, `f(b_n) = 1`; `f(x) = 1/x` |
| `rational` | There is one more condition, an unnoticed one. Let us imagine that only the rational numbers exist. The function x squared minus two changes its sign on the segment from one to two. When we halve, all ends are rational, but the segments shrink around an empty place: root two is not rational. So the number line must also have no gaps. | 1. At "only the rational numbers" [միայն ռացիոնալ թվերը] the number line becomes a row of fine dots.<br>2. At "x squared minus two" [Իքս քառակուսի հանած երկու] the graph as a row of dots, BLUE and ORANGE; 'continuous at every rational point'.<br>3. At "changes its sign" [փոխում է նշանը] both values at the ends.<br>4. At "all ends are rational" [բոլոր ծայրերը ռացիոնալ են] the bars with their new ends as fractions.<br>5. At "an empty place" [դատարկ տեղի շուրջ] a RED hollow ring where they shrink, at "root two" [արմատ երկուսը] its name.<br>6. At "no gaps" [բացեր չունենա] the ring is filled, the line is whole again: 'this is what the lemma on nested segments needs'. | `f(x) = x^2 - 2`, `f(1) = -1`, `f(2) = 2`; `3/2`, `5/4`, `11/8`, `23/16`; `√2 ≈ 1,414` |
| `between` | And what is so special about zero? Nothing. Take any number between the values at the ends and subtract it from the function, that is, move the axis to this height. The signs are different again. This is the second theorem: on a segment a continuous function takes all values between its values at the ends. | 1. At "so special about zero" [ինչո՞վ է առանձնահատուկ] the free graph with its axis; the axis pulses.<br>2. At "any number" [ցանկացած թիվ] a height C between f(a) and f(b) as a dashed line, at "subtract it" [հանենք ֆունկցիայից] the new function.<br>3. At "move the axis" [առանցքը տեղափոխենք] the axis glides up to C, the graph is coloured anew: BLUE below it, ORANGE above it.<br>4. At "different again" [դարձյալ տարբեր են] the two signs.<br>5. At "the second theorem" [երկրորդ թեորեմն է] the axis glides slowly from the height of the left end to that of the right end, about 7 s; the crossings are hollow rings that run along the graph: one, three, one.<br>6. At "all values between" [միջև ընկած բոլոր] the statement. | `f(a) < C < f(b)`, `φ(x) = f(x) - C`, `φ(a) < 0 < φ(b)`, `φ(c) = 0`, `f(c) = C` |
| `hiker_ask` | Let us come back to the hiker. We measure their distance from the village along the path. On the first day at eight it is zero, at six the whole path, on the second day it is the other way round. These are two continuous functions, but the theorem is about one. How can we get one function from them, and what sign will it have at eight and at six? Pause the video and think. | 1. At "come back to the hiker" [Վերադառնանք ճամփորդին] the slope with the path and the three options, small.<br>2. At "distance from the village" [հեռավորությունը գյուղից] a measuring line along the path; the length of the whole path is L.<br>3. At "On the first day" [Առաջին օրն ութին] two lines of a table with both days, the first day is filled, at "the other way round" [հակառակը] the second.<br>4. At "two continuous functions" [երկու անընդհատ ֆունկցիա] 's₁ and s₂ are continuous on [8, 18]'.<br>5. At "one function" [մեկ ֆունկցիա] 'one function: ?', its signs '8: ?', '18: ?'. **No graph.**<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 8 s. | `L > 0`, `s₁(8) = 0`, `s₁(18) = L`, `s₂(8) = L`, `s₂(18) = 0` |
| `hiker_answer` | The difference. From the first day's distance we subtract the second day's: at eight it is negative, at six positive, so at some moment it is zero. At that moment the hiker is at the same place on both days. So: always, however they walk. Imagine that yesterday's hiker is walking today too: one goes up, the other comes down. On the same path they will surely meet. | 1. At "The difference" [Տարբերությունը] the new function; small: 'the other order also works: + and -'.<br>2. At "negative" [բացասական է] its value at 8, at "positive" [դրական] at 18, at "it is zero" [պահի զրո է] the zero and what it means.<br>3. At "always" [միշտ] the check on option 1, crosses on 2 and 3.<br>4. **High point 2, about 9 s:** at "Imagine" [Պատկերացրեք] the path above, empty axes below it. At "one goes up" [մեկը բարձրանում է] both dots walk, one clock for both; below, the graphs of both days grow from the left, a solid and a dashed INK line, between them the arrow of the difference, BLUE and shorter and shorter.<br>5. At "they will surely meet" [անպայման կհանդիպեն] the arrow has the length zero, the dots meet, a glow at both places; 'in this example at 11:30'. Then they go on, the arrow grows again in ORANGE. Held 2 s. | `d(t) = s₁(t) - s₂(t)`, `d(8) = 0 - L < 0`, `d(18) = L - 0 > 0`, `d(t₀) = 0`, `s₁(t₀) = s₂(t₀)`; 11:30 |
| `task_ask` | The last problem. We are looking for a point where the cosine of x equals x. The cosine is continuous, three of its values are on the screen. In which half of the segment from zero to one does such a point surely exist? Pause the video and decide. | 1. At "the cosine of x" [կոսինուս իքսը] the equation, 'x in radians'.<br>2. At "is continuous" [անընդհատ է] 'cos x and x are continuous on [0, 1]'.<br>3. At "three of its values" [երեք արժեքն] the table.<br>4. At "In which half" [ո՞ր կեսում] the segment with its two halves, 'where does a solution surely exist?'. **No graph, no difference.**<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, 8 s. | `cos x = x`, `0 <= x <= 1`; `cos 0 = 1`, `cos(1/2) ≈ 0,88`, `cos 1 ≈ 0,54` |
| `task_answer` | In the right half. Let us look at the difference, cosine x minus x. At the left end and at the midpoint there is a plus, at the right end a minus. So the signs are different at the ends of the right half. The left one is tempting: in our example, with a plus we kept the left half. But there the left end had a minus. | 1. At "In the right half" [Աջ կեսում] the right half lights up.<br>2. At "the difference" [տարբերությանը] the new function.<br>3. At "there is a plus" [պլյուս է] its values at 0 and at 1/2, at "a minus" [մինուս] at 1.<br>4. At "at the ends of the right half" [աջ կեսի ծայրերում] the graphs of cos x and x with the arrow of the difference; it runs over the right half, ORANGE, zero, BLUE; the crossing glows with its value.<br>5. At "The left one is tempting" [Ձախը գայթակղիչ է] two small segments under each other: our example with the signs -, +, + and the left half lit; this task with +, +, - and the right half lit.<br>6. At "had a minus" [մինուս էր] the first sign of both segments pulses; the framed rule 'different signs at the ends'. | `f(x) = cos x - x`, `f(0) = 1`, `f(1/2) ≈ 0,38`, `f(1) ≈ -0,46`, `x ≈ 0,74` |
| `takeaway` | Let us sum up. If a function is continuous on a segment and the signs at the ends are different, then at at least one inner point it is zero. By halving we can catch such a point, as precisely as we like. And when you have to prove that two things meet, look at their difference. | The takeaway card (below).<br>1. At "is continuous" [անընդհատ է] the two conditions, at "at least one" [առնվազն մեկ] the result.<br>2. At "By halving" [Կիսելով] line 2 with a small still picture of the bars, at "as precisely" [ցանկացած ճշտությամբ] the length.<br>3. At "two things meet" [երկու բան հանդիպում են] line 4, framed. Line 3 comes with line 2, without words. | `f(a) · f(b) < 0`, `a < c < b`, `f(c) = 0`, `(b - a) / 2^n` |
| `closing` | A question to think about at home, write the answer in the comments. At this moment there is a pair of diametrically opposite points on the equator where the temperature is the same. Why? | 1. At "A question to think about" [Մի հարց տանը] the card becomes small and stays at the left; at the right a globe.<br>2. At "opposite points" [տրամագծորեն հակադիր] the equator with a slanted diameter and two equal INK dots, **standing still, without numbers, colours or signs.**<br>3. At "the temperature is the same" [ջերմաստիճանը նույնն է] two equal thermometers; small: 'we assume that the temperature is continuous along the equator'.<br>4. At "Why" [Ինչո՞ւ] the question in full. Held 2 s, unanswered. | none |

## The stops

"From the last" is the time from the end of the last pause (for the first one from the start) to the end of the voice of this beat, at
710 characters a minute.

| stop | where | from the last | the student | likely wrong answers, why they are tempting, why they are wrong | used | pause |
|------|-------|---------------|-------------|------------------------------------------------------------------|------|-------|
| 1, predict | `hook` | 0:27 | chooses always, only with equal speeds, or depends on the rests | **2:** with equal speeds one sees the meeting at once, in the middle, so equal speeds look necessary. **3:** a rest moves the meeting, and "moves" is taken for "can remove". Both decide only where and when | kept on purpose until `hiker_ask` and `hiker_answer`, where the student proves it; the voice says so | 6 s |
| 2, compute | `halve_ask` | 1:08 | finds two midpoints, looks up the signs, chooses twice | **right, right:** follows the plus or the larger values; keeps [3/4, 1] with two pluses. **left, left:** the midpoint 5/8 has a minus, so the root is on its right. **7/8 taken as the next midpoint after "left":** goes on in the half that was just dropped | `zoom` runs exactly these two choices | 8 s |
| 3, compute | `count_ask` | 0:49 | the smallest n with 1/2ⁿ < 1/1000 | **500 or 1000:** takes equal steps, as if each one removed the same piece. **9:** 2⁹ is only 512 (nine are enough for the error if one names the midpoint of the ninth segment; the question is about the length, so it stays clear). **11:** counts the whole segment as the first one | `count_answer`: the magnifier runs to the tenth halving | 8 s |
| 4, find the slip | `limit_ask` | 1:08 | decides what the limit of negative values can be | **negative:** "all are negative, so the limit is too"; -1/n shows that it is not so. **nothing:** a limit cannot jump over the axis | `limit_answer`: the same from the right leaves only 0; this is the proof | 6 s |
| 5, break a condition | `break_ask` | 0:56 | draws a graph from -1 to 1 without a zero, marks the broken place | **"impossible":** forgets that the theorem has a condition. **a graph that only comes close to the axis from below:** it still has to get to 1. **a vertical piece as part of the graph:** not a function | `break_answer`: the halving runs on such a graph and catches the marked place | 8 s |
| 6, use the idea | `hiker_ask` | 1:43 | makes one function out of two and finds its signs at both ends | **the sum:** L at both ends, no change of sign. **s₁ alone:** its zero is the village at 8. **a formula for s₁ is missing:** the theorem needs only continuity and two signs | `hiker_answer` answers stop 1; `task_answer` uses the difference again | 8 s |
| 7, final task | `task_ask` | 0:47 | decides in which half cos x = x surely has a solution | **left:** the rule "plus at the midpoint, so left" from the first example; there the left end had a minus. **"no half, all three values are positive":** looks at cos x and not at the difference | the takeaway card | 8 s |

## Takeaway card

1. f continuous on [a, b] and f(a) · f(b) < 0: at least one c with a < c < b and f(c) = 0;
2. halving: keep the half with different signs at its ends; after n steps the segment has the length (b - a)/2ⁿ;
3. needed: no jump in the graph, no gap in the number line;
4. two things must meet: look at the sign of their difference (framed).

It stays, small, beside the open question on the last frame.

## Closing question (not answered in the video)

The answer, for us only: take the difference of the temperatures at a point and at the opposite one and go half
round. Neither the voice nor the screen says or shows it: the diameter does not turn, the two dots get no signs, no colours and no
numbers, there is no graph of the temperature. Line 4 of the card beside it names the method on purpose; which difference, and why it changes
its sign, is left to the student.

## Notes for the build

- **The magnifier.** Before every step the window shows [a_n, b_n] in x and from -2,4/2ⁿ to 2,4/2ⁿ in y. A step enlarges **both** directions by
  2 about the point of the axis at the kept outer end (right half kept: b_n stands still at the right edge). With the factor 2ᵘ, u from 0 to 1,
  the motion is even. The factor 2,4 is just above the slope of f at the root (≈ 2,397), so all end points fit into the window
  (`check_numbers.py` tests it for all ten steps), and the graph really gets straighter: the picture is not faked.
- **The first zoom, in `first_half`, is under the sheet:** only the points, the signs and the axis. The graph of f is not on the screen before
  `zoom`, otherwise stop 2 is answered by looking.
- `halve_ask`: the table has the value at 7/8 too, although nobody who chooses right needs it. Without it the table would tell which half to keep.
- `count_answer`: the last two decimals of the ends are rounded outwards (0,68164 down, 0,68262 up), and their difference 0,00098 is 1/1024 rounded.
- `limit_ask`: the sheet around c hides the height at which the points arrive. The pictures of `count_answer` show f = 0 at the root of one
  example; the question is what follows from "negative" alone.
- `rational`: a picture of the rational numbers cannot be true, they are everywhere. The dots are a sign for "only these points", and the ring
  is the only place that is named as missing.
- `break_answer`: for **every** function on the segment with a minus on the left, a plus on the right and no zero the halving ends at a point
  where the function is not continuous (this is the proof read backwards). So it is true for the student's own drawing, too, if it has a value
  everywhere.
- Hiker: s is measured along the path, not as height, because a path may go up and down and equal heights need not be the same place. Day 1 is a
  filled dot and a solid line, day 2 a hollow dot and a dashed line, in both pictures.
- The voice says "root" («արմատ») for the example and "the point where the value is zero" for the general function; a bare «զրոն» would be heard
  as the number 0 at the end of the segment.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Ինչպե՞ս բռնել արմատն առանց բանաձևի |
| `hook` | գյուղ / տնակ / 1-ին օր / 2-րդ օր / Նույն պահին՝ նույն տեղո՞ւմ / 1. միշտ / 2. միայն նույն արագության դեպքում / 3. նայած որտեղ է հանգստացել / Դադար տվեք և ընտրեք |
| `pen` | անընդհատ / Ինչո՞ւ / Ինչպե՞ս գտնել |
| `equation` | f-ն անընդհատ է / արմատ՝ կետ, որտեղ f-ը զրո է / գրաֆիկը ծածկված է / Ենթադրություն՝ արմատը 0-ի և 1-ի միջև է |
| `first_half` | միջնակետ / ձախ կես / աջ կես / Եթե միջնակետում արժեքը զրո է, արմատը գտնված է |
| `halve_ask`, `zoom` | 2-րդ կիսում / 3-րդ կիսում / ձախ, թե՞ աջ / ձախ / աջ / երկու պլյուս |
| `count_ask`, `count_answer` | կիսումների թիվը / երկարությունը / Որպես արմատ վերցնում ենք հատվածի ցանկացած կետ / սխալանք < երկարություն / Առնվազն քանի՞ կիսում / Դադար տվեք և հաշվեք |
| `nested` | Ապացույց / f-ն անընդհատ է [a, b] հատվածում / Եթե որևէ միջնակետ զրո է, ապացույցն ավարտված է / Ներդրված հատվածների լեմմա / ճիշտ մեկ ընդհանուր կետ |
| `limit_ask`, `limit_answer` | f-ն անընդհատ է / 1. բացասական է / 2. դրական չէ / 3. ոչինչ չենք կարող ասել / օրինակ |
| `theorem` | Թեորեմ 2.1 (Բոլցանո-Կոշիի առաջին թեորեմ) / անընդհատ է / տարբեր նշաններ / գոյություն ունի առնվազն մեկ / c-ն ծայր չէ, որովհետև ծայրերում արժեքը զրո չէ / նույն նշաններ / երկու զրո ունի / զրո չունի |
| `break_ask` | Խախտեք թեորեմը / ոչ մի կետում զրո չէ / Դադար տվեք և գծեք |
| `break_answer` | օրինակ / խզման կետ / Երկու սահմանը տարբեր են, ուրեմն f-ն այստեղ անընդհատ չէ / 0 կետում որոշված չէ, ուրեմն [-1, 1] հատվածում անընդհատ չէ |
| `rational` | միայն ռացիոնալ թվեր / անընդհատ է յուրաքանչյուր ռացիոնալ կետում / դատարկ տեղ / Թվային ուղիղը բացեր չունի / Սա է պետք ներդրված հատվածների լեմմային |
| `between` | Թեորեմ 2.2 (Բոլցանո-Կոշիի երկրորդ թեորեմ) / նոր առանցք / ծայրերի արժեքների միջև ընկած ցանկացած C / գոյություն ունի առնվազն մեկ |
| `hiker_ask`, `hiker_answer` | հեռավորությունը գյուղից / L՝ արահետի երկարությունը / s₁ և s₂ ֆունկցիաներն անընդհատ են [8, 18] հատվածում / մեկ ֆունկցիա՝ ? / տարբերություն / Հակառակ կարգով հանելիս էլ նշանները տարբեր են / այս օրինակում՝ 11:30 / Դադար տվեք և մտածեք |
| `task_ask`, `task_answer` | Վերջին խնդիրը / x-ը ռադիաններով է / cos x և x ֆունկցիաներն անընդհատ են [0, 1] հատվածում / Ո՞ր կեսում հաստատ գոյություն ունի լուծում / մեր օրինակը / այս խնդիրը / տարբեր նշաններ ծայրերում / Դադար տվեք և որոշեք |
| takeaway card | f-ն անընդհատ է [a, b] հատվածում, ծայրերում նշանները տարբեր են / գոյություն ունի առնվազն մեկ c / Կիսում՝ պահում ենք այն կեսը, որի ծայրերում նշանները տարբեր են / Պետք է՝ գրաֆիկն առանց խզման, թվային ուղիղն առանց բացերի / Երկու բան պետք է հանդիպեն՝ նայեք տարբերության նշանին |
| closing card | Մի հարց տանը մտածելու համար / Ինչո՞ւ այս պահին հասարակածի վրա գոյություն ունի տրամագծորեն հակադիր կետերի զույգ, որտեղ ջերմաստիճանը նույնն է / Համարում ենք, որ ջերմաստիճանը հասարակածի երկայնքով անընդհատ է / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

22 beats, 5488 Armenian characters. At 710 characters a minute that is 7:44 of voice, **8:51 with the 52 s of the seven stops, the 8 s
held after the big moves and at the end, and 0,35 s after every beat.**

If the voiced cut runs over, the next things to go: the sentence about five hundred steps in `count_answer` (the cross on the screen says it),
then the sentence about equal signs in `theorem`.

## Changed against the brief

1. **Seven stops instead of five.** New: the limit of negative values (stop 4), because it is the step of the proof that students get wrong
   and without it the whole proof, two minutes, would pass without a task; and the hiker (stop 6), so that the student finds the difference
   and not the voice.
2. **The hiker is measured along the path,** not by height: equal heights need not be the same place.
3. **The values for stop 2 include 7/8** (279/512), and the graph stays covered until the student has chosen. With the brief's list
   (3/4 and 5/8) or with a drawn graph the answer would be on the screen.
4. **The final task asks for the half,** not only for "has a solution". Its answer cannot be copied from the first example: there a plus
   at the midpoint meant left, here it means right. That cos x = x has a solution in [0, 1] follows on the way.
5. **The first counterexample is a jump at 0,3,** then 1/x. A jump is what most students will draw, and the halving can run on it; 1/x has no value
   at the first midpoint, so the halving stops at once.
6. **Options of stop 1:** "always / only with equal speeds / depends on the rests" instead of "always, sometimes, never". Nobody believes "never".
7. **The path of the hiker returns with the difference first and the picture second.** The picture of the two walkers alone would be seen as a trick;
   after the difference it shows the same zero.
8. The closing question shows the assumption that the temperature is continuous. I read the brief's "never shown or said" as meant for the answer: without
   the assumption the statement is not true.
9. **The fourth halving is not read aloud** ("eleven sixteenths" costs four seconds); it stands on the screen.
