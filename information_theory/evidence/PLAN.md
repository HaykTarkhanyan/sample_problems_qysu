# Can evidence make a judge less certain? Script, version 1 (2026-12-23)

What is said and what happens on the screen, from `BRIEF.md`. The Armenian narration is
`animations/narration/evidence.hy.json` (same keys). `check_numbers.py` checks every formula below in its own beat, the
decimals spoken in words, the anchor phrases and the length. Exact coordinates and sizes are decided in the build.

**Working title:** «Կարո՞ղ է ապացույցը մեծացնել անորոշությունը» (can evidence increase the uncertainty?).

**After the video the student can**

1. compute all entropies of a small joint table: of a row, of a column, their averages, and of the pair;
2. say why one particular piece of evidence may raise the uncertainty, while evidence on average cannot;
3. read H(X), H(X|Y) and I(X;Y) off one picture, on the curve and on the dome;
4. find the weight of an outcome from the balance and place the average on the segment.

**Source:** Ashot Harutyunyan, deck `L-5`: the table and the task of slide 15 ("Compute all possible entropies (how many?)"),
the court case of slide 24, the table of slide 41 (final task). The suspects, the curve and the dome are ours.

## Colours and signs

ORANGE: the entropy curve and the dome. INK with a glow: the state before the evidence. BLUE: everything after it, the two new
points with the letters A and B, the segment between them, and the average on it (a BLUE dot with an INK centre, so that it is not
taken for A, B or the old point). RED: the gap, what the evidence gives, I(X;Y). MUTED: axes, triangle, ghosts, suspects who
are out. Checks and crosses on the question card are INK, because RED is an object here.

**The panel.** As in the test shot, three live rows on the right: H(X) on top, I(X;Y) under it, H(X|Y) at the bottom, in the order
in which the old point, the gap and the average stand above each other in the picture.

**Two decimals everywhere,** on the screen and in the voice. With two decimals every sum and difference that is shown also holds for
the rounded numbers. With three it does not: 1,252 - 0,792 = 0,460, but the exact value rounds to 0,459.

**The suspects** are plain MUTED or INK figures with a number, no faces, no uniforms (the `Figure` of the prisoners is ORANGE).

## Beats

Phrases in « » are anchors, copied from the Armenian text of the beat. W1, W2, ... are the words on the screen (table below).

