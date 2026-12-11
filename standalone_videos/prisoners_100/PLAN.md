# Standalone video V1: 100 prisoners and 100 boxes (plan, version 1)

**Status:** version 1, 2026-12-11, written by Claude in the format of `discrete/videos/PLAN_4_5.md`, then compared
with Veritasium's video on the owner's request (section "Against Veritasium's video"). Not yet seen by the owner, not
reviewed. Every number below is checked in `check_plan_numbers.py` next to this file (run from the repo root: 66
checks, 0 failures; it also counts the narration of every beat against the budget table, checks all 178 quoted
anchor phrases against the narration of their beat, and finds the longest stretch without an anchored step, 7.7 s).
No scene, narration file or render exists yet.

| idea | result | proposed scene key / class | planned length |
|------|--------|----------------------------|----------------|
| V1 of `standalone_videos/IDEAS.md`: 100 prisoners each open 50 of 100 boxes; all must find their own number | following the loops wins with probability 1 - (1/51 + ... + 1/100) = 0.3118, and never less than 1 - ln 2 = 0.3069 | `prisoners` / `PrisonersNarrated` | about 11.5 min (Q3) |

## Read first: three things found while planning

**F1. Facts behind the story.** The puzzle was posed by Anna Gal and Peter Bro Miltersen in a 2003 paper on data
structures (ICALP 2003). Eugene Curtin and Max Warshauer proved in 2006 (Mathematical Intelligencer 28) that no plan
beats the loop strategy. The video says the second fact in one sentence (beat `forever`) and does not prove it. Both
rest on MathWorld and Wikipedia; the original papers were not read. The anecdote in `random_answer` (Miltersen did not
find the plan himself until a colleague pointed it out, and left it as an exercise in the paper) is Veritasium's
(transcript 2:30-3:00), not checked elsewhere.

**F2. The simulation uses 10,000 games, not 1,000.** With seed 509, 1,000 games give exactly 300 wins (30.0%), which
sits below the 30.7% the video calls a floor one beat later; a careful viewer would see a contradiction that is only
noise. 10,000 games give 3,150 wins (31.5%). The counter runs on a log axis as in `coin_frequency.py`.

**F3. "Never below 30.7%" gets a real proof, for free.** The usual telling says the chance "tends to" 1 - ln 2. The
bar for 1/k spans [k-1, k] and lies under the curve 1/x there, so 1/(n+1) + ... + 1/(2n) < ln 2 for every n: the
prisoners win with probability above 1 - ln 2 for any number of prisoners, not only in the limit. This is one picture
(beat `forever`) and links the video to the integral test in analysis.

## Against Veritasium's video (the owner likes its explanation)

Reference: Veritasium, "The Riddle That Seems Impossible Even If You Know The Answer" (2022-06-30, 17:45, 19 M views),
transcript and 18 frames in `_reference_veritasium/` (see its README for the beat map).

**His path:** setup on a 10 x 10 grid of boxes; (1/2)^100 "thirty zeros then an eight" with a grain-of-sand
comparison; Miltersen did not find the plan himself; the rule; all boxes form closed loops, you start "at the farthest
point from your slip"; a loop through all 100 boxes counted on a whiteboard (100! rows, each loop written 100 ways,
so 100!/100 loops and chance 1/100), then "this is a general result" for 99, 98, ...; the sum 0.69, 31%, "better than
two prisoners guessing"; each prisoner still 1/2; histograms of how many prisoners find their number (guessing: a
bump at 50; loops: a spike of 31% at 100 and 69% spread below 50); the "why am I on my own loop" doubt answered with
slip and box as Lego bricks; the friendly guard who swaps two slips; the malicious guard beaten by renumbering the
boxes; the limit with rectangles under 1/x and ln 2.

**Taken into this plan:**

- B1 the Miltersen anecdote (end of `random_answer`);
- B2 "your number waits in the last box of your loop" (`return_answer`);
- B3 the rows-then-rotate count for a loop through all 100 boxes, before the general length (`count`): it explains
  where 59! (now 60!/60) comes from, which version 1 only stated;
- B4 "better than two prisoners guessing" (`sum`), which also closes the loop with beat `two`;
- B5 the two histograms of how many prisoners find their number (`fair`), built from our own 10 000 games; they
  replace the coins analogy of version 1, which said the same thing less precisely.

**Where this plan goes further (keep these):**

- small cases on screen: two prisoners and two boxes (`two`) show that a plan can only tie the wins together; eight
  boxes for the walk; all 24 arrangements of four (`four`) as an exact check of the formula;
- why the chain must come back: one arrow in and one out per box, so a chain cannot run into a loop from outside
  (`return_answer`, with the lollipop picture crossed out). His Lego bricks show the same idea without saying why a
  dead end or a side entry is impossible;
- the general length: he proves 1/100 and asserts the rest; `count` derives 1/60 with the same idea;
- why the cases may be added: two loops longer than 50 cannot coexist (`sum`). He adds the 1/L without saying why;
  slip 3 shows what goes wrong below half (the sum passes 1);
- the floor: he says the rectangles "approximate" the area; here the bars lie under the curve, so 1 - ln 2 is a
  true lower bound for every number of prisoners (`forever`, finding F3);
- optimality (Curtin and Warshauer, 2006), which he does not mention;
- predict cards, find the slip, a final task, as in the series.

