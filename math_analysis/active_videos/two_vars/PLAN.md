# How many ways lead to a point (script, version 1)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_two_vars.hy.json`, same keys) and what happens on screen at which words. Written on 2026-12-24
from `BRIEF.md`. `check_numbers.py` recomputes everything in the last column, looks up every anchor in both languages and
measures the stops and the length. In this file abs(h) stands for the modulus, because a bar would break the table; on
screen it is the usual two bars.

**Working title:** «Քանի՞ ճանապարհ է տանում դեպի կետը» (How many ways lead to the point?), second line «Երկու փոփոխականի
ֆունկցիայի սահմանը» (the limit of a function of two variables). Musoyan 7.2.2, 7.2.5, 7.3.5; the first function is his.

**After the video the student can:**

1. show that a limit does not exist: find two ways that lead to different numbers;
2. say why checking all lines never proves a limit, and name a function that shows it;
3. prove a limit with one bound by the distance from the point, delta = eps.

**The question of the video:** how can one check endlessly many ways? The answer comes in two halves. To refute, two ways are
enough. To prove, one does not walk at all, one bounds.

## Colours

The surface and the disc of radius delta are BLUE. The one who walks, the way and the turning ray are ORANGE. The eps layer is
MUTED (two see-through horizontal planes), so are floor, axes, posts. RED only for what breaks a claim: parts of the surface
outside the layer, and the parabola's way from `parabola` on. INK: formulas, the number A, the distance r and the two cones,
checks and crosses.

## Fixed places on the screen

- **Left:** the picture, one `Space`, origin of the plane at about (-2,7; -0,4), floor disc of radius 1,25.
- **Right, top:** the function, with 'Example 1', 'Example 2', 'Example 3'.
- **Right, middle: the table of ways**, two columns, 'way' and 'height'. Every way that has been walked leaves one row. It is
  the memory of the video: the student sees the zeros pile up and then the one number that is different.
- **Right, bottom:** the live number 'height = 0,43' while the ray turns.
- **Bottom line:** one short caption, usually empty. Question cards cover the right side only; the picture stays.

## Camera

Three positions of `View`, and between M and S only phi moves (the eye sinks to the floor), so nothing seems to turn:

| name | phi, theta | used for |
|------|-----------|----------|
| T | 0, -90, persp 0 | from above: ways in the plane |
| M | 56, -68 | everything else |
| S | 86, -68 | from the side: is it in the layer, is it between the cones? |

Four moves in the whole video, each 2,5 s, none while a number is read: T to M in `definition`, M to S in `no_limit`, S to M in
`lines` (while the first surface fades), M to S in `cones`. The task starts with a cut to two small pictures in M.
Checked with a throwaway numpy projection of the four surfaces (same formulas as `View`): in M the ridge of the second
surface, the parabola on it and the three slanted lines are all visible; in S the surfaces and the cones read as profiles.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same
place in the Armenian text. Words on screen are in single quotes (Armenian in the build, listed below).

