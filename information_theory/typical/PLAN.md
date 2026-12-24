# The most likely report is one you will never see (script, version 2)

**What this is:** the script: what is said (complete English narration; the Armenian text that will be voiced is
`animations/narration/typical.hy.json`, same keys) and what happens on screen at which words. Version 1 was written on
2026-12-23 from `BRIEF.md` and from what the test shot showed (`animations/scenes/typical_hero.py`); version 2 (same day)
applies the Codex review of the script, see `reviews/2026-12-23_codex_script.md` for what was done with each finding.
Coordinates and sizes are decided in the build. Since then, by the owner (23 Dec): "surprise" in bits is «զարմանք».

`check_numbers.py` checks the numbers and the claims of the main picture with integers and fractions, that every decimal number
in the table below is one it has computed, that rounded values in the last column carry ≈, that the beats here and in the
narration are the same, and that every anchor stands in both texts in this order. It does not read numbers spoken in words;
those were compared by hand.

**Working title:** «Ամենահավանական հաշվետվությունը, որը երբեք չեք տեսնի» (The most likely report, which you will never see).
Other candidate: «Քանիսն են և որքան հազվադեպ» (How many and how rare). Owner's choice.

**After the video the student can:**

1. say why the most likely single report is not what one gets;
2. explain "how many times how rare" and read it off one picture: the dots, the curve above them, the line that touches it;
3. say what a typical report is, and what about typical reports is close (the surprise per patient) and what is not (their
   probabilities);
4. explain why about H bits per patient are enough on average, and why numbers of a fixed, smaller length are not.

**Source:** Ashot Harutyunyan, deck `L-11`, slides 3-20 (his example of the patients: slide 20), and
`ChannelCapacity-L-13-end`, slides 11-14 (the bound on the number of sequences). The picture with the curve and the touching
line is ours.

## Colours

ORANGE: how many (the bell of the possible reports, the dots, the curve h). BLUE: how rare one report is (surprise, the line,
the gap under it). INK, glowing: what we get (the bell of the probability), the touching point, the band, the typical reports.
RED: the report "all negative", from the hook to the end: its column, its place 0 on the axis, its point on the line. MUTED:
axes, ticks, ghosts, words about the axes. A wrong answer gets an INK cross, never red.

## Fixed places on the screen

One axis for the whole video, the share of positives from 0 to 1, always at the same place; its marks 0, 0,1 and 0,5 are never
redrawn. Above it stand the bells. From `roof` on the picture has two storeys over this same axis: a low strip with the bell of
what we get, and above it the main picture in bits per patient (0 to 1,8). The number of patients n stands in the upper right
corner, later in the strip beside the bell it belongs to. One caption line at the bottom, usually empty.

**Readouts only at the stops.** n is 10, 100 or 1000 when a number stands on the screen. While the picture moves from one stop to
the next, the number n and everything that depends on it (the part inside the band, probabilities) are hidden, an arrow such as
'10 → 100' stands in their place, and the columns are paler. At the stop the exact picture, n and its numbers appear together.

**Where the rigour is.** The voice keeps short sentences. The condition or the formula behind a sentence stands on the screen at
its words, one short formula at a time.

## Beats

In the third column every step starts at an anchor: the English words in double quotes and, in square brackets, the same place
in the Armenian text. Words on screen are in single quotes (Armenian in the build, the texts are listed below).