**Not taken:** the street interviews and the grain-of-sand and millimetre-to-universe comparisons (his style, not
ours, and the predict cards do the interviews' job). The malicious guard: his fix "add five to every box number"
only works if the guard does not know the relabelling; the honest version is a relabelling chosen at random in secret
before the game. It is a good teaser for the comments (Q4), not part of the main line.

**Overlap to be aware of:** the final task (the friendly guard's swap) is in his video at 12:15, as one sentence
("break it in half"); here it is a predict card with the exact two boxes to swap and the split shown on S8.

## The format

As the discrete videos (`discrete/videos/PLAN.md`, DECISIONS #42, #43): Armenian narration voiced by TTS (Gemini,
voice Sadaltager) only after a silent draft, predict cards as `<key>_ask` / `<key>_answer` beats with a 6 s thinking
ring between them and three options built from real mistakes, a "find the slip" beat, a takeaway card whose rows
appear as they are named, and one final task posed and solved at the end. The owner's review rules for narrated
videos apply (`animations/tools/non_essential/codex_video_brief.md`): a picture appears when the voice names it (every
step tied to an anchor phrase, passed to `until_phrase`), no beat opens on an empty screen, no still picture held long,
a failed try shown before the argument, emphasis by `Circumscribe`, `Indicate` or `soft_wiggle`, the video works on its
own, the simplest example that makes the point (2, then 8 boxes; 4 for the full check).

**Colours.** House palette only. RED means wrong or failed, as in the discrete series.

- Box numbers (on the front of a box) INK; slip numbers (on the paper inside) INK on a BG slip with a MUTED border.
- The number a prisoner is looking for is ORANGE (the prisoner's token is an ORANGE disc with the number in BG).
  Found: the slip turns BLUE with a check. Not found: a RED cross on the token.
- Arrows from a box to the box its slip names: MUTED; the arrows a prisoner walks: ORANGE.
- Loops: a loop of at most half the boxes is BLUE, a longer one ORANGE with RED crosses on its prisoners.

**Spoken forms** (the narration has no Latin letters; the Armenian is written from the English below during the
build, through the `armenian-style-guide` skill): factorials «վաթսուն ֆակտորիալ»; ln 2 «երկուսի բնական լոգարիթմ»;
1/51 «մեկ բաժանած հիսունմեկի»; percentages in words; no letter names at all (a loop's length is always a number in
the voice; the general formula is only on screen). Plural address, as in the series.

**Pacing estimate:** seconds of a beat = characters x 60 / 700 (ratio Armenian to English 1.0, measured for videos 4
and 5, finding F3 of `PLAN_4_5.md`).

## Goal and misconceptions

**After the video the student can:** state the loop strategy; explain why the chain from your own box must return to
your number (one arrow in and one out per box); say why everyone wins exactly when no loop is longer than half; count
the arrangements with a loop of a given length above half (n!/L) and add those cases (they cannot overlap); and see
that the plan does not change anyone's own chance, only ties the chances together.

| # | misconception | where |
|---|---------------|-------|
| M1 | each prisoner has 1/2, so all together have (1/2)^100 whatever they do | card `random`, beats `two` and `fair` |
| M2 | following the slips you can end up circling a loop that does not contain your number | card `return` |
| M3 | the plan makes each prisoner luckier | `fair` |
| M4 | adding 1/L over lengths works for any cut-off (e.g. 30 tries) | slip 2 (the sum is 1.19) |
| M5 | it does not matter which box you open first | slip 1 |
| M6 | with more prisoners the chance must go to zero | `forever` |

## Working title

"100 prisoners, 100 boxes, and a plan that saves them 31% of the time" (English working title; the Armenian title is
written in the build through the style guide).

## Layout

Frame 14.2 x 8, origin in the middle. The title stays at the top all video (Text 30, y 3.6).

- **ROOM**: 100 boxes in a 10 x 10 grid, cell 0.42, box 0.34 x 0.34, centre (-3.4, -0.3); the number on each box in
  MathTex 12. The slips come from the arrangement ARR100 = the first shuffle of `random.Random(509)` (also game 1 of
  the simulation).
- **TOKENS**: the 100 prisoners as INK discs (radius 0.11) in a 10 x 10 block, spacing 0.3, centre (3.6, -0.3).
- **ROW8**: eight boxes in a row, box 1.0 x 0.8, centres x = -5.25 + 1.5 (i - 1), y = 0.6; box number on the front
  (MathTex 32). An opened box shows its slip above it (0.7 x 0.45, centre y 1.55, MathTex 30). The slips are S8: box 1
  holds 5, box 2 holds 7, box 3 holds 8, box 4 holds 4, box 5 holds 3, box 6 holds 1, box 7 holds 2, box 8 holds 6.
  Its loops: 1 -> 5 -> 3 -> 8 -> 6 -> 1 (length 5), 2 -> 7 -> 2 (length 2), 4 -> 4 (length 1).
- **LOOPS8**: the same eight boxes, scaled to 0.75, arranged as loops: the 5-loop on a regular pentagon of radius 1.6
  round (-3.6, -0.5), box 1 on top, going clockwise in loop order (1, 5, 3, 8, 6); the 2-loop at (0.9, -0.5) and
  (2.5, -0.5); box 4 at (4.9, -0.5) with a small arrow back to itself. Loop arrows are curved, MUTED, stroke 3.
- **BOTTOM**: formulas and lines of text under ROW8, y from -1.0 to -3.3, full width.
- **RP**: the right panel when the left half holds a picture: x from 0.2 to 6.7 (centre 3.45), y from -2.9 to 2.9.
- A phrase in straight double quotes in the animation column is an anchor: the step waits for the voice to reach it.
  On-screen words are given in English in single quotes; the Armenian is written in the build.

## Beats

<!-- beats:prisoners -->
| key | narration (English, complete) | animation | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Here is a famous puzzle. One hundred prisoners are numbered from one to one hundred. In a room stand one hundred boxes, and in each box lies a slip with one of the numbers, shuffled at random. One by one, the prisoners enter, and each may open fifty boxes. If every prisoner finds their own number, all go free; if even one fails, nobody does. They may agree on a plan beforehand, but once the game starts they cannot talk or leave any signs. | 1. From the first words the title is on screen and TOKENS fade in as a block (1 s); at "One hundred prisoners" the block pulses; at "numbered from one to one hundred" tokens 1, 2, 3 and 100 grow to radius 0.2 with their numbers (MathTex 16) and shrink back.<br>2. At "In a room stand one hundred boxes" ROOM fades in row by row (1.5 s); at "a slip with one of the numbers" four boxes (3, 27, 58, 91) flip open and show their slips from ARR100; at "shuffled at random" the four slips swap places twice (0.8 s) and the lids close.<br>3. At "One by one, the prisoners enter" token 1 slides to the room's right edge (x -1.2); at "each may open fifty boxes" 50 boxes of ROOM (a random half, seed 509) light up with a MUTED fill (0.8 s) and RP shows '50 of 100' (Text 26, y 2.4); the fill fades and token 1 returns.<br>4. At "If every prisoner finds their own number" RP line 'all 100 find theirs: all free' with a BLUE check; at "if even one fails" line 'one fails: nobody' with a RED cross.<br>5. At "They may agree on a plan beforehand" the tokens gather into a tight cluster (1 s); at "once the game starts" a MUTED vertical wall drops at x 0 between the cluster and ROOM, with 'no talking, no signs' under it. | 100 prisoners, 100 boxes, 50 openings each |
| `random_ask` | Suppose each prisoner simply opens fifty boxes at random. What is the chance that all one hundred succeed? About one half, about one in a hundred, or less than one in a billion billion? Pause the video and try. | 1. RP clears, the wall goes. At "opens fifty boxes at random" token 1 walks to ROOM and 50 random boxes flash open and shut in quick succession (1.5 s).<br>2. At "What is the chance" the predict card in RP (centre (3.45, -0.2)): question 'All 100 succeed at random: the chance?'; the options appear as read: a) 'about 1/2' at "About one half", b) 'about 1/100' at "about one in a hundred", c) 'less than 1 in 10^18' at "less than one in a billion billion"; at "Pause the video and try" the pause sign pulses.<br>3. After the clip: the ring, 6 s. | none new |
| `random_answer` | The third, and by far. Each prisoner finds their number with probability one half. Choosing at random, the prisoners do not affect each other, so we multiply: one half to the hundredth power. That is zero point, then thirty zeros, and only then a seven. One half is the chance of one prisoner, not of all of them. Yet there is a plan that wins more than thirty percent of the time. Even the computer scientist who invented this puzzle, Peter Bro Miltersen, did not see it until a colleague showed him. | 1. The right-answer mark on option c.<br>2. At "Each prisoner finds their number with probability one half" the card fades; RP top: `\tfrac12` beside a small token (MathTex 40, y 2.2); at "Choosing at random" the token flips a small coin; at "do not affect each other" four more tokens join it in a row, each flipping its own small coin at its own moment (1 s).<br>3. At "so we multiply" a row of factors `\tfrac12\cdot\tfrac12\cdots\tfrac12` with a brace '100' appears under it; at "one half to the hundredth power" it collapses into `\left(\tfrac12\right)^{100}`.<br>4. At "zero point, then thirty zeros" `=0.\underbrace{00\ldots0}_{30}7888\ldots` (MathTex 36); the 30 zeros pulse; at "and only then a seven" the 7 gets an ORANGE Circumscribe.<br>5. At "One half is the chance of one prisoner" option a's text reappears small in MUTED beside `\tfrac12` and is crossed out in RED.<br>6. At "Yet there is a plan" everything in RP fades; a large `31\%` (MathTex 72, BLUE) grows in the middle of RP with a soft wiggle.<br>7. At "Even the computer scientist" a caption under it: 'P. B. Miltersen, 2003: posed the puzzle' (Text 20, MUTED); at "until a colleague showed him" a second line 'the plan came from a colleague'. | (1/2)^100 = 7.9 x 10^-31 (30 zeros after the point, then 7888...); 31% |
| `two` | How can a plan help, if each prisoner still opens only half the boxes? Take two prisoners and two boxes; each may open one. At random: one half times one half, a quarter. Now a plan: each opens the box with their own number. If the slips lie in order, both win; if they are swapped, both lose. One half! Another plan: both open box one. Then only one of them can find their number: zero. In all three plans each prisoner alone has one half. What changes is whether they win together. | 1. ROOM and TOKENS are still there from the first words, RP fades; at "only half the boxes" half of ROOM lights up MUTED once (0.8 s); then ROOM and TOKENS fade. At "Take two prisoners and two boxes" two boxes (1.4 x 1.1, at x -4.2 and -2.4, y 0.6) with numbers 1 and 2, and tokens 1 and 2 below them (y -1.2); at "each may open one" a '1 try each' tag.<br>2. At "At random" RP row 1: 'at random' and `\tfrac12\cdot\tfrac12=\tfrac14` (MathTex 34).<br>3. At "each opens the box with their own number" ORANGE arrows from token 1 to box 1 and from token 2 to box 2; at "If the slips lie in order" both boxes open showing slips 1, 2 (BLUE, checks on both tokens); at "if they are swapped" the slips swap places (0.8 s), turn RED, crosses on both tokens; at "One half!" RP row 2: 'each opens their own' and `\tfrac12`, BLUE.<br>4. At "both open box one" both arrows go to box 1; slip 1 in box 1: token 1 check, token 2 cross; slips swapped: token 2 check, token 1 cross; at "zero" RP row 3: 'both open box 1' and `0`, RED.<br>5. At "In all three plans each prisoner alone" a small tag `\tfrac12` appears beside each of the two tokens and stays; at "whether they win together" rows 1 to 3 get a column of results: 'apart', 'together', 'never together' (Text 22, MUTED), and row 2 gets a BLUE Circumscribe. | 1/4; 1/2; 0 |
| `strategy` | Here is the plan. Open the box with your own number. Read the slip inside, and open the box with that number. Keep going until you find your number or run out of tries. Let us watch it with eight prisoners and eight boxes, each opening four. Prisoner two opens box two and finds seven; box seven holds two: found on the second try. Prisoner three: box three, eight; box eight, six; box six, one; box one, five. Four boxes, and no three. It was in box five, one step too far. | 1. The two-box picture fades. From the first words RP-free BOTTOM shows the rule in three lines (Text 26, y -1.4, -2.0, -2.6), each appearing at its phrase: at "Open the box with your own number" line 1 'open the box with your number'; at "open the box with that number" line 2 'then the box named by the slip'; at "Keep going until" line 3 'until you find it,'; at "run out of tries" the line ends with 'or the tries run out'.<br>2. At "eight prisoners and eight boxes" ROW8 appears box by box (1 s); at "each opening four" a '4 tries' tag on the right (x 6.3, y 0.6); the rule lines shrink into the bottom left corner.<br>3. At "Prisoner two opens box two" token 2 (ORANGE) appears under box 2 and box 2 opens: slip 7; at "box seven holds two" an ORANGE arrow from box 2 to box 7, box 7 opens: slip 2 turns BLUE, a check on the token; a counter under the token '2 of 4'. The boxes close.<br>4. At "Prisoner three" token 3 under box 3; at "box three, eight" box 3 opens (slip 8); at "box eight, six" ORANGE arrow 3 -> 8 and box 8 opens (6); at "box six, one" arrow 8 -> 6, box 6 opens (1); at "box one, five" arrow 6 -> 1, box 1 opens (5); counter '4 of 4'.<br>5. At "Four boxes, and no three" a RED cross on token 3; at "It was in box five" a dashed ORANGE arrow 1 -> 5 and box 5 opens in MUTED: slip 3, with a RED Circumscribe; 'one step too far' (Text 22) under it. | S8; prisoner 2 finds it on try 2; prisoner 3 needs 5 tries |
| `return_ask` | Notice something. Prisoner three's chain was heading back to the number three. Is that luck? When you follow the slips from your own box, is the chain sure to come back to your number, or can it end up circling in a loop that does not contain it? It can get stuck, it always comes back, or it depends on the arrangement. Pause the video and try. | 1. The boxes close, the arrows stay. At "heading back to the number three" the dashed arrow 1 -> 5 and slip 3 pulse; at "Is that luck?" a '?' plate beside token 3; at "is the chain sure to come back" the walked arrows 3 -> 8 -> 6 -> 1 light up in order (1 s) and the dashed 1 -> 5 flashes.<br>2. At "can it end up circling" BOTTOM left (centre (-3.2, -2.0)): a small sketch in MUTED of a chain of four dots running into a loop of three dots (a lollipop shape), with a '?'.<br>3. At "It can get stuck" the predict card in BOTTOM right (centre (3.2, -1.9)): question 'Following the slips from your own box:'; options as read: a) 'it can get stuck in a loop without your number' at "It can get stuck", b) 'it always comes back to your number' at "it always comes back", c) 'it depends on the arrangement' at "it depends on the arrangement"; at "Pause the video and try" the pause sign pulses.<br>4. After the clip: the ring, 6 s. | none new |
| `return_answer` | It always comes back. Draw an arrow from each box to the box named by its slip. Every box has one arrow out, and also exactly one arrow in, because each number is written on exactly one slip. A chain that runs into a loop from outside would need a box with two arrows in. So the arrows split into closed loops, and the slip that points back to your own box carries your number. Your number always waits in the last box of your loop. You find it exactly when your loop has at most as many boxes as you have tries. | 1. The right-answer mark on option b; the card fades.<br>2. At "Draw an arrow from each box" the eight MUTED arrows of S8 are drawn above ROW8 one by one (1.6 s; curved, the arrow 4 -> 4 a small hook).<br>3. At "one arrow out" box 3 pulses with its outgoing arrow; at "exactly one arrow in" box 3's incoming arrow (from 5) pulses; at "each number is written on exactly one slip" all slips flash open together (the eight numbers 1 to 8, each once) and close.<br>4. At "A chain that runs into a loop from outside" the lollipop sketch from `return_ask` comes back to the middle of BOTTOM; at "would need a box with two arrows in" the sketch: the dot where the chain meets the loop gets a RED ring and its two incoming arrows thicken in RED; the sketch fades with a RED cross.<br>5. At "the arrows split into closed loops" ROW8 morphs into LOOPS8 (2 s; arrows follow).<br>6. At "the slip that points back to your own box" on the 5-loop the arrow 6 -> 1 thickens; at "carries your number" box 6's slip opens: 1, ORANGE, and token 1 appears beside box 1; BOTTOM: 'the arrow into your box comes from your slip' (Text 24).<br>7. At "the last box of your loop" an ORANGE dot runs once round the 5-loop from box 1 and stops on box 6, which pulses ('last').<br>8. At "at most as many boxes as you have tries" BOTTOM line 2: 'found  <=>  loop length <= tries' (Text 26). | S8 has loops of lengths 5, 2, 1 |
| `groups` | Here are all the loops of our eight boxes: one of length five, one of length two, one of length one. Prisoners two and seven are on the short loop: both win. Prisoner four finds the number at once. But the five prisoners on the long loop all fail. Everyone on a loop wins or loses together. So all prisoners win exactly when no loop is longer than half the boxes. | 1. BOTTOM clears. At "one of length five" the 5-loop's arrows turn ORANGE and a tag `5` appears beside it; at "one of length two" the 2-loop BLUE with `2`; at "one of length one" box 4's hook BLUE with `1`.<br>2. At "Prisoners two and seven" tokens 2 and 7 appear under their boxes with BLUE checks; at "Prisoner four finds the number at once" token 4 with a check.<br>3. At "the five prisoners on the long loop" tokens 1, 5, 3, 8, 6 appear inside the pentagon, then RED crosses on all five, one after another (1 s).<br>4. At "wins or loses together" each loop gets a translucent hull in its colour (opacity 0.12).<br>5. At "no loop is longer than half" BOTTOM: 'everyone wins  <=>  every loop <= half' (Text 28), and on the 5-loop `5>4` in RED beside its tag. | loops 5, 2, 1; tries 4 |
| `count` | How often is there a loop longer than fifty? Start with a single loop through all one hundred boxes. Write its boxes in a row, in loop order: one hundred factorial rows. But a loop has no first box: it can be written starting from any of its one hundred boxes. So there are one hundred factorial over one hundred such loops, out of one hundred factorial ways to place the slips: the chance is one over one hundred. Now a loop of sixty. Choose its sixty boxes, make them a loop, sixty factorial over sixty ways, and fill the other forty boxes in forty factorial ways. Everything cancels: the chance is one over sixty. For any length above fifty, it is one over that length. | 1. LOOPS8 and the tokens fade. From the first words ROOM returns on the left (scaled 0.9) and RP clears.<br>2. At "a single loop through all one hundred boxes" the 100 boxes fly into a ring (radius 2.0 round (-3.4, -0.3)) joined by MUTED arrows (1.5 s).<br>3. At "Write its boxes in a row" the ring unrolls into a row of small boxes across RP's top (y 2.3, numbers hidden), each box at its place in the loop; RP: `100\cdot99\cdot98\cdots1=100!` (MathTex 34, y 1.5), the factors appearing as the boxes are placed.<br>4. At "a loop has no first box" the row rolls back into the ring, then the ring turns one box at a time (5 steps, 1.5 s) while a second row under the first shows the same loop written from the next box; at "any of its one hundred boxes" a tag 'x 100 rows, one loop'.<br>5. At "one hundred factorial over one hundred such loops" RP: `\frac{100!}{100}` (MathTex 36); at "out of one hundred factorial ways to place the slips" `P=\frac{100!/100}{100!}`; at "the chance is one over one hundred" `=\tfrac1{100}` and a frame round it.<br>6. At "Now a loop of sixty" the frame moves up and shrinks; ROOM returns, 60 boxes light up ORANGE at "Choose its sixty boxes" with `\binom{100}{60}`; at "make them a loop" the 60 fly into a smaller ring with ORANGE arrows and `\cdot\frac{60!}{60}`; at "fill the other forty boxes" the 40 others in MUTED around it and `\cdot\,40!`.<br>7. At "Everything cancels" `\frac{100!}{60!\,40!}\cdot\frac{60!}{60}\cdot40!=\frac{100!}{60}` with the cancelling factorials struck in pairs (1.2 s); at "one over sixty" `P=\tfrac1{60}`.<br>8. At "For any length above fifty" the frame's content becomes `P(\text{loop of length }L)=\tfrac1L,\ L>50` (MathTex 32). | 100!/100 loops of length 100, P = 1/100; C(100,60) (60!/60) 40! = 100!/60; P = 1/L for L > 50 |
| `sum` | Two loops longer than fifty would need more than one hundred boxes, so these cases never happen together, and we may add them. The chance of failure is one over fifty-one, plus one over fifty-two, and so on up to one over one hundred: about sixty-nine percent. So the prisoners win with probability about thirty-one percent. That is better than the chance that just two prisoners succeed by guessing, one quarter. | 1. ROOM fades, RP stays. At "Two loops longer than fifty" two ORANGE rings of 51 small dots each slide toward a box labelled '100 boxes'; at "more than one hundred boxes" they overflow it and `51+51>100` appears; at "never happen together" the overflowing box shakes and gets a RED cross.<br>2. At "we may add them" the rings fade; RP: `P(\text{fail})=`; at "one over fifty-one" the term `\tfrac1{51}`; at "one over fifty-two" `+\tfrac1{52}`; at "and so on up to one over one hundred" `+\cdots+\tfrac1{100}`.<br>3. At "about sixty-nine percent" `\approx 0.688` (MathTex 40, ORANGE).<br>4. At "win with probability" `P(\text{win})=1-0.688\approx 0.312` (MathTex 44, BLUE) in a frame.<br>5. At "just two prisoners succeed by guessing" two small tokens beside the frame with `\tfrac12\cdot\tfrac12=0.25` and `0.312>0.25` (MathTex 30). | 1/51 + ... + 1/100 = 0.688; P(win) = 0.312 > 1/4 |
| `four` | Let us check this formula on four prisoners, each opening two boxes. Here are all twenty-four arrangements, drawn as loops. In ten of them no loop is longer than two. The formula says one, minus one third, minus one quarter: five twelfths, which is ten out of twenty-four. | 1. RP fades. At "four prisoners, each opening two" a tag '4 boxes, 2 tries each' (Text 24, top left).<br>2. At "all twenty-four arrangements" a 6 x 4 grid of small loop pictures (cell 1.05 x 1.0, centre (-3.0, -0.4); four dots on a square, arrows of the permutation) appears row by row (2 s), ordered by loop type: 1 with no swaps, 6 with one swap, 3 with two swaps, 8 with a loop of three, 6 with a loop of four.<br>3. At "In ten of them" the first ten cells get BLUE frames one after another (1.2 s), the other fourteen RED frames; a tally `10/24` on the right (x 3.5, y 1.0).<br>4. At "The formula says" RP: `1` (MathTex 40); at "minus one third" `-\tfrac13` and the 8 cells with a 3-loop flash; at "minus one quarter" `-\tfrac14` and the 6 cells with a 4-loop flash; at "five twelfths" `=\tfrac5{12}`; at "ten out of twenty-four" `=\tfrac{10}{24}` with a BLUE check next to the tally. | 24 arrangements; 10 wins; 1 - 1/3 - 1/4 = 5/12 |
| `simulate` | And now the real game, played ten thousand times by a computer, with one hundred prisoners each time. The prisoners win three thousand one hundred and fifty times: thirty-one and a half percent, close to what we computed. | 1. The grid fades. From the first words ROOM returns small (scale 0.55, top left) and a 20 x 20 grid of small squares (0.16) on the left (centre (-3.6, -0.9)) starts filling one game at a time, BLUE for a win, RED for a loss (games 1 to 400, 6 s, speeding up).<br>2. At "played ten thousand times" RP: a log axis of games from 1 to 10 000 (x 0.6 to 6.4, y -2.4) and the share of wins on y from 0 to 0.6; the running share is drawn as the games go on, with a dashed BLUE line at 0.312; at "with one hundred prisoners each time" the small ROOM pulses and a tag '100 prisoners, 50 tries' appears under it.<br>3. At "three thousand one hundred and fifty" the counter stops at `3150/10\,000` (MathTex 36); at "thirty-one and a half percent" `=31.5\%`; at "close to what we computed" the dashed 0.312 line pulses and a small copy of the `sum` frame `P(\text{win})\approx0.312` appears beside it. | 10 000 games (seed 509): 3150 wins; after 100, 400, 1000 games: 26, 120, 300 |
| `forever` | What if there are a million prisoners? Look at the fifty bars of one over fifty-one up to one over one hundred. Each bar lies under the curve one over x, so their total is less than the area under the curve from fifty to one hundred, which is the natural logarithm of two. And this holds for any number of prisoners: they win with probability more than one minus the logarithm of two, about thirty point seven percent. In two thousand and six it was proved that no plan does better. | 1. The simulation fades. At "a million prisoners" a tag '1 000 000' on the top right.<br>2. At "the fifty bars" axes on the left half (x from 50 to 100 over 6.4 units, y from 0 to 0.025 over 3 units; origin (-6.4, -2.4)); 50 BLUE bars of width 1 appear, the k-th over [k-1, k] with height 1/k (1.2 s).<br>3. At "Each bar lies under the curve one over x" the ORANGE curve 1/x from 50 to 100 is drawn over them; one bar is magnified in an inset (top left corner of the bar touching the curve at its right end).<br>4. At "the area under the curve" the area under the curve fills ORANGE at opacity 0.25; RP: `\tfrac1{51}+\cdots+\tfrac1{100}<\int_{50}^{100}\tfrac{dx}{x}` (MathTex 32); at "the natural logarithm of two" `=\ln 2\approx0.693` joins it with an ORANGE Circumscribe.<br>5. At "for any number of prisoners" the '1 000 000' tag pulses and the bars' labels change to `\tfrac1{n+1}+\cdots+\tfrac1{2n}<\ln2`; at "more than one minus the logarithm of two" `P(\text{win})>1-\ln 2` (MathTex 40, BLUE) in a frame; at "about thirty point seven percent" `\approx 0.307` joins it and under it a small table of 8, 100, 1 000 000 prisoners with 0.365, 0.312, 0.307.<br>6. At "In two thousand and six" a line under the frame 'best possible (Curtin, Warshauer, 2006)' (Text 22, MUTED); at "no plan does better" the frame pulses. | 1/51 + ... + 1/100 < ln 2 = 0.693; 1 - ln 2 = 0.3069; P(win) for 8, 100, 10^6 prisoners: 0.3655, 0.3118, 0.3069 |
| `fair` | Does the plan make anyone luckier? No. The loop of prisoner one is equally likely to have any length from one to one hundred, so their chance is still one half, like everyone's. What changes is how the wins fall together. In each of our ten thousand games, count the prisoners who found their number. Guessing at random, it is about fifty almost every time, and never all one hundred. With the loops, either all one hundred find it, thirty-one percent of the time, or fewer than fifty do. They win all together, or most of them lose together. | 1. Bars and RP fade. At "make anyone luckier" token 1 (ORANGE, large) in the middle left.<br>2. At "equally likely to have any length" 100 thin bars of equal height 1/100 over lengths 1 to 100 (x from -6.4 to -0.4, y 0.4 to 2.0); at "still one half" the first 50 turn BLUE, the rest ORANGE; `\tfrac{50}{100}=\tfrac12` in RP.<br>3. At "like everyone's" a row of 10 tokens appears in RP, each with a small `\tfrac12` tag; at "how the wins fall together" ORANGE threads link the ten tokens in groups (as loops); then token, bars and tokens fade.<br>4. At "In each of our ten thousand games" two histograms stacked on the left (x axis 0 to 100 prisoners over 6.4 units; y axis share of games): the top one titled 'guessing', the bottom one 'loops'; at "count the prisoners who found their number" both x axes get the label 'prisoners who found their number'.<br>5. At "Guessing at random" the top histogram grows (games added in 10 steps, 2 s): a narrow bump round 50 (the scene simulates guessing with its own generator, seed 510); at "never all one hundred" the bar at 100 is marked `0` in RED.<br>6. At "With the loops" the bottom histogram grows from the 10 000 games of `simulate`: a single tall bar at 100 and a low spread from 0 to 49; at "thirty-one percent of the time" the bar at 100 gets `31.5\%` (BLUE); at "fewer than fifty do" a brace over 0-49 with `68.5\%` (ORANGE) and an empty band 50-99 marked 'never'.<br>7. At "They win all together" the bar at 100 pulses; at "most of them lose together" the 0-49 spread pulses. | the length of one prisoner's loop is uniform on 1..100; P = 1/2 for each prisoner; loops: 100 winners in 3150 of 10 000 games, otherwise 100 - L winners (at most 49), never 50-99 |
| `mistakes` | Now find the slip. First: it does not matter which box I open first. What is forgotten? Only from your own box is the chain sure to reach your number; from another box you may walk a loop that does not contain it. Second: with thirty tries, the chance of failure is one over thirty-one, plus and so on up to one over one hundred. That sum is one point one nine, more than one! Below half, several long loops can exist at once, so we cannot simply add. | 1. Everything fades; the heading 'Find the slip' (Text 32, ORANGE) at the top left.<br>2. At "First" line 1 (Text 24): 'it does not matter which box I open first'; at "What is forgotten?" a '?' pulses beside it for 2 s; at "Only from your own box" a small 5-loop with the start box ringed BLUE; at "from another box" a second small picture: two loops, the start on the loop without the ORANGE number; the line turns RED, reason: 'start from your own box'.<br>3. At "Second" line 2 starts with a '30 tries' tag; at "one over thirty-one" it goes on 'P(fail) = 1/31'; at "up to one over one hundred" '+ ... + 1/100'; at "one point one nine" `=1.19>1` in RED beside it; at "several long loops can exist at once" two small loops of 40 dots side by side inside a '100' box; the line turns RED, reason: 'below half, the cases overlap'. | 1/31 + ... + 1/100 = 1.19; two loops of 40 fit into 100 |
| `takeaway` | Let us sum up. The slips turn the boxes into arrows, and the arrows close into loops. Start from your own box, and you walk your own loop. Everyone wins exactly when no loop is longer than half. A loop longer than half appears with probability one over its length, so the plan wins about thirty-one percent, and never less than one minus the logarithm of two. | The takeaway card, centred at y -0.2; each row appears when it is named.<br>1. At "The slips turn the boxes into arrows" row 1: a small 3-loop and 'slips make arrows, arrows close into loops'.<br>2. At "Start from your own box" row 2: an ORANGE walked loop and 'start from your own box: you walk your loop'.<br>3. At "Everyone wins exactly when" row 3: 'all win  <=>  no loop longer than half'.<br>4. At "appears with probability one over its length" row 4 opens with `P=\tfrac1L\ (L>50)`; at "the plan wins about thirty-one percent" `P(\text{win})\approx0.312`; at "never less than one minus the logarithm of two" `>1-\ln2`, and the card gets its frame. | 1/L; 0.312; 1 - ln 2 |
| `final_ask` | And the final task. Now one prisoner, who enters first, may look into all the boxes and swap the slips of two boxes, then leave without a word. Can the prisoners now be sure to win? No, it stays at thirty-one percent; yes, always; or only if the longest loop is shorter than seventy-five. Pause the video and try. | 1. The card fades. From the first words ROW8 returns with S8 and a '4 tries' tag. At "may look into all the boxes" a MUTED helper token opens all eight boxes at once (slips visible); at "swap the slips of two boxes" two slips lift and hover with a two-way arrow (no boxes chosen yet).<br>2. At "Can the prisoners now be sure to win?" the predict card in BOTTOM (centre (0, -2.0)): question 'One swap before the game: can they be sure to win?'; options as read: a) 'no, still 31%' at "No, it stays", b) 'yes, always' at "yes, always", c) 'only if the longest loop < 75' at "only if the longest loop"; at "Pause the video and try" the pause sign pulses.<br>3. After the clip: the ring, 6 s. | none new |
| `final_answer` | Yes, always. There is at most one loop longer than fifty. If there is one, swap the slip of one of its boxes with the slip of the box fifty steps further along the loop. The long loop breaks into two: one of exactly fifty boxes, and one with the rest, at most fifty. Watch it on our eight boxes, where half is four: swap the slips in boxes one and six. The loop of five breaks into a loop of four and a loop of one. Now every loop has at most four boxes, and all eight prisoners win. And a question for the comments: what if the guard knows your plan, and puts all the slips into one loop of one hundred? | 1. The right-answer mark on option b; the card fades.<br>2. At "at most one loop longer than fifty" BOTTOM: `51+51>100` (MathTex 30, MUTED).<br>3. At "swap the slip of one of its boxes" a schematic ring of 70 dots (radius 1.4 at (3.6, -1.4)) appears with one dot ringed; at "fifty steps further along the loop" a marker runs 50 dots along the ring and rings that dot; at "breaks into two" the ring splits into a loop of 50 (BLUE) and a loop of 20 (BLUE), 'at most 50 each'.<br>4. At "Watch it on our eight boxes" the schematic fades; ROW8 morphs into LOOPS8 with the 5-loop ORANGE; at "swap the slips in boxes one and six" slips 5 (box 1) and 1 (box 6) lift, cross and drop into each other's box (1.2 s).<br>5. At "The loop of five breaks into a loop of four and a loop of one" the arrows re-route: box 1 gets a hook to itself, boxes 6, 5, 3, 8 form a square loop (6 -> 5 -> 3 -> 8 -> 6); both BLUE with tags `4` and `1`.<br>6. At "every loop has at most four boxes" the four tags `4`, `1`, `2`, `1` pulse one after another and the '4 tries' tag with them.<br>7. At "all eight prisoners win" tokens 1 to 8 appear under their boxes with BLUE checks one after another (1.2 s).<br>8. At "a question for the comments" the eight boxes and tokens shrink into the left half; at "the guard knows your plan" a MUTED guard token on the right; at "one loop of one hundred" a ring of 100 small ORANGE boxes beside it with a '?' plate and the line 'your answer in the comments' (Text 24); everything stays; wait 3 s (the closing frame). | swap boxes 1 and 6 in S8: loops 4, 1, 2, 1; a 70-loop splits into 50 and 20 |

