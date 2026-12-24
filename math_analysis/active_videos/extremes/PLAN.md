# The largest natural number is one: why a maximum must first exist (script, version 2)

The script of the video `ma_extremes`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_extremes.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24 from
`BRIEF.md`; version 2 (same day) applies the Codex review with the decisions of the coordinating session, see
`reviews/2026-12-24_codex_script.md`. Built the same day as `animations/scenes/ma_extremes_narrated.py` (drawing layer `ma_extremes_stage.py`); the on-screen column
below is what the scene shows. The silent draft is a little shorter than the length below, because its clips run at 750 characters a minute. Not seen by the owner yet.

`python -I math_analysis/active_videos/extremes/check_numbers.py` (about 1 s) computes every number of the last column and every
number word of the Armenian text, looks up all anchors, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Ամենամեծ բնական թիվը մեկն է» (The largest natural number is one). No subtitle: the names of the theorems come in
`theorem`, because a subtitle about existence would answer the first stop.

**After the video the student can:**

1. say why "let M be the largest value" is a claim that needs a proof;
2. state Weierstrass's theorem for a segment with its three conditions (continuous, ends included, bounded) and lose the largest value by
   dropping each of them;
3. say which step of the proof uses which condition;
4. find a largest value: first existence, then compare the candidates;
5. handle an open interval, about which the theorem says nothing: add the ends and see where the largest value lies.

**Source:** V. Musoyan, *Mathematical Analysis*, part 1, 3.2.3, theorems 2.3 and 2.4 (PDF pages 80-82); the proof is the book's second proof
of 2.4. The candidates (derivative zero, no derivative, ends) come from chapter 4 and from school. The joke is Perron's paradox. The box and
the fence are ours.

## The thread

One picture runs through the video: **a point climbs towards a height, and the question is whether there is a place for it to arrive.** On the
open interval the place is missing (RED ring), on the segment it is there (glowing dot). The proof says why it is always there on a segment, the box
uses it, and the fence shows that it can be there without the theorem.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the function and its graph; the end points of a graph that belong to it |
| ORANGE | the height the values climb to: the exact upper bound, the line M, the levels |
| RED | what is missing or fails: the hollow ring where a largest value would have to be, the slip, a broken condition, a cross |
| INK | words, formulas, the climbing point and the points of the sequence (small, no glow), the reached largest value (larger dot **with a glow**) |
| MUTED | axes, ticks, guides, points that were not chosen, former positions |

**The glow means one thing only: a largest value that is reached.**

## Fixed places on the screen

- **The three conditions** are three chips in one row at the top edge, from `theorem` to `box_ask` and again in the task and on the takeaway card, always in
  the same order: 'f is continuous', 'the ends are included', 'bounded'. A chip is unlit (hollow mark), lit (check) or broken (RED cross).
- **The picture** stands on the left (about 60 % of the width), one at a time. **The right column** holds one block: a card, the question of a stop, or the
  three steps of the proof, which keep their places from `gather` to `step_answer`.
- **The pause sign** stands at the same place of the right column in every stop, the ring at its right, as in `task_ask` of `scenes/skew_lines_narrated.py`.

## The curves (exact)

| where | function | why this one |
|-------|----------|--------------|
| `open_ask` to `theorem` | f(x) = x on (0; 1), then on [0; 1] | enlarged two times about (1, 1) it is exactly the same picture, so the point can climb for ever |
| `break_ask` to `step_answer` | f(x) = x for 0 ≤ x < 1, f(1) chosen by the student; then f(1) = 0 | every value below 1 destroys the maximum, every other one is or becomes the maximum |
| the proof | f(x) = 1 - cos πx on [0,3; 3,8], shown with letters only, marked 'example' | two equal tops, 2 at c = 1 and at x = 3, so points with values near M really jump to and fro and one has to choose; lowest value 0 at x = 2, inside |
| its points | 1 - 0,42 · 0,62^((n-1)/2) for odd n, 3 + 0,3 · 0,62^((n-2)/2) for even n | f(x_n) > M - 1/n for every n; the odd ones climb the left hill from the left, and none of them is c |
| `step_answer` | arctan x on the whole line, x_n = n | arctan n > π/2 - 1/n, and the points run away |
| the box | V(s) = s(12 - 2s)², for boxes 0 < s < 6, then on [0; 6] | 0, 128, 0 at the candidates 0, 2, 6 |
| the fence | S(x) = x(10 - x) on (0; 10), then on [0; 10] | 0 at the added ends, 25 at 5 |

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in the
Armenian text. Words on screen are in single quotes (the Armenian ones stand at the top of the scene file, dictionary `W`).

