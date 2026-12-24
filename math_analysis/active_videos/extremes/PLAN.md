# The largest natural number is one: why a maximum must first exist (script, version 1)

The script of the video `ma_extremes`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_extremes.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24 from
`BRIEF.md`. Coordinates and sizes are decided in the build. Not reviewed and not seen by the owner yet.

`python -I math_analysis/active_videos/extremes/check_numbers.py` (about 1 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Ամենամեծ բնական թիվը մեկն է» (The largest natural number is one). No subtitle: the names of the theorems come in
`theorem`, because a subtitle about existence would answer the first stop.

**After the video the student can:**

1. say why "let M be the largest value" is a claim that needs a proof;
2. state Weierstrass's theorem with its three conditions (continuous, ends included, bounded) and lose the largest value by dropping
   each of them;
3. say which step of the proof uses which condition;
4. find a largest value: first existence, then compare the candidates;
5. handle an open interval, about which the theorem says nothing: add the ends and see where the largest value lies.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 3.2.3, theorems 2.3 and 2.4 (PDF pages 80-82); the proof is the book's second proof
of 2.4. The candidates (derivative zero, no derivative, ends) come from chapter 4 and from school. The joke is Perron's paradox. The box and
the fence are ours.

## The thread

One picture runs through the video: **a point climbs towards a height, and the question is whether it has a place to arrive.** On the
open interval the place is missing (RED ring), on the segment it is there (glowing dot). The proof says why it is always there on a segment, the box
uses it, and the fence shows that it can be there without the theorem.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the function and its graph; the end points of a graph that belong to it |
| ORANGE | the height the values climb to: the exact upper bound, the line M, the levels 1, 2, 3 |
| RED | what is missing or fails: the hollow ring where a largest value would have to be, the slip, a broken condition, the cross on a wrong answer |
| INK | words, formulas, the climbing point (small dot, no glow) and the reached largest value (larger dot **with a glow**) |
| MUTED | axes, ticks, guides, points of the sequence that were not chosen, former positions |

**The glow means one thing only: a largest value that is reached.** The three conditions are three chips, always in the same order and
at the same place at the top of the right column: unlit, lit (check), or RED (broken).

## Fixed places on the screen

The picture stands on the left (about 60 % of the width), one at a time. The right column holds the three chips at the top and under them one
block: a card, the question of a stop, or the three steps of the proof. The steps keep their places from `gather` to `bounded`. The pause
sign with its ring always stands at the bottom of the right column. One caption line at the bottom, usually empty.

## The curves (exact)

| where | function | why this one |
|-------|----------|--------------|
| `open_ask` to `theorem` | f(x) = x on (0; 1), then on [0; 1] | enlarged twice about (1, 1) it is exactly the same picture, so the point can climb for ever |
| `break_answer`, `step_ask` | f(x) = x for 0 ≤ x < 1, f(1) = 0 | the upper bound 1 is the same, the end is there, only continuity is gone |
| the proof | f(x) = 1 - cos πx on [0,3; 3,8], shown with letters only | two equal tops, 2 at c = 1 and at x = 3, so points with values near M really jump to and fro and one has to choose; lowest value 0 at x = 2, inside |
| its points | x_n = 1 - 0,4/√n for odd n, x_n = 3 + 0,4/√n for even n | f(x_n) > M - 1/n for every n; the odd ones climb the left hill from the left, as in `climb` |
| `step_answer` | arctan x on the whole line, x_n = n | arctan n > π/2 - 1/n, and the points run away |
| `bounded` | 1/x on (0; 1], x_n = 1/(n + 1) | the value at x_n is n + 1 > n, and the points go to the missing 0 |
| the box | V(s) = s(12 - 2s)² on [0; 6] | 0, 128, 0 at the candidates 0, 2, 6 |
| the fence | S(x) = x(10 - x) on (0; 10), then on [0; 10] | 0 at the added ends, 25 at 5 |

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in the
Armenian text. Words on screen are in single quotes (Armenian in the build, the texts are listed below).

<!-- beats:ma_extremes -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Let us prove that the largest natural number is one. Line one: denote the largest natural number by N. Line two: if it is not one, then its square is a larger natural number. Line three: this is impossible, because N is the largest. Line four: so N is one. | 1. At "the largest natural number is one" [ամենամեծ բնական թիվը մեկն է] the title; under it a number line with ticks 1, 2, 3 and an arrow at its end.<br>2. At "Line one" [Առաջին տող] line 1, 'N is the largest natural number'; a mark N far to the right.<br>3. At "Line two" [Երկրորդ] line 2; on the number line an arc from N to a mark N² further right.<br>4. At "Line three" [Երրորդ] line 3, 'impossible, N is the largest'; the arc gets an INK stroke through it.<br>5. At "Line four" [Չորրորդ] line 4, framed; the mark N slides to 1. | `N ≠ 1 ⇒ N^2 > N`; `N = 1` |
| `slip_ask` | But two is larger than one. So there is a slip in one of the four lines. In which one? Pause the video and find the slip. | 1. At "two is larger than one" [երկուսը մեկից մեծ է] the inequality beside line 4.<br>2. At "in one of the four lines" [չորս տողից մեկում] all four lines pulse together, so that none stands out; 'Find the slip'.<br>3. At "In which one" [Ո՞ր տողում] an empty box in front of every line.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 6 s of thinking time. | `2 > 1` |
| `slip_answer` | In the first line. The other steps are right: if the largest natural number existed, it would be one. But it does not exist. The argument found the only candidate, but did not prove that the largest exists. The words "denote the largest" are already a claim. | 1. At "In the first line" [Առաջին տողում] line 1 turns RED; on the number line the mark N becomes a hollow RED ring.<br>2. At "The other steps are right" [Մնացած քայլերը ճիշտ են] checks at lines 2 to 4, a bracket in front of them: 'if the largest exists, it is 1'.<br>3. At "it does not exist" [այն գոյություն չունի] on the number line an arc from N to N + 1, and from there the next one.<br>4. At "the only candidate" [միակ թեկնածուին] the 1 is framed, 'candidate'.<br>5. At "did not prove" [չապացուցեց] beside it 'does it exist?'.<br>6. At "are already a claim" [արդեն պնդում է] line 1 is written anew: 'claim: a largest natural number exists', with a RED cross; small: 'Perron's paradox'. | `N ≠ 1 ⇒ N^2 > N`; `N + 1 > N` |
| `box` | And do we not make the same mistake ourselves? From the corners of a square sheet we cut four equal squares and fold a box. If they are small, the box is low; if they are large, it is narrow. Which box has the largest volume? Usually we set the derivative equal to zero and find the candidate. But how do we know that the largest volume exists? | 1. At "the same mistake" [նույն սխալը] the four lines go; the square sheet, 12 cm on both sides.<br>2. At "we cut four equal squares" [կտրում ենք չորս հավասար քառակուսի] the squares with side s leave the corners, dashed fold lines.<br>3. At "fold a box" [ծալում տուփ] the sides fold up; edges s, 12 - 2s, 12 - 2s, then the formula.<br>4. At "the box is low" [տուփը ցածր է] s shrinks, 'low'; then s grows, 'narrow', in one move. **No readout of s or V, no graph.**<br>5. At "Which box" [Ո՞ր տուփի] the question 'the largest volume?'.<br>6. At "set the derivative equal to zero" [ածանցյալը հավասարեցնում ենք զրոյի] the equation, unsolved, 'candidate'.<br>7. At "how do we know" [որտեղի՞ց գիտենք] the same words as in the joke: 'does it exist?'. | `V(s) = s(12 - 2s)^2`; `V'(s) = 0`; `12` |
| `open_ask` | Let us begin with the simplest function: its value is x itself. x is in the open interval from zero to one, without the ends. What is the largest value? First option: one. Second: zero point nine, nine, nine and so on. Third: it does not exist. Pause the video and give a reason for your choice. | 1. At "the simplest function" [ամենապարզ ֆունկցիայից] axes with ticks 0 and 1, the formula, the graph.<br>2. At "in the open interval" [բաց միջակայքում է] the inequality; both ends of the graph are hollow BLUE rings.<br>3. At "What is the largest value" [Ո՞րն է մեծագույն արժեքը] the question card.<br>4. At "First option" [Առաջին տարբերակ] option a.<br>5. At "Second" [Երկրորդ] option b.<br>6. At "Third" [Երրորդ] option c, 'does not exist'.<br>7. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `f(x) = x`; `0 < x < 1`; `1`; `0,999…` |
| `climb` | It does not exist. Take any number of the interval, for example nine tenths. The midpoint between it and one is larger and is again in the interval. Let us climb there and enlarge the picture two times: everything is the same, one is still ahead. Closer. Even closer. But the point never arrives. One is the exact upper bound of the values, but it is not a value itself. | **High point, first half: the point has no place to arrive.**<br>1. At "It does not exist" [Գոյություն չունի] the check on option c, the card goes; the ring at (1, 1) turns RED.<br>2. At "for example nine tenths" [օրինակ՝ զրո ամբողջ ինը տասնորդական] the climbing point on the graph, its value on the height axis.<br>3. At "The midpoint" [միջնակետն] two equal arrows from the point to the midpoint and on to 1; the inequality.<br>4. At "Let us climb there" [Բարձրանանք այնտեղ] the point hops to the midpoint.<br>5. At "enlarge the picture" [նկարը խոշորացնենք] the picture grows two times about (1, 1), the ring stays where it is, and the point stands again where it stood before the hop.<br>6. At "Closer" [Ավելի մոտ] hop and zoom, hop and zoom, one steady rhythm; only the numbers on the axis change.<br>7. At "never arrives" [երբեք չի հասնում] after the eighth hop it stands still, the ring pulses.<br>8. At "the exact upper bound" [ճշգրիտ վերին եզրն է] the ORANGE line at height 1 with its formula.<br>9. At "not a value itself" [ինքն արժեք չէ] the inequality under it; for option b one line: 'finitely many nines: one more nine is larger; infinitely many: this is 1'. **Hold 1,5 s**: one more hop and zoom without words. | `x < (x + 1)/2 < 1`; `0,9`; `0,95`; `0,975`; `0,9875`; `0,99375`; `0,996875`; `0,9984375`; `0,99921875`; `0,999609375`; `sup_{(0; 1)} f = 1`; `f(x) = x < 1`; `0,(9) = 1` |
| `theorem` | Now let us include the ends, and the point has a place to arrive: at the right end the value is one. Weierstrass's theorem says that this is no accident: a function continuous on a segment takes its largest and its smallest value. There are three conditions: the function is continuous, the ends are included, and the domain is bounded. | **High point, second half: the same picture, now it lands.**<br>1. At "include the ends" [ներառենք ծայրերը] back to the full size in one move; the interval on the axis gets its two filled ends.<br>2. At "a place to arrive" [կետն ունի որտեղ հասնել] the point runs up the graph into the ring; the ring closes and becomes the glowing dot.<br>3. At "the value is one" [արժեքը մեկ է] its value on the height axis.<br>4. At "a function continuous on a segment" [հատվածում անընդհատ ֆունկցիան] the theorem card; at its head f and [a; b].<br>5. At "its largest" [իր մեծագույն] the general formula, 'there exist c and d in [a; b]'; in the picture c = 1, d = 0.<br>6. At "There are three conditions" [Երեք պայման կա] the three chips, one at each condition; a brace joins the second and the third, 'segment'. | `0 <= x <= 1`; `f(1) = 1`; `m = f(d) <= f(x) <= f(c) = M` |
| `break_ask` | Now let us keep the segment from zero to one, with its ends. Draw the graph of a function that is defined at all points of the segment but does not take a largest value. Which condition did you give up? Pause the video and draw. | 1. At "keep the segment" [պահենք զրոյից մեկ հատվածը] empty axes; the segment lies on the x axis with two filled ends.<br>2. At "defined at all points" [որոշված է հատվածի բոլոր կետերում] a thin vertical guide runs from 0 to 1, both included, 'a value at every point'.<br>3. At "does not take a largest value" [մեծագույն արժեք չի ընդունում] the wish in the right column.<br>4. At "Which condition" [Ո՞ր պայմանից] the three chips pulse together. **No graph, not even a ghost.**<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `[0; 1]` |
| `break_answer` | Continuity: no other condition was left. For example, the graph climbs towards one, but at the last point the value falls to zero. Again one is not a value. And if you drew nothing at the last point, the function is not defined there, and the segment has lost its end. | 1. At "Continuity" [Անընդհատությունից] the first chip turns RED, the other two get their checks.<br>2. At "the graph climbs" [գրաֆիկը բարձրանում է] the graph of x is drawn up to a RED ring at (1, 1).<br>3. At "falls to zero" [արժեքն ընկնում է զրո] a dashed RED line down to a filled BLUE dot at (1, 0); the function in two lines.<br>4. At "one is not a value" [Մեկը դարձյալ արժեք չէ] the ORANGE line at 1 with its formula; the ring pulses.<br>5. At "drew nothing at the last point" [վերջին կետում ոչինչ չեք գծել] the dot at (1, 0) fades for a moment; the right end of the segment on the axis turns hollow and RED, chip 2 loses its check; then both come back. | `f(x) = x` for 0 ≤ x < 1, `f(1) = 0`; `sup_{[0; 1]} f = 1`; `[0; 1)` |
| `upper` | Why are the three conditions enough? For now let us assume that the values are bounded above, and denote their exact upper bound by M. No value is larger than it, but there exist values as close to it as you like. Let us choose points whose values go to M. | 1. At "Why are the three" [Ինչո՞ւ են երեք պայմանները] the graph with two hills over [a; b]; the chips small and unlit; 'proof'.<br>2. At "For now" [Առայժմ ենթադրենք] a tag, 'for now: the values are bounded above'; it stays until `bounded`.<br>3. At "their exact upper bound" [ճշգրիտ վերին եզրը] the ORANGE line M with its formula; over each top a dashed ORANGE ring with a question mark: 'is M reached?'.<br>4. At "No value is larger" [Ոչ մի արժեք դրանից մեծ չէ] the first inequality.<br>5. At "as close to it as you like" [որքան ասես մոտ արժեքներ] a strip under M of the height 1/n gets thinner; the second inequality, 'for every n there exists x_n in [a; b]'.<br>6. At "Let us choose points" [Ընտրենք կետեր] x₁, x₂, x₃, x₄ appear one by one, each on the graph and on the axis. | `M = sup_{[a; b]} f`; `f(x) <= M`; `f(x_n) > M - 1/n` |
| `gather` | The values climb, but the points jump from hill to hill. Step one: by the Bolzano-Weierstrass lemma we choose from them a subsequence that goes to some point c. Step two: the point c belongs to the segment. | 1. At "the points jump" [կետերը ցատկոտում են] x₅ to x₈ pop up, left, right, left, right.<br>2. At "Step one" [Առաջին քայլ] step 1 in the right column, under it an empty slot, 'condition: …', as under every step from now on; the points of the right hill turn MUTED, those of the left one stay.<br>3. At "goes to some point c" [ձգտում է մի ցե կետի] c on the axis, the points run towards it; the first formula.<br>4. At "belongs to the segment" [պատկանում է հատվածին] step 2; the segment on the axis lights up from a to b; the second formula. | `x_{n_k} → c`; `a <= x_{n_k} <= b ⇒ a <= c <= b` |
| `land` | Step three: the points go to c, so the values go to the value at c. But the same values also go to M. The limit is unique, so these two numbers are equal. The point climbs, comes closer, and this time it arrives. The largest value is taken at the point c. | 1. At "the points go to c" [կետերը ձգտում են ցե-ի] step 3; the points on the axis pulse towards c.<br>2. At "the values go to the value at c" [արժեքները ձգտում են ցե կետի արժեքին] the first limit.<br>3. At "also go to M" [ձգտում են նաև մեծ էմ-ի] the second limit under it, the same left side.<br>4. At "The limit is unique" [Սահմանը միակն է] the two right sides join into the equality, framed.<br>5. At "The point climbs" [Կետը բարձրանում է] the climbing point hops along the chosen points, in the rhythm of `climb`.<br>6. At "this time it arrives" [այս անգամ հասնում է] it goes into the dashed ring at (c, M); the ring closes and glows.<br>7. At "is taken at the point c" [ընդունվում է ցե կետում] c on the axis pulses; small: 'the smallest value: the same for -f'. **Hold 2 s** | `f(x_{n_k}) → f(c)`; `f(x_{n_k}) → M`; `f(c) = M` |
| `step_ask` | Let us try the same proof on our jump, where the graph falls to zero at the last point. Which step is not true here? The first: the subsequence goes to c. The second: c is in the segment. The third: the values go to the value at c. Pause the video and choose. | 1. At "on our jump" [մեր թռիչքի վրա] the graph of `break_answer` on the left with its line M = 1 and three points of the sequence, x = 1/2, 2/3, 3/4; the three steps stay on the right.<br>2. At "falls to zero" [ընկնում է զրո] the dot at (1, 0) pulses.<br>3. At "Which step" [Ո՞ր քայլն] an empty box in front of every step; the formulas of the steps fade, the three empty slots stay.<br>4. At "The first" [Առաջինը] step 1 pulses.<br>5. At "The second" [Երկրորդը] step 2.<br>6. At "The third" [Երրորդը] step 3.<br>7. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `M = 1`; `f(1) = 0`; `1/2`; `2/3`; `3/4` |
| `step_answer` | The third. The points go to the right end, and it is in the segment. But the values go to one, while the value at the end is zero. This is where continuity is needed. If you chose the second, you remembered the open interval: there c is exactly the missing end. And the first step needs a bounded domain: with the arctangent the points go to infinity. | 1. At "The third" [Երրորդը] step 3 turns RED.<br>2. At "go to the right end" [ձգտում են աջ ծայրին] the points run to 1; checks at steps 1 and 2.<br>3. At "the values go to one" [արժեքները ձգտում են մեկի] the limit at height 1.<br>4. At "the value at the end is zero" [ծայրում արժեքը զրո է] the RED gap between the ring and the dot.<br>5. At "continuity is needed" [որտեղ է պետք անընդհատությունը] the chip 'f is continuous' moves to step 3, into its empty slot, and stays there, lit.<br>6. At "the open interval" [բաց միջակայքը] the picture shrinks to the upper third; under it x on (0; 1) with its RED ring; the chip 'the ends are included' moves to step 2.<br>7. At "a bounded domain" [սահմանափակ տիրույթը] the chip 'the domain is bounded' moves to step 1.<br>8. At "with the arctangent" [արկտանգենսի դեպքում] the third picture: arctan with the ORANGE line π/2, the points 1, 2, 3, 4 run out to the right. | `x_n = n/(n + 1) → 1`; `1 ∈ [0; 1]`; `f(x_n) → 1`; `f(1) = 0`; `1 ∉ (0; 1)`; `x_n = n → +∞`; `arctan n < π/2` |
| `bounded` | Our assumption is left, that the values are bounded above. If it were not so, we would choose points whose values are larger than one, two, three and so on. By the same three steps the values would have to go to the value at c, a finite number. A contradiction. And for one divided by x, c is zero, and there is no value there. | 1. At "Our assumption is left" [Մնաց մեր ենթադրությունը] the pictures go; the tag of `upper` moves to the middle.<br>2. At "larger than one, two, three" [մեծ են մեկից, երկուսից, երեքից] ORANGE levels 1, 2, 3 like rungs, without a graph; the inequality.<br>3. At "By the same three steps" [Նույն երեք քայլով] the three steps with their chips pulse; the first limit.<br>4. At "a finite number" [վերջավոր թվի] f(c) is framed; under it the second line.<br>5. At "A contradiction" [Հակասություն] the two lines get a RED stroke between them; the tag changes to 'proved: the values are bounded above'.<br>6. At "for one divided by x" [մեկ բաժանած իքսի դեպքում] 1/x on (0; 1] over the same levels; the points 1/2, 1/3, 1/4 climb out of the picture.<br>7. At "c is zero" [ցե-ն զրոն է] a RED ring at 0 on the axis. | `f(x_n) > n`; `f(x_{n_k}) → f(c)`; `f(x_{n_k}) > n_k → +∞`; `f(x) = 1/x`; `x_n = 1/(n + 1) → 0`; `0 ∉ (0; 1]` |
| `box_ask` | Back to the box. The side of the cut square is in the segment from zero to six, and the volume is continuous. So the largest volume exists. It is either at the ends or inside, where the derivative is zero. Find all the candidates and the largest volume. Pause the video and compute. | 1. At "Back to the box" [Վերադառնանք տուփին] the sheet and the box of `box`, the formula.<br>2. At "from zero to six" [զրոյից վեց հատվածում է] the segment for s; chips 2 and 3 are lit.<br>3. At "the volume is continuous" [ծավալն անընդհատ է] chip 1 is lit.<br>4. At "the largest volume exists" [ամենամեծ ծավալը գոյություն ունի] the question 'does it exist?' of `box` gets its check.<br>5. At "either at the ends" [կա՛մ ծայրերում է] the rule: 'candidates: the ends; inner points where V' = 0', small: 'or where V' does not exist, here there are none'.<br>6. At "the derivative is zero" [ածանցյալը զրո է] the derivative, in factors.<br>7. At "Find all the candidates" [Գտեք բոլոր թեկնածուներին] two blanks, 's = ?' and 'V = ?'. **No graph.**<br>8. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `V(s) = s(12 - 2s)^2`; `0 <= s <= 6`; `V'(s) = 12(6 - s)(2 - s)` |
| `box_answer` | One hundred and twenty-eight. There are three candidates: zero, two and six. At the ends the volume is zero, and for two it is two times eight times eight. If you got two hundred, you subtracted the side of only one square from twelve. For six the derivative is zero too, but that volume is the smallest. | 1. At "One hundred and twenty-eight" [Հարյուր քսանութ] the second blank, in cm³.<br>2. At "three candidates" [Թեկնածուները երեքն են] the first blank; 0, 2, 6 as ticks on the s axis of an empty plot.<br>3. At "At the ends" [Ծայրերում ծավալը զրո է] two dots at height 0.<br>4. At "two times eight times eight" [երկու անգամ ութ անգամ ութ] the box with edges 2, 8, 8; the dot at height 128 glows, the ORANGE line.<br>5. At "If you got two hundred" [Եթե ստացաք երկու հարյուր] the wrong product with a RED cross; on the sheet both squares of one side light up.<br>6. At "For six" [Վեցի դեպքում] the graph is drawn through the three dots from 0 to 6 while the box beside it runs through its shapes; short horizontal tangents at 2 and at 6.<br>7. At "is the smallest" [ամենափոքրն է] the dot at 6 pulses; 'compare all candidates'. **Hold 1 s** | `128`; `s = 0; 2; 6`; `V(0) = V(6) = 0`; `V(2) = 2 · 8 · 8 = 128`; `2 · 10 · 10 = 200`; `V'(6) = 0` |
| `task_ask` | The last problem. With twenty metres of fence we surround a rectangular plot. The sum of two adjacent sides is ten. My friend says: a side is in the open interval from zero to ten, so the largest area does not exist. Is the friend right? If not, what is that area? Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the task card with the three chips at its head, unlit; it stays through `task_answer`.<br>2. At "twenty metres of fence" [Քսան մետր ցանկապատով] a long rectangle, 2 by 8, made of fence posts; it does not change its shape.<br>3. At "The sum of two adjacent sides" [Կից կողմերի գումարը] the two sides x and 10 - x, the area and its derivative; chip 1 is lit, 'S is continuous'.<br>4. At "in the open interval" [բաց միջակայքում է] the domain is framed; chip 3 is lit, chip 2 turns RED.<br>5. At "does not exist" [գոյություն չունի] the words of the friend as a quotation.<br>6. At "Is the friend right" [Իրավացի՞ է նա] 'yes' and 'no, S = ?' with empty boxes.<br>7. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `S(x) = x(10 - x)`; `S'(x) = 10 - 2x`; `0 < x < 10`; `20` |
| `task_answer` | Not right, and the largest area is twenty-five. About an open interval the theorem says nothing. Let us add the ends: there the area is zero. On this segment the largest value exists and is positive, so it is not at the ends but inside. There the only candidate is five. In our first example the largest value was exactly at the added end, and here it is inside. | 1. At "Not right" [Իրավացի չէ] the quotation gets a RED cross, the box 'no' its check and the number, in m².<br>2. At "the theorem says nothing" [թեորեմը ոչինչ չի ասում] 'a condition is missing: no guarantee, but no ban either'.<br>3. At "add the ends" [Ավելացնենք ծայրերը] an empty plot from 0 to 10; both ends get filled, dots at height 0; chip 2 is lit.<br>4. At "the largest value exists" [մեծագույն արժեքը գոյություն ունի] the three chips pulse.<br>5. At "is positive" [դրական է] the value at 1 as a small dot.<br>6. At "the only candidate is five" [միակ թեկնածուն հինգն է] the equation; the graph is drawn, the glowing dot at (5, 25); the fence becomes a square.<br>7. At "In our first example" [Մեր առաջին օրինակում] a small picture of x on [0; 1], the glow at its added end; the added end is taken away again: RED ring.<br>8. At "here it is inside" [այստեղ՝ ներսում] the same is done with both ends of the large plot: the glow stays. **Hold 1 s** | `25`; `0 <= x <= 10`; `S(0) = S(10) = 0`; `S(1) = 9 > 0`; `10 - 2x = 0 ⇒ x = 5`; `S(5) = 5 · 5 = 25` |
| `takeaway` | Let us sum up. A function continuous on a segment takes its largest and its smallest value. If one of the conditions is broken, this is not guaranteed. First we prove that the largest value exists, then we compare the candidates. Otherwise the largest natural number is one. | The takeaway card (below).<br>1. At "A function continuous on a segment" [Հատվածում անընդհատ ֆունկցիան] line 1 with the three chips; its small picture: the glowing dot.<br>2. At "one of the conditions is broken" [պայմաններից մեկը խախտված է] line 2; its small picture: the RED ring.<br>3. At "First we prove" [Նախ ապացուցում ենք] line 3, framed; its second half at "then we compare" [հետո համեմատում].<br>4. At "Otherwise" [Այլապես] line 4, the joke, small. | `m = f(d) <= f(x) <= f(c) = M`; `N = 1` |
| `closing` | A question to think about at home, write the answer in the comments. Of the closed curves with the length one metre, which one encloses the largest area? Here is an argument: if a curve is not a circle, it can be changed so that the length stays the same and the area grows. So the answer is the circle. What is missing in this proof, and does our theorem fill that gap? | 1. At "A question to think about" [Մի հարց տանը] the closing card on the right; the takeaway card moves to the left, small, and stays to the last frame with its lines 1 and 2 only.<br>2. At "closed curves" [փակ կորերից] three closed curves of the same length: a square, a long oval, a shape with a dent; 'length 1 m'.<br>3. At "if a curve is not a circle" [եթե կորը շրջանագիծ չէ] the argument as a quotation; the dent flips outwards about its chord: the length is the same, the filled area grows.<br>4. At "So the answer is the circle" [Ուրեմն պատասխանը շրջանագիծն է] the last line of the quotation, and a circle.<br>5. At "What is missing" [Ի՞նչ է պակասում] the question in full. **Hold 2 s**, unanswered. | `1` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710 characters a
minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the last
syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_extremes -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1, find the slip | `slip_ask` | 29 | 6 | picks the line with the slip | **4**, "the conclusion is absurd, so the slip is there": it does follow from the lines before it. **3**, "how can N² be larger if N is the largest?": exactly this makes the case N ≠ 1 impossible, a correct step. **2**, "it fails for 1": the line excludes 1 | `slip_answer`; the same question 'does it exist?' in `box`; line 3 of the takeaway |
| 2, predict | `open_ask` | 72 | 7 | chooses one of three options and gives a reason | **1:** the height is visible in the picture, and the upper bound is taken for a value; no x of the interval has the value 1. **0,999…:** "the last number before 1"; with finitely many nines a further nine is larger, with infinitely many it is 1. The joke before makes **c** a natural guess, so the stop asks for the reason, and that is what the next beat needs | `climb`: any number the student names is the start of the climb |
| 3, break a condition | `break_ask` | 73 | 8 | draws a function on [0; 1] without a largest value and names the condition | **a curve with nothing over the point 1, or over the top:** then the function is not defined on the whole segment (`break_answer` says it). **a rising line:** its largest value is at the end 1. **two equal tops:** the largest value may be reached twice. **"impossible":** forgets that the theorem has conditions. Also right: a graph that runs up to infinity near a point and has some value there | `step_ask`: the proof is tried on this example |
| 4, find the broken step | `step_ask` | 108 | 7 | decides which of three steps is not true for the jump | **2:** "the end is missing", carried over from the open interval; here the end 1 belongs to the segment. **1:** "the points do not arrive"; they go to 1, and more is not claimed | `step_answer`: every step gets the condition it uses |
| 5, compute | `box_ask` | 76 | 8 | reads the zeros of the derivative, adds the ends, computes V(2) | **200** = 2 · 10 · 10: only one square subtracted from the side. **only s = 2** as a candidate: the number is right, but nothing was compared. **6** taken as the largest because V'(6) = 0: there the volume is 0 | `box_answer`: 128 is compared with the two others; the question of `box` is closed |
| 6, final task | `task_ask` | 46 | 8 | judges the friend's argument, then finds the area; the derivative is given | **"right":** turns the theorem round, "no segment, so no largest value"; the conditions are sufficient, not necessary. **"no, because the theorem gives it":** the theorem says nothing about an open interval. **S = 100** = 10 · 10: the half of the fence taken for the side | `task_answer`; line 2 of the takeaway |

## Takeaway card

1. f is continuous on the segment [a; b] (continuous, ends included, bounded) ⇒ it takes its largest and its smallest value, at least at one point each:
   m = f(d) ≤ f(x) ≤ f(c) = M for all x in [a; b];
2. one condition is broken ⇒ nothing is guaranteed; such a value may exist or not;
3. **first:** does the largest value exist? **then:** compare the candidates, that is the ends and the inner points where f' = 0 or does not
   exist (framed);
4. small, the joke: otherwise N = 1.

**On the last frame** the card stays, small, with lines 1 and 2 only. Line 3 beside the open question would answer half of it.

## Final task (`task_ask`, `task_answer`)

A fence of 20 m, sides x and 10 - x, S(x) = x(10 - x), 0 < x < 10. It is not the box with new numbers: the domain is open, so the theorem cannot be
applied as it stands, and the student has to know what this means (nothing) and what to do about it (add the ends). On [0; 10] S is continuous,
so a largest value exists; S(1) = 9 > 0 = S(0) = S(10), so it is inside; inside S'(x) = 10 - 2x is zero only at 5; S(5) = 25. As the largest value of the
segment is reached inside, it is also the largest value on (0; 10).

## Closing question (not answered in the video)

Our answer, never shown or said there: it is missing that among all these curves one with the largest area exists; the argument has the form
of the joke ("every other one can be improved"). And our theorem does not fill the gap: it is about a function of a number from a segment, here a curve
is chosen. In the build: no word 'exists' in this beat, line 3 of the card is gone, no areas as numbers.

## Rigour, for the build

- **What "arrives" means.** Hopping to midpoints the point never arrives, also on the segment; what changes with the end is that the place exists: c = 1
  belongs to the domain and f(1) = 1. That is why the voice says "has a place to arrive", and why in `theorem` the point runs along the graph and does
  not hop. In `land` the hops are the chosen points x₁, x₃, x₅, ...; the last move goes to their limit c, which is not one of them.
- **`climb`:** 0,9 is only an example; the inequality on the screen holds for every x < 1. The numbers are exact, one digit more with every hop.
- **`upper`:** a nonempty set of numbers that is bounded above has an exact upper bound; the course has this before 3.2.3. For the same reason
  as in the joke the tag 'for now' must stay visible until `bounded`.
- **`gather`:** the lemma needs that all x_n lie in one bounded set, and step 3 needs continuity at c. The voice does not name a condition in `gather` and `land`,
  because which step uses which one is the content of stop 4 and its answer. So that this does not look like a gap, every step has its visible empty slot,
  filled in `step_answer`.
- **`land`:** M - 1/n_k < f(x_{n_k}) ≤ M, so these values go to M.
- **`bounded`:** the proof of theorem 2.3. No graph may be drawn for it, since such a function on a segment does not exist. 1/x shows where it does
  happen: the points go to 0, and 0 is not in (0; 1]. The voice's "c is zero" is short for this.
- **`box_ask`:** if the largest value is at an inner point and the derivative exists there, it is zero. V is a polynomial, so the case "no derivative"
  does not occur; the card says so. At s = 0 and s = 6 there is no real box, the volume is 0.
- **`box_answer`:** V'(6) = 0 is the value of the formula at an end; the point 6 is a candidate because it is an end.
- **`closing`:** the flip of the dent is Steiner's reflection: exactly the same length, larger area.
- The smallest value: the same theorem for -f; one line on the screen in `land`.

## Notes for the build

- `climb`: the first pair slower (hop 0,6 s, zoom 1,4 s), then seven equal ones (0,45 s and 0,65 s), 9,7 s in all from "Let us climb there" to "never arrives".
  In the hop the point moves, in the zoom everything except the ring moves; with both at once the point would seem to stand still. The
  readout changes in the hop. It is the same picture after every pair, so one helper is enough.
- `theorem`, step 1: from the enlarged picture back to the full one in one move (1,2 s), then the run (1,5 s).
- `box`: the box is drawn in a fixed parallel projection; s runs from 2,5 down to 0,5 and up to 5. Without a readout, so that nobody reads off a value.
- `step_answer`: the three small pictures stand at the height of their steps, 1 at the top (arctan), 2 (open interval), 3 (jump). They arrive in the
  order 3, 2, 1, as they are named.
- `box_answer`: the graph comes last, after the three dots; the student sees that the theorem needs only the three numbers.
- `task_answer`, steps 7 and 8: the same gesture twice, taking away the ends. Once the largest value goes with them, once it stays.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Ամենամեծ բնական թիվը մեկն է |
| `hook` | N-ն ամենամեծ բնական թիվն է / Անհնար է. N-ն ամենամեծն է |
| `slip_ask` | Գտեք սխալը / Ո՞ր տողում / Դադար տվեք և գտեք սխալը |
| `slip_answer` | Եթե ամենամեծը գոյություն ունի, ապա այն 1-ն է / թեկնածու / Գոյություն ունի՞ / Պնդում՝ ամենամեծ բնական թիվը գոյություն ունի / Պերոնի պարադոքսը |
| `box` | 12 սմ / ցածր / նեղ / Ո՞րն է ամենամեծ ծավալը / թեկնածու / Գոյություն ունի՞ |
| `open_ask` | Ո՞րն է մեծագույն արժեքը / ա) / բ) / գ) գոյություն չունի / Դադար տվեք և հիմնավորեք |
| `climb` | ճշգրիտ վերին եզր / Վերջավոր թվով ինների դեպքում ևս մեկ ինը տալիս է ավելի մեծ թիվ |
| `theorem` | Վայերշտրասի թեորեմը / f-ն անընդհատ է / ծայրերը ներառված են / տիրույթը սահմանափակ է / հատված / Գոյություն ունեն c և d կետեր [a; b] հատվածում / մեծագույն արժեք / փոքրագույն արժեք |
| `break_ask` | արժեք՝ յուրաքանչյուր կետում / առանց մեծագույն արժեքի / Ո՞ր պայմանից հրաժարվեցիք / Դադար տվեք և գծեք |
| `upper` | Ապացույց / Առայժմ՝ արժեքները վերևից սահմանափակ են / Ընդունվո՞ւմ է M-ը / Ցանկացած n-ի համար գոյություն ունի x_n |
| `gather`, `land`, `step_ask` | 1. ենթահաջորդականությունը ձգտում է c-ի / 2. c-ն հատվածում է / 3. արժեքները ձգտում են f(c)-ի / Փոքրագույն արժեքի համար՝ նույնը -f ֆունկցիայի դեպքում / պայման՝ … / Ո՞ր քայլը ճիշտ չէ / Դադար տվեք և ընտրեք |
| `bounded` | հակասություն / Ապացուցված է՝ արժեքները վերևից սահմանափակ են |
| `box_ask` | Թեկնածուներ՝ ծայրերը և այն ներքին կետերը, որտեղ V' = 0 / կամ որտեղ V'-ը գոյություն չունի (այստեղ այդպիսիք չկան) / Դադար տվեք և հաշվեք |
| `box_answer` | սմ³ / Համեմատում ենք բոլոր թեկնածուներին |
| `task_ask` | Վերջին խնդիրը / S-ն անընդհատ է / «Միջակայքը բաց է, ուրեմն ամենամեծ մակերեսը գոյություն չունի» / այո / ոչ / Դադար տվեք և լուծեք |
| `task_answer` | մ² / Պայմանը խախտված է՝ երաշխիք չկա, բայց արգելք էլ չկա |
| takeaway card | Հատվածում անընդհատ ֆունկցիան ընդունում է իր մեծագույն և փոքրագույն արժեքները / Պայմանը խախտված է՝ երաշխավորված չէ / Նախ՝ գոյություն ունի՞ մեծագույն արժեքը / Հետո՝ համեմատում ենք թեկնածուներին (ծայրերը, f' = 0, f'-ը գոյություն չունի) / Այլապես ամենամեծ բնական թիվը 1-ն է |
| closing card | Մի հարց տանը մտածելու համար / երկարությունը՝ 1 մ / «Շրջանագծից տարբեր ցանկացած կոր կարելի է փոխել. երկարությունը նույնն է, մակերեսն ավելի մեծ է։ Ուրեմն պատասխանը շրջանագիծն է» / Ի՞նչ է պակասում այս ապացույցին / Մեր թեորեմը կլրացնի՞ այդ բացը / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Wordings for the owner