<!-- beats:typical -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Ten patients. Each one's test is positive with probability one tenth, independently of the others. The report lists everybody's results in order. Which report is the most likely? The one where everybody is negative: about thirty-five percent. With a thousand patients the most likely one is still the same, but now its probability is zero point, zero, zero, zero, and so on for forty-five zeros, then seventeen. It is possible, but nobody will live long enough to see it. How can the most likely report be so unlikely, and what do we get instead? | 1. At "Ten patients" [Տասը պացիենտ] ten figures in a row; the first is lit from the first frame, the others follow in 1 s.<br>2. At "with probability one tenth" [մեկ տասներորդ հավանականությամբ] a small `p = 0{,}1` on every one of the ten figures. No plus yet.<br>3. At "The report lists" [Հաշվետվության մեջ] a strip of ten cells slides out under the figures and fills from left to right with + and −, an example with two plus signs: 'a report'.<br>4. At "Which report is the most likely" [Ո՞ր հաշվետվությունն է] the cells turn over into three other reports, one after the other, and then stay open with a question mark.<br>5. At "everybody is negative" [բոլորը բացասական են] all ten cells turn to − and RED; `\approx 0{,}35` under the strip.<br>6. At "With a thousand patients" [Հազար պացիենտի դեպքում] the strip folds up into forty short lines of twenty-five cells, all RED −; the camera does not cut.<br>7. At "for forty-five zeros" [քառասունհինգ հատ զրո] the number is written out along one line, zero after zero, `\approx 0{,}000\ldots 017`; the zeros run off with a counter 45 above them.<br>8. At "How can the most likely" [Ինչպե՞ս կարող է] everything but the red block dims.<br>9. At "what do we get instead" [ի՞նչ ենք ստանում] an empty INK frame of the same size beside it, with a question mark. | `p = 0{,}1`; ≈ 0,35; ≈ 0,000...017 with 45 zeros |
| `ladder` | The same ten patients again. Let us replace one negative by a positive: the report becomes nine times rarer, because instead of nine tenths we multiply by one tenth. But there are ten such reports, and together they make thirty-nine percent. A report with two positives is nine times rarer still, but there are forty-five of them. With three positives, nine times again, and there are a hundred and twenty of them. So what we get is decided by two things: how many such reports there are, and how rare one of them is. | 1. At "The same ten patients" [նույն տասը պացիենտը] the axis with the shares 0; 0,1; 0,2; 0,3 and the first column, RED; over it the strip of ten −.<br>2. At "replace one negative" [Մեկ բացասականը փոխարինենք] one − of the strip turns over into +; the strip keeps its ten cells. At "nine times rarer" [ինն անգամ ավելի հազվադեպ] a copy of the red column shrinks to a ninth, slides over to 0,1 and turns INK: one block.<br>3. At "instead of nine tenths" [ինը տասներորդի փոխարեն] the products `0{,}9^{10}` and `0{,}1\cdot 0{,}9^{9}` above the two columns, the changed factor framed.<br>4. At "there are ten such reports" [տասն են] ten equal blocks stack up to the full column, each with its own little strip; ORANGE '10'.<br>5. At "thirty-nine percent" [երեսունինը տոկոս] `\approx 0{,}39` on top; the column stands above the red one.<br>6. At "nine times rarer still" [ևս ինն անգամ] one block of the third column, enlarged beside it; at "forty-five" [քառասունհինգն են] the stack and ORANGE '45'.<br>7. At "nine times again" [նորից ինն անգամ] one block of the fourth column; at "a hundred and twenty" [հարյուր քսանն են] the stack and ORANGE '120'.<br>8. At "decided by two things" [որոշում են երկու բան] the line 'how many × how rare one is', ORANGE and BLUE, with the four products lit one after the other. The note 'first four columns; the rest together 0,0128' stays small and MUTED. | one report: ≈ 0,3487; ≈ 0,0387; ≈ 0,0043; ≈ 0,0005; how many: 1; 10; 45; 120; together: ≈ 0,3487; ≈ 0,3874; ≈ 0,1937; ≈ 0,0574; the rest ≈ 0,0128 |
| `ask` | Now a thousand patients. About how many positives will there be in tomorrow's report? First option: zero, because the all-negative report is the most likely one. Second: about a hundred, because on average every tenth is positive. Third: about five hundred, because most of the possible reports look like that. Pause the video and think. | 1. At "a thousand patients" [հազար պացիենտ] the columns fade, only the empty axis stays, without any bell.<br>2. At "About how many positives" [Մոտավորապես քանի՞ դրական] the question card.<br>3. At "First option" [Առաջին տարբերակ] option a, at "Second" [Երկրորդ] option b, at "Third" [Երրորդ] option c, each with its short reason; a small mark on the axis at 0, at 0,1 and at 0,5, all three alike and MUTED.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 5 s of thinking time with a slow ring. | options 0, about 100, about 500 |
| `part` | Orange shows what part of the possible reports has this share of positives, white shows with what probability we get it. Let us add patients. Both bells get narrower in their places and part, and the red column disappears. At zero is the most likely report, but it is only one. Most of the possible reports are around one half, but they are so rare that even all of them together do not show up. And what we get is around one tenth. The right answer is about a hundred. | The first half of the test shot, with stops, and the answer to the card.<br>1. At "Orange shows" [Նարնջագույնը ցույց է տալիս] the ORANGE columns for n = 10, `C(n,k)/2^n`, 'the possible reports'; at "white shows" [սպիտակը] the INK ones, 'what we get', the RED one among them; one vertical scale with ticks for both.<br>2. At "Let us add patients" [Ավելացնենք պացիենտների թիվը] from the stop n = 10 to the stop 100 and on to 1000 (readouts only at the stops); the columns get finer, the ticks move with the scale.<br>3. At "the red column disappears" [կարմիր սյունն անհետանում է] the red column is gone; at the stop 1000 `\approx 1{,}7\cdot 10^{-46}` stands at its place.<br>4. At "At zero" [Զրոյում] the place 0 lights up RED and the card comes back small; at "only one" [ընդամենը մեկն է] an INK cross at a.<br>5. At "around one half" [մեկ երկրորդի շուրջն է] an ORANGE zone on the axis under the bell, from 401 to 599 positives, not a point: 'more than 99,99 % of all reports'; at "all of them together" [բոլորը միասին էլ] `\approx 3{,}5\cdot 10^{-138}` and an INK cross at c.<br>6. At "around one tenth" [մեկ տասներորդի շուրջն է] an INK zone under the other bell, at "The right answer" [Ճիշտ պատասխանը] the check at b and the caption 'one axis, three different places'. | n = 10, 100, 1000; ≈ 1,7·10^-46; 401 to 599: more than 99,99 % of the reports, together ≈ 3,5·10^-138; ticks of the scale |
| `surprise` | Let us measure rarity in bits. The smaller the probability of a result, the greater its surprise: one half is one bit, one eighth is three bits. It is the logarithm of the probability to base two, with the opposite sign. A positive result is about three point three bits, and a negative one, which we expect, only about zero point one five bits. | 1. At "in bits" [բիթերով] the bells fade; a vertical BLUE scale of bits, 0 to 4, on the left.<br>2. At "one half" [մեկ երկրորդը] a square halved once, the mark 1 lights up on the scale; at "one eighth" [մեկ ութերորդը] halved three times, the mark 3.<br>3. At "the logarithm" [լոգարիթմն է] `-\log_2 u = \log_2\tfrac1u`, under u 'the probability of this result' (not p, which is taken); the name 'surprise'.<br>4. At "A positive result" [Դրական արդյունքը] a tall BLUE bar, 3,32, with a + under it; at "a negative one" [բացասականը] a very low bar, 0,152, with a −. The two bars stay for the next beat. | `\log_2\tfrac1u`; 1/2: 1 bit; 1/8: 3 bits; ≈ 3,32; ≈ 0,152 |
| `average` | The patients are independent, so the probabilities multiply and the surprises add up. Let us divide the surprise of a random report by the number of patients. We get an average. When there are many patients, with high probability it is close to its expected value; this is the law of large numbers. The expected value is about zero point four seven bits and is called entropy. | 1. At "The patients are independent" [Պացիենտներն անկախ են] a report of ten cells; over every cell its bar, a low or a tall one.<br>2. At "the surprises add up" [զարմանքի բիթերը՝ գումարվում] the bars slide together end to end into one long bar.<br>3. At "a random report" [Պատահական հաշվետվության] the word 'random' at the strip; at "by the number of patients" [պացիենտների թվի վրա] the long bar is poured evenly over the ten cells: one level.<br>4. At "When there are many patients" [Երբ պացիենտները շատ են] this one report leaves the screen; in its place the distribution of the average over all reports, an INK haze over the scale of bits, at the stops n = 10, 100, 1000 narrower and narrower. So nobody sees one report settling down.<br>5. At "with high probability" [մեծ հավանականությամբ] the narrow haze at n = 1000 pulses; at "the law of large numbers" [մեծ թվերի օրենքն է] its name.<br>6. At "The expected value" [Մաթսպասումը] a dashed INK line and `0{,}1\cdot 3{,}32+0{,}9\cdot 0{,}152\approx 0{,}469`; at "called entropy" [կոչվում է էնտրոպիա] the name and `H`.<br>7. Without words, held 1 s: the RED level of the all-negative report, 0,152, far below H. | ≈ 3,32; ≈ 0,152; `H` ≈ 0,469 |
| `roof` | And how many reports are there? Let us measure this in bits too: divide the logarithm of the number by n. For every share we get an orange point, and not one point is above this curve. Why? Imagine other independent patients, whose probability of being positive is exactly our share. For them these reports are equally likely, and the sum of the probabilities is not greater than one. From this we get the upper bound of the number, and the height of the curve is the entropy of those patients. | 1. At "how many reports" [քանի՞սն են հաշվետվությունները] back to the axis with both bells for n = 1000; the bell of what we get sinks into the low strip, the ORANGE bell rises on its own axis.<br>2. At "the logarithm of the number" [քանակի լոգարիթմը] **one column alone**, 500 positives: its share of all reports, 0,025, turns into the number `\binom{1000}{500}`, then into `\tfrac1{1000}\log_2\binom{1000}{500}\approx 0{,}995`; its top travels to this height while the scale of bits comes in and the old scale goes out.<br>3. At "For every share" [Յուրաքանչյուր մասնաբաժնի համար] all the others follow it: the bell opens into the arch, its name changes from 'the possible reports' to 'how many', n goes back to 100. At "an orange point" [նարնջագույն կետ] the stop n = 100: the 101 dots.<br>4. At "not one point is above" [ոչ մի կետ այս կորից վերև չէ] the curve is drawn over the dots from left to right, a new object; at both ends it meets them, `h(0)=h(1)=0`.<br>5. At "Imagine other independent patients" [Պատկերացնենք ուրիշ անկախ պացիենտների] one dot is picked, `q=k/n`; a second small row of figures with q on each, 'other patients, independent'.<br>6. At "equally likely" [հավասարահավանական են] one block stands for one report: `q^k(1-q)^{n-k}=2^{-n\,h(q)}`; at "not greater than one" [մեկից մեծ չէ] `C(n,k)\cdot 2^{-n\,h(q)}\le 1`.<br>7. At "the upper bound" [վերին եզրը] `\tfrac1n\log_2 C(n,k)\le h(q)`, the dot and the curve above it pulse.<br>8. At "the height of the curve" [կորի բարձրությունն] `h(q)=-q\log_2 q-(1-q)\log_2(1-q)` beside the curve. | column at 0,5: ≈ 0,025, then ≈ 0,995; `h(q)`; `h(0)=h(1)=0`; ticks 0,5; 1; 1,5 bits |
| `gap` | And how rare is one report? Every further positive adds the same number of bits, so this is a straight line. Let us look at one fifth. Multiply the number by the probability of one: in bits this is the difference between the line and the point, about sixty-nine thousandths of a bit per patient. So with a thousand patients the probability of all these reports together is about two to the minus sixty-nine. For the proof the smaller difference is enough, from the curve to the line. | 1. At "how rare is one report" [որքա՞ն հազվադեպ է] a BLUE dot at the share 0, 0,152 high, with a RED ring: all negative; the axis name 'bits per patient' pulses.<br>2. At "adds the same number of bits" [ավելացնում է նույնքան բիթ] BLUE steps to the right, one per positive, each `\tfrac1n\log_2 9` high; at "a straight line" [սա ուղիղ է] they become the line `s(q)`, which leaves the picture at the top with an arrow.<br>3. At "at one fifth" [մեկ հինգերորդին] the stop n = 1000 and a thin guide at 0,2; the point of the line and the dot under it light up.<br>4. At "Multiply the number" [Քանակը բազմապատկենք] ORANGE and BLUE as a product of powers of two; at "between the line and the point" [ուղղի և կետի տարբերությունն է] line minus point, in this order: 0,786 minus 0,717, a BLUE string between them.<br>5. At "with a thousand patients" [հազար պացիենտի դեպքում] `1000\cdot 0{,}069\approx 69`, at "two to the minus" [երկուսի մինուս] `\approx 2^{-69}`.<br>6. At "the smaller difference" [ավելի փոքր տարբերությունը] the string gets shorter, from the curve to the line, 0,064: `\le 2^{-64}`. | at 0,2: line ≈ 0,786, point ≈ 0,717, difference ≈ 0,069; `\approx 2^{-69}`; from the curve ≈ 0,064; `\le 2^{-64}` |
| `touch` | And now the most important. The line touches the curve at one point, at one tenth. There both have the same height, the entropy, and the same slope. And the curve bends downwards everywhere, so at all other places the line is above the curve. What we get is around this very point. | The heart of the test shot, slower.<br>1. At "the most important" [ամենակարևորը] everything but the line and the curve dims a little.<br>2. At "touches the curve" [շոշափում է] the touching point lights up with a ring.<br>3. At "the same height" [նույն բարձրությունը] `s(0{,}1)=h(0{,}1)=H`. At "the same slope" [նույն թեքությունը], still on the main axes, a short piece of common direction through the point: `s'(q)=\log_2 9`, `h'(q)=\log_2\tfrac{1-q}{q}`, at 0,1 both `\log_2 9`.<br>4. At "bends downwards" [ճկվում է դեպի ներքև] the lens opens out of the point, the line is laid flat, the curve comes off it on both sides.<br>5. At "above the curve" [կորից վերև է] the lens closes, BLUE strings open from the touching point to both sides.<br>6. At "around this very point" [այս կետի շուրջն է] a light falls from the touching point into the strip and the whole bell of what we get lights up, from foot to foot; caption 'What we get is around this point'. | `H` ≈ 0,469; slope `\log_2 9` ≈ 3,17 |
| `band` | Near this point the difference is very small, but n multiplies it. Around one tenth let us take a band of any width and not change it any more. Outside the band the difference is not smaller than this number, and by the number of positives there are only n plus one kinds of reports. So the total probability of those outside tends to zero. The band stays in place, and what we get becomes narrower and narrower inside it. But the probability of exactly a hundred positives is only about four percent. | 1. At "very small" [շատ փոքր է] the strings next to the point, very short; at "n multiplies it" [բազմապատկում է այն] `2^{-n\cdot\text{gap}}` at one of them (the word in Armenian).<br>2. At "a band of any width" [ցանկացած լայնության շերտ] the INK band rises from the axis through both storeys; its edges slide out and in once and stop at `0{,}1\pm 0{,}0315`.<br>3. At "not smaller than this number" [այս թվից փոքր չէ] the lens, now on the two edges of the band: 0,0089 on the left, 0,0073 on the right; the smaller one gets the name `\delta>0`, and a thin line at this height runs outwards under the strings outside.<br>4. At "n plus one kinds" [էն գումարած մեկն են] the dots outside light up, `n+1`; at "tends to zero" [ձգտում է զրոյի] `(n+1)\cdot 2^{-n\delta}\to 0`.<br>5. At "The band stays" [Շերտը մնում է տեղում] from the stop n = 100, 'inside the band' 76 %, to the stop n = 1000, 99,9 %: the band stands still, the bell narrows inside it, the dots rise to the curve.<br>6. At "exactly a hundred" [ճիշտ հարյուր դրականի] the single column at 100 is picked out, 4,2 %. | band ≈ 0,0315 on each side of 0,1; gaps at its edges ≈ 0,0089 and ≈ 0,0073; `\delta`; n = 100: ≈ 76 %; n = 1000: ≈ 99,9 %; exactly 100: ≈ 4,2 % |
| `typical` | A report is typical if its surprise per patient differs from the entropy by no more than epsilon. Let us take epsilon as one tenth of a bit. With a thousand patients the typical reports are those with sixty-nine to a hundred and thirty-one positives, and their total probability is about ninety-nine point nine percent. The single probabilities can differ by a huge factor; only the average surprise is about the same. And the all-negative report is not typical in our example: it surprises far too little. | 1. At "is typical" [տիպական է] the word 'typical report' over the band.<br>2. At "differs from the entropy" [էնտրոպիայից տարբերվում է] on the BLUE line the piece between `H-\varepsilon` and `H+\varepsilon`; at "no more than epsilon" [ոչ ավելի, քան էպսիլոնով] `\varepsilon>0`, and the two heights are carried down to the edges of the band: it is the same band.<br>3. At "one tenth of a bit" [մեկ տասներորդ բիթ] `\varepsilon=0{,}1`, heights 0,369 and 0,569.<br>4. At "sixty-nine" [վաթսունինից] the marks 69 and 131, just inside the edges of the band (these are at 68,45 and 131,55 in numbers of positives); at "ninety-nine point nine" [իննսունինն ամբողջ ինը] 99,9 %.<br>5. At "by a huge factor" [հսկայական թվով անգամ] one report at each mark, `\approx 2^{-371}` and `\approx 2^{-567}`, and the same definition once more for the probability: `2^{-n(H+\varepsilon)}\le P\le 2^{-n(H-\varepsilon)}`. It stays small in a corner for the next beats.<br>6. At "is not typical in our example" [մեր օրինակում տիպական չէ] `p=0{,}1`, `\varepsilon=0{,}1` light up, then the RED point, 0,152, outside the piece. | `\varepsilon=0{,}1`; ≈ 0,369; ≈ 0,569; 69; 131; ≈ 99,9 %; `\approx 2^{-371}`; `\approx 2^{-567}`; ≈ 0,152 |
| `few` | We need this for data compression. To write a thousand results as they are, a thousand bits are needed. But the probability of every typical report has a lower bound, and of all of them together it is not greater than one. So their number has an upper bound, and it is much smaller than the number of all possible reports. | 1. At "data compression" [տվյալների սեղմման] the picture shrinks to the left; on the right a strip of a thousand cells, 1000 bits.<br>2. At "has a lower bound" [ունի ստորին եզր] the left half of the definition from the corner: `P\ge 2^{-n(H+\varepsilon)}`; blocks of at least this size.<br>3. At "not greater than one" [մեկից մեծ չէ] a frame of area 1, 'at most 1'; the blocks lie in it with clear room left over.<br>4. At "an upper bound" [վերին եզր] 'how many' `\le 2^{\,n(H+\varepsilon)}` (a row of parts), for n = 1000 `\le 2^{569}`.<br>5. At "much smaller" [շատ փոքր է] `2^{569}` beside `2^{1000}`. | 1000 bits; `2^{-n(H+\varepsilon)}`; `\le 2^{569}`; `2^{1000}` |
| `code` | Let us number only the typical ones. Counting them directly, we see that five hundred fifty-six bits are enough. At the beginning we write one more bit: is the report typical or not? If it is not typical, we then write it as it is. The receiver knows from the first bit how much is left, and nothing is lost. On average we send about five hundred fifty-seven bits instead of a thousand. And for a small epsilon and a long enough report the average per patient is as close to the entropy as we like. | 1. At "Let us number" [Համարակալենք] the reports of the band get numbers 1, 2, 3, ...; at "Counting them directly" [Ուղղակի հաշվելով] the sum over the band, `M=\sum_{k=69}^{131}\binom{1000}{k}`, and `2^{555}<M<2^{556}`; at "five hundred fifty-six" [հինգ հարյուր հիսունվեց] the strip of 1000 cells shrinks to 556.<br>2. At "one more bit" [ևս մեկ բիթ] one cell in front, INK: `1` and 556 cells.<br>3. At "If it is not typical" [Եթե տիպական չէ] a second strip under it: `0` and 1000 cells, MUTED.<br>4. At "knows from the first bit" [առաջին բիթից գիտի] the first cells pulse, then both strips are read back.<br>5. At "On average" [Միջինում] the words 'on average' framed and `557\cdot P+1001\cdot(1-P)\approx 557{,}4` (P is the probability of the band); two bars, 1000 and 557,4.<br>6. At "for a small epsilon" [փոքր էպսիլոնի] the bars per patient, a dashed line at H, and over them the bound `H+\varepsilon+\tfrac2n+(1-P)`. At "a long enough report" [բավականաչափ երկար] ε = 0,1 stays while n grows: the last two terms go to 0. Then ε = 0,01, and n grows again: the bound comes down to just above H. | 1 + 556 = 557; 1 + 1000 = 1001; `2^{555}<M<2^{556}`; on average ≈ 557,4; `H+\varepsilon+\tfrac2n+(1-P)`; ε = 0,1, then 0,01 |
| `not_fewer` | And if all the numbers have four hundred bits? In the best case we give them to the most likely reports, starting from the left. They run out at eighty-one positives, at the left foot of the bell, and cover about two percent of the probability. It is always so when there are fewer bits per patient than the entropy: for long reports the atypical ones together are not likely, and each of the typical ones is far too rare. | 1. At "four hundred bits" [չորս հարյուր բիթանո՞ց] a new heading 'all numbers of one length', the average bars go; the bell of what we get for n = 1000 over the shares 0 to 0,2 (its axis is stretched, the ticks move); `2^{400}` numbers as a jar of light on the left.<br>2. At "starting from the left" [ձախից սկսած] the light is poured in from 0 to the right, report after report.<br>3. At "eighty-one positives" [ութսունմեկ դրականի վրա] it stops at 81, about 32 % of this column filled; the bell stands almost untouched.<br>4. At "about two percent" [մոտ երկու տոկոսը] 1,9 %.<br>5. At "fewer bits per patient than the entropy" [էնտրոպիայից քիչ են] the general case: on the scale of bits a mark `R<H`; 'choose' `0<\varepsilon<H-R` (not the 0,1 of before: here H − R is only 0,069).<br>6. 'What the numbers cover' `\le (1-P)+2^{-n(H-\varepsilon-R)}`. At "the atypical ones together" [ոչ տիպականները միասին] the first term with its own arrow to 0; at "each of the typical ones" [տիպականներից յուրաքանչյուրը] the second as `2^{nR}\cdot 2^{-n(H-\varepsilon)}`, with its own arrow to 0. | `2^{400}`; 81; about 32 %; ≈ 1,9 %; `R=0{,}4<H`; `0<\varepsilon<H-R`; `(1-P)+2^{-n(H-\varepsilon-R)}\to 0` |
| `takeaway` | Let us sum up. What we get is decided by how many reports there are and how rare they are. The line touches the curve at one point, and what we get is around it. In our example the most likely report is not typical. The entropy says how many bits per patient are enough on average. And if all the numbers are shorter than that, long reports are almost always left without a number. | The takeaway card (below), beside the still main picture; every line lights up its part of the picture.<br>1. At "decided by" [որոշում են] line 1.<br>2. At "touches the curve" [շոշափում է մեկ կետում] line 2.<br>3. At "In our example" [Մեր օրինակում] line 3, with `p=0{,}1`, `\varepsilon=0{,}1`.<br>4. At "enough on average" [միջինում քանի բիթն է բավական] line 4.<br>5. At "shorter than that" [դրանից կարճ են] line 5. | `p=0{,}1`; `\varepsilon=0{,}1`; `H` ≈ 0,469 |
| `task_ask` | Now it is your turn. Again a thousand patients, but each is positive with probability one half. Where does the line touch the curve now? And if we give all the numbers of nine hundred ninety-nine bits to different reports, which part of them is left without a number? Pause the video and think. | 1. At "your turn" [ձեր հերթն է] the task card; the ORANGE curve alone, no line.<br>2. At "probability one half" [մեկ երկրորդ հավանականությամբ] `p = \tfrac12`, `n = 1000`.<br>3. At "Where does the line" [Որտե՞ղ է հիմա ուղիղը] question 1; at "to different reports" [տարբեր հաշվետվությունների] question 2 with 'every number to a different report'.<br>4. At "Pause the video" [Դադար տվեք] the pause sign, then 6 s of thinking time. | `p = \tfrac12`; 1000; 999 |
| `task_answer` | Positive and negative are now equally surprising, one bit each. So the line is horizontal and touches the curve at the top, at one half. The entropy is one bit too, so all reports are typical. Even the all-negative one: now it is as likely as the others. The numbers that are one bit shorter are half as many, so exactly half of the reports is left without a number. | 1. At "one bit each" [մեկական բիթ] the two bars of `surprise`, now equal, 1 and 1.<br>2. At "horizontal" [հորիզոնական է] the new flat BLUE line comes down onto the curve; at "at the top" [գագաթում] the touching point at 0,5.<br>3. At "The entropy is one bit too" [Էնտրոպիան էլ է մեկ բիթ] `s(q)=1=H` for every q; at "all reports are typical" [բոլոր հաշվետվությունները տիպական են] the band opens to the whole axis.<br>4. At "Even the all-negative one" [Նույնիսկ «բոլորը բացասական»] the RED point on the line; at "as likely as the others" [մյուսների չափ հավանական է] `2^{-1000}` at it and at one more report.<br>5. At "half as many" [երկու անգամ քիչ են] `2^{999}` numbers and `2^{1000}` reports as two bars, one half as long; at "exactly half" [ճիշտ կեսը] the empty half is framed. Held 1,5 s. | 1 bit; `2^{-1000}`; `2^{999}` of `2^{1000}`: one half |
| `closing` | A question to think about at home, write the answer in the comments. Let the probability of a positive result be one hundredth and epsilon one tenth of a bit. As the number of patients grows, the probability of the all-negative report tends to zero. Can it be typical all the same? | 1. At "A question to think about" [Մի հարց տանը մտածելու համար] the closing card.<br>2. At "one hundredth" [մեկ հարյուրերորդ] `p = 0{,}01`, at "epsilon" [էպսիլոնը] `\varepsilon = 0{,}1`; both stay to the last frame.<br>3. At "tends to zero" [ձգտում է զրոյի] a RED strip of − that gets longer and paler.<br>4. At "typical all the same" [այնուամենայնիվ տիպական] the question, with the two values above it. Held 2 s, unanswered, with 'write the answer in the comments'. | `p = 0{,}01`; `\varepsilon = 0{,}1` |