<!-- beats:ma_extremes -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Let us prove that the largest natural number is one. Line one: denote the largest natural number by N. Line two: if it is not one, then its square is a larger natural number. Line three: this is impossible, because N is the largest. Line four: so N is one. | 1. At "the largest natural number is one" [ամենամեծ բնական թիվը մեկն է] the title; at the bottom a number line with ticks 1, 2, 3 and an arrow at its end.<br>2. At "Line one" [Առաջին տող] line 1, 'N: the largest natural number'; a mark N far to the right.<br>3. At "Line two" [Երկրորդ] line 2; on the number line an arc from N to a mark N² further right.<br>4. At "Line three" [Երրորդ] line 3, 'impossible: N is the largest'; a stroke through the arc.<br>5. At "Line four" [Չորրորդ] line 4; the mark N slides to 1. | `N ≠ 1 ⇒ N^2 > N`; `N = 1` |
| `slip_ask` | But two is larger than one. So there is a slip in one of the four lines. In which one? Pause the video and find the slip. | 1. At "two is larger than one" [երկուսը մեկից մեծ է] the inequality beside line 4.<br>2. At "in one of the four lines" [չորս տողից մեկում] all four lines pulse together, so that none stands out.<br>3. At "In which one" [Ո՞ր տողում] 'Find the slip', an empty box in front of every line.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 6 s of thinking time. | `2 > 1` |
| `slip_answer` | In the first line. The other steps are right: if the largest natural number existed, it would be one. But it does not exist. The argument found the only candidate, but did not prove that the largest exists. The words "denote the largest" are already a claim. | 1. At "In the first line" [Առաջին տողում] line 1 turns RED, a cross in its box.<br>2. At "The other steps are right" [Մնացած քայլերը ճիշտ են] checks in the boxes of lines 2 to 4; beside them 'if the largest exists, it is 1'.<br>3. At "it does not exist" [այն գոյություն չունի] on the number line arcs from N to N + 1 and on to the next one.<br>4. At "the only candidate" [միակ թեկնածուին] the last line is framed, 'candidate'.<br>5. At "did not prove" [չապացուցեց] under it 'does it exist?', RED.<br>6. At "are already a claim" [արդեն պնդում է] line 1 is written anew: 'claim: the largest natural number exists'; small: 'Perron's paradox'. | `N ≠ 1 ⇒ N^2 > N`; `N + 1 > N` |
| `box` | And do we not make the same mistake ourselves? From the corners of a square sheet we cut four equal squares and fold a box. If they are small, the box is low; if they are large, it is narrow. Which box has the largest volume? Usually we set the derivative equal to zero and find the candidate. But how do we know that the largest volume exists? | 1. At "the same mistake" [նույն սխալը] the square sheet, 12 cm on both sides.<br>2. At "we cut four equal squares" [կտրում ենք չորս հավասար քառակուսի] the squares with side s leave the corners.<br>3. At "fold a box" [ծալում տուփ] the sides fold up; edges s and 12 - 2s, the formula with its domain for real boxes.<br>4. At "the box is low" [տուփը ցածր է] s shrinks, 'low'; then s grows, 'narrow'. **No readout of s or V, no graph.**<br>5. At "Which box" [Ո՞ր տուփի] the question 'the largest volume?'.<br>6. At "set the derivative equal to zero" [ածանցյալը հավասարեցնում ենք զրոյի] the equation, unsolved, 'candidate'.<br>7. At "how do we know" [որտեղի՞ց գիտենք] the same RED words as in the joke: 'does it exist?'. | `V(s) = s(12 - 2s)^2`; `0 < s < 6`; `V'(s) = 0`; `12` |
| `open_ask` | Let us begin with the simplest function: its value is x itself. x is in the open interval from zero to one, without the ends. What is the largest value? First option: one. Second: zero point nine, nine, nine and so on. Third: it does not exist. Pause the video and give a reason for your choice. | 1. At "the simplest function" [ամենապարզ ֆունկցիայից] axes with ticks 0 and 1, the formula, the graph.<br>2. At "in the open interval" [բաց միջակայքում է] the inequality; both ends of the graph are hollow BLUE rings.<br>3. At "What is the largest value" [Ո՞րն է մեծագույն արժեքը] the question.<br>4. At "First option" [Առաջին տարբերակ] option a.<br>5. At "Second" [Երկրորդ] option b.<br>6. At "Third" [Երրորդ] option c, 'does not exist'; under the options 'why?'.<br>7. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `f(x) = x`; `0 < x < 1`; `1`; `0,999…` |
| `climb` | It does not exist. Take any x of the interval. The midpoint between it and one is larger and is again in the interval. Let us start from nine tenths. Let us climb to the midpoint and enlarge the picture two times: everything is the same, one is still ahead. Closer. Even closer. But the point never arrives. One is the exact upper bound of the values, but it is not a value itself. | **High point, first half: there is no place to arrive.**<br>1. At "It does not exist" [Գոյություն չունի] the check on option c, the card goes; the ring at (1, 1) turns RED.<br>2. At "any x of the interval" [միջակայքի ցանկացած իքս] a point somewhere on the graph, 'x' under it.<br>3. At "The midpoint" [միջնակետն] two equal arrows from it to the midpoint and on to the ring; the inequality.<br>4. At "Let us start from nine tenths" [Սկսենք զրո ամբողջ ինը տասնորդականից] the point goes to 0,9 and the picture comes closer; its value on the height axis.<br>5. At "Let us climb to the midpoint" [Բարձրանանք միջնակետ] the point hops to the midpoint, its value changes.<br>6. At "enlarge the picture" [նկարը խոշորացնենք] the picture grows two times about (1, 1), the ring stays, and the point stands again where it stood before the hop.<br>7. At "Closer" [Ավելի մոտ] hop and zoom.<br>8. At "Even closer" [Էլ ավելի մոտ] hop and zoom. The readouts are exact.<br>9. At "never arrives" [երբեք չի հասնում] it stands still, the ring pulses.<br>10. At "the exact upper bound" [ճշգրիտ վերին եզրն է] the ORANGE line at height 1 with its formula.<br>11. At "not a value itself" [ինքն արժեք չէ] the inequality under it; for option b two lines: 'finitely many nines' with the inequality and 'infinitely many nines' with the equality. **Hold 1 s** | `x < (x + 1)/2 < 1`; `0,9`; `0,95`; `0,975`; `0,9875`; `sup_{(0; 1)} f = 1`; `f(x) = x < 1`; `0,9…9 < 1`; `0,(9) = 1` |
| `theorem` | Now let us include the ends, and the point has a place to arrive: at the right end the value is one. Weierstrass's theorem says: a function continuous on a segment takes its largest and its smallest value. There are three conditions here: the function is continuous, the interval includes its ends, and it is bounded. | **High point, second half: the same picture, now it lands.**<br>1. At "include the ends" [ներառենք ծայրերը] back to the full size in one move; the two ends of the graph get filled.<br>2. At "a place to arrive" [կետն ունի որտեղ հասնել] the point runs up the graph into the ring; the ring closes and becomes the glowing dot.<br>3. At "the value is one" [արժեքը մեկ է] its value on the height axis.<br>4. At "Weierstrass's theorem" [Վայերշտրասի թեորեմն] the theorem card: 'f is continuous on the segment [a; b]'.<br>5. At "its largest" [իր մեծագույն] 'there exist c and d in [a; b]', the inequality, and under it 'for every x in [a; b]'; in the picture c = 1, d = 0.<br>6. At "three conditions" [երեք պայման] the three chips appear in their row at the top edge, one at each condition, lit, because all three hold in the picture; a brace joins the second and the third, 'segment'. | `f(1) = 1`; `m = f(d) <= f(x) <= f(c) = M`; `x ∈ [a; b]` |
| `break_ask` | Here is the same graph, but at the right end the value has not been chosen yet. Choose it so that the function takes no largest value. Which condition did you give up? Pause the video and put the last point. | 1. At "Here is the same graph" [Ահա նույն գրաֆիկը] the graph without its last point, a hollow ring at (1, 1); axes up to 2.<br>2. At "at the right end" [աջ ծայրում] a dashed vertical guide over 1 with a question mark, 'f(1) = ?'.<br>3. At "takes no largest value" [մեծագույն արժեք չընդունի] the wish in the right column.<br>4. At "Which condition" [Ո՞ր պայմանից] the three chips pulse together. **No point on the guide.**<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `f(x) = x` for 0 ≤ x < 1; `f(1) = ?` |
| `break_answer` | Any value smaller than one will do. One would fill the gap, and two would itself be the largest. Let us take zero. The values climb towards one, but one is again not a value. We gave up continuity. | 1. At "smaller than one" [մեկից փոքր ցանկացած արժեք] the part of the guide below 1 lights up; at the right 'no max f' with a check.<br>2. At "One would fill the gap" [Մեկը կլրացներ բացը] a dot at (1, 1), it glows; its maximum with a cross.<br>3. At "two would itself be" [երկուսն ինքը կլիներ] the dot jumps to (1, 2), it glows there; its maximum with a cross.<br>4. At "Let us take zero" [Վերցնենք զրո] the dot goes to (1, 0) and loses its glow; the ring at (1, 1) turns RED; the second line of the function.<br>5. At "The values climb towards one" [Արժեքները բարձրանում են] the ORANGE line at 1; the set of the values.<br>6. At "We gave up continuity" [Հրաժարվեցինք անընդհատությունից] the first chip breaks, the other two are lit. | `f(1) < 1`; `f(1) = 1`; `max f = 1`; `f(1) = 2`; `max f = 2`; `f(1) = 0`; `f([0; 1]) = [0; 1)` |
| `upper` | Why are the three conditions enough? For now let us assume that the values are bounded above, and denote their exact upper bound by M. No value is larger than it, and for every n there exists a point whose value differs from it by less than one over n. Let us choose such points. | 1. At "Why are the three" [Ինչո՞ւ են երեք պայմանները] a graph with two hills over [a; b], 'example'; the chips are unlit again.<br>2. At "For now" [Առայժմ ենթադրենք] a tag, 'for now: the values are bounded above'; it stays until `bounded`.<br>3. At "their exact upper bound" [ճշգրիտ վերին եզրը] the ORANGE line M with its formula, 'is M a value?'.<br>4. At "No value is larger" [Ոչ մի արժեք դրանից մեծ չէ] the first inequality.<br>5. At "for every n" [յուրաքանչյուր էն-ի համար] the second inequality; a level M - 1/n under M.<br>6. At "Let us choose such points" [Ընտրենք այդպիսի կետեր] x₁, x₂, x₃, x₄ appear one by one on the graph and on the axis, the level rises with each. | `M = sup_{[a; b]} f`; `f(x) <= M`; `f(x_n) > M - 1/n` |
| `gather` | The values climb, but the points jump from hill to hill. Step one: all points are in a bounded segment, so by the Bolzano-Weierstrass lemma we choose a subsequence that goes to some point c. Step two: the segment includes its ends, so c is in the segment. | 1. At "the points jump" [կետերը ցատկոտում են] x₅ to x₈ pop up, left, right, left, right.<br>2. At "in a bounded segment" [սահմանափակ հատվածում են] the third chip lights up; step 1 with this premise.<br>3. At "we choose a subsequence" [ընտրում ենք ենթահաջորդականություն] the points of the right hill turn MUTED.<br>4. At "goes to some point c" [ձգտում է մի ցե կետի] c on the axis; the chosen points stay where they are and light up one after the other; the result of step 1 with the name of the lemma.<br>5. At "the segment includes its ends" [հատվածը ներառում է իր ծայրերը] the second chip lights up; step 2 with its premise.<br>6. At "c is in the segment" [ցե-ն հատվածում է] the segment on the axis lights up from a to b; the result of step 2. | `a <= x_n <= b`; `x_{n_k} → c`; `a <= x_{n_k} <= b ⇒ a <= c <= b` |
| `land` | Step three: the function is continuous at c, so the chosen values go to the value at c. But by our choice the same values also go to M. The limit is unique, so these two numbers are equal. This time the place is not empty: the largest value is taken at c. | 1. At "is continuous at c" [ցե կետում անընդհատ է] the first chip lights up; step 3 with its premise.<br>2. At "the chosen values go" [ընտրված արժեքները ձգտում են] the first limit; the chosen points on the graph light up one after the other.<br>3. At "by our choice" [մեր ընտրությամբ] the squeeze, with the same n_k.<br>4. At "also go to M" [ձգտում են նաև մեծ էմ-ի] the second limit under it, the same left side.<br>5. At "The limit is unique" [Սահմանը միակն է] the equality, framed.<br>6. At "the place is not empty" [տեղը դատարկ չէ] a separate dot lights up at (c, M) and glows; none of the points moves into it.<br>7. At "is taken at c" [ընդունվում է ցե կետում] c on the axis pulses. **Hold 2 s** | `f(x_{n_k}) → f(c)`; `0 <= M - f(x_{n_k}) < 1/n_k → 0`; `f(x_{n_k}) → M`; `f(c) = M` |
| `step_ask` | Let us try the same on our example, where the value at the last point is zero. Find c, and say which step is not true here. The first: the points go to c. The second: c is in the segment. The third: the values go to the value at c. Pause the video and choose. | 1. At "on our example" [մեր օրինակի վրա] the graph of `break_answer`; under it the rule of the points, which is the same as the rule of their values; the first four points on the graph.<br>2. At "Find c" [Գտեք ցե-ն] 'c = ?'; the premises and the chips go out, the three results stay, each with an empty box.<br>3. At "The first" [Առաջինը] step 1 pulses.<br>4. At "The second" [Երկրորդը] step 2.<br>5. At "The third" [Երրորդը] step 3.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `x_n = f(x_n) = n/(n + 1)`; `f(1) = 0`; `x_{n_k} → c`; `c ∈ [0; 1]`; `f(x_{n_k}) → f(c)` |
| `step_answer` | The third. c is one, and it is in the segment. But the values go to one, while the value at c is zero. Without continuity the third step breaks. If you chose the second, you remembered the open interval: there c is exactly the missing end. And for the arctangent the first one breaks: on the whole axis the points go to infinity. | 1. At "The third" [Երրորդը] a cross in the box of step 3.<br>2. At "c is one" [Ցե-ն մեկն է] c at the right end of the axis; checks at steps 1 and 2.<br>3. At "the values go to one" [արժեքները ձգտում են մեկի] the points light up one after the other towards the ring.<br>4. At "the value at c is zero" [ցե կետում արժեքը զրո է] the dot at (1, 0) and the ring pulse in turn.<br>5. At "Without continuity" [Առանց անընդհատության] the first chip breaks, the others are lit.<br>6. At "the open interval" [բաց միջակայքը] in the same plot the dot at (1, 0) goes and the end 1 of the axis becomes a RED ring; now the second chip and step 2, written for this domain, are broken, the others not; small: the same for 1/x on (0; 1] at 0.<br>7. At "for the arctangent" [արկտանգենսի դեպքում] in the same place arctan with the line π/2; the third chip and step 1 are broken.<br>8. At "the points go to infinity" [կետերը գնում են անվերջություն] the points 1, 2, 3, ... light up to the right, out of the picture. | `c = 1`; `n/(n + 1) → 1 ≠ 0 = f(1)`; `c ∈ (0; 1)`; `1 ∉ (0; 1)`; `0 ∉ (0; 1]`; `c ∈ R`; `arctan x < π/2`; `arctan n → π/2`; `x_n = n → +∞` |
| `bounded` | Our assumption is left. If the values were not bounded above, we would choose points whose values are larger than one, two, three and so on. By the same steps the chosen values would have to go to the value at c, a finite number, but they grow without bound. A contradiction. And for the smallest value we apply the same to minus f. | 1. At "Our assumption is left" [Մնաց մեր ենթադրությունը] the tag of `upper`; the segment [a; b] as an axis.<br>2. At "If the values were not bounded" [Եթե արժեքները վերևից] the tag turns into the question 'and if they are not bounded above?'.<br>3. At "we would choose points" [կընտրեինք կետեր] ORANGE levels 1, 2, 3, 4; the inequality.<br>4. At "larger than one, two, three" [մեծ են մեկից, երկուսից, երեքից] above each level a point; the points are single dots, no graph.<br>5. At "By the same steps" [Նույն քայլերով] the three chips pulse; c on the axis, a dot at (c, f(c)); the first limit.<br>6. At "they grow without bound" [դրանք անսահմանափակ աճում են] the next points, closer and closer to c, climb out of the picture; the second line.<br>7. At "A contradiction" [Հակասություն] a RED stroke between the two lines; the tag gets its check: 'proved: bounded above'.<br>8. At "for the smallest value" [փոքրագույն արժեքի համար] two lines for -f: bounded below, and the smallest value. | `f(x_n) > n`; `f(x_{n_k}) → f(c)`; `f(x_{n_k}) > n_k → +∞`; `(-f)(d) = max(-f) ⇒ f(d) = min f` |
| `box_ask` | Back to the box. The side of the cut square is between zero and six. Let us add the ends: there the volume is zero. On this segment the volume is continuous, so the largest one exists. It is either at the ends or inside, where the derivative is zero. Find the inner candidate and its volume. Pause the video and compute. | 1. At "Back to the box" [Վերադառնանք տուփին] the box and the formula.<br>2. At "between zero and six" [զրոյի և վեցի միջև է] the axis for s with two hollow ends, the inequality.<br>3. At "Let us add the ends" [Ավելացնենք ծայրերը] the two ends get filled, the values there.<br>4. At "the volume is continuous" [ծավալն անընդհատ է] the three chips are lit, 'does it exist?' of `box` gets its check.<br>5. At "either at the ends or inside" [կա՛մ ծայրերում է] a row of three candidates: 0, an empty box, 6.<br>6. At "the derivative is zero" [ածանցյալը զրո է] the derivative in factors; small: 'V has a derivative everywhere'.<br>7. At "Find the inner candidate" [Գտեք ներքին թեկնածուին] the empty box and its volume pulse. **No graph.**<br>8. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `V(s) = s(12 - 2s)^2`; `0 < s < 6`; `0 <= s <= 6`; `V(0) = V(6) = 0`; `V'(s) = 12(6 - s)(2 - s)` |
| `box_answer` | Two, and the volume is two times eight times eight: one hundred and twenty-eight. At the ends the volume is zero, so one hundred and twenty-eight is the largest. This is no longer a candidate but the answer, because we knew that the largest exists. | 1. At "Two" [Երկուսը] the empty box is filled; the box folds to s = 2.<br>2. At "two times eight times eight" [երկու անգամ ութ անգամ ութ] its edges 2, 8, 8, the product.<br>3. At "At the ends" [Ծայրերում ծավալը զրո է] a height axis over the axis of s: dots at 0, 128, 0.<br>4. At "is the largest" [ամենամեծը հարյուր քսանութն է] the ORANGE line and the glow at (2, 128); 'a real box: 0 < 2 < 6'.<br>5. At "no longer a candidate" [ոչ թե թեկնածու է] the graph is drawn through the three dots from 0 to 6, the box beside it runs through its shapes and comes back to s = 2; 'answer: V = 128 cm³', framed. | `s = 2`; `V(2) = 2 · 8 · 8 = 128`; `V = 128`; `0 < 2 < 6` |
| `task_ask` | The last problem. With twenty metres of fence we surround a rectangular plot. The sum of two adjacent sides is ten. My friend says: a side is in the open interval from zero to ten, so the largest area does not exist. Is the friend right? If not, what is that area? Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the head of the card.<br>2. At "twenty metres of fence" [Քսան մետր ցանկապատով] a long rectangle, 2 by 8, its sides x and 10 - x; it does not change its shape.<br>3. At "The sum of two adjacent sides" [Կից կողմերի գումարը] the area, its derivative; the first and the third chip are lit.<br>4. At "in the open interval" [բաց միջակայքում է] the axis for x with two hollow ends, the domain; the second chip breaks.<br>5. At "does not exist" [գոյություն չունի] the words of the friend as a quotation.<br>6. At "Is the friend right" [Իրավացի՞ է նա] 'right?' and 'if not, S = ?'; the hint 'try to add the ends'.<br>7. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `S(x) = x(10 - x)`; `S'(x) = 10 - 2x`; `0 < x < 10`; `20` |
| `task_answer` | Not right, and the largest area is twenty-five. About an open interval the theorem says nothing. Let us add the ends: there the area is zero. On this segment the largest value exists and is positive, so it is not at the ends. Inside the only candidate is five, and it stays when we take the ends away again. And in our first example the largest value was exactly at the added end. | 1. At "Not right" [Իրավացի չէ] a RED cross at the quotation, the number.<br>2. At "the theorem says nothing" [թեորեմը ոչինչ չի ասում] 'a condition is missing: no guarantee, but no ban either'.<br>3. At "add the ends" [Ավելացնենք ծայրերը] the ends get filled, a height axis; the second chip is lit; the quotation stays, dimmed, with its cross.<br>4. At "exists and is positive" [գոյություն ունի և դրական է] the value at 1 as a small dot.<br>5. At "the only candidate is five" [միակ թեկնածուն հինգն է] the equation; the graph is drawn, the glowing dot at (5, 25); the fence becomes a square.<br>6. At "it stays when" [այն մնում է] both ends become hollow again, the glow stays; 5 is in the old interval.<br>7. At "in our first example" [մեր առաջին օրինակում] in the place of the fence a small x on [0; 1] with the glow at its end; the end is taken away: RED ring. **Hold 1 s** | `25`; `S(0) = S(10) = 0`; `S(1) = 9 > 0`; `10 - 2x = 0 ⇒ x = 5`; `S(5) = 25`; `5 ∈ (0; 10)` |
| `takeaway` | Let us sum up. A function continuous on a segment takes its largest and its smallest value. If one of the conditions is broken, this is not guaranteed. First we prove that the largest value exists, then we compare the candidates. Otherwise the largest natural number is one. | The takeaway card (below).<br>1. At "A function continuous on a segment" [Հատվածում անընդհատ ֆունկցիան] line 1 with the inequality; its small picture: a graph over a segment with the glowing dot.<br>2. At "one of the conditions is broken" [պայմաններից մեկը խախտված է] line 2; its two small pictures, both on an open interval: the fence with the glow and x with the RED ring.<br>3. At "First we prove" [Նախ ապացուցում ենք] line 3, framed; its second half at "then we compare" [հետո համեմատում].<br>4. At "Otherwise" [Այլապես] line 4, the joke. | `m = f(d) <= f(x) <= f(c) = M`; `x ∈ [a; b]`; `N = 1` |
| `closing` | A question to think about at home, write the answer in the comments. Of the simple closed curves with the length one metre, which one encloses the largest area? An argument claims: the circle, because any other curve can be changed so that the length stays the same and the area grows. What is still missing in this argument? | 1. At "A question to think about" [Մի հարց տանը] the closing card; the takeaway card moves to the left, small but readable, and stays to the last frame with its lines 1 and 2 only.<br>2. At "simple closed curves" [պարզ փակ կորերից] three curves of the same length: a square, a long oval, a shape with a dent; 'in the plane, without self-intersections, length 1 m'.<br>3. At "An argument claims" [Մի դատողություն պնդում է] the argument as a quotation, with its conclusion inside.<br>4. At "can be changed so that" [կարելի է փոխել այնպես] the dent flips outwards about its chord: the length is the same, the filled area grows.<br>5. At "What is still missing" [Ի՞նչ է դեռ պակասում] the question in full. **Hold 2 s**, unanswered. | `1` |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710 characters a
minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the last
syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_extremes -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1, find the slip | `slip_ask` | 29 | 6 | picks the line with the slip | **4**, "the conclusion is absurd, so the slip is there": it does follow from the lines before it. **3**, "how can N² be larger if N is the largest?": exactly this makes the case N ≠ 1 impossible, a correct step. **2**, "it fails for 1": the line excludes 1 | `slip_answer`; the same question 'does it exist?' in `box`; line 3 of the takeaway |
| 2, predict | `open_ask` | 72 | 7 | chooses one of three options and gives a reason | **1:** the height is visible in the picture, and the upper bound is taken for a value; no x of the interval has the value 1. **0,999…:** "the last number before 1"; with finitely many nines a further nine is larger, with infinitely many it is 1. The joke before makes **c** a natural guess, so the card asks 'why?', and the reason is what the next beat needs | `climb`: whatever x the student has in mind, (x + 1)/2 is larger |
| 3, build it | `break_ask` | 69 | 8 | puts the last point of the graph so that no largest value exists, and names the condition | **1:** "then nothing is missing" is just what must not happen, the largest value is 1. **2, "far away from the graph":** then 2 itself is the largest value. **no point at all:** then the function is not defined at the end. Every value below 1 is right | `break_answer` goes on with 0, and `step_ask` tries the proof on it |
| 4, find the broken step | `step_ask` | 112 | 7 | finds c as the limit of n/(n + 1) and tests three statements with it | **2:** "the end is missing", carried over from the open interval; here c = 1 belongs to the segment. **1:** "the points do not arrive"; they go to 1, and more is not claimed. **none:** puts 1 into f(x) = x and gets f(c) = 1 | `step_answer`: the other two steps break when their condition goes |
| 5, compute | `box_ask` | 81 | 8 | reads the zero of the derivative inside (0; 6) and computes V(2) | **200** = 2 · 10 · 10: only one square subtracted from the side. **6** as the inner candidate: it is a zero of the formula, but an end. **288** = 2 · 12 · 12: forgets the cut | `box_answer`: 128 against 0 and 0; the question of `box` is closed |
| 6, final task | `task_ask` | 41 | 8 | judges the friend's argument, then finds the area; the derivative and a hint are given | **"right":** turns the theorem round, "no segment, so no largest value"; the conditions are sufficient, not necessary. **"no, because the theorem gives it":** the theorem says nothing about an open interval. **100** = 10 · 10: the half of the fence taken for the side | `task_answer`; line 2 of the takeaway |