<!-- beats:evidence -->
| key | narration (English, complete) | on screen | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | There are six suspects, and exactly one of them is guilty. So far the probability is the same for all six. The judge has to answer one question: is number one guilty? The probability is one sixth, so rather not. Then new evidence comes: the culprit is one of the first three. Three people are out. Is the judge now more certain about number one? | 1. «Վեց կասկածյալ կա» six figures with numbers come in from left to right.<br>2. «ճիշտ մեկն է մեղավոր» a thin ring runs along all six and does not stop at anyone.<br>3. «մեղավո՞ր է թիվ մեկը» number 1 steps forward, W1 above it.<br>4. «մեկ վեցերորդ է» `1/6` under number 1.<br>5. «նոր ապացույց» the slip W2 slides in, a bracket over the first three.<br>6. «Երեք հոգի դուրս մնացին» 4, 5, 6 turn into ghosts.<br>7. «ավելի վստա՞հ է» a question mark in place of the number; the title W3. Nothing says which way it goes. | 1/6 |
| `measure` | Let us measure the uncertainty. If the probability of guilt is zero or one, we know the answer already: the uncertainty is zero. If it is one half, it is the same as tossing a coin: the uncertainty is the greatest, one bit. The other cases give this curve. This is the entropy of a question with the answer yes or no. Our point is at one sixth. | The flat picture of the test shot.<br>1. «Չափենք անորոշությունը» the two axes, W4 and W5.<br>2. «զրո է կամ մեկ» two points on the axis, at `0` and at `1`, height 0.<br>3. «մետաղադրամ նետելը» a coin over `1/2`, a point climbs to the height of one bit.<br>4. «տալիս են այս կորը» the curve is drawn through the three points.<br>5. «էնտրոպիան է» W6 beside the curve.<br>6. «մեկ վեցերորդում է» the INK point lights up over `1/6`. | the three easy values |
| `height` | Where does this height come from? The less likely an answer is, the more it surprises. We measure the surprise like this: divide one by the probability and take the logarithm to base two. The surprise of the answer "guilty" is log of six, that of "not guilty" is log of six fifths. Entropy is the average surprise: the weight of the first is one sixth, that of the second five sixths. We get about zero point six five bits. | The curve gets smaller on the left, the point stays lit.<br>1. «այս բարձրությունը» the height from the axis to the point pulses.<br>2. «այնքան շատ է այն զարմացնում» two bars on the right: a tall one for the rare answer, a low one for the likely one.<br>3. «երկու հիմքով լոգարիթմը» `log2 (1/p)`.<br>4. «լոգարիթմ վեց է» `log2 6 ≈ 2,58` on the tall bar.<br>5. «լոգարիթմ վեց հինգերորդ» `log2 (6/5) ≈ 0,26` on the low one.<br>6. «միջին զարմանքն է» the bars take the widths 1/6 and 5/6 and flow into one level, like water: it is the height of the point.<br>7. «վաթսունհինգ հարյուրերորդ» `1/6 · log2 6 + 5/6 · log2 (6/5) ≈ 0,65`. | the average surprise |
| `table` | Call the answer to the judge's question X, and the evidence Y. The evidence can be A: the culprit is one of the first three, or B: one of the last three. Each card is one case, and its probability is one sixth. The cards fall into four cells, and one stays empty: number one is not among the last three. The numbers are not negative and their sum is one, so this is a joint distribution. How many different entropies can be computed from this table? | 1. «նշանակենք իքս» `X` and the two columns W7, W8, small under them `X = 1`, `X = 2` as in the slides.<br>2. «ապացույցը՝ իգրեկ» `Y` and the rows.<br>3. «կարող է լինել ա» row `A`, W9, small `Y = 1`; then row `B`, W10, `Y = 2`.<br>4. «Ամեն քարտ մեկ դեպք է» six cards, "the culprit is number k", each `1/6`.<br>5. «բաժանվում են չորս վանդակի» the cards fly to their cells: 2 and 3, then 1, then 4, 5, 6.<br>6. «մեկը դատարկ է մնում» the empty cell pulses: `0`.<br>7. «դրանց գումարը մեկ է» the cards of a cell melt into its number, `1/3`, `1/6`, `1/2`; under the table `1/3 + 1/6 + 1/2 + 0 = 1`.<br>8. «համատեղ բաշխում է» W11.<br>9. «Քանի՞ տարբեր էնտրոպիա» W12 with an empty frame; it stays small in the corner until the fourteenth beat. | the table of slide 15 |
| `ask` | And here is the evidence: the culprit is one of the first three. How did the uncertainty about number one change? Did it fall, because we learned something new? Did it stay the same, because the evidence does not name number one? Or did it rise, because there are fewer suspects now? Pause and think. | The curve with the old point small on the left; no new point, no divided row.<br>1. «Եվ ահա ապացույցը» the slip W2.<br>2. «Ինչպե՞ս փոխվեց» the question card with W13.<br>3. «Փոքրացա՞վ» option 1.<br>4. «Նույնը մնա՞ց» option 2.<br>5. «Թե՞ մեծացավ» option 3.<br>6. «Դադար տվեք» the pause sign. The clip ends, then the thinking ring, 6 s, with the card in view. | none |
| `rises` | It rose. Take only row A of the table and divide it by its sum, one half. The probability of guilt went from one sixth to one third. It came closer to one half, so the point climbed to about zero point nine two bits. Before, we were nearly sure that number one is not guilty. Now we are not that sure. | 1. «Մեծացավ» the check at option 3, INK crosses at 1 and 2, the card fades.<br>2. «միայն ա տողը» row A comes out of the table, row B dims.<br>3. «բաժանենք իր գումարի» the row, a bar of length 1/2, stretches to length 1: `1/3 : 1/2 = 2/3`, `1/6 : 1/2 = 1/3`.<br>4. «դարձավ մեկ երրորդ» on the axis a BLUE foot walks from `1/6` to `1/3`.<br>5. «կետը բարձրացավ» the BLUE point A climbs along the curve; the old point stays, `0,65` beside it.<br>6. «իննսուներկու հարյուրերորդ» `H(X\|Y=A) ≈ 0,92`.<br>7. «այդքան վստահ չենք» a thin arrow from the old height up to the new one. | the row, both heights |
| `who` | But three people are out, aren't they? Yes, and that matters for another question: who is the culprit? There, of six equally likely answers three are left, and the uncertainty fell by exactly one bit. Uncertainty always belongs to a particular question. | Two questions side by side.<br>1. «երեք հոգի դուրս մնացին» the six figures, three of them ghosts.<br>2. «ո՞վ է մեղավորը» W14 on the right beside W1 on the left.<br>3. «մնաց երեքը» six equal bars on the right become three.<br>4. «ճիշտ մեկ բիթով» `log2 6 ≈ 2,58`, `log2 3 ≈ 1,58`, then `log2 6 - log2 3 = 1`.<br>5. «կոնկրետ հարցի» an arrow up on the left, an arrow down on the right, W15. | 1 bit |
| `falls` | And if the evidence said that the culprit is one of the last three? In row B the probability of guilt is zero. Number one is not guilty, no uncertainty is left. So the old point has split into two: one climbed, the other fell. | 1. «վերջին երեքի՞ց է» the slip changes to W10.<br>2. «Բե տողում» row B comes out and stretches: `1/2 : 1/2 = 1`, `0 : 1/2 = 0`.<br>3. «անորոշություն չի մնում» the BLUE point B falls along the curve to 0, `H(X\|Y=B) = 0`.<br>4. «բաժանվեց երկուսի» both points return to the old one and part again in one move, as in the test shot. | 0 |
| `average` | As long as we do not know the evidence, let us ask: how much uncertainty will be left on average? Each row has the probability one half. The average of one third and zero is again one sixth: the evidence moves the probability, but not on average. With the same weights let us average the heights too. That is the point of the segment exactly under the old one: about zero point four six bits. This is the conditional entropy of X when Y is known. | 1. «ապացույցը չգիտենք» A and B are equally bright, the slip is closed.<br>2. «մեկ երկրորդ է» the weights `1/2` at both points.<br>3. «նորից մեկ վեցերորդ է» the axis as a balance with its support under the old point: `1/2 · 1/3 + 1/2 · 0 = 1/6`.<br>4. «բարձրությունների միջինը» the segment stretches between A and B.<br>5. «ճիշտ հին կետի տակ է» the average lights up where the vertical line of the old point meets the segment.<br>6. «քառասունվեց հարյուրերորդ» `H(X\|Y) = 1/2 · 0,92 + 1/2 · 0 ≈ 0,46`.<br>7. «պայմանական էնտրոպիան է» W16. | the balance, 0,46 |
| `gap` | So this evidence could have raised the uncertainty, but on average it lowers it. By how much? By the length of the red segment, about zero point one nine bits. This is the mutual information of X and Y: it shows how much, on average, the evidence says about the answer. | 1. «կարող էր մեծացնել» A pulses, a thin line at the old height shows that it is above.<br>2. «միջինում փոքրացնում է» the average pulses below the same line.<br>3. «Կարմիր հատվածի երկարությամբ» the RED gap grows from the average up to the old point.<br>4. «տասնինը հարյուրերորդ» `0,65 - 0,46 ≈ 0,19`.<br>5. «փոխադարձ ինֆորմացիան է» `I(X;Y) = H(X) - H(X\|Y)`, W17. | 0,19 |
| `always` | Is it always so? Let us change the evidence: the points and their weights change, but the average probability stays one sixth. The curve is concave everywhere, like an arch, so between its ends the segment is below the curve. If the evidence gives the answer completely, the points are at zero and one, and no uncertainty is left. And the red segment disappears only when both points are at the old place: then X and Y are independent. | The sweep of the test shot, with the live panel.<br>1. «Փոխենք ապացույցը» both ends begin to slide, their weights run live.<br>2. «մնում է մեկ վեցերորդ» the balance on the axis keeps its support at `1/6`.<br>3. «գոգավոր է» W18; the curve pulses.<br>4. «կորից ներքև է» the space between curve and segment lights up for a moment, faint ORANGE.<br>5. «լրիվ տալիս է պատասխանը» the ends arrive at `0` and `1`, the segment lies on the axis: `H(X\|Y) = 0`, `I(X;Y) ≈ 0,65`.<br>6. «կարմիր հատվածն անհետանում է» the ends come together at the old point: `I(X;Y) = 0`.<br>7. «անկախ են» W19. | live panel |
| `column` | Now let us compute the rest. The entropy of the evidence is one bit: two equally likely cases. And if we already know the answer? Divide the column "not guilty" by its sum, five sixths: we get two fifths and three fifths, about zero point nine seven bits. In the column "guilty" the evidence can only be A: zero bits. The average, weighted with the probabilities of the columns, is about zero point eight one. | The table on the left; on the right one scale of bits with the bars we know, `H(X) ≈ 0,65` and `H(X\|Y) ≈ 0,46`.<br>1. «մեկ բիթ է» the bar `H(Y) = 1`.<br>2. «պատասխանն արդեն գիտե՞նք» the rows of the table fade back, the columns light up.<br>3. «բաժանենք իր գումարի» the first column comes out and stretches: `1/3 : 5/6 = 2/5`, `1/2 : 5/6 = 3/5`.<br>4. «իննսունյոթ հարյուրերորդ» `H(Y\|X=1) ≈ 0,97`.<br>5. «միայն ա կարող է լինել» the second column: `1/6 : 1/6 = 1`, `H(Y\|X=2) = 0`.<br>6. «կշռված միջինը» `H(Y\|X) = 5/6 · 0,97 + 1/6 · 0 ≈ 0,81` and its bar. | the column, 0,81 |
| `pair` | X and Y together are one quantity with four values, and one value has probability zero. The entropy of this pair is about one point four six bits: the one bit of the evidence plus what is left on average after the evidence. Why do they add up? The probability of the pair is the product of the probability of Y and the conditional probability of X. The logarithm turns a product into a sum, so the average surprises add up too. | 1. «չորս արժեքով» the four cells line up in one row: `1/3`, `1/6`, `1/2`, `0`.<br>2. «մեկ ամբողջ քառասունվեց հարյուրերորդ» the long bar `H(X,Y) ≈ 1,46`.<br>3. «ապացույցի մեկ բիթը գումարած» under it the bars H(X\|Y) and H(Y) end to end, equally long: `1 + 0,46 = 1,46`.<br>4. «Զույգի հավանականությունը» `P(x,y) = P(y) · P(x\|y)`.<br>5. «դարձնում է գումար» `log2 (1/P(x,y)) = log2 (1/P(y)) + log2 (1/P(x\|y))`, the dot turns into the plus.<br>6. «միջին զարմանքներն» `H(X,Y) = H(Y) + H(X\|Y)`. | 1,46 |
| `both` | We can also start with X: the sum of zero point six five and zero point eight one is the same. So the differences are equal too, zero point one nine: Y says about X exactly as much as X says about Y. That is why the information is mutual. And how many entropies does this pair have? Five: of X, of Y, of the pair, and two conditional ones, which are the averages of the entropies of single rows and columns. | The three bars under each other, same left end: the pair; H(X) and then H(Y\|X); H(X\|Y) and then H(Y).<br>1. «սկսել նաև իքսից» the second row of bars: `H(X,Y) = H(X) + H(Y\|X)`, `0,65 + 0,81 = 1,46`.<br>2. «հավասար են նաև տարբերությունները» the piece where the bars of H(X) and H(Y) overlap turns RED: `0,65 - 0,46 = 0,19`, `1 - 0,81 = 0,19`.<br>3. «ճիշտ այնքան» `I(X;Y) = H(X) - H(X\|Y) = H(Y) - H(Y\|X)`.<br>4. «ինֆորմացիան փոխադարձ» W17 under the RED piece, an arrow in each direction between X and Y.<br>5. «Հինգ» the empty frame of W12 gets `5`; the five names light up as they are said: `H(X)`, `H(Y)`, `H(X,Y)`, `H(X\|Y)`, `H(Y\|X)`.<br>6. «առանձին տողերի և սյուների» the single row and column entropies, small, under the two averages. | all of the exercise |
| `triangle` | And if there are more than two answers? Take a new case: three suspects, and the question is now: who is the culprit? X now has three values, and their probabilities add up to one. Every such triple is a point of a triangle. At the corners the culprit is known, in the middle all three are equally likely. | Everything of the first case leaves the screen.<br>1. «նոր դեպք» W20, three figures.<br>2. «ո՞վ է մեղավորը» W14.<br>3. «գումարը մեկ է» three bars, `p1 + p2 + p3 = 1`.<br>4. «եռանկյան մեկ կետ է» the triangle from above; its corners get the figures 1, 2, 3; a point runs through it, the three bars follow live.<br>5. «Գագաթներում» the point stops at corner 1: `(1, 0, 0)`.<br>6. «մեջտեղում» it goes to the middle: `(1/3, 1/3, 1/3)`. | two triples |
| `dome` | The uncertainty is again a height. Over this side the third suspect has probability zero, and we see our curve. And over the whole triangle we get a dome, whose edge is that curve. The highest point is over the middle: log of three, about one point five eight bits. | One camera path, the turn of the test shot.<br>1. «նորից բարձրությունն է» the camera sinks from above to the front, the triangle becomes the axis we know.<br>2. «Այս կողմի վրա» the side between 1 and 2 lights up, `p3 = 0`.<br>3. «տեսնում ենք մեր կորը» the curve stands on it, exactly as in the flat picture.<br>4. «ստացվում է գմբեթ» the camera turns, the dome opens from the curve backwards.<br>5. «որի եզրն այդ կորն է» the curve pulses once.<br>6. «Ամենաբարձր կետը» a thin vertical line from the middle to the top: `log2 3 ≈ 1,58`. | 1,58 |
| `split` | In the new case there are six equally likely cards: on four of them the culprit is number one, on one number two, on one number three. Here is the start point. With evidence A one card of each suspect is left, and the point climbs to the highest place of the dome. With evidence B the other three cards of number one are left, and the point falls to the corner of the triangle. And the average is again under the old point, inside the dome. | The view of the end of the test shot; the cards in a row on the right.<br>1. «չորսում մեղավորը թիվ մեկն է» the six cards 1, 1, 1, 1, 2, 3.<br>2. «Ահա սկզբնական կետը» the INK point rises from `(2/3, 1/6, 1/6)` to the dome; panel: `H(X) ≈ 1,25`.<br>3. «ամեն կասկածյալի մեկական քարտ» the cards of A: 1, 2, 3, weight `1/2`.<br>4. «կետը բարձրանում է» A climbs to `(1/3, 1/3, 1/3)`.<br>5. «մյուս երեք քարտերը» the cards of B: 1, 1, 1.<br>6. «կետն ընկնում է» B falls to `(1, 0, 0)`.<br>7. «նորից հին կետի տակ է» the segment, the average, the RED gap: `H(X\|Y) ≈ 0,79`, `I(X;Y) ≈ 0,46`. | the split in the dome |
| `why` | Why is it so, however many answers there are? Entropy is a sum of terms like this: minus t times log of t. The graph of each of them is concave, so the graph of the sum is too. And the old distribution is always the average of the new ones. That is why, on average, evidence cannot increase the uncertainty. | The dome small and dim on the left.<br>1. «գումարելիների գումար է» `H(X) = -p1 · log2 p1 - ... - pn · log2 pn`.<br>2. «մինուս տե անգամ» one term lights up: `-t · log2 t`, its small graph.<br>3. «գոգավոր է» a segment under the small graph, W18.<br>4. «նորերի միջինն է» `p = w1 · q1 + w2 · q2`; on the dome the old point and the segment.<br>5. «չի կարող մեծացնել» `H(X\|Y) ≤ H(X)`. | the general rule |
| `takeaway` | To sum up. One particular piece of evidence can increase the uncertainty of a question. But on average, over all possible values of the evidence, the uncertainty does not grow. By how much it falls on average, that is the mutual information. It is zero only when the evidence and the answer are independent. | The takeaway card, the whole card pale from the start, each row lights up with its sentence and has a small live picture.<br>1. «Մեկ կոնկրետ ապացույցը» row 1, A climbs.<br>2. «Բայց միջինում» row 2, the average stays below, `H(X\|Y) ≤ H(X)`.<br>3. «դա էլ փոխադարձ ինֆորմացիան է» row 3, the RED gap, `I(X;Y) = H(X) - H(X\|Y)`.<br>4. «անկախ են» in row 3 the gap closes once and opens again. | two formulas |
| `task_ask` | Now it is your turn. This time there are eight equally likely suspects. A: the culprit is one of the first two, B: one of the other six. The probability that number one is guilty was one eighth: in the first case it becomes one half, in the second zero. How likely is the first case, and where on the segment is the average? Pause and think. | 1. «ձեր հերթը» W21.<br>2. «ութ հավասարահավանական կասկածյալ» eight figures.<br>3. «առաջին երկուսից է» the brackets of A and B with their letters.<br>4. «մեկ ութերորդ էր» the curve with the old point over `1/8`.<br>5. «մեկ երկրորդ» A at `1/2`, on the top.<br>6. «երկրորդ դեպքում՝ զրո» B at `0`; the segment, still without an average.<br>7. «Որքա՞ն է առաջին դեպքի» task line 1, W22.<br>8. «որտե՞ղ է հատվածի վրա» task line 2, W23.<br>9. «Դադար տվեք» the pause sign. The clip ends, then the thinking ring, 6 s. | 1/8, 1/2, 0 |
| `task_answer` | On average the probability must stay one eighth. The second case gives zero, so the weight of one half must be one quarter. The average is not in the middle of the segment but at one quarter, counted from zero: on average one quarter of a bit is left. At the start it was about zero point five four, so the evidence gives about zero point two nine bits. | 1. «պետք է մնա մեկ ութերորդ» the balance on the axis: `1/8 = w · 1/2 + (1 - w) · 0`.<br>2. «մեկ քառորդ» `w = 1/4`; two of the eight figures pulse, 2/8.<br>3. «մեջտեղում չէ» four equal parts on the segment, the average lights up at the end of the first one, straight under the old point.<br>4. «մնում է մեկ քառորդ բիթ» `H(X\|Y) = 1/4 · 1 + 3/4 · 0 = 0,25`.<br>5. «քսանինը հարյուրերորդ» the RED gap, `0,54 - 0,25 = 0,29`. | w, 0,25, 0,29 |
| `question` | And a question to think about at home; write the answer in the comments. The probability of guilt is again one sixth. Can a particular piece of evidence change this probability but leave the uncertainty exactly the same? If so, construct an example in which the evidence has two possible values. | The end card. Nothing that gives the answer: the curve is not on it.<br>1. «Եվ մի հարց» W24.<br>2. «պատասխանը գրեք մեկնաբանություններում» W25.<br>3. «նորից մեկ վեցերորդ է» the six figures, number 1 with `1/6`.<br>4. «Կարո՞ղ է կոնկրետ ապացույցը» W26, stays to the end. | 1/6 |
<!-- /beats -->

