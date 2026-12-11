# Standalone video V1: 100 prisoners and 100 boxes (plan, version 2)

**Status:** version 2, 2026-12-11. Version 1 was written by Claude in the format of `discrete/videos/PLAN_4_5.md`,
compared with Veritasium's video on the owner's request, and reviewed by a Fable agent (the owner's choice, Q2; report
in `reviews/2026-12-11_plan_fable.md`). Version 2 applies that review: every finding was checked first (section
"Review log" at the end). Every number below is checked in `check_plan_numbers.py` next to this file (run from the
repo root: 83 checks, 0 failures; it also counts the narration of every beat against the budget table, checks all 233
quoted anchor phrases against the narration of their beat, and finds the longest stretch without an anchored step,
7.7 s). The owner's answers Q1-Q4 are at the end. No scene, narration file or render exists yet.

| idea | result | proposed scene key / class | planned length |
|------|--------|----------------------------|----------------|
| V1 of `standalone_videos/IDEAS.md`: 100 prisoners each open 50 of 100 boxes; all must find their own number | following the loops wins with probability 1 - (1/51 + ... + 1/100) = 0.3118, and never less than 1 - ln 2 = 0.3069 | `prisoners` / `PrisonersNarrated` | about 15 min (owner: length is fine, Q3; version 1 was 11.5) |

## Read first: three things found while planning

**F1. Facts behind the story.** The puzzle was posed by Anna Gál and Peter Bro Miltersen in a 2003 paper on data
structures (ICALP 2003). Eugene Curtin and Max Warshauer proved in 2006 (Mathematical Intelligencer 28) that no plan
beats the loop strategy; the video says this in one sentence (beat `forever`) and does not prove it. The anecdote in
`random_answer` (Miltersen did not find the plan himself until a colleague pointed it out) is told by Veritasium
(2:30-3:00), by a Utah State course page and, per the Fable review, by Wikipedia, which names the colleague (Sven
Skyum); my own search did not confirm the name, so the video says "a colleague". Wikipedia's history (mirror text
checked) also says the two authors first assumed the winning chance quickly tends to zero (used in `forever`).
These rest on MathWorld, Wikipedia and secondary pages; the original papers were not read.

**F2. The simulation uses 10,000 games, not 1,000.** With seed 509, 1,000 games give exactly 300 wins (30.0%), which
sits below the 30.7% the video calls a floor one beat later; a careful viewer would see a contradiction that is only
noise. 10,000 games give 3,150 wins (31.5%). The counter runs on a log axis as in `coin_frequency.py`.

**F3. "Never below 30.7%" gets a real proof, for free.** The usual telling says the chance "tends to" 1 - ln 2. The
bar for 1/k spans [k-1, k] and lies under the curve 1/x there, so 1/(n+1) + ... + 1/(2n) < ln 2 for every n, and the
area from n to 2n is ln 2 for every n: the prisoners win with probability above 1 - ln 2 for any number of prisoners,
not only in the limit. One picture (beat `forever`), and a link to the integral test in analysis.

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

**Taken into this plan:** the cold open with the stakes, the shock and the promise (`hook`); the Miltersen anecdote
and the invitation to pause and look for the plan (`promise`, his 2:15);
"your number waits in the last box of your loop" (`return_answer`); the rows-then-rotate count of a loop through all
100 boxes (`count_all`); "better than two prisoners guessing" (`sum`); the chart of the fifty bars (`sum`, reused by
`forever` and `fair_answer`); the two histograms of how many prisoners find their number (`together`, from our own
10 000 games); the friendly guard (`final_ask`); the malicious guard as the closing question (`teaser`).

**Where this plan goes further (keep these):**

- small cases on screen: two prisoners and two boxes (`two`) show that a plan can only tie the wins together; eight
  boxes for the walk; the real room's own loops (`real`); all 24 arrangements of four (`four`) as an exact check;
- why the chain must come back: it never stops and the boxes are finite, so it revisits a box; a box in the middle
  would then have two arrows in, so it can only be your own box (`return_answer`). His Lego bricks give the first half
  (no dead ends) but not why a chain cannot run into a loop from the side;
- the general length: he proves 1/100 and asserts the rest; `count_sixty` derives 1/60 and says where "above fifty"
  is used (a second loop of sixty would not fit, so nothing is counted twice);
- why the cases may be added: two loops longer than 50 cannot coexist (`sum`). He adds the 1/L without saying why;
  slip 2 shows what goes wrong below half (the sum passes 1);
- why each prisoner still has one half: derived from the video's own numbers, (1/L)(L/100) = 1/100 for each of the
  fifty lengths (`fair_answer`); he asserts it;
- the floor: he says the rectangles "approximate" the area; here the bars lie under the curve and the area from n to
  2n is always ln 2, so 1 - ln 2 is a true lower bound for every number of prisoners (`forever`);
- the friendly guard: he says "break it in half"; here a wrong swap (neighbours) is tried first, then the right one,
  and the rule for 100 (`final_answer`);
- optimality (Curtin and Warshauer, 2006), which he does not mention;
- predict cards, find the slip, a final task, as in the series.