<!-- beats:ma_two_vars -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | In how many ways can one approach a point? On the number line in two ways, from the left and from the right. But in the plane there are endlessly many ways: straight, curved, spiral. For the limit of a function of two variables all of them must lead to the same number. But how can we check endlessly many ways? | Camera T.<br>1. At "approach a point" [մոտենալ կետին] a small ring in the middle of the picture, a number line through it.<br>2. At "from the left" [ձախից] an ORANGE dot comes along the line and leaves its trail, at "from the right" [աջից] a second one.<br>3. At "in the plane" [հարթության վրա] the line becomes the x axis: the y axis and the floor disc fade in, nothing tilts.<br>4. At "straight" [ուղիղ] a dot comes in along a slanted line, at "curved" [կոր] one along a curve, at "spiral" [պարուրաձև] one along a spiral; then eight more ways at once, about twelve in all.<br>5. At "the same number" [նույն թվին] all trails pulse towards the ring, the label `A` beside it.<br>6. At "how can we check" [ինչպե՞ս ստուգել] the caption 'How to check endlessly many ways?', held 1 s. | none |
| `definition` | A function of two variables assigns a number to a point. Let us draw it as a height, and a surface comes out. The game of the limit is the same as with one variable. You choose a positive epsilon, a layer around the number A. Our step is to find a positive delta, that is, a disc around the point, without the point itself. Over the disc the whole surface must lie in the layer. If such a delta exists for any epsilon, then the number A is the limit. | 1. At "assigns a number" [համապատասխանեցնում է թիվ] the ways fade, **camera T to M**; a dot on the floor and a thin post growing up from it.<br>2. At "as a height" [որպես բարձրություն] the word 'height' at the post, a few more posts.<br>3. At "a surface comes out" [կստացվի մակերևույթ] the tops join to a BLUE net, a gently sloping sheet with a small hole over the point; the point gets the label `(a, b)`.<br>4. At "a positive epsilon" [դրական էպսիլոն] the layer: planes at `A - ε` and `A + ε`, two arrows of length ε from `A` on the height axis; right `∀ε > 0`.<br>5. At "a positive delta" [դրական դելտա] a BLUE disc on the floor with its radius δ, too large on purpose; `∃δ > 0` is added.<br>6. At "without the point itself" [առանց հենց այդ կետի] the centre becomes a hollow ring; `0 < √((x-a)² + (y-b)²) < δ` is added.<br>7. At "the whole surface must" [ամբողջ մակերևույթը պետք է] the pieces over the disc that stick out of the layer turn RED; the disc shrinks until no RED is left; `⇒ abs(f(x, y) - A) < ε` closes the formula.<br>8. At "for any epsilon" [ցանկացած էպսիլոնի] `∀ε` is framed, the layer gets half as thick, the disc follows.<br>9. At "is the limit" [սահմանն է] `lim f(x, y) = A` with x → a, y → b in two lines, as in the book. | the sheet is `u = 1/2 + 3x/10 + y²/5` (not written on screen); for `ε = 1/5` the disc `δ = 1 fails`, `δ = 1/2 fits`; for `ε = 1/10` the disc `δ = 1/4 fits` |
| `every_way` | Any way that approaches the point is, from some moment on, inside the disc. So if the limit exists, any way leads to exactly this number. | 1. At "Any way" [ցանկացած ճանապարհ] three of the ways of the hook on the floor, ORANGE, each with its lift on the surface.<br>2. At "inside the disc" [շրջանի ներսում է] the parts inside the disc become thick, below and above.<br>3. At "any way leads" [ցանկացած ճանապարհ տանում է] the three dots on the surface run to the hole at height A; caption 'The limit exists: every way leads to it'. Held 1 s. | none new |
| `axes` | The first function has the numerator x times y and the denominator x squared plus y squared. At the origin it is not defined. Let us go to the origin along the x axis. There y is zero, so the height is zero all the way. Coming along the y axis it is the same. | 1. At "The first function" [Առաջին ֆունկցիայի] sheet, layer and definition fade, the floor and the axes stay; 'Example 1', the numerator at "x times y" [իքս անգամ իգրեկ], the denominator at "x squared plus y squared" [իքս քառակուսի գումարած].<br>2. At "it is not defined" [որոշված չէ] a hollow ring at the origin. **The surface is not shown: only what has been walked is known.**<br>3. At "along the x axis" [իքսերի առանցքով] the ORANGE dot walks in along the x axis, its way stays.<br>4. At "zero all the way" [ամբողջ ճանապարհին զրո է] the head of the table of ways and its first row.<br>5. At "along the y axis" [Իգրեկների առանցքով] a second dot along the y axis, the second row. | `f = xy/(x² + y²)`; `y = 0: 0`, `x = 0: 0` |
| `predict_ask` | Both ways gave zero. What can be said about the limit? First option: the limit is zero. Second: the limit is either zero or does not exist. Third: the limit can be any number. Pause the video and think. | 1. At "Both ways gave zero" [Երկու ճանապարհով էլ] both rows of the table are framed.<br>2. At "What can be said" [Ի՞նչ կարելի է ասել] the question card.<br>3. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then **6 s** (ring). | none new |
| `predict_answer` | The second is right. On the number line two sides were enough, because there is no third. Here there are endlessly many ways. But if the limit exists, it is zero, because along the axes we get zero. Let us try to find a way that does not lead to zero. | 1. At "The second is right" [Ճիշտ է երկրորդը] a check at b.<br>2. At "two sides were enough" [երկու կողմը բավական էր] a small number line beside option a, one arrow from each side.<br>3. At "endlessly many ways" [անվերջ շատ են] in the picture faint slanted lines and curves between the two walked axes, each with '?'; an INK cross at a.<br>4. At "it is zero" [այն զրո է] the two rows pulse, an INK cross at c.<br>5. At "a way that does not lead" [ճանապարհ, որը զրոյի չի տանում] the card goes, a new empty row in the table: 'way ?', 'height ≠ 0 ?'. | none new |
| `choose_ask` | You choose this way. Take a line through the origin that is not an axis, for example y equals two x. Substitute and find the height on this line. Pause the video and compute. | 1. At "You choose" [դուք ընտրեք] the empty row is framed.<br>2. At "a line through the origin" [սկզբնակետով անցնող ուղիղ] four faint slanted lines on the floor, the axes crossed out as choices.<br>3. At "y equals two x" [իգրեկը հավասար է երկու իքսի] this line becomes ORANGE and gets its name; the row reads `y = 2x`.<br>4. At "Substitute" [Տեղադրեք] the function with empty places for y.<br>5. At "Pause the video" [Դադար տվեք] the pause sign, then **7 s**. | `y = 2x` |
| `choose_answer` | In our example the height is two fifths. The numerator is two x squared, the denominator five x squared, and the x cancels. Yes, the numerator goes to zero, but so does the denominator. On another line the x cancels too: check your number with this formula. Every line has its own constant height. | 1. At "two fifths" [երկու հինգերորդ] the number in the row; in the picture the line rises to its height and stays there as a horizontal ray on both sides of the hole.<br>2. At "two x squared" [երկու իքս քառակուսի] the numerator, at "five x squared" [հինգ իքս քառակուսի] the denominator with the sum above it, at "the x cancels" [իքսը կրճատվում է] both x² are struck out.<br>3. At "so does the denominator" [հայտարարը՝ նույնպես] two small bars that shrink together, their ratio stays.<br>4. At "On another line" [Այլ ուղղի վրա] the general row; at "check your number" [ձեր թիվը ստուգեք] four values under it, held 2 s.<br>5. At "its own constant height" [իր հաստատուն բարձրությունը] the dot walks along the raised ray, the height does not change. | `x² + 4x² = 5x²`, `2x²/(5x²) = 2/5`; `y = kx: k/(1 + k²)`; `k = 1: 1/2`, `k = 3: 3/10`, `k = -1: -1/2`, `k = 1/2: 2/5` |
| `turn` | Let us turn the ray about the origin. It is always horizontal, but it rises and falls. At the start the height is zero. On the line y equals x it is greatest, one half. On the y axis it is zero again, then it goes down to minus one half. In the second half turn it is the same. The trace the ray leaves is the surface of our function. | **The high point. The camera rests.** The table and the formulas move aside, right only the live number 'height'.<br>1. At "Let us turn the ray" [Պտտենք ճառագայթը] the ray lies on the positive x axis, a post at its outer end; an arc arrow on the floor.<br>2. At "It is always horizontal" [Այն միշտ հորիզոնական է] it starts to turn and leaves the BLUE net behind it, first slowly.<br>3. At "At the start" [Սկզբում] it has just left the axis, the first piece of the net is flat.<br>4. At "On the line y equals x" [Իգրեկը հավասար է իքսի] it passes 45° and stands still for a moment at `1/2`.<br>5. At "On the y axis" [Իգրեկների առանցքի վրա] it passes 90° at height 0, at "minus one half" [մինուս մեկ երկրորդ] 135°, again a short stand.<br>6. At "In the second half turn" [Երկրորդ կես պտույտում] it goes on to 360° faster; small in MUTED: `sin(2t)/2`, t the angle of the ray.<br>7. At "The trace the ray leaves" [Ճառագայթի թողած հետքը] the ray fades, the finished net glows once and stays 1,5 s without words. | `t = 0°: 0`, `t = 45°: 1/2`, `t = 90°: 0`, `t = 135°: -1/2`; `sin(2t)/2` |
| `no_limit` | Let us try to find a limit. Take epsilon one quarter: the layer is one half wide. However small we make the disc, over it there are points of height one half and of height minus one half. Whatever number A we choose, the two do not fit into the layer together. The limit does not exist. Remember: two ways that lead to different numbers are enough to show this. | 1. At "try to find a limit" [Փորձենք սահման գտնել] **camera M to S.**<br>2. At "epsilon one quarter" [էպսիլոնը մեկ քառորդ] the layer around `A = 0`, its width as an arrow at "one half wide" [լայնությունը մեկ երկրորդ է].<br>3. At "However small" [Որքան էլ փոքրացնենք] the BLUE disc shrinks from 1 to 0,2; the net outside it gets pale.<br>4. At "points of height one half" [մեկ երկրորդ, և՛ մինուս] the pieces of the rays y = x and y = -x over the small disc turn RED, one above and one below the layer, the distance between them as an arrow.<br>5. At "Whatever number A" [Ինչ Ա թիվ էլ] the layer slides up until it holds the upper ray (the lower one is outside), then down until it holds the lower one; at "do not fit" [չեն տեղավորվում] it stops in the middle, both are outside.<br>6. At "The limit does not exist" [Սահմանը գոյություն չունի] the verdict under the function.<br>7. At "two ways that lead" [երկու ճանապարհ, որոնք] the table comes back with the two rows `y = x: 1/2` and `y = -x: -1/2`, framed; the caption 'Two ways, different numbers: no limit'. | `ε = 1/4`, `2ε = 1/2`, `1/2 - (-1/2) = 1`, `1 > 1/2`; `y = x: 1/2`, `y = -x: -1/2` |
| `lines` | The second function has the numerator x squared times y and the denominator x to the fourth plus y squared. On the axes it is zero. On the other lines let us substitute and cancel: the numerator goes to zero, the denominator does not. So the height goes to zero. | 1. At "The second function" [Երկրորդ ֆունկցիայի] the surface fades, **camera S to M**; 'Example 2', a new empty table; numerator at "x squared times y" [իքս քառակուսի անգամ իգրեկ], denominator at "x to the fourth" [իքսի չորրորդ աստիճան].<br>2. At "On the axes" [Առանցքների վրա] two dots walk in, the two rows with 0.<br>3. At "On the other lines" [Մյուս ուղիղների վրա] the row y = kx (k ≠ 0) with the shortened fraction, at "the numerator goes to zero" [համարիչը ձգտում է զրոյի] → 0 over the numerator, at "the denominator does not" [հայտարարը՝ ոչ] → k² under it.<br>4. At "So the height" [Ուրեմն բարձրությունը] three dots come in on the lines y = x, y = x/2, y = -x, their lifts end at 0; for y = x two values. **No surface yet,** it would give the ridge away. | `g = x²y/(x⁴ + y²)`; `y = 0: 0`, `x = 0: 0`; `y = kx: kx/(x² + k²) → 0`; on y = x: `x = 0,1: 0,099`, `x = 0,01: 0,010` |
| `slip_ask` | Here is an argument: all lines lead to zero, so the limit is zero. Do you agree? First option: yes. Second: no, one line has not been checked. Third: no, lines are not enough. Pause the video and think. | 1. At "Here is an argument" [Ահա մի դատողություն] the card with the argument in quotation marks.<br>2. At "Do you agree" [Համաձա՞յն եք] the question.<br>3. At "First option" [Առաջին տարբերակ] a, at "Second" [Երկրորդ] b, at "Third" [Երրորդ] c.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then **6 s**. | none new |
| `slip_answer` | The third is right. All the lines have been checked, among them the y axis. But one can also approach the point along a curve. Take the parabola on which y equals x squared. There the two terms of the denominator are equal. What is the height on this way? Pause the video and compute. | 1. At "The third is right" [Ճիշտ է երրորդը] a check at c.<br>2. At "among them the y axis" [այդ թվում՝ իգրեկների] the row x = 0 pulses, an INK cross at b.<br>3. At "along a curve" [նաև կորով] the card goes, on the floor a curve grows towards the origin between the lines.<br>4. At "y equals x squared" [իգրեկը հավասար է իքսի քառակուսուն] it is the parabola, ORANGE, with its name; a new row in the table with '?'.<br>5. At "are equal" [հավասար են] the two terms of the denominator are framed.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then **5 s**. | `y = x²`, `y² = x⁴` |
| `parabola` | One half, and so all the way. The numerator is x to the fourth, the denominator is twice that. So is the limit one half? No. The lines lead to zero, the parabola to one half, so the limit does not exist. | 1. At "One half" [Մեկ երկրորդ] the way rises to height 1/2 and becomes RED, with it its row; at "all the way" [ամբողջ ճանապարհին] the dot walks along it to the hole.<br>2. At "x to the fourth" [իքսի չորրորդ աստիճանն] the numerator, at "twice that" [դրա կրկնապատիկը] the denominator and the result.<br>3. At "is the limit one half" [սահմանը մեկ երկրո՞րդ է] `lim = 1/2 ?`, at "No" [Ոչ] an INK cross on it.<br>4. At "The lines lead to zero" [Ուղիղները տանում են] the row y = kx, at "the parabola to one half" [պարաբոլը՝ մեկ երկրորդի] the row y = x², both framed.<br>5. At "does not exist" [գոյություն չունի] the verdict under the function. | `x⁴/(2x⁴) = 1/2`; `y = x²: 1/2` |
| `crest` | Why did the lines not show this? Any slanted line meets the parabola at one more point, where the height is one half. Only after that does it go down to zero. Let us bring the line closer to the x axis: the high point comes closer to the origin. So in any disc there are points of height one half. | The camera rests in M.<br>1. At "Why did the lines" [Ինչո՞ւ ուղիղները] the BLUE net fades in under the RED way: the way runs along its ridge.<br>2. At "Any slanted line" [Ցանկացած թեք ուղիղ] the line with k = 0,8 on the floor and its ORANGE lift; at "one more point" [ևս մեկ կետում] the crossing on the floor and, above it, an INK dot on the ridge.<br>3. At "Only after that" [Միայն դրանից հետո] a dot runs from the high point down to 0.<br>4. At "bring the line closer" [Ուղիղը մոտեցնենք] k runs from 0,8 to 0,1 (4 s): the line turns, the high point slides along the ridge towards the hole and stays at height 1/2.<br>5. At "in any disc" [ցանկացած շրջանի մեջ] a BLUE disc on the floor shrinks to 0,2; the high point is inside it. | `x = k: k²/(2k²) = 1/2`; `k = 0,8: distance 1,02`, `k = 0,1: distance 0,10` (the distances are not written on screen) |
| `bound_ask` | And how can one prove that a limit exists? The third function has the numerator x squared times y and the denominator x squared plus y squared. On the axes it is zero, so the only candidate is zero. Let us take y out: x squared divided by the same denominator is left. How large can this fraction be at most? Pause the video and think. | 1. At "how can one prove" [ինչպե՞ս ապացուցել] the picture fades to floor and axes, the caption of the hook again: 'How to check endlessly many ways?'.<br>2. At "The third function" [Երրորդ ֆունկցիայի] 'Example 3', numerator and denominator as they are named; the BLUE net of the third surface.<br>3. At "On the axes" [Առանցքների վրա] the two rows with 0, at "the only candidate" [միակ թեկնածուն] `A = 0 ?`.<br>4. At "take y out" [Իգրեկը դուրս բերենք] y moves in front of the fraction.<br>5. At "How large" [Ամենաշատը որքա՞ն] the fraction is framed, 'at most = ?' beside it.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then **6 s**. | `h = x²y/(x² + y²)`; `y = 0: 0`, `x = 0: 0`; `h = y · x²/(x² + y²)` |
| `bound_answer` | One. The denominator goes to zero, but the numerator is always a part of it, so the fraction is not greater than one. So the absolute value of the function is not greater than the absolute value of y. And that is not greater than the distance between the point and the origin: a leg is not greater than the hypotenuse. | 1. At "One" [Մեկ] the 1 in the frame.<br>2. At "a part of it" [դրա մի մասն է] a bar made of two pieces, x² and y², over it a bracket for the whole; the bar shrinks, the piece never becomes longer than the whole.<br>3. At "not greater than one" [մեկից մեծ չէ] the inequality of the fraction.<br>4. At "the absolute value of y" [իգրեկի մոդուլից] the first link of the chain.<br>5. At "than the distance" [հեռավորությունից] on the floor a point P with its right triangle, legs abs(x) and abs(y), hypotenuse r in INK; the second link of the chain.<br>6. At "a leg is not greater" [էջը մեծ չէ] the leg abs(y) turns about P onto the hypotenuse and is shorter. | `x²/(x² + y²) ≤ 1`; `abs(h) ≤ abs(y) ≤ r` |
| `cones` | From every point let us measure this distance upwards and downwards. Two cones come out, and the whole surface is between them. Whichever way we come, the cones lead us to zero. For any epsilon take delta equal to epsilon, and the surface is in the layer. The limit is zero: we have proved it for all ways at once. | 1. At "From every point" [Ամեն կետից] r is measured up and down from P, two INK segments; **camera M to S** starts.<br>2. At "Two cones" [երկու կոն] P goes once round the origin, the ends of the segments draw the two cones (thin INK nets, up to r = 0,9), at "is between them" [դրանց միջև է] the BLUE net glows once.<br>3. At "Whichever way we come" [Որ ճանապարհով էլ գանք] three ORANGE dots run in on a line, on the parabola and on a spiral; the gap between the cones closes on them.<br>4. At "For any epsilon" [Ցանկացած էպսիլոնի] the layer ε = 0,5, at "delta equal to epsilon" [հավասար էպսիլոնի] the disc of the same radius: its rim stands exactly under the places where the cones leave the layer; then once more with 0,2.<br>5. At "The limit is zero" [Սահմանը զրո է] `A = 0` with a check, at "for all ways at once" [բոլոր ճանապարհների համար միանգամից] the caption 'One bound: all ways at once', answer to the caption of the hook. Held 1 s. | `-r ≤ h ≤ r`; `ε = 0,5: δ = 0,5`, `ε = 0,2: δ = 0,2` |
| `task_ask` | Now it is your turn. Here are two functions. The denominator is the same, x squared plus y squared. The numerator of the first is x squared minus y squared, of the second x cubed. Which function has a limit at the origin? Prove your answer. Pause the video and think. | A cut: two halves, each with a formula above and a small empty floor with axes below (camera M).<br>1. At "it is your turn" [ձեր հերթն է] the heading 'Your turn'.<br>2. At "The denominator is the same" [Հայտարարը նույնն է] both denominators; at "of the first" [Առաջինի] the left numerator, at "of the second" [երկրորդինը] the right one.<br>3. At "Which function" [ո՞ր ֆունկցիայի] 'Which one has a limit?'; at "Prove your answer" [Պատասխանն ապացուցեք] 'Prove it'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then **8 s**. | `p = (x² - y²)/(x² + y²)`, `q = x³/(x² + y²)` |
| `task_answer` | The limit of the first does not exist: the x axis leads to one, the y axis to minus one. If you tried only the two bisectors, both led to zero. The limit of the second is zero. It is x multiplied by the same fraction, which is not greater than one. So the absolute value is not greater than the distance, and delta is again equal to epsilon. | 1. At "The limit of the first" [Առաջինի սահմանը] the verdict on the left; the way along the x axis at height 1, at "the y axis to minus one" [մինուս մեկի] the one along the y axis at -1, two rows; the BLUE net fades in behind them.<br>2. At "the two bisectors" [երկու կիսորդը] the lines y = x and y = -x at height 0 in MUTED, one row.<br>3. At "The limit of the second" [Երկրորդի սահմանը] the left half gets pale; on the right the net of q.<br>4. At "It is x multiplied" [Այն իքսն է] x moves in front of the fraction, at "not greater than one" [մեկից մեծ չէ] its bound.<br>5. At "than the distance" [հեռավորությունից] the chain, the two cones around the surface; at "delta is again" [դելտան նորից] `δ = ε`, the verdict `lim q = 0`. Held 1,5 s. | `y = 0: 1`, `x = 0: -1`, `y = ±x: 0`; `q = x · x²/(x² + y²)`, `abs(q) ≤ abs(x) ≤ r` |
| `takeaway` | Let us sum up. Two ways lead to different numbers: the limit does not exist. All lines lead to the same number: the limit is not proved yet. The absolute value of the difference between the function and the number A is not greater than the distance: the limit is A, whichever way we come. | The takeaway card, each line with a small picture at its left.<br>1. At "Two ways lead" [Երկու ճանապարհ տանում են] line 1.<br>2. At "All lines lead" [Բոլոր ուղիղները] line 2.<br>3. At "The absolute value" [Ֆունկցիայի և Ա թվի] line 3, framed at "whichever way" [որ ճանապարհով]. Held 1,5 s. | `abs(f - A) ≤ r` |
| `closing` | A question to think about at home, write the answer in the comments. The numerator is x times y cubed, the denominator x squared plus y to the sixth. All lines lead to zero. Is the limit zero? | 1. At "A question to think about" [Մի հարց տանը] the card moves to the left and gets smaller, on the right the closing card.<br>2. At "The numerator" [Համարիչը] the numerator, at "the denominator" [հայտարարը] the denominator.<br>3. At "All lines lead" [Բոլոր ուղիղները] two rows of the table.<br>4. At "Is the limit zero" [Արդյո՞ք սահմանը] `lim = 0 ?`. Held 2 s, unanswered, with 'write the answer in the comments'; both cards stay on the last frame. | `xy³/(x² + y⁶)`; `y = kx: → 0`, `x = 0: 0` |

