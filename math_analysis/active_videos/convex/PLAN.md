# Beads on a wire: convex functions and Jensen's inequality (script, version 2)

The script of the video `ma_convex`: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_convex.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24 from `BRIEF.md`;
version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was done with each finding. What was changed against the
brief is listed at the end.

`python -I math_analysis/active_videos/convex/check_numbers.py` (about 1 s) computes every number of the last column and every number
word of the Armenian text, looks up all anchors, and checks the stops, the pauses, the big moves and the length.

**Working title:** «Ուլունքներ մետաղալարի վրա» (Beads on a wire).

**After the video the student can:**

1. read f(Σαx) ≤ Σαf(x) as one picture: at the place of the centre of gravity the graph is not higher than the centre;
2. compute a centre of gravity, and say why the tangent under it keeps it from falling below the graph;
3. recognise a convex function by f'' ≥ 0, and give x³ as a function that is convex on one half of the axis only;
4. prove an inequality by choosing the function, the places and the weights, and turn the sign when the function is concave.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 4.8: definition (8.1), theorem 8.3 with its corollary, theorems 8.4, 8.4′, 8.5, inequality
(8.8); PDF pages 131-136. The beads and all examples are ours. It comes after the mean value theorem (`ma_lagrange`: chord, slope, the point c) and
after `ma_zoom` (tangent, the line 2x - 1).

## Words

- **Wire** («մետաղալար») only in the first three beats, before a function is named; from `centre` on it is the **graph** («գրաֆիկ»). The two must not meet: the
  chord is «լար», which is also the everyday word for a wire.
- **Centre** is always the centre of gravity of the beads, «ծանրության կենտրոն» once in full, then «կենտրոն». The same term as in `ma_harmonic`.
- **Place** («տեղ») is the x of a bead or of the centre, **height** («բարձրություն») the y. On the screen x̄ is the place of the centre and ȳ its height; the
  bars are never read aloud.
- **Weight** («կշիռ») is w on a bead; α = w divided by the total weight is its **share** («բաժին»), so the shares add up to 1.
- "Not below", never "above": equality is possible. The voice never says when it happens; that is the closing question.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | the wire, the graph, the height of the graph f(x̄), the left side of the inequality |
| ORANGE | the centre and all that belongs to it: its height ȳ, its track (the chord), its region (the polygon, faint fill), the right side of the inequality |
| INK | beads with their weights, the lines under the graph, words, cards, frames, checks |
| RED | what fails: the centre under the graph of x³ with its gap, crosses on wrong answers |
| MUTED | axes, ticks, guides, ghosts |

So the whole video is one sentence in two colours, BLUE ≤ ORANGE: 9 and 12, 1 and 6, 4 and 5; for x³ and for the sine it turns round.
**The ORANGE dot with a glow is only ever the centre of gravity.** A touching point is a small hollow INK ring.

## Fixed places on the screen

The plot stands on the left (about 60 % of the width), one plot at a time. The right column holds at
most one block: a calculation, a card, or in a stop the question. The pause sign and the ring stand in the right lower part of this column, as in the
whole series; the question cards keep it free.

## The pictures (exact)

| where | what | why this one |
|-------|------|--------------|
| `hook` to `centre` | x² on [-3,3; 4,5], beads at -2, 1, 4 (heights 4, 1, 16) | the lowest bead is exactly under the centre of three equal beads, (1; 7): with the weight w it is at (1; (20 + w)/(w + 2)), so it comes **straight down** on this bead |
| `compute_ask` to `convex` | the same graph, beads at 0 and 4, weights 1 and 3 | centre (3; 12), graph 9 there; the middle would be (2; 8), exchanged weights (1; 4) |
| `many` to `jensen` | the same graph, four beads at -2, 0, 2, 4 | neighbours are 2 apart, so the polygon stays visibly above the graph; equal weights give (1; 6), a place where no bead is |
| `break_ask`, `break_answer` | x³ on [-2; 2], heights from -8 to 8 | beads at -2 and 0: centre (-1; -4), graph -1, a gap of 3 that can be seen |
| `means_answer` | e^x, first with beads at the heights 2 and 8, then with four beads for a₁, ..., aₙ | centre height 5, graph 4. In the table of the stop the same two heights on x² and 1/x (x > 0) give 4,5 and 3,2 |
| `task_answer` | sin x on [0; π], ticks in degrees | three beads at A, B, C; the place of the centre never moves |

The two axes stand outside the picture like rulers, x below and the heights on the left. For the parabola: x from -3,3 to 4,5 with ticks -2, 0, 2, 4, heights from -2 to 17 with ticks 0, 4, 8, 12, 16; the
graph is cut at height 17. The two axes have different units; nothing in the
video needs a true angle.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (the Armenian is listed below).

