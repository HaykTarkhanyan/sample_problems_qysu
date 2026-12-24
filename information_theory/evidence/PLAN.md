# Can evidence make a judge less certain? Script, version 2 (2026-12-23)

What is said and what happens on the screen, from `BRIEF.md`. Version 2 follows the independent review
`reviews/2026-12-23_codex_script.md` (its table says what was done with each finding) and the owner's decision that evidence is
«վկայություն»: a witness says something. The Armenian narration is `animations/narration/evidence.hy.json` (same keys).
`check_numbers.py` checks every formula below in its own beat, the decimals spoken in words, the anchor phrases in both languages
and the length; it only reads and prints. Exact coordinates and sizes are decided in the build.

**Working title:** «Կարո՞ղ է վկայությունը մեծացնել անորոշությունը» (can testimony increase the uncertainty?).

**After the video the student can**

1. compute all entropies of a small joint table: of a row, of a column, their weighted averages, and of the pair;
2. say why one particular testimony may raise the uncertainty, while testimony on average cannot;
3. read H(X), H(X|Y) and I(X;Y) off one picture, on the curve and on the dome;
4. find the weight of an outcome from the balance and place the average on the segment.

**Source:** Ashot Harutyunyan, deck `L-5`: the table and the task of slide 15 ("Compute all possible entropies (how many?)"),
the court case of slide 24, the table of slide 41 (final task). The suspects, the curve and the dome are ours.

## Rules for the picture

- **Rigour is on the screen, the voice stays short.** Every condition is one small formula at the word it belongs to.
- **Colours.** ORANGE: the entropy curve and the dome. INK with a glow: the state before the testimony. BLUE: everything after it,
  the two new points with the letters A and B, the segment between them, and the average on it (a BLUE dot with an INK centre). RED:
  the gap, what the testimony gives, I(X;Y). MUTED: axes, triangle, guides, ghosts, suspects who are out. The check and the crosses on
  the question card are INK, because RED is an object here.
- **The panel.** As in the test shot, three live rows on the right: H(X) on top, I(X;Y) under it, H(X|Y) at the bottom, in the order in
  which the old point, the gap and the average stand above each other. Here with ≈ instead of the =.
- **Two decimals, and ≈ on every rounded entropy.** = is for exact values and for identities. With two decimals the sums and
  differences that are shown also agree when one computes with the rounded numbers.
- **Only the average carries the name H(X|Y).** The two ends are H(X|Y=A) and H(X|Y=B), at all times.
- **Every card shows two things from the start:** the figure of the culprit and, in the corner, what the witness says: 1A, 2A, 3A, 4B, 5B,
  6B in the first case, 1A, 1B, 1B, 1B, 2A, 3A in the second.
- **The five places** for the five entropies stand open from `count` to `both`, in a narrow strip; a place is filled when its number is
  found. They rest in `always` and `extremes`, where another witness speaks. Under the two conditional ones are small empty marks, two rows and two columns: what they are made of.
- **The suspects** are plain figures with a number, no faces; the witness is the same figure without a number, a little apart.
- The entropy curve looks as in the approved test shot, whose captions are not used here.

## Beats

Phrases in « » are anchors, copied from the Armenian text of the beat; the same place in the English text follows in " ". W1, W2, ...
are the words on the screen (table below).