## Takeaway card

1. f is continuous on the segment [a; b] ⇒ it takes its largest and its smallest value, at least at one point each:
   m = f(d) ≤ f(x) ≤ f(c) = M for every x in [a; b];
2. one condition is broken ⇒ nothing is guaranteed: the largest value may exist (the fence) or not (x on (0; 1));
3. **first:** does the largest value exist? **then:** compare the candidates, that is the ends and the inner points where f' = 0 or does not
   exist (framed);
4. the joke: otherwise the largest natural number is 1.

**On the last frame** the card stays, small, with lines 1 and 2 only. Line 3 beside the open question would answer it.

## Final task (`task_ask`, `task_answer`)

A fence of 20 m, sides x and 10 - x, S(x) = x(10 - x), 0 < x < 10. It is not the box with new numbers: there the ends were added for the student, here a friend
draws a wrong conclusion from the open interval, and the student has to know what the theorem says about it (nothing) and what to do (add the
ends). On [0; 10] S is continuous, so a largest value exists; S(1) = 9 > 0 = S(0) = S(10), so it is inside; inside S'(x) = 10 - 2x is zero only at
5; S(5) = 25. As this point lies in the old interval, 25 is also the largest value on (0; 10).

## Closing question (not answered in the video)

Our answer, never shown or said there: it is missing that among all these curves one with the largest area exists; the argument has the form
of the joke ("every other one can be improved"). For the site page: our theorem does not give this, it is about a function of a number from a
segment, and here a curve is chosen. In the build: no word 'exists' in this beat, line 3 of the card is gone, no areas as numbers.

