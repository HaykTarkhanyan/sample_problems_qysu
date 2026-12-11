# Fable review of PLAN.md version 1 (2026-12-11)

Reviewer: a Fable agent (the owner's choice, Q2), read-only, given the plan, the check script, the Veritasium
reference, the series' format and the owner's rules, not Claude's opinion of the plan. F1-F3 and F10-F12 are kept as
returned; in F4-F9 the long proposed narrations and animation lists are shortened here (their wording, where
accepted, is in the plan). What was done with each item: the plan's section "Review log".

---

No number or stated fact in the plan is wrong. The problems are gaps in two arguments, two predict cards, the final
task's example, and layout that cannot be built as written.

What I checked:
- Ran `check_plan_numbers.py`: 66 checks, 0 failures, 1.8 s.
- Recomputed independently: 1/51 + ... + 1/100 = 0.68817, so P(win) = 0.31183; 1/31 + ... + 1/100 = 1.19239;
  (1/2)^100 = 7.8886e-31; 1 - ln 2 = 0.30685; C(100,60) x 59! x 40! x 60 = 100!.
- The history in the plan's F1 against Wikipedia's history section (read today).
- Card heights are estimates from line heights (about 0.014 units per point); I did not run manim.

## Findings

**F1. high. `return_answer`. The key proof has a gap.**
- Narration: "Every box has one arrow out, and also exactly one arrow in ... A chain that runs into a loop from outside would
  need a box with two arrows in. So the arrows split into closed loops".
- It never says why the chain must return to any box at all: it never stops, and there are finitely many boxes. The
  "so" jumps from "no side entry" to "loops".
- Veritasium says exactly the missing half (11:30: "there's no way that we can end up with a dead end ... every box
  contains a slip and that points at another box") and misses the side entry. So the plan's claim that his bricks do
  not say "why a dead end ... is impossible" is not accurate, and the plan's own version is not complete either.
- Change, narration (658 characters, +146): "It always comes back. Draw an arrow from each box to the box named by its
  slip. Every box has exactly one arrow out, and exactly one arrow in, because each number is written on exactly one
  slip. Now follow the arrows from your box. The chain never stops, and there are only eight boxes, so it must come
  to a box it has already visited. A box in the middle of the chain? No: that box would have two arrows in. Only your
  own box still has its arrow in free, so the chain closes there. The slip that sends you back carries your number:
  it always waits in the last box of your loop. You find it exactly when your loop has at most as many boxes as you
  have tries."
- Change, animation, on ROW8 with prisoner 3's arrows: at "it must come to a box it has already visited" a stub out
  of box 5 with a '?' and faint candidate heads at boxes 8, 6, 1; at "two arrows in" each candidate lands beside the
  arrow already entering that box, both thicken RED, then a cross (replaces the separate lollipop sketch); at "Only
  your own box" a BLUE ring on box 3's free side, and the arrow 5 -> 3 is drawn; at "the chain closes there" morph to
  LOOPS8.

**F2. high. `return_ask`, `final_ask`, `hook`, `random_ask`, `random_answer`. Three layout specs cannot be built as
written.**
- (a) The cards in BOTTOM do not fit. BOTTOM is 2.3 units high. `predict_card` stacks padding 0.5, the two-line header
  0.72, 0.35, the question 0.33, 0.35, and three rows with Text 28 letters (3 x 0.38 + 2 x 0.3 = 1.74): about 4.0
  units. To fit it shrinks to about 0.6, so "options in Text 22" render like Text 13. The ring needs room too. In
  `return_ask` the shrunken rule lines of `strategy` are still in the bottom left corner, where the sketch goes.
  Change: at the first words of both ask beats, fade the counter, 'one step too far' and the rule lines. Scale the box
  picture to 0.7 and lift it (boxes at y 1.4). That frees y 0.5 to -3.6: the compact card at natural size at
  (3.2, -1.6), the sketch at (-3.6, -1.6).
- (b) TOKENS sit inside RP. The block spans x 2.1 to 5.1, y -1.8 to 1.2. The card at (3.45, -0.2), the formulas of
  `random_answer` and the 72-point `31%` "in the middle of RP" land on the block. `two` says "ROOM and TOKENS are
  still there", so it was never removed. Change: TOKENS fade at the first words of `random_ask` (token 1 stays).
  Delete "and TOKENS" in `two`. In `hook` fix the RP lines at y 2.5, 2.05 and 1.6, above the block.
- (c) The check script measures gaps between anchors only, not whether the animations between two cues fit. Tight
  spots: `count` step 4 (the roll back, 5 turns and the second row in 4.9 s); `simulate` (the 6 s grid fill must run
  while the axis and curve are drawn, and the curve must reach 10 000 by 10.3 s).

**F3. medium. `return_ask` card. Options a and c are the same claim.** "It can get stuck in a loop without your
number" (for some arrangements) and "it depends on the arrangement" say the same thing. Change: a) 'it can end up
circling among other boxes', b) 'it always comes back to your number', c) 'it can stop at a box that holds its own
number' (a dead end; a second small sketch, a chain ending in a dot with a hook). The argument of F1 kills both wrong
options.

**F4. medium. `count`. Too compressed, and one sentence is wrong as worded.** "Start with a single loop ... Write its
boxes in a row, in loop order: one hundred factorial rows": one loop gives 100 rows; 100! counts all rows. Step 3
shows `100·99·98⋯1` with no words for it. The row of 100 boxes with hidden numbers makes the rotated row look
identical. Veritasium gives this count 6:00 to 8:40; the plan gives it 31.7 s, the sixty-loop 17.3 s. The binomial
is on screen but not spoken; "Everything cancels" gets 1.2 s. Nothing says where "above fifty" is used: on 8 boxes,
P(a loop of 2 exists) = 151/384, not 1/2. At 672 characters it is the longest clip in the series, and cue drift
grows with length. Change: split into `count_all` ("... Write it as a row: a box, then the box its slip names, and
so on, until the last slip leads back to the first box. Every row of the hundred boxes gives such a loop, and there
are one hundred factorial rows. But a loop has no first box: start it from its next box and you get another row of
the same loop. Every loop is written one hundred times. ...") and `count_sixty` ("... Choose its sixty boxes:
combinations of one hundred taken sixty at a time. ... Nothing is counted twice, because a second loop of sixty
would not fit. ..."); rows as readable text with a return arrow, slots `100·99·98⋯1`, three rotated rows with
'x 100', a start marker stepping round the ring, the 40 other boxes as a loose pile.

**F5. medium. `final_ask`, `final_answer`. The eight-box example cannot show the rule.** All 10 swaps of two slips
inside S8's 5-loop leave loops of at most 4. A viewer learns "swap any two", false for 100. The voice never says why a
swap cuts a loop. Option c (75) comes from no mistake. "The guard" of the teaser appears from nowhere. Change: T8, one
loop through all eight (1 -> 5 -> 3 -> 8 -> 6 -> 2 -> 7 -> 4 -> 1; only 4 of 28 swaps win: 1-6, 2-5, 3-7, 4-8), drawn
as a ring in `final_ask`; "a friendly guard" (Veritasium 12:15); option c) 'only if the longest loop has 51 boxes'
(a swap can only send one slip home); new `final_answer` (swap 1 and 5: a loop of seven is left; swap 1 and 6: four
and four; then the rule for 100); arrows trading heads; the teaser in its own beat.

**F6. medium. `fair`. The central claim is asserted, and it clashes with what the viewer just learned.** "The loop of
prisoner one is equally likely to have any length" is true but unproven, right after "a loop of length L has chance
1/L". The video's own numbers prove what is needed: (1/60)(60/100) = 1/100, and the sum over L = 51..100 of
(1/L)(L/100) = 1/2. Veritasium asks it aloud at 9:35. Change: a predict card `fair_ask` ("With this plan, what is the
chance that prisoner one, alone, finds their number? Thirty-one percent, one half, or more than one half?") and
`fair_answer` with the derivation; the fifty bars shrink by L/100 to the same height 1/100. If the series keeps three
cards, this one deserves the slot more than `random`.

**F7. medium. `forever`. The step that makes it "for any number" is missing.** Nothing says the area under 1/x from n
to 2n is ln 2 for every n, or that a bar of width one has area equal to its height; the million question is never
answered aloud; the inset's corner is wrong (the bar over [k-1, k] meets the curve at its top right corner). Change:
"... Draw each term of our sum as a bar of width one: its area is the term. ... And from any number to its double, the
area under this curve is the same logarithm of two. So for any number of prisoners ..."; the axis relabels 50..100 to
n..2n and 500 000..1 000 000 with the shaded area unchanged.

**F8. medium. `hook`. The puzzle is stated incompletely, and ROOM is too small to read.** The voice never says the
boxes are numbered, that each number is on exactly one slip, or that the boxes are closed again. MathTex 12 is about
10 px in the 720p render. Change: the full statement (551 characters); ROOM at cell 0.58, box 0.5, MathTex 18
(x -6.3 to -0.5, y -3.2 to 2.6); the four opened boxes pop out to scale 2.5.

**F9. medium. `strategy` step 1. The rule of the whole video is read over a near-empty screen** for 14.5 s. Change:
bring ROOM back and act the rule out with ARR100 (token 27 to box 27, slip 59, box 59, quick hops), the rule lines in
RP, then ROW8.

**F10. low. `takeaway`. The card leaves out the plan's own main point** (nobody gets luckier). Change: merge rows 1
and 2; add 'each prisoner: still 1/2; the plan makes them win together', spoken "Nobody gets luckier: each still has
one half, but now they win together."

**F11. low. `return_answer` step 2. The arrows over ROW8 will tangle** (2 -> 7 and 7 -> 2; 3 -> 8 and 6 -> 1 cross
1 -> 5; slips open in the feet of the arcs). Change: right-going arrows above the row, left-going below; dim the
arcs while slips are open.

**F12. low. Small items.**
- `random` card: option b is a guess with no calculation behind it. Change: b) 'about 1 in a million billion'
  ((1/2)^50 = 8.9e-16, the exponent taken from the boxes opened), c) 'less than 1 in a billion billion billion'.
- `random_answer`: "The third, and by far." is not a sentence: "The third, and by a huge margin."
- `mistakes`: "plus and so on up to" should be "plus one over thirty-two, and so on up to".
- `random_answer` leaves out the co-author Anna Gal; Wikipedia names the colleague, Sven Skyum. Change: "Even Peter Bro
  Miltersen, one of the two computer scientists who posed this puzzle, ..."; caption 'A. Gal, P. B. Miltersen, 2003'.
- The plan says "slip 3 shows what goes wrong below half", but there are two slips.
- `final_ask` step 1: two lifted slips read as two chosen boxes. Use two blank slips in a tag.
- ORANGE means both "the walk" and "a loop that is too long" (`groups`).

## Suggestions

- **S1.** Open with the promise, as Veritasium does: "Here is a puzzle whose answer sounds impossible even after you
  have seen the proof."
- **S2.** After `groups`, let the real ROOM (ARR100) fall into its loops: 32, 30, 20, 6, 6, 3, 2, 1, longest 32, so this
  game is won. It bridges 8 boxes to 100 before `count`.
- **S3.** In `sum`, grow the fifty bars 1/51 ... 1/100 with a running total (Veritasium's chart, f10), reused by
  `forever` and `fair`. Replace the overflowing rings with a strip of 100 cells in which a second bar of 51 does not
  fit.
- **S4.** In `four`, three labelled blocks, 10 | 8 | 6; a fixed point as a lone dot.
- **S5.** In `forever`, one sentence from Wikipedia's history: the authors "assumed that the winning probability
  quickly tends to zero". (A candidate third slip: Veritasium says "shorter than 50" where "at most 50" is right.)

## Cost

F1 and F4 to F8 as worded add about 1,170 characters (100 s) and one more ring: about 13.2 min instead of 11.4.