## Predict cards

| card | where | question | options | right | why the others are wrong (said in the answer beat) |
|------|-------|----------|---------|-------|-----------------------------------------------------|
| `random` | RP, beside ROOM | All 100 open 50 random boxes: the chance that all succeed? | a) about 1/2; b) about 1/100; c) less than 1 in 10^18 | c | a) is the chance of one prisoner, not of all (said); b) is a guess with no calculation (not said, the answer is shown as (1/2)^100 instead) |
| `return` | BOTTOM, under ROW8 with prisoner 3's arrows | Following the slips from your own box: | a) it can get stuck in a loop without your number; b) it always comes back to your number; c) it depends on the arrangement | b | a) would need a box with two arrows in (said, with the lollipop sketch crossed out); c) the argument uses nothing about the arrangement |
| `final` | BOTTOM, under ROW8 | One swap before the game: can they be sure to win? | a) no, still 31%; b) yes, always; c) only if the longest loop < 75 | b | c) the swap can cut any loop of up to 100 boxes into 50 and the rest; a) forgets the helper sees everything |

## The final task

**Statement (on screen and aloud):** before the game, one prisoner may look into all boxes and swap the slips of two
boxes, then may not communicate. Can the prisoners be sure to win? (A known variant; see `IDEAS.md`, Codex's viewer
task for V1.)

