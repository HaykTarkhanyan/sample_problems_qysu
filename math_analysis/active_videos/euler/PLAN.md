# The walk that always ends on the circle: Euler's formula from the series (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/ma_euler.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on 2026-12-24
from `BRIEF.md`; version 2 (same day) applies the Codex review of the script, see `reviews/2026-12-24_codex_script.md` for what was done with
each finding. The scene is `animations/scenes/ma_euler_narrated.py`, its drawing layer `ma_euler_stage.py`.

`check_numbers.py` computes every number shown or spoken, looks up every formula of the last column in the list of its beat, checks
that beats and anchors stand in both texts in the same order and that every anchor is found at the meant place first, tests the pauses, looks for answers that stand on the screen before their
stop, measures the time between the stops and the length.

**Working title, also on the first frame:** «Ո՞ւր է տանում այս ճանապարհը» (Where does this path lead?). The title of the brief, "the walk that
always ends on the circle", is the answer to the first stop, so it must not stand on the screen or under the video.

**After the video the student can:**

1. say what a complex power of e is (the sum of a series), and why every step of e^(iφ) turns left;
2. explain from the series why e^(iφ) is the point of the unit circle at the angle φ;
3. compute with it: doubling an angle is squaring, (1 + i)¹⁰ without multiplying out brackets;
4. not conclude "equal powers, so equal exponents" when the exponents are complex.

**Source:** V. Musoyan, *Mathematical analysis*, part 1, 9.8.3 (PDF pages 327-328): e^z as a series, e^z·e^t = e^(z+t), Euler's formula,
z = r·e^(iφ), the period 2πi. The book has no figure and no numerical example there; the walk, the stops and all examples are ours.

**One thread:** the number e^(10i). Its series is walked at once (2056 away, then back to the circle); `split` and `euler` say why the distance
is exactly 1; `slip_answer` says where on the circle it lies (a full turn and a little more than half a turn).

