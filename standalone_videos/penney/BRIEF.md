# Standalone video V20: Penney's game (planning brief for the script writer)

**Status:** 2026-12-12, written by Claude. The owner liked V1 (100 prisoners, `../prisoners_100/`) and picked Penney's
game as the next one, with this pipeline: Claude plans (this brief), a **Fable agent writes the script** (full
English narration with every animation planned, as `PLAN.md` next to this file), **Codex does a final review** of
that script, then Claude implements it (Armenian narration, scene, drafts, voice, render).

Every number below is checked in `check_plan_numbers.py` next to this file (run from the repo root: `python
standalone_videos/penney/check_plan_numbers.py`, 39 checks, 0 failures, about 1 s; `--facts` prints the full race
table and the first 20 simulated games). Exact values come from a small Markov chain in exact fractions, not from
simulation.

## 1. The idea

| | |
|---|---|
| idea | V20 of `standalone_videos/IDEAS.md` |
| game | Two players each pick a pattern of three coin flips (you first, out loud; then me, a different one). A fair coin is flipped until one of the two patterns shows up as three flips in a row; that player wins. |
| surprise | Every pattern shows up in a given three flips with chance 1/8, and HHT and THH even take the same 8 flips on average to appear, yet THH beats HHT 3 times out of 4. Whatever you pick, I (second) have a reply that wins at least 2/3 of the time. There is no best pattern: "beats" goes round in a circle. |
| the deeper idea | One picture explains every number in the video: a **fair casino** where a new gambler joins before every flip and bets on the pattern letter by letter. It gives the average waiting time of any pattern and the odds of any race (Conway's recipe) in one line of algebra. |
| scene key / class (proposed) | `penney` / `PenneyNarrated` |
| length | 7000-9500 characters of English narration (10-13.5 min of voice at 700 characters a minute). The owner is fine with long videos ("No worries if it gets long", V1 Q3) but not with padding: IDEAS.md warned that the trick's proof alone is short, which is why the waiting times and the casino are in. |

## 2. Facts and sources (history; say only what is here)

- **Walter Penney** posed the game in 1969: "Problem 95. Penney-Ante", *Journal of Recreational Mathematics* 2, p. 241.
  MathWorld and several papers cite it; Penney's note was about ten lines long (secondary sources; the original not read).
- **Martin Gardner** made it famous in his *Scientific American* column of October 1974 ("Mathematical Games: On the
  paradoxical situations that arise from nontransitive relations", vol. 231, pp. 120-125).
- **John Conway** gave an algorithm ("leading numbers") that computes the odds of any race from how the two patterns
  overlap. Gardner wrote of it: "I have no idea why it works. It just cranks out the answer as if by magic, like so
  many of Conway's other algorithms." (Gardner, *The Colossal Book of Mathematics*, 2001, p. 306, quoted in J. B.
  Miller, "Penney's Game Odds From No-Arbitrage", arXiv:1904.09888, 2019.) The year of the quote is not certain, so
  the video says "Gardner wrote", without a year.
- **Why it works:** the fair-gambler (martingale) argument is due to S.-Y. R. Li, "A martingale approach to the study
  of occurrence of sequence patterns in repeated experiments", *Annals of Probability* 8 (1980), 1171-1176. Guibas and
  Odlyzko, "String overlaps, pattern matching, and nontransitive games", *J. Combinatorial Theory A* 30 (1981),
  183-208, proved Conway's formula and that for every pattern of length 3 or more the second player has a reply that
  wins more than half the time.
- **Existing coverage:** Numberphile, "Penney's Game" (James Grime), which shows the trick and the reply rule. Not
  watched for this plan; ours goes further with the waiting times, a proof of 3/4, the cycle, and the casino.

## 3. The numbers (all checked)

**Waiting times** (average number of flips until the pattern first appears, alone):

| pattern | HH | HT, TH | TT | HHH, TTT | HTH, THT | HHT, HTT, THH, TTH |
|---|---|---|---|---|---|---|
| average wait | 6 | 4 | 6 | 14 | 10 | 8 |

- HT by hand: 2 flips on average to the first H, then the first T after it, 2 more: 4. Extra H's in between do not
  hurt: you are still "one H in".
- HH by two equations, states "start" and "one H in": E_start = 1 + E_start/2 + E_H/2, E_H = 1 + 0/2 + E_start/2
  (a T after an H throws you back to the start): E_start = 6, E_H = 4.
- Simulated (seed 509, 10 000 runs each): HH 6.043, HT 3.984.
- In 100 000 flips (seed 509) the windows of three show HHH 12 321 times, HHT 12 358, HTH 12 535 (each expected
  about 12 500): every pattern is equally frequent. HHH waits longest because it overlaps itself: its appearances
  come in clumps (HHHH holds two), so the clumps are rarer and farther apart.
- Rule: the average wait is the sum of 2^k over every k where the last k letters of the pattern equal its first k
  letters (HH: 2 + 4 = 6; HT: 4; HTH: 2 + 8 = 10; HHH: 2 + 4 + 8 = 14; HHT: 8). The casino explains why.

**The race HHT (you) vs THH (me):** THH wins with probability 3/4.
- Short proof: if the first two flips are HH (chance 1/4), H's keep coming until the first T, and that T completes
  HHT; THH would need a T before an HH, too late. Otherwise a T comes before the first HH, so the flip just before the
  first HH is a T: THH is complete at that moment, and HHT (an HH followed by a T) cannot be complete yet. Checked on
  all 4096 sequences of 12 flips: HHT wins exactly when the sequence starts HH.
- Both patterns wait 8 on average alone, so the waiting time does not decide a race.
- The average length of this game: 6.5 flips.
- Simulated (seed 509): the first 20 games, THH wins 16, HHT wins games 2, 5, 12 and 20; game 3 is TTTHTHTHH, game 12
  is HHHHHHHHHHHT (a long run of heads ends in HHT, as the proof says); after 10, 100, 1000, 10 000 games THH has won
  8, 73, 766, 7447.

**The reply rule:** against x1 x2 x3, pick (the opposite of x2), x1, x2. My pattern ends with your first two flips.
Found here by brute force over all 7 replies; the best reply is unique for each pattern.

| you pick | HHH | HHT | HTH | HTT | THH | THT | TTH | TTT |
|---|---|---|---|---|---|---|---|---|
| I reply | THH | THH | HHT | HHT | TTH | TTH | HTT | HTT |
| I win with | 7/8 | 3/4 | 2/3 | 2/3 | 2/3 | 2/3 | 3/4 | 7/8 |

- So the second player wins at least 2/3, at most 7/8. The first player's best picks are HTH, HTT, THH or THT, and
  they still lose 2 games in 3.
- Against HTH the "obvious" replies are no better than a coin: THT (every flip opposite) 1/2, HTT 1/2, THH 1/2; HHT
  gives 2/3 and TTH 5/8. The full table of all 56 races: `--facts`.
- HHH vs THH: HHH wins only if the first three flips are HHH (1/8); otherwise a T comes before the first HHH and THH
  completes first: 7/8 (checked on all 4096 sequences of 12).

**No best pattern (the cycle):** THH beats HHT (3/4), HHT beats HTT (2/3), HTT beats TTH (3/4), TTH beats THH (2/3).
"Beats" is not transitive, like rock, paper, scissors.

**The fair casino** (Li 1980; the heart of the second half):
- Before every flip a new gambler walks in with 1 dram and bets it on the first letter of the pattern. The bets are
  fair: a win doubles the money, a loss takes it all. A gambler who wins bets everything on the next letter, and so
  on. The game stops the moment the pattern appears.
- At that moment the casino has taken in 1 dram per flip, that is, the number of flips. It pays out what the gamblers
  still in the game hold, and that is always the same amount: the gambler who walked in k flips before the end is
  still in exactly when the last k flips are the first k letters of the pattern, and then holds 2^k. For HH: the one
  who came two flips ago holds 4, the one who came at the last flip holds 2 (his H came): 6 every time. For HT: only
  the one from two flips ago (4); the last one bet on H and saw T.
- Every bet is fair, so on average the casino neither wins nor loses: average number of flips = the payout = 6 for
  HH, 4 for HT, 10 for HTH, 14 for HHH. (That stopping does not spoil the fairness needs a word: the game ends
  quickly, with chance at least 1/8 in every block of three flips, so the usual theorem applies; Li 1980 is the
  reference. One sentence in the video, no more.)
- **Races:** two groups of gamblers, one betting on HHT, one on THH, one new gambler of each group per flip. Each group
  pays in the same amount (the number of flips), so on average both groups take out the same. If HHT ends the game:
  the HHT group holds 8, the THH group holds 2 (its last gambler saw his T). If THH ends: the HHT group holds 2 + 4 = 6
  (the last two flips HH and the last flip H are the start of HHT), the THH group holds 8. With p = P(HHT first):
  8p + 6(1 - p) = 2p + 8(1 - p), so p = 1/4. The same answer as the short proof, and this works for every race of any
  length (checked for all 3- and 4-flip races). It also gives the average game length: 8/4 + 6 x 3/4 = 6.5. Conway's
  recipe is exactly this equation (his leading numbers are these payouts divided by two).

**For slips, the final task and the teaser:**
- With three flips the pattern with the shorter wait never loses the race (checked), but with four it can: THTH
  (average wait 20) beats HTHH (average wait 18) with probability 9/14.
- Two-flip game: the second player wins 3/4 against HH (reply TH) and TT (reply HT), but nothing beats HT or TH: HT
  vs HH 1/2 (after the first H the next flip decides), HT vs TH 1/2 (the first flip decides), HT vs TT 3/4 for HT.
- Four-flip game: every pick loses to some reply; the first player's best picks are HTHH and THTT, which the best
  reply beats with 9/14.

## 4. Proposed story (the writer may merge, split or reorder beats, but keep every point)

A. **Cold open** (`hook`): the bet, stated completely, with the two patterns HHT and THH named; 20 simulated games
race by and end 16 : 4; "both have chance 1/8, both appear after 8 flips on average"; the promise: why, my recipe
that beats any pick, and one idea (a fair casino) that computes every such game. Then the exact rules (`rules`) with
a sliding window of three on a strip of flips.

B. **Equally often is not equally soon.** `windows`: 8 patterns, 1/8 each, the 100 000-flip counts. A predict card on
two-flip waiting times (HH vs HT alone; options from real mistakes, e.g. "both 4, each pair is 1/4"). Its answer:
HT by hand, HH by the two-state equations and a small state diagram, the simulated averages. Then the clumps
picture, and the three-flip waits 14 / 10 / 8.

C. **The race.** HHT vs THH: same wait 8, yet 3 : 1; the short proof, acted out on real games from the seed (game 12
and game 3).

D. **The trick.** A predict card: "you picked HTH; which pick beats it best?" built from real mistakes (every flip
opposite, THT; "HTH is symmetric, nothing beats it"; the right one HHT). The answer, then the recipe and the table of
eight replies, then the cycle of four and "no best pattern", with Penney 1969 and Gardner 1974.

E. **Why: the fair casino.** Conway's recipe and Gardner's "I have no idea why it works", as the setup. The casino for
HH and HT (the waits 6 and 4 come back, now explained), the general sum of powers of two, then the two groups for the
race: 8p + 6(1 - p) = 2p + 8(1 - p), p = 1/4.

F. **Close.** Find the slip (real mistakes, e.g. "each pattern is 1/8, so the race is fair"; "the shorter wait wins
the race": THH and HHT both wait 8, and with four flips THTH, waiting 20, beats HTHH, waiting 18, 9 times in 14), the
takeaway card, a final task posed and solved (my suggestion: the two-flip game, where the trick only works against HH
and TT; the writer may pick another), and a closing question for the comments (my suggestion: the four-flip game,
which first pick is best?).

Misconceptions to target (one beat or card each): M1 equal chance in a window means a fair race; M2 equal frequency
means equal waiting time; M3 the shorter wait wins the race; M4 the first player, who chooses freely, cannot be at a
disadvantage, or some pattern must be best; M5 the best reply is the opposite pattern.

## 5. Visual language (constraints; the writer designs the rest)

- House palette only: BG, INK, MUTED, BLUE, RED, ORANGE (`animations/AUTHORING.md`). **One colour means one thing for
  the whole video**, and RED means wrong or failed, as in the series.
- Coins: heads and tails as in `animations/scenes/coin_frequency.py` (a disc, heads ORANGE with «ղուշ», tails BLUE
  with «գիր»; owner's answer A36 of the style guide: heads = «ղուշ», tails = «գիր»). In patterns a coin is a small disc
  with one letter, Ղ for heads and Գ for tails. In the plan write H and T (the build swaps in the Armenian letters);
  the narration never says a Latin letter: it says "heads, heads, tails".
- Because ORANGE and BLUE are taken by heads and tails, the two players and "winner" need marks that do not clash
  (frames, name plates 'you' and 'me', positions left and right, a check in INK, ...). Decide this once in the plan's
  "Colours" section and keep it.
- Reusable pictures: the strip of flips with a sliding window of three; the two-state diagram for HH; the 20-game
  race board; the 8-reply table; the cycle of four as a ring of arrows; the gamblers as small figures above the
  strip, each with a stack of coins or a number (1, 2, 4, 8) that doubles or drops to 0.
- Frame 14.2 x 8, origin in the middle; title at the top all video (Text 30, y 3.6), as V1. Nothing smaller than
  Text 22 or MathTex 28.

## 6. The format and the owner's rules (read these files first)

- **The model to imitate:** `standalone_videos/prisoners_100/PLAN.md` (structure, level of detail in the animation
  column, the numbered steps tied to quoted anchor phrases, predict cards, find the slip, takeaway, final task,
  teaser, layout, layout risks, helpers, length budget). Write `PLAN.md` in the same format, with the table markers
  `<!-- beats:penney -->` and `<!-- budget:penney -->` so the check script can read it.
- **What the owner disliked in V1** (40 notes on two drafts): `standalone_videos/prisoners_100/reviews/` (the two
  `*_owner_*notes.md` files) and the lessons drawn from them in `animations/AUTHORING.md` (layout, gotchas) and the
  "Narration" section of `animations/README.md`. Read them; avoid repeating those mistakes in the plan.
- The owner's review rules for narrated videos: `animations/tools/non_essential/codex_video_brief.md` (written for
  the analysis course; rules 1, 7, 8, 10, 12 and the narration rules apply here; the epsilon/delta ones do not). In
  short: a picture appears when the voice names it (each step tied to an anchor phrase copied verbatim from the
  narration of its beat), no beat opens on an empty screen, no still picture held long (no stretch over 8 s without
  an anchored step), a failed try shown before the argument, emphasis by Circumscribe, Indicate or a soft wiggle, the
  video works on its own, the simplest example that makes the point, the takeaway card stays on the last frame.
- Predict cards as `<key>_ask` / `<key>_answer` beats with a 6 s thinking ring between them and three options built
  from real mistakes; "pause the video and think" at the end of each ask; a "find the slip" beat; a takeaway card
  whose rows appear as they are named; one final task posed and solved; a closing question.
- The beginning must hook (owner, V1): stakes, a shock, a promise, in the first 30 seconds.
- Narration in English in the plan (complete sentences, exactly what will be said); the Armenian is written from it
  later through the style guide. Plural address to the viewer. Numbers and fractions in words ("three quarters", "two
  thirds"); no Latin letters as names in the voice. Money in the casino: dram.
- Beats of at most about 560 characters (a cue's timing is estimated from its place in the clip, and the error grows
  with the length of the clip); split longer ones where the animation steps already divide.

## 7. What the writer delivers

1. `standalone_videos/penney/PLAN.md`, version 1, in the format of the V1 plan: status, the idea table, "Read first"
   (facts and anything you found while writing), the format, goal and misconceptions (table with where each is
   handled), working title, colours, layout (named regions with coordinates), the beats table (key, complete English
   narration, numbered animation steps with quoted anchor phrases, numbers shown), predict cards table, final task,
   find the slip, takeaway card, length budget table, layout risks, new helpers (a `_penney.py` helper file: coins,
   strip, window, race board, state diagram, gamblers, pure functions shared with the check script), pipeline, open
   questions for the owner (with IDs Q1, Q2, ...).
2. Run `python standalone_videos/penney/check_plan_numbers.py` until it reports 0 failures; it checks the budget
   table, every anchor phrase and the longest stretch between anchors once the beats table exists (`--lengths` prints
   the budget rows). Every new number you put in the plan gets a check in that script (keep its style: `check(name,
   got, want)`, exact fractions where possible, seed 509 for any randomness).
3. Only these two files may change. No render, no TTS or other paid call, no git, no other file.