**Solution on screen** (beat `final_answer`): at most one loop is longer than 50. If the loop is a_0 -> a_1 -> ... ->
a_(L-1) -> a_0 with L > 50, swap the slips of a_0 and a_50: then a_0 -> a_51 -> ... -> a_(L-1) -> a_0 has L - 50 boxes
and a_1 -> ... -> a_50 -> a_1 has 50. Both are at most 50. On S8 (half = 4): a_0 = 1, a_4 = 6; swapping the slips of
boxes 1 and 6 leaves loops (1), (5 3 8 6), (2 7), (4). The check script runs the split for every L from 51 to 100.

## Find the slip

The slip "each has 1/2, so all have (1/2)^100" of version 1 is cut: `random_answer` and the histograms of `fair`
already take it apart.

| line on screen | what it forgot |
|----------------|----------------|
| it does not matter which box I open first | only the chain from your own box is sure to reach your number |
| 30 tries: P(fail) = 1/31 + ... + 1/100 | that sum is 1.19 > 1: below half, several long loops can coexist, so the cases overlap and 1/L is no longer the probability of a separate case (it is the expected number of loops of length L) |

## Takeaway card

1. Slips make arrows; arrows close into loops.
2. Start from your own box: you walk your own loop.
3. All win exactly when no loop is longer than half.
4. P(loop of length L) = 1/L for L > 50; P(win) = 0.312 > 1 - ln 2.