<!-- beats:evidence -->
| key | narration (English, complete) | on screen |
|-----|-------------------------------|-----------|
| `hook` | There are six suspects, and exactly one of them is guilty. So far the probability of each is one sixth. The judge has to answer one question: is number one guilty? Rather not. Then a witness comes and says that the culprit is one of the first three. The witness is not mistaken, so three people are out. Is the judge now more certain about number one? | Six pale figures from the first frame.<br>1. «Վեց կասկածյալ կա» "six suspects" they light up from left to right.<br>2. «ճիշտ մեկն է մեղավոր» "exactly one of them is guilty" a thin ring runs along all six and does not stop at anyone.<br>3. «ամեն մեկի» "of each" the figures lift a little, one after the other.<br>4. «մեկ վեցերորդ է» "is one sixth" `1/6` under every figure.<br>5. «պատասխանի մեկ հարցի» "answer one question" the figures 2 to 6 step back into the pale.<br>6. «մեղավո՞ր է թիվ մեկը» "is number one guilty" number 1 steps forward, W1 above it.<br>7. «Ավելի շուտ» "Rather not" the `1/6` under number 1 swells once.<br>8. «գալիս է մի վկա» "a witness comes" the witness, with a closed slip.<br>9. «մեղավորն առաջին երեքից է» "the culprit is one of the first three" the slip opens, W2; a bracket over the first three.<br>10. «երեք հոգի դուրս մնացին» "three people are out" 4, 5, 6 turn into ghosts, their numbers go.<br>11. «ավելի վստա՞հ է» "more certain" a question mark in place of the number of figure 1; the title W3. |
| `measure` | Let us measure the uncertainty. If the probability of guilt is zero or one, we know the answer already: the uncertainty is zero. If it is one half, the two answers are equally likely, like the two sides of a fair coin: the uncertainty is the greatest, one bit. The other cases give this curve. This is the entropy of a yes-or-no question. Our point is at one sixth. | The flat picture of the test shot.<br>1. «Չափենք անորոշությունը» "measure the uncertainty" the two axes with their names W4 and W5, no number on the upright one.<br>2. «զրո է կամ մեկ» "zero or one" two points on the axis, at `0` and at `1`, over them what one knows there, W7 and W8.<br>3. «անորոշությունը զրո է» "the uncertainty is zero" the two points pulse, they are on the ground.<br>4. «մեկ երկրորդ է» "it is one half" a point goes along the axis from 0 to the middle, there the tick `1/2`.<br>5. «երկու պատասխանը» "the two answers" W7 and W8 come to the middle, equally far from it.<br>6. «հավասարահավանական են» "are equally likely" both swell together.<br>7. «համաչափ մետաղադրամի» "like the two sides" W7 and W8 become the two sides of a coin over the point.<br>8. «երկու կողմը» "fair coin" one side answers, then the other.<br>9. «անորոշությունն ամենամեծն է» "the uncertainty is the greatest" the point climbs to the top.<br>10. «մեկ բիթ» "one bit" the tick `1` on the upright axis, a thin line from it to the point.<br>11. «տալիս են այս կորը» "give this curve" the curve is drawn through the three points.<br>12. «հարցի էնտրոպիան է» "the entropy of" W6 beside the curve, and its name `h(p)`.<br>13. «մեկ վեցերորդում է» "at one sixth" the INK point lights up over `1/6`. |
| `height` | Where does this height come from? The less likely an answer is, the more it surprises. Let us measure the surprise: divide one by the probability and take the logarithm to base two. The surprise of the answer 'guilty' is log of six, that of 'not guilty' is log of six fifths. Entropy is the average surprise: the first has the weight one sixth, the second five sixths. We get about zero point six five bits. | 1. «այս բարձրությունը» "this height" the height from the axis to the point pulses; then the curve gets smaller on the left, the point stays lit.<br>2. «այնքան շատ է այն զարմացնում» "the more it surprises" two bars on the right, equally wide: a tall one for the rare answer, a low one for the likely one; under them how likely they are, `1/6` and `5/6`.<br>3. «Չափենք զարմանքը» "measure the surprise" a bright line grows along the edge of each bar, as high as it is.<br>4. «մեկը բաժանենք» "divide one by the probability" `1/p`, under it `p > 0`; then at the bars `1 : 1/6 = 6` and `1 : 5/6 = 6/5`.<br>5. «հավանականության վրա» "by the probability" the `1/6` and `5/6` under the bars swell, then the two divisions.<br>6. «երկու հիմքով լոգարիթմը» "the logarithm to base two" in front of it the logarithm: `log2 (1/p)`.<br>7. «պատասխանի զարմանքը» "The surprise of the answer" the tall bar lights up.<br>8. «լոգարիթմ վեց է» "is log of six" `log2 6 ≈ 2,58` in place of the 6 at the tall bar.<br>9. «պատասխանինը» "that of" the low bar lights up.<br>10. «լոգարիթմ վեց հինգերորդ» "log of six fifths" `log2 (6/5) ≈ 0,26` at the low one.<br>11. «միջին զարմանքն է» "is the average surprise" both bars light up together.<br>12. «կշիռը մեկ վեցերորդ է» "the weight one sixth" the tall bar takes the width `1/6`.<br>13. «հինգ վեցերորդ» "five sixths" the low bar takes the width `5/6`.<br>14. «Ստացվում է» "We get" the two bars level out like water: it is the height of the point; `1/6 · log2 6 + 5/6 · log2 (6/5) ≈ 0,65`. |
| `table` | Call the answer to the judge's question X, and the testimony Y. Imagine that we have not heard the witness yet: the witness can say A, the culprit is one of the first three, or B, one of the last three. Each card is one case with the probability one sixth. The cards fall into four cells, and one stays empty: number one is not among the last three. The numbers are not negative, and their sum is one, so this is a joint distribution. | 1. «նշանակենք իքս» "the judge's question X" `X` and the two columns W7, W8, small under them `X = 1`, `X = 2` as in the slides.<br>2. «վկայությունը՝ իգրեկ» "the testimony Y" `Y` at the side of the rows.<br>3. «դեռ չենք լսել» "not heard the witness yet" the slip closes, the ghosts are figures again.<br>4. «կարող է ասել ա» "can say A" row `A`, W9, small `Y = 1`.<br>5. «կամ բե» "or B" row `B`, W10, small `Y = 2`.<br>6. «Ամեն քարտ մեկ դեպք է» "Each card is one case" the six cards `1A`, `2A`, `3A`, `4B`, `5B`, `6B`, each `1/6`.<br>7. «բաժանվում են չորս վանդակի» "fall into four cells" the cards fly to their cells: 2A and 3A, then 1A, then 4B, 5B, 6B.<br>8. «մեկը դատարկ է մնում» "one stays empty" the empty cell: `0`, small beside it `0 · log2 0 = 0`.<br>9. «վերջին երեքի մեջ» "among the last three" the cards 4, 5, 6 lift a little, one after the other.<br>10. «դրանց գումարը մեկ է» "their sum is one" the cards of a cell melt into its number, `1/3`, `1/6`, `1/2`; under the table `1/3 + 1/6 + 1/2 + 0 = 1`.<br>11. «համատեղ բաշխում է» "a joint distribution" W11; the credit W27, small at the bottom right, stays through the next beat. |
| `count` | How many entropies can be computed from this table? We shall find five: of X, of Y, of the pair, and two conditional ones. One we know already. | The table stays.<br>1. «Քանի՞ էնտրոպիա» "How many entropies" W12.<br>2. «Կգտնենք հինգը» "We shall find five" five empty places open in a strip.<br>3. «իքսինը» "of X" the name `H(X)` on the first.<br>4. «իգրեկինը» "of Y" `H(Y)`.<br>5. «զույգինը» "of the pair" `H(X,Y)`.<br>6. «երկու պայմանական» "two conditional ones" `H(X\|Y)` with two small empty rows under it, `H(Y\|X)` with two small empty columns.<br>7. «Մեկն արդեն գիտենք» "One we know already" the first place is filled: `H(X) ≈ 0,65`. |
| `ask` | And here is the testimony: the culprit is one of the first three. Is number one guilty: how did the uncertainty of this question change? Did it fall, did it stay the same, or did it rise? Pause and think. | The curve with the old point small on the left; no new point, no divided row.<br>1. «Եվ ահա վկայությունը» "here is the testimony" the slip opens, W2.<br>2. «ինչպե՞ս փոխվեց» "how did the uncertainty" the question card, W1 and W13.<br>3. «Փոքրացա՞վ» "Did it fall" option 1.<br>4. «նույնը մնա՞ց» "stay the same" option 2.<br>5. «թե՞ մեծացավ» "or did it rise" option 3.<br>6. «Դադար տվեք» "Pause and think" the pause sign. The clip ends, then the thinking ring, 6 s, with the card in view. |
| `rises` | It rose. Take row A of the table and divide it by its sum, one half. The probability of guilt went from one sixth to one third. It came closer to one half, so the point climbed to about zero point nine two bits. Before, we were nearly sure that number one is not guilty, now not so much. | 1. «Մեծացավ» "It rose" the check at option 3, INK crosses at 1 and 2, the card fades; the slip goes over the table and gets its letter: A and W9.<br>2. «ա տողը» "row A" in one move row A comes out of the table while the rest dims.<br>3. «բաժանենք իր գումարի» "divide it by its sum" the row, a bar of length 1/2, stretches to length 1: `1/3 : 1/2 = 2/3`, `1/6 : 1/2 = 1/3`.<br>4. «մեկ երկրորդի վրա» "its sum, one half" the two divisions in writing.<br>5. «Մեղավոր լինելու» "The probability of guilt" the piece of the row for this answer and the head of its column light up.<br>6. «մեկ վեցերորդից» "from one sixth" the old point and its `1/6` answer.<br>7. «դարձավ մեկ երրորդ» "to one third" on the axis a BLUE foot walks from `1/6` to `1/3`.<br>8. «մոտեցավ մեկ երկրորդին» "came closer to one half" the tick `1/2` and a thin line to the top of the curve, until A has climbed.<br>9. «կետը բարձրացավ» "the point climbed" the BLUE point A climbs along the curve; the old point stays, `H(X) ≈ 0,65`.<br>10. «իննսուներկու հարյուրերորդական» "nine two bits" `H(X\|Y=A) ≈ 0,92`.<br>11. «Առաջ գրեթե վստահ» "Before, we were nearly sure" the old point answers.<br>12. «թիվ մեկը մեղավոր չէ» "number one is not guilty" a bright line on the axis from 0 to the old foot: so near.<br>13. «հիմա» "now" it stretches to the foot of A.<br>14. «ոչ այնքան» "not so much" a thin arrow from the old height up to the new one. |
| `who` | But three people are out, aren't they? That matters for another question, who is the culprit: of six answers three are left, and the uncertainty fell by exactly one bit. | Two questions side by side.<br>1. «դուրս մնացին» "are out" the six figures, three of them ghosts.<br>2. «ո՞վ է մեղավորը» "who is the culprit" W14 on the right beside W1 on the left; under it six equal bars.<br>3. «մնաց երեքը» "three are left" three equal bars, twice as high.<br>4. «ճիշտ մեկ բիթով» "exactly one bit" `log2 6 - log2 3 = 1` with an arrow down on the right; on the left an arrow up, `0,65 → 0,92`; W15. |
| `falls` | And if the witness said that the culprit is one of the last three? In row B the probability of guilt is zero. Number one is not guilty, no uncertainty is left. So the old point has split into two: one climbed, the other fell. | The curve with the old point and A.<br>1. «վերջին երեքի՞ց է» "one of the last three" the slip: B and W10.<br>2. «Բե տողում» "In row B" row B comes out and stretches: `1/2 : 1/2 = 1`, `0 : 1/2 = 0`.<br>3. «հավանականությունը զրո է» "is zero" the second division and the 0 of the table swell.<br>4. «Թիվ մեկը մեղավոր չէ» "Number one is not guilty" the bar, now one single piece, lights up.<br>5. «անորոշություն չի մնում» "no uncertainty is left" the BLUE point B leaves the old point and falls along the curve to 0: `H(X\|Y=B) = 0`. A does not move.<br>6. «հին կետը» "the old point" it answers.<br>7. «բաժանվեց երկուսի» "split into two" two thin BLUE arrows along the curve, from the old point to A and to B.<br>8. «մեկը բարձրացավ» "one climbed" A answers.<br>9. «մյուսն ընկավ» "the other fell" B answers. |
| `average` | As long as we have not heard the witness, let us ask: how much uncertainty will be left on average? The probability of each row is one half. The average of one third and zero is again one sixth: the testimony moves the probability, but not on average. With the same weights let us average the heights too. That is the point of the segment exactly under the old one, about zero point four six bits. This weighted average is called conditional entropy. | 1. «չենք լսել» "not heard" the slip is closed, A and B are equally bright.<br>2. «Երկու տողի հավանականությունն» "The probability of each row" the weights at the two points, `P(A) = P(B) = 1/2`.<br>3. «մեկ երկրորդ է» "is one half" the two equal weights and their formula light up together.<br>4. «Մեկ երրորդի և զրոյի» "one third and zero" the two places on the axis answer, first A, then B.<br>5. «նորից մեկ վեցերորդ է» "again one sixth" the axis as a balance with its support under the old point: `1/2 · 1/3 + 1/2 · 0 = 1/6`.<br>6. «տեղաշարժում է հավանականությունը» "moves the probability" two arrows on the axis, from the old foot to A and to B, and two lit points that run the same way.<br>7. «բայց ոչ միջինում» "but not on average" the points run back to the support, the arrows go.<br>8. «Նույն կշիռներով» "With the same weights" the two weights on the axis light up.<br>9. «բարձրությունների միջինը» "average the heights" the height of A lights up, then the segment stretches between A and B.<br>10. «հատվածի այն կետն է» "the point of the segment" a lit point runs along the segment from A to the average.<br>11. «ճիշտ հին կետի տակ է» "exactly under the old one" a line drops from the old point, where it meets the segment the average lights up.<br>12. «քառասունվեց հարյուրերորդական» "four six bits" `1/2 · 0,92 + 1/2 · 0 ≈ 0,46`.<br>13. «կշռված միջինը» "weighted average" the weights light up again.<br>14. «կոչվում է պայմանական էնտրոպիա» "called conditional entropy" W16, and at the average itself its name `H(X\|Y)`: `H(X\|Y) = P(A) · H(X\|Y=A) + P(B) · H(X\|Y=B)`. Its place and the two small rows under it are filled. |
| `gap` | With A the uncertainty rose, but on average it falls. By how much? By the length of the red segment, about zero point one nine bits. This is the mutual information of X and Y: it shows how much, on average, the testimony says about the answer. | 1. «Ա-ի դեպքում» "With A" A pulses, a thin line at the old height shows that it is above.<br>2. «միջինում այն փոքրանում է» "on average it falls" the average pulses below the same line.<br>3. «Որքանո՞վ» "By how much" a second thin line, at the height of the average.<br>4. «Կարմիր հատվածի երկարությամբ» "the length of the red segment" the RED gap grows from the average up to the old point, and between the two thin lines a pale RED band as high as the gap.<br>5. «տասնինը հարյուրերորդական» "one nine bits" `0,65 - 0,46 ≈ 0,19`.<br>6. «փոխադարձ ինֆորմացիան է» "the mutual information" `I(X;Y) = H(X) - H(X\|Y)`, W17.<br>7. «ցույց է տալիս» "it shows" the old point answers, then the average.<br>8. «միջինում որքան է» "how much, on average" the gap and the band grow once more.<br>9. «պատասխանի մասին» "about the answer" the band, the name and the formula light up together. |
| `always` | Is it always so? Take another witness, who can also be mistaken. The points and their weights change, but the average probability stays one sixth. The curve is concave everywhere, like an arch. If the points are different, the segment between them is below the curve. | The sweep of the test shot, first part, with the live panel.<br>1. «ուրիշ վկա» "another witness" a second witness, W29; the five places rest until the next table, because these numbers are not those of the table.<br>2. «դրանց կշիռները փոխվում են» "their weights change" both ends slide slowly, their weights run live, `0 < P(A) < 1`.<br>3. «մնում է մեկ վեցերորդ» "stays one sixth" the balance keeps its support at `1/6`.<br>4. «գոգավոր է» "is concave" W18, the curve pulses and a lit point runs over the whole arch.<br>5. «Եթե կետերը տարբեր են» "If the points are different" `pA ≠ pB` at the two feet, A and B answer.<br>6. «դրանց միջև հատվածը» "the segment between them" a lit point runs along the segment from B to A.<br>7. «կորից ներքև է» "below the curve" the space between curve and segment lights up for a moment, faint ORANGE. |
| `extremes` | If the testimony gives the answer completely, the points are at zero and one, and no uncertainty is left. And the red segment disappears only when both points are at the old place. In that case X and Y are independent. | 1. «լրիվ տալիս է պատասխանը» "gives the answer completely" in one move, as in the test shot, the ends go on to `0` and `1`, without a stop or a mark on the way.<br>2. «անորոշություն չի մնում» "no uncertainty is left" the segment lies on the axis; the live panel: `H(X\|Y) = 0`, `I(X;Y) ≈ 0,65`.<br>3. «կարմիր հատվածն անհետանում է» "the red segment disappears" the ends start back.<br>4. «երկու կետն էլ հին տեղում են» "both points are at the old place" they meet at the old point, in the panel `I(X;Y) = 0`.<br>5. «անկախ են» "independent" W19, `P(x\|y) = P(x)`, small beside it `P(y) > 0`. Held for 3 s. |
| `column` | Let us compute the rest. The entropy of the testimony is one bit: two equally likely cases. And if we already know the answer? Divide the column 'not guilty' by its sum, five sixths. The probabilities are two fifths and three fifths. The entropy of this distribution is almost one bit. | The table on the left with its totals; on the right one upright scale of bits for all bars, height = bits as in the curve; the strip of the five places.<br>1. «մեկ բիթ է» "is one bit" the bar and the place `H(Y) = 1`.<br>2. «պատասխանն արդեն գիտե՞նք» "already know the answer" the rows fade back, the two columns light up.<br>3. «բաժանենք իր գումարի» "by its sum" the first column comes out and stretches to length 1.<br>4. «երկու հինգերորդ» "two fifths" `1/3 : 5/6 = 2/5`, `1/2 : 5/6 = 3/5`.<br>5. «գրեթե մեկ բիթ է» "almost one bit" `H(Y\|X=1) = h(2/5) ≈ 0,97` and its thin bar, `X = 1` under it. |
| `columns` | In the column 'guilty' the testimony can only be A: the uncertainty is zero. Weigh the two columns with their probabilities and take the average: this is the other conditional entropy. | 1. «միայն ա կարող է լինել» "can only be A" the second column comes out: `1/6 : 1/6 = 1`, `H(Y\|X=2) = 0`, a bar without height over `X = 2`.<br>2. «կշռենք իրենց հավանականություններով» "with their probabilities" the totals `5/6` and `1/6` go down from the heads of the columns to the two thin bars.<br>3. «մյուս պայմանական էնտրոպիան է» "the other conditional entropy" `H(Y\|X) ≈ 5/6 · 0,97 + 1/6 · 0 ≈ 0,81`; its place and the two small columns under it are filled. |
| `pair` | X and Y together are one quantity with four values, one of which is impossible. The entropy of this pair is about one point four six bits. The one bit of the testimony plus what is left on average after the testimony is just as much. | 1. «չորս արժեքով» "four values" the four cells line up in one row: `1/3`, `1/6`, `1/2`, `0`.<br>2. «մեկն անհնար է» "is impossible" the empty cell dims and stays dim.<br>3. «մեկ ամբողջ քառասունվեց» "one point four six" the long bar and the third place: `H(X,Y) ≈ 1,46`.<br>4. «վկայության մեկ բիթը գումարած» "The one bit of the testimony plus" beside it the bar of H(Y), on top of it that of H(X\|Y), together equally high: `1 + 0,46 ≈ 1,46`. |
| `chain` | Why do they add up? The probability of the pair is the product of the probability of Y and the conditional probability of X. The logarithm turns the product into a sum. Take the average of the surprises: the first term gives the entropy of Y, the second the conditional entropy. | The bars go; on the same scale the average of the surprises is built as in the third beat: width = probability, height = surprise.<br>1. «Զույգի հավանականությունը» "The probability of the pair" `P(x,y) = P(y) · P(x\|y)`, a cell of the table as the example, and a strip as long as probability 1.<br>2. «իգրեկի հավանականության» "the probability of Y" the half of row A lights up on the strip, `1/2`.<br>3. «իքսի պայմանական հավանականության» "the conditional probability of X" in this half the third of the guilty: `1/6 = 1/2 · 1/3`; this piece stays as the width of the column that follows.<br>4. «դարձնում է գումար» "into a sum" `log2 (1/P(x,y)) = log2 (1/P(y)) + log2 (1/P(x\|y))`, beside it `P(x,y) > 0`; the column of this cell, `1/6` wide, made of two pieces, the surprise of y and on it that of x given y; the empty cell is dim.<br>5. «զարմանքների միջինը» "the average of the surprises" the columns of the two other cells beside it, `1/3` and `1/2` wide.<br>6. «իգրեկի էնտրոպիան» "the entropy of Y" the lower pieces are one layer: `Σ P(y) · log2 (1/P(y)) = H(Y)`.<br>7. «երկրորդը՝ պայմանական» "the second the conditional" the upper pieces level out, first inside row A, then over both rows: `Σ P(y) · H(X\|Y=y) = H(X\|Y)`; both sums stand side by side; after the voice `H(X,Y) = H(Y) + H(X\|Y)`. |
| `both` | We can also start with X: its entropy plus the other conditional one is the same number. So the two differences are equal too: Y says about X exactly as much as X says about Y. That is why the information is mutual. And all five places are filled. | Three bars, equally high: the pair; H(Y) with H(X\|Y) on it; H(Y\|X) with H(X) on it.<br>1. «նաև իքսից» "with X" the third bar: `H(X,Y) = H(X) + H(Y\|X)`.<br>2. «նույն թիվն է» "is the same number" `0,65 + 0,81 ≈ 1,46`.<br>3. «երկու տարբերությունները» "the two differences" two thin level lines go through both stacks, at the top of H(Y\|X) and at the top of H(Y); between them the bars of H(Y) and H(X) turn RED, with the name `I(X;Y)`: `1 - 0,81 ≈ 0,19`, `0,65 - 0,46 ≈ 0,19`.<br>4. «ճիշտ այնքան» "exactly as much" `I(X;Y) = H(X) - H(X\|Y) = H(Y) - H(Y\|X)`.<br>5. «ինֆորմացիան փոխադարձ» "the information is mutual" W17 over the RED pieces.<br>6. «հինգ տեղն էլ» "all five places" the five places light up one after the other: `H(X)`, `H(Y)`, `H(X,Y)`, `H(X\|Y)`, `H(Y\|X)`, the small rows and columns under the last two with them. |
| `triangle` | And if there are more than two answers? Take a new case, three suspects and one question: who is the culprit? The sum of the three probabilities is one, and every such triple is one point of a triangle. The closer we come to a corner, the greater the probability of that suspect. At the corner the culprit is known, and in the middle all three are equally likely. | Everything of the first case leaves the screen.<br>1. «նոր դեպք» "a new case" W20, three figures, already where the corners will be.<br>2. «ո՞վ է մեղավորը» "who is the culprit" W14; the ring of the hook goes from one to the next.<br>3. «գումարը մեկ է» "probabilities is one" three bars, `p1 + p2 + p3 = 1`.<br>4. «եռանկյան մեկ կետ է» "one point of a triangle" the triangle from above between the three figures, and an INK point in it.<br>5. «Որքան մոտենում ենք գագաթին» "The closer we come to a corner" three guides from the point to the sides, each with the number of the suspect opposite; over the bars `p1 = d1/d`, `p2 = d2/d`, `p3 = d3/d`, d is the height of the triangle; the point walks towards corner 1, guides and bars run live.<br>6. «Գագաթում մեղավորը» "At the corner" it arrives: `(1, 0, 0)`, and there `d1 = d`.<br>7. «մեջտեղում» "in the middle" it goes to the middle: `(1/3, 1/3, 1/3)`. |
| `dome` | The uncertainty is again a height. On this side the probability of the third suspect is zero, and above the side is our curve. And over the whole triangle we get a dome, whose edge is that curve. The highest point is over the middle: log of three bits. | One camera path; its second half is the turn of the test shot. The point and the guides are gone, there is no start point and no number for H(X).<br>1. «նորից բարձրությունն է» "again a height" the camera sinks from above to the front, the triangle becomes the axis we know.<br>2. «Այս կողմի վրա» "On this side" the side between 1 and 2 lights up, `p3 = 0`.<br>3. «մեր կորն է» "our curve" the curve stands on it, exactly as in the flat picture.<br>4. «ամբողջ եռանկյան վրա» "over the whole triangle" the camera starts to turn.<br>5. «ստացվում է գմբեթ» "we get a dome" the dome opens from the curve backwards.<br>6. «որի եզրն այդ կորն է» "whose edge is that curve" the curve pulses once.<br>7. «Ամենաբարձր կետը» "The highest point" a thin upright line from the middle to the top: `log2 3 ≈ 1,58`. |
| `cards` | In the new case there are six equally likely cards. On each card is written who the culprit is and what the witness will say. On four the culprit is number one, on one number two, on one number three. Here is the start point. | The dome a little smaller on the left, the cards on the right.<br>1. «վեց հավասարահավանական քարտ» "six equally likely cards" six cards, face down.<br>2. «Ամեն քարտի վրա գրված է» "On each card is written" they turn over: `1A`, `1B`, `1B`, `1B`, `2A`, `3A`.<br>3. «Չորսում մեղավորը» "On four the culprit" they stand by culprit, four, one and one: `(2/3, 1/6, 1/6)`.<br>4. «Ահա սկզբնական կետը» "Here is the start point" only now the INK point appears in the triangle and rises to the dome; the panel comes with its first row, `H(X) ≈ 1,25`. |
| `split` | If the witness says A, one card of each suspect is left, and the point climbs to the highest place of the dome. If the witness says B, three cards of number one are left, and the point falls to the corner of the triangle. The average is again under the start point, inside the dome, and the red segment is again the mutual information. | 1. «Եթե վկան ասում է ա» "If the witness says A" the cards with A come together: `1A`, `2A`, `3A`.<br>2. «ամեն կասկածյալի» "of each suspect" the three cards light up, one after the other.<br>3. «կետը բարձրանում է» "the point climbs" A climbs to `(1/3, 1/3, 1/3)`.<br>4. «Եթե ասում է բե» "If the witness says B" the cards with B, three times `1B`; three and three cards: `P(A) = P(B) = 1/2`.<br>5. «երեք քարտ» "three cards" these three light up together.<br>6. «կետն ընկնում է» "the point falls" B falls to `(1, 0, 0)`.<br>7. «Միջինը նորից» "The average is again" the segment, and on it the average under the old point: `H(X\|Y) ≈ 0,79`.<br>8. «կարմիր հատվածը» "the red segment" the RED gap: `I(X;Y) ≈ 0,46`. Held for 2 s, the camera drifts on slowly. |
| `why` | Why is it so, however many answers there are? Entropy is a sum of terms like this: minus t times log of t. The graph of each is concave, so that of the sum is too. And the old distribution is always the weighted average of the new ones. That is why, on average, testimony cannot increase the uncertainty. | The dome with the split small on the left; on the right one line at a time.<br>1. «գումարելիների գումար է» "a sum of terms" `H(X) = -p1 · log2 p1 - ... - pn · log2 pn`.<br>2. «մինուս տե անգամ» "minus t times" one term lights up, `-t · log2 t`, with its small graph.<br>3. «գոգավոր է» "is concave" a segment under the small graph, W18.<br>4. «հին բաշխումը» "the old distribution" `p = Σ w_y · q_y`, small `w_y = P(y) > 0`; on the dome the old point and the two ends pulse and get their letters `p`, `q_A`, `q_B`. q_y is the distribution after the testimony y.<br>5. «չի կարող մեծացնել» "cannot increase" `H(X) ≥ Σ w_y · H(q_y) = H(X\|Y)`; the old point stands above the average. |
| `takeaway` | To sum up. One particular testimony can increase the uncertainty of a question. But on average, over all possible testimonies, it does not grow. How much it falls on average is shown by the mutual information. It is zero only when the testimony and the answer are independent. | The takeaway card, the whole card pale from the start, each row lights up with its sentence and has a small live picture.<br>1. «Մեկ կոնկրետ վկայությունը» "One particular testimony" row 1, A climbs.<br>2. «Բայց միջինում» "But on average" row 2, the average stays below, `H(X\|Y) ≤ H(X)`.<br>3. «ըստ բոլոր հնարավոր» "over all possible testimonies" its two ends move and come back, the average stays below the curve.<br>4. «այն չի աճում» "it does not grow" the formula of row 2 swells once.<br>5. «որքանով է այն» "How much" row 3: its picture and its first line.<br>6. «միջինում փոքրանում» "falls on average" its RED gap grows.<br>7. «ցույց է տալիս փոխադարձ ինֆորմացիան» "shown by the mutual information" the rest of row 3, `I(X;Y) = H(X) - H(X\|Y)`.<br>8. «միայն այն դեպքում» "only when" its two ends start to come together.<br>9. «անկախ են» "independent" the two ends have met, the gap is closed and stays closed: `I(X;Y) = 0`, W19. |
| `task_ask` | Now it is your turn. This time the probability that number one is guilty is one eighth. After testimony A it becomes one half, after testimony B zero. How likely is A, and where on the segment is the average? Pause and think. | No figures and no number of suspects.<br>1. «ձեր հերթը» "your turn" W21.<br>2. «մեկ ութերորդ է» "is one eighth" the curve with the old point over `1/8`.<br>3. «դառնում է մեկ երկրորդ» "becomes one half" A over `1/2`, at the top.<br>4. «բե վկայությունից հետո» "after testimony B" B at `0`; the segment, still without an average. Both ends stay in view to the end.<br>5. «Որքա՞ն է» "How likely is A" task line 1, W22.<br>6. «որտե՞ղ է» "where on the segment" task line 2, W23.<br>7. «Դադար տվեք» "Pause and think" the pause sign. The clip ends, then the thinking ring, 6 s. |
| `task_answer` | On average the probability must stay one eighth. B gives zero, so the weight of A is one quarter. On the way from B to A the average is at one quarter of the way, and there one quarter of a bit is left. The length of the red segment is about zero point two nine bits. | 1. «պետք է մնա մեկ ութերորդ» "must stay one eighth" the balance on the axis: `1/8 = w · 1/2 + (1 - w) · 0`.<br>2. «կշիռը մեկ քառորդ է» "the weight of A is one quarter" `P(A) = w = 1/4` beside A.<br>3. «Բե-ից դեպի ա» "On the way from B to A" a bright line runs along the segment from B to A.<br>4. «ճանապարհի մեկ քառորդում է» "at one quarter of the way" four equal steps on the segment, from B towards A; the average lights up after the first, straight under the old point.<br>5. «մնում է մեկ քառորդ բիթ» "one quarter of a bit" `H(X\|Y) = 1/4 · 1 + 3/4 · 0 = 0,25`.<br>6. «Կարմիր հատվածի» "the red segment" `H(X) ≈ 0,54` at the old point, the RED gap, `I(X;Y) ≈ 0,29`. After the voice, for 3 s, the check W28: eight figures, a bracket A over the first two, `2/8 = 1/4`. |
| `question` | And a question to think about at home; write the answer in the comments. The probability of guilt is again one sixth, but this witness can also be mistaken: with the same culprit both testimonies are possible. Can one of them change the probability but leave the uncertainty exactly the same? If so, construct an example. | The end card. Nothing that gives the answer: the curve is not on it.<br>1. «Եվ մի հարց» "And a question" W24.<br>2. «պատասխանը գրեք» "write the answer" W25.<br>3. «Մեղավոր լինելու հավանականությունը» "The probability of guilt" the six figures with W1.<br>4. «նորից մեկ վեցերորդ է» "again one sixth" `P(X=2) = 1/6`.<br>5. «կարող է նաև սխալվել» "can also be mistaken" the witness, W29.<br>6. «նույն մեղավորի դեպքում» "with the same culprit" figure 1 stays bright, the others go pale.<br>7. «երկու վկայությունն էլ» "both testimonies" the slips A and B swell together.<br>8. «Կարո՞ղ է դրանցից մեկը» "Can one of them" prompt 1, W26.<br>9. «փոխել հավանականությունը» "change the probability" this word of the prompt is underlined, the probability swells.<br>10. «անորոշությունը թողնել» "leave the uncertainty" the last word of the prompt is underlined.<br>11. «կառուցեք օրինակ» "construct an example" prompt 2, W30. W1, W29 and both prompts stay to the end. After the voice, for 4 s, the credit W31, small at the bottom. |
<!-- /beats -->