Used in the script first, then the alternative. None of them is decided.

| # | used | alternative | why it is a question |
|---|------|-------------|----------------------|
| 1 | մեծագույն արժեք for a function, ամենամեծ for a number, a volume, an area | ամենամեծ everywhere | the book's term against one word from the joke to the end |
| 2 | կետն ունի որտեղ հասնել | կետը հասնում է | the image of the whole video; the second is shorter but not exact, by hops the point does not arrive |
| 3 | նշանակենք մեծ էն | դիցուք մեծ էն-ն ամենամեծ բնական թիվն է | «նշանակենք» hides the claim better, and the answer quotes it |
| 4 | գտավ միակ թեկնածուին, գտեք բոլոր թեկնածուներին | թեկնածուն, թեկնածուները | the candidates are numbers, not people |
| 5 | կետերը ցատկոտում են բլրից բլուր | մի բլրից մյուսը | the points of the sequence on a graph with two tops |
| 6 | ինքն արժեք չէ | ֆունկցիան այդ արժեքը չի ընդունում | short, against the exact phrase of the theorem |
| 7 | զրո ամբողջ, ինը, ինը, ինը և այդպես շարունակ | զրո ամբողջ՝ անվերջ շատ իննով | 0,999… read digit by digit, as in A109 |
| 8 | պարփակում է ամենամեծ մակերեսը | սահմանափակում է ամենամեծ մակերեսը | the glossary has «պարփակված ծավալ»; «սահմանափակ» already means bounded here |