**Not taken:** the street interviews and the grain-of-sand and millimetre-to-universe comparisons (his style, not
ours; the predict cards do the interviews' job). His fix for the malicious guard, "add five to every box number",
only works if the guard does not know the relabelling; the honest answer is a relabelling chosen at random in secret
before the game. The video only asks the question (Q4).

## The format

As the discrete videos (`discrete/videos/PLAN.md`, DECISIONS #42, #43): Armenian narration voiced by TTS (Gemini,
voice Sadaltager) only after a silent draft, predict cards as `<key>_ask` / `<key>_answer` beats with a 6 s thinking
ring between them and three options built from real mistakes, a "find the slip" beat, a takeaway card whose rows
appear as they are named, and one final task posed and solved at the end. This video has three predict cards
(`return`, `fair`, `final`); the opening has none, because the cold open gives the random-guess answer away on
purpose (owner, after version 2: the beginning must hook). The owner's
review rules for narrated videos apply (`animations/tools/non_essential/codex_video_brief.md`): a picture appears when
the voice names it (every step tied to an anchor phrase, passed to `until_phrase`), no beat opens on an empty screen,
no still picture held long, a failed try shown before the argument, emphasis by `Circumscribe`, `Indicate` or
`soft_wiggle`, the video works on its own, the simplest example that makes the point (2, then 8 boxes; 4 for the full
check).

**Colours.** House palette only. RED means wrong or failed, as in the discrete series.

- Box numbers (on the front of a box) INK; slip numbers (on the paper inside) INK on a BG slip with a MUTED border.
- The number a prisoner is looking for is ORANGE (the prisoner's token is an ORANGE disc with the number in BG).
  Found: the slip turns BLUE with a check. Not found: a RED cross on the token.
- Arrows from a box to the box its slip names: MUTED; the arrows a prisoner walks: ORANGE.
- Loops: a loop of at most half the boxes is BLUE, a longer one RED (it is the failing one), with RED crosses on its
  prisoners. The fifty bars 1/51 ... 1/100 are failure chances: RED.

**Spoken forms** (the narration has no Latin letters; the Armenian is written from the English below during the
build, through the `armenian-style-guide` skill): factorials «վաթսուն ֆակտորիալ»; C(100,60) «զուգորդություն
հարյուրից վաթսունական» (A88); ln 2 «երկուսի բնական լոգարիթմ»; 1/51 «մեկ բաժանած հիսունմեկի»; percentages in
words; no letter names at all (a loop's length is always a number in the voice; the general formula is only on
screen). Plural address, as in the series.

**Pacing estimate:** seconds of a beat = characters x 60 / 700 (ratio Armenian to English 1.0, measured for videos 4
and 5, finding F3 of `PLAN_4_5.md`).

## Goal and misconceptions

**After the video the student can:** state the loop strategy; explain why the chain from your own box must return to
your number; say why everyone wins exactly when no loop is longer than half; count the arrangements with a loop of a
given length above half (n!/L) and say why those cases can be added; show that the plan leaves each prisoner's own
chance at one half and only ties the chances together; and cut a long loop with one swap.

| # | misconception | where |
|---|---------------|-------|
| M1 | each prisoner has 1/2, so all together have (1/2)^100 whatever they do | beats `random`, `two` and `together` |
| M2 | following the slips you can end up circling among other boxes, or stuck at a dead end | card `return` |
| M3 | the plan makes each prisoner luckier (or: each prisoner's chance is the 31%) | card `fair` |
| M4 | adding 1/L over lengths works for any cut-off (e.g. 30 tries) | slip 2 (the sum is 1.19) |
| M5 | it does not matter which box you open first | slip 1 |
| M6 | with more prisoners the chance must go to zero | `forever` (the authors' own first guess) |
| M7 | a swap can only send one slip home, so it helps only when the longest loop is just one too long | card `final`, `final_answer` |

## Working title

"100 prisoners, 100 boxes, and a plan that saves them 31% of the time" (English working title; the Armenian title is
written in the build through the style guide).

## Layout

Frame 14.2 x 8, origin in the middle. The title stays at the top all video (Text 30, y 3.6).

- **ROOM**: 100 boxes in a 10 x 10 grid, cell 0.58, box 0.5 x 0.5, centre (-3.4, -0.3), so x -6.3 to -0.5 and y -3.2
  to 2.6; the number on each box in MathTex 18. An opened box pops out to scale 2.5 while its slip shows. The slips
  come from ARR100 = the first shuffle of `random.Random(509)` (also game 1 of the simulation): box 3 holds 1, box 27
  holds 59, box 58 holds 49, box 91 holds 35; prisoner 27's loop is 27 -> 59 -> 38 -> 57 -> 33 -> 97 (box 97 holds
  27), 6 boxes; the loops of ARR100 have 32, 30, 20, 6, 6, 3, 2 and 1 boxes.
- **Prisoner figure** (every token in the video): a head (circle, INK stroke, BG fill) on a rounded ORANGE body with
  the prisoner's number in BG on it, like a prison jumpsuit; height 0.26 in the block, 0.6 when a single prisoner
  walks, about 1.2 for token 1 in `fair_ask`. A check or cross appears on the body's right shoulder.
- **TOKENS**: the 100 prisoners as small figures in a 10 x 10 block, spacing 0.3, centre (3.6, -0.3) (x 2.1 to 5.1,
  y -1.8 to 1.2). In `hook` and `rules`; they fade at the first words of `random` (token 1 stays). The rules' lines
  of text in RP sit above the block, at y 2.5, 2.05 and 1.6.
- **ROW8**: eight boxes in a row, box 1.0 x 0.8, centres x = -5.25 + 1.5 (i - 1), y = 0.6; box number on the front
  (MathTex 32). An opened box shows its slip above it (0.7 x 0.45, centre y 1.55, MathTex 30). The slips are S8: box 1
  holds 5, box 2 holds 7, box 3 holds 8, box 4 holds 4, box 5 holds 3, box 6 holds 1, box 7 holds 2, box 8 holds 6.
  Its loops: 1 -> 5 -> 3 -> 8 -> 6 -> 1 (length 5), 2 -> 7 -> 2 (length 2), 4 -> 4 (length 1). Arrows: those going
  right (1 -> 5, 2 -> 7, 3 -> 8) curve above the row, those going left (5 -> 3, 6 -> 1, 7 -> 2, 8 -> 6) below it,
  4 -> 4 is a small hook under box 4; arcs dim while slips are open. In `return_ask` ROW8 is scaled to 0.7 and lifted
  (boxes at y 1.4) so the card and sketches fit below.
- **LOOPS8**: the same eight boxes, scaled to 0.75, arranged as loops: the 5-loop on a regular pentagon of radius 1.6
  round (-3.6, -0.5), box 1 on top, going clockwise in loop order (1, 5, 3, 8, 6); the 2-loop at (0.9, -0.5) and
  (2.5, -0.5); box 4 at (4.9, -0.5) with a small hook to itself. Loop arrows are curved, MUTED, stroke 3.
- **T8** (final task): eight boxes whose slips form one loop, 1 -> 5 -> 3 -> 8 -> 6 -> 2 -> 7 -> 4 -> 1 (box 1 holds
  5, box 5 holds 3, box 3 holds 8, box 8 holds 6, box 6 holds 2, box 2 holds 7, box 7 holds 4, box 4 holds 1), drawn
  on a ring of radius 2.0 round (-3.6, 0.3) in that order clockwise from the top, box 0.8 x 0.64. Only 4 of its 28
  possible swaps make every loop at most 4 (1-6, 2-5, 3-7, 4-8).
- **BOTTOM**: formulas and lines of text under ROW8, y from -1.0 to -3.3, full width.
- **RP**: the right panel when the left half holds a picture: x from 0.2 to 6.7 (centre 3.45), y from -2.9 to 2.9.
- A phrase in straight double quotes in the animation column is an anchor: the step waits for the voice to reach it.
  On-screen words are given in English in single quotes; the Armenian is written in the build.

## Beats

<!-- beats:prisoners -->
| key | narration (English, complete) | animation | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | One hundred prisoners, one hundred boxes, and each prisoner may open only half of them. If they just guess, the chance that all of them survive is smaller than one in a billion billion billion. Yet there is a plan that saves all of them almost one time in three. Stay to the end, and you will see the plan, why it works, and why its chance never falls below thirty percent, even with a million prisoners. | 1. From the first words ROOM drops in row by row (0.8 s) and TOKENS fill their block on the right in a quick wave (0.8 s); at "each prisoner may open only half of them" prisoner 1 walks to ROOM and a wave of 50 lids flips open and shut across the grid (1.2 s), with '50 / 100' in RP top (y 2.5).<br>2. At "If they just guess" 100 small coins (radius 0.07) spin over the token block and land heads or tails at random; at "smaller than one in a billion billion billion" `P<10^{-27}` (MathTex 48, RED) slams into RP with a shake, and the token block greys out.<br>3. At "Yet there is a plan" the 100 boxes fly out of the grid into the eight loops of ARR100 (32, 30, 20, 6, 6, 3, 2, 1 boxes; BLUE and ORANGE alternating, the small ones INK), their arrows drawing themselves round each ring (2 s); at "almost one time in three" `P<10^{-27}` turns into a large `31\%` (MathTex 80, BLUE) with a soft wiggle, and the token block lights up again.<br>4. At "Stay to the end" the loops and the `31\%` shrink into the left half; teaser lines slide in on the right one after another (Text 26, x 3.4): at "you will see the plan" 'the plan' with a small looping arrow (y 1.8); at "why it works" 'why it works' with a check (y 0.4); at "never falls below thirty percent" '> 30%' with a small 1/x curve (y -1.0); at "even with a million prisoners" '... even for 1 000 000' joins it and pulses.<br>5. At the end of the beat (last 0.8 s) the teaser lines fade and the boxes fly back from their loops into the grid. | (1/2)^100 < 10^-27; 31%; the loops of ARR100 |
| `rules` | Here are the exact rules. The prisoners are numbered from one to one hundred, and so are the boxes. In each box lies a slip with a number; each number is on exactly one slip, and the slips are shuffled at random. One by one, the prisoners enter; each may open fifty boxes and must close them again. If every prisoner finds their own number, all go free; if even one fails, nobody does. They may agree on a plan beforehand, but once the game starts they cannot talk or leave any signs. | 1. From the first words a heading 'the rules' (Text 28, RP, y 2.9); at "numbered from one to one hundred" tokens 1, 2, 3 and 100 grow to twice their size with readable numbers and shrink back; at "and so are the boxes" the numbers of ROOM's first row flash.<br>2. At "In each box lies a slip with a number" boxes 3, 27, 58 and 91 pop out (scale 2.5) and show their slips (1, 59, 49, 35); at "each number is on exactly one slip" RP line 1 (y 2.5): 'each number on exactly one slip' (Text 24); at "shuffled at random" the four slips swap places twice (0.8 s) and the boxes shrink back.<br>3. At "One by one, the prisoners enter" token 1 slides to the room's right edge (x -0.2); at "each may open fifty boxes" 50 boxes of ROOM (a random half, seed 509) light up with a MUTED fill (0.8 s); at "must close them again" the fill fades and RP line 2 (y 2.05): 'open 50, close them again'.<br>4. At "If every prisoner finds their own number" RP line 3 (y 1.6): 'all find theirs: all free' with a BLUE check; at "if even one fails" the line goes on '; one fails: nobody' with a RED cross.<br>5. At "They may agree on a plan beforehand" the tokens gather into a tight cluster (1 s); at "once the game starts" a MUTED vertical wall drops at x 0.8 between ROOM and the cluster, with 'no talking, no signs' under it (y -2.6). | 100 prisoners, 100 boxes, each number on one slip; 50 openings; all or nothing |
| `random` | Why is guessing so hopeless? A prisoner who opens fifty random boxes finds their number with probability one half. Guessing, the prisoners do not affect each other, so we multiply: one half to the hundredth power. That is zero point, then thirty zeros, and only then a seven. | 1. From the first words TOKENS fade except token 1, and the wall and the RP lines go; at "opens fifty random boxes" token 1 walks to ROOM and 50 random boxes flash open and shut in quick succession (1.2 s); at "with probability one half" RP top: `\tfrac12` beside token 1 (MathTex 40, y 2.2).<br>2. At "do not affect each other" four more tokens join it in a row, each flipping its own small coin at its own moment (1 s); at "so we multiply" a row of factors `\tfrac12\cdot\tfrac12\cdots\tfrac12` with a brace '100' appears under it; at "one half to the hundredth power" it collapses into `\left(\tfrac12\right)^{100}`.<br>3. At "zero point, then thirty zeros" `=0.\underbrace{00\ldots0}_{30}7888\ldots` (MathTex 36); the 30 zeros pulse; at "and only then a seven" the 7 gets an ORANGE Circumscribe. | (1/2)^100 = 7.9 x 10^-31 (30 zeros after the point, then 7888...) |
| `promise` | The plan we are about to build wins more than thirty percent of the time. Even Peter Bro Miltersen, one of the two computer scientists who posed this puzzle, did not see it until a colleague showed him. If you want to look for it yourself, pause the video now. | 1. At "The plan we are about to build" everything in RP fades; a large `31\%` (MathTex 72, BLUE) grows in the middle of RP with a soft wiggle; at "more than thirty percent" a small `>30\%` tag under it.<br>2. At "Even Peter Bro Miltersen" a name plate 'P. B. Miltersen' under it (Text 20, MUTED); at "who posed this puzzle" it becomes 'A. Gál, P. B. Miltersen, 2003: posed the puzzle'; at "until a colleague showed him" a second line 'the plan: found by a colleague'.<br>3. At "pause the video now" the pause sign of the predict cards pulses in the bottom right corner (no ring). | 31% |
| `two` | How can a plan help, if each prisoner still opens only half the boxes? Take two prisoners and two boxes; each may open one. At random: one half times one half, a quarter. Now a plan: each opens the box with their own number. If the slips lie in order, both win; if they are swapped, both lose. One half! Another plan: both open box one. Then only one of them can find their number: zero. In all three plans each prisoner alone has one half. What changes is whether they win together. | 1. ROOM is still there from the first words (RP has faded); at "only half the boxes" half of ROOM lights up MUTED once (0.8 s); then ROOM fades. At "Take two prisoners and two boxes" two boxes (1.4 x 1.1, at x -4.2 and -2.4, y 0.6) with numbers 1 and 2, and tokens 1 and 2 below them (y -1.2); at "each may open one" a '1 try each' tag.<br>2. At "At random" RP row 1: 'at random' and `\tfrac12\cdot\tfrac12=\tfrac14` (MathTex 34).<br>3. At "each opens the box with their own number" ORANGE arrows from token 1 to box 1 and from token 2 to box 2; at "If the slips lie in order" both boxes open showing slips 1, 2 (BLUE, checks on both tokens); at "if they are swapped" the slips swap places (0.8 s), turn RED, crosses on both tokens; at "One half!" RP row 2: 'each opens their own' and `\tfrac12`, BLUE.<br>4. At "both open box one" both arrows go to box 1; slip 1 in box 1: token 1 check, token 2 cross; slips swapped: token 2 check, token 1 cross; at "zero" RP row 3: 'both open box 1' and `0`, RED.<br>5. At "In all three plans each prisoner alone" a small tag `\tfrac12` appears beside each of the two tokens and stays; at "whether they win together" rows 1 to 3 get a column of results: 'apart', 'together', 'never together' (Text 22, MUTED), and row 2 gets a BLUE Circumscribe. | 1/4; 1/2; 0 |
| `strategy` | Here is the plan. Open the box with your own number. Read the slip inside, and open the box with that number. Keep going until you find your number or run out of tries. Let us watch it with eight prisoners and eight boxes, each opening four. Prisoner two opens box two and finds seven; box seven holds two: found on the second try. Prisoner three: box three, eight; box eight, six; box six, one; box one, five. Four boxes, and no three. It was in box five, one step too far. | 1. The two-box picture fades; from the first words ROOM returns (ARR100) with token 27 (ORANGE) at its right edge. At "Open the box with your own number" token 27 moves to box 27, which pops out; RP line 1 (Text 26, y 2.2): 'open the box with your number'.<br>2. At "Read the slip inside" slip 59 shows; at "open the box with that number" an ORANGE arrow from box 27 to box 59, box 27 shrinks back and box 59 pops out; RP line 2: 'then the box named by the slip'.<br>3. At "Keep going until" boxes 38, 57, 33 and 97 pop out one after another along ORANGE arrows (0.35 s each), and in box 97 slip 27 turns BLUE with a check and '6 of 50' beside the token; RP line 3: 'until you find it,'; at "run out of tries" the line ends with 'or the tries run out'.<br>4. At "eight prisoners and eight boxes" ROOM shrinks away and ROW8 appears box by box (1 s); the rule lines shrink into the bottom left corner; at "each opening four" a '4 tries' tag on the right (x 6.3, y 0.6).<br>5. At "Prisoner two opens box two" token 2 (ORANGE) appears under box 2 and box 2 opens: slip 7; at "box seven holds two" an ORANGE arrow 2 -> 7 above the row, box 7 opens: slip 2 turns BLUE, a check on the token; a counter under the token '2 of 4'. The boxes close.<br>6. At "Prisoner three" token 3 under box 3; at "box three, eight" box 3 opens (slip 8); at "box eight, six" ORANGE arrow 3 -> 8 above the row and box 8 opens (6); at "box six, one" arrow 8 -> 6 below the row, box 6 opens (1); at "box one, five" arrow 6 -> 1 below the row, box 1 opens (5); counter '4 of 4'.<br>7. At "Four boxes, and no three" a RED cross on token 3; at "It was in box five" a dashed ORANGE arrow 1 -> 5 above the row and box 5 opens in MUTED: slip 3, with a RED Circumscribe; 'one step too far' (Text 22) under it. | ARR100: prisoner 27 finds it on try 6; S8: prisoner 2 on try 2; prisoner 3 needs 5 tries |
| `return_ask` | Notice something. Prisoner three's chain was heading back to the number three. Is that luck? When you follow the slips from your own box, is the chain sure to come back to your number? It can end up circling among other boxes, it always comes back, or it can stop at a box that holds its own number. Pause the video and try. | 1. From the first words the counter, 'one step too far' and the rule lines fade; ROW8 with prisoner 3's arrows scales to 0.7 and rises (boxes at y 1.4, 1 s). At "heading back to the number three" the dashed arrow 1 -> 5 and slip 3 pulse; at "Is that luck?" a '?' plate beside token 3; at "is the chain sure to come back" the walked arrows 3 -> 8 -> 6 -> 1 light up in order (1 s) and the dashed 1 -> 5 flashes.<br>2. At "It can end up circling among other boxes" the compact predict card at (3.2, -1.6), natural size, with the question 'Following the slips from your own box:' and option a) 'it circles among other boxes'; in BOTTOM left (centre (-3.6, -1.2)) a MUTED sketch: a chain of four dots running into a loop of three dots (a lollipop); at "it always comes back" option b) 'it always comes back to your number'; at "it can stop at a box that holds its own number" option c) 'it stops at a box with its own number', and a second sketch under the first (centre (-3.6, -2.6)): a chain of three dots ending in a dot with a hook; at "Pause the video and try" the pause sign pulses.<br>3. After the clip: the ring, 6 s. | none new |
| `return_answer` | It always comes back. Draw an arrow from each box to the box named by its slip. Every box has exactly one arrow out, and exactly one arrow in, because each number is written on exactly one slip. Now follow the arrows from your own box. The chain never stops, and there are only so many boxes, so it must come to a box it has already visited. A box in the middle of the chain? No: that box would have two arrows in. Nor a box that holds its own number: its one arrow in comes from itself. Only your own box has no arrow into it yet, so the chain closes there. | 1. The right-answer mark on option b; the card and both sketches fade; ROW8 returns to scale 1 at y 0.6.<br>2. At "Draw an arrow from each box" the eight MUTED arrows of S8 are drawn one by one (1.6 s), right-going above the row, left-going below, 4 -> 4 a small hook under box 4.<br>3. At "exactly one arrow out" box 3 pulses with its outgoing arrow; at "exactly one arrow in" box 3's incoming arrow (from 5) pulses; at "each number is written on exactly one slip" the arcs dim, all slips flash open together (the numbers 1 to 8, each once) and close, and the arcs come back.<br>4. At "Now follow the arrows from your own box" token 3 under box 3 and the arrows 3 -> 8 -> 6 light up ORANGE; at "The chain never stops" 6 -> 1 -> 5 light up too; at "only so many boxes" the eight boxes pulse once from left to right; at "it must come to a box it has already visited" a short ORANGE stub out of box 5 with a '?' and faint candidate heads at boxes 8, 6 and 1.<br>5. At "A box in the middle of the chain?" each candidate head lands beside the arrow already entering that box; at "two arrows in" both arrows at each of these boxes thicken RED, then a RED cross on each; at "Nor a box that holds its own number" box 4's hook pulses ('its one arrow in: from itself', Text 20).<br>6. At "Only your own box has no arrow into it yet" a BLUE ring on box 3 and the arrow 5 -> 3 is drawn ORANGE; at "the chain closes there" ROW8 morphs into LOOPS8 (2 s; arrows follow). | S8 has loops of lengths 5, 2, 1 |
| `last_box` | The slip that sends you back carries your number: it always waits in the last box of your loop. You find it exactly when your loop has at most as many boxes as you have tries. | 1. At "The slip that sends you back carries your number" box 5's slip opens on the 5-loop: 3, ORANGE; at "the last box of your loop" an ORANGE dot runs round the 5-loop from box 3 (3, 8, 6, 1, 5) and stops on box 5, which pulses ('last').<br>2. At "at most as many boxes as you have tries" BOTTOM: 'found  <=>  loop length <= tries' (Text 26). | your number waits in the last box of your loop |
| `groups` | Here are all the loops of our eight boxes: one of length five, one of length two, one of length one. Prisoners two and seven are on the short loop: both win. Prisoner four finds the number at once. But the five prisoners on the long loop all fail. Everyone on a loop wins or loses together. So all prisoners win exactly when no loop is longer than half the boxes. | 1. BOTTOM clears. At "one of length five" the 5-loop's arrows turn RED and a tag `5` appears beside it; at "one of length two" the 2-loop BLUE with `2`; at "one of length one" box 4's hook BLUE with `1`.<br>2. At "Prisoners two and seven" tokens 2 and 7 appear under their boxes with BLUE checks; at "Prisoner four finds the number at once" token 4 with a check.<br>3. At "the five prisoners on the long loop" tokens 1, 5, 3, 8, 6 appear inside the pentagon, then RED crosses on all five, one after another (1 s).<br>4. At "wins or loses together" each loop gets a translucent hull in its colour (opacity 0.12).<br>5. At "no loop is longer than half" BOTTOM: 'everyone wins  <=>  every loop <= half' (Text 28), and on the 5-loop `5>4` in RED beside its tag. | loops 5, 2, 1; tries 4 |
| `real` | Back to the real room, with the slips we shuffled at the start. They form loops of thirty-two, thirty, twenty, six, six, three, two and one boxes. The longest has thirty-two boxes, not more than fifty: in this game, all one hundred prisoners would go free. | 1. LOOPS8, the tokens and BOTTOM fade; from the first words ROOM returns with ARR100.<br>2. At "They form loops" the 100 boxes fly into eight rings, one per loop (the 32, 30 and 20 rings across the top half, radii 1.6, 1.5 and 1.1; the five small ones in a row below), with MUTED arrows (2 s); at "thirty-two, thirty, twenty" tags `32`, `30`, `20` appear one by one; at "six, six, three, two and one" tags on the small rings.<br>3. At "The longest has thirty-two boxes" the 32-ring pulses and `32\le 50` appears beside it; at "all one hundred prisoners would go free" all rings turn BLUE and a BLUE check. | ARR100 loops: 32, 30, 20, 6, 6, 3, 2, 1 (sum 100) |
| `count_all` | How often is there a loop longer than fifty? Start with one loop through all one hundred boxes. Write it as a row: a box, then the box its slip names, and so on, until the last slip leads back to the first box. Any row of the hundred boxes gives such a loop. A row has one hundred choices for its first place, ninety-nine for the next, and so on: one hundred factorial rows. | 1. The rings fade, RP clears. At "one loop through all one hundred boxes" ROOM's 100 boxes fly into one ring (radius 2.2 round (-3.6, -0.3)) joined by MUTED arrows (1.5 s).<br>2. At "Write it as a row" RP top (y 2.4): `5\to99\to17\to42\to\cdots\to63` (MathTex 30) appears term by term while a marker walks the ring; at "until the last slip leads back to the first box" a curved return arrow from 63 back to 5 under the row.<br>3. At "Any row of the hundred boxes" a second row `1\to2\to3\to\cdots\to100` (y 1.6) with its own return arrow.<br>4. At "one hundred choices for its first place" slots under the rows (y 0.6): `100`; at "ninety-nine for the next" `\cdot99`; at "and so on" `\cdots1`; at "one hundred factorial rows" `=100!` in a frame. | 100! rows |
| `rotate` | But a loop has no first box: start it from its next box and you get another row of the same loop. Every loop is written one hundred times. So there are one hundred factorial over one hundred loops, out of one hundred factorial equally likely ways to place the slips: the chance is one over one hundred. | 1. At "a loop has no first box" a start marker on the ring steps one box clockwise; at "start it from its next box" the second row fades and in its place `99\to17\to42\to\cdots\to63\to5`; at "written one hundred times" a brace over the two rows of the same loop with 'x 100'.<br>2. At "one hundred factorial over one hundred loops" `\frac{100!}{100}` (MathTex 36, y -1.2); at "out of one hundred factorial equally likely ways" `P=\frac{100!/100}{100!}`; at "the chance is one over one hundred" `=\tfrac1{100}` in a frame. | 100!/100 loops of length 100; P = 1/100 |
| `count_sixty` | Now a loop of sixty. Choose its sixty boxes: combinations of one hundred taken sixty at a time. Make them a loop: sixty factorial over sixty ways, by the same rotation argument. Fill the other forty boxes: forty factorial ways. Multiply, and the factorials cancel: one hundred factorial over sixty. Nothing is counted twice, because a second loop of sixty would not fit. So the chance is one over sixty, and for any length above fifty it is one over that length. | 1. The rows and slots fade; the 1/100 frame moves to the top right corner and shrinks. At "Now a loop of sixty" ROOM returns on the left; at "Choose its sixty boxes" 60 boxes light up RED (1 s) and RP: `\binom{100}{60}` (MathTex 34, y 2.0); at "combinations of one hundred taken sixty at a time" the binomial pulses.<br>2. At "Make them a loop" the 60 lit boxes fly into a ring (radius 1.6 round (-4.2, 0.2)) with RED arrows; RP: `\cdot\frac{60!}{60}`; at "by the same rotation argument" the start marker steps once round the ring.<br>3. At "Fill the other forty boxes" the 40 others gather as a loose MUTED pile to the right of the ring (around (-1.4, -1.8)), not in a ring; RP: `\cdot\,40!`.<br>4. At "the factorials cancel" the product `\frac{100!}{60!\,40!}\cdot\frac{60!}{60}\cdot40!` with the 60! pair and the 40! pair struck through (1.2 s); at "one hundred factorial over sixty" `=\frac{100!}{60}`.<br>5. At "Nothing is counted twice" dots from the pile try to form a second ring of 60, only 40 are there, a RED cross; at "a second loop of sixty would not fit" `60+60>100` (MathTex 30).<br>6. At "the chance is one over sixty" `P=\tfrac1{60}` in a frame; at "for any length above fifty" `P(\text{loop of length }L)=\tfrac1L,\ L>50` (MathTex 32) replaces it. | C(100,60) (60!/60) 40! = 100!/60; P = 1/60; P = 1/L for L > 50 |
| `sum` | Two loops longer than fifty would need more than one hundred boxes, so these cases never happen together, and we may add them. The chance of failure is one over fifty-one, plus one over fifty-two, and so on up to one over one hundred: about sixty-nine percent. So the prisoners win with probability about thirty-one percent. That is better than the chance that just two prisoners succeed by guessing, one quarter. | 1. ROOM and the pile fade, RP clears except the 1/L frame (top right). At "Two loops longer than fifty" a strip of 100 cells (x -6.4 to 3.6, y 2.4, cell 0.1) and a RED bar of 51 cells fills it from the left; at "more than one hundred boxes" a second RED bar of 51 slides in and sticks out of the strip by 2 cells, `51+51>100`; at "never happen together" the second bar shakes, gets a RED cross and fades.<br>2. At "we may add them" axes on the left (x: loop length 50 to 100 over 6.4 units, y: 0 to 0.025 over 3 units, origin (-6.4, -2.6)) and above them `P(\text{fail})=` (y 1.4); at "one over fifty-one" the first bar (height 1/51, RED) and `\tfrac1{51}`; at "one over fifty-two" the second bar and `+\tfrac1{52}`; at "and so on up to one over one hundred" the other 48 bars grow (1 s) with a running total under the formula and `+\cdots+\tfrac1{100}`.<br>3. At "about sixty-nine percent" `\approx 0.688` (MathTex 40, RED).<br>4. At "win with probability" RP: `P(\text{win})=1-0.688\approx 0.312` (MathTex 44, BLUE) in a frame.<br>5. At "just two prisoners succeed by guessing" two small tokens beside the frame with `\tfrac12\cdot\tfrac12=0.25` and `0.312>0.25` (MathTex 30). | 51 + 51 > 100; 1/51 + ... + 1/100 = 0.688; P(win) = 0.312 > 1/4 |
| `four` | Let us check this formula on four prisoners, each opening two boxes. Here are all twenty-four arrangements, drawn as loops. In ten of them no loop is longer than two. The formula says one, minus one third, minus one quarter: five twelfths, which is ten out of twenty-four. | 1. The bars and the strip fade (the frame stays). At "four prisoners, each opening two" a tag '4 boxes, 2 tries each' (Text 24, top left).<br>2. At "all twenty-four arrangements" three blocks of small loop pictures (cell 0.95, 2 rows each, y 0.4 to 2.3) appear block by block (2 s): left 10 (5 x 2: one with no swap, six with one swap, three with two swaps), middle 8 (4 x 2: a loop of three), right 6 (3 x 2: a loop of four); four dots on a square with the permutation's arrows, a fixed point a lone dot with no arrow; labels under the blocks: 'no loop longer than 2', 'a loop of 3', 'a loop of 4'.<br>3. At "In ten of them" the left block's cells get BLUE frames one after another (1.2 s), the other two blocks RED frames; the tally `10/24` under the left block.<br>4. At "The formula says" BOTTOM (y -1.8): `1` (MathTex 40); at "minus one third" `-\tfrac13` and the middle block flashes with `8/24`; at "minus one quarter" `-\tfrac14` and the right block flashes with `6/24`; at "five twelfths" `=\tfrac5{12}`; at "ten out of twenty-four" `=\tfrac{10}{24}` with a BLUE check next to the tally. | 24 arrangements: 10 wins, 8 with a 3-loop, 6 with a 4-loop; 1 - 1/3 - 1/4 = 5/12 |
| `simulate` | And now the real game, played ten thousand times by a computer, with one hundred prisoners each time. The prisoners win three thousand one hundred and fifty times: thirty-one and a half percent, close to what we computed. | 1. The blocks fade. From the first words ROOM returns small (scale 0.4, centre (-5.3, 2.0)) and a 20 x 20 grid of small squares (0.16, centre (-3.0, -1.2)) starts filling one game at a time, BLUE for a win, RED for a loss (games 1 to 400, 6 s, speeding up), running at the same time as step 2.<br>2. At "played ten thousand times" RP: a log axis of games from 1 to 10 000 (x 0.6 to 6.4, y -2.4) and the share of wins on y from 0 to 0.6; the running share is drawn as the games go on and reaches 10 000 games when the voice reaches the count of wins, with a dashed BLUE line at 0.312; at "with one hundred prisoners each time" the small ROOM pulses and a tag '100 prisoners, 50 tries' appears under it.<br>3. At "three thousand one hundred and fifty" the counter stops at `3150/10\,000` (MathTex 36); at "thirty-one and a half percent" `=31.5\%`; at "close to what we computed" the dashed 0.312 line pulses and a small copy of the `sum` frame `P(\text{win})\approx0.312` appears beside it. | 10 000 games (seed 509): 3150 wins; after 100, 400, 1000 games: 26, 120, 300 |
| `forever` | What if there are a million prisoners? Even the two who posed the puzzle first assumed that the chance quickly goes to zero. Draw each term of our sum as a bar of width one: its area is the term. Each bar lies under the curve one over x, so together the fifty bars are smaller than the area under the curve from fifty to one hundred, the natural logarithm of two. | 1. The simulation fades. At "a million prisoners" a tag '1 000 000' on the top right; at "first assumed that the chance quickly goes to zero" a MUTED caption 'Gál, Miltersen: first guess, the chance goes to 0' (Text 20) with a small falling arrow.<br>2. At "Draw each term of our sum as a bar" the fifty RED bars of `sum` return on their axes (left half); at "its area is the term" one bar is highlighted with 'width 1, height 1/k' (Text 20).<br>3. At "Each bar lies under the curve one over x" the ORANGE curve 1/x from 50 to 100 is drawn over them; a magnified inset shows the top right corner of one bar touching the curve.<br>4. At "the area under the curve from fifty to one hundred" the area under the curve fills ORANGE at opacity 0.25; RP: `\tfrac1{51}+\cdots+\tfrac1{100}<\int_{50}^{100}\tfrac{dx}{x}` (MathTex 32); at "the natural logarithm of two" `=\ln 2\approx0.693` joins it with an ORANGE Circumscribe. | 1/51 + ... + 1/100 < ln 2 = 0.693 |
| `floor` | And from any number to its double, the area under this curve is the same logarithm of two. So for any number of prisoners they win with probability more than one minus the logarithm of two, about thirty point seven percent. In two thousand and six it was proved that no plan does better. | 1. At "from any number to its double" the axis labels change from 50..100 to n..2n and then to 500 000..1 000 000 while the shaded area stays, and `\int_n^{2n}\tfrac{dx}{x}=\ln 2n-\ln n=\ln 2` appears under the first formula.<br>2. At "for any number of prisoners" the '1 000 000' tag pulses; at "more than one minus the logarithm of two" `P(\text{win})>1-\ln 2` (MathTex 40, BLUE) in a frame; at "about thirty point seven percent" `\approx 0.307` joins it and under it a small table of 8, 100, 1 000 000 prisoners with 0.365, 0.312, 0.307.<br>3. At "In two thousand and six" a line under the frame 'best possible (Curtin, Warshauer, 2006)' (Text 22, MUTED); at "no plan does better" the frame pulses. | ln 2n - ln n = ln 2; 1 - ln 2 = 0.3069; P(win) for 8, 100, 10^6 prisoners: 0.3655, 0.3118, 0.3069 |
| `fair_ask` | One more question. With this plan, what is the chance that prisoner one, alone, finds their number? Thirty-one percent, one half, or more than one half? Pause the video and try. | 1. From the first words everything fades except the `P(\text{win})>1-\ln2` frame, which moves to the top right corner. At "what is the chance" the predict card in RP (centre (3.45, -0.4)): question 'Prisoner 1 alone, with the loops: the chance?'; at "prisoner one, alone" token 1 (ORANGE, large) on the left at (-3.6, 0.2); the options appear as read: a) '31%' at "Thirty-one percent", b) '1/2' at "one half, or more", c) 'more than 1/2' at "more than one half"; at "Pause the video and try" the pause sign pulses.<br>2. After the clip: the ring, 6 s. | none new |
| `fair_answer` | One half, as before. Prisoner one fails only when there is a long loop and they stand on it. A loop of sixty appears with probability one over sixty and holds sixty of the hundred prisoners: one over sixty times sixty over one hundred is one over one hundred. The same for every length from fifty-one to one hundred: fifty cases of one over one hundred each. So prisoner one fails with probability one half, and succeeds with one half. Thirty-one percent is the chance of all of them together. The plan makes nobody luckier. | 1. The right-answer mark on option b; the card fades.<br>2. At "they stand on it" a RED ring of 60 small boxes (radius 1.4 round (-3.6, 0.6)) forms with token 1 on it.<br>3. At "with probability one over sixty" RP: `\tfrac1{60}` (MathTex 40, y 1.6); at "holds sixty of the hundred prisoners" `\cdot\tfrac{60}{100}`; at "is one over one hundred" `=\tfrac1{100}`.<br>4. At "The same for every length" the ring fades; the fifty RED bars of `sum` return on the left and each shrinks by L/100 to the same height 1/100 (1.5 s), a dashed line at 1/100; at "fifty cases of one over one hundred each" `50\cdot\tfrac1{100}=\tfrac12` (MathTex 36).<br>5. At "fails with probability one half" the `\tfrac12` gets 'fails' (RED); at "succeeds with one half" a second `\tfrac12` with 'finds' (BLUE) beside token 1.<br>6. At "Thirty-one percent is the chance of all of them together" option a's text '31%' reappears small beside the 0.312 frame, crossed in RED; at "The plan makes nobody luckier" token 1 and its `\tfrac12` pulse. | (1/60)(60/100) = 1/100; 50 x 1/100 = 1/2 |
| `together` | What changes is how the wins fall together. In each of our ten thousand games, count the prisoners who found their number. Guessing at random, it is about fifty almost every time, and never all one hundred. With the loops, either all one hundred find it, thirty-one percent of the time, or fewer than fifty do. They win all together, or most of them lose together. | 1. At "how the wins fall together" a row of ten tokens in RP with `\tfrac12` tags; ORANGE threads link them in groups (as loops); then they fade with the bars.<br>2. At "In each of our ten thousand games" two histograms stacked on the left (x axis 0 to 100 prisoners over 6.4 units; y axis share of games): the top one titled 'guessing', the bottom one 'loops'; at "count the prisoners who found their number" both x axes get the label 'prisoners who found their number'.<br>3. At "Guessing at random" the top histogram grows (games added in 10 steps, 2 s): a narrow bump round 50 (the scene simulates guessing with its own generator, seed 510); at "never all one hundred" the bar at 100 is marked `0` in RED.<br>4. At "With the loops" the bottom histogram grows from the 10 000 games of `simulate`: a single tall bar at 100 and a low spread from 0 to 49; at "thirty-one percent of the time" the bar at 100 gets `31.5\%` (BLUE); at "fewer than fifty do" a brace over 0-49 with `68.5\%` (RED) and the empty band 50-99 marked 'never'.<br>5. At "They win all together" the bar at 100 pulses; at "most of them lose together" the 0-49 spread pulses. | loops: 100 winners in 3150 of 10 000 games, otherwise 100 - L winners (at most 49), never 50-99; guessing: 0 games with 100 |
| `mistakes` | Now find the slip. First: it does not matter which box I open first. What is forgotten? Only from your own box is the chain sure to reach your number; from another box you may walk a loop that does not contain it. Second: with thirty tries, the chance of failure is one over thirty-one, plus one over thirty-two, and so on up to one over one hundred. That sum is one point one nine, more than one! Below half, several long loops can exist at once, so we cannot simply add. | 1. Everything fades; the heading 'Find the slip' (Text 32, ORANGE) at the top left.<br>2. At "First" line 1 (Text 24): 'it does not matter which box I open first'; at "What is forgotten?" a '?' pulses beside it for 2 s; at "Only from your own box" a small 5-loop with the start box ringed BLUE; at "from another box" a second small picture: two loops, the start on the loop without the ORANGE number; the line turns RED, reason: 'start from your own box'.<br>3. At "Second" line 2 starts with a '30 tries' tag; at "one over thirty-one" it goes on 'P(fail) = 1/31'; at "up to one over one hundred" '+ ... + 1/100'; at "one point one nine" `=1.19>1` in RED beside it; at "several long loops can exist at once" two small loops of 40 dots side by side inside a '100' box; the line turns RED, reason: 'below half, the cases overlap'. | 1/31 + ... + 1/100 = 1.19; two loops of 40 fit into 100 |
| `takeaway` | Let us sum up. Slips make arrows, and from your own box you walk your own loop. Everyone wins exactly when no loop is longer than half. A loop longer than half appears with probability one over its length, so the plan wins about thirty-one percent, and never less than one minus the logarithm of two. Nobody gets luckier: each still has one half, but now they win together. | The takeaway card, centred at y -0.2; each row appears when it is named.<br>1. At "Slips make arrows" row 1: a small walked 3-loop and 'slips make arrows; from your own box you walk your own loop'.<br>2. At "Everyone wins exactly when" row 2: 'all win  <=>  no loop longer than half'.<br>3. At "appears with probability one over its length" row 3 opens with `P=\tfrac1L\ (L>50)`; at "the plan wins about thirty-one percent" `P(\text{win})\approx0.312`; at "never less than one minus the logarithm of two" `>1-\ln2`.<br>4. At "Nobody gets luckier" row 4: 'each prisoner: still 1/2'; at "now they win together" '; the plan makes them win together', and the card gets its frame. | 1/L; 0.312; 1 - ln 2; 1/2 |
| `final_ask` | And the final task. Here are eight boxes whose slips form one loop, and each prisoner may open four. A friendly guard sneaks in before the game, may look into all the boxes, swap the slips of two of them, and leave without a word. In the real game, with one hundred prisoners, can the guard always make them win? No, it stays at thirty-one percent; yes, always; or only if the longest loop has fifty-one boxes. Pause the video and try. | 1. From the first words the takeaway card fades and T8 appears: the eight boxes on their ring with MUTED arrows (1.2 s); at "each prisoner may open four" a '4 tries' tag and the arrows pulse RED once (one loop of 8).<br>2. At "A friendly guard sneaks in" a MUTED guard token beside the ring (x -0.6, y 2.2); at "look into all the boxes" all eight slips flash open and close; at "swap the slips of two of them" two blank slips in a tag beside the guard with a two-way arrow (no boxes chosen); at "leave without a word" the guard token fades out.<br>3. At "In the real game, with one hundred prisoners" a tag '100 prisoners, 50 tries' in RP top (y 2.6); at "can the guard always make them win" the predict card in RP (centre (3.45, -0.4)): question 'One swap, 100 prisoners: sure to win?'; the options as read: a) 'no, still 31%' at "No, it stays", b) 'yes, always' at "yes, always", c) 'only if the longest loop is 51' at "only if the longest loop"; at "Pause the video and try" the pause sign pulses.<br>4. After the clip: the ring, 6 s. | T8: one loop of 8, 4 tries |
| `final_answer` | Yes, always. Swapping two slips makes the two boxes exchange their arrows, and that cuts a loop in two. But where to cut? Swap the slips of boxes one and five, neighbours on our loop: box five now holds its own number, and a loop of seven is left. Still too long: a swap can do more than send one slip home. Undo it, and swap boxes one and six instead, four steps apart: the loop falls into four and four, and all eight prisoners win. | 1. The right-answer mark on option b; the card fades.<br>2. At "exchange their arrows" a small schematic in RP top: two arrows trading heads (1 s); at "cuts a loop in two" a small schematic loop splitting in two.<br>3. At "Swap the slips of boxes one and five" on T8 slips 5 (box 1) and 3 (box 5) lift, cross and drop into each other's box (1.2 s); at "box five now holds its own number" box 5's arrow becomes a hook (BLUE); at "a loop of seven is left" the other seven boxes re-form a ring with RED arrows and a tag `7`.<br>4. At "Still too long" `7>4` in RED beside the tag; at "send one slip home" box 5's hook pulses.<br>5. At "Undo it" the slips swap back and T8 is whole again; at "swap boxes one and six instead" slips 5 (box 1) and 2 (box 6) cross; at "four steps apart" a marker steps from box 1 along the ring through 5, 3, 8 to 6; at "the loop falls into four and four" the arrows re-route into the loops 1 -> 2 -> 7 -> 4 -> 1 and 5 -> 3 -> 8 -> 6 -> 5, both BLUE, tags `4` and `4`.<br>6. At "all eight prisoners win" tokens 1 to 8 appear beside their boxes with BLUE checks one after another (1.2 s). | T8: swap 1-5 leaves 7 + 1; swap 1-6 gives 4 + 4 |
| `final_rule` | In the real game at most one loop is longer than fifty. Take any of its boxes and the box fifty steps further along: after the swap one piece has exactly fifty boxes, and the other has the rest, at most fifty. | 1. At "In the real game" the eight boxes shrink into the left half and a schematic ring of 70 dots (radius 1.4 at (3.6, -0.6)) appears; at "Take any of its boxes" one dot is ringed; at "fifty steps further along" a marker runs 50 dots along the ring and rings that dot; at "one piece has exactly fifty boxes" a BLUE loop of 50 splits off; at "the other has the rest" a BLUE loop of 20, and 'at most 50 each'. | a 70-loop splits into 50 and 20 |
| `teaser` | And a question for the comments: what if the guard is not friendly, knows your plan, and puts all the slips into one loop of one hundred? | 1. From the first words the 70-dot schematic fades; at "a question for the comments" the eight boxes and tokens shrink further to the left; at "the guard is not friendly" a guard token with a RED outline on the right; at "one loop of one hundred" a ring of 100 small RED boxes beside it with a '?' plate and the line 'your answer in the comments' (Text 24); everything stays; wait 3 s (the closing frame). | none new |