## Rigour, for the build

- **What "arrives" means.** Hopping to midpoints the point never arrives, also on the segment; what changes with the end is that the place exists: c = 1
  belongs to the domain and f(1) = 1. That is why the voice says "has a place to arrive", and why in `theorem` the point runs along the graph and does
  not hop. In `land` the chosen points stay where they are, none of them is c; the dot at (c, M) is a separate one and lights up when f(c) = M is known.
- **The chips are not a test for any set.** The theorem is about a segment [a; b]. The second and third chip say what makes an *interval* a segment; on a set
  with holes they would not be enough, for example [0; 1/2) together with the point 1. The voice therefore says "the interval includes its ends, and it
  is bounded", and the brace joins both to 'segment'.
- **`climb`:** the inequality holds for every x < 1; 0,9 is only the start of the picture. All readouts are exact.
- **`upper`:** a nonempty set of numbers that is bounded above has an exact upper bound; the course has this before 3.2.3. For the same reason as in the
  joke the tag 'for now' stays visible until `bounded`.
- **`land`:** M - 1/n_k < f(x_{n_k}) ≤ M gives the squeeze; both limits are about the same values f(x_{n_k}).
- **`bounded`:** the proof of theorem 2.3. No graph may be drawn for it, since such a function on a segment does not exist: single dots only. The conclusion is
  drawn from the chosen values, not from all values.