## The question card (`ask`)

'About how many positives will there be in tomorrow's report?' (n = 1000, p = 0,1). No bell is on the screen, and the three
marks on the axis look alike.

| option | what it says | why it is wrong or right |
|--------|--------------|--------------------------|
| a | 0: the all-negative report is the most likely one | tempting because it is true about one report. But it is only one, with probability about 1,7·10^-46; there are so many others that one of them comes |
| b | about 100: on average every tenth is positive | right: 69 to 131 positives have probability about 99,9 %. "About", because exactly 100 has only 4,2 % |
| c | about 500: most of the possible reports look like that | tempting because it is true about the number of reports: more than 99,99 % of all 2^1000 reports have 401 to 599 positives. But all these reports together have a probability of about 3,5·10^-138 |

## Takeaway card

1. what we get = **how many** × **how rare one is** (ORANGE × BLUE);
2. the line touches the curve at one point; what we get is around it;
3. in our example (p = 0,1, ε = 0,1) the most likely report is not typical;
4. about H bits per patient are enough **on average**;
5. if all the numbers are shorter than that, long reports are almost always left without a number.

Lines 4 and 5 are two different claims: 4 is about an average length, 5 about numbers of one fixed length. The card does not say
that no code has a smaller average length; that would need one more step, which the video leaves out.