## The stops

Times are computed at 710 characters a minute with all earlier pauses included (`check_numbers.py` prints them).

| # | beat | kind | starts at | since the last stop | pause | what the student does |
|---|------|------|-----------|---------------------|-------|-----------------------|
| 1 | `predict_ask` | predict | 1:51 | 1:51 | 6 s | decides what two ways with the same number allow one to say |
| 2 | `choose_ask` | choose and compute | 2:34 | 0:36 | 7 s | chooses a line and computes its height |
| 3 | `slip_ask` | find the slip | 4:42 | 2:01 | 6 s | judges "all lines give 0, so the limit is 0" |
| 4 | `slip_answer` | compute | 5:12 | 0:23 | 5 s | computes the height on the parabola |
| 5 | `bound_ask` | estimate | 6:30 | 1:12 | 6 s | finds the largest possible value of x²/(x² + y²) |
| 6 | `task_ask` | final task | 7:44 | 1:08 | 8 s | decides which tool fits which function and proves it |

**What each answer is used for, and the likely wrong answers:**

1. Right: b. **a** is tempting because on the number line two sides are all there is, and two equal one-sided limits do prove a
   limit; in the plane the two axes are only two of endlessly many ways. **c** forgets that the limit, if it exists, is reached
   on every way, so also on the axes. Used at once: from now on only one way that does not lead to 0 is needed.