- **`box_ask`:** if the largest value is at an inner point and the derivative exists there, it is zero. V is a polynomial, so the case "no derivative"
  does not occur. At s = 0 and s = 6 there is no real box; the formula gives 0 there.
- **`closing`:** the flip of the dent is Steiner's reflection: exactly the same length, larger area. It illustrates the claim, it does not prove it for all curves.

## Notes for the build

- `climb`: before the first hop the picture comes closer until 0,9 stands well away from the ring. First pair: hop 0,8 s, zoom 1,7 s; second 0,5 s and
  0,75 s; third 0,6 s and 0,9 s, all at their own words; at "one is still ahead" the ring pulses. In the hop the point moves, in the zoom everything except the ring moves; with both at once the point would seem to stand still.
- `box`: a fixed parallel projection; no readout, so that nobody reads off a value.
- `box_ask` and `task_ask` have the same layout: the thing at the top left, its axis with two ends under it; in the answers the height axis grows out of it.

## Wordings for the owner

Used in the script first, then the alternative. None of them is decided.

| # | used | alternative | why it is a question |
|---|------|-------------|----------------------|
| 1 | մեծագույն արժեք for a function, ամենամեծ for a number, a volume, an area | ամենամեծ everywhere | the book's term against one word from the joke to the end |
| 2 | կետն ունի որտեղ հասնել | կետը հասնում է | the image of the whole video; the second is shorter but not exact, by hops the point does not arrive |
| 3 | նշանակենք մեծ էն | դիցուք մեծ էն-ն ամենամեծ բնական թիվն է | «նշանակենք» hides the claim better, and the answer quotes it |
| 4 | գտավ միակ թեկնածուին, գտեք ներքին թեկնածուին | թեկնածուն | the candidates are numbers, not people |
| 5 | կետերը ցատկոտում են բլրից բլուր | մի բլրից մյուսը | the points of the sequence on a graph with two tops |
| 6 | ինքն արժեք չէ | ֆունկցիան այդ արժեքը չի ընդունում | short, against the exact phrase of the theorem |
| 7 | զրո ամբողջ, ինը, ինը, ինը և այդպես շարունակ | զրո ամբողջ՝ անվերջ շատ իննով | 0,999… read digit by digit, as in A109 |
| 8 | պարզ փակ կոր ... պարփակում է ամենամեծ մակերեսը | առանց ինքնահատման փակ կոր ... սահմանափակում է | «պարզ կոր» is the term, but «պարզ» also means "easy"; the glossary has «պարփակված ծավալ» |