## The question card (`ask`)

W1 «Թիվ 1-ը մեղավո՞ր է», under it W13 «Ինչպե՞ս փոխվեց այս հարցի անորոշությունը», and three short rows without reasons.

| option | on the card | right? why not |
|--------|-------------|----------------|
| 1 | «փոքրացավ» | It tempts because testimony sounds like knowledge, and for "who is it?" it is even true (`who`). About number 1 we were nearly sure, and that is gone. |
| 2 | «նույնը մնաց» | The witness does not name number 1, but number 1 is now one of three and no longer one of six. |
| 3 | «մեծացավ» | Right, and the reason comes in `rises`: the probability moved from 1/6 to 1/3, closer to 1/2. "Fewer suspects" is not the reason: if only number 1 were left, the uncertainty would be zero. |

## The takeaway card

1. «Մեկ կոնկրետ վկայությունը կարող է մեծացնել անորոշությունը»
2. «Միջինում անորոշությունը չի աճում» with `H(X|Y) ≤ H(X)`
3. «Որքանով է այն միջինում փոքրանում՝ փոխադարձ ինֆորմացիան» with `I(X;Y) = H(X) - H(X|Y)`; at the last sentence `I(X;Y) = 0` and W19

## The final task and the closing question

- **Task** (slide 41, relabelled so that A and B mean the same as before). The probabilities come first and nothing is said about the
  number of suspects, so the weight can only be found from the balance. The count of eight suspects is the check at the end.