## Length

21 beats, 5636 characters, 8:55 with 51.5 s of pauses and holds and 7.3 s after the beats. That is 44 s in the six stops, 7,5 s of holds (`climb` 1,5, `land` 2, `box_answer` 1,
`task_answer` 1, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710 characters a minute.

If the voiced cut runs over nine minutes, the next things to go: the last sentence of `break_answer` (the screen shows it), then "If you got two hundred ..." in
`box_answer`, then "And for one divided by x ..." in `bounded`.

## Changes against the brief

1. **Six stops instead of three and a final task.** New: the broken step of the proof (stop 4), in the middle of the hardest stretch, and the box as a
   calculation (stop 5). Without them there would be more than four minutes between "break it" and the final task.
2. **The gallery is not a list after stop 3.** Each example comes where the proof breaks on it: the jump at step 3, the open interval at step 2, arctan at step 1,
   1/x where the values have no upper bound. So the examples answer "where is each condition used?", and nothing is shown twice.
3. **The final task has an open domain, 0 < x < 10.** With the segment [0; 10] it would be the box with new numbers. Now it carries the brief's trap "sufficient, not
   necessary", which had no place in the story. The side is called x, not s, because the area is S.
4. **The box is only a question at first.** The graph of the volume comes in `box_answer`, after the stop; drawn in `box`, as in the brief, it would show 2 and 128. The values 100, 108 and
   64 at s = 1, 3, 4 are left out: three candidates are enough, and that is the point.
5. **The values are first assumed to be bounded, and this is proved after the main proof,** not before it. The picture with M comes first, and the second pass
   is one sentence, "by the same three steps". The assumption stays on the screen as a tag until then.
6. **The jump is given in two lines,** x for 0 ≤ x < 1 and 0 at 1, not as x - [x]: the same function on [0; 1], without the integer part.
7. **The closing question asks one thing more,** whether our theorem fills the gap, and shows the argument with its gap. On the last frame the takeaway card
   stands without its line 3; otherwise the screen would answer the first half.
8. **Stop 2 asks for a reason.** After the joke "it does not exist" is easy to guess; the reason is what the climb uses.

**Left out for length:** the smallest value in the voice, the oscillation of a function (Musoyan, page 82), the first proof of theorem 2.4 with 1/(M - f), a function that breaks a condition and still
has a largest value on a closed set.