## The question card (`ask`)

«Ինչպե՞ս փոխվեց թիվ 1-ի մասին անորոշությունը» with three rows.

| option | on the card | right? why not |
|--------|-------------|----------------|
| 1 | «փոքրացավ. նոր բան իմացանք» | It tempts because evidence sounds like knowledge, and for "who is it?" it is even true (exactly one bit less). About number 1 we were nearly sure, and that is gone. |
| 2 | «նույնը մնաց. թիվ 1-ի անունը չի տրվում» | The evidence does not name number 1, but number 1 is one of three now and no longer one of six: 1/6 became 1/3. |
| 3 | «մեծացավ. կասկածյալները քչացան» | Right: the probability came closer to 1/2. |

## The takeaway card

1. «Մեկ կոնկրետ ապացույցը կարող է մեծացնել անորոշությունը»
2. «Միջինում անորոշությունը չի աճում» with `H(X|Y) ≤ H(X)`
3. «Փոխադարձ ինֆորմացիան ցույց է տալիս, թե միջինում որքան է այն փոքրանում» with `I(X;Y) = H(X) - H(X|Y)`

## The final task and the closing question

- **Task** (slide 41, relabelled so that A and B mean the same as before). Not the arithmetic again: the weight is not given, it
  follows from the balance, and the average is not in the middle. The count 2 of 8 is only the check.