- **Closing question.** Production note, never shown or said: 5/6 (with probability 1/5) or 0; the curve has the same height at
  5/6 as at 1/6. For six suspects this needs a witness who may be wrong: the witness says A for certain when number 1 is guilty and with
  probability 1/25 when not. A witness who only names a group of the six always gives 1/k or 0, and none of these keeps the
  uncertainty; that is why the card says that the witness may be wrong. The question is about one of the two testimonies: two values that
  both keep the uncertainty do not exist, because only 1/6 and 5/6 have this height and the old 1/6 lies between the two.
- The sweep in `extremes` passes the place 5/6 in its one move, without a stop, a mark or a number that rests there.

## Words on the screen

| | Armenian | meaning |
|-|----------|---------|
| W1 | Թիվ 1-ը մեղավո՞ր է | is number 1 guilty? |
| W2 | մեղավորն առաջին երեքից է | the culprit is one of the first three |
| W3 | Կարո՞ղ է վկայությունը մեծացնել անորոշությունը | the title |
| W4 | մեղավոր լինելու հավանականությունը | the probability of being guilty (axis, as in the test shot) |
| W5 | անորոշություն (բիթ) | uncertainty (bits), the upright axis |
| W6 | էնտրոպիա | entropy |
| W7, W8 | մեղավոր չէ, մեղավոր է | not guilty, guilty |
| W9, W10 | A՝ առաջին երեքից է, B՝ վերջին երեքից է | A: one of the first three, B: one of the last three |
| W11 | համատեղ բաշխում | joint distribution |
| W12 | Քանի՞ էնտրոպիա | how many entropies? |
| W13 | Ինչպե՞ս փոխվեց այս հարցի անորոշությունը | how did the uncertainty of this question change? |
| W14 | Ո՞վ է մեղավորը | who is the culprit? |
| W15 | ամեն հարց ունի իր անորոշությունը | every question has its own uncertainty |
| W16 | պայմանական էնտրոպիա | conditional entropy |
| W17 | փոխադարձ ինֆորմացիա | mutual information |
| W18 | գոգավոր | concave |
| W19 | X-ը և Y-ն անկախ են | X and Y are independent |
| W20 | Նոր դեպք՝ երեք կասկածյալ | a new case: three suspects |
| W21 | Ձեր հերթն է | your turn (as in the series) |
| W22 | 1. որքա՞ն է A-ի հավանականությունը | 1. how likely is A? |
| W23 | 2. որտե՞ղ է միջինը | 2. where is the average? |
| W24 | Մի հարց տանը մտածելու համար | a question for home (A102) |
| W25 | Պատասխանը գրեք մեկնաբանություններում | write the answer in the comments (A102) |
| W26 | 1. կարո՞ղ է մի վկայությունը փոխել հավանականությունը, բայց ոչ անորոշությունը | 1. can one testimony change the probability but not the uncertainty? |
| W27 | Վարժություն՝ Ա. Հարությունյանի ինֆորմացիայի տեսության դասախոսություններից (L-5, սահիկ 15) | the credit of the main example: exercise from A. Harutyunyan's lectures on information theory (L-5, slide 15) |
| W28 | ստուգում՝ ութ կասկածյալ | check: eight suspects |
| W29 | վկան կարող է նաև սխալվել | the witness may also be wrong |
| W30 | 2. եթե այո, կառուցեք օրինակ | 2. if so, construct an example |
| W31 | Հիմնական օրինակը և առաջադրանքը՝ Ա. Հարությունյանի ինֆորմացիայի տեսության դասախոսություններից (L-5, սահիկներ 15 և 41) | the credit on the end card: the main example and the final task are from A. Harutyunyan's lectures on information theory (L-5, slides 15 and 41); so the closing question is not taken for his |

