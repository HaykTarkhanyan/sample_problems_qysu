# How many ways lead to a point (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_two_vars.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-24 from `BRIEF.md`; version 2 (same day) applies the Codex review, see `reviews/2026-12-24_codex_script.md` for what was
done with each finding. `check_numbers.py` recomputes everything in the last column, looks up every anchor in both languages
and measures the stops, the holds, the big moves and the length. In this file abs(h) stands for the modulus, because a bar
would break the table; on screen it is the usual two bars.

**Working title:** «Քանի՞ ճանապարհ է տանում դեպի կետը» (How many ways lead to the point?), second line «Երկու փոփոխականի
ֆունկցիայի սահմանը» (the limit of a function of two variables). Musoyan 7.2.2, 7.2.5, 7.3.5; the first function is his.

**After the video the student can:**

1. show that a limit does not exist: find two ways that lead to different numbers;
2. say why checking all lines never proves a limit, and name a function that shows it;
3. prove a limit with one bound by the distance from the point, delta = eps;
4. decide which of the two methods a given function needs.

**The question of the video:** how can one check endlessly many ways? The answer comes in two halves. To refute, two ways are
enough. To prove, one does not walk at all, one bounds.

## Colours

As in the two published limits videos: the **eps layer is ORANGE** (thin see-through boundaries, ORANGE arrows of length eps), the
**surface, delta and its disc are BLUE.** The one who walks, his way and the turning line are **INK with a soft glow.** RED only
for what breaks a claim: parts of the surface outside the layer, a point the layer cannot hold, and the parabola's way from
`parabola` on. INK without glow: formulas, the number A, the distance r, checks and crosses. MUTED: floor, axes, posts and
the two cones (scaffolding, like the axes).

## Fixed places on the screen

- **Left:** the picture, one `Space`, origin of the plane at about (-2,7; -0,4), floor disc of radius 1,25.
- **Right, top:** the function, with 'Example 1', 'Example 2', 'Example 3'.
- **Right, middle: the table of ways**, two columns, 'way' and 'height'. Every way that has been walked leaves one row. It is
  the memory of the video: the student sees the zeros pile up and then the one number that is different.
- **Right, middle:** the live number 'height 0,43' while the line turns (the table is away then).
- **Right column, low: the pause sign with its ring** on the right of it, the same place at every stop and the same look as
  in the skew lines video (all five analysis videos share it).
- **Bottom line:** one short caption, usually empty. Question cards cover the right side only; the picture stays.

## Camera

Three positions of `View`, and between M and S only phi moves (the eye sinks to the floor), so nothing seems to turn:

| name | phi, theta | used for |
|------|-----------|----------|
| T | 0, -90, persp 0 | from above: ways in the plane |
| M | 56, -68 | everything else |
| S | 86, -68 | from the side: is it in the layer, is it between the cones? |

Two moves in the whole video, each 2,5 s, none while a number is read: T to M in `definition`, M to S in `cones`. `no_limit` is a
second picture of the same two ways (it dissolves in and out): seen from the side, with heights drawn 2,3 times taller, because
the layer is only 1/5 thick. It has its own axis of heights with the marks 0, 1/5, 2/5, and the scale does not change in the
beat. The task starts with a cut to two small pictures in M.
Checked with a throwaway numpy projection of the four surfaces (same formulas as `View`): in M the ridge of the second
surface, the parabola on it and slanted lines are all visible; in S the surfaces and the cones read as profiles.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below). **hold n s** is silence
after the last word of the beat; every hold is counted in the length. At a stop the pause sign comes with its words, **the ring
starts after the last syllable and runs for the full pause,** and the card stands still until it is empty.