2. y = 2x gives 2/5; every other choice is checked with k/(1 + k²). Likely wrong: **0** ("the numerator goes to 0": the
   denominator does too, equally fast), **2/3** (2x is not squared as a whole: x² + 2x²). Used at once: this number, different from
   0, is the second way, and the ray then goes through all choices.
3. Right: c. **a** is tempting because in the first example the direction decided everything. **b** is tempting because
   y = kx really leaves out one line, the y axis; but it was checked separately. Used at once: the search goes on among curves.
4. 1/2. Likely wrong: **0** (carried over from the lines), **1** (the two equal terms of the denominator not added). It overturns
   the argument of stop 3, and the voice asks at once whether the limit is then 1/2 (no: two ways, two numbers).
5. 1. Likely wrong: **"as large as you like"** (the denominator goes to 0; but the numerator is a part of it), **1/2** (the greatest
   height of the first example). Used at once: abs(h) ≤ abs(y) ≤ r.
6. p has none, q has the limit 0. Likely wrong: **p has the limit 0** (only y = x and y = -x tried), **neither has one** (both
   are 0/0), **q has the limit 0 "because all lines give 0"** (right answer, no proof: that is the slip of stop 3).

## Question cards

| card | text |
|------|------|
| `predict_ask` | 'Along both axes the height is 0. The limit' a) 'is 0' b) 'is 0 or does not exist' c) 'can be any number' |
| `slip_ask` | '«All lines lead to 0, so the limit is 0.» Do you agree?' a) 'yes' b) 'no, one line is not checked' c) 'no, lines are not enough' |