<!-- beats:ma_convex -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | There are three beads on a bent wire. The wire itself weighs nothing, and the weights of the beads we can change as we like. Where will their common centre of gravity be? From the answer to this question many well-known inequalities follow. | 1. At "three beads" [երեք ուլունք] the BLUE wire is already drawn (no axes), three INK beads slide onto it and stop.<br>2. At "The wire itself" [Մետաղալարը կշիռ չունի] the wire lights up once from end to end.<br>3. At "we can change" [կարող ենք փոխել] the beads grow and shrink one after the other, each with its weight in it.<br>4. At "Where will" [Որտե՞ղ կլինի] an ORANGE question mark on the right, not in the picture. **No centre is shown.**<br>5. At "many well-known inequalities" [շատ հայտնի անհավասարություններ] the title. | none |
| `predict_ask` | Can the centre fall below this wire? First option: yes, if the lowest bead is very heavy. Second: yes, if we choose the places of the beads cleverly. Third: no, never. Pause the video and choose. | 1. At "fall below this wire" [այս մետաղալարից ներքև] the area under the wire is shaded MUTED, the question on the card; weights 1, 1, 1.<br>2. At "First option" [Առաջին տարբերակ] option 1, at "Second" [Երկրորդ] option 2, at "Third" [Երրորդ] option 3.<br>3. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 6 s of thinking time. No centre in the picture. | none |
| `predict_answer` | The third: never. Let us make the lowest bead heavier. The centre really does go down, that is why the first option sounds convincing. But it approaches this bead, and the bead is on the wire. This is not a proof yet; the proof is still ahead, for any places. | 1. At "The third" [Երրորդը] the check on option 3; now the ORANGE centre lights up, high above the middle bead.<br>2. At "make the lowest bead heavier" [Ծանրացնենք ամենացածր] **one slow move:** the weight of the middle bead runs from 1 to 10, the bead grows, the centre comes straight down.<br>3. At "the first option" [առաջին տարբերակը] option 1 pulses.<br>4. At "it approaches this bead" [մոտենում է այդ ուլունքին] the centre comes to rest above the bead, with a clear gap between them.<br>5. At "not a proof yet" [Սա դեռ ապացույց չէ] 'an example, not a proof'; options 1 and 2 stay without a cross, with 'proof ahead'. | `1`; `10` |
| `centre` | Let us compute the centre. The wire is the graph of a function: x squared. With equal weights the place of the centre is the mean of the beads' places, its height the mean of the heights. A bead that is twice as heavy we count twice, and we divide by the total weight. However heavy we make this bead, the centre is above it. | 1. At "compute the centre" [Հաշվենք կենտրոնը] the axes, the beads back with equal weights at -2, 1, 4.<br>2. At "the graph of a function" [ֆունկցիայի գրաֆիկ է] the name of the function at the graph.<br>3. At "the place of the centre" [կենտրոնի տեղն] guides from the beads down to the x axis, the three places, the calculation of x̄, 'place'.<br>4. At "the mean of the heights" [բարձրությունների միջինը] guides to the other axis, the three heights, the calculation of ȳ, 'height'.<br>5. At "twice as heavy" [Երկու անգամ ծանր] the middle bead gets the weight 2 and pulses together with its two numbers in the sums; at "divide by the total weight" [ընդհանուր կշռի վրա] both fractions change **as a whole,** numerator and denominator at once, and the centre comes down.<br>6. At "However heavy" [Որքան էլ ծանրացնենք] the general line for the weight w of this bead: what is left between centre and bead is positive. Option 1 is settled for this wire. | `f(x) = x^2`; `x̄ = (-2 + 1 + 4)/3 = 1`; `ȳ = (4 + 1 + 16)/3 = 7`; `x̄ = (-2 + 2·1 + 4)/4 = 1`; `ȳ = (4 + 2·1 + 16)/4 = 5,5`; `ȳ - 1 = 18/(w + 2) > 0` |
| `compute_ask` | Now it is your turn. There are two beads. The one at zero has weight one, the one at four has weight three. Find the place and the height of the centre. Pause the video and compute. | 1. At "There are two beads" [Ուլունքները երկուսն են] two beads at 0 and 4 with their heights 0 and 16; **no centre, no segment between them**.<br>2. At "weight one" [կշիռը մեկ է] the 1 on the left bead, at "weight three" [դրվածինը՝ երեք] the 3 on the right one.<br>3. At "Find the place" [Գտեք կենտրոնի տեղը] the two rules with letters, the results open; under them, smaller, for the quick ones: f(x̄) = ?<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `(0; 0)`; `(4; 16)`; `w_1 = 1`; `w_2 = 3`; `x̄ = (w_1 x_1 + w_2 x_2)/(w_1 + w_2) = ?`; `ȳ = (w_1 f(x_1) + w_2 f(x_2))/(w_1 + w_2) = ?`; `f(x̄) = ?` |
| `compute_answer` | The place is three, the height twelve. Both sums we divide by the total weight, four. Whoever got two and eight forgot the weights and took the middle. And the height of the graph at this place is nine: the centre is three higher. | 1. At "The place is three" [Տեղը երեքն է] x̄, at "the height twelve" [բարձրությունը՝ տասներկու] ȳ; the ORANGE centre with both guides.<br>2. At "Both sums we divide" [Երկու գումարն էլ բաժանում] the two calculations.<br>3. At "two and eight" [երկու և ութ] a MUTED ring in the middle, with a cross.<br>4. At "the height of the graph" [գրաֆիկի բարձրությունն այս] the BLUE point of the graph under the centre with its height, the answer to the third question.<br>5. At "three higher" [երեքով վեր է] the vertical arrow between them. | `x̄ = (1·0 + 3·4)/4 = 3`; `ȳ = (1·0 + 3·16)/4 = 12`; `(2; 8)`; `f(3) = 9`; `12 - 9 = 3` |
| `chord` | Now let us move the weight bit by bit from the right bead to the left one. The total weight does not change. The centre slides along a straight line from one bead towards the other: when half of the weight is on the left, the centre, too, is half way. The segment that joins two points of the graph is called a chord. | 1. At "move the weight" [կշիռը քիչ-քիչ տեղափոխենք] an arrow from the right bead to the left one; λ is named: the share of the right bead, now 3/4.<br>2. At "does not change" [չի փոխվում] the total, 4.<br>3. At "The centre slides" [Կենտրոնը սահում է] **one slow move of about 9 s:** the right bead shrinks, the left one grows, the centre leaves an ORANGE track; λ runs along, beside it both coordinates of the centre.<br>4. At "half of the weight" [կշռի կեսը] the centre passes (2; 8), the place of the wrong answer, now with equal weights.<br>5. At "is called a chord" [կոչվում է լար] the whole segment from bead to bead is drawn thin, the track stays the thicker part of it; its name. | `w_1 + w_2 = 4`; `x̄ = (1 - λ)·0 + λ·4 = 4λ`; `ȳ = (1 - λ)·0 + λ·16 = 16λ`; `λ = 3/4`; `λ = 1/2`; `(2; 8)` |
| `convex` | Here the chord is not below the graph. If this is true for any two points of an interval, the function is called convex on that interval. x squared is such a function on the whole axis. | 1. At "not below the graph" [գրաֆիկից ներքև չէ] short vertical arrows from the graph up to the chord.<br>2. At "for any two points" [ցանկացած երկու կետի համար] other chords flash one after the other.<br>3. At "is called convex" [կոչվում է ուռուցիկ] the definition, left side BLUE, right side ORANGE, with the emblem (a small graph with its chord) and the word 'convex'; under it as small print: 'in other books the word may mean the opposite'.<br>4. At "x squared is such" [Իքս քառակուսին այդպիսին] the reason for x² in one line. | `f((1 - λ)x + λy) <= (1 - λ)f(x) + λf(y)`; `0 <= λ <= 1`; `(1 - λ)x^2 + λy^2 - ((1 - λ)x + λy)^2 = λ(1 - λ)(x - y)^2 >= 0` |
| `many` | And if there are more beads? Let us take four and change all the weights at once. Follow the centre. It wanders inside the polygon of the beads and approaches the bead that is getting heavier. It goes down almost to the graph, but does not pass below it. What holds it? | **High point 1: one move of about 15 s, nothing else moves.**<br>1. At "more beads" [ավելի շա՞տ են] four beads, each with its share in percent; the share is defined.<br>2. At "change all the weights" [փոխենք բոլոր կշիռները] the shares start to change: the beads grow and shrink, the centre starts to walk with a fading ORANGE track.<br>3. At "inside the polygon" [բազմանկյան մեջ] the polygon of the four beads, faint ORANGE.<br>4. At "the bead that is getting heavier" [ծանրացող ուլունքին] it walks to the right bead, then to the left one.<br>5. At "almost to the graph" [գրեթե մինչև գրաֆիկը] it comes down to the lower side of the polygon and near the lowest bead, with a clear gap.<br>6. At "What holds it" [Ի՞նչն է պահում] the weights are equal again. **Hold 1 s** on this picture. | `α_i = w_i/(w_1 + ... + w_n)`; `α_1 + α_2 + α_3 + α_4 = 1`; `25 %` |
| `line_ask` | A straight line. If no bead is below the line, the centre is not below it either: let us measure the heights from this line, and the mean of non-negative numbers will not be negative. Now the place of the centre is one. Here are three tangents, and none of them rises above the graph. Which one proves that the centre is not below the graph: the first, the second or the third? Pause the video and choose. | 1. At "A straight line" [Ուղիղ գիծը] an INK line under all beads, not a tangent; the polygon goes; on the right: for a straight line the mean of its heights is its height at the mean place.<br>2. At "measure the heights" [բարձրությունները հաշվենք] INK arrows from the line up to the beads and the ORANGE one up to the centre; the line of the panel gives way to the formula for the heights above ℓ. Then line and arrows go.<br>3. At "the place of the centre is one" [կենտրոնի տեղը մեկն է] the centre with its height and a dashed guide down to its place on the axis; the shares, all one quarter, stand on the card instead of at the beads.<br>4. At "Here are three tangents" [Ահա երեք շոշափող] three thin INK lines, all three in the same style, with the numbers 1, 2, 3 and their equations. **No touching point is marked, no point on the guide.**<br>5. At "Which one proves" [Ո՞րն է ապացուցում] the question on the card.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 7 s of thinking time. | `ℓ(x) = kx + b`; `Σα_i ℓ(x_i) = kx̄ + b = ℓ(x̄)`; `ȳ - ℓ(x̄) = Σα_i(f(x_i) - ℓ(x_i)) >= 0`; `α_i = 1/4`; `x̄ = 1`; `ȳ = 6`; `y = 0`; `y = 2x - 1`; `y = 4x - 4` |
| `line_answer` | The second. It touches the graph exactly under the centre, although there is no bead there. The other two touch at the places of beads, and under the centre they are lower than the graph: they only say that the centre is not below zero. Now let us change the weights again. The tangent rolls along under the graph, always under the centre. No bead is below it, so the centre is not below it either. | **High point 2.**<br>1. At "The second" [Երկրորդը] line 2 becomes thick, a check; at "exactly under the centre" [ճիշտ կենտրոնի տակ] the ring at (1; 1) on the guide.<br>2. At "The other two" [Մյուս երկուսը] rings at 0 and at 2, both lines meet the guide at height 0, the graph is at 1 there; 'true, but not enough'.<br>3. At "not below zero" [զրոյից ներքև չէ] what each line gives; the four gaps of the beads above line 2 and their mean as numbers on the card.<br>4. At "change the weights again" [նորից փոխենք կշիռները] lines 1 and 3 and the card go, the shares pulse. Nothing moves yet.<br>5. At "The tangent rolls" [Շոշափողը գլորվում է] **one move of about 10 s:** centre, guide, tangent and ring start together and stay together, to the right, to the left and back; on the right why the tangent is never above the graph.<br>6. At "No bead is below it" [Ոչ մի ուլունք դրանից] the vertical arrows from the tangent to the beads, only where both ends are in the picture. **Hold 2 s** at the end. | `ℓ_2(1) = 1 = f(1)`; `ℓ_1(1) = ℓ_3(1) = 0`; `9`; `1`; `(9 + 1 + 1 + 9)/4 = 5 = 6 - 1`; `x^2 - (2x̄x - x̄^2) = (x - x̄)^2 >= 0` |
| `jensen` | Let us read the picture. We take the weighted mean of the places. At this point the value of the function is not greater than the mean of the values, with the same weights. This is Jensen's inequality. It is true for any convex function, because at any point of an open interval such a line exists. | 1. At "read the picture" [Կարդանք նկարը] the numbers go, the letters stay.<br>2. At "the weighted mean of the places" [տեղերի կշռավորված միջինը] x̄ lights up on the axis, its sum on the right, and that it lies between the outer beads.<br>3. At "the value of the function" [ֆունկցիայի արժեքը] f(x̄) in BLUE at the ring, at "the mean of the values" [արժեքների միջինից] ȳ in ORANGE at the centre with its sum, between them ≤.<br>4. At "Jensen's inequality" [Յենսենի անհավասարությունն] its name, both sides written out, and the conditions: f convex on the open interval X, all x_i in X, shares positive with the sum 1.<br>5. At "at any point of an open interval" [բաց միջակայքի ցանկացած] the line pulses; small: 'theorem 8.4′, proof in Musoyan'. | `x̄ = α_1 x_1 + ... + α_n x_n`; `min x_i <= x̄ <= max x_i`; `ȳ = α_1 f(x_1) + ... + α_n f(x_n)`; `f(x̄) <= ȳ`; `f(α_1 x_1 + ... + α_n x_n) <= α_1 f(x_1) + ... + α_n f(x_n)`; `α_i > 0`; `α_1 + ... + α_n = 1` |
| `break_ask` | And what happens if the function is not convex? Here is x cubed. Put two beads of equal weight on the graph so that the centre is below the graph. Pause the video and find the places. | 1. At "Here is x cubed" [Ահա իքս խորանարդը] the new plot with the graph and its formula, nothing marked.<br>2. At "two beads of equal weight" [երկու հավասար կշռով] two beads beside the plot, weights 1 and 1, their places unknown.<br>3. At "below the graph" [գրաֆիկից ներքև լինի] the wish on the card: 'centre under the graph'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `f(x) = x^3`; `w_1 = w_2 = 1`; `a = ?`; `b = ?` |
| `break_answer` | For example, minus two and zero. The height of the centre is minus four, that of the graph minus one: the centre is below. If the sum of your two different places is negative, you found it too. With positive places only it does not work: there the graph is convex. To the left of zero it is bent the other way, and the chords are below the graph. | 1. At "minus two and zero" [մինուս երկու և զրո] the two beads and their chord.<br>2. At "The height of the centre" [Կենտրոնի բարձրությունը] the centre with its height, at "that of the graph" [գրաֆիկինը] the BLUE point above it; the gap between them RED.<br>3. At "If the sum" [Եթե ձեր երկու] the test for the student's own pair a, b.<br>4. At "With positive places only" [Միայն դրական տեղերով] the beads go to 1 and 2, their chord is above the graph; the right half of the graph lights up with the emblem 'convex'.<br>5. At "To the left of zero" [Զրոյից ձախ] the left half lights up, two more chords there, both under the graph. | `x̄ = (-2 + 0)/2 = -1`; `ȳ = (-8 + 0)/2 = -4`; `f(-1) = -1`; `-4 < -1`; `(a^3 + b^3)/2 - ((a + b)/2)^3 = 3(a + b)(a - b)^2/8`; `a + b < 0` |
| `second` | How do we recognise a convex function without a picture? If on an interval the second derivative is not negative, the slope of the graph does not decrease. So neither to the right nor to the left of the touching point does the graph go below the tangent, and the function is convex. | 1. At "without a picture" [առանց նկարի] a general BLUE bowl with a ring at x̄ and its tangent ℓ.<br>2. At "the second derivative is not negative" [երկրորդ ածանցյալը բացասական չէ] the condition; at "does not decrease" [չի նվազում] a short tangent runs along the graph and turns upwards.<br>3. At "neither to the right" [ո՛չ աջ] Lagrange's theorem for x ≠ x̄, c between them, and the difference of graph and tangent as a product; a point x on the right, both factors not negative; at "to the left" [ո՛չ ձախ] x on the left, both factors not positive.<br>4. At "the function is convex" [ֆունկցիան ուռուցիկ է] two beads on this graph with their chord, the emblem with the word 'convex'. **Hold 1 s** on this picture. | `f''(x) >= 0`; `x ≠ x̄`; `f(x) - f(x̄) = f'(c)(x - x̄)`; `f(x) - ℓ(x) = (f'(c) - f'(x̄))(x - x̄) >= 0` |
| `concave` | And if the second derivative is not positive, like that of x cubed to the left of zero, everything turns round. Convex is then minus the function, so the centre is not above the graph. Such a function is called concave. | 1. At "is not positive" [դրական չէ] the condition with the turned sign.<br>2. At "like that of x cubed" [ինչպես իքս խորանարդինը] the left half of x³ with its second derivative, two beads, their chord and the centre under the graph.<br>3. At "minus the function" [մինուս ֆունկցիան] the picture is mirrored in the axis: -f with the chord above; then back; at "not above the graph" [գրաֆիկից վեր չէ] the inequality for -f and, turned, for f.<br>4. At "is called concave" [կոչվում է գոգավոր] the emblem upside down with its word. | `f''(x) <= 0`; `(x^3)'' = 6x <= 0`; `(-f)'' >= 0`; `-f(x̄) <= -ȳ`; `f(x̄) >= ȳ` |
| `means_ask` | Now the heights of two equal beads are two and eight, that of the centre five. On which graph do we put them so that under the centre the height of the graph is the root of the product, four: on x squared, on e to the x, or on one over x? Pause the video and choose. | 1. At "the heights of two" [երկու հավասար ուլունքի] only the vertical axis with two dashed levels and a bead at each; at "that of the centre" [կենտրոնինը] the ORANGE level between them. **No graph.**<br>2. At "On which graph" [Ո՞ր գրաֆիկի վրա] the question.<br>3. At "the root of the product" [արտադրյալի արմատը] the BLUE level that is wanted.<br>4. At "on x squared" [իքս քառակուսո՞ւ] row 1 of a table, at "on e to the x" [է-ի իքս աստիճանի՞] row 2, at "on one over x" [մեկ բաժանած իքսի] row 3: the function, the places of the two beads; the middle and the height of the graph there are open. 'x > 0' in rows 1 and 3 only.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. | `2`; `8`; `(2 + 8)/2 = 5`; `√(2·8) = 4`; `x^2`; `e^x`; `1/x`; `x > 0`; `√2`; `√8`; `ln 2`; `ln 8`; `1/2`; `1/8` |
| `means_answer` | On the second one, e to the x. The places are logarithm two and logarithm eight, the middle is logarithm four. The graph is convex, so four is not greater than five. For any positive numbers, too, we take their logarithms. So we get that the geometric mean is not greater than the arithmetic mean. | 1. At "On the second one" [Երկրորդի վրա] the check at row 2; the two open columns are filled in all three rows: the heights 4,5; 4; 3,2.<br>2. At "logarithm two" [լոգարիթմ երկու] the table shrinks to the row of e^x, the graph of e^x with both beads; at "the middle is" [մեջտեղը] the place of the centre and its calculation.<br>3. At "is convex" [ուռուցիկ է] the second derivative; at "four is not greater" [չորսը մեծ չէ] the BLUE 4 under the ORANGE 5.<br>4. At "For any positive numbers" [Ցանկացած դրական թվերի] n equal beads at ln a_i; at "their logarithms" [դրանց լոգարիթմները] the place of the centre, the mean of the logarithms, and the BLUE side worked out: e to this mean is the root of the product.<br>5. At "the geometric mean" [միջին երկրաչափականը] the finished line with both names. | `4,5`; `4`; `3,2`; `(ln 2 + ln 8)/2 = ln 4`; `(e^x)'' = e^x > 0`; `e^{ln 4} = 4 <= 5`; `a_i > 0`; `x_i = ln a_i`; `α_i = 1/n`; `x̄ = (ln a_1 + ... + ln a_n)/n`; `e^x̄ = (a_1·...·a_n)^{1/n}`; `(a_1·...·a_n)^{1/n} <= (a_1 + ... + a_n)/n` |
| `task_ask` | The last problem. The angles of a triangle are positive, their sum is one hundred and eighty degrees. What is the most that the sum of the sines of the three angles can be? Choose the function, put the beads on, and check on which side of the graph the centre is. Pause the video and solve. | 1. At "The angles of a triangle" [Եռանկյան անկյունները] a triangle with A, B, C, no equal sides and no right angle; both conditions.<br>2. At "What is the most" [Ամենաշատը որքա՞ն] the sum with a question mark, under it the table of sines.<br>3. At "Choose the function" [Ընտրեք ֆունկցիան] three empty lines: 'function', 'beads', 'side'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring: 8 s of thinking time. **No graph of the sine.** | `A, B, C > 0`; `A + B + C = 180°`; `sin A + sin B + sin C <= ?`; `sin 30° = 1/2`; `sin 45° = √2/2`; `sin 60° = √3/2`; `sin 90° = 1` |
| `task_answer` | Three times sine of sixty degrees. Let us put three equal beads on the graph of the sine. The sum of the angles does not change, so the place of the centre is always sixty degrees. Here the second derivative is negative, the function is concave, and the centre is not above the graph. And the three beads of an equilateral triangle gather in one point, and the sum reaches this value. | 1. At "Three times sine" [Երեք անգամ սինուս] the answer in place of the question mark.<br>2. At "Let us put three" [Սինուսի գրաֆիկի վրա] the arch of the sine with three beads at A, B, C, the triangle small beside it; line 'function'.<br>3. At "does not change" [չի փոխվում] **one move of about 5 s:** the triangle changes, the beads run along the arch, the centre goes only up and down on the vertical line at 60°; line 'beads'.<br>4. At "the second derivative is negative" [երկրորդ ածանցյալը բացասական] the sign; at "is not above the graph" [գրաֆիկից վեր չէ] the inequality for the centre, ORANGE ≤ BLUE, line 'side', and the bound for the sum.<br>5. At "of an equilateral triangle" [հավասարակողմ եռանկյան] the beads run together at 60°, the triangle becomes equilateral, the centre rises to the arch; the sum of its sines runs along. **Hold 1 s** on it. | `3 sin 60° = 3√3/2 ≈ 2,598`; `x̄ = (A + B + C)/3 = 60°`; `(sin x)'' = -sin x < 0`; `0 < x < π`; `(sin A + sin B + sin C)/3 <= sin 60°`; `A = B = C = 60°` |
| `takeaway` | Let us sum up. The centre of beads put on the graph of a convex function is not below the graph: the line under the centre holds it. For a concave one the inequality turns round. We tell the two cases apart by the sign of the second derivative, if it exists. What is left is to choose the function, the places and the weights. | The takeaway card (below), the conditions for all lines in its heading from the first frame; each line appears when it is named.<br>1. At "The centre of beads" [Ուռուցիկ ֆունկցիայի գրաֆիկի] line 1 with the small picture; at "the line under the centre" [կենտրոնի տակի ուղիղը] the line in the picture pulses.<br>2. At "For a concave one" [Գոգավորի դեպքում] line 2 with the turned picture.<br>3. At "the sign of the second" [երկրորդ ածանցյալի նշանով] line 3 under its own condition: f twice differentiable on X.<br>4. At "What is left" [Մնում է ընտրել] line 4. | `α_i > 0`; `α_1 + ... + α_n = 1`; `f(x̄) <= ȳ`; `f(x̄) >= ȳ`; `x̄ = Σα_i x_i`; `ȳ = Σα_i f(x_i)`; `f'' >= 0`; `f'' <= 0` |
| `closing` | A question to think about at home, write the answer in the comments. In the last problem the centre came to lie on the graph when the beads gathered in one point. And if they are at three different places and the function is convex, can the centre be on the graph again? What must this graph look like? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card shrinks to the left and **stays there, readable, to the last frame**.<br>2. At "In the last problem" [Վերջին խնդրում] small: the last picture of `task_answer`, then it goes.<br>3. At "at three different places" [երեք տարբեր տեղերում] only three places x₁, x₂, x₃ on an axis, above them 'f ?'. **No graph, and no beads in a row:** three beads at one height would already show a straight piece.<br>4. At "can the centre be" [կարո՞ղ է կենտրոնը] the first question, at "What must this graph" [Ի՞նչ տեսք] the second; 'write the answer in the comments' and the credit line. **Hold 2 s**, nothing moves. | none |

## The stops

Seconds: from the end of the last pause (for the first one from the beginning) to the end of the voice of this beat, at 710
characters a minute. "Used": where the answer is needed next.

**The pause itself, the same in all videos of the series:** the pause sign comes with the words «Դադար տվեք», the ring starts after the
last syllable and runs the full length of the table. During it nothing moves but the ring, and everything the task needs is on the screen.

<!-- stops:ma_convex -->
| stop | beat | seconds since the last | pause (s) | what the student does | likely wrong answers, why they are tempting, why they are wrong | used |
|------|------|------|------|------|------|------|
| 1, predict | `predict_ask` | 36 | 6 | predicts whether the centre can fall below the wire | 1: "a heavy low bead pulls the centre down"; it does, but the centre stays 18/(w + 2) above this bead for every weight w (`centre`). 2: "surely some places do it"; this wire allows none (`line_answer`), a wire bent the other way does (`break_answer`) | `predict_answer` at once, as an example and not as a proof; the proof is the thread up to `line_answer` |
| 2, compute | `compute_ask` | 61 | 8 | two means with weights: 12/4 and 48/4; who is quick, also the height of the graph there | (2; 8): the middle, the weights forgotten. (1; 4): the weights exchanged, the centre next to the light bead. (3; 9): the height computed as f(3), "the centre is on the graph like the beads" | `chord` starts from this centre and passes the wrong answer (2; 8) with equal weights |
| 3, find the proof | `line_ask` | 106 | 7 | compares the three lines with the graph at the place of the centre | 1: "the lowest, a floor for everything"; it proves ȳ ≥ 0, and the graph is at 1 there. 3: "it touches at the nearest bead on the right, and beads are what counts"; it also gives only ȳ ≥ 0. All three: true lines, but only one reaches the graph under the centre | `line_answer`: the same line then rolls with the centre |
| 4, break the condition | `break_ask` | 70 | 8 | finds two places on x³ | two positive places, e.g. 1 and 2: the graph is convex there, the centre is above. -1 and 1: the centre is exactly on the graph, not below. "Impossible": forgets that the inequality has a condition | `break_answer` tests the student's own pair by a + b < 0; the left half leads to f'' |
| 5, choose the function | `means_ask` | 83 | 8 | decides which function turns the mean of two places into the root of a product; the places are given, the middle and the height there are open | x²: "a root belongs to a square"; the places are √2 and √8, their middle gives 4,5. 1/x: "the product is hidden in the denominator"; it gives 3,2 | `means_answer`; the same choice is the first step of the final task |
| 6, final task | `task_ask` | 44 | 8 | fills three lines: the function (sine), the beads (equal, centre at 60°), the side (concave, so not above) | 3: "each sine is at most 1"; that needs three right angles. 1 + √2: "one angle of 90°, its sine is the greatest"; the other two pay for it. "At least 3 sin 60°": Jensen written down without looking at the side | `task_answer`, the takeaway (the sign turns round) |

`closing` asks a seventh question, without an answer.

## Takeaway card

Heading, for all lines: X an open interval, all xᵢ in X, αᵢ > 0, α₁ + ... + αₙ = 1; x̄ = Σαᵢxᵢ, ȳ = Σαᵢf(xᵢ).

1. f convex on X: f(x̄) ≤ ȳ (small picture with the line under the graph at x̄, left side BLUE, right side ORANGE);
2. f concave on X: f(x̄) ≥ ȳ (the picture turned);
3. if f is twice differentiable on X: f'' ≥ 0 ⟺ convex, f'' ≤ 0 ⟺ concave;
4. to prove an inequality choose: the function, the places, the weights.

Text size at least 22 on the full card; on the last frame it stays beside the open question, small but readable (effective size at least 20).

## Final task (`task_ask`, `task_answer`)

A, B, C > 0, A + B + C = 180°. Three equal beads at A, B, C on the graph of sin x, 0 < x < π. The place of the centre is (A + B + C)/3 = 60° for every triangle. There
(sin x)'' = -sin x < 0, so the sine is concave and the centre is not above the graph: (sin A + sin B + sin C)/3 ≤ sin 60°. Therefore the sum is at most
3√3/2 ≈ 2,598, and the equilateral triangle reaches it. With 90°, 45°, 45° it is 1 + √2 ≈ 2,414 (not in the video).

New against the examples before it: the student chooses the function alone, sees that the sum of the angles fixes the place of the centre, and has to see
that the case is the concave one. The rule for concave functions with its reason (-f is convex) stands in `concave`, two minutes earlier.

## Closing question (not answered in the video)

For us: yes. For positive weights the centre is on the graph of a convex f exactly when f is linear on the segment from the leftmost to the rightmost bead (if the beads
are not all in one place). Neither the voice nor the screen says or shows it: **no graph with a straight piece anywhere in the video**, no modulus as an example of a corner,
no graph in `closing`.

The final task shows the other case, all beads in one point. It cannot be avoided, because the maximum has to be reached; so the question starts from it
and asks for the rest.

## Rigour, for the build

- **The proof of the video.** (1) f'' ≥ 0 on X, so f' does not decrease. For x ≠ x̄ Lagrange's theorem gives c between them with f(x) = f(x̄) + f'(c)(x - x̄).
  If x > x̄, then f'(c) ≥ f'(x̄); if x < x̄, then f'(c) ≤ f'(x̄) and x - x̄ < 0. In both cases f(x) ≥ f(x̄) + f'(x̄)(x - x̄) = ℓ(x). (2) ℓ is linear and the
  shares add up to 1, so ȳ - ℓ(x̄) = Σα(f(xᵢ) - ℓ(xᵢ)) ≥ 0, and ℓ(x̄) = f(x̄). With two beads this is the definition (8.1), so f'' ≥ 0 gives "convex", too. For all
  functions of the video (x², e^x, 1/x for x > 0, -sin x) the proof is complete. For a convex function without a derivative the line comes from theorem 8.4′; the video
  points to the book for it. The other direction (convex gives f'' ≥ 0) is the corollary of theorem 8.3 and stands on the screen as ⟺ only.
- **Why "open interval":** at an end point of a closed interval the line need not exist (-√x at 0). If x̄ is an end point, all beads are there and nothing has to be proved, so
  Jensen's inequality holds on any interval, as in theorem 8.5. The card says "open" because the reason in line 2 needs it.
- **`many`:** shares in percent, in this order: 25, 25, 25, 25; then 5, 5, 10, 80; then 80, 10, 5, 5; then 1, 49, 49, 1; then 2, 90, 4, 4; then 25, 25, 25, 25; straight lines
  between them, slow at the corners. The centre passes (3,3; 13,4), (-1,3; 4,2), (1; 2,16), (0,2; 0,88); the graph there is 10,89; 1,69; 1; 0,04. The
  smallest gap of the walk on straight lines is 0,84 or 0,27 units on the screen (0,80 on the smooth way of the scene), so dot and glow stay clear of the graph. No share is ever 0.
- **`line_answer`:** the shares 25, 25, 25, 25; then 5, 5, 10, 80; then 80, 10, 5, 5; then 25, 25, 25, 25. The tangent at x̄ is 2x̄x - x̄².
- **`line_ask`:** lines 1 and 3 cross exactly on the guide, at (1; 0). That is the picture of "not enough": both leave the centre room down to 0, but the graph is at 1.
- **"Not below the line" is a statement about vertical differences,** measured at the same x. All arrows are vertical. While the tangent rolls, an arrow is drawn only if
  both of its ends are inside the plot (at x̄ = 3,3 the tangent is at -24,09 over the left bead).
- **`break_answer`:** the test a + b < 0 is exact for equal weights and a ≠ b, from the identity in the last column. For a + b = 0 the centre lies on the graph.
- **`second`:** c is not marked as a fixed point; it depends on x. Right of x̄: f'(c) - f'(x̄) ≥ 0 and x - x̄ > 0; left of it: f'(c) - f'(x̄) ≤ 0 and x - x̄ < 0; the product is
  not negative in both cases.
- **`concave`:** -f is convex, so -f(x̄) ≤ Σα(-f(xᵢ)) = -ȳ, that is f(x̄) ≥ ȳ. x³ has 6x ≤ 0 for x ≤ 0, so it is concave there.
- **`jensen`:** x̄ lies between the smallest and the greatest xᵢ, so it is in X too, and the line exists there.
- **`means_answer`:** with x > 0 every height has one place on each graph: √2 and √8, ln 2 and ln 8, 1/2 and 1/8. x² then gives ((√a + √b)/2)² ≤ (a + b)/2, 1/x gives the harmonic
  mean. (ln 2 + ln 8)/2 = (ln 16)/2 = ln 4.
- **Degrees and radians:** the derivative of the sine is taken in radians, so the condition is 0 < x < π; the ticks of the plot say 0°, 60°, 90°, 180°.
- **For the site page, not for the video:** for x² the gap ȳ - x̄² is Σα(xᵢ - x̄)², the variance of the places. That is why it is never negative, and it is the fact D ≥ 0 of the
  probability course.

## Notes for the build

- One helper: beads (function, places, weights) → centre, guides, track, tangent; everything follows one vector of weights.
- Bead radius 0,155 · w^(1/5) units (w = 4α when shares are shown): 0,16 for weight 1, 0,19 for 3, 0,25 for 10. The number beside the bead is the exact value, the
  size only shows more or less. The centre is drawn on top of the beads.
- `predict_answer`: at w = 10 the centre is at height 2,5, that is 1,5 above the bead, about 0,48 units on the screen: dot and bead do not touch (with 16 they did).
- `chord`: λ from 3/4 to 1/2 between "The centre slides" and "half of the weight" (about 5 s), then to 0,05 before "The segment that joins" (about 4 s), in one
  move without a stop.
- `line_ask`: the first line, under all beads and not a tangent, is y = x/4 - 1. The three tangents are cut at the lower edge of the plot, at height -2.
- Shares are shown as whole percent, quantised; during a walk the four numbers are rounded so that they add up to 100.
- Two emblems, always the picture with the word: chord over graph with 'convex' (`convex`, `break_answer`, `second`, `takeaway`), chord under graph with 'concave'
  (from `concave` on).
- `task_answer`: triangles 30°, 40°, 110° (the first), then 20°, 70°, 90°, then 35°, 50°, 95°, then 60°, 60°, 60°. During the last move the sum of the sines runs along with
  three decimals and ≈, and stops at 2,598.

## Words on screen (Armenian)

| where | text |
|-------|------|
| title | Ուլունքներ մետաղալարի վրա |
| `predict_ask` | Կարո՞ղ է կենտրոնը մետաղալարից ներքև ընկնել / 1. այո, եթե ամենացածր ուլունքը շատ ծանր է / 2. այո, եթե տեղերը հարմար ընտրենք / 3. ոչ, երբեք / Դադար տվեք և ընտրեք |
| `centre` | տեղը / բարձրությունը |
| `compute_ask` | Գտեք կենտրոնը / Դադար տվեք և հաշվեք |
| `chord` | λ՝ աջ ուլունքի բաժինը / լար |
| `convex` | f-ն ուռուցիկ է X միջակայքում, եթե ցանկացած x, y ∈ X կետերի համար / ուռուցիկ |
| `many` | բաժինները |
| `line_ask` | ℓ՝ ուղիղ / Ո՞րն է ապացուցում, որ կենտրոնը գրաֆիկից ներքև չէ / Դադար տվեք և ընտրեք |
| `line_answer` | ճիշտ է, բայց բավական չէ / շոշափող |
| `jensen` | Յենսենի անհավասարություն / f-ն ուռուցիկ է X բաց միջակայքում / թեորեմ 8.4′, ապացույցը՝ Մուսոյանի գրքում |
| `break_ask` | Կենտրոնը՝ գրաֆիկից ներքև / Դադար տվեք և գտեք |
| `break_answer` | Ձեր զույգը ճիշտ է, եթե |
| `second` | c-ն x̄-ի և x-ի միջև է / Երկու անգամ դիֆերենցելի ֆունկցիա՝ ուռուցիկ ⟺ |
| `means_ask` | Ո՞ր գրաֆիկի վրա / Դադար տվեք և ընտրեք |
| `means_answer` | միջին երկրաչափական ≤ միջին թվաբանական |
| `task_ask` | Վերջին խնդիրը / ֆունկցիան / տեղերն ու կշիռները / կողմը / Դադար տվեք և լուծեք |
| `task_answer` | գոգավոր / -f-ն ուռուցիկ է, ուրեմն նշանը շրջվում է / հավասարակողմ |
| takeaway card | f-ն ուռուցիկ է X բաց միջակայքում / Կենտրոնը գրաֆիկից ներքև չէ / Կենտրոնի տակ՝ ուղիղ, որը գրաֆիկից վեր չի բարձրանում / ուռուցիկ ⟺ / գոգավոր ⟺ / Ընտրեք՝ ֆունկցիան, տեղերը, կշիռները |
| closing card | Մի հարց տանը մտածելու համար / Երեք տարբեր տեղ, ուռուցիկ ֆունկցիա. կարո՞ղ է կենտրոնը գրաֆիկի վրա լինել / Ի՞նչ տեսք պետք է ունենա գրաֆիկը / Պատասխանը գրեք մեկնաբանություններում / Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1 |

## Wordings for the owner

Used in the script first, then the alternative. None of them is decided.

| # | used | alternative | why it is a question |
|---|------|-------------|----------------------|
| 1 | ծանրության կենտրոն | զանգվածների կենտրոն | not in the glossary; the same choice as in `ma_harmonic`, so that the series has one term |
| 2 | մետաղալար (the wire) | լար | «լար» is the chord in the same video, so the wire has the longer word |
| 3 | ուռուցիկ, with the small print «այլ գրքերում այս բառը կարող է հակառակը նշանակել» | without it | the book and the glossary say «ուռուցիկ» for f'' ≥ 0; the note is only on the screen |
| 4 | կենտրոնի տեղը, բարձրությունը | աբսցիսը, օրդինատը | plain words for x and y; «տեղ» is said about 20 times |
| 5 | վերցնում ենք տեղերի կշռավորված միջինը։ Այդ կետում ֆունկցիայի արժեքը մեծ չէ արժեքների միջինից | ֆունկցիայի արժեքը միջինում մեծ չէ արժեքների միջինից | the sentence to remember of the whole video; the short form can be heard as "on average" |
| 6 | շոշափողը գլորվում է գրաֆիկի տակով | շոշափողը շարժվում է գրաֆիկի տակով | a picture; "rolls" says that the touching point moves, too |
| 7 | ամեն ինչ շրջվում է, անհավասարությունը շրջվում է | անհավասարության նշանը փոխվում է հակառակի | short for the voice |
| 8 | երեք անգամ սինուս վաթսուն աստիճան | սինուս վաթսուն աստիճանի եռապատիկը | read like «լոգարիթմ երկու» (A99) |

## Length

22 beats, 5582 characters, 8:51 with 52 s of pauses and holds and 7.7 s after the beats. That is 45 s in the six stops, 7 s of holds (`many` 1, `line_answer` 2, `second` 1, `task_answer` 1, `closing`
2) and 0,35 s after every beat, all on top of the voice at 710 characters a minute. Nine minutes are reached at 697 characters a minute.

If the voiced cut runs over, the next things to go: the last sentence of `centre` (the general line says it on the screen), then in `predict_answer` "that is why the first option sounds
convincing", then the last sentence of `convex`.

**Cut from version 1:** the second move of `predict_answer` (beads at other places), the warning about the word «ուռուցիկ» in the voice (now small print), "the other two graphs give true
inequalities as well" with its three small graphs (the numbers stand in the table), the right triangle in `task_answer`, the sentence about x³ at the end of `second`.

## Changes against the brief

1. **Six stops instead of four.** New: stop 3, "which line proves it?", because the line under the graph is the idea of the video and the brief only shows it; stop 5, "which function gives the
   root of a product?", because choosing the function is what the student should learn, and the final task needs it.
2. **Stop 1 asks "can it fall below?"** with a reason in every option. "Above, on it, below or does it depend?" is answered by looking at the bowl.
3. **Stop 2 has the weights exchanged:** 1 at 0 and 3 at 4, centre (3; 12) against 9, instead of (1; 4) against 1. The place 1 stands on the screen in `centre`, just before this stop, and it is the
   place of the centre in `line_ask`. The gap is 3 in both versions.
4. **x³ with -2 and 0 instead of -1 and 0:** whole numbers (-4 against -1), and a gap of 3 instead of 3/8, which would be 0,13 units on the screen. The test a + b < 0 is new, so that every
   student can check their own pair.
5. **The means compare three functions:** with the same heights 2 and 8 the graph of x² gives 4,5, that of 1/x gives 3,2 (in the table of the stop). The general line is the book's (8.8) for n numbers.
6. **The closing question asks for the second half only.** "When is the centre exactly on the graph?" would be half answered by the final task, where all beads meet in one point.
7. **Why f'' ≥ 0 is enough** is proved with Lagrange's theorem, and the concave case with -f, before the final task; so the proof of the video is complete for every function in it.
8. **The conditions say "open interval",** see "Rigour".

**Left out for length:** the induction of the book (two beads replaced by one at their centre), convex functions with a corner (they would also give the closing question away), the
variance, Hoelder's inequality (8.9).