- **Closing question.** Production note, never shown or said: 5/6 (with probability 1/5) or 0; the curve has the same height at
  5/6 as at 1/6. The question says "a particular piece of evidence" (one of the two values), because two values that both
  keep the uncertainty do not exist: only 1/6 and 5/6 have this height, and the old 1/6 must lie between the two.

## Words on the screen

| | Armenian | meaning |
|-|----------|---------|
| W1 | Թիվ 1-ը մեղավո՞ր է | is number 1 guilty? |
| W2 | մեղավորն առաջին երեքից է | the culprit is one of the first three |
| W3 | Կարո՞ղ է ապացույցը մեծացնել անորոշությունը | the title |
| W4 | մեղավոր լինելու հավանականությունը | the probability of being guilty (axis, as in the test shot) |
| W5 | 1 բիթ | 1 bit (axis, as in the test shot) |
| W6 | էնտրոպիա | entropy |
| W7, W8 | մեղավոր չէ, մեղավոր է | not guilty, guilty |
| W9, W10 | A՝ առաջին երեքից է, B՝ վերջին երեքից է | A: one of the first three, B: one of the last three |
| W11 | համատեղ բաշխում | joint distribution |
| W12 | Քանի՞ էնտրոպիա | how many entropies? |
| W13 | Ինչպե՞ս փոխվեց թիվ 1-ի մասին անորոշությունը | how did the uncertainty about number 1 change? |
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
| W26 | Հավանականությունը փոխվում է, անորոշությունը՝ ոչ. հնարավո՞ր է | the probability changes, the uncertainty does not: is it possible? |