## Predict cards

| card | where | question | options | right | why the others are wrong (said in the answer beat) |
|------|-------|----------|---------|-------|-----------------------------------------------------|
| `return` | BOTTOM, under the lifted ROW8 with prisoner 3's arrows | Following the slips from your own box: | a) it circles among other boxes; b) it always comes back to your number; c) it stops at a box with its own number | b | a) would need a box with two arrows in; c) a box holding its own number has its one arrow in from itself, so no chain can enter it |
| `fair` | RP, beside token 1 | Prisoner 1 alone, with the loops: the chance? | a) 31%; b) 1/2; c) more than 1/2 | b | a) is the chance of all of them together; c) the plan makes nobody luckier: (1/L)(L/100) = 1/100 for each of the fifty long lengths, 1/2 in all |
| `final` | RP, beside T8 | One swap, 100 prisoners: sure to win? | a) no, still 31%; b) yes, always; c) only if the longest loop is 51 | b | c) thinks a swap only sends one slip home (the swap of neighbours on T8); the right swap cuts anywhere; a) forgets the guard sees everything |

## The final task

**Statement (on screen and aloud):** a friendly guard may, before the game, look into all boxes and swap the slips of
two boxes, then may not communicate. With 100 prisoners, can the guard always make them win? T8 (one loop of 8, 4
tries) is on screen to try it on.

