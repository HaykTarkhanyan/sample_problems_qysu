# One delta for all points: uniform continuity (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_uniform.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with
each finding. Built in `animations/scenes/ma_uniform_narrated.py`, drawing layer `ma_uniform_stage.py`.

`check_numbers.py` computes every number of the last column and the numbers the voice says as results, compares beats and anchors
in both languages, and checks the stops, their times and the length.

**Working title:** «Մեկ դելտա՝ բոլոր կետերի համար» (One delta for all the points), second line «հավասարաչափ անընդհատություն».
Other candidate: «Հավասարաչափ անընդհատություն՝ խաղի երրորդ փուլը» (Uniform continuity: the third round of the game).

**After the video the student can:**

1. say the difference between continuity at all points and uniform continuity by the place of "there exists a delta";
2. show with bad pairs that a function is not uniformly continuous: one eps, and for every delta a pair;
3. use Cantor's theorem, and say which step of its proof needs the closed segment and which needs a bounded one.

**Source:** Musoyan, part 1, section 3.2.4 (PDF pages 82-85): definition, 1/x on (0, 1), theorem 2.6 (Cantor) with its proof.
The game, the values of delta, the four numbered steps, the root and the final task are ours. The book's limit point x_0 is
called c here, because "x_0" next to "the pairs tend to 0" is misheard.

## The thread

The viewer has the same part as in the two published videos: **the viewer chooses eps (and now also points), we answer.** In
`one_ask` the new order (first delta, then the point) is only said in words; which piece of the formula has to move for that is the
student's own work in stop 3.

## Colours

eps and the band ORANGE. delta, the window and the graph BLUE. Everything that fails RED: the window where a point leaves the
band, bad pairs, the cross on a wrong answer. Points, cards, checks and the point c INK. Axes, what is cut off, side remarks MUTED.

## Fixed places on the screen

- Left: the main plot (its height grows from 4 to 7 to 12 when a value would leave it). Above it the name of the function and its domain.
- Right, top: the readouts eps, delta, x', 'difference at the edge'. Right, below: the list of the largest deltas, a card, or the four steps.
- Bottom line: one formula or caption, often empty.
- **The pause sign with its ring** is always at the same spot on the right (x from 2.45, y = -2.1), with the look of `task_ask` in `skew_lines_narrated.py`, as in
  all five videos; every question card keeps that spot free.

**The window** is centred at x' and reaches delta to each side; its frame has the height of the band. Its dashed sides do not belong
to it (a distance of exactly delta is not allowed). It is RED as soon as a point of the domain **inside** it differs by eps or more: at
a side only a difference larger than eps counts, at an end of the domain inside the window eps itself. While the window slides, its
centre passes through all points, so all pairs closer than delta are tested.

**The lens** is the same frame, enlarged to a fixed size (needed from delta = 1/210 on, where the real window is a hairline).

**The curve of the largest deltas** (`one_answer`): over each point x' the largest delta that suits it (F2, for eps = 1/2). It tends to 0 at 0.

## Formulas on screen (TeX, outside the table because of the bars)

- F1: `|x'' - x'| < \delta \Rightarrow |f(x'') - f(x')| < \varepsilon`
- F2: `\delta = \frac{\varepsilon x'^2}{1 + \varepsilon x'}`; why both sides fit: `\left|\frac1{x''} - \frac1{x'}\right| = \frac{|x'' - x'|}{x' x''} < \frac{\delta}{x'(x' - \delta)} = \varepsilon`
- F3 (upper line): `\forall \varepsilon > 0 \;\; \forall x' \in X \;\; \exists \delta > 0 \;\; \forall x'' \in X :\;` F1
- F4 (lower line): `\forall \varepsilon > 0 \;\; \exists \delta > 0 \;\; \forall x' \in X \;\; \forall x'' \in X :\;` F1
- F5: `\exists \varepsilon_0 > 0 \;\; \forall \delta > 0 \;\; \exists x', x'' \in [a, b] :\; |x'' - x'| < \delta,\; |f(x'') - f(x')| \ge \varepsilon_0`
- F6: `\delta = 1, \tfrac12, \tfrac13, \ldots, \tfrac1n, \ldots:\quad |x''_n - x'_n| < \tfrac1n,\quad |f(x''_n) - f(x'_n)| \ge \varepsilon_0`
- F7: `x'_{n_k} \to c`; `|x''_{n_k} - x'_{n_k}| < \tfrac1{n_k} \to 0 \Rightarrow x''_{n_k} \to c`; `a \le x'_{n_k} \le b \Rightarrow a \le c \le b`
- F8: `f(x''_{n_k}) - f(x'_{n_k}) \to f(c) - f(c) = 0` against `|f(x''_{n_k}) - f(x'_{n_k})| \ge \varepsilon_0 > 0`
- F9 (segment): `\left|\frac1{x''} - \frac1{x'}\right| = \frac{|x'' - x'|}{x' x''} \le 100\,|x'' - x'|,\quad \delta = \frac{\varepsilon}{100}`
- F10 (root): `x'' \ge x':\; (\sqrt{x''} - \sqrt{x'})^2 \le (\sqrt{x''} - \sqrt{x'})(\sqrt{x''} + \sqrt{x'}) = x'' - x'`, so `|\sqrt{x''} - \sqrt{x'}| \le \sqrt{|x'' - x'|} < \sqrt\delta`, `\delta = \varepsilon^2`
- F11: `|x''^2 - x'^2| = |x'' + x'| \cdot |x'' - x'| \le 20\,|x'' - x'|` on [0, 10], `\delta = \frac{\varepsilon}{20}`

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, the texts are in `W` at the top of the scene file).