In the test shot only: «Կոնկրետ ապացույցը կարող է մեծացնել անորոշությունը», «Բայց միջինում անորոշությունը չի աճում», «Երեք կասկածյալի
դեպքում՝ նույնպես».

## Where this differs from the brief

- **Two decimals** instead of three, in the picture and in the voice (reason above).
- **`gap` is a beat of its own,** after the average: first the point, then the length.
- **`always` goes to both extremes:** the evidence that tells everything (ends at 0 and 1, nothing is left, I(X;Y) = H(X)) and
  the evidence that tells nothing (both ends at the old point). The brief has only the second.
- **`triangle` comes before the turn** and looks at the triangle from above; then the camera sinks to the front. So the triangle
  is known before the dome stands on it, and the turn of the test shot stays as it is.
- **`why`** is its own beat and not a sentence during the turn.
- **Closing question** reworded, see above: as "can a clue change this probability and leave the uncertainty the same", with two
  outcomes, it can be read as "both outcomes" or "on average", and then the answer is no.

## Length

| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 339 | 29 |
| `measure` | 329 | 28 |
| `height` | 419 | 36 |
| `table` | 417 | 36 |
| `ask` | 250 | 21 |
| `rises` | 309 | 26 |
| `who` | 233 | 20 |
| `falls` | 216 | 19 |
| `average` | 418 | 36 |
| `gap` | 270 | 23 |
| `always` | 426 | 37 |
| `column` | 393 | 34 |
| `pair` | 432 | 37 |
| `both` | 398 | 34 |
| `triangle` | 301 | 26 |
| `dome` | 270 | 23 |
| `split` | 375 | 32 |
| `why` | 269 | 23 |
| `takeaway` | 280 | 24 |
| `task_ask` | 330 | 28 |
| `task_answer` | 318 | 27 |
| `question` | 290 | 25 |
| clips | 7282 | 624 |
| with two thinking rings (12 s) and the other holds (20 s) | | 656 = 10:56 |