**The video works alone.** From school or from the first weeks: i² = -1, the plane of the complex numbers, sine and cosine. The series of eˣ, cos
and sin for real x (Taylor's formula) are named and shown, not proved.

## Colours

| colour | what it is, from the first frame to the last |
|--------|----------------------------------------------|
| BLUE | horizontal steps, the real part, the cosine and its series |
| ORANGE | vertical steps, the imaginary part, the sine and its series |
| INK | points; the end of the path (a dot with a glow), the unit circle (thin), rays and arcs of angles, words, formulas, checks |
| RED | only what is wrong: crosses, the points that come from a slip |
| MUTED | axes, grid, guides, ghosts of old steps |

**The glowing dot is only ever the end of a path,** that is, a limit. A point after finitely many steps is a small dot without glow.

## Fixed places on the screen

- The plane on the left (about 60 % of the width), 0 in its middle, the horizontal axis with 1, the vertical axis with i. The right column holds
  at most one block of formulas or one card.
- In `ten_walk`, `ten_answer` and `breathe` the plane has the whole height; on the right stand only live numbers.
- Pause sign and ring at the place and in the size of all videos of the series (`task_ask` in `scenes/skew_lines_narrated.py`).
- S_n is the point after n steps: `S_n = 1 + z + ... + z^{n-1}/(n-1)!`. The end of the path is the limit of S_n. **Only the limit lies on the circle;** S_n comes close
  to it, sometimes from outside (S₆ for φ = 1: 1,0009).

**The stops, the same in all videos of the series:** the pause sign comes with the words "Pause the video"; the ring starts after the last
syllable of the beat and runs for the full thinking time; the data of the task stand on the screen, nothing that gives the answer away.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place in
the Armenian text. Words on screen are in single quotes (the Armenian texts are listed below).

<!-- beats:ma_euler -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | The tenth power of e is more than twenty-two thousand. Now let us multiply the exponent by the number i, whose square is minus one. What meaning does such a power have, and which point of the complex plane is it? | 1. At "The tenth power" [Է-ի տասներորդ] the title 'Where does this path lead?' and `e^{10} ≈ 22 026,47`.<br>2. At "multiply the exponent" [ցուցիչը բազմապատկենք] an i slides into the exponent: `e^{10i} = ?`; at "whose square" [որի քառակուսին] small `i^2 = -1`.<br>3. At "What meaning" [Ի՞նչ իմաստ] the question mark pulses.<br>4. At "which point of" [ո՞ր կետն է] the plane opens: 0 and 1 on the horizontal axis ('real part'), i on the vertical one ('imaginary part'), a question mark over it. **No circle here, and none before `ten_walk`.** | `e^{10} ≈ 22 026,47`, `e^{10i} = ?`, `i^2 = -1` |
| `line` | For real x, e to the power x is the sum of this series. When x is ten, let us picture every term as a step to the right: one, ten, fifty. At first the steps get longer, then the factorial wins, and they get shorter. The points that we reach tend to our number. Let us call this limit the end of the path. | 1. At "the sum of this series" [այս շարքի գումարն է] `e^x = 1 + x + x^2/2! + x^3/3! + ...`, `x ∈ R`.<br>2. At "When x is ten" [Երբ իքսը տասն է] a number line from 0; at "as a step to the right" [որպես քայլ դեպի աջ] three BLUE arrows, tip to tail, with their lengths 1; 10; 50.<br>3. At "At first the steps" [Սկզբում քայլերը] the scale runs, the next arrows come, `10^k/k!`; the longest two, numbers 10 and 11, carry `≈ 2756`.<br>4. At "the factorial wins" [ֆակտորիալը հաղթում է] the arrows get visibly shorter.<br>5. At "tend to our number" [ձգտում են մեր թվին] the points crowd together at `≈ 22 026,47`; a live number 'path covered' stops there; small 'S_n: the point after n steps'.<br>6. At "the end of the path" [ճանապարհի վերջ] the dot lights up with these words, `S_n → e^{10}`. | 1; 10; 50; `e^x = 1 + x + x^2/2! + x^3/3! + ...`, `x ∈ R`, `10^k/k!`, `≈ 2756`, `≈ 22 026,47`, `S_n → e^{10}` |
| `define` | The same series also converges absolutely for every complex number, and we take its sum as the definition of the power. Only now not all steps go to the right. | 1. At "converges absolutely" [բացարձակ զուգամիտում է] `\|z^k/k!\| = \|z\|^k/k!`, small 'their sum is' `e^{\|z\|}`.<br>2. At "as the definition" [որպես աստիճանի սահմանում] `e^z = 1 + z + z^2/2! + z^3/3! + ...`, `z ∈ C`, framed.<br>3. At "not all steps" [ոչ բոլոր քայլերն են] one arrow lifts off the line and stops, slanted, with a question mark. | `\|z^k/k!\| = \|z\|^k/k!`, `e^{\|z\|}`, `e^z = 1 + z + z^2/2! + z^3/3! + ...`, `z ∈ C` |
| `turn` | Let us multiply one by the number i, then again and again. We get i, minus one, minus i, and finally one again. Every multiplication turns the arrow by ninety degrees to the left and does not change its length. | 1. At "multiply one" [Մեկը բազմապատկենք] the plane; the BLUE arrow from 0 to 1.<br>2. At "We get i" [Ստանում ենք ի] it turns up and is ORANGE, `1·i = i`; at "minus one, minus i" [մինուս մեկ, մինուս ի] `i·i = -1`, `-1·i = -i`; at "finally one" [վերջապես նորից մեկ] `-i·i = 1`.<br>3. At "turns the arrow" [սլաքը պտտում է] the same with a slanted arrow: `i·(a + bi) = -b + ai`, the right angle at its foot, 'to the left'; small: a point is a number, `(a; b) = a + bi`.<br>4. At "does not change" [երկարությունը չի փոխում] `\|i·z\| = \|z\|`. **The tips leave no trace: no circle.** | `1·i = i`, `i·i = -1`, `-1·i = -i`, `-i·i = 1`, `i·(a + bi) = -b + ai`, `(a; b) = a + bi`, `\|i·z\| = \|z\|` |
| `ten_ask` | So for our number the lengths of the steps are the same, but after every step we turn left. How far from zero is the end of the path? First option: thousands, for the steps are long. Second: it is almost at zero, because opposite steps cancel. Third: it is at distance one. Pause the video and choose. | 1. At "the lengths of the steps" [քայլերի երկարությունները] `\|(10i)^k/k!\| = 10^k/k!`: 1; 10; 50; ..., the arrows of `line` side by side as a small row.<br>2. At "we turn left" [թեքվում ենք ձախ] a sign 'after every step: left'; `(10i)^{k+1}/(k+1)! = i·10/(k+1)·(10i)^k/k!`, the first i lit.<br>3. At "How far from zero" [Զրոյից որքա՞ն] the question card.<br>4. At "First option" [Առաջին տարբերակ] '1. thousands'.<br>5. At "Second: it is" [Երկրորդ՝ գրեթե] '2. almost at zero'.<br>6. At "Third: it is" [Երրորդ՝ մեկ] '3. at distance 1'.<br>7. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. **No step is drawn in the plane, no circle.** | 1; 10; 50; `\|(10i)^k/k!\| = 10^k/k!`, `(10i)^{k+1}/(k+1)! = i·10/(k+1)·(10i)^k/k!` |
| `ten_walk` | Let us walk. One to the right, ten up, fifty to the left, and the picture already has to be made smaller. After the tenth step we are more than two thousand away from zero, and from here the circle of radius one is just a point. But soon the steps get shorter, and turning round and round we come closer to this point. | **High point 1, first half.** 1. At "Let us walk" [Քայլենք] the card goes, the plane takes the whole height; on the right two live numbers with their names: 'path length', 'distance from zero'.<br>2. At "One to the right" [Մեկ աջ] step 1, BLUE; at "ten up" [տասը վերև] step 2, ORANGE; at "fifty to the left" [հիսուն ձախ] step 3, BLUE.<br>3. At "and the picture already" [և պատկերն արդեն] the scale runs, steps 4 to 9 in one sweep.<br>4. At "After the tenth step" [Տասներորդ քայլից հետո] step 10 lands, a guide from 0 to the corner, `\|S_{10}\| ≈ 2056`.<br>5. At "the circle of radius one" [մեկ շառավղով շրջանագիծն] a ring of light round a dot at 0, `\|z\| = 1`; then step 11, as long as step 10: the same two short strokes on both.<br>6. At "the steps get shorter" [քայլերը կարճանում են] steps 12 to 22, faster and faster; **only the tip comes back, the path stays large as a faint trace.** Then 1 s without words. | `\|S_{10}\| ≈ 2056`, `\|z\| = 1` |
| `ten_answer` | Let us enlarge the picture two thousand times. The end of the path is on this very circle. If you chose the first, you forgot the turning. If you chose the second, you forgot that the lengths of the steps are different. The path is longer than twenty-two thousand, and its end is at distance one from zero. Why exactly one? | **High point 1, second half.** 1. At "enlarge the picture" [Մեծացնենք պատկերը] the zoom onto 0; the dot opens into the circle, thin INK; steps 23 to 34 finish during the zoom, the last points are ordinary dots.<br>2. At "on this very circle" [հենց այս շրջանագծի վրա է] the end, their limit, lights up on the circle (lower left); option 3 comes back with a check.<br>3. At "chose the first" [ընտրեց առաջինը] option 1 with a RED cross; at "chose the second" [ընտրեց երկրորդը] option 2 with one.<br>4. At "The path is longer" [Ճանապարհը քսաներկու] 'path length' `≈ 22 026,47` lights up, at "its end is at" [իսկ վերջը զրոյից] 'distance of the end from zero' `1` with the ray from 0. **Two different quantities, each with its name.**<br>5. At "Why exactly one" [Ինչո՞ւ հենց մեկ] 'why 1?' at the ray. | `≈ 22 026,47`, `1` |
| `one_ask` | The reason will be seen on a shorter path. Instead of ten let us take one. The lengths of the steps are one, one, one half, one sixth, and the first step is to the right. At which point are we after the fourth step? Pause the video and find the two coordinates. | 1. At "a shorter path" [ավելի կարճ ճանապարհի] the old path fades, the circle stays, a grid with halves.<br>2. At "let us take one" [վերցնենք մեկ] `e^i = 1 + i + i^2/2! + i^3/3! + ...`.<br>3. At "The lengths of the steps" [Քայլերի երկարություններն են] the lengths as a row: `1; 1; 1/2; 1/6`.<br>4. At "the first step is" [առաջին քայլը] step 1 itself, from 0 to 1, BLUE; the sign 'after every step: left'.<br>5. At "At which point" [Ո՞ր կետում] `S_4 = (?; ?)`.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 7 s of thinking time. **Only step 1 in the plane, nothing of steps 2 to 4.** | `e^i = 1 + i + i^2/2! + i^3/3! + ...`, `1; 1; 1/2; 1/6`, `S_4 = (?; ?)` |
| `one_answer` | Horizontally: one to the right and one half to the left, one half is left over. Vertically: one up and one sixth down, five sixths are left over. If you got seven sixths, you took the fourth step upwards. This point is inside the circle. The next points come closer to the circle, and their limit, the end of the path, is exactly on it. | 1. At "Horizontally: one" [Հորիզոնականով՝ մեկ] steps 1 to 4, then the two BLUE ones light up; at "one half is left" [մնում է մեկ երկրորդ] `1 - 1/2 = 1/2`.<br>2. At "Vertically: one" [Ուղղաձիգով՝ մեկ] the two ORANGE ones; at "five sixths" [հինգ վեցերորդ] `1 - 1/6 = 5/6`.<br>3. At "seven sixths" [յոթ վեցերորդ] a ghost of step 4 upwards, `1 + 1/6 = 7/6`, a RED cross.<br>4. At "inside the circle" [շրջանագծի ներսում է] `(1/2)^2 + (5/6)^2 = 34/36 < 1`.<br>5. At "The next points" [Հաջորդ կետերը] a round glass at S₄: S₅ inside, S₆ outside, `\|S_6\| ≈ 1,0009`, ordinary dots; at "their limit" [իսկ դրանց սահմանը] the glow on the circle, `lim S_n ≈ (0,540; 0,841)`. **Not a word about cosine and sine yet.** | `1 - 1/2 = 1/2`, `1 - 1/6 = 5/6`, `1 + 1/6 = 7/6`, `(1/2)^2 + (5/6)^2 = 34/36 < 1`, `\|S_6\| ≈ 1,0009`, `lim S_n ≈ (0,540; 0,841)` |
| `breathe` | Instead of one let us take a positive phi and change it. All the steps except the first get longer and shorter, and the broken line seems to breathe. The corners wander over the plane, but the end glides along the circle. When phi is pi, the farthest corner is about five units away from zero, and the end is at minus one. | **High point 2, the picture of the video.** 1. At "a positive phi" [դրական ֆի] `e^{iφ}`, `φ > 0`, a live number φ, still 1; the plane takes the whole height.<br>2. At "All the steps except" [Բոլոր քայլերը] φ goes up to 2,3 and back to 0,7: the line opens and folds in; `φ^k/k!`.<br>3. At "but the end glides" [իսկ վերջը սահում է] φ grows evenly up to π; the end leaves a bright trace on the circle.<br>4. At "When phi is pi" [Երբ ֆին պի է] `φ = π`; at "the farthest corner" [ամենահեռու գագաթը] a guide from 0, `≈ 5,04`; at "the end is at" [վերջը մինուս մեկում է] the end pulses at `-1`. Then 1 s without words. **φ never passes π here:** the full turn belongs to `slip_answer`. | `e^{iφ}`, `φ > 0`, `φ^k/k!`, `φ = π`, `≈ 5,04`, `-1` |
| `split` | Why? Let us do the same as you did with four steps: add up the horizontal steps separately, and the vertical ones separately. The horizontal ones are the terms of even degree of the series: this is the cosine series. The vertical ones are the terms of odd degree: this is the sine series. | 1. At "Why? Let us" [Ինչո՞ւ։ Անենք] the path for φ = 1 at rest, 'why 1?'.<br>2. At "as you did with four" [ինչ դուք արեցիք] `S_n = A_n + iB_n`; at "add up the horizontal" [առանձին գումարենք հորիզոնական] the BLUE steps slide down under the horizontal axis, one under the other, to and fro, below them the student's `1 - 1/2`; at "and the vertical ones separately" [առանձին՝ ուղղաձիգները] the ORANGE ones to the left of the vertical axis, beside them `1 - 1/6`.<br>3. At "The horizontal ones are" [Հորիզոնականները շարքի] the BLUE steps light up; `A_n = 1 - φ^2/2! + φ^4/4! - ...`, the factorials stay.<br>4. At "this is the cosine" [դա կոսինուսի շարքն է] `A_n → cos φ`.<br>5. At "The vertical ones are" [Ուղղաձիգները կենտ] the ORANGE steps light up; `B_n = φ - φ^3/3! + φ^5/5! - ...`.<br>6. At "this is the sine" [դա սինուսի շարքն է] `B_n → sin φ`; small 'Taylor series, for every real φ'. | `1 - 1/2`, `1 - 1/6`, `S_n = A_n + iB_n`, `A_n = 1 - φ^2/2! + φ^4/4! - ...`, `A_n → cos φ`, `B_n = φ - φ^3/3! + φ^5/5! - ...`, `B_n → sin φ` |
| `euler` | So for every real phi the coordinates of the end of the path are the cosine and the sine of phi. This is Euler's formula. The squares of the cosine and the sine add up to one, and that is why the end is always on the unit circle. And phi is the angle of this point, in radians. | 1. At "for every real phi" [ցանկացած իրական] `S_n → cos φ + i sin φ`, `φ ∈ R`; at "the cosine and the sine of" [ֆի-ի կոսինուսն ու] the two guides from the end to the axes.<br>2. At "Euler's formula" [Էյլերի բանաձևն է] `e^{iφ} = cos φ + i sin φ`, framed.<br>3. At "add up to one" [քառակուսիների գումարը մեկ է] `cos^2 φ + sin^2 φ = 1`, `\|e^{iφ}\| = 1`; at "always on the unit" [միշտ միավոր] φ glides, the end stays on the circle; 'why 1?' gets its check.<br>4. At "phi is the angle" [ֆին այդ կետի անկյունն է] the arc from 1 to the end, 'φ in radians', `π = 180°`. **Then 1 s to read.** | `S_n → cos φ + i sin φ`, `φ ∈ R`, `e^{iφ} = cos φ + i sin φ`, `cos^2 φ + sin^2 φ = 1`, `\|e^{iφ}\| = 1`, `π = 180°` |
| `slip_ask` | My friend draws a conclusion from this formula. First: when phi is two pi, we get one. Second: the zeroth power of e is also one, so these two powers are equal. Third: so the exponents are equal too. With which sentence does the mistake begin, and why? Pause the video and find it. | 1. At "draws a conclusion" [հետևություն է անում] the plane goes; a speech card with the numbers 1, 2, 3, above it `e^{iφ} = cos φ + i sin φ`.<br>2. At "First: when" [Առաջին՝ երբ] line 1, `e^{2πi} = 1`.<br>3. At "Second: the zeroth" [Երկրորդ՝ է-ի] line 2, `e^0 = 1`, `e^{2πi} = e^0`.<br>4. At "Third: so" [Երրորդ՝ ուրեմն] line 3, 'therefore the exponents are equal'.<br>5. At "With which sentence" [Ո՞ր նախադասությունից] the question on the right.<br>6. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No check, no cross, no circle, not even 2πi = 0.** | `e^{iφ} = cos φ + i sin φ`, `e^{2πi} = 1`, `e^0 = 1`, `e^{2πi} = e^0` |
| `slip_answer` | With the third. The first is right: two pi is a full turn, and the end is at one again. For real exponents the third would be right too, because there the function is increasing. But here the value repeats after every full turn. Ten radians, too, are a full turn and a little more than half a turn: here is our first number. | 1. At "With the third" [Երրորդից] a RED cross on line 3, `2πi ≠ 0`.<br>2. At "The first is right" [Առաջինը ճիշտ է] checks on lines 1 and 2; the card gives way to the plane, the three lines stay in short in the column with their checks and the cross, `2πi = 0`; φ runs from 0 to 2π, the path swells beyond the picture (cut at its edge), its end goes once round the circle and is at 1 again; `cos 2π + i sin 2π = 1`.<br>3. At "For real exponents" [Իրական ցուցիչների] a small graph of eˣ, `x, y ∈ R`; at "the function is increasing" [ֆունկցիան աճող է] it meets a height once: `e^x = e^y ⇒ x = y`.<br>4. At "the value repeats" [արժեքը կրկնվում է] framed: `e^{iφ} = e^{iψ} ⇔ φ - ψ = 2πk`, `φ, ψ ∈ R`, `k ∈ Z`.<br>5. At "Ten radians" [Տասը ռադիանն] a dot starts at 1, one full turn, then on by `10 - 2π ≈ 3,72`; at "our first number" [մեր առաջին թիվը] it is where the path of `ten_answer` ended, `e^{10i} ≈ -0,839 - 0,544i`. | `2πi ≠ 0`, `cos 2π + i sin 2π = 1`, `x, y ∈ R`, `e^x = e^y ⇒ x = y`, `e^{iφ} = e^{iψ} ⇔ φ - ψ = 2πk`, `φ, ψ ∈ R`, `k ∈ Z`, `10 - 2π ≈ 3,72`, `e^{10i} ≈ -0,839 - 0,544i` |
| `multiply` | When powers of e are multiplied, the exponents are added, complex ones too: every diagonal of the product gives a power of a binomial. So when we add two pi i to the exponent, the value does not change: the function is periodic. And when two points of the circle are multiplied, their angles are added. The number i is the point at ninety degrees, and that is why the arrow turned left. | 1. At "the exponents are added" [ցուցիչները գումարվում են] `e^z·e^w = e^{z+w}`, `z, w ∈ C`; on the left the products of the terms as a square table, rows z^k/k!, columns w^j/j!.<br>2. At "every diagonal" [ամեն անկյունագիծ] the diagonal of degree 2 lights up: `w^2/2! + z·w + z^2/2! = (z + w)^2/2!`; then all diagonals together, `Σ_{n≥0} (z + w)^n/n! = e^{z+w}`, small 'the series converge absolutely, the terms may be grouped'.<br>3. At "when we add two pi i" [երկու պի ի գումարելիս] `e^{z+2πi} = e^z·e^{2πi} = e^z`, 'period 2πi'.<br>4. At "two points of the circle" [շրջանագծի երկու կետ] the circle, two dots with the angles φ and ψ; at "their angles are added" [գումարվում են դրանց անկյունները] the arc of ψ turns on to the end of the arc of φ, the third dot, `e^{iφ}·e^{iψ} = e^{i(φ+ψ)}`.<br>5. At "The number i is" [Ի թիվն իննսուն] `i = e^{iπ/2}`, a slanted arrow **of length one** turns by a right angle to the left. | `e^z·e^w = e^{z+w}`, `z, w ∈ C`, `w^2/2! + z·w + z^2/2! = (z + w)^2/2!`, `Σ_{n≥0} (z + w)^n/n! = e^{z+w}`, `e^{z+2πi} = e^z·e^{2πi} = e^z`, `e^{iφ}·e^{iψ} = e^{i(φ+ψ)}`, `i = e^{iπ/2}` |
| `double_ask` | This point is on the circle: its coordinates are three fifths and four fifths. Let us call its angle phi. Find the point of the circle whose angle is two phi. There is no need to compute phi. Pause the video and find the coordinates. | 1. At "This point is on" [Այս կետը շրջանագծի] the circle, large; the dot p, `p = 3/5 + 4/5·i`; at "three fifths" [երեք հինգերորդ] the BLUE guide, at "four fifths" [չորս հինգերորդ] the ORANGE one, `(3/5)^2 + (4/5)^2 = 1`.<br>2. At "its angle phi" [անկյունը նշանակենք ֆի] ray and arc, `p = e^{iφ}`.<br>3. At "whose angle is two phi" [որի անկյունը երկու ֆի է] `e^{i·2φ} = (?; ?)`, small the reminder `e^{iφ}·e^{iψ} = e^{i(φ+ψ)}`.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No ray at 2φ, no word about squaring.** | `p = 3/5 + 4/5·i`, `(3/5)^2 + (4/5)^2 = 1`, `p = e^{iφ}`, `e^{i·2φ} = (?; ?)`, `e^{iφ}·e^{iψ} = e^{i(φ+ψ)}` |
| `double_answer` | We multiply the number by itself, and the angle is doubled. We get minus seven twenty-fifths and twenty-four twenty-fifths. The minus comes from i squared. The same calculation with letters gives the formulas of the double angle. And if you doubled the coordinates, you left the circle. | 1. At "multiply the number by" [բազմապատկում ենք ինքն իրենով] `e^{iφ}·e^{iφ} = e^{i·2φ}`; at "the angle is doubled" [անկյունը կրկնապատկվում է] a second arc of the same size, it **starts at the ray of p,** where the first one ends.<br>2. At "We get minus seven" [Ստանում ենք մինուս յոթ] `p^2 = 9/25 - 16/25 + 2·12/25·i = -7/25 + 24/25·i`, the dot p² on the circle at the end of the second arc.<br>3. At "from i squared" [ի քառակուսուց] `(4/5·i)^2 = -16/25` lights up.<br>4. At "with letters" [տառերով] `(cos φ + i sin φ)^2 = cos^2 φ - sin^2 φ + 2i sin φ cos φ`; at "the formulas of the double" [կրկնակի անկյան] `cos 2φ = cos^2 φ - sin^2 φ` BLUE, `sin 2φ = 2 sin φ cos φ` ORANGE.<br>5. At "doubled the coordinates" [կրկնապատկեց կոորդինատները] the point 2p outside the circle, `2p = 6/5 + 8/5·i`, a RED cross. **Then 1 s to read.** | `e^{iφ}·e^{iφ} = e^{i·2φ}`, `p^2 = 9/25 - 16/25 + 2·12/25·i = -7/25 + 24/25·i`, `(4/5·i)^2 = -16/25`, `(cos φ + i sin φ)^2 = cos^2 φ - sin^2 φ + 2i sin φ cos φ`, `cos 2φ = cos^2 φ - sin^2 φ`, `sin 2φ = 2 sin φ cos φ`, `2p = 6/5 + 8/5·i` |
| `polar` | But doubling the coordinates has a meaning too: the angle stays the same, and the distance from zero becomes two. Every complex number other than zero can be written as the product of a distance and a point of the circle. When two such numbers are multiplied, the distances are multiplied, the angles are added. | 1. At "doubling the coordinates" [կոորդինատները կրկնապատկելն] the cross goes, 2p turns INK, one ray from 0 through p to 2p.<br>2. At "the distance from zero" [հեռավորությունը զրոյից] `2p = 2·e^{iφ}`.<br>3. At "Every complex number" [Զրոյից տարբեր ցանկացած] a point z takes over and glides in on its ray, round and out again; at "the product of a distance" [որպես հեռավորության] `z = r·e^{iφ}`, `r = \|z\| > 0`, 'polar form'.<br>4. At "When two such numbers" [Երկու այդպիսի թիվ] two dots with their rays, `z_1, z_2 ≠ 0`; at "the distances are multiplied" [հեռավորությունները բազմապատկվում են] `z_1 z_2 = r_1 r_2·e^{i(φ_1 + φ_2)}` and the third one. | `2p = 2·e^{iφ}`, `z = r·e^{iφ}`, `r = \|z\| > 0`, `z_1, z_2 ≠ 0`, `z_1 z_2 = r_1 r_2·e^{i(φ_1 + φ_2)}` |
| `task_ask` | The last problem. Raise the number one plus i to the tenth power without multiplying out ten brackets. First find the distance from zero and the angle. Pause the video and solve it. | 1. At "The last problem" [Վերջին խնդիրը] everything goes; a plane with a unit grid, no circle.<br>2. At "one plus i" [Մեկ գումարած ի] the dot 1 + i, `1 + i`; then the card with the last of its three places, `(1 + i)^{10} = ?`.<br>3. At "First find" [Նախ գտեք] above it the first place, 'distance from zero' `r = ?`; at "and the angle" [և անկյունը] the second, 'angle' `φ = ?`.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 8 s of thinking time. **No ray, no numbers.** | `1 + i`, `r = ?`, `φ = ?`, `(1 + i)^{10} = ?` |
| `task_answer` | The distance is root two, the angle is forty-five degrees. When we raise to the tenth power, the distance becomes thirty-two, and the angle one full turn and ninety degrees. So the answer is thirty-two i. If you got thirty-two, you forgot the angle. If you got zero, you raised the summands to the power separately. | The three places of the card are filled in their order. 1. At "The distance is root" [Հեռավորությունն արմատ] the right triangle with the legs 1 and 1, `r = √(1^2 + 1^2) = √2`; at "forty-five degrees" [քառասունհինգ աստիճան] `φ = 45° = π/4`.<br>2. At "When we raise" [Տասներորդ աստիճան բարձրացնելիս] `(r·e^{iφ})^n = r^n·e^{inφ}`; the picture gets smaller, the powers appear one after the other, each 45° further and √2 times as far; at "thirty-two" [երեսուներկու] `(√2)^{10} = 2^5 = 32`; at "one full turn and" [մեկ լրիվ պտույտ] `10·45° = 450° = 360° + 90°`.<br>3. At "So the answer" [Ուրեմն պատասխանը] the spiral is at its end: `(1 + i)^{10} = 32i` in the third place.<br>4. At "you forgot the angle" [մոռացավ անկյունը] `32` with a RED cross; at "the summands" [գումարելիներն առանձին] `1^{10} + i^{10} = 1 - 1 = 0` with a RED cross. **Then 1 s to read.** | `r = √(1^2 + 1^2) = √2`, `φ = 45° = π/4`, `(r·e^{iφ})^n = r^n·e^{inφ}`, `(√2)^{10} = 2^5 = 32`, `10·45° = 450° = 360° + 90°`, `(1 + i)^{10} = 32i`, `32`, `1^{10} + i^{10} = 1 - 1 = 0` |
| `takeaway` | Let us sum up. A complex power of e is the sum of a series, and we come closer to it step by step. If the exponent is a real phi times the number i, the end of the path is the point of the unit circle whose angle is phi. When we multiply, the angles are added. And the angle of a point is determined only up to full turns. | The takeaway card (below); each line appears when it is named.<br>1. At "the sum of a series" [շարքի գումար է] line 1; at "and we come closer" [և դրան մոտենում ենք] beside the card the path for φ = 2, step by step.<br>2. At "the point of the unit" [միավոր շրջանագծի կետն է] line 2 **with its conditions**, framed.<br>3. At "the angles are added" [անկյունները գումարվում են] line 3.<br>4. At "only up to full turns" [միայն լրիվ պտույտների] line 4.<br>5. Beside the card, with line 2, the circle and the end of the path on it. | none new |
| `closing` | A question to think about at home, write the answer in the comments. What is the i-th power of the number i? The definition is on the screen. Is the answer real, and is there only one? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the takeaway card goes to the left as a small card, words at least size 22, formulas at least 28, and **stays there until the last frame**.<br>2. At "What is the i-th power" [Որքա՞ն է ի թվի] `i^i = ?`.<br>3. At "The definition is on" [Սահմանումն էկրանին է] 'take every w with' `e^w = i`, `i^i = e^{iw}`.<br>4. At "Is the answer real" [Իրակա՞ն է պատասխանը] 'real?', 'only one?'. Held 2 s, unanswered, with 'write the answer in the comments'. **No plane, no circle.** | `i^i = ?`, `e^w = i`, `i^i = e^{iw}` |

## The stops

Seconds are estimated from the text at 710 characters a minute; `check_numbers.py` prints them.

| # | beat | from the last stop | what the student does | likely wrong answers and why they are wrong | pause |
|---|------|--------------------|-----------------------|---------------------------------------------|-------|
| 1 | `ten_ask` | 98 s (from the start) | **predicts** how far from 0 the path of e^(10i) ends: at distance 1 | **thousands**: the steps are as long as for e¹⁰, but the turning is forgotten; **almost at zero**: opposite steps do cancel, but their lengths differ, so something is left | 6 s |
| 2 | `one_ask` | 67 s | **computes** the point after four steps for φ = 1: (1/2; 5/6) | **(1/2; 7/6)**: the fourth step taken upwards like the second; **8/3**: the lengths added without directions | 7 s |
| 3 | `slip_ask` | 119 s | **finds the wrong step** in "e^(2πi) = 1; e⁰ = 1, so they are equal; so the exponents are equal", and says why | **the first sentence**: for real exponents only e⁰ is 1, but here a full turn leads back to 1; **the second**: two equal values are equal, nothing is wrong there | 8 s |
| 4 | `double_ask` | 73 s | **computes** the point at the angle 2φ for p = 3/5 + 4/5·i: p² = -7/25 + 24/25·i | **(6/5; 8/5)**: doubles the coordinates, not the angle, and is outside the circle; **(1; 24/25)**: loses the minus of i²; **(9/25; 16/25)**: squares each coordinate | 8 s |
| 5 | `task_ask` | 64 s | **final task:** (1 + i)¹⁰ = 32i, by way of the distance √2 and the angle 45° | **32**: only the distance; **0**: 1¹⁰ + i¹⁰, the power taken of each summand; **1024**: 2¹⁰, the distance taken as 1 + 1 | 8 s |

What the next minute does with each answer: 1, "distance 1" is seen in the walk and becomes the question "why exactly one?"; 2, the student's
two sums 1 - 1/2 and 1 - 1/6 are the beginnings of the cosine and the sine series in `split`; 3, "a full turn changes nothing" places e^(10i) in the
same beat and gives 450° = 90° in the final task; 4, the wrong point 2p opens `polar`, the right one shows that squaring doubles the angle, which
is the way into the final task; 5, closes the video.

`closing` asks a sixth question, without an answer.

## Takeaway card

1. `e^z = 1 + z + z^2/2! + z^3/3! + ...`, z ∈ C: step by step closer to the sum;
2. `e^{iφ} = cos φ + i sin φ`, **φ ∈ R, in radians**: the point of the unit circle at the angle φ (cos BLUE, sin ORANGE), framed;
3. `(r·e^{iφ})^n = r^n·e^{inφ}`, r > 0, φ ∈ R, n ∈ N: distances are multiplied, angles are added (in `takeaway` for two numbers, on the card for a power);
4. `e^{iφ} = e^{iψ} ⇔ φ - ψ = 2πk`, φ, ψ ∈ R, k ∈ Z.

## Final task (`task_ask`, `task_answer`)

(1 + i)¹⁰. It is not stop 4 with new numbers: the point is not on the circle and its angle is not given, so the student has to split the number into
distance and direction, raise the first, multiply the second, and drop a full turn (stop 3). Nothing has to be looked up; √2 and 45° come from
the square with the side 1. The card has three empty places, distance, angle, result: they show the way without taking a step of it. A short check for students who multiply cleverly: (1 + i)² = 2i, (2i)⁵ = 32i. It is not shown.

## Closing question (not answered in the video)

i^i. Powers of other numbers than e are not defined in the video, so the card defines this one: take every w with e^w = i, i^i is e^(iw). The answer
is in `BRIEF.md` for us; it is never shown or said. `i = e^{iπ/2}` stands on the screen in `multiply`, so one w is there for those who look for it; "is
there only one?" leads back to stop 3. In the build: no plane and no number line beside the question.

## Notes for the build

- **Walk for 10i:** S_10 = (1458,94; 1448,27) is the farthest point of all, 2055,72 away; steps 10 and 11 are equally long (2755,73). All corners
  have |x|, |y| < 1459. After 16 steps 416 away, after 22 steps 7,2, after 34 steps the point is less than 0,0001 away from the end. Path covered
  after 10 steps: 10 087. Until the end lights up the live number is the distance of S_n; then its name changes to 'distance of the end' and it is exactly `1`.
- **"Two thousand times":** first scale 1 unit of the picture = 2000/3,3 ≈ 606, last scale 1 unit = 1/3,3 (circle with radius 3,3 units). Then the voice
  is exact, and all corners fit (1459/606 ≈ 2,41 units). Run the scale evenly in the logarithm. In both beats lines are cut at the edge of the
  picture, they must not count as "outside the frame".
- **`breathe`:** for 0 < φ ≤ π all corners lie in -3,94 ≤ x ≤ 1 and -2,03 ≤ y ≤ 3,15. With 1,15 units of the picture for 1 the path needs 5,7 × 6,0
  units: no zoom, the circle keeps its size (radius 1,15). Shift 0 a little to the right and down for this beat. The line breathes under the words, up to φ = 2,3, down to 0,7 and then up to π; no silent sweep. The farthest
  corner for φ = π is S_3 = (1 - π²/2; π). The motion is one ValueTracker; the end is (cos φ; sin φ), computed, not the last corner.
- **`slip_answer`:** from π to 2π the corners go as far as 66 away. The scale stays as in `breathe`, lines are cut at the edge; what matters is the end.
- **`split`:** no theorem on double series is needed (see "Changes"): S_n has the coordinates (partial sum of cos φ; partial sum of sin φ), and a
  sequence of points tends to a point exactly when both coordinates do.
- **`multiply`:** angles for the picture: φ = 35°, ψ = 70°, not equal, so that the doubling of stop 4 is not shown before.
- **`one_answer`:** the points come closer to the circle at every step from S₂ on; S₄ and S₅ are inside, S₆ and S₇ outside (1,0009; 1,0002). The glass has to
  enlarge about 300 times to show it.
- **`double_ask`:** φ ≈ 53,13°, 2φ ≈ 106,26°; p² lies left of the vertical axis.
- **`task_answer`:** the powers are 1 + i; 2i; -2 + 2i; -4; -4 - 4i; -8i; 8 - 8i; 16; 16 + 16i; 32i. They fit with 1 unit of the picture = 10.
- **Before stop 1 no circle, no arc, no trace of an arrow tip** (`hook`, `turn`): it would answer the question.
- The number i in the voice stands with a noun («ի թիվը») except in "i squared", in "minus i", in «երեսուներկու ի» and in «երկու պի ի». The trial of the
  voice should start with these places.

## Words on screen (Armenian)

| where | text |
|-------|------|
| `hook` | Ո՞ւր է տանում այս ճանապարհը / իրական մաս / կեղծ մաս |
| `line` | ճանապարհի երկարությունը / S_n-ը n քայլից հետո հասած կետն է / ճանապարհի վերջը |
| `define` | դրանց գումարը / շարքը բացարձակ զուգամիտում է / Սահմանում |
| `turn` | դեպի ձախ |
| stop 1 | Զրոյից որքա՞ն հեռու է ճանապարհի վերջը / հազարներով / գրեթե զրոյում / 1 հեռավորության վրա / ամեն քայլից հետո՝ ձախ / Դադար տվեք և ընտրեք |
| `ten_walk` | ճանապարհի երկարությունը / հեռավորությունը զրոյից |
| `ten_answer` | վերջի հեռավորությունը զրոյից / Ինչո՞ւ 1 |
| stop 2 | քայլերի երկարությունները / Դադար տվեք և գտեք |
| `breathe` | քայլերի երկարությունները / ամենահեռու գագաթը / ճանապարհի վերջը |
| `split` | Թեյլորի շարքեր՝ ցանկացած իրական φ-ի համար |
| `euler` | Էյլերի բանաձևը / φ-ն ռադիաններով է |
| stop 3 | Ո՞ր նախադասությունից է սկսվում սխալը, և ինչո՞ւ / ուրեմն / ուրեմն ցուցիչները հավասար են / Դադար տվեք և գտեք |
| `slip_answer` | իրական ցուցիչների դեպքում |
| `multiply` | Շարքերը բացարձակ զուգամետ են, անդամները կարելի է խմբավորել / պարբերությունը՝ 2πi |
| stop 4 | անկյունը 2φ է / Դադար տվեք և գտեք |
| `polar` | բևեռային ներկայացում |
| stop 5 | Վերջին խնդիրը / հեռավորությունը զրոյից / անկյունը / Դադար տվեք և լուծեք |
| takeaway card | Գումարին մոտենում ենք քայլ առ քայլ / Միավոր շրջանագծի կետը, որի անկյունը φ է / ռադիաններով / Հեռավորությունները բազմապատկվում են, անկյունները՝ գումարվում / Անկյունը՝ լրիվ պտույտների ճշտությամբ |
| closing card | Մի հարց տանը մտածելու համար / Վերցրեք բոլոր w թվերը, որոնց համար / Իրակա՞ն է / Մե՞կն է / Պատասխանը գրեք մեկնաբանություններում |

## Length

22 beats, 5633 Armenian characters: 7:56 of voice at 710 characters a minute, 8:33 with the 37 s of thinking time, 8:49 with everything
that the scene adds: 1 s each after `ten_walk`, `breathe`, `euler`, `double_answer` and `task_answer`, 2 s at the end, 0,3 s in which each ring goes
and 0,35 s after every beat. 9:00 is passed below 694 characters a minute (the two finished standalone videos had 711 and 741). The first things to go
if the voice is slower: "The minus comes from i squared", then the last sentence of `multiply`.

**Cut from version 1:** "of twenty-two thousand, one is left", the directions of the steps in `split`, the pointer to the proof in the book (the product is now on
the screen), the silent sweep after `breathe`, the wandering dot of the hook, the row of ten brackets.

## As built (silent draft of 2026-12-24)

- The draft is 8:32 long, because its placeholder clips run at 12,5 characters a second; at 710 characters a minute it is 8:49.
- The scale follows the walk by itself (`soft_scale`): in `line` and `ten_walk` the whole way always fits, without a jolt at a corner. The zoom of `ten_answer`
  is even in the logarithm, 2000 times in about 4 s.
- `line`: the number line of the first path is a plane of its own with all steps to the right (the same drawing with `turn = 0`).
- `slip_answer`: the verdicts of the three sentences stay in short beside the plane until the real exponents are discussed.
- `ten_answer`, `euler`, `slip_answer`: the end of the path carries its name, e^(10i) or e^(iφ).
- `until_phrase` takes the first match of a phrase. The scene refuses one that starts inside a longer word (`EulerBase.due`), `check_numbers.py` also compares every
  phrase of plan and scene with the meant place. The shared `check_anchors.py` calls such a case "ok".
- `subtitles.py` cuts the subtitles of the render into entries of one sentence or less.

## Changes against the brief

1. **The turn by 90° comes before stop 1,** not after it. Without it the first stop is a guess; with it the student has everything: the same lengths, always
   left. The three options are three ways to think: only the lengths, only the cancelling, both.
2. **The walk for 10i comes right after stop 1,** not at the end of the story. The prediction gets its answer at once, and "why exactly one?" carries the
   next two minutes. The breathing line for growing φ stays the second high point.
3. **The first example of a walk is x = 10,** not x = 1 with e ≈ 2,718. So the hook, the line, the first stop and the first high point use the same steps, and the
   contrast is 22 026 against 1 for the same path length.
4. **No theorem on double series.** The brief (and the book, for complex z) sorts the terms with it. For real φ the coordinates of S_n already are the
   partial sums of cos φ and sin φ, nothing is reordered. Absolute convergence is needed only for e^z·e^w = e^(z+w), there it is named.
5. **Stop 4 is a number, not the formula.** cos 2φ = cos²φ - sin²φ is known from school, so it can be answered without the idea. "Find the point
   at 2φ for 3/5 + 4/5·i" forces the student to see that doubling an angle is squaring; the formulas follow with letters in the answer.
6. **The slip has three sentences** and the question is where the mistake begins; e^(2πi) = 1 is the tempting one. The third says only "so the exponents are
   equal": with 2πi = 0 on the card everybody would point at it. Therefore `breathe` stops at π, and the full
   turn is seen for the first time in the answer.
7. **The period comes in two steps:** for e^(iφ) with real φ from cos and sin alone (e^(iφ) = e^(iψ) exactly when φ - ψ = 2πk), and in `multiply`, once the product is
   known, e^(z + 2πi) = e^z for every complex z.
8. **Stop 2 asks only for the point.** "How far from 0" (≈ 0,972) would be a second calculation; the answer shows 34/36 < 1, exact.
9. **The product rule is shown,** by one diagonal of the table of products, not only quoted.

**Left out:** e^(iπ) = -1 as a formula of its own (it is seen in `breathe`), cos and sin through e^(iφ) and e^(-iφ), the map of a strip to the plane, the
limit (1 + iπ/n)ⁿ. Possible tasks for a site page: S_4 for φ = 2; (1 + i)¹⁰ through (1 + i)² = 2i; the cube of a point for cos 3φ.
