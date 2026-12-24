# A ceiling that comes down: upper and lower limit (script, version 2)

The script of the video `ma_limsup`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_limsup.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was
done with each finding. Not seen by the owner yet.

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

A sequence that seems to have no limit: can anything exact be said about its far future? First by eye: the upper terms go to 1
(stop 1), the lower ones to -1, two different partial limits, so there is no limit. But that needs the groups to be visible. So a tool
that sees no groups: cover the past, lower a ceiling onto the rest, compute it (stop 2), let the past be wiped out. Can a ceiling rise
(stop 3)? No, so its limit always exists. What this limit means and what it does not (stops 4 and 5), why it is the largest partial
limit. Ceiling and floor together answer the first question and decide whether the limit exists; the final task turns the hard case
of stop 3 upside down.

## Colours

Terms BLUE. The ceiling is a thick ORANGE line, the floor a dashed ORANGE one, and ORANGE is nothing else in this video: the levels
1 + ε, c + ε, c - ε are thin INK lines (in the video on the limit the ε band is orange; here that would put two orange levels side
by side). RED: a term above the level that is being discussed, nothing else; a wrong option gets an INK cross, the right one an INK
check. INK: the numbers 1, -1, c and the common value 0. MUTED: axes, the curtain, covered terms.

## Fixed places on the screen

- **Plot,** left: the number n to the right (24 terms), the value upwards.
- **The curtain,** a MUTED cloth over the plot from its left edge to the middle between two numbers. Terms behind it pale to
  outlines. Ceiling and floor start at the edge of the curtain and run to the right edge of the plot.
- **Panel,** right: values of y_n (ceiling) and z_n (floor), short formulas. Question cards take its place; the pause sign and the
  ring always stand at the same spot of it.
