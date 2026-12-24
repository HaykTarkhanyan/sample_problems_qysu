# A ceiling that comes down: upper and lower limit (script, version 1)

The script of the video `ma_limsup`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_limsup.hy.json`, same keys) and what happens on screen at which words. Version 1, written on
2026-12-24 from `BRIEF.md`. Coordinates and sizes are decided in the build. Not reviewed and not seen by the owner yet.

`python -I math_analysis/active_videos/limsup/check_numbers.py` (about 3 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Իջնող առաստաղ. հաջորդականության վերին և ստորին սահմանները» (A ceiling that comes down: the upper and the
lower limit of a sequence).

**After the video the student can:**

1. read the partial limits, the upper and the lower limit off the picture or the formula of a sequence;
2. compute the exact upper bound of what is left after the first terms are covered, also when no term reaches it;
3. tell the upper limit from the largest term and from an upper bound, and say it correctly with ε;
4. decide with the upper and the lower limit whether the limit exists.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 2.3.1-2.3.2 (printed pages 48-51): partial limit, theorems 3.1 and 3.2,
the definition of the upper limit as the largest partial limit, theorem 3.3 with y_n = sup{x_n, x_{n+1}, ...}. The book has no
figure here. It follows the published video on the limit of a sequence: dots over the number n, "from some number on", groups of
terms with even and odd numbers, ε and N.

## The thread

A sequence without a limit: can anything exact be said about its far future? First by eye: the upper terms go to 1 (stop 1), so 1
is a partial limit, the largest one. But that needs the groups to be visible. So a tool that sees no groups: cover the past, lower
a ceiling onto the rest, compute it (stop 2), let the past be wiped out. Can a ceiling rise (stop 3)? No, so its limit always
exists. What this limit does not mean (stop 4), what it means (stop 5), why it is the largest partial limit. Ceiling and floor
together answer the first question and decide whether the limit exists; the final task turns the hard case of stop 3 upside down.

## Colours

Terms BLUE. The ceiling is a thick ORANGE line, the floor a dashed ORANGE one, and ORANGE is nothing else in this video: the levels
1 + ε, c + ε, c - ε are thin INK lines (in the video on the limit the ε band is orange; here that would put two orange levels side
by side). RED: a term above the level that is being discussed, nothing else; a wrong option gets an INK cross, the right one an INK
check. INK: the numbers 1, -1, c and the common value 0. MUTED: axes, the curtain, covered terms.

## Fixed places on the screen

- **Plot,** left: the number n to the right (24 terms), the value upwards, ticks -2, -1, 0, 1, 2.
- **The curtain,** a MUTED sheet over the plot from its left edge to the middle between two numbers. Terms behind it pale to MUTED
  outlines. Ceiling and floor start at the edge of the curtain and run to the right edge of the plot.
- **Panel,** right: values of y_n (ceiling) and z_n (floor), short formulas. Question cards take its place.
- **One line at the bottom** for a definition, a condition or a theorem, usually empty.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_limsup -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | This sequence does not calm down: it jumps up, falls down, then goes up again. Its limit does not exist. But can we, all the same, say something exact about its far future? | 1. At "This sequence" [Այս հաջորդականությունը] the axes without any numbers; one BLUE dot jumps from term to term, six terms, each leaves a dot.<br>2. At "does not exist" [գոյություն չունի] beside the plot `lim x_n` crossed out in INK.<br>3. At "But can we" [Իսկ կարո՞ղ ենք] the right part of the plot, where no term is drawn yet, lights up pale with a large question mark. **Only six terms are drawn until the answer of stop 1.** | none |
| `up_ask` | The sign changes at every step, and the absolute value is one plus one over n. The first terms are: minus two, three halves, minus four thirds, five fourths. Let us look at the upper terms only. Which number shows how high they will be in the far future? First option: three halves, the largest term. Second: one. Third: no such number exists, because they are all greater than one. Pause and choose. | 1. At "The sign changes" [Նշանն ամեն քայլում] the first factor of the formula, at "the absolute value" [իսկ մոդուլը] the second one. The question mark stays.<br>2. At "The first terms are" [Առաջին անդամներն են] the ticks -2, 0, 2 (**no tick at 1, no line at 1**); the values at the six dots, four of them in step with the voice, the last two after them.<br>3. At "the upper terms only" [միայն վերևի անդամներին] the three lower dots pale.<br>4. At "Which number" [Ո՞ր թիվն] the question card.<br>5. At "First option" [Առաջին տարբերակ] option a, at "Second: one" [Երկրորդ՝ մեկը] b, at "Third: no such" [Երրորդ՝ այդպիսի] c.<br>6. At "Pause and choose" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `x_n = (-1)ⁿ(1 + 1/n)`; `-2`, `3/2`, `-4/3`, `5/4`, `-6/5`, `7/6`; `1` |
| `up_answer` | One. The sequence reaches three halves only once and never comes back. And yes, all the upper terms are greater than one, but they differ from one by one over n, and that tends to zero. | 1. At "One. The sequence" [Մեկը։ Երեք երկրորդին] the check on b; the tick 1 and a thin INK level at 1. The other terms up to number 24 run in, all BLUE.<br>2. At "only once" [միայն մեկ անգամ] the dot x_2 is ringed, the INK cross on a.<br>3. At "greater than one" [մեկից մեծ են] c gets a check at 'all greater than 1'; at "differ from one" [տարբերվում են] small arrows from the level 1 up to the dots, shorter and shorter.<br>4. At "tends to zero" [ձգտում է զրոյի] the line on the panel; the INK cross on 'no such number'. | `x_2 = 3/2`; `x_n - 1 = 1/n, n = 2, 4, 6, ...`; `1/n → 0` |
| `partial` | The terms with even numbers form a subsequence, whose limit is one. The terms with odd numbers tend to minus one. The limit of a subsequence is called a partial limit. The largest of the partial limits is the upper limit, the smallest is the lower limit. But how do we find the largest one if the groups are not so easy to see? | 1. At "The terms with even numbers" [Զույգ համարներով] the even dots pulse, the line for x_{2k}.<br>2. At "The terms with odd numbers" [Կենտ համարներով] the lower dots come back and pulse, an INK level at -1, the line for x_{2k-1}.<br>3. At "is called a partial limit" [կոչվում է մասնակի սահման] the name at both levels; at the bottom 'no other partial limit exists: each term is in one of the two groups'.<br>4. At "is the upper limit" [վերին սահմանն է] the name and the notation at 1, at "is the lower limit" [ստորին սահմանը։ Բայց] at -1.<br>5. At "But how do we" [Բայց ինչպե՞ս] the two groups lose their marks, all dots are equal again; a question mark at 'the largest'. | `x_{2k} → 1`, `x_{2k-1} → -1`; `lim sup x_n = 1`, `lim inf x_n = -1` |
| `ceiling` | Let us build a ceiling. Let us cover the first four terms with a curtain. Let us lower the ceiling as far as possible, but so that no uncovered term is above it. It stops at seven sixths. This is the exact upper bound of all uncovered terms, also of those that did not fit into the picture. | 1. At "Let us build a ceiling" [Կառուցենք առաստաղ] the levels 1 and -1 go; the plot alone.<br>2. At "Let us cover" [Վարագույրով ծածկենք] the curtain comes from the left and stops between 4 and 5; four terms pale.<br>3. At "Let us lower the ceiling" [Առաստաղն իջեցնենք] the ORANGE line appears at the top and comes down, 2 s; at "as far as possible" [որքան հնարավոր է] it slows down.<br>4. At "It stops" [Այն կանգ է առնում] it lies on x_6 with a small bounce; the value at the line.<br>5. At "the exact upper bound" [ճշգրիտ վերին եզրն է] the definition on the panel, the set in braces is lit together with the uncovered dots.<br>6. At "did not fit" [որոնք նկարում] an arrow 'n → ∞' at the right edge, the ceiling runs on beside it. | `y_5 = 7/6`; `y_n = sup{x_n, x_{n+1}, ...}` |
| `ceiling_ask` | Now it is your turn. At what height is the ceiling when the curtain has not covered anything yet, and when it has covered one, two, three terms? Pause and find the four numbers. | 1. At "Now it is your turn" [Հիմա ձեր հերթն է] the ceiling goes up out of the picture, the curtain back to the left edge; the values of the first six terms at their dots.<br>2. At "At what height" [Ի՞նչ բարձրության վրա] the table: covered 0, 1, 2, 3, 4 and under it y_1 to y_5; only y_5 is filled in.<br>3. At "has not covered anything" [դեռ ոչինչ չի ծածկել] the first question mark pulses, at "one, two, three terms" [մեկ, երկու, երեք] the other three.<br>4. At "Pause and find" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. Nothing moves, no ceiling is drawn. | `-2`, `3/2`, `-4/3`, `5/4`, `-6/5`, `7/6`; `y_5 = 7/6` |
| `ceiling_answer` | Three halves, again three halves, then five fourths and again five fourths. If you began with minus two, you took the term nearest to the curtain. But the ceiling is for all uncovered terms. | 1. At "Three halves, again" [Երեք երկրորդ, նորից] the ceiling comes down onto x_2, y_1; at "again three halves" [նորից երեք] the curtain covers x_1, the ceiling does not move, y_2.<br>2. At "then five fourths" [հետո հինգ քառորդ] the curtain covers x_2, the ceiling drops onto x_4, y_3; at "again five fourths" [նորից հինգ] y_4, no movement.<br>3. At "If you began" [Եթե սկսեցիք] the curtain back to the left edge; `-2` at y_1 with an INK cross, x_1 ringed.<br>4. At "for all uncovered terms" [բոլոր չծածկված անդամների] the ceiling lies over the whole width. | `y_1 = 3/2`, `y_2 = 3/2`, `y_3 = 5/4`, `y_4 = 5/4`; `-2` |
| `curtain` | From below let us also raise a floor, the exact lower bound of the uncovered terms. And let us pull the curtain to the right. A term with an odd number is covered: the floor rises by a step. A term with an even number is covered: the ceiling comes down by a step. The past is wiped out, and the room of the future becomes lower and lower. | **The high point.**<br>1. At "let us also raise a floor" [բարձրացնենք հատակը] the dashed ORANGE line comes up from below and stops at x_1; at "the exact lower bound" [ճշգրիտ ստորին եզրը] its definition; between floor and ceiling a pale fill, the room.<br>2. At "let us pull the curtain" [վարագույրը քաշենք] the edge of the curtain lights up; both values on the panel count along from here.<br>3. At "with an odd number" [կենտ համարով] x_1 is covered, the floor rises onto x_3.<br>4. At "with an even number" [զույգ համարով] x_2 is covered, the ceiling drops onto x_4.<br>5. At "The past is wiped out" [Անցյալը ջնջվում է] fourteen more terms, the first four in 0,8 s each, then 0,4 s each: floor, ceiling, floor, ceiling. **The voice is over before the move is: 3 s of silence belong to this beat.** The curtain stops before number 17. | `z_n = inf{x_n, x_{n+1}, ...}`; y: `3/2`, `5/4`, `7/6`, `9/8`, `11/10`, ..., `19/18`; z: `-2`, `-4/3`, `-6/5`, `-8/7`, `-10/9`, ..., `-18/17` |
| `rise_ask` | But can the ceiling ever rise? Let us take an increasing sequence: one minus one over n. The terms are: zero, one half, two thirds, three fourths, and so on. Where is the ceiling when nothing is covered, and where when the first term is covered? Pause and think. | 1. At "can the ceiling ever rise" [կարո՞ղ է առաստաղը] the last picture shrinks into the corner, an arrow up with a question mark at its ceiling.<br>2. At "an increasing sequence" [աճող հաջորդականություն] new axes, the formula.<br>3. At "The terms are" [Անդամներն են] four BLUE dots with their values in step with the voice; three dots 'and so on'. **Only four terms, ticks 0 and 1/2, no tick at 1, no ceiling.**<br>4. At "Where is the ceiling" [Որտե՞ղ է առաստաղը] the card: `y_1 = ?`, at "the first term is covered" [ծածկված է առաջին] `y_2 = ?`; the definition of y_n stands over them during the pause.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `x_n = 1 - 1/n`; `0`, `1/2`, `2/3`, `3/4`; `y_n = sup{x_n, x_{n+1}, ...}` |
| `rise_answer` | In both cases it is at one. Whoever said zero and one half looked only at the first uncovered term. All the terms are less than one, but they tend to one, so some term will be above any lower ceiling. No term touches this ceiling. And when the curtain moves, no new term is ever added, only old ones are covered. So the ceiling of any sequence comes down or stays in place, but does not rise. | 1. At "In both cases" [Երկու դեպքում էլ] 24 terms run in, the tick 1, the ceiling comes down and stops at 1; both values.<br>2. At "Whoever said" [Ով ասաց] `0` and `1/2` on the card with INK crosses, the first two dots are ringed.<br>3. At "any lower ceiling" [ավելի ցածր առաստաղից] a pale ORANGE trial ceiling at 0,9; the terms from number 11 on are above it and turn RED; it goes back to 1, they are BLUE again.<br>4. At "No term touches" [ոչ մի անդամ չի հպվում] a lens at the right end: the last dot and the ceiling with a gap; 'sup need not be a term'.<br>5. At "when the curtain moves" [վարագույրը շարժելիս] the curtain covers six terms, the ceiling stands still.<br>6. At "of any sequence" [ցանկացած հաջորդականության] on the panel the smaller set inside the larger one, then the inequality. | `y_1 = 1`, `y_2 = 1`; `x_n = 1 - 1/n < 1`; `x_10 = 0,9`, `x_11 = 10/11 > 0,9`; `{x_{n+1}, x_{n+2}, ...} ⊂ {x_n, x_{n+1}, ...}`; `y_{n+1} ≤ y_n` |
| `limit` | Let us take any bounded sequence. Its ceiling does not rise, and it never comes down lower than the floor. So the limit of the ceiling always exists. The limit of the floor too. In our example they are one and minus one, that is, exactly the upper and the lower limit. | 1. At "any bounded sequence" [ցանկացած սահմանափակ] the condition at the bottom, it stays for the whole beat.<br>2. At "does not rise" [չի բարձրանում] a staircase going down, not the one of our example: steps of unequal width and height; at "lower than the floor" [հատակից ցածր] the dashed staircase of the floor under it, rising, and the lowest position of the floor as an INK level that no step passes.<br>3. At "always exists" [միշտ գոյություն ունի] the limit with 'monotone and bounded'; at "The limit of the floor" [Հատակի սահմանը] the same for z_n. Small below: the case that is not bounded from above.<br>4. At "In our example" [Մեր օրինակում] the picture of `curtain` comes back out of the corner: 24 terms, the two staircases of ceiling and floor over the whole plot, INK levels at 1 and -1; the two names of `partial` at them. | `m ≤ x_n ≤ M`; `y_{n+1} ≤ y_n`, `y_n ≥ z_n ≥ z_1`; `y_n → 1`, `z_n → -1`; `y_n = +∞` |
| `slip_ask` | A student says: the upper limit is one, so from some number on no term is greater than one. Is the claim right? Pause and check it on our example. | 1. At "A student says" [Ուսանողն ասում է] the claim in a speech frame, in two lines; the word 'so' [ուրեմն] between them pulses when it is said. The plot shows the 24 terms and nothing else.<br>2. At "Is the claim right" [Ճի՞շտ է պնդումը] the question under the claim.<br>3. At "Pause and check" [Դադար տվեք] the pause sign, the formula of the sequence stays; after the voice the ring, 7 s. | `x_n ≤ 1, n > N`; `x_n = (-1)ⁿ(1 + 1/n)` |
| `slip_answer` | No. However far we go, all terms with even numbers are greater than one. The upper limit may fail to be an upper bound. Let us compare: the largest term is three halves, an upper bound is three halves and every number greater than that, and the upper limit is one. This is right: for any positive epsilon, from some number on all terms are less than one plus epsilon. | 1. At "However far we go" [Որքան էլ հեռու գնանք] the level 1; an N slides to the right over the plot, and after it even terms are always above the level and RED. The claim gets an INK cross.<br>2. At "may fail to be" [կարող է վերին եզր չլինել] this sentence at the bottom.<br>3. At "the largest term" [ամենամեծ անդամը] the height axis alone at the right: a mark at 3/2; at "an upper bound" [վերին եզր է երեք] a ray from 3/2 upwards; at "the upper limit is one" [իսկ վերին սահմանը մեկն է] a mark at 1, below the ray.<br>4. At "This is right" [Ճիշտ է այսպես] the claim is rewritten: `≤ 1` becomes `< 1 + ε`; at "for any positive epsilon" [ցանկացած դրական էպսիլոնի] the quantifiers in front of it; the level goes up from 1 by ε, and right of N no term is RED any more. | `x_{2k} = 1 + 1/(2k) > 1`; `3/2`, `b ≥ 3/2`, `1`; `∀ε > 0 ∃N: x_n < 1 + ε, n > N` |
| `count_ask` | Let us check. Let us take epsilon equal to one tenth. How many terms of our sequence are greater than one point one? Pause and compute. | 1. At "Let us check" [Ստուգենք] the lower half goes, the strip from 0,85 to 1,55 is stretched over the plot; **the dots go out**, the axis and the formula stay.<br>2. At "epsilon equal to" [էպսիլոնը մեկ տասներորդ] the value of ε, the INK level at 1,1 with both names.<br>3. At "How many terms" [քանի՞ անդամ] the question on the card.<br>4. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. No dots: they would be counted instead of computed. | `x_n = (-1)ⁿ(1 + 1/n)`; `ε = 1/10`, `1 + ε = 1,1`; `x_n > 1,1` |
| `count_answer` | Four terms: the second, the fourth, the sixth and the eighth. The tenth is exactly equal to this number, it is not greater. And greater than zero point nine are all terms with even numbers, infinitely many. | 1. At "Four terms" [Չորս անդամ] the inequality on the panel; the four dots drop in one by one and are RED, with their numbers.<br>2. At "The tenth is exactly" [Տասներորդը ճիշտ] the dot x_10 lands on the level, BLUE; a lens on it; 'five' with an INK cross.<br>3. At "greater than zero point nine" [զրո ամբողջ ինը] a second INK level at 0,9; the other even dots run in up to number 24 and on to the right edge; at "infinitely many" [անվերջ թվով] the arrow 'n → ∞'. The odd terms are far below the strip, a small note says so. | `1/n > 1/10, n < 10`; `n = 2, 4, 6, 8`; `x_10 = 1,1`; `1 - ε = 0,9` |
| `largest` | In general let us denote the limit of the ceiling by c. For any positive epsilon only finitely many terms are greater than c plus epsilon. So no partial limit greater than c exists. And infinitely many terms are greater than c minus epsilon, because the ceiling never comes down lower than c. So c itself is a partial limit, and precisely the largest one. | 1. At "In general let us denote" [Ընդհանուր դեպքում] the same strip, the numbers 1, 1,1 and 0,9 become c, c + ε, c - ε; the ceiling comes back as a staircase, 'the sequence is bounded' at the bottom.<br>2. At "only finitely many" [միայն վերջավոր քանակով] the terms above the upper level RED with a counter; ε is halved, the level comes down, the counter goes from 4 to 9 and stops.<br>3. At "So no partial limit" [Ուրեմն ցե-ից մեծ] a candidate d above c, the level half way between them, above it a finite number of terms; INK cross on d.<br>4. At "And infinitely many terms" [Իսկ ցե հանած] the lower level lights up; at "the ceiling never comes" [առաստաղը երբեք] the staircase above c: after every number there is another term above c - ε, three of them flash.<br>5. At "So c itself is" [Ուրեմն ցե-ն ինքը] the piece between c - ε and c + ε is lit: infinitely many terms, 'theorem 3.2'.<br>6. At "the largest one" [հենց ամենամեծը] the framed line, 'theorem 3.3' small; 1 s of silence. | `y_n → c`; `ε = 1/10: 4`, `ε = 1/20: 9`; `d > c, ε = (d - c)/2`; `y_n ≥ c > c - ε`; `lim sup x_n = lim y_n` |
| `meet` | And when does the limit exist? Let us take minus one to the n-th power, divided by n. The ceiling comes down to zero, the floor rises to the same zero. The uncovered terms are between them, so they tend to zero as well. The limit exists if and only if the upper and the lower limit are equal. | 1. At "And when does the limit" [Իսկ ե՞րբ] the question at the top.<br>2. At "Let us take minus one" [Վերցնենք մինուս մեկի] new axes, the formula, 24 terms.<br>3. At "The ceiling comes down" [Առաստաղն իջնում է] the curtain runs to the right, ceiling and floor close in, the room becomes a slit; values on the panel.<br>4. At "The uncovered terms" [Չծածկված անդամները] the double inequality; at "tend to zero as well" [ձգտում զրոյի] one INK level at 0.<br>5. At "The limit exists" [Սահմանը գոյություն ունի] the framed line, 'bounded sequence' above it; beside it in small the room of the first sequence, which stays open between -1 and 1: 'two different partial limits'. 1,5 s of silence. | `x_n = (-1)ⁿ/n`; y: `1/2`, `1/4`, `1/6`; z: `-1`, `-1/3`, `-1/5`; `z_n ≤ x_n ≤ y_n`; `y_n → 0`, `z_n → 0`; `lim x_n = a ⇔ lim sup x_n = lim inf x_n = a` |
| `task_ask` | The last problem. This sequence is made of three groups. The first, the fifth, the ninth term and so on are equal to one. A term with an even number is one over n, the remaining ones are minus one plus two over n. Find the upper and the lower limit. And does the floor touch any term? Pause and solve. | 1. At "The last problem" [Վերջին խնդիրը] the task card, the formula in one line, under it the first eight values.<br>2. At "The first, the fifth" [Առաջին, հինգերորդ] row 1, at "with an even number" [Զույգ համարով] row 2, at "the remaining ones" [մնացածը՝ մինուս] row 3.<br>3. At "Find the upper" [Գտեք վերին] question 1, at "does the floor touch" [հատակը հպվո՞ւմ է] question 2.<br>4. At "Pause and solve" [Դադար տվեք] the pause sign; after the voice the ring, 9 s. **No plot: it would show the levels.** | `x_n = sin(nπ/2)·(1 - 1/n) + 1/n`; `1; 1/2; -1/3; 1/4; 1; 1/6; -5/7; 1/8`; `x_n = 1, n = 1, 5, 9, ...`; `x_n = 1/n, n = 2, 4, 6, ...`; `x_n = -1 + 2/n, n = 3, 7, 11, ...` |
| `task_answer` | The upper limit is one, the lower one minus one, so the limit does not exist. Zero is a partial limit too, but it is neither the largest nor the smallest. The floor is at minus one from the very beginning, but it touches no term: all of them are greater than minus one. Whoever said minus five sevenths took the smallest of the written terms. | 1. At "The upper limit is one" [Վերին սահմանը մեկն է] the plot with 24 terms, the ceiling comes down to 1 and lies on terms; at "the lower one" [ստորինը՝ մինուս մեկը] the floor comes up to -1. Both answers at question 1.<br>2. At "Zero is a partial limit too" [Զրոն էլ է] the dots of the middle group pulse, a dotted level at 0.<br>3. At "The floor is at" [Հատակը հենց սկզբից] the curtain runs over the plot, ceiling and floor stand still.<br>4. At "it touches no term" [ոչ մի անդամի չի հպվում] a lens at the right end: the lowest dot and the floor with a gap; 'no' at question 2.<br>5. At "Whoever said" [Ով ասաց] `-5/7` with an INK cross, x_11 below it lights up. 1,5 s of silence. | `lim sup x_n = 1`, `lim inf x_n = -1`; `1/n → 0`; `y_n = 1`, `z_n = -1`; `-1 + 2/n > -1`, `-1 + 2/n → -1`; `-5/7`, `x_11 = -9/11 < -5/7` |
| `takeaway` | Let us sum up. The ceiling of a bounded sequence tends to the upper limit, the floor to the lower limit. Finitely many terms are greater than the upper limit plus epsilon, infinitely many are greater than the upper limit minus epsilon. If the upper and the lower limit are equal, the sequence is convergent. | The takeaway card (below); 'the sequence is bounded' is its heading from the first frame.<br>1. At "The ceiling of a bounded" [Սահմանափակ հաջորդականության] line 1 with the room in small.<br>2. At "the upper limit plus" [Վերին սահման գումարած] line 2, first half, at "the upper limit minus" [վերին սահման հանած] the second half; its picture is the strip with two levels.<br>3. At "If the upper and" [Եթե վերին և ստորին] line 3, framed. | `lim sup x_n = lim y_n`, `lim inf x_n = lim z_n`; `L = lim sup x_n`; `x_n > L + ε`, `x_n > L - ε`, `ε > 0`; `lim x_n = a ⇔ lim sup x_n = lim inf x_n = a` |
| `closing` | A question to think about at home, write the answer in the comments. Let us take minus one to the n-th power and the same with the opposite sign. The upper limit of both is one. What is the upper limit of their sum? And what can be said for any two bounded sequences? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**; the question card at the right.<br>2. At "minus one to the n-th" [մինուս մեկի էներորդ] the two formulas; at "of both is one" [Երկուսի վերին սահմանն] their upper limits. No dots, no sum written out.<br>3. At "of their sum" [դրանց գումարի] the line with the question mark.<br>4. At "any two bounded" [ցանկացած երկու սահմանափակ] the general line: the upper limit of the sum on the left, the two upper limits on the right, a question mark between them.<br>5. In the last words the invitation to comment and the credit line; 2 s of silence after the voice. | `u_n = (-1)ⁿ`, `v_n = -(-1)ⁿ`; `lim sup u_n = 1`, `lim sup v_n = 1`; `lim sup (u_n + v_n) = ?`; `lim sup (a_n + b_n) ? lim sup a_n + lim sup b_n` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself:** the pause sign comes with the words «Դադար տվեք», the ring starts after the last syllable and runs the full
length of the table. During it nothing moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_limsup -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `up_ask` | 51 | 6 | predicts which number describes the upper terms in the far future | a) 3/2: "as high as possible" sounds like the largest term, but it is reached once, at number 2. c) none: true that all are greater than 1, but a limit need not be a term, the distance is 1/n | `partial`: 1 is the limit of the even terms, the largest partial limit |
| 2 | `ceiling_ask` | 82 | 8 | computes y_1, y_2, y_3, y_4 from the first terms | -2, 3/2, -4/3, 5/4: the first uncovered term instead of the highest of all. 3/2, 5/4, 7/6, 9/8: one step down each time, but covering an odd term changes nothing | `curtain`: only even terms move the ceiling, odd ones move the floor |
| 3 | `rise_ask` | 66 | 7 | finds the ceiling of 1 - 1/n with nothing and with one term covered | 0 and 1/2: the terms grow, so the ceiling seems to grow with them; it is above the whole future from the start. "There is none": no largest term exists, but the exact upper bound does | `rise_answer`, `limit`: a ceiling never rises, so its limit exists; the final task |
| 4 | `slip_ask` | 69 | 7 | judges the sentence "from some number on no term is greater than 1" | "right": the word "upper" sounds like an upper bound, and for the limit one says "from some number on" | `slip_answer`: the right sentence with 1 + ε, tested in stop 5 |
| 5 | `count_ask` | 41 | 8 | solves 1 + 1/n > 1,1 for even n | 5: the tenth term is counted, it is equal to 1,1. 9: all n below 10, the odd terms are negative. Infinitely many: true for 1, not for 1,1 | `count_answer`, `largest`: finitely many above c + ε, infinitely many above c - ε |
| 6 | `task_ask` | 100 | 9 | reads three partial limits, takes the largest and the smallest, says whether the floor is reached | lower limit 0: the group with the most terms. -5/7: the smallest written term. "The floor touches": so it was in our first example | the final task |

Stop 5 comes soon after stop 4 on purpose: it is the number that turns the corrected sentence into something one can check.

## Takeaway card

Heading, from the first frame: 'the sequence is bounded'.

1. ceiling y_n = sup{x_n, x_{n+1}, ...} → upper limit (the largest partial limit), floor z_n = inf{...} → lower limit (the smallest);
2. L is the upper limit, ε > 0 any: x_n > L + ε for finitely many n, x_n > L - ε for infinitely many;
3. the limit exists exactly when the upper and the lower limit are equal (framed).

It stays, small, beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

x_n = sin(nπ/2)·(1 - 1/n) + 1/n, given in three rows so that the pause is not spent on the sine. Partial limits 1, 0, -1; upper limit
1, lower limit -1, no limit. New against the first example: a third group that neither ceiling nor floor sees, both stand still from
the start, and the floor is an exact lower bound that no term reaches (stop 3 upside down).

## Closing question (not answered in the video)

The upper limits of (-1)ⁿ and -(-1)ⁿ are 1; what about the sum, and in general? The answer is in `BRIEF.md` for us; it is never shown or
said, and no other beat adds two sequences.

## Rigour, for the build

- **sup and inf** are taken over the infinite set {x_n, x_{n+1}, ...}, not over the terms in the picture. In the first example they are
  reached, because the even terms decrease and the odd ones increase; in `rise_answer` and in the floor of the final task they are not.
- **Definition.** As in the book: the upper limit is the largest partial limit. That it exists and equals lim y_n is theorem 3.3 and is
  shown in `largest` for a bounded sequence. `limit` only says that in our example the two numbers agree.
- **No other partial limit** (`partial`): a convergent subsequence has infinitely many terms in one of the two groups, so it has the limit
  of that group (theorem 3.1).
- **Finitely many above c + ε:** y_n < c + ε from some number on, and x_n ≤ y_n. "Finitely many" may be none (in `rise_answer` it is).
- **c is a partial limit:** y_n ≥ c > c - ε, so after every number there is a term above c - ε; all but finitely many of these are below or
  at c + ε. So every neighbourhood of c holds infinitely many terms, and theorem 3.2 applies.
- **The limit of the ceiling** (`limit`): y_n does not increase and y_n ≥ z_n ≥ z_1, so it is monotone and bounded. It may come down in
  infinitely many steps, as in our example, so nobody says that it stops.
- **Not bounded from above:** y_n = +∞ for every n and the upper limit is +∞. One small line in `limit`; the voice always says "bounded".
- **Limit and equality** (`meet`): if y_n and z_n go to a, x_n is between them. If the limit is a, all subsequences go to a, so a is the
  only partial limit. The voice says it for finite numbers, the line has the heading 'bounded sequence'.
- **"By a step"** in `curtain` is about this example. For other sequences covering a term usually changes nothing.

## Notes for the build

- The ceiling and the curtain are one helper: covered number n, a function for y_n and z_n, the edge at n - 1/2. It is used in `ceiling`,
  `ceiling_answer`, `curtain`, `rise_answer`, `meet` and `task_answer`.
- In `curtain` a term pales first (0,15 s), then the line moves: cause before effect. Ceiling and floor never move at the same time.
- At number 17 the room is still open: y = 19/18, z = -18/17. It must not look as if the ceiling had reached 1; the levels 1 and -1 are not
  drawn in this beat, they come back in `limit`.
- The strip of `count_ask` runs from 0,85 to 1,55. There x_8 = 1,125 is visibly above 1,1 and x_10 lies on it; on the full plot
  the two could not be told apart.
- Until `up_answer` nothing may show 1: no tick, no seventh term. In `rise_ask` the same.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Իջնող առաստաղ. հաջորդականության վերին և ստորին սահմանները |
| `up_ask` | Որքա՞ն բարձր կլինեն վերևի անդամները հեռու ապագայում / ա) 3/2՝ ամենամեծ անդամը / բ) 1 / գ) այդպիսի թիվ գոյություն չունի. բոլորը մեծ են 1-ից / Դադար տվեք և ընտրեք |
| `partial` | մասնակի սահման / վերին սահման / ստորին սահման / Ուրիշ մասնակի սահման գոյություն չունի. յուրաքանչյուր անդամ երկու խմբից մեկում է |
| panel | առաստաղ / հատակ / ծածկված է / ճշգրիտ վերին եզր / ճշգրիտ ստորին եզր |
| `ceiling_ask` | Ի՞նչ բարձրության վրա է առաստաղը / Դադար տվեք և գտեք |
| `rise_ask`, `rise_answer` | Կարո՞ղ է առաստաղը բարձրանալ / Դադար տվեք և մտածեք / Ճշգրիտ վերին եզրը կարող է անդամ չլինել |
| `limit` | Հաջորդականությունը սահմանափակ է / մոնոտոն և սահմանափակ / Եթե վերևից սահմանափակ չէ, վերին սահմանը +∞ է |
| `slip_ask`, `slip_answer` | Վերին սահմանը 1 է / ուրեմն / ինչ-որ համարից սկսած ոչ մի անդամ 1-ից մեծ չէ / Ճի՞շտ է պնդումը / Դադար տվեք և ստուգեք / Վերին սահմանը կարող է վերին եզր չլինել / ամենամեծ անդամ / վերին եզրեր |
| `count_ask`, `count_answer` | Քանի՞ անդամ է մեծ 1,1-ից / Դադար տվեք և հաշվեք / վերջավոր քանակով / անվերջ թվով / Կենտ համարներով անդամները շատ ավելի ցածր են |
| `largest` | Թեորեմ 3.2 / Թեորեմ 3.3. առաստաղի սահմանն ամենամեծ մասնակի սահմանն է |
| `meet` | Ե՞րբ գոյություն ունի սահմանը / Սահմանափակ հաջորդականություն / երկու տարբեր մասնակի սահման |
| `task_ask`, `task_answer` | Վերջին խնդիրը / 1. Վերին և ստորին սահմանները / 2. Հատակը հպվո՞ւմ է որևէ անդամի / Դադար տվեք և լուծեք / չի հպվում |
| takeaway card | Հաջորդականությունը սահմանափակ է / Առաստաղը ձգտում է վերին սահմանին / Հատակը ձգտում է ստորին սահմանին / վերջավոր քանակով n / անվերջ թվով n / Սահմանը գոյություն ունի այն և միայն այն դեպքում, երբ |
| closing card | Մի հարց տանը մտածելու համար / Որքա՞ն է գումարի վերին սահմանը / Իսկ ընդհանուր դեպքո՞ւմ / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

21 beats, 5592 characters, 8:53 with 54 s of pauses and holds and 7.3 s after the beats. That is 45 s in the six stops, 9 s of
holds (`curtain` 3, `largest` 1, `meet` 1,5, `task_answer` 1,5, `closing` 2) and 0,35 s after every beat, all on top of the voice at
710 characters a minute.

If the voiced cut still runs over, the first things to go: "Zero is a partial limit too" in `task_answer` (the picture shows the third
group), then "If you began with minus two" in `ceiling_answer` (the cross on the panel says it).

## Changed against the brief

1. **"Ceiling" instead of "lid"** («առաստաղ», not «կափարիչ»). It makes a pair with the floor («հատակ»), the space between them is a room that
   becomes lower, and it is the word behind the mistake of stop 4: the upper limit is taken for a ceiling of the terms.
2. **Stop 1 comes before the partial limits.** In the brief the crowds "near 1 and near -1" are named first, which answers it. For the same
   reason only six terms and no tick at 1 are on the screen until the answer.
3. **A new stop 3: the ceiling of 1 - 1/n.** The brief says "the lid can only come down" without a question. An increasing sequence is the
   natural doubt; it also shows an exact bound that no term reaches, which the final task needs.
4. **A new stop 5: how many terms are above 1,1.** The brief gives "finitely many, infinitely many" as a statement. Now the student finds the
   four, with the equality at number 10 as the trap, and the proof in `largest` uses it.
5. **The proof that the ceiling finds the largest partial limit is in the video** (`largest`), with c + ε and c - ε, as in the book.
6. **The final task also asks whether the floor touches a term.** With the three limits alone it would be the first example with new numbers.
   The three rows are given, the sine is only shown.
7. **y_n and z_n** instead of b_n: the book's letter for the exact upper bound, and the older scene's for the lower one. The sequences of the
   closing question are therefore called u_n and v_n.