**Solution on screen** (beat `final_answer`): swapping the slips of two boxes exchanges their outgoing arrows, which
cuts a loop through both into two loops. On T8, swapping neighbours (boxes 1 and 5) only sends one slip home: loops of
7 and 1, still too long. Swapping boxes 1 and 6, four steps apart, gives 4 and 4: all win (only 4 of the 28 possible
swaps work: 1-6, 2-5, 3-7, 4-8). In the real game at most one loop is longer than 50; if it is a_0 -> a_1 -> ... ->
a_(L-1) -> a_0 with L > 50, swap the slips of a_0 and a_50: then a_1 -> ... -> a_50 -> a_1 has 50 boxes and a_0 ->
a_51 -> ... -> a_(L-1) -> a_0 has L - 50, at most 50. The check script runs the split for every L from 51 to 100.

**Teaser** (beat `teaser`, owner Q4): the malicious guard who knows the plan and builds one loop of 100. Not answered
in the video. The answer, for the pinned comment if wanted: the prisoners agree in secret on a random relabelling of
the boxes; the loops they follow are then those of a random arrangement again, and the chance is back to 31%.

## Find the slip

| line on screen | what it forgot |
|----------------|----------------|
| it does not matter which box I open first | only the chain from your own box is sure to reach your number |
| 30 tries: P(fail) = 1/31 + ... + 1/100 | that sum is 1.19 > 1: below half, several long loops can coexist, so the cases overlap and 1/L is no longer the probability of a separate case (it is the expected number of loops of length L) |