<!-- beats:ma_two_vars -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | In how many ways can one approach a point? On the number line a point has two sides, left and right. But in the plane there are endlessly many ways: straight, curved, spiral. For the limit of a function of two variables all of them must lead to the same number. But how can we check endlessly many ways? | Camera T.<br>1. At "approach a point" [մոտենալ կետին] a small ring in the middle of the picture, a number line through it.<br>2. At "left and right" [ձախ և աջ] an INK dot comes in from the left and one from the right; together their trails cover the whole piece of the line around the ring.<br>3. At "in the plane" [հարթության վրա] the line becomes the x axis: the y axis and the floor disc fade in, nothing tilts.<br>4. At "straight" [ուղիղ] a dot comes in along a slanted line, at "curved" [կոր] one along a curve, at "spiral" [պարուրաձև] one along a spiral. These three and no more.<br>5. At "the same number" [նույն թվին] the trails pulse towards the ring, the label `A` beside it.<br>6. At "how can we check" [ինչպե՞ս ստուգել] the caption 'How to check endlessly many ways?'. **hold 0,5 s** | none |
| `definition` | Let us draw the value of a function at a point as a height, and a surface comes out. The game is the same as with one variable. You choose a positive epsilon, a layer around the number A. Our step is to find a positive delta, the radius of a disc around the point. Over the disc the surface must lie in the layer, only the centre is not looked at. If such a delta exists for any epsilon, then the number A is the limit. | 1. At "the value of a function" [Ֆունկցիայի արժեքը] the ways fade, **camera T to M**; a dot P on the floor and a thin post growing up from it, more posts at "as a height" [որպես բարձրություն] with the word 'height'.<br>2. At "a surface comes out" [կստացվի մակերևույթ] the tops join to a BLUE net, a gently sloping sheet with a small hole over the point P₀; right, small and MUTED, the setup of the book: `f: E → ℝ`, `P₀ ∈ E'`.<br>3. At "a positive epsilon" [դրական էպսիլոն] the ORANGE layer between `A - ε` and `A + ε`, two arrows of length ε from `A` on the height axis; right `∀ε > 0`.<br>4. At "a positive delta" [դրական դելտա] a BLUE disc on the floor, too large on purpose; at "the radius of a disc" [շրջանի շառավիղը] its radius is drawn and named δ; `∃δ > 0` is added.<br>5. At "the surface must lie" [մակերևույթը պետք է] the pieces over the disc that stick out of the layer turn RED; the disc shrinks until no RED is left.<br>6. At "only the centre" [միայն կենտրոնը] the centre is a hollow ring; the implication is written as one line: `P ∈ E, 0 < abs(P - P₀) < δ ⇒ abs(f(P) - A) < ε`.<br>7. At "for any epsilon" [ցանկացած էպսիլոնի] the layer gets half as thick **while the disc stays:** the point (0,4; 0) of the disc has its height outside, RED with a glow; then the disc shrinks until it fits again.<br>8. At "is the limit" [սահմանն է] `lim f = A`, P → P₀ under it. | the sheet is `u = 1/2 + 3x/10 + y²/5` (not written on screen); for `ε = 1/5` the disc `δ = 1 fails`, `δ = 1/2 fits`; for `ε = 1/10` the disc `δ = 1/2 fails` at `(0,4; 0): 0,12 above A`, `δ = 1/4 fits` |
| `every_way` | Any way that approaches the point is, from some moment on, inside the disc. So if the limit exists, any way leads to exactly this number. | 1. At "Any way" [ցանկացած ճանապարհ] the three ways of the hook on the floor, INK, each with its lift on the surface.<br>2. At "inside the disc" [շրջանի ներսում է] the parts inside the disc, without the centre, become thick, below and above.<br>3. At "if the limit exists" [եթե սահմանը գոյություն ունի] the caption 'If the limit exists, every way leads to it'; at "any way leads" [ցանկացած ճանապարհ տանում է] the three dots on the surface run to the hole at height A. | none new |
| `axes` | The first function has the numerator x times y and the denominator x squared plus y squared. At the origin it is not defined. Let us go to the origin along the x axis. There y is zero, so the height is zero all the way. Coming along the y axis it is the same. | 1. At "The first function" [Առաջին ֆունկցիայի] sheet, layer and definition fade, the floor and the axes stay; 'Example 1', the numerator at "x times y" [իքս անգամ իգրեկ], the denominator at "x squared plus y squared" [իքս քառակուսի գումարած].<br>2. At "it is not defined" [որոշված չէ] a hollow ring at the origin. **The surface is not shown: only what has been walked is known.**<br>3. At "along the x axis" [իքսերի առանցքով] the INK dot walks in along the x axis, its way stays.<br>4. At "zero all the way" [ամբողջ ճանապարհին զրո է] the head of the table of ways and its first row.<br>5. At "along the y axis" [Իգրեկների առանցքով] a second dot along the y axis, the second row. | `f = xy/(x² + y²)`; `y = 0: 0`, `x = 0: 0` |
| `predict_ask` | Both ways gave zero. What can be said about the limit? First option: the limit is zero. Second: the limit is either zero or does not exist. Third: the limit can be any number. Pause the video and think. | 1. At "Both ways gave zero" [Երկու ճանապարհով էլ] both rows of the table are framed.<br>2. At "What can be said" [Ի՞նչ կարելի է ասել] the question card; function and table stay above it.<br>3. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | none new |
| `predict_answer` | The second is right. On the number line all nearby points are on those two sides. But in the plane, outside the two axes, unchecked points remain. Still, if the limit exists, it is zero, because the axes lead to zero. | 1. At "The second is right" [Ճիշտ է երկրորդը] a check at b.<br>2. At "all nearby points" [բոլոր մոտ կետերն] a small number line beside option a, both sides of the point covered: nothing is left out.<br>3. At "outside the two axes" [երկու առանցքից դուրս] in the picture the two walked axes, and the four empty quarters of the floor get a '?' each; an INK cross at a.<br>4. At "it is zero" [այն զրո է] the two rows pulse, an INK cross at c. | none new |
| `choose_ask` | Now you find a way that does not lead to zero. Choose a line through the origin that is not an axis, for example y equals two x. Substitute and find the height. Pause the video and compute. | 1. At "you find a way" [դուք գտեք ճանապարհ] the card goes, a new empty row in the table, framed: 'way ?', 'height ≠ 0 ?'.<br>2. At "a line through the origin" [սկզբնակետով անցնող ուղիղ] four faint slanted lines on the floor, `y = kx`, `k ≠ 0`.<br>3. At "y equals two x" [իգրեկը հավասար է երկու իքսի] this line gets its glow and its name; the row reads `y = 2x`, or `y = kx` with your own k.<br>4. At "Substitute" [Տեղադրեք] the function with empty places for y.<br>5. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **7 s**. | `y = 2x` |
| `choose_answer` | In our example the height is two fifths. The numerator is two x squared, the denominator five x squared, and x squared cancels. Yes, the numerator goes to zero, but so does the denominator. If you chose another line, check your number with this formula: it is not zero either. Along each line the height is constant. | 1. At "two fifths" [երկու հինգերորդ] the number in the row; in the picture the line rises to its height and stays there, horizontal, on both sides of the hole.<br>2. At "two x squared" [երկու իքս քառակուսի] the numerator, at "five x squared" [հինգ իքս քառակուսի] the denominator with the sum above it; at "x squared cancels" [իքսի քառակուսին կրճատվում է] both x² are struck out, beside them `x ≠ 0`.<br>3. At "so does the denominator" [հայտարարը՝ նույնպես] two small bars that shrink together, their ratio stays.<br>4. At "check your number" [ձեր թիվը ստուգեք] the general row, at "it is not zero either" [այն էլ զրո չէ] `≠ 0` behind it.<br>5. At "Along each line" [Ամեն ուղղի երկայնքով] the dot walks along the raised line, the height does not change. **hold 1 s** (the student compares) | `x² + 4x² = 5x²`, `2x²/(5x²) = 2/5`; `y = kx: k/(1 + k²)`, `k ≠ 0: k/(1 + k²) ≠ 0` |
| `no_limit` | So two ways lead to different numbers, to zero and to two fifths. Take epsilon one tenth: the layer is one fifth wide. In any disc there are points of height zero and of height two fifths. Whatever number A we choose, the two do not fit into the layer together. The limit does not exist. Remember: two ways were enough. | 1. At "two ways lead" [երկու ճանապարհ տանում են] the picture dissolves into the side view with taller heights, the axis with 0, 1/5, 2/5 and the names y = 0 and y = 2x at the two lines; the rows y = 0 and y = 2x are framed at "to zero" [զրոյի] and "to two fifths" [երկու հինգերորդի], the two horizontal lines stand at their heights.<br>2. At "epsilon one tenth" [էպսիլոնը մեկ տասներորդ] the ORANGE layer around A = 0; small under it, for everybody who chose another line with the number c: `ε = abs(c)/4`. At "one fifth wide" [լայնությունը մեկ հինգերորդ է] its width as an arrow.<br>3. At "In any disc" [Ցանկացած շրջանի մեջ] a BLUE disc of radius δ shrinks from 1 to 0,2; on each of the two ways a point at the distance δ/2 goes with it, one always at height 0, the other always at 2/5; the gap between them as an arrow.<br>4. At "Whatever number A" [Ինչ Ա թիվ էլ] the layer slides up to 2/5 (the lower point is outside, RED), then back to the middle; when the voice says "do not fit" [չեն տեղավորվում] it stands there, both points outside and RED.<br>5. At "The limit does not exist" [Սահմանը գոյություն չունի] the verdict under the function.<br>6. At "two ways were enough" [բավական էր երկու ճանապարհ] the caption 'Two ways that lead to different numbers are enough'. | `ε = 1/10`, `2ε = 1/5`, `2/5 - 0 = 2/5`, `2/5 > 1/5`; `y = 0: 0`, `y = 2x: 2/5`; `ε = abs(c)/4` |
| `turn` | Now let us turn the line about the origin. We start from the x axis, where the height is zero. The line is always horizontal, but it rises and falls. It is highest when y equals x: one half. On the y axis it is zero again, then it goes down to minus one half. The trace of the line is the surface of our function: the direction decides everything. | **The high point.** Layer, disc and table move aside, right only the live number 'height'.<br>1. At "let us turn the line" [պտտենք ուղիղը] back to the picture in which heights are true; an arc arrow on the floor. Nothing turns yet.<br>2. At "We start from the x axis" [Սկսենք իքսերի առանցքից] the line lies on the x axis, both halves, a hole in the middle; the number is 0. It is still at rest.<br>3. At "The line is always" [Ուղիղը միշտ] it starts to turn; both halves have the same height, and at every moment the BLUE net behind it is exactly where the line has been. A post at each end.<br>4. At "when y equals x" [երբ իգրեկը հավասար է իքսի] it reaches 45° and stands still for a moment at 1/2.<br>5. At "On the y axis" [Իգրեկների առանցքի վրա] it passes 90° at height 0 (with the word "zero"), at "minus one half" [մինուս մեկ երկրորդ] it reaches 135°, again a short stand.<br>6. At "The trace of the line" [Ուղղի թողած հետքը] it goes on to 180° and lies on the x axis again: half a turn of the whole line has drawn the whole surface.<br>7. At "the direction decides" [ամեն ինչ որոշում է ուղղությունը] the line fades, the net glows once, right the formula for every line. **hold 1,5 s** | `t = 0°: 0`, `t = 45°: 1/2`, `t = 90°: 0`, `t = 135°: -1/2`, `t = 180°: 0`; `y = kx: f = k/(1 + k²)` |
| `lines` | The second function has the numerator x squared times y and the denominator x to the fourth plus y squared. On the axes it is zero. On the other lines, after cancelling, the numerator goes to zero, the denominator does not, so they too lead to zero. | The camera rests in M.<br>1. At "The second function" [Երկրորդ ֆունկցիայի] the surface fades; 'Example 2', a new empty table; numerator at "x squared times y" [իքս քառակուսի անգամ իգրեկ], denominator at "x to the fourth" [իքսի չորրորդ աստիճան].<br>2. At "On the axes" [Առանցքների վրա] two dots walk in, the two rows with 0.<br>3. At "after cancelling" [կրճատելուց հետո] the row y = kx, 'k ≠ 0 fixed', with the **reduced** fraction; at "the numerator goes to zero" [համարիչը ձգտում է զրոյի] → 0 over its numerator, at "the denominator does not" [հայտարարը՝ ոչ] its denominator is framed: → k² > 0.<br>4. At "they too lead to zero" [դրանք էլ են տանում զրոյի] three dots come in on the lines y = x, y = x/2, y = -x, their lifts end at 0. **No surface yet,** it would give the ridge away. | `g = x²y/(x⁴ + y²)`; `y = 0: 0`, `x = 0: 0`; `y = kx: kx/(x² + k²) → 0`, `x² + k² → k² > 0` |
| `slip_ask` | Here is an argument: all lines lead to zero, so the limit is zero. Do you agree? First option: yes. Second: no, one line has not been checked. Third: no, lines are not enough. Pause the video and think. | 1. At "Here is an argument" [Ահա մի դատողություն] the argument in quotation marks above the picture; function and table stay.<br>2. At "Do you agree" [Համաձա՞յն եք] the question card.<br>3. At "First option" [Առաջին տարբերակ] a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | none new |
| `slip_answer` | The third is right. The y axis has been checked too. But one can also approach the point along a curve. Take the parabola on which y equals x squared. There the two terms of the denominator are equal. What is the height on the parabola? Pause the video and compute. | 1. At "The third is right" [Ճիշտ է երրորդը] a check at c.<br>2. At "The y axis" [Իգրեկների առանցքն էլ] the row x = 0 pulses, an INK cross at b.<br>3. At "along a curve" [նաև կորով] the card goes, an INK cross at a; on the floor a curve grows towards the origin between the lines.<br>4. At "y equals x squared" [իգրեկը հավասար է իքսի քառակուսուն] it is the parabola, INK with glow, with its name; a new row in the table with '?'.<br>5. At "are equal" [հավասար են] the two terms of the denominator are framed.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **5 s**. | `y = x²`, `y² = x⁴` |
| `parabola` | One half, and so all the way. The numerator is x to the fourth, the denominator is twice that. So is the limit one half? No. The lines lead to zero, the parabola to one half, so the limit does not exist. | 1. At "One half" [Մեկ երկրորդ] the way rises to height 1/2 and becomes RED, with it its row; at "all the way" [ամբողջ ճանապարհին] the dot walks along it to the hole.<br>2. At "x to the fourth" [իքսի չորրորդ աստիճանն] the numerator, at "twice that" [դրա կրկնապատիկը] the denominator and the result.<br>3. At "is the limit one half" [սահմանը մեկ երկրո՞րդ է] `lim = 1/2 ?`, at "No" [Ոչ] an INK cross on it.<br>4. At "The lines lead to zero" [Ուղիղները տանում են] the row y = kx, at "the parabola to one half" [պարաբոլը՝ մեկ երկրորդի] the row y = x², both framed.<br>5. At "does not exist" [գոյություն չունի] the verdict under the function. | `x⁴/(2x⁴) = 1/2`; `y = x²: 1/2` |
| `crest` | Why did the lines not show this? Any slanted line meets the parabola at one more point, where the height is one half. Let us bring the line closer to the x axis: this point goes to the origin, and the height does not change. Each line on its own leads to zero, but in any disc there are such points. | The camera rests in M.<br>1. At "Why did the lines" [Ինչո՞ւ ուղիղները] the BLUE net fades in under the RED way: the way runs along its ridge.<br>2. At "Any slanted line" [Ցանկացած թեք ուղիղ] the line with k = 0,8 on the floor and its lift, both sides of the origin; at "one more point" [ևս մեկ կետում] the crossing on the floor, a post, and above it an INK dot on the ridge, `(k, k²)`.<br>3. At "bring the line closer" [Ուղիղը մոտեցնենք] k runs from 0,8 to 0,15: the line turns, the crossing slides along the ridge towards the hole; at "the height does not change" [բարձրությունը չի փոխվում] beside it: `k → 0+`, `(k, k²) → (0, 0)`, height 1/2.<br>4. At "Each line on its own" [Ամեն ուղիղ առանձին] the line stops, its lift near the origin pulses at 0.<br>5. At "in any disc" [ցանկացած շրջանի մեջ] a BLUE disc shrinks to 0,12, the crossing runs ahead of it (k down to 0,05) and is always inside. | `g(k, k²) = k⁴/(2k⁴) = 1/2`; `(k, k²) → (0, 0)`; `k = 0,8`, `k = 0,05` |
| `bound_ask` | And how can one prove that a limit exists? The third function has the numerator x squared times y and the denominator x squared plus y squared. The only candidate is zero. Let us take y out: x squared divided by the same denominator is left. How large can this fraction be at most? Pause the video and think. | 1. At "how can one prove" [ինչպե՞ս ապացուցել] the picture fades to floor and axes, the caption of the hook again: 'How to check endlessly many ways?'.<br>2. At "The third function" [Երրորդ ֆունկցիայի] 'Example 3', numerator and denominator as they are named; the BLUE net of the third surface.<br>3. At "The only candidate" [Միակ թեկնածուն] the two rows of the axes with 0, `A = 0 ?` beside them.<br>4. At "take y out" [Իգրեկը դուրս բերենք] y moves in front of the fraction.<br>5. At "How large" [Ամենաշատը որքա՞ն] the fraction is framed, 'at most = ?' beside it.<br>6. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **6 s**. | `h = x²y/(x² + y²)`; `y = 0: 0`, `x = 0: 0`; `h = y · x²/(x² + y²)` |
| `bound_answer` | One. The denominator goes to zero, but the numerator is always a part of it, so the fraction never gets greater than one. So the absolute value of the function is not greater than the absolute value of y. And that is not greater than the distance between the point and the origin: a leg is not greater than the hypotenuse. | 1. At "One" [Մեկ] the 1 in the frame and where it is reached: on the x axis.<br>2. At "a part of it" [դրա մի մասն է] a bar made of two pieces, x² and y², over it a bracket for the whole; the bar shrinks, the piece never becomes longer than the whole.<br>3. At "never gets greater than one" [մեկից մեծ չի լինում] the double inequality of the fraction.<br>4. At "the absolute value of y" [իգրեկի մոդուլից] the first link of the chain.<br>5. At "than the distance" [հեռավորությունից] on the floor a point P with its right triangle, legs abs(x) and abs(y), hypotenuse r in INK; the second link of the chain.<br>6. At "a leg is not greater" [էջը մեծ չէ] the leg abs(y) turns about P onto the hypotenuse and is shorter. | `y = 0, x ≠ 0: x²/(x² + y²) = 1`; `0 ≤ x²/(x² + y²) ≤ 1`; `abs(h) ≤ abs(y) ≤ r` |
| `cones` | From every point let us measure this distance upwards and downwards. Two cones come out, and the whole surface is between them. For any epsilon take delta equal to epsilon. Inside the disc the distance is less than epsilon, so there the surface is in the layer. The limit is zero: one bound is enough for all ways. | 1. At "From every point" [Ամեն կետից] r is measured up and down from P, two INK segments; **camera M to S** starts.<br>2. At "Two cones" [երկու կոն] P and the opposite point go half round the origin; **straight lines from the origin to the moving ends** sweep out the two MUTED cones (up to r = 0,9); at "is between them" [դրանց միջև է] the BLUE net glows once.<br>3. At "For any epsilon" [Ցանկացած էպսիլոնի] the ORANGE layer ε = 0,5, at "delta equal to epsilon" [դելտան վերցնենք հավասար] the disc of the same radius.<br>4. At "Inside the disc" [Շրջանի ներսում] the net over the rim and outside it gets pale, only the part over the open disc stays bright; the line `0 < r < δ = ε ⇒ abs(h) ≤ r < ε`.<br>5. At "The limit is zero" [Սահմանը զրո է] `A = 0` with a check; ε and δ shrink together to 0,2 and the bright part stays inside.<br>6. At "one bound is enough" [մեկ գնահատականը բավական է] three INK dots run in on a line, on the parabola and on a bent way, all between the cones; the caption 'One bound: all ways at once', the answer to the caption of the hook. **hold 0,5 s** | `-r ≤ h ≤ r`; `0 < r < δ = ε ⇒ abs(h) ≤ r < ε`; `ε = 0,5: δ = 0,5`, `ε = 0,2: δ = 0,2` |
| `task_ask` | Now it is your turn. Here are two functions with the same denominator as the third. The numerator of the first is x squared minus y squared, of the second x cubed. Say for each: does the limit exist, and how can one show it, by two ways or by a bound? Pause the video and think. | A cut: two halves, each with a formula above and a small empty floor with axes below (camera M).<br>1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "the same denominator" [նույն հայտարարով] both denominators; at "of the first" [Առաջինի] the left numerator, at "of the second" [երկրորդինը] the right one.<br>3. At "Say for each" [Յուրաքանչյուրի մասին ասեք] under each formula 'Does the limit exist?', at "by two ways" [երկու ճանապարհո՞վ] and "by a bound" [թե՞ գնահատականով] the two names of the methods as two buttons, the same under both formulas.<br>4. At "Pause the video" [Դադար տվեք] the pause sign; after the last word the ring, **8 s**. No surface, no rows. | `p = (x² - y²)/(x² + y²)`, `q = x³/(x² + y²)` |
| `task_answer` | The limit of the first does not exist. Two ways are enough: the x axis leads to one, the y axis to minus one. The limit of the second is zero. Here a bound is needed. The function is x multiplied by the same fraction, which is not greater than one. So the absolute value is not greater than the distance. | 1. At "The limit of the first" [Առաջինի սահմանը] the verdict on the left, at "Two ways are enough" [Բավական է երկու ճանապարհ] the button 'two ways' lights up and the other one goes.<br>2. At "leads to one" [տանում է մեկի] the way along the x axis at height 1, at "to minus one" [մինուս մեկի] the one along the y axis at -1, two rows; the BLUE net fades in behind them.<br>3. At "The limit of the second" [Երկրորդի սահմանը] the left half gets pale; the verdict on the right, the net of q.<br>4. At "a bound is needed" [պետք է գնահատական] the button 'a bound' lights up.<br>5. At "x multiplied" [իքսն է՝ բազմապատկած] x moves in front of the fraction, at "not greater than one" [մեկից մեծ չէ] its bound.<br>6. At "than the distance" [հեռավորությունից] the chain and under it the same last line as for h; the two cones close around the surface. **hold 1 s** | `y = 0: 1`, `x = 0: -1`; `q = x · x²/(x² + y²)`, `abs(q) ≤ abs(x) ≤ r`; `0 < r < δ = ε ⇒ abs(q) ≤ r < ε` |
| `takeaway` | Let us sum up. Two ways lead to different numbers: the limit does not exist. All lines lead to the same number: the limit is not proved yet. Near the point the absolute value of the difference between the function and the number A is not greater than the distance: the limit is A. | The takeaway card, each line with a small picture at its left.<br>1. At "Two ways lead" [Երկու ճանապարհ տանում են] line 1.<br>2. At "All lines lead" [Բոլոր ուղիղները] line 2.<br>3. At "Near the point" [Կետի մոտ] line 3, framed at "the limit is A" [սահմանը Ա թիվն է]. **hold 1 s** | `near the point: abs(f - A) ≤ r` |
| `closing` | A question to think about at home, write the answer in the comments. The numerator is x times y cubed, the denominator x squared plus y to the sixth. All lines lead to zero. Is the limit zero? | 1. At "A question to think about" [Մի հարց տանը] the takeaway card gets smaller and moves to the left, **the RED parabola goes from its small picture** (it belongs to another function); on the right the closing card.<br>2. At "The numerator" [Համարիչը] the numerator, at "the denominator" [հայտարարը] the denominator.<br>3. At "All lines lead" [Բոլոր ուղիղները] two rows of the table.<br>4. At "Is the limit zero" [Արդյո՞ք սահմանը] `lim = 0 ?` and 'Justify your answer'. **hold 2 s**, unanswered. Last frame: the small takeaway card beside the open question, 'write the answer in the comments'. | `xy³/(x² + y⁶)`; `y = kx: → 0`, `x = 0: 0` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses and holds included (`check_numbers.py` prints them). They
are the moment of the last syllable, when the ring starts.

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `predict_ask` | predict | 1:49 | 1:49 | 6 s | decides what two ways with the same number allow one to say |
| 2 | `choose_ask` | choose and compute | 2:29 | 0:34 | 7 s | chooses a line and computes its height |
| 3 | `slip_ask` | find the slip | 4:42 | 2:05 | 6 s | judges "all lines give 0, so the limit is 0" |
| 4 | `slip_answer` | compute | 5:09 | 0:21 | 5 s | computes the height on the parabola |
| 5 | `bound_ask` | estimate | 6:24 | 1:10 | 6 s | finds the largest possible value of x²/(x² + y²) |
| 6 | `task_ask` | final task | 7:42 | 1:11 | 8 s | decides for two functions whether the limit exists and which method shows it |