At 700 characters a minute, plus the thinking rings after `ask` and `task_ask`. The skew lines clips came out 5% shorter than this
estimate (548 s for 576 s), which would give about 10:25. If it has to be shorter: `who` to one sentence, then the second sentence
of `both`. The row and the column calculation stay.

## Wordings for the owner

"Decide" = I am not sure, or it is used often; "fine unless he objects" = my choice, with a reason.

| ID | in the script | other form or reason | |
|----|---------------|----------------------|-|
| E1 | evidence = «ապացույց», everywhere, also in the title | it also means "proof", so the video never uses it for a proof; other words: «վկայություն», «հուշում», «նոր տեղեկություն» | **decide** |
| E2 | the values of Y are read «ա», «բե»: «ա տողը», «Բե տողում», «Ա ապացույցի դեպքում» | on the screen A and B; or «առաջին / երկրորդ ապացույց» (then "first" stands beside "the first three") | **decide** |
| E3 | culprit = «մեղավոր» also as a noun («մեղավորն առաջին երեքից է»), guilty = «մեղավոր է» | «հանցագործ» for the noun | **decide** |
| E4 | surprise = «զարմանք» («միջին զարմանքը») | «անակնկալություն», «անսպասելիություն»; should be the same word as in the typical reports video | **decide** |
| E5 | decimals without «զրո ամբողջ»: «վաթսունհինգ հարյուրերորդ բիթ»; 1,46 is «մեկ ամբողջ քառասունվեց հարյուրերորդ» | as in the earlier videos («մոտ իննսունյոթ հարյուրերորդ») | **decide** |
| E6 | title «Կարո՞ղ է ապացույցը մեծացնել անորոշությունը» | it hints at the answer of the question card; one that does not: «Որքա՞ն է ասում ապացույցը» (how much does the evidence say?) | **decide** |
| E7 | «գոգավոր է՝ կամարի պես» = concave, like an arch | glossary term with a picture; «դեպի վեր ուռուցիկ» in the school books | **decide** |
| E8 | «իքսի պայմանական էնտրոպիան է, երբ հայտնի է իգրեկը» = H(X\|Y) | or «պայմանական էնտրոպիա իքս, իգրեկ պայմանով» | **decide** |
| E9 | «լոգարիթմ վեց», «լոգարիթմ վեց հինգերորդ», «լոգարիթմ երեք», «լոգարիթմ տե»; base two is said once | like A99 | fine unless he objects |
| E10 | «երեք հոգի դուրս մնացին» = three people are out | everyday | fine unless he objects |
| E11 | dome = «գմբեթ», its edge = «եզր», side of the triangle = «կողմ», corner = «գագաթ» | «գագաթ» only for the triangle, the top of the dome is «ամենաբարձր տեղը» | fine unless he objects |
| E12 | «հավասարահավանական» for equally likely | glossary | fine unless he objects |
| E13 | «կշռված միջին», «կշիռ» | the glossary has «կշռավորված միջին»; shorter by ear | fine unless he objects |
| E14 | «Մեկ կոնկրետ ապացույցը» = one particular piece of evidence; in the test shot «Կոնկրետ ապացույցը» | «Առանձին ապացույցը» | fine unless he objects |
| E15 | «չորս արժեքով մեկ մեծություն են» = the pair is one quantity with four values | | fine unless he objects |
| E16 | «հավանականությունը իգրեկի» with -ը before a spoken letter | the lint hints -ն; owner, 2026-12-04 | fine unless he objects |
| E17 | «սյուն» for a column of the table | glossary («սյուն-վեկտոր»); «սյունակ» | fine unless he objects |