<!-- beats:ma_uniform -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The third round of our game begins. Now one delta has to suit all the points. The window slides along the graph of one over x, its width does not change. But close to zero the graph leaves the band, and the window turns red. And what if we take a narrower window? | 1. At "The third round" [Սկսվում է մեր խաղի] the axes and the graph of 1/x, the title on the right, under it 'round 1: eps, N' and 'round 2: eps, delta' in MUTED.<br>2. At "Now one delta" [Հիմա մեկ դելտան] 'round 3: eps, one delta'.<br>3. At "The window slides" [Պատուհանը սահում է] the title gives way to the readouts; the window at x' = 0,90 slides evenly to 0,35.<br>4. At "leaves the band" [դուրս է գալիս շերտից] x' passes 0,50: the frame and the piece of the graph outside the band turn RED.<br>5. At "narrower window" [ավելի նեղ պատուհան] delta shrinks in place until the window is BLUE; a question mark at its left. | `1/2 = 0,5`, δ: `1/10 = 0,1`; at 0,90: `1/(0,9 - 0,1) - 1/0,9 ≈ 0,14`; at 0,50: `1/(0,5 - 0,1) - 1/0,5 = 0,5`; at 0,35: `1/(0,35 - 0,1) - 1/0,35 ≈ 1,14`; δ = 0,04: `1/(0,35 - 0,04) - 1/0,35 < 0,5` |
| `game` | Let us recall the rules. You choose epsilon, for example one half, and a point. We answer with a delta. Around that point, at a distance less than delta, the values have to differ from the value at the point by less than epsilon. That is the orange band. | 1. At "recall the rules" [Հիշենք կանոնները] window and band go.<br>2. At "You choose epsilon" [Դուք ընտրում եք էպսիլոնը] the ORANGE chip 'you: eps', at "one half" [մեկ երկրորդ] its value.<br>3. At "and a point" [և մի կետ] the chip 'you: x'' and the point 0,7 on the graph.<br>4. At "We answer" [Մենք պատասխանում ենք] the BLUE chip 'we: delta'.<br>5. At "Around that point" [Այդ կետի շուրջը] the window opens to both sides, first half of F1.<br>6. At "the values" [արժեքները կետի արժեքից] a hollow second point runs inside the window, second half of F1.<br>7. At "the orange band" [Դա նարնջագույն շերտն է] the band with the arrow eps. | `1/2 = 0,5`; δ = 0,15 suits 0,7: `1/(0,7 - 0,15) - 1/0,7 < 0,5` |
| `at_one` | Let us take the interval from zero to one: zero is out, one is in. We start right at one. The value is one, the upper edge of the band is three halves. The graph reaches it at the point two thirds, so the largest delta that suits is one third. | 1. At "from zero to one" [զրոյից մեկ միջակայքը] '(0, 1]' beside the name of the function.<br>2. At "zero is out" [զրոն դուրս է] a hollow dot at 0, at "one is in" [մեկը՝ ներսում] a ring at the filled one.<br>3. At "We start right at one" [Սկսենք հենց մեկից] the window glides to 1, only its left half has points.<br>4. At "The value is one" [Արժեքը մեկ է] a ring; at "three halves" [երեք երկրորդ] the upper edge gets its number.<br>5. At "The graph reaches it" [Գրաֆիկը դրան հասնում է] dashed lines from the edge to the graph and down to 2/3.<br>6. At "the largest delta" [ամենամեծ հարմար դելտան] the window grows to 2/3; the list starts: 1, 1/3. | `1 + 1/2 = 3/2`; `1/(2/3) = 3/2`; `1 - 2/3 = 1/3` |
| `own_delta` | Now you choose the point one half. The old delta is too large, we make it smaller, down to zero point one. And at the point one tenth the largest delta that suits is already about five thousandths. A delta exists for any epsilon and any point, so the function is continuous. But this delta depends on the point. | 1. At once the height of the plot grows to 7, so that the value 6 fits. At "the point one half" [մեկ երկրորդ կետը] the window glides to 1/2 with delta 1/3.<br>2. At "The old delta" [Հին դելտան] it is RED, the difference is 4.<br>3. At "we make it smaller" [փոքրացնում ենք] delta runs down to 0,1: BLUE; second row of the list.<br>4. At "the point one tenth" [մեկ տասներորդ կետում] the height grows to 12, the window glides to 1/10, the lens opens; in it delta shrinks until the graph runs from the centre exactly into the upper left corner.<br>5. At "five thousandths" [հինգ հազարերորդական] third row.<br>6. At "A delta exists" [Դելտա գոյություն ունի] the lens closes; F2 with its reason for both sides.<br>7. At "depends on the point" [կախված է կետից] the rows pulse one after the other. | at 1/2 with the old delta: `1/(1/2 - 1/3) - 2 = 4`; `2 + 1/2 = 5/2`, `1/(2/5) = 5/2`, `1/2 - 2/5 = 1/10`; at 1/10: `10 + 1/2 = 21/2`, `1/(2/21) = 21/2`, `1/10 - 2/21 = 1/210`, `1/210 ≈ 0,0048` |
| `one_ask` | Now let us change the rule: we say delta, and only then you choose the point. Does one delta exist that suits all the points? First option: yes, let us take the smallest of the deltas. Second: yes, because the function is continuous at all points. Third: no. Pause the video and think. | 1. At "change the rule" [փոխենք կանոնը] the plot gives way to a card: the new rule in words, `eps = 1/2`; the list stays on the right. No piece of a formula moves.<br>2. At "Does one delta exist" [Գոյություն ունի՞ մեկ դելտա] the question.<br>3. At "First option" [Առաջին տարբերակ] option a; at "Second" [Երկրորդ՝ այո] option b; at "Third" [Երրորդ՝ ոչ] option c.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. | none new |
| `one_answer` | No. With a finite number of points the first option would be right. But here there are infinitely many points, and as we approach zero the largest delta that suits tends to zero. At the point one hundredth it is about one twenty-thousandth. And from the second option it only follows that for every point a delta exists. | 1. At "No" [Ոչ] the check on c.<br>2. At "a finite number" [Վերջավոր քանակով] the three rows are framed, the smallest one pulses.<br>3. At "infinitely many points" [Բայց այստեղ կետերն] the card shrinks to three short lines; the curve of the largest deltas grows on the left.<br>4. At "as we approach zero" [և զրոյին մոտենալիս] a dashed line 'delta' comes down in three steps; each time the curve is below it near 0 (RED). At "tends to zero" [ձգտում է զրոյի] the reason: the largest delta tends to 0 as x' tends to 0; cross on a.<br>5. At "one hundredth" [Մեկ հարյուրերորդ կետում] the fourth row.<br>6. At "from the second option" [երկրորդ տարբերակից] cross on b. | from F2 at 1/100: `(1/2 * 1/100^2)/(1 + 1/2 * 1/100) = 1/20100`; `1/(1/100 - 1/20100) - 100 = 1/2`, `1/20100 ≈ 0,00005` |
| `pair_ask` | Let us check it in the game. We say: delta is zero point zero one. It is your move: find two points whose distance is less than delta, but the values differ by at least one half. Hint: take two neighbouring points of the form one over n. Pause the video and compute. | 1. At "in the game" [խաղով] the plot of height 12, 'your move'.<br>2. At "delta is" [դելտան զրո ամբողջ] delta = 0,01.<br>3. At "less than delta" [դելտայից փոքր է] the first condition, at "at least one half" [առնվազն մեկ երկրորդով] the second.<br>4. At "take two neighbouring" [վերցրեք մեկ բաժանած էն] the points 1/n for n = 1 to 8 on the graph and the formula of the distance of two neighbours; 'n = ?'.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | `1/100 = 0,01`; `1/n - 1/(n+1) = 1/(n(n+1))` |
| `pair_answer` | For example, one tenth and one eleventh. The values are ten and eleven, and the distance is one over one hundred and ten, less than delta. Let us call such a pair a bad pair. However small delta is, near zero you will find a new bad pair: the values will again differ by one. You win. | 1. At "one tenth and one eleventh" [մեկ տասներորդը և մեկ տասնմեկերորդը] two RED points, the lens over them.<br>2. At "ten and eleven" [տասը և տասնմեկ] the difference 1.<br>3. At "one over one hundred" [մեկ հարյուր տասներորդ] the comparison with 1/100 and the BLUE length delta under the distance; both conditions get their check.<br>4. At "a bad pair" [Այսպիսի զույգը կոչենք] the name; n = 9 with its cross (silent).<br>5. At "However small" [Որքան էլ փոքր լինի] delta shrinks below the distance, the pair moves to a larger n; twice (0,005 and 0,001). Then the distance tends to 0, the difference stays 1.<br>6. At "You win" [Դուք հաղթում եք] these words. | `1/(1/10) = 10`, `1/(1/11) = 11`, `11 - 10 = 1`; `1/10 - 1/11 = 1/110`, `1/110 < 1/100`; `1/9 - 1/10 = 1/90`, `1/90 > 1/100`; `1/(14 * 15) < 0,005`, `1/(13 * 14) > 0,005`; `1/(32 * 33) < 0,001`, `1/(31 * 32) > 0,001`; `(n+1) - n = 1` |
| `order_ask` | Let us write the definition of continuity at all points. For any positive epsilon and any first point there exists a positive delta such that if the second point is at a distance less than delta, then the values differ by less than epsilon. But we need one delta for all the points. It is enough to move one piece. Which one, and where to? Pause the video and think. | 1. At "write the definition" [Գրենք բոլոր կետերում] a small plot of some function f at the top (not 1/x), 'X: the domain'.<br>2. At "For any positive epsilon" [Ցանկացած դրական էպսիլոնի] the card of eps; at "any first point" [ցանկացած առաջին կետի] the card of x', a point runs in the plot.<br>3. At "there exists a positive delta" [գոյություն ունի դրական դելտա] the BLUE card, the window opens.<br>4. At "the second point" [երկրորդ կետը] the card of x'' and the first half of F1; at "the values differ" [ապա արժեքները տարբերվում են] the band and the second half.<br>5. At "But we need one delta" [Իսկ մեզ պետք է մեկ դելտա] a second row with four empty places.<br>6. At "Which one" [Ո՞րը և ո՞ւր] the question in one line.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 5 s of thinking time. | none new |
| `order_answer` | We move the piece 'there exists a delta' in front of the point, but behind epsilon. For any positive epsilon there exists a positive delta that suits any two points of the set. This is uniform continuity. If we moved it to the very front, the same delta would have to suit all epsilons. | 1. Copies of the four cards come down in the old order. At "We move the piece" [կտորը տեղափոխում ենք] the BLUE one lifts off, passes over x' and settles.<br>2. At "For any positive epsilon" [Ցանկացած դրական էպսիլոնի] the cards pulse with the voice: delta at "there exists a positive delta" [գոյություն ունի դրական դելտա], both points at "that suits any two points" [որը հարմար է], while the window, with one fixed width, slides over all of X and stays BLUE.<br>3. At "This is uniform continuity" [Սա հավասարաչափ] the name of the lower row, and under its cards who moves: you, we, you, you.<br>4. At "to the very front" [Եթե տանեինք ամենասկիզբ] delta and eps trade places, cross; f(x) = x with delta = 1, eps = 1/2.<br>5. At "would have to suit" [պետք է հարմար լիներ] the pair 0, 3/4; then back. | the small plot is x^2 on [0, 1], eps = 0,2, δ = 0,1: `1 - (1 - 0,1)^2 < 0,2`; `3/4 < 1`, `3/4 > 1/2` |
| `segment` | Now let us cut off the part near zero and leave the segment from one tenth to one. The window slides to the left and stops at the end. The delta found for that point suits all the points of the segment. So it is for any epsilon, and here the function is uniformly continuous. Is that an accident? | 1. At "cut off the part" [կտրենք զրոյի մոտ մասը] the part left of 1/10 becomes MUTED; filled ends, '[1/10, 1]'; the window with delta 1/210 at 1 and the lens.<br>2. At "The window slides" [Պատուհանը սահում է] it slides to 1/10; in the lens the graph turns steeper but stays inside.<br>3. At "The delta found" [Այդ կետի համար գտած] delta pulses, at "suits all the points" [հարմար է հատվածի] its check.<br>4. At "for any epsilon" [ցանկացած էպսիլոնի դեպքում] the lens closes, F9 in its place: the difference is at most 100 times the distance, delta = eps/100.<br>5. At "uniformly continuous" [ֆունկցիան այստեղ հավասարաչափ] the verdict.<br>6. At "Is that an accident" [Պատահակա՞ն է դա] a question mark. | δ = 1/210; the difference at the edge at 1: `1/(1 - 1/210) - 1 ≈ 0,005`, at 1/2: `1/(1/2 - 1/210) - 2 ≈ 0,019`, at 1/10: `10 - 1/(1/10 + 1/210) ≈ 0,455`; `1/(1/10 * 1/10) = 100`; `1/2 * 1/100 = 1/200` |
| `cantor` | No. Cantor's theorem says: a function continuous on a segment is uniformly continuous. First step. Suppose the opposite: there exists an epsilon for which, for any delta, there exists a bad pair: the distance of the points is less than delta, but the values differ by at least epsilon. Let us take delta one, one half, one third: the points of the pair come closer and closer to each other. | 1. At "Cantor's theorem" [Կանտորի թեորեմն ասում է] the theorem at the top; a **schematic** segment [a, b], no graph (such a function does not exist).<br>2. At "First step" [Առաջին քայլ] the numbers 1 to 4 of the card on the right.<br>3. At "Suppose the opposite" [Ենթադրենք հակառակը] the text of step 1; at "there exists an epsilon" [գոյություն ունի էպսիլոն] eps_0 > 0, 'fixed', stays at the top; the quantifiers of F5.<br>4. At "there exists a bad pair" [գոյություն ունի վատ զույգ] the first RED pair inside its BLUE window.<br>5. At "the distance of the points" [կետերի հեռավորությունը] the first inequality; at "but the values differ" [բայց արժեքները տարբերվում են] the second one and, on a value axis, the two values beside the length eps_0 (the gap is larger).<br>6. At "Let us take delta one" [Վերցնենք դելտան մեկ] F6; at "one half, one third" [մեկ երկրորդ, մեկ երրորդ] the next pairs, each in a narrower window. | the deltas `1/1 = 1`, `1/2 < 1`, `1/3 < 1/2` |
| `gather` | Second step. By the Bolzano-Weierstrass lemma we choose from the first points a subsequence that tends to some point c. The second points of the same pairs tend to c too, because the distance tends to zero. Third step. The segment contains its ends, so the point c is in the segment too. Fourth step. At this point the function is continuous, and the difference of the values tends to zero. But it is always at least epsilon. A contradiction. | 1. At "from the first points" [առաջին կետերից] only the first points stand out.<br>2. At "a subsequence" [ընտրում ենք ենթահաջորդականություն] the other pairs fade; at "tends to some point c" [որը ձգտում է մի ցե կետի] the dashed line at c.<br>3. At "The second points" [Նույն զույգերի երկրորդ կետերն] the second points of these pairs stand out; at "because the distance" [քանի որ հեռավորությունը] the reason (F7).<br>4. At "Third step" [Երրորդ քայլ] step 3; at "contains its ends" [պարունակում է իր ծայրերը] a and b pulse, the inequality for c; at "so the point c" [ուստի ցե կետն էլ] c pulses. It never moves.<br>5. At "Fourth step" [Չորրորդ քայլ] step 4; at "the function is continuous" [ֆունկցիան անընդհատ է] both values are drawn to f(c), the difference tends to 0.<br>6. At "But it is always" [Բայց այն միշտ առնվազն] the bound with eps_0 under it, the length eps_0 glows.<br>7. At "A contradiction" [Հակասություն] a cross. | none new |
| `break_ask` | Try the same proof for one over x on the interval from zero to one. You already know the bad pairs. At which step does the proof stop? Pause the video and think. | 1. At "for one over x" [մեկ բաժանած իքսի համար] the four steps stay without marks; on the left (0, 1] with a hollow dot at 0.<br>2. At "the bad pairs" [Վատ զույգերն արդեն գիտեք] the pairs 1/n, 1/(n+1), n = 1 to 8.<br>3. At "At which step" [Ո՞ր քայլում է] the question over the steps.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 5 s of thinking time. | `1/n - 1/(n+1) = 1/(n(n+1))` |
| `break_answer` | At the third step. The pairs tend to zero, and zero does not belong to our set. The second step is right, although the values are unbounded: we apply the lemma to the points, and they are between zero and one. | 1. At "At the third step" [Երրորդ քայլում] checks on 1 and 2, a RED cross on 3, step 4 pale.<br>2. At "The pairs tend to zero" [Զույգերը ձգտում են զրոյի] the dashed line at 0; at "zero does not belong" [իսկ զրոն մեր բազմությանը] the hollow dot turns RED.<br>3. At "The second step is right" [Երկրորդ քայլը ճիշտ է] step 2 is framed; at "the values are unbounded" [արժեքներն անսահմանափակ են] f(x'_n) = n in MUTED.<br>4. At "to the points" [կետերի համար] the interval lights up, 0 < x''_n < x'_n ≤ 1. | `1/(n+1) < 1/n` |
| `slip_ask` | Now find the slip. Let us take the square root on the segment from zero to one. Here is an argument: at zero the tangent is vertical, so one delta for all the points does not exist. Let us try two deltas: one quarter and one half. Which of them is ruled out by the pair zero and one third? Pause the video and think. | 1. At "find the slip" [գտեք սխալը] the heading.<br>2. At "Let us take the square root" [Վերցնենք քառակուսի արմատը] the graph on [0, 1].<br>3. At "Here is an argument" [Ահա մի դատողություն] the argument in quotes; at "the tangent is vertical" [շոշափողն ուղղաձիգ է] the tangent at 0.<br>4. At "two deltas" [Փորձենք երկու դելտա] eps = 1/2 and two boxes, 1/4 and 1/2.<br>5. At "ruled out by the pair" [հերքում զրո և մեկ երրորդ] the points 0 and 1/3 on the graph, the root of 1/3 with its value, the question in one line.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. | `sqrt(1/3) ≈ 0,58`, `sqrt(1/3) > 1/2` |
| `slip_answer` | One half. The distance of the points is less than that, but the root of one third is greater than one half. And one quarter suits all pairs. The difference of the roots is not greater than the root of the distance, so it is enough to take delta equal to epsilon squared. The slip is the word 'so': a vertical tangent does not decide anything yet. | 1. At "One half" [Մեկ երկրորդը] the cross at 1/2.<br>2. At "The distance of the points" [Կետերի հեռավորությունը] the window of 1/2 at 0, 1/3 < 1/2; at "but the root of one third" [բայց մեկ երրորդի արմատը] band and frame, RED.<br>3. At "And one quarter suits" [Իսկ մեկ քառորդը հարմար է] the window shrinks to 1/4 (BLUE, the graph runs into its corner), then slides over the whole segment.<br>4. At "The difference of the roots" [Արմատների տարբերությունը] F10; at "to take delta" [բավական է դելտան վերցնել] delta = eps squared.<br>5. At "The slip" [Սխալը] the word 'so' is crossed out. | `1/3 < 1/2`, `1/3 > 1/4`; `sqrt(1/4) = 1/2`, `(1/2)^2 = 1/4` |
| `task_ask` | The last problem: x squared on three sets, on the segment from zero to ten, on the open interval from zero to one and on the whole number line. Where is it uniformly continuous? And where it is not, make a bad pair from the points n and n plus h: choose h. Pause the video and solve. | 1. At "The last problem" [Վերջին խնդիրը] the heading and the parabola.<br>2. The three sets with empty boxes: at "on the segment" [զրոյից տասը հատվածում], "on the open interval" [զրոյից մեկ բաց միջակայքում], "on the whole number line" [ամբողջ թվային առանցքի վրա].<br>3. At "Where is it" [Որտե՞ղ է այն] the question; at "make a bad pair" [վատ զույգ կազմեք] 'bad pair: n, n + h', at "choose h" [ընտրեք հաշը] 'h = ?'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. | none new |
| `task_answer` | On the segment yes, by Cantor's theorem. On the open interval also yes: it is a part of the same segment, and the same delta suits. On the whole line no. Let us take h one over n. The distance tends to zero, but the squares differ by more than two. The proof stops at the second step: the points run to infinity, and a convergent subsequence does not exist. | 1. At "On the segment yes" [Հատվածում՝ այո] the check; at "by Cantor's theorem" [Կանտորի թեորեմով] F11.<br>2. At "On the open interval" [Բաց միջակայքում՝ նույնպես] the check, (0, 1) lights up on the axis with the piece of the graph over it; at "a part of the same segment" [նույն հատվածի մասն է] the inclusion (0, 1) in [0, 10].<br>3. At "On the whole line no" [Ամբողջ առանցքի վրա՝ ոչ] the cross.<br>4. At "Let us take h" [Վերցնենք հաշը] h = 1/n; the RED pairs for n = 1, 2, 3 with their differences.<br>5. At "but the squares" [բայց քառակուսիները] the formula with n; eps = 2, n > 1/delta.<br>6. At "The proof stops" [Ապացույցը կանգ է առնում] step 2 with a cross; at "run to infinity" [կետերը գնում են անվերջություն] n tends to infinity. | `20 * 1/20 = 1`; `(1 + 1)^2 - 1 = 3`, `(2 + 1/2)^2 - 4 = 2,25`, `(3 + 1/3)^2 - 9 ≈ 2,11`; `(n+1/n)^2 - n^2 = 2 + 1/n^2`, `2 + 1/n^2 > 2` |
| `takeaway` | Let us sum up. With continuity delta may depend on the point, and with uniform continuity one delta suits all pairs. To disprove it, one epsilon and bad pairs for any delta are enough. And on a segment continuity is enough. | The takeaway card (below).<br>1. At "With continuity" [Անընդհատության դեպքում] line 1; at "with uniform continuity" [հավասարաչափ անընդհատության դեպքում] line 2.<br>2. At "suits all pairs" [հարմար է բոլոր զույգերին] the arrow from line 2 up to line 1: uniform continuity gives continuity.<br>3. At "To disprove it" [Հերքելու համար] line 3.<br>4. At "on a segment" [Իսկ հատվածում բավական է] line 4, framed. | none new |
| `closing` | A question to think about at home, write the answer in the comments. The sine of x squared is bounded and continuous on the whole line. Is it uniformly continuous? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the takeaway card becomes small and stays at the left until the end; the question at the right.<br>2. At "The sine of x squared" [Իքսի քառակուսու սինուսը] the formula. **No graph**: its picture gives the answer away.<br>3. At "bounded" [սահմանափակ է] the bounds -1 and 1.<br>4. At "Is it uniformly" [Հավասարաչափ անընդհա՞տ] the question. Held 3 s, unanswered. | none new |

## Table of the stops

Times are from the start, at 710 characters a minute, thinking time of the earlier stops included; "gap" is counted from the
end of the stop before.

| # | beat | at | gap | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|----|-----|-----------------------|-----------------------------------------------|-------|
| 1 | `one_ask` | 1:50 | 111 s | **predicts:** is there one delta for (0, 1]? | a) "take the smallest": right for finitely many points, but the largest deltas tend to 0 at 0; b) "it is continuous everywhere": that gives a delta for each point, not one for all | 6 s |
| 2 | `pair_ask` | 2:44 | 48 s | **computes:** the first n for which 1/n and 1/(n+1) beat delta = 0,01 | 9: the distance 1/90 is still larger than 1/100; 100: right, but far from the first one | 8 s |
| 3 | `order_ask` | 3:46 | 54 s | **decides** which piece of the definition moves, and where to | delta to the very front: then it could not depend on eps, and even f(x) = x would fail; swapping eps and x' changes nothing (two "for any" side by side) | 5 s |
| 4 | `break_ask` | 5:59 | 128 s | **finds the step** of the proof that fails on (0, 1] | step 2, "because 1/x is unbounded": the lemma is about the points, and they are bounded; step 4, "1/x is not continuous at 0": it comes too late, 0 is not even in the set | 5 s |
| 5 | `slip_ask` | 6:45 | 41 s | **tests** two deltas with one pair, and finds the slip | 1/4: the pair is farther apart than 1/4, so it says nothing about it; "both": the same mistake | 6 s |
| 6 | `task_ask` | 7:39 | 49 s | **decides** for three sets and chooses h for the line | (0, 1) "no, the interval is open": Cantor's theorem gives a sufficient condition only; h = 1: the distance does not get small | 8 s |