## Takeaway card

1. two ways, different numbers: **no limit** (picture: two ORANGE rays at different heights);
2. all lines, the same number: **not proved yet** (picture: lines, and a RED parabola between them);
3. abs(f - A) ≤ r: **the limit is A**, all ways at once (picture: the two cones). Framed.

r is the distance from the point. More generally any bound that goes to 0 with r will do; the card keeps the simplest form.

## Final task

p = (x² - y²)/(x² + y²) and q = x³/(x² + y²). Same denominator, both 0/0. The student has to decide which half of the card is
needed: two ways for p (1 and -1), a bound for q (x times a fraction not greater than 1). The brief had only p; that would
have repeated stop 1 with new numbers, and the second half of the video would have stayed without a task.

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
| `turn` | բարձրություն |
| `no_limit` | Երկու ճանապարհ, տարբեր թվեր՝ սահմանը գոյություն չունի |
| `slip_ask` | «Բոլոր ուղիղները տանում են 0-ի, ուրեմն սահմանը 0 է» / Համաձա՞յն եք / ա) այո / բ) ոչ, մի ուղիղ ստուգված չէ / գ) ոչ, ուղիղները բավական չեն |
| `bound_ask` | ամենաշատը՝ |
| `cones` | Մեկ գնահատական՝ բոլոր ճանապարհները միանգամից |
| verdicts | Սահմանը գոյություն չունի / Սահմանը 0 է |
| task | Ձեր հերթն է / Ո՞ր ֆունկցիայի սահմանը գոյություն ունի / Ապացուցեք |
| takeaway card | Երկու ճանապարհ, տարբեր թվեր՝ սահմանը գոյություն չունի / Բոլոր ուղիղները, նույն թիվը՝ սահմանը դեռ ապացուցված չէ / սահմանը Ա թիվն է, որ ճանապարհով էլ գանք |
| closing card | Մի հարց տանը մտածելու համար / Պատասխանը գրեք մեկնաբանություններում |

