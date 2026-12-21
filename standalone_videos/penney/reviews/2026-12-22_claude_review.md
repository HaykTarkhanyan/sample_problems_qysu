# V20 Penney's game: critical review of silent draft 2

Claude (Opus 5.6), 2026-12-22. Read: the brief, script version 2, the Armenian narration, the Codex review, the
owner's notes on both 100 prisoners drafts. Watched: `PenneyNarrated_v2_captions.mp4` (17:32), one frame every 7 s
plus full-size frames of the crowded moments. Numbers were recomputed with a separate script (exact fractions, a
Markov chain that does not use the overlap formula).

Limits: the draft is silent, so pacing is judged from estimated clip lengths, and nobody has tried this on a student.

## Verdict

**Not ready for the voice.** The first 6:20 (bet, short proof, trick, circle) is strong and needs only small fixes.
The second half has a very good idea, the casino, but it ends on a number the viewer has known since 3:00, while the
thing the video promised (a reply that beats **any** pick) is never proven. The tools to prove it are already on screen.
Fixing that is one beat, and it turns the weakest part into the best one.

There are also two incorrect statements (R3, R4) and a closing question that the video itself answers (R1).

## Fix before the voice

### R1. The homework question is already answered in the video

17:14 asks for the average wait of H T H T. At 14:57 the voice says that T H T H waits twenty flips, and the table shows
16 + 4 = 20. H T H T is the same pattern with the words swapped, and the swap trick is taught at 4:26. The question
gives itself away.

**Fix:** goes away if the slip is replaced (R6). Otherwise ask something else, for example the wait for H H H H (30).

### R2. The promise "whatever you choose" is never proven

0:42 promises a reply to every pick. The video proves it for H H T and H T H. For the rest, 5:27 says "we computed every
other reply exactly", which is "trust us".

At 14:03 the "promised why" has a gap. It says: my lead is small, so I must win often. That follows only if the viewer's
lead is **not** small, and the video never says why it isn't. The heading on screen, «Ինչո՞ւ է կանոնը լավագույնը» ("why is
the rule the best"), promises even more, and nothing in the beat shows "best". Also, "your team still holds six" is
true for only four of the eight picks; for the other four it is four.

**Fix:** a real proof fits in the same beat:

- When I win: my pattern ends with your first two flips, so your team holds at least 4. Mine holds exactly 8. **I lead by
  at most 4.**
- When you win: your team holds at least 8. My first flip is the opposite of your second, so your last two flips can't
  be my beginning, and my team holds at most 2. **You lead by at least 6.**
- On average nobody leads, so the one with the smaller lead must win more often: me, against every pick.

Then the table from 5:27 comes back with its numbers explained:

| pick | HHH | HHT | HTH | HTT | THH | THT | TTH | TTT |
|---|---|---|---|---|---|---|---|---|
| your lead when you win | 14 | 6 | 8 | 8 | 8 | 8 | 6 | 14 |
| my lead when I win | 2 | 2 | 4 | 4 | 4 | 4 | 2 | 2 |
| my odds | 7:1 | 3:1 | 2:1 | 2:1 | 2:1 | 2:1 | 3:1 | 7:1 |

This also gives the real reason for the front flip, which the video postpones at 5:22 and then explains only halfway. A nice
extra: with the wrong front flip the race is exactly 1/2 in all six cases where it is a different pattern from yours.

### R3. "Looking only at where one's end is the other's beginning" is false

6:39 (`conway`) says «նայելով միայն, թե որտեղ է մեկի վերջը նաև մյուսի սկիզբը», and the takeaway (15:43) repeats the
idea. The odds also depend on how each pattern overlaps **itself**. H H H against T H H and H H T against H H H have the
same overlaps between the two patterns, but the second player wins 7/8 in one and 1/2 in the other. The English script said
"from the way they overlap", which was fine; the "only" came in with the Armenian.

**Fix:** drop «միայն» and mention both overlaps. Suggested wording, for the owner to confirm: «նայելով, թե որտեղ է մեկի վերջը
նաև մյուսի կամ հենց իր սկիզբը».

### R4. The reason given for stopping is not enough

11:12 says that stopping at a moment that depends on the flips is allowed "because long games are rare". Counterexample: bet
1 dram, double after every loss, stop at the first win. Long games are just as rare (2 flips on average) and every bet is
fair, yet you always finish 1 dram ahead. What saves our casino is a second fact: **only a few drams are ever at stake**, at
most 3 per flip for H H. Codex F1 asked for exactly this ("the total stake per flip is bounded ... at most 3 drams"); the
review log says "accepted", but only the "long games are rare" half went into the script.

**Fix:** "long games are rare, and at most three drams are at stake on any flip". Or use it as the slip (R6).

### R5. The first waiting time uses the reasoning the question is meant to break

7:10 asks whether equal frequency means equal wait. The answer then starts: "half of the flips are heads, so on average
that takes two flips". That is frequency turned into a wait, the exact inference the viewer is being taught to
distrust. The same logic gives 4 for H H (a quarter of the pairs), and the right answer is 6.

The valid argument is on screen in small grey type and never spoken: w = 1 + w/2.