**What each answer is used for, and the likely wrong answers:**

1. Right: b. **a** is tempting because on the number line the two sides are all nearby points, and two equal one-sided limits do
   prove a limit; the two axes leave most of the nearby points of the plane unchecked. **c** forgets that the limit, if it exists,
   is reached on every way, so also on the axes. Used at once: from now on only one way that does not lead to 0 is needed.
2. y = 2x gives 2/5; every other choice is checked with k/(1 + k²), and none gives 0. Likely wrong: **0** ("the numerator goes to
   0": the denominator does too, equally fast), **2/3** (2x is not squared as a whole: x² + 2x²). Used at once: the proof in
   `no_limit` needs exactly the pair 0 and 2/5. Whoever chose another line has the pair 0 and c with c ≠ 0 and takes
   ε = abs(c)/4; for c = 2/5 that is the 1/10 of the video. Then `turn` shows all choices.
3. Right: c. **a** is tempting because `turn` has just ended with "the direction decides everything". **b** is tempting because
   y = kx really leaves out one line, the y axis; but it was checked separately. Used at once: the search goes on among curves.
4. 1/2. Likely wrong: **0** (carried over from the lines), **1** (the two equal terms of the denominator not added). It overturns
   the argument of stop 3, and the voice asks at once whether the limit is then 1/2 (no: two ways, two numbers).
5. 1, reached on the x axis. Likely wrong: **"as large as you like"** (the denominator goes to 0; but the numerator is a part of
   it), **1/2** (the greatest height of the first example). Used at once: abs(h) ≤ abs(y) ≤ r.
6. p: no limit, two ways. q: limit 0, a bound. Likely wrong: **p has the limit 0** (only y = x and y = -x tried), **neither has
   one** (both are 0/0), **q by ways** ("all lines give 0": right number, no proof, the slip of stop 3). The proofs are not asked
   for in the 8 s; they come in the answer.

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'Along both axes the height is 0. The limit' a) 'is 0' b) 'is 0 or does not exist' c) 'can be any number' |
| `slip_ask` | '«All lines lead to 0, so the limit is 0.» Do you agree?' a) 'yes' b) 'no, one line is not checked' c) 'no, lines are not enough' |
| `task_ask` | under each formula 'Does the limit exist?' and the methods 'two ways' / 'a bound' |