## Takeaway card

1. eps, point, **delta**, second point: continuous at all points;
2. eps, **delta**, both points: uniformly continuous (arrow up to line 1: the same delta works for each fixed first point);
3. to disprove: one eps, and for every delta a bad pair;
4. continuous on a segment [a, b]: uniformly continuous (framed).

**Nothing on the card speaks about bounded functions**, because the closing question is about one. In `closing` the card stays on the
screen, small, beside the open question (the same way in all five videos of the series).

## Final task (`task_ask`, `task_answer`)

One function, three sets, so the answer can only come from the set. [0, 10]: Cantor, or directly delta = eps/20. (0, 1): it lies
inside [0, 10], the same delta suits. The line: with h = 1/n the distance is 1/n, the difference of the squares 2 + 1/n^2; with eps = 2
every delta fails (take n > 1/delta). The proof stops at step 2 here (nothing to tend to), on (0, 1] it stopped at step 3: the two halves
of "closed and bounded".

## Closing question (not answered in the video)

f(x) = sin(x^2) on the whole line: bounded, continuous. For us: not uniformly continuous; the points sqrt(2 pi k) and
sqrt(2 pi k + pi/2) come together, the values are 0 and 1. Never shown or said, no graph.

## Notes on the picture

- `hook`: the window stays clear of x' = 1 (it starts at 0,90), so both halves are in the domain; it ends at 0,35, where the graph reaches
  the height 4 at the left side.