- **One line at the bottom** for a condition or a theorem, usually empty.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_limsup -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | This sequence does not calm down: it jumps up, falls down, then goes up again. It seems that its limit does not exist. But can we say something exact about its far future? | 1. At "This sequence" [Այս հաջորդականությունը] the axes without any numbers; one BLUE dot jumps from term to term, six terms, each leaves a dot.<br>2. At "It seems that" [Կարծես նրա] on the panel `lim x_n = ?`, not crossed out.<br>3. At "But can we" [Իսկ կարո՞ղ ենք] the right part of the plot, where no term is drawn yet, lights up pale with a large question mark. **Only six terms are drawn until the answer of stop 1.** | `lim x_n = ?` |
| `up_ask` | The sign changes at every step, and the absolute value is one plus one over n. The first terms are: minus two, three halves, minus four thirds, five fourths. When the number grows, which number do the upper terms approach? First option: three halves, the largest term. Second: one. Third: no such number exists, because they are all greater than one. Pause and choose. | 1. At "The sign changes" [Նշանն ամեն քայլում] the formula, its first factor pulses, at "the absolute value" [իսկ մոդուլը] the second one.<br>2. At "The first terms are" [Առաջին անդամներն են] the ticks -2, 0, 2 (**no tick at 1, no line at 1**); the values at the six dots, four of them in step with the voice, the last two after them.<br>3. At "When the number grows" [Երբ համարն աճում է] the three lower dots pale, the question card.<br>4. At "First option" [Առաջին տարբերակ] option a, at "Second: one" [Երկրորդ՝ մեկին] b, at "Third: no such" [Երրորդ՝ այդպիսի] c.<br>5. At "Pause and choose" [Դադար տվեք] the pause sign; after the voice the ring, 6 s. | `x_n = (-1)ⁿ(1 + 1/n)`; `-2`, `3/2`, `-4/3`, `5/4`, `-6/5`, `7/6`; `1` |
| `up_answer` | One. All the upper terms are greater than one, but they differ from one by one over n, and that tends to zero. The sequence reaches three halves only once. | 1. At "One. All the upper" [Մեկին։ Վերևի] the check on b; the tick 1 and a thin INK level at 1. The other terms up to number 24 run in, all BLUE.<br>2. At "differ from one" [տարբերվում են] small arrows from the level 1 up to the even dots, shorter and shorter; the line on the panel.<br>3. At "tends to zero" [ձգտում է զրոյի] the second line; the INK cross on c.<br>4. At "only once" [միայն մեկ անգամ] the dot x_2 is ringed, the INK cross on a. | `x_n - 1 = 1/n, n = 2, 4, 6, ...`; `1/n → 0`; `x_2 = 3/2` |
| `partial` | Let us choose terms with growing numbers, for example only the even ones. This is a subsequence, and its limit is called a partial limit. Here it is one, for the odd numbers it is minus one. They are different, so the limit of the whole sequence does not exist. The largest of the partial limits is the upper limit, the smallest is the lower limit. But how do we find them if the groups cannot be seen? | 1. At "Let us choose terms" [Ընտրենք անդամներ] the even dots light up one after another from the left, the odd ones pale; `x_2, x_4, x_6, ...` and the growing indices on the panel.<br>2. At "is called a partial limit" [կոչվում է մասնակի սահման] the name on the panel.<br>3. At "Here it is one" [Այստեղ այն մեկն է] the line for x_{2k}; at "for the odd numbers" [կենտ համարների դեպքում] the odd dots light up, an INK level at -1, the line for x_{2k-1}.<br>4. At "They are different" [Դրանք տարբեր են] `lim x_n` is crossed out in INK, 'theorem 3.1' small. Then the bottom line: 'no other partial limit exists: infinitely many of the chosen terms are in one of the two groups'.<br>5. At "is the upper limit" [վերին սահմանն է] the name and the notation at 1, at "is the lower limit" [ստորին սահմանը։ Իսկ] at -1.<br>6. At "But how do we" [Իսկ ինչպե՞ս] the plot gives way to an irregular sequence, in which no groups can be seen, and a question mark. | `x_2, x_4, x_6, ...`; `n_1 < n_2 < n_3 < ...`; `x_{2k} → 1`, `x_{2k-1} → -1`; `lim sup x_n = 1`, `lim inf x_n = -1` |
| `ceiling` | Let us build a ceiling. Let us cover the first four terms with a curtain. Let us lower the ceiling as far as possible, but so that no uncovered term is above it. It stops at seven sixths. This is the exact upper bound of all uncovered terms, also of those that did not fit into the picture. | 1. At "Let us build a ceiling" [Կառուցենք առաստաղ] the levels 1 and -1 go; the plot alone.<br>2. At "Let us cover" [Վարագույրով ծածկենք] the curtain comes from the left and stops between 4 and 5; four terms pale.<br>3. At "Let us lower the ceiling" [Առաստաղն իջեցնենք] the ORANGE line appears at the top and comes down slowly.<br>4. At "It stops" [Այն կանգ է առնում] it lies on x_6; the value on the panel.<br>5. At "the exact upper bound" [ճշգրիտ վերին եզրն է] the definition on the panel, a pulse runs through the uncovered dots.<br>6. At "did not fit" [որոնք նկարում] an arrow 'n → ∞' at the right edge. | `y_5 = 7/6`; `y_n = sup{x_n, x_{n+1}, ...}` |
| `ceiling_ask` | Now it is your turn. At what height is the ceiling when the curtain has not covered anything yet, and when it has covered one, two, three terms? Pause and find the four numbers. | 1. At "Now it is your turn" [Հիմա ձեր հերթն է] curtain and ceiling fade out; the values of the first six terms at their dots.<br>2. At "At what height" [Ի՞նչ բարձրության վրա] the table: covered 0, 1, 2, 3, 4 and under it y_1 to y_5; only y_5 is filled in.<br>3. At "has not covered anything" [դեռ ոչինչ չի ծածկել] the first question mark pulses, at "one, two, three terms" [մեկ, երկու, երեք] the other three.<br>4. At "Pause and find" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. Nothing moves, no ceiling is drawn. | `-2`, `3/2`, `-4/3`, `5/4`, `-6/5`, `7/6`; `y_5 = 7/6` |
| `ceiling_answer` | Three halves, again three halves, then five fourths and again five fourths. The ceiling is for all uncovered terms, not only for the nearest one. | 1. At "Three halves, again" [Երեք երկրորդ, նորից] the ceiling comes down onto x_2, y_1; at "again three halves" [նորից երեք] the curtain covers x_1, the ceiling does not move, y_2.<br>2. At "then five fourths" [հետո հինգ քառորդ] the curtain covers x_2, the ceiling drops onto x_4, y_3; at "again five fourths" [նորից հինգ] **the curtain covers x_3,** the ceiling does not move, y_4.<br>3. At "for all uncovered terms" [բոլոր չծածկված անդամների] a pulse runs through the uncovered dots; at "the nearest one" [միայն ամենամոտի] under the table the wrong first answer with an INK cross. The plot does not go back. | `y_1 = 3/2`, `y_2 = 3/2`, `y_3 = 5/4`, `y_4 = 5/4`; `-2` |
| `curtain` | From below let us also raise a floor, the exact lower bound of the uncovered terms. And let us pull the curtain to the right. A term with an odd number is covered: the floor rises by a step. A term with an even number is covered: the ceiling comes down by a step. The past is wiped out, and the room of the future becomes lower and lower. | **The high point.**<br>1. At "let us also raise a floor" [բարձրացնենք հատակը] nothing is covered, the ceiling lies on x_2; the dashed ORANGE line comes up from below and stops at x_1; at "the exact lower bound" [ճշգրիտ ստորին եզրը] its definition; between floor and ceiling a pale fill, the room.<br>2. At "let us pull the curtain" [վարագույրը քաշենք] the edge of the curtain appears at the left.<br>3. At "with an odd number" [կենտ համարով] x_1 is covered slowly, then the floor rises onto x_3, z_1 becomes z_2 on the panel.<br>4. At "with an even number" [զույգ համարով] x_2 is covered slowly, then the ceiling drops onto x_4, y_2 becomes y_3.<br>5. At "The past is wiped out" [Անցյալը ջնջվում է] the numbers fade, the two words go to the ends of their lines and move with them; the curtain runs evenly over fourteen more terms in about 5 s: floor, ceiling, floor, ceiling. It stops before number 17. **Then the picture stands still for at least 1,5 s; 2 s of silence belong to this beat.** | `z_n = inf{x_n, x_{n+1}, ...}`; `z_1 = -2`, `z_2 = -4/3`, `z_3 = -4/3`; `y_1 = 3/2`, `y_2 = 3/2`, `y_3 = 5/4` |
| `rise_ask` | But can the ceiling ever rise? Let us take an increasing sequence: one minus one over n. The terms are: zero, one half, two thirds, three fourths. Where is the ceiling when nothing is covered, and where when the first term is covered? Pause and think. | 1. At "can the ceiling ever rise" [կարո՞ղ է առաստաղը] an arrow up with a question mark at the ceiling of the last picture.<br>2. At "an increasing sequence" [աճող հաջորդականություն] new axes; at "one minus one over n" [մեկ հանած մեկ] the formula.<br>3. At "The terms are" [Անդամներն են] four BLUE dots with their values in step with the voice; three dots 'and so on'. **Only four terms, ticks 0 and 1/2, no tick at 1, no ceiling.**<br>4. At "Where is the ceiling" [Որտե՞ղ է առաստաղը] the card: `y_1 = ?`, at "the first term is covered" [ծածկված է առաջին] `y_2 = ?`; the definition of y_n stands over them during the pause.<br>5. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. | `x_n = 1 - 1/n`; `0`, `1/2`, `2/3`, `3/4`; `y_n = sup{x_n, x_{n+1}, ...}` |
| `rise_answer` | In both cases it is at one. Whoever said zero and one half looked only at the first uncovered term. All the terms are less than one, but they tend to one, so some term will be above any lower ceiling. No term touches this ceiling. When the curtain moves, no new term is added. So the ceiling of any sequence never rises, and the floor never falls. | 1. At "In both cases" [Երկու դեպքում էլ] 24 terms run in, the tick 1, the ceiling comes down and stops at 1; both values.<br>2. At "Whoever said" [Ով ասաց] `0` and `1/2` on the card with INK crosses, the first two dots are ringed.<br>3. At "All the terms are less" [Բոլոր անդամները մեկից] the line on the panel; at "any lower ceiling" [ավելի ցածր առաստաղից] a thin INK trial level at 0,9; the terms from number 11 on are above it and turn RED; then it goes, they are BLUE again.<br>4. At "No term touches" [ոչ մի անդամ չի հպվում] arrows in the gap between the last dots and the ceiling.<br>5. At "When the curtain moves" [Վարագույրը շարժելիս] the curtain covers eight terms, the ceiling stands still; the smaller set inside the larger one.<br>6. At "of any sequence" [ցանկացած հաջորդականության] the inequality for y_n, at "the floor never falls" [իսկ հատակը երբեք] the one for z_n. | `y_1 = 1`, `y_2 = 1`; `x_n = 1 - 1/n < 1`; `0,9`, `x_11 = 10/11 > 0,9`; `{x_{n+1}, x_{n+2}, ...} ⊂ {x_n, x_{n+1}, ...}`; `y_{n+1} ≤ y_n`, `z_{n+1} ≥ z_n` |
| `limit` | Let us take any bounded sequence. Its ceiling does not rise, but it does not come down lower than the floor either. So the limit of the ceiling always exists. The limit of the floor too. In our first example they are one and minus one, precisely the upper and the lower limit. | 1. At "any bounded sequence" [ցանկացած սահմանափակ] another sequence, irregular, with 24 terms, no numbers on the axis; the condition as the heading of the panel.<br>2. At "does not rise" [չի բարձրանում] the ceiling over all n as a staircase going down, steps of unequal width and height; at "lower than the floor" [հատակից ցածր] the dashed staircase of the floor, rising; the two lines on the panel.<br>3. At "always exists" [միշտ գոյություն ունի] the two limits with 'monotone and bounded'. Small below: the case that is not bounded from above.<br>4. At "In our first example" [Մեր առաջին օրինակում] the plot of the first sequence with both staircases, INK levels at 1 and -1 with their names; how close each staircase is to its level. | `m ≤ x_n ≤ M`; `y_{n+1} ≤ y_n`, `y_n ≥ z_n ≥ z_1`; `y_n = +∞`; `0 < y_n - 1 ≤ 1/n`, `0 < -1 - z_n ≤ 1/n`; `y_n → 1`, `z_n → -1` |
| `slip_ask` | Two students argue about this example. The first says: from some number on no term is greater than one. The second says the same about one point one. Who is right: the first, the second, both, or neither? Pause and think. | 1. At "Two students" [Երկու ուսանող] the staircases and levels go, the 24 terms and the formula stay.<br>2. At "The first says" [Առաջինն ասում է] card 1 with the sentence, at "The second says" [Երկրորդը նույնն] card 2 with the same sentence and 1,1.<br>3. At "Who is right" [Ո՞վ է ճիշտ] the question and the four answers.<br>4. At "Pause and think" [Դադար տվեք] the pause sign; after the voice the ring, 7 s. No level at 1 or at 1,1 is drawn. | `x_n = (-1)ⁿ(1 + 1/n)`; `1`; `1,1` |
| `slip_answer` | Only the second. However far we go, terms with even numbers are greater than one. So the upper limit may fail to be an upper bound: here the smallest upper bound is three halves, and the upper limit is one. This is right: first we choose any positive epsilon, and after some number all terms are less than one plus epsilon. | 1. At "Only the second" [Միայն երկրորդը] the check on card 2, the cross on card 1.<br>2. At "However far we go" [Որքան էլ հեռու գնանք] the level 1; a mark N slides to the right over the plot, and after it even terms are always above the level and RED.<br>3. At "So the upper limit" [Ուրեմն վերին սահմանը] this sentence at the bottom; at "the smallest upper bound" [ամենափոքր վերին եզրը] a level at 3/2 with its name, at "the upper limit is one" [իսկ վերին սահմանը՝ մեկը] the name at 1.<br>4. At "This is right" [Ճիշտ է այսպես] the strip above and around 1 is stretched over the plot; the statement with quantifiers begins, ε first.<br>5. At "any positive epsilon" [ցանկացած դրական էպսիլոն] the INK level 1 + ε with ε = 1/4; at "after some number" [ինչ-որ համարից հետո] N = 4 comes to its place, right of it no term is RED. Then a smaller ε = 1/7: one term right of the old N is RED, N moves to 7. | `x_{2k} = 1 + 1/(2k) > 1`; `3/2`, `1`; `∀ε > 0 ∃N(ε) ∀n > N(ε): x_n < 1 + ε`; `ε = 1/4, N = 4`, `ε = 1/7, N = 7`; `n > N ≥ 1/ε` |
| `count_ask` | The second student's epsilon was one tenth. And exactly how many terms are greater than one point one? Pause and compute. | 1. At "The second student's epsilon" [Երկրորդ ուսանողի էպսիլոնը] the strip stays, **the dots go out,** also N and the statement; the value of ε, the INK level at 1,1.<br>2. At "exactly how many" [ճիշտ քանի՞ անդամ] the question on the card with the formula of the sequence.<br>3. At "Pause and compute" [Դադար տվեք] the pause sign; after the voice the ring, 8 s. No dots: they would be counted instead of computed. | `x_n = (-1)ⁿ(1 + 1/n)`; `ε = 1/10`, `1 + ε = 1,1` |
| `count_answer` | Four terms: the second, the fourth, the sixth and the eighth. The tenth is exactly equal to this number, not greater. And greater than zero point nine are all terms with even numbers, infinitely many. | 1. At "Four terms" [Չորս անդամ] the inequality with 'n is even' beside it; the four dots drop in one by one and are RED, with their numbers.<br>2. At "The tenth is exactly" [Տասներորդը ճիշտ] the dot x_10 lands on the level, BLUE and ringed.<br>3. At "greater than zero point nine" [զրո ամբողջ ինը] a second INK level at 0,9; the other even dots run in up to number 24; at "infinitely many" [անվերջ թվով] the arrow 'n → ∞'. Small: the terms with odd numbers are far below. | `1/n > 1/10, n < 10`; `n = 2, 4, 6, 8`; `x_10 = 1,1`; `1 - ε = 0,9` |
| `largest` | In general let us denote the limit of the ceiling by c and take any positive epsilon. After some number the ceiling is lower than c plus epsilon: above that there are only finitely many terms. And above c minus epsilon there are infinitely many of them, because the ceiling does not come down lower than c. So there are infinitely many terms between these two lines. That is, c is a partial limit, and precisely the largest one. For the floor it is the same, with the picture turned over. | 1. At "In general let us denote" [Ընդհանուր դեպքում] the irregular sequence of `limit`, its upper part, with the ceiling as a staircase; the INK level c; `y_n → c`, 'the sequence is bounded'.<br>2. At "any positive epsilon" [ցանկացած դրական էպսիլոն] the two levels c + ε and c - ε.<br>3. At "After some number" [Ինչ-որ համարից հետո] N comes to where the staircase falls below c + ε, the line on the panel; at "only finitely many" [միայն վերջավոր քանակով] the terms above the level are RED, all of them left of N. No counter, no number.<br>4. At "And above c minus epsilon" [Իսկ ցե հանած] the lower level lights up; at "because the ceiling" [որովհետև առաստաղը] the line with k ≥ n; three terms further and further to the right flash.<br>5. At "So there are infinitely" [Ուրեմն անվերջ թվով] the open band between the levels is lit with its dots, 'infinitely many terms, for every ε'; ε gets smaller, N moves right, there are dots in the band again.<br>6. At "is a partial limit" [մասնակի սահման է] the criterion in words with 'theorem 3.2'; at "the largest one" [հենց ամենամեծը] a candidate d above c with the level half way: a subsequence that tends to d would stay above it, but only finitely many terms are there; 'theorem 3.3'.<br>7. At "For the floor" [Հատակի դեպքում] the line of the reflection; 2,5 s of silence, for the last lines. | `y_n → c`; `x_n ≤ y_n < c + ε, n > N(ε)`; `y_n ≥ c > c - ε`; `x_k > c - ε, k ≥ n`; `c - ε < x_n < c + ε`; `d > c`, `(c + d)/2`; `inf{x_n, ...} = -sup{-x_n, ...}` |
| `meet` | And when does the limit exist? Let us take minus one to the n-th power, divided by n. The ceiling and the floor tend to the same zero, so the terms between them do too. And the other way round: if the limit exists, all partial limits are equal to it. So the limit exists if and only if the upper and the lower limit are equal. | 1. At "And when does the limit" [Իսկ ե՞րբ] the question on the panel.<br>2. At "Let us take minus one" [Վերցնենք մինուս մեկի] new axes, the formula, 24 terms.<br>3. At "The ceiling and the floor" [Առաստաղն ու հատակը] the curtain runs to the right, ceiling and floor close in, the room becomes a slit; at "the terms between them" [նրանց միջև եղած] the double inequality and its conclusion, one INK level at 0.<br>4. At "the other way round" [Եվ հակառակը] the second direction as one line, 'theorem 3.1'.<br>5. At "if and only if" [այն և միայն այն դեպքում] the framed line with 'bounded sequence' above it; 1,5 s of silence. | `x_n = (-1)ⁿ/n`; `z_n ≤ x_n ≤ y_n`; `y_n → a, z_n → a ⇒ x_n → a`; `x_n → a ⇒ x_{n_k} → a`; `lim x_n = a ⇔ lim sup x_n = lim inf x_n = a` |
| `task_ask` | The last problem, a sequence made of three groups. The first, the fifth, the ninth term and so on are equal to one. A term with an even number is one over n, the remaining ones are minus one plus two over n. Find all partial limits, then the upper and the lower one. And does the floor touch any term? Pause and solve. | 1. At "The last problem" [Վերջին խնդիրը] the task card.<br>2. At "The first, the fifth" [Առաջին, հինգերորդ] row 1, at "with an even number" [Զույգ համարով] row 2, at "the remaining ones" [մնացածը՝ մինուս] row 3; then the first eight values.<br>3. At "Find all partial limits" [Գտեք բոլոր] question 1, at "then the upper" [հետո՝ վերինն] question 2, at "does the floor touch" [հատակը հպվո՞ւմ է] question 3.<br>4. At "Pause and solve" [Դադար տվեք] the pause sign; after the voice the ring, 10 s. **No plot: it would show the levels.** | `x_n = 1, n = 1, 5, 9, ...`; `x_n = 1/n, n = 2, 4, 6, ...`; `x_n = -1 + 2/n, n = 3, 7, 11, ...`; `1; 1/2; -1/3; 1/4; 1; 1/6; -5/7; 1/8` |
| `task_answer` | The partial limits are one, zero and minus one. So the upper one is one, the lower one minus one, and the limit does not exist. The floor is at minus one from the very beginning: all terms are greater than that, but the third group comes as close to it as we like. So the floor touches no term. | 1. At "The partial limits are" [Մասնակի սահմանները մեկը] the plot with 24 terms; the three groups pulse in turn, three INK levels with their numbers.<br>2. At "So the upper one" [Ուրեմն վերինը] the ceiling comes down to 1, at "the lower one minus one" [ստորինը՝ մինուս մեկը] the floor comes up to -1, the names on the panel; at "does not exist" [սահմանը գոյություն չունի] `lim x_n` crossed out.<br>3. At "The floor is at" [Հատակը հենց սկզբից] the curtain runs over eight terms, ceiling and floor stand still.<br>4. At "all terms are greater" [բոլոր անդամները դրանից] the first fact, at "the third group" [բայց երրորդ խումբը] the second one; the dots of the third group light up and come down towards the floor.<br>5. At "So the floor touches" [Ուրեմն հատակը] 'no' at the question, `-5/7` with an INK cross, x_11 below it; 1,5 s of silence. | `1`, `0`, `-1`; `lim sup x_n = 1`, `lim inf x_n = -1`; `-1 + 2/n > -1`, `-1 + 2/n → -1`; `-5/7`, `x_11 = -9/11 < -5/7` |
| `takeaway` | Let us sum up. The ceiling of a bounded sequence tends to the upper limit, the floor to the lower limit. Finitely many terms are greater than the upper limit plus epsilon, infinitely many are greater than the upper limit minus epsilon. If these two limits are equal, the sequence is convergent. | The takeaway card (below); 'the sequence is bounded' is its heading from the first frame.<br>1. At "The ceiling of a bounded" [Սահմանափակ հաջորդականության] line 1, at "the floor to the lower" [հատակը՝ ստորին] line 2.<br>2. At "the upper limit plus" [Վերին սահման գումարած] line 3, at "the upper limit minus" [վերին սահման հանած] line 4.<br>3. At "If these two limits" [Եթե այս երկու] line 5, framed. | `lim sup x_n = lim y_n`, `lim inf x_n = lim z_n`; `L = lim sup x_n`; `x_n > L + ε`, `x_n > L - ε`, `ε > 0`; `lim x_n = a ⇔ lim sup x_n = lim inf x_n = a` |
| `closing` | A question to think about at home, write the answer in the comments. Let us take minus one to the n-th power and the same with the opposite sign. The upper limit of both is one. How are the upper limit of the sum of two bounded sequences and the sum of their upper limits related? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there to the last frame**; the question card at the right; at "write the answer" [պատասխանը գրեք] the invitation to comment.<br>2. At "minus one to the n-th" [մինուս մեկի էներորդ] the two formulas; at "of both is one" [Երկուսի վերին սահմանն] their upper limits. No dots, no sum of the two written out.<br>3. At "How are the upper limit" [Ինչպե՞ս են կապված] the general line for two bounded sequences with a question mark between its two sides, the credit line; 2 s of silence after the voice. | `u_n = (-1)ⁿ`, `v_n = -(-1)ⁿ`; `lim sup u_n = 1`, `lim sup v_n = 1`; `lim sup (a_n + b_n) ? lim sup a_n + lim sup b_n` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring (look and place
of `task_ask` in `scenes/skew_lines_narrated.py`) starts after the last syllable and runs the full length of the table. During it nothing
moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_limsup -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1 | `up_ask` | 47 | 6 | says which number the upper terms approach when n grows | a) 3/2: the largest term is what strikes the eye, but it is reached once, at number 2. c) none: true that all are greater than 1, but a limit need not be a term, the distance is 1/n | `partial`: 1 is the limit of the even terms, the largest partial limit |
| 2 | `ceiling_ask` | 84 | 8 | computes y_1, y_2, y_3, y_4 from the first terms | -2, 3/2, -4/3, 5/4: the first uncovered term instead of the highest of all. 3/2, 5/4, 7/6, 9/8: one step down each time, but covering an odd term changes nothing | `curtain`: only even terms move the ceiling, odd ones move the floor |
| 3 | `rise_ask` | 59 | 7 | finds the ceiling of 1 - 1/n with nothing and with one term covered | 0 and 1/2: the terms grow, so the ceiling seems to grow with them; it is above the whole future from the start. "There is none": no largest term exists, but the exact upper bound does | `rise_answer`, `limit`: a ceiling never rises, so its limit exists; the final task |
| 4 | `slip_ask` | 74 | 7 | decides between two sentences: from some number on nothing above 1, nothing above 1,1 | both: the word "upper" sounds like an upper bound, and for a limit one says "from some number on". Neither: all upper terms are above 1, so nothing seems to bound them later either. The first alone: 1 is the upper limit, 1,1 seems too high | `slip_answer`: the second sentence is the right one for ε = 1/10, and for every ε |
| 5 | `count_ask` | 38 | 8 | solves 1 + 1/n > 1,1 for even n | 5: the tenth term is counted, it is equal to 1,1. 9: all n below 10, the odd terms are negative. Infinitely many: true for 1, not for 1,1 | `count_answer`, `largest`: finitely many above c + ε, infinitely many above c - ε |
| 6 | `task_ask` | 114 | 10 | finds three partial limits, takes the largest and the smallest, says whether the floor is reached | 0 forgotten: the middle group looks like noise. Lower limit -5/7: the smallest written term. "The floor touches": so it was in our first example | the final task |