## Where this differs from the brief

- **A witness** says the clue, and the first witness is not mistaken (said once in the hook, because the numbers need it). From
  `always` on a witness may also be wrong; that is what lets the two ends take any place.
- **Two decimals** instead of three, with ≈.
- **`always` and `extremes`:** the sweep goes to both extremes, the testimony that tells everything and the one that tells nothing.
- **`triangle` comes before the turn** and looks at the triangle from above; then the camera sinks to the front, and the turn of the
  test shot follows, without a point in it.
- **Closing question** reworded, see above.

## Where the build differs from version 2 of the script (2026-12-23)

The table above says what is built. What changed on the way, and why:

- **Bars stand upright** (`column` to `both`): height is bits, as in the curve, instead of lying rows. So "up = more uncertain" holds in the
  whole video, and H(X|Y) stands on H(Y) as the sum says.
- **`chain` has its own picture**, the columns of `height` once more, instead of the bars of `pair` with formulas over them: the logarithm
  cuts each column into two pieces, and the two layers are the two entropies.
- **The slip gets the letter of its row** when the table comes (A with W9, B with W10), instead of repeating the whole sentence.
- **`extremes`** shows its values in the live panel only, not a second time as formulas.
- **`triangle`:** the figures stand at the corners before the triangle is drawn; p1 = d1/d as fractions, and at the corner d1 = d.
- **More cues than in the script** (165 instead of 157 in the first full draft). In the review of the drafts the picture stood still for 8 to 14 s in five places
  although the voice said something one can show: what is certain at 0 and 1 (`measure`), 1 : 1/6 = 6 before its logarithm (`height`), the two
  moves of the probability (`average`), the product as a length (`chain`), other testimonies (`takeaway`).