## Final task (`task_ask`, `task_answer`)

1000 independent patients, p = 1/2. (1) The line is flat at height 1 and touches the curve at its top, q = 1/2. (2) There are
2^999 numbers of 999 bits, each given to a different report, for 2^1000 reports: half of the reports are left without a number.
Every report has the surprise 1 bit per patient, which is H, so every report is typical, "all negative" too. Likely wrong
answer to (2): "about one thousandth", because one bit of a thousand is missing.

## Closing question (`closing`)

p = 0,01 and ε = 0,1: can the all-negative report be typical, although its probability tends to 0? The answer (yes: 0,0145 bits
per patient against H ≈ 0,0808) is never shown or said.

## Words on screen (Armenian)

| where | text |
|-------|------|
| names of the objects | «հնարավոր հաշվետվությունները» (ORANGE bell), from `roof` on «քանիսն են» (ORANGE), «որքան հազվադեպ է մեկը» (BLUE), «ինչ ենք ստանում» (INK) |
| red report | «բոլորը բացասական» |
| axes | «դրականների մասնաբաժինը», «բիթ՝ մեկ պացիենտի հաշվով», «պացիենտների թիվը» |
| `hook` | «հաշվետվություն» |
| `ladder` | «քանիսն են × որքան հազվադեպ է մեկը», «առաջին չորս սյունը, մնացածը միասին՝ 0,0128» |
| `ask` | «Մոտավորապես քանի՞ դրական կլինի», «ա) 0. ամենահավանականն է», «բ) մոտ 100. միջինում յուրաքանչյուր տասներորդը», «գ) մոտ 500. այդպիսիններն ամենաշատն են», «Դադար տվեք և մտածեք» |
| `part` | «բոլոր հաշվետվությունների ավելի քան 99,99 %-ը», «Մեկ առանցք, երեք տարբեր տեղ» |
| `surprise`, `average` | «այս արդյունքի հավանականությունը», «զարմանք», «պատահական հաշվետվություն», «մեծ թվերի օրենք», «էնտրոպիա» |
| `roof` | «ուրիշ պացիենտներ, անկախ» |
| `touch` | «Ուղիղը կորին շոշափում է մեկ կետում», «Ինչ ստանում ենք, այս կետի շուրջն է» |
| `band`, `typical` | «տարբերություն», «շերտի մեջ», «ճիշտ 100 դրական», «տիպական հաշվետվություն», «մեր օրինակում» |
| `few`, `code` | «քանիսն են», «ամենաշատը 1», «տիպական», «ոչ տիպական», «միջինում» |
| `not_fewer` | «Բոլոր համարները՝ 400 բիթ», «ընտրենք», «ծածկված մասը», «առանց համարի» |
| `takeaway` | «Ամփոփում», «1. Ինչ ստանում ենք = քանիսն են × որքան հազվադեպ է մեկը», «2. Ուղիղը կորին շոշափում է մեկ կետում. ինչ ստանում ենք, դրա շուրջն է», «3. Մեր օրինակում ամենահավանական հաշվետվությունը տիպական չէ», «4. Միջինում բավական է մոտ H բիթ մեկ պացիենտի հաշվով», «5. Եթե բոլոր համարները դրանից կարճ են, երկար հաշվետվությունները գրեթե միշտ մնում են առանց համարի» |
| `task_ask` | «Ձեր հերթն է», «1. Որտե՞ղ է ուղիղը շոշափում կորին», «2. 999 բիթանոց յուրաքանչյուր համար՝ ուրիշ հաշվետվության. ո՞ր մասը կմնա առանց համարի» |
| `closing` | «Մի հարց տանը մտածելու համար», «Կարո՞ղ է «բոլորը բացասական» հաշվետվությունը տիպական լինել», «Պատասխանը գրեք մեկնաբանություններում» |