Stop 5 comes soon after stop 4 on purpose: it is the number behind the second student's sentence.

## Takeaway card

Heading, from the first frame: 'the sequence is bounded'.

1. ceiling: lim sup x_n = lim y_n;
2. floor: lim inf x_n = lim z_n;
3. L is the upper limit, ε > 0 any: x_n > L + ε for finitely many n;
4. x_n > L - ε for infinitely many n;
5. the limit exists exactly when the upper and the lower limit are equal (framed).

It stays, small (text at an effective size of at least 20), beside the open question on the last frame.

## Final task (`task_ask`, `task_answer`)

1 for n = 1, 5, 9, ...; 1/n for even n; -1 + 2/n for n = 3, 7, 11, ... In one formula it is sin(nπ/2)·(1 - 1/n) + 1/n; that is not shown,
the three rows are enough and leave the pause for the task. Partial limits 1, 0, -1; upper limit 1, lower limit -1, no limit. New against
the first example: a third group that neither ceiling nor floor sees, both stand still from the start, and the floor is an exact lower
bound that no term reaches (stop 3 upside down).

## Closing question (not answered in the video)

The upper limits of (-1)ⁿ and -(-1)ⁿ are 1; how do the two sides compare in general? The answer is in `BRIEF.md` for us; it is never shown or
said, and no other beat adds two sequences.