- `segment`: 1/210 was found for the point 1/10 on (0, 1]; it suits all points of [1/10, 1]. After the cut 1/10 has no left half, so on the segment
  alone even 1/190 would do. Voice and screen say "suits", not "the largest". That it is enough for **one** eps only is why F9 follows.
- `slip_answer`: the difference at the side of the window with delta = 1/4 is exactly 1/2 at 0 and at 1/4 (the same two points): they are at a
  distance of exactly delta, so they do not count.
- During a pause nothing moves except the ring.
- Still round (24 Dec): in the long explanations the picture answers the words. `at_one`: a light goes to the value 1, along the upper edge and down
  the graph to 2/3. `own_delta`: the point runs through (0, 1], its window always as wide as its own delta. `one_answer`: over every point stands
  the length of its delta. `pair_answer`: each point, then its value. `segment`: the same window goes over all points and back. `slip_answer`: the
  part of the inequality being named is underlined while two points come closer. `task_answer`: bad pairs leave the picture along the graph.
  `takeaway`: the named chips swell, the bad pair gets narrower at the same height. On the last frame the card is narrow and high.

## Length

21 beats, 5892 Armenian characters: 8:17 of voice at 710 characters a minute, **8:58 with 38 s of thinking time and 3 s of closing hold**.
The two finished standalone videos came out at 711 and 741 characters a minute with their pauses included, so this is the upper end.