## Takeaway card

1. two ways, different numbers: **no limit** (picture: two horizontal lines at different heights);
2. all lines, the same number: **not proved yet** (picture: lines, and a RED parabola between them; in `closing` only the lines stay);
3. near the point abs(f - A) ≤ r: **the limit is A** (picture: the two cones). Framed.

r is the distance from the point, "near the point" means for all points of the domain in some disc around it, without the
centre. Any other bound that goes to 0 with r would do too; the card keeps the simplest form.

## Final task

p = (x² - y²)/(x² + y²) and q = x³/(x² + y²). Same denominator, both 0/0. The student decides which half of the card each function
needs: two ways for p (1 and -1), a bound for q (x times a fraction not greater than 1).

## Closing question (not answered in the video)

xy³/(x² + y⁶). All lines give 0: on y = kx it is k³x²/(1 + k⁶x⁴), on the y axis 0. The answer is in `BRIEF.md` for us; it is never
shown or said. The parabola y = x² gives 0 here, so repeating stop 4 does not help; what helps is the sentence of
`slip_answer`, "the two terms of the denominator are equal". For the build: the way of the answer must not be among the curves of
the hook, of `every_way`, `cones` or of any small picture.

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook`, `bound_ask` | Ինչպե՞ս ստուգել անվերջ շատ ճանապարհ |
| `definition` | բարձրություն / ցանկացած / գոյություն ունի / եթե / ապա |
| `every_way` | Եթե սահմանը գոյություն ունի, ցանկացած ճանապարհ տանում է դրան |
| examples | Օրինակ 1 / Օրինակ 2 / Օրինակ 3 |
| table of ways | ճանապարհ / բարձրություն |
| question cards | Դադար տվեք և մտածեք / Դադար տվեք և հաշվեք |
| `predict_ask` | Երկու առանցքով էլ ստացանք 0։ Սահմանը՝ / ա) 0 է / բ) 0 է կամ գոյություն չունի / գ) կարող է ցանկացած թիվ լինել |
| `no_limit` | Բավական է երկու ճանապարհ, որոնք տանում են տարբեր թվերի / Ձեր թիվը՝ |
| `turn` | բարձրություն |
| `lines` | ֆիքսված |
| `slip_ask` | «Բոլոր ուղիղները տանում են 0-ի, ուրեմն սահմանը 0 է» / Համաձա՞յն եք / ա) այո / բ) ոչ, մի ուղիղ ստուգված չէ / գ) ոչ, ուղիղները բավական չեն |
| `bound_ask` | ամենաշատը՝ |
| `cones` | Մեկ գնահատական՝ բոլոր ճանապարհները միանգամից |
| verdicts | Սահմանը գոյություն չունի / Սահմանը 0 է |
| task | Ձեր հերթն է / Սահմանը գոյություն ունի՞ / երկու ճանապարհ / գնահատական |
| takeaway card | Երկու ճանապարհ, տարբեր թվեր՝ սահմանը գոյություն չունի / Բոլոր ուղիղները, նույն թիվը՝ սահմանը դեռ ապացուցված չէ / կետի մոտ / սահմանը Ա թիվն է |
| closing card | Մի հարց տանը մտածելու համար / Հիմնավորեք պատասխանը / Պատասխանը գրեք մեկնաբանություններում |

On the card the number is written `A` in a formula; the Armenian letter is only for the voice.

## Notes for the build

- **The net** is drawn by `Picture` in `scenes/ma_two_vars_stage.py`: 24 lines of the net on each side (for g also the slopes
  0,03; 0,05; 0,1; 0,2, because the ridge is narrow near the origin), circles at r = 0,25; 0,5; 0,75; 1; 1,25, the inner end at
  r = 0,06 as the small hole. Net and skin have one colour, so their order among themselves cannot be seen; floor and the two
  faces of the layer are horizontal and the camera is above them, so everything is painted level by level from below. Ways,
  lines and dots are on top and get paler behind a sheet of the surface.
- A walker goes out when he reaches the hole; several glows there would hide it.
- **Heights are true to scale** (unit 2,1 in the plane and upwards) everywhere but in `no_limit`, which has an axis for it. The cones are drawn
  up to r = 0,9.
- `turn`: the whole line turns, not a ray: f(-P) = f(P), so half a turn draws the whole surface and nothing has to be sped up.
  The angle follows the anchors (0° at rest, 45°, 90°, 135°, 180°), one smooth path over several plays as `PathView` does it for
  the camera; the net is drawn from the same angle, never ahead of the line and never flattened.
- The surface of f has no height over the origin: the hole stays visible in every beat, also in the last frame of `turn`.
- `lines` must not show the surface of g, and no dot may stop on the ridge.
- `crest`: half of every slanted line comes to 0 from below, the other half from above. Nothing on screen may suggest that a
  walker has to pass the crossing point.
- `definition`, `no_limit`, `cones`: only the part of the surface over the **open** disc without the centre is claimed to be in
  the layer; what lies over the rim or outside it is pale at that moment.
- `definition`: the axis of heights is needed here for the first time; it is MUTED and gets only A, A - ε, A + ε.

## Length

22 beats, 5797 Armenian characters. At 710 characters a minute 8:09 of voice, 38 s of pauses, 7,5 s of holds: **8:55.** The
breaks between beats are already in the 710; the voiced cut decides.

**Cut against version 1:** the second half turn and its formula in `turn`; the four values k = 1, 3, -1, 1/2 in `choose_answer`; the
bisectors in `task_answer`; the walk down from the ridge in `crest`; the two values on y = x in `lines`; the three dots with
"whichever way we come" in `cones` (they now run under its last sentence); eight of the trails in `hook`; "and delta is again
equal to epsilon" in `task_answer` (written, not said).

The silent draft (12.5 characters a second, 2026-12-24) is 8:49,6 long, pauses and holds included.

If it runs over, the first things to go: "the direction decides everything" in `turn`, then "Remember: two ways were enough" in
`no_limit`.