The slip "each has 1/2, so all have (1/2)^100" of version 1 is cut: `random_answer` and `together` already take it
apart.

## Takeaway card

1. Slips make arrows; from your own box you walk your own loop.
2. All win exactly when no loop is longer than half.
3. P(loop of length L) = 1/L for L > 50; P(win) = 0.312 > 1 - ln 2.
4. Each prisoner: still 1/2; the plan makes them win together.

## Length budget

<!-- budget:prisoners -->
| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 404 | 35 |
| `rules` | 484 | 41 |
| `random` | 275 | 24 |
| `promise` | 260 | 22 |
| `two` | 483 | 41 |
| `strategy` | 474 | 41 |
| `return_ask` | 324 | 28 |
| `return_answer` | 558 | 48 |
| `last_box` | 175 | 15 |
| `groups` | 363 | 31 |
| `real` | 256 | 22 |
| `count_all` | 374 | 32 |
| `rotate` | 302 | 26 |
| `count_sixty` | 462 | 40 |
| `sum` | 413 | 35 |
| `four` | 272 | 23 |
| `simulate` | 221 | 19 |
| `forever` | 363 | 31 |
| `floor` | 287 | 25 |
| `fair_ask` | 177 | 15 |
| `fair_answer` | 524 | 45 |
| `together` | 364 | 31 |
| `mistakes` | 472 | 40 |
| `takeaway` | 373 | 32 |
| `final_ask` | 435 | 37 |
| `final_answer` | 434 | 37 |
| `final_rule` | 209 | 18 |
| `teaser` | 137 | 12 |
| total | 9875 | 846 |