Cut for this from version 1: the recap of the first two videos in `hook` (only two pale lines are left on screen), the spoken comparison with n = 9,
"we prove it in four steps", the sentence about what the theorem says about open intervals.

If it still runs over: the last sentence of `order_answer` (its picture stays), then "Is that an accident?" with the "No" after it.

## Changes against the brief

1. **Six stops instead of four.** Between the bad pair and the root lie the definitions, the segment and the whole proof, more than three
   minutes. The two new ones carry the goals of the video: which piece of the definition moves, and which step fails on (0, 1].
2. **The final task is new.** Of the four functions in the brief, 1/x on (0, 1] and the root on [0, 1] have been answered minutes before. Now
   it is x^2 on three sets. (0, 1) is there because "open, so no" is the likely mistake after 1/x.
3. **The viewer attacks, we answer.** The brief's opponent says delta = 1/100; here "we" say it, because in the two published videos the
   viewer chooses eps and we answer with N or delta.
4. **The hook slides a window with delta = 0,1**, not 1/3: with 1/3 it fails at once to the left of 1; with 0,1 it is fine for half of the way.
5. **The curve of the largest deltas** (F2) is added: it shows why there is no smallest delta on (0, 1].
6. **The negation** is not a beat of its own: it is step 1 of the proof (F5), and the bad pairs of 1/x are its example.

## Questions for the owner

1. The title (two candidates above).
2. «վատ զույգ» for two points that are close while their values are far apart.
3. The other wordings listed in the reports of 2026-12-24.