## Length budget

<!-- budget:prisoners -->
| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 442 | 38 |
| `random_ask` | 210 | 18 |
| `random_answer` | 501 | 43 |
| `two` | 483 | 41 |
| `strategy` | 474 | 41 |
| `return_ask` | 345 | 30 |
| `return_answer` | 512 | 44 |
| `groups` | 363 | 31 |
| `count` | 672 | 58 |
| `sum` | 413 | 35 |
| `four` | 272 | 23 |
| `simulate` | 221 | 19 |
| `forever` | 482 | 41 |
| `fair` | 542 | 46 |
| `mistakes` | 451 | 39 |
| `takeaway` | 359 | 31 |
| `final_ask` | 313 | 27 |
| `final_answer` | 604 | 52 |
| total | 7659 | 656 |

Planned range: 7000-7800 English characters (ratio 1.0): 10.9 min of voice, about 11.5 min of video with the three
rings, the pads and the closing hold. Longer than the discrete videos (9-10.5 min); the owner is fine with that (Q3). **Cut order** if the owner wants a
shorter video: `simulate` (the n = 4 check already confirms the formula; `fair` would then simulate its own games),
the Miltersen sentence of `random_answer`, the sixty-loop half of `count` (keep the loop through all 100 boxes and
say "the same count gives one over the length").