- **The strip of the five places rests in `always` and `extremes`**: its H(X|Y) belongs to the table, the live panel there to another witness.
- **The still round (2026-12-24, 203 cues).** In the first full draft the picture stood still for 99 s in all, in 14 stretches of 6 s and more,
  while the voice went on. Now the thing the voice names answers at its word: it lights up, a lit point runs along it, the word is underlined.
  No new texts and no new numbers; the tick 1/2 of `measure` comes back for a moment in `rises`, where the probability gets closer to it.
  In `gap` a pale RED band as wide as the thin lines shows the length of the red segment, which alone is short.
- **The voiced version (2026-12-24, 213 cues).** The real voice is faster than the silent clips in some beats and slower in others,
  so nine more things answer at their words (`table`, `falls`, `split`, `task_answer`). Three cues moved to a more exact
  word, some moves are shorter, and nine beats hold their last picture a moment longer, because a formula stood there for only about 1 to 2 s
  (above all H(X|Y) as a weighted average and the general rule). In `chain` the two sums now stand side by side instead of one after the other.
- **The pause ring** has the size of the analysis videos (radius 0.28, line 7), in `task_ask` also their place.

## Cut from version 1

- In the voice: that all six are equally likely and once more "the probability is one sixth" (`hook`, now one sentence); "uncertainty
  always belongs to a question" (`who`, on the screen as W15); the reasons of the three options (`ask`); that the single rows and columns
  are the ingredients of the conditional ones (`both`, seen in the strip from `count` on); "each clue has the probability one half"
  (`split`, on the screen).