## Length

18 beats, 7568 Armenian characters. The two linear algebra videos came out at 717 and 706 characters a minute with all their
pauses and holds, thinking time not counted; at 710 this script is 10:40, **about 10:51 with the 11 s of thinking time** (5 + 6);
at the slower of the two rates 10:54.

Cut from the voice of version 1: the beat `answer` with "why is it exactly one tenth that wins?" (its reasons are now said once,
in `part`); "already more" in `ladder`; "three different places on one axis" in `part` (caption); the surprise of the
all-negative report in `average` (RED level on screen); "sixty-nine bits" in `gap` and "two to the four hundred" in `not_fewer`
(both on screen).

If it must be shorter still: the sentence about exactly a hundred positives in `band` (on screen anyway), then "and nothing is
lost" in `code`.

## What the build does differently

`animations/scenes/typical_narrated.py` (one method per beat, all Armenian words in the table `W` at its top) with the big picture
in `typical_stage.py`. The voice is as above; these things on screen are not as in the table:

- `hook`: the number is written out in full, all 45 zeros, not with dots.
- `ladder`: the probability of one report stands as a product, `10 · 0,1 · 0,9^9 ≈ 0,3874`, not as a rounded decimal (120 times
  0,0005 is not 0,0574 for somebody who checks). Beside the columns all 10, 45 and 120 reports are listed as rows of dots.