## Rigour, for the build

- **sup and inf** are taken over the infinite set {x_n, x_{n+1}, ...}, not over the terms in the picture. In the first example they are
  reached, because the even terms decrease and the odd ones increase; in `rise_answer` and in the floor of the final task they are not.
- **Definition.** As in the book: the upper limit is the largest partial limit. That it exists and equals lim y_n is theorem 3.3 and is
  shown in `largest` for a bounded sequence. `limit` only says that in our first example the two numbers agree.
- **No other partial limit** (`partial`): a convergent subsequence has infinitely many terms in one of the two groups; these form a
  subsequence of it with the same limit (theorem 3.1), and their group has the limit 1 or -1.
- **Two different partial limits, no limit** (`partial`, `task_answer`): if x_n → a, every subsequence tends to a (theorem 3.1).
- **The limit of the ceiling** (`limit`): y_n does not increase and y_n ≥ z_n ≥ z_1, so it is monotone and bounded. It may come down in
  infinitely many steps, as in our example, so nobody says that it stops. For the floor z_n ≤ y_n ≤ y_1.
- **After some number** (`slip_answer`): ε first, then N, which depends on it; the inequality is strict. N ≥ 1/ε is enough, because n > N gives
  1/n < ε. For ε = 1/10 this is N = 10: the tenth term is equal to 1,1 and fails the strict inequality.