- Spoken decimals: 0,65 a second time in `rises`, 0,97 and 0,81 in `column` / `columns`, 0,65, 0,81 and 0,19 in `both`, 1,58 in
  `dome`, 0,54 in `task_answer`. All of them stand on the screen.
- On the screen: the glide of the old point during the turn; the replay of the split in `falls`; `log2 6 ≈ 2,58` and `log2 3 ≈ 1,58` in
  `who`; the eight figures in `task_ask`.

New: `count`; `always` is two beats now, so are `column`, `pair` and `split`.

## Length

| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 327 | 27 |
| `measure` | 349 | 29 |
| `height` | 419 | 34 |
| `table` | 388 | 32 |
| `count` | 127 | 10 |
| `ask` | 167 | 14 |
| `rises` | 311 | 26 |
| `who` | 153 | 13 |
| `falls` | 211 | 17 |
| `average` | 431 | 35 |
| `gap` | 268 | 22 |
| `always` | 244 | 20 |
| `extremes` | 215 | 18 |
| `column` | 269 | 22 |
| `columns` | 178 | 15 |
| `pair` | 235 | 19 |
| `chain` | 267 | 22 |
| `both` | 256 | 21 |
| `triangle` | 325 | 27 |
| `dome` | 235 | 19 |
| `cards` | 189 | 16 |
| `split` | 279 | 23 |
| `why` | 279 | 23 |
| `takeaway` | 280 | 23 |
| `task_ask` | 245 | 20 |
| `task_answer` | 263 | 22 |
| `question` | 330 | 27 |
| clips | 7240 | 595 |
| 2 thinking rings, 27 pauses of 0,35 s, holds | | 12 + 9.4 + 23 |
| together | | 639 = 10:39 |