On the card the number is written `A` in a formula; the Armenian letter is only for the voice.

## Notes for the build

- **The net** is not part of `_la3d.py` yet. It needs its own item: 48 rays (for g also the slopes ±0,05, ±0,1, ±0,2, because the
  ridge is narrow near the origin), circles at r = 0,3; 0,6; 0,9; 1,25, the inner end at r = 0,04 as the small hole. Do not send
  hundreds of net lines through `paint_order`: it compares every pair. Draw them in one pool of their own, sorted by the depth
  of the middle of each ray, thin and see-through, and the ways, rays and dots on top. `Dome` in `scenes/evidence_stage.py`
  has the pool and the strokes; its front/back rule does not apply, these surfaces are not convex.
- **Heights are true to scale** (unit 2,1 in the plane and upwards), so "horizontal" and "one half" are honest. In `cones` the
  zoom goes to 0,8 together with phi, otherwise the cones leave the frame.
- `turn`: the angle follows the anchors (0° at the start, 45°, 90°, 135°, 360°), one smooth path over several plays as `PathView`
  does it for the camera; the net grows with the same angle.
- The surface of f has no height over the origin: the hole stays visible in every beat, also in the last frame of `turn`.
- `lines` must not show the surface of g, and no dot may stop on the ridge: the three dots walk past their high points
  without comment, `crest` explains them.
- `definition`: the axis of heights is needed here for the first time; it is MUTED and gets only A, A - ε, A + ε.

## Length

22 beats, 5922 Armenian characters. At 710 characters a minute 8:20 of voice, **8:58 with the 38 s of the six pauses.** The
holds named above fit into the pauses between beats that the 710 already contain; the voiced cut decides.

If it runs over, the first things to go: the bisectors in `task_answer`, then "In the second half turn it is the same" in `turn`.