- **Finitely many above c + ε:** x_n ≤ y_n < c + ε for n > N(ε). "Finitely many" may be none (in `rise_answer` it is).
- **c is a partial limit:** y_n ≥ c > c - ε, so for every n there is a k ≥ n with x_k > c - ε: infinitely many terms above c - ε. All but
  finitely many of them are below c + ε, so infinitely many lie in the open band, for every ε > 0, and theorem 3.2 applies.
- **None is larger:** for d > c take the level (c + d)/2. A subsequence with the limit d would have all its terms from some place on above that
  level, but only finitely many terms are there.
- **The floor:** inf{x_n, ...} = -sup{-x_n, ...}: the floor of x_n is minus the ceiling of -x_n, so lim z_n is the smallest partial limit.
- **Not bounded from above:** y_n = +∞ for every n and the upper limit is +∞. One small line in `limit`; the voice always says "bounded".
- **Limit and equality** (`meet`): both directions are on the screen; the framed line has the heading 'bounded sequence'.
- **"By a step"** in `curtain` is about this example. For other sequences covering a term usually changes nothing.

## Notes for the build

- The curtain edge e is one tracker; ceiling and floor are functions of it: a term is covered when the edge has passed it, then the line
  moves. Cause before effect, and ceiling and floor never move at the same time in the first example.