**Fix:** say it: "one flip; half of the time we are done, half of the time we start again. So the wait is one plus half
of the wait: two." This is also your V1 note D7 (say the small step).

### R6. "Find the slip" can't be found

14:41 claims that the pattern with the shorter wait wins more often. In three-flip games this is **always true** (checked
on every pair), so everything the viewer has seen supports it. They get 3 seconds, and the refutation needs new four-flip
patterns and a table whose entries (16 + 4, 8 + 2, 16 + 2) appear without being derived. It is also only a claim: there is no argument with
a wrong step in it.

**Fix:** replace it with the doubling gambler from R4, about the same length:

> Every bet is fair. I bet one dram on heads; if I lose, I double, until I win. I always end one dram ahead. So a fair
> casino can be beaten. Where is the slip?

Answer by hand: with 1023 drams you can lose ten times in a row. That happens once in 1024 games and costs 1023; the
other 1023 games win 1 each. Average: zero. It is a famous myth, it has a real wrong step, it explains R4, and it removes
the spoiler in R1.

## Teaching

| ID | where | problem | fix |
|---|---|---|---|
| R7 | 8:59 | The waits 14, 10 and 8 are announced before the casino derives them, so at 11:58 it predicts nothing new | Move the three-flip chart from `clumps` to the end of `casino_rule` |
| R8 | 7:44 to 11:58 | "6 against 4" is explained three times: states, clumps, casino. Your V1 note D5: don't explain the same thing twice | Keep the states and the casino; cut `clumps` to one picture |
| R9 | 4:49 to 5:27 | The viewer never uses the recipe; the table gives all eight answers at once | Before the table: "You pick T T T. What do I answer?", 4 s ring |
| R10 | 10:45 to 11:33 | `casino_fair` is the key step and the most overloaded beat: fair bet, sum, balance, result, ledger, caution, bound, reference in 48 s | End the beat on "average number of flips = 6"; move the caution to the slip; Li's paper on screen only |
| R11 | 10:08 | "Took in three, pays six": a viewer will ask where the extra three came from | One sentence: winnings stay on the table and are paid when the game ends; some games lose money for the casino, long ones earn it |
| R12 | 4:19, 13:53, 15:24 | p means my chance, then yours, then T H T H's | Keep p = your chance everywhere |
| R13 | 14:41 to 17:32 | After the climax come four endings in a row (slip, summary, task, homework), and none tells the viewer to go and play | Add one line to the summary: the recipe in one sentence, "try it on a friend" |

## Hook

| ID | where | problem | fix |
|---|---|---|---|
| R14 | 0:07 to 0:14 | Both games shown slowly last exactly three flips, which plants the wrong idea ("flips are cut into threes") that 1:03 then has to correct | Show one longer game slowly, with the window sliding |
| R15 | 0:14 | "Let us play for money", then the notes vanish and are never counted | Keep a running total: after twenty games you are down 1200 drams. Stronger than 4:16 |
| R16 | 1:26 to 1:49 | 23 s and 100 000 flips to show that eight patterns are equally likely, which the hook already said and nobody doubts | Cut to one sentence and the eight 1/8 labels, about 10 s |

## Screen

| ID | where | problem |
|---|---|---|
| R17 | 5:27 to 6:23 | The cards at the top still show H T H against H H T while the table and the circle are about other patterns |
| R18 | 5:43 | The other six replies are lines inside the bars and read like stacked bars. Dots beside each bar would be clearer |
| R19 | 1:03, 6:18, 13:11, 13:53, 14:07, 15:45 | «ձեր», «ձերը», «ձեզնից» in lower case inside labels; your rule A103 says «Ձեր» on screen |
| R20 | 1:45 | The counts on the bars are grey on grey, nearly unreadable |
| R21 | 11:26 | The exponent m touches the ledger, and «նետումների քանակը» runs into the stand of the balance |
| R22 | 2:20 | The dashed frame cuts through the flip numbers 8 and 9 |
| R23 | 11:33 to 11:54, 12:22, 15:31 to 15:52 | Half of the frame or more is empty while small objects sit at the top; they could be much larger |

## Keep as it is

- The short proof (1:50 to 3:08): flip 7 turned face down, "not heads, or it would have come earlier". The best
  minute of the video.
- The tree for H T H (3:42 to 4:26) and the swap argument for the opposite pattern.
- The ledger of three games: in 3, 2, 10 and out 6, 6, 6.
- "You lead by six when you win, I lead by two when I win, so I must win three times as often" (13:43). The core
  insight; R2 only extends it to every pick.
- Every number I recomputed matches: all eight replies, the waits I checked (18 and 20), 9/14.

## Suggested order of work

1. New `teams_why` with the general proof and the table (R2).
2. New slip with the doubling gambler; shorten `casino_fair` (R4, R6, R10; also solves R1).
3. Small narration fixes: R3, R5, R9, R11, R13.
4. Cuts and moves: R7, R8, R16.
5. Hook (R14, R15), then the screen fixes (R12, R17 to R23).

Rough guess at the new length: 16:30 to 17:15 against 17:32 now, with the general proof added.