- `ask`: shorter words on the card.
- `part`: the outline is a smooth curve between the stops, no columns at all, so no comb and no column at an impossible share.
- `hook`, end: the two reports in question have their names under them, "all negative" with `≈ 1,7 · 10^-46`, and "what we get" under
  the question mark.
- `average`: one narrowing from n = 10 to n = 1000, without a stop at 100, because its sentence is short.
- `roof`: 100 patients come back with a reason on screen, "100 patients, so that the points can be seen". The sum of at most 1 is
  shown with equal squares in a box, one square for one report, as later in `few`. Both boxes are drawings of the argument: how full
  they are is not to scale.
- `gap`, `touch`: a small window shows the gap enlarged. The slope of the curve is worked out at 0,1 only:
  `h'(0,1) = log2(0,9/0,1) = log2 9`.
- `gap`, end: the smaller gap is worked out too, `0,786 - 0,722 ≈ 0,064` and `1000 · 0,064 ≈ 64`, so the bound `2^-64` has a source.
- `band`: the bound has its subject, "outside the band", and stays on the screen while the bell narrows.
- `typical`: a light walks along the line from 69 to 131 positives.
- `band` to `typical`: the picture comes closer, the shares 0 to 0,25 fill the axis. The bell narrows from n = 100 to n = 1000 at full
  height, both percentages stay beside it as a small table.