## Layout risks

- ROW8 is 11.5 units wide; slips open above it and arrows curve above the slips, so the arrows need y up to about 2.9,
  under the title (3.6). Arrows between far boxes (1 -> 5, 3 -> 8) must curve higher than near ones (2 -> 7 is five
  boxes apart and crosses others); in ROW8 they are drawn with heights by distance, and the loop picture (LOOPS8)
  replaces them as soon as the argument allows.
- The predict card `return` sits under ROW8 with prisoner 3's arrows still showing; BOTTOM has 2.3 units of height,
  so the options go in Text 22 on one line each.
- `four`: 24 pictures of 4 dots with arrows at 1.05 x 1.0 each; a 2-swap and a 4-loop must stay readable at that size
  (dots 0.06, arrows stroke 2, tip 0.08).
- `forever`: the bars run from 1/51 = 0.0196 to 1/100 = 0.01, so the y axis must start at 0 for the area argument to
  be honest; the gap between bars and curve is thin (at most 0.0004 per bar), hence the magnified inset.
- `simulate`: 10 000 games are computed in the scene (about 1-2 s in Python); only the first 400 are drawn as squares,
  the curve is sampled at about 200 points on the log axis.
- Tokens under boxes in LOOPS8 (pentagon) must not cover the arrows: tokens sit outside the pentagon in `groups`
  steps 2-3 for the short loops and inside for the long one.