## Length

21 beats, 5631 characters, 8:53 with 50 s of pauses and holds and 7.3 s after the beats. That is 44 s in the six stops, 6 s of holds (`climb` 1, `land` 2,
`task_answer` 1, `closing` 2) and 0,35 s after every beat, all on top of the voice at 710 characters a minute.

If the voiced cut runs over nine minutes, the next things to go: the last sentence of `task_answer` (the takeaway card shows both pictures), then "Without continuity the
third step breaks" in `step_answer`, then the first sentence of `gather`.

**Cut in version 2:** the aside about an empty last point, the product 200 and the derivative at 6, 1/x in the voice (one line on the screen is left), "this is no accident" before
the theorem, five of the eight hops, the question about our theorem at the end.

## Changes against the brief

1. **Six stops instead of three and a final task.** New: the broken step of the proof (stop 4), in the middle of the hardest stretch, and the box as a
   calculation (stop 5). Without them there would be more than four minutes between "break it" and the final task.
2. **The gallery is not a list after stop 3.** Each example comes where the proof breaks on it: the jump at step 3, the open interval at step 2, arctan at step 1.
   So the examples answer "where is each condition used?", and nothing is shown twice.
3. **The final task has an open domain, 0 < x < 10.** With the segment [0; 10] it would be the box with new numbers. Now it carries the brief's trap "sufficient, not
   necessary", which had no place in the story. The side is called x, not s, because the area is S.
4. **The box is only a question at first.** The graph of the volume comes in `box_answer`, after the stop; drawn in `box`, as in the brief, it would show 2 and 128. The values
   100, 108 and 64 at s = 1, 3, 4 are left out: three candidates are enough, and that is the point.
5. **The values are first assumed to be bounded, and this is proved after the main proof,** not before it. The picture with M comes first, and the second pass
   is short, "by the same steps". The assumption stays on the screen as a tag until then.
6. **The jump is made by the student:** the last point of the graph of x is put where the maximum disappears, instead of x - [x].
7. **The closing question shows the argument and asks what is missing,** instead of "what would have to be proved?".

**Left out for length:** the smallest value in the pictures, the oscillation of a function (Musoyan, page 82), the first proof of theorem 2.4 with 1/(M - f).