- `few`: the thousand bits are shown as one bit for each result, + is 1 and − is 0.
- `code`: a few rows of the numbered list; the bound for the average per patient is a bar whose parts shrink.
- `not_fewer`: the `2^400` numbers are ORANGE, because they are a "how many"; the jar empties at the true rate, so almost all of them
  go to the last few numbers of positives before 81.
- `takeaway`: a card of five lines with small pictures; the big picture is not on the screen.
- `closing`: where to write the answer is on the card from the start; the probability of the report is shown as `0,99^n → 0`.
- all beats (round of 24 December 2026): the picture answers the voice. What is named gets light for a moment, a light runs along a curve, a
  row or a strip that is already there, two equal things light up together. Helpers `halo`, `walk`, `comet`, `flight`, `nod`, `moment` in
  `typical_stage.py`; nothing new stands on the screen afterwards. In `task_ask` each line of the second question comes with its words.

**With the recorded voice (24 December 2026):** 578 s of speech. New silent holds, so that nothing is hurried: 1,5 s before `roof` (the two
bells come back first), after the last word 0,6 s in `hook`, 0,5 s in `gap`, 1,0 s in `few`, and 0,8 s more after the last number of `average`. In
`roof` the number of reports goes straight into its logarithm, without a step in between. The closer view of `band` starts in the silence before
its first word. That every picture comes with its words is checked with `tools/non_essential/cue_check.py`.