9903 English characters: 14.1 min of voice, about 14.8 min of video with the four rings, the pads after 29 beats
and the closing hold (version 1: 11.4 min; the review's additions cost about 3.4 min). No beat is longer than 558
characters: six beats over 600 were split in two at a sentence where their animation steps already divide (`rules`,
`promise`, `last_box`, `rotate`, `floor`, `final_rule`), because a cue's time is estimated from its place in the
text and the error grows with the length of the clip (review F4). The owner is fine with a long video (Q3).
**Cut order** if it has to be shorter after all: `simulate` (the n = 4
check already confirms the formula; `together` would then simulate its own games), `real`, the Miltersen sentence of
`random_answer`.

## Layout risks

- ROW8 is 11.5 units wide; right-going arcs above the row reach y about 2.9 under the title (3.6), left-going arcs
  below reach about -0.6; arcs dim while slips are open (slips sit at y 1.55, in the feet of the upper arcs).
- `return_ask`: the compact card at natural size at (3.2, -1.6) and two sketches at (-3.6, -1.2) and (-3.6, -2.6) fit
  only with ROW8 scaled to 0.7 and lifted; the rule lines, the counter and 'one step too far' must be gone first.
- `strategy` step 3: four pops of 0.35 s plus the check (about 1.9 s) between "Keep going until" and "run out of
  tries" (about 2.5 s of voice).
- `count_all`: the rows must be readable (MathTex 30, first four numbers, dots, the last) or the rotated row looks
  the same as the first; the anchors of steps 4 and 5 are close together, so each step is short (under 1 s).
- `simulate`: the grid fill (6 s) runs at the same time as the axis and the curve; the curve must reach 10 000 games
  by "three thousand one hundred and fifty" (about 10 s into the beat).
- `four`: 24 pictures of 4 dots in three blocks (cell 0.95; 12 columns and two gaps, 12.6 units wide); a 2-swap and a
  4-loop must stay readable (dots 0.06, arrows stroke 2, tip 0.08); a fixed point is a lone dot.
- `forever`: the bars run from 1/51 = 0.0196 to 1/100 = 0.01, so the y axis starts at 0; the gap between bar and curve
  is at most 0.0004, hence the magnified inset.
- `real`: 32 boxes on a ring of radius 1.6 is a circumference of 10 units, so boxes of 0.25 without numbers.
- Tokens in LOOPS8 sit outside the pentagon for the short loops and inside for the long one.

## New helpers

A new shared file `animations/scenes/_prisoners.py` (the predict card, ring, plates and checks come from
`_discrete.py`):

- `Box(number, w, h)`: a box with its number on the front, `open(slip)` / `close()` / `pop()` animations, a slip that
  can lift, move and drop (for the swaps).
- `BoxRow(perm, xs, y)` with `arrow(i)` (right-going above, left-going below, a hook for a fixed point),
  `loop_layout(perm, centres, radii)` and `morph_to_loops()`.
- `token(number, colour)`: a prisoner disc.
- `mini_perm(perm, size)`: 4 dots with the permutation's arrows, a fixed point as a lone dot (beat `four`).
- `fail_bars(axes)`: the fifty bars 1/51 ... 1/100, reused in `sum`, `forever` and `fair_answer`.
- Pure functions shared with the check script: `cycles(perm)`, `walk(perm, start, tries)`, `wins(perm, tries)`,
  `swap_slips(perm, a, b)`, `simulate(n, games, seed)`, `guessing(n, games, seed)`.

## Pipeline and checks

1. Owner's comments on this plan.
2. Narration `animations/narration/prisoners.hy.json` from the English beats, through the `armenian-style-guide`
   skill, lint 0 errors; title in Armenian.
3. Scene `animations/scenes/prisoners_narrated.py` (`PrisonersNarrated`, subclass of `NarratedScene`), anchors checked
   with `tools/non_essential/check_anchors.py`, a dry run (`manim --dry_run`) before any render.
4. Silent draft (`NARRATION_DRAFT=1`, 480p15), contact sheet, fixes; then the owner's review.
5. Voice only when the owner says so (about 30 TTS calls with retakes, about $0.15 at the ledger's rate), soften
   breaths, level, 720p review render, final 1080p (VM split render if wanted).

## Review log (Fable review of version 1, 2026-12-11)

Every finding was checked before it was applied (brute force where it was a number: S8's 5-loop wins with all 10
swaps; T8 wins with exactly 4 of 28; on 8 boxes P(a 2-loop exists) = 151/384, not 1/2; (1/L)(L/100) summed over
L = 51..100 is 1/2).

| item | decision |
|------|----------|
| F1 return argument has a gap | accepted: `return_answer` rewritten (revisit, no side entry, closes at your box), plus one sentence of mine that rules out option c of the new card (a box holding its own number) |
| F2 layout: cards in BOTTOM, TOKENS in RP, timing between cues | accepted: ROW8 lifted and scaled in `return_ask`, TOKENS fade in `random_ask`, hook lines above the block; timing risks listed under "Layout risks" |
| F3 card `return`: options a and c the same | accepted: new options (circling, always comes back, dead end) |
| F4 `count` compressed and one sentence wrong | accepted: split into `count_all` and `count_sixty`, readable rows, slots, the "counted twice" sentence |
| F5 final task: S8 cannot show the rule | accepted: T8, a friendly guard, option c 'longest loop is 51', the neighbour swap tried first; the question is asked about 100 prisoners, T8 is the warm-up |
| F6 `fair` asserts its claim | accepted: a fourth predict card `fair_ask` and the derivation in `fair_answer`; the histograms moved to their own beat `together`; the `random` card kept as well (owner: length is fine) |
| F7 `forever` misses "from n to 2n" | accepted: narration and the relabelled axis; the inset now says top right corner |
| F8 `hook` incomplete, ROOM too small | accepted: full statement; ROOM at cell 0.58, MathTex 18 |
| F9 `strategy` near-empty screen | accepted: the rule acted out on ROOM with prisoner 27 (6 boxes, found) |
| F10 takeaway misses the main point | accepted: rows merged, the "still 1/2" row added |
| F11 arrows tangle | accepted: right-going above, left-going below, arcs dim while slips are open |
| F12 small items | accepted: option b of `random` is now a real mistake ((1/2)^50); "by a huge margin"; "plus one over thirty-two"; "one of the two computer scientists" and Anna Gál in the caption, the colleague not named (not confirmed); "slip 2"; blank slips in `final_ask`; the long loop is RED, not ORANGE |
| S1 the promise first | accepted (`hook`, first sentence) |
| S2 the real room's loops | accepted: new beat `real` |
| S3 the bars in `sum` | accepted: the strip of 100 cells and the growing bars, reused later |
| S4 three blocks in `four` | accepted |
| S5 the authors' first guess | accepted (`forever`); the "third slip" from Veritasium's "shorter than 50" not taken (a slip about another video's wording) |
| owner, after version 2: "make sure the beginning is a hook" | cold open `hook` (stakes, the 10^-27 shock, the loops flying out of the grid with 31%, three promises); the exact rules in `rules`; the `random` card dropped (the hook gives its answer away on purpose), the multiplication kept as the beat `random`; `promise` ends with "pause the video now" (Veritasium does the same); this supersedes the `random` parts of F2 and F12 |

## Open questions

Asked in the session with the interview tool on 2026-12-11; the owner's answers:

- **Q1** Framing: prisoners or a gentler story? **Prisoners.**
- **Q2** Review of this plan: a Fable agent, Codex, or none? **A Fable agent** (done, see "Review log").
- **Q3** Length: about 11.5 minutes, or a cut? **"No worries if it gets long"**: no cut.
- **Q4** The malicious guard? **A teaser for the comments** (beat `teaser`).

## After the owner's review of draft 2 (2026-12-11; these override the beats above)

The owner's notes are stored verbatim with a checklist in `reviews/2026-12-11_owner_draft2_notes.md` (N1-N27, each
with what was done). From here on the source of the narration is `animations/narration/prisoners.hy.json` (Armenian),
not the English beats above, and the scene is `animations/scenes/prisoners_narrated.py`. The changes that alter the
plan's structure:

- `hook` states the whole problem (numbered prisoners, 100 boxes, 50 openings, own number, all or nothing) and says
  the probability as "zero point, then thirty zeros"; `rules` keeps only the details (boxes numbered too, each number on
  one slip, boxes closed again, a plan beforehand, no signs). The prisoners are numbered figures in a bigger block.
- `random` says 50/100 = 1/2 and ties back to the thirty zeros.
- `return_answer` lays prisoner 3's chain out on one line (3, 8, 6, 1, 5) with the other boxes aside and shows each case
  separately; the plan's version (all arcs over the row, crosses and a note) was overloaded.
- `four` builds one arrangement first (boxes, slips, arrows, dots) before the 24 pictures, and names blue and red.
- Wording: «Դադար տվեք և մտածեք», «ինֆորմատիկայի մասնագետ», «լոգարիթմ երկու», «գրեթե երբեք», «առաջին արկղի գաղափար
  չունի, դիրքը կարևոր չէ», «առանց ոչ մի բան ասելու», the closing «Մի հարց տանը մտածելու համար ...», the title
  «Հարյուր բանտարկյալների խնդիրը» (style guide A97-A104).