- At number 17 the room is still open: y_17 = 19/18, z_17 = -18/17. It must not look as if the ceiling had reached 1; the levels 1 and -1 are
  not drawn in this beat, they come back in `limit`.
- The strip runs from 0,85 to 1,55. There x_8 = 1,125 is visibly above 1,1 and x_10 lies on it; on the full plot the two could not be told
  apart. `slip_answer` uses ε = 1/4 and 1/7, not 1/10: that would show the answer of stop 5.
- Until `up_answer` nothing may show 1: no tick, no seventh term. In `rise_ask` the same.
- The irregular sequence of `partial`, `limit` and `largest` is made up (24 values in the stage file); its limits have no numbers on the
  screen, only c.

**Settled in the code** (`animations/scenes/ma_limsup_narrated.py`, pictures in `ma_limsup_stage.py`), where it differs from the table:

- `partial`: at its last question the plot gives way to the irregular sequence of `limit`: there no groups can be seen. It shows why a
  tool is needed that does not look for groups.
- `ceiling_answer`: of the values at the dots only the one stays on which the ceiling lies; the others would stand on the line.
- `limit`: the two students of the next beat get their plot from here: staircases and levels fade, the terms stay.
- `slip_answer`: the frame round the statement comes with its last line, not with the first.
- `rise_answer`: the ceiling pales while the trial level at 0,9 stands. A trial level is INK, so that the ceiling itself never goes down and up.
- `largest`: the names of the levels stand between plot and panel, so the panel of this beat begins a little further to the right. Above the
  level (c + d)/2 it says 'finitely many'.