## Notes for the build

- **n = 30 is left out.** The brief names 10, 30, 100, 1000. The scene refines one grid of shares, 10, 20, 100, 200, 1000: old
  columns stay in place and get narrower, new ones grow between them. 30 does not divide 100, so with it every column would have
  to slide sideways or be cross-faded. Only the stops 10, 100 and 1000 are data; between them the Gamma function continues the
  factorials for the motion, and no number is on the screen (at n = 15, for example, no report has a share of exactly one half,
  although the moving picture still has a column there).
- **Two orange quantities.** The bell is `C(n,k)/2^n`, the part of the possible reports; the dots are `(1/n) log2 C(n,k)`, the same
  numbers as `1 + (1/n) log2` of the bell. The change of scale is shown on one column first. The curve `h(q)` is a new object: the
  upper bound of the dots, not a transformed bell.
- **The curve in both videos:** in the test shot the share 0 to 1 is 11,3 units wide and one bit is 2,20 units high (5,1 to 1),
  ORANGE, line weight 4,2 with a soft glow. `evidence/` should use the same.
- **Line and dots at 0,1.** For n = 100 the dot is at 0,440 and the curve at 0,469; at n = 1000 0,464. The touching point is
  drawn on the curve, never on the dot.
- `average`: the haze is the bell of what we get, turned on its side: the share k/n has the average surprise `s(k/n)`, so its
  height is exact and needs no random report.
- `band`: `(n+1)·2^(-nδ)` is a bound for long reports. With δ ≈ 0,0073 it is still about 6 at n = 1000 and falls below 0,001 only
  at about n = 3000, so it is never shown with n = 1000 put in; the exact part outside at n = 1000 is about 0,09 %.
- `not_fewer`: a stretched axis (0 to 0,2) is needed, or the light at the foot of the bell is not visible: at n = 1000 the bell
  is only 0,06 wide. The general bound is for long reports too: with ε = 0,03 its first term is still 0,316 at n = 1000.
- `code` speaks of an average, `not_fewer` of a fixed length. The heading changes and the average bars leave the screen, so that
  the two budgets are never seen together.
- The caption 'What we get is exactly under this point' of the test shot is not used in the full scene.