## New helpers

A new shared file `animations/scenes/_prisoners.py` (the predict card, ring, plates and checks come from
`_discrete.py`):

- `Box(number, w, h)`: a box with its number on the front, `open(slip)` / `close()` animations, a slip that can lift,
  move and drop (for the swap).
- `BoxRow(perm, xs, y)` and `loop_layout(perm, centres, radii)`: the row and the loop picture, with `arrow(i)` curved
  by distance and `morph_to_loops()`.
- `token(number, colour)`: a prisoner disc.
- `mini_perm(perm, size)`: 4 dots with the permutation's arrows (beat `four`).
- Pure functions shared with the check script: `cycles(perm)`, `walk(perm, start, tries)`, `wins(perm, tries)`,
  `split_swap(perm, loop)`, `simulate(n, games, seed)`.

## Pipeline and checks

1. Owner's comments on this plan (and a review, if wanted: Q2).
2. Narration `animations/narration/prisoners.hy.json` from the English beats, through the `armenian-style-guide`
   skill, lint 0 errors; title in Armenian.
3. Scene `animations/scenes/prisoners_narrated.py` (`PrisonersNarrated`, subclass of `NarratedScene`), anchors checked
   with `tools/non_essential/check_anchors.py`, a dry run (`manim --dry_run`) before any render.
4. Silent draft (`NARRATION_DRAFT=1`, 480p15), contact sheet, fixes; then the owner's review.
5. Voice only when the owner says so (about 25 TTS calls with retakes, under $0.10 at the ledger's rate), soften
   breaths, level, 720p review render, final 1080p (VM split render if wanted).

## Open questions

Asked in the session with the interview tool on 2026-12-11; the owner's answers:

- **Q1** Framing: prisoners or a gentler story? **Prisoners.**
- **Q2** Review of this plan: a Fable agent, Codex, or none? **A Fable agent.**
- **Q3** Length: about 11.5 minutes, or the cut to about 10? **"No worries if it gets long"**: no cut.
- **Q4** The malicious guard (he knows the plan and puts all slips into one loop of 100)? **A teaser for the
  comments**: the last sentence of `final_answer` asks it, without the solution (a relabelling of the boxes chosen at
  random in secret before the game puts the prisoners back at 31%; "add five" alone is not enough against a guard
  who knows it).