- `takeaway`: a small picture of the room at number 7 beside lines 1 and 2; it goes when the card moves to the left.
- Terms are drawn over ceiling and floor, so that one sees on which term a line lies.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Իջնող առաստաղ / հաջորդականության վերին և ստորին սահմանները |
| `up_ask` | Ո՞ր թվին են մոտենում վերևի անդամները / ա) 3/2՝ ամենամեծ անդամը / բ) 1 / գ) այդպիսի թիվ գոյություն չունի. բոլորը մեծ են 1-ից / Դադար տվեք և ընտրեք |
| `partial` | ենթահաջորդականություն / մասնակի սահման / վերին սահման / ստորին սահման / Թեորեմ 3.1 / Ուրիշ մասնակի սահման գոյություն չունի. ընտրված անդամներից անվերջ թվով՝ նույն խմբից են |
| panel | առաստաղ / հատակ / ծածկված է / ճշգրիտ վերին եզր / ճշգրիտ ստորին եզր |
| `ceiling_ask` | Ի՞նչ բարձրության վրա է առաստաղը / Դադար տվեք և գտեք |
| `rise_ask`, `rise_answer` | Կարո՞ղ է առաստաղը բարձրանալ / Դադար տվեք և մտածեք / Ոչ մի անդամ չի հպվում |
| `limit` | Հաջորդականությունը սահմանափակ է / Մոնոտոն և սահմանափակ, ուրեմն զուգամետ / Եթե վերևից սահմանափակ չէ |
| `slip_ask`, `slip_answer` | Ինչ-որ համարից սկսած ոչ մի անդամ ... -ից մեծ չէ / Ո՞վ է ճիշտ / երկուսն էլ / ոչ մեկը / Դադար տվեք և մտածեք / Վերին սահմանը կարող է վերին եզր չլինել / ամենափոքր վերին եզրը |
| `count_ask`, `count_answer` | Ճիշտ քանի՞ անդամ է մեծ 1,1-ից / Դադար տվեք և հաշվեք / n-ը զույգ է / անվերջ թվով / Կենտ համարներով անդամները շատ ավելի ցածր են |
| `largest` | վերջավոր քանակով / անվերջ թվով / Թեորեմ 3.2. c-ի ցանկացած շրջակայքում անվերջ թվով անդամներ կան / Թեորեմ 3.3 |
| `meet` | Ե՞րբ գոյություն ունի սահմանը / Սահմանափակ հաջորդականություն |
| `task_ask`, `task_answer` | Վերջին խնդիրը / 1. Բոլոր մասնակի սահմանները / 2. Վերին և ստորին սահմանները / 3. Հատակը հպվո՞ւմ է որևէ անդամի / Դադար տվեք և լուծեք / Հպվո՞ւմ է հատակը / Ոչ |
| takeaway card | Հաջորդականությունը սահմանափակ է / առաստաղը / հատակը / վերջավոր քանակով n / անվերջ թվով n / Սահմանը գոյություն ունի այն և միայն այն դեպքում, երբ |
| closing card | Մի հարց տանը մտածելու համար / Եթե երկուսն էլ սահմանափակ են, ինչպե՞ս են կապված այս երկու թիվը / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Length