At 730 characters a minute, the speed of the recorded voice (24 December, 594 s; the estimate before was 700). The holds after
the voice: `hook` 0,8 s, `height` 0,6 s, `table` 0,8 s, `rises` 0,7 s, `average` 1,5 s, `extremes` 3 s, `columns` 0,8 s, `chain` 2,6 s
(with the last formula), `split` 2 s, `why` 1,2 s, `takeaway` 1,8 s, `task_answer` 3 s, `question` 4 s. If it has to be shorter: `who`, then the last sentence of `both`.

## Wordings for the owner

Settled on 2026-12-23: evidence = «վկայություն» (E1), surprise = «զարմանք» (E4), «ա» and «բե» for A and B (E2), «գոգավոր» (E7), culprit =
«մեղավոր» (E3), «պայմանական էնտրոպիա» in the voice and H(X|Y) on the screen (E8), the credit «Ա. Հարությունյանի» (E20). E6 and E19 stay
as in the script unless the owner objects.

"Decide" = I am not sure, or it is used often; "fine unless he objects" = my choice, with a reason.

| ID | in the script | other form or reason | |
|----|---------------|----------------------|-|
| E6 | title «Կարո՞ղ է վկայությունը մեծացնել անորոշությունը» | «Որքա՞ն է ասում վկայությունը» (does not hint at the answer of the question card) | stays unless he objects |
| E8 | «Այս կշռված միջինը կոչվում է պայմանական էնտրոպիա։» The voice never reads H(X\|Y) letter by letter; the formula is on the screen | «Այս կշռված միջինը իքսի պայմանական էնտրոպիան է՝ իգրեկ պայմանով։»; «Այս կշռված միջինը իքսի պայմանական էնտրոպիան է իգրեկի նկատմամբ։» | settled |
| E19 | «Սա այո-ոչ հարցի էնտրոպիան է։» = the entropy of a yes-or-no question | «Սա «այո» կամ «ոչ» պատասխանով հարցի էնտրոպիան է։»; «Սա երկու պատասխան ունեցող հարցի էնտրոպիան է։» | stays unless he objects |
| E20 | the credits W27 and W31: the name «Ա. Հարությունյան» and the course «ինֆորմացիայի տեսություն» | the spelling is not on his slides, they are in English | settled |
| E5 | decimals in full: «մոտ զրո ամբողջ վաթսունհինգ հարյուրերորդական բիթ» | as in the lecture video; now only six of them are spoken | fine unless he objects |
| E9 | «լոգարիթմ վեց», «լոգարիթմ վեց հինգերորդ», «լոգարիթմ երեք բիթ», «լոգարիթմ տե»; base two is said once | like A99 | fine unless he objects |
| E10 | «երեք հոգի դուրս մնացին» = three people are out | everyday | fine unless he objects |
| E11 | dome = «գմբեթ», its edge = «եզր», side of the triangle = «կողմ», corner = «գագաթ» | «գագաթ» only for the triangle, the top of the dome is «ամենաբարձր տեղը» | fine unless he objects |
| E12 | «հավասարահավանական» for equally likely | glossary | fine unless he objects |
| E13 | «կշռված միջին», «կշիռ», «կշռենք» | the glossary has «կշռավորված միջին»; shorter by ear | fine unless he objects |
| E14 | «Մեկ կոնկրետ վկայությունը» = one particular testimony | «Առանձին վկայությունը» | fine unless he objects |
| E15 | «Իքսն ու իգրեկը միասին մեկ մեծություն են՝ չորս արժեքով, որոնցից մեկն անհնար է։» | the pair as one quantity | fine unless he objects |
| E16 | «հավանականությունը իգրեկի» with -ը before a spoken letter | the lint hints -ն (the owner's rule for spoken letters) | fine unless he objects |
| E17 | «սյուն» for a column of the table | glossary («սյուն-վեկտոր»); «սյունակ» | fine unless he objects |
| E21 | «Վկան չի սխալվում» in the hook, «կարող է նաև սխալվել» later | «Վկան ճիշտ է ասում» | fine unless he objects |
| E22 | «համաչափ մետաղադրամ» = a fair coin | as in the Penney video | fine unless he objects |
| E23 | «Եվ հինգ տեղն էլ լրացված է։» = all five places are filled | said when one sees them | fine unless he objects |