21 beats, 5620 characters, 8:57 with 55.5 s of pauses and holds and 7.3 s after the beats. That is 46 s in the six stops, 9,5 s of
holds (`curtain` 2, `largest` 2,5, `meet` 1,5, `task_answer` 1,5, `closing` 2) and 0,35 s after every beat, all on top of the voice at
710 characters a minute. The silent draft of 2026-12-24 runs 8:40,5: its clips are made for 750 characters a minute.

Cut from version 1 to make room for the missing steps of the proof: "all the same" in `hook`; "never comes back" in `up_answer`; the wrong
first answer in `ceiling_answer` and the one of the final task are only on the screen; "only old ones are covered" and "comes down or stays"
in `rise_answer`; "and so on" in `rise_ask`; the comparison of three numbers in `slip_answer` became one of two; the sine formula of the final
task and the last sentence about zero; one of the two closing questions.

If the voiced cut still runs over, the first thing to go: "Whoever said zero and one half" in `rise_answer` (the crosses say it).

## Changed against the brief

1. **"Ceiling" instead of "lid"** («առաստաղ», not «կափարիչ»). It makes a pair with the floor («հատակ»), the space between them is a room that
   becomes lower, and it is the word behind the mistake of stop 4: the upper limit is taken for a ceiling of the terms.
2. **Stop 1 comes before the partial limits.** In the brief the crowds "near 1 and near -1" are named first, which answers it. For the same
   reason only six terms and no tick at 1 are on the screen until the answer.
3. **A new stop 3: the ceiling of 1 - 1/n.** The brief says "the lid can only come down" without a question. An increasing sequence is the
   natural doubt; it also shows an exact bound that no term reaches, which the final task needs.
4. **Stop 4 is a decision between two sentences** (since version 2), with 1 and with 1,1. The brief's slip alone was answered before: every
   upper term is greater than 1 since stop 1. What is new is that 1,1 works.
5. **A new stop 5: how many terms are above 1,1.** The brief gives "finitely many, infinitely many" as a statement. Now the student finds the
   four, with the equality at number 10 as the trap.
6. **The proof that the ceiling finds the largest partial limit is in the video** (`largest`), with c + ε and c - ε, as in the book.
7. **The final task asks for all partial limits first and whether the floor touches a term.** With the upper and the lower limit alone it
   would be the first example with new numbers.
8. **y_n and z_n** instead of b_n: the book's letter for the exact upper bound, and the older scene's for the lower one. The sequences of the
   closing question are therefore called u_n, v_n and a_n, b_n.
