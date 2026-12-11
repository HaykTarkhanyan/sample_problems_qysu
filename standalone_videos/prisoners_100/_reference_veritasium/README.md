# Reference: Veritasium, "The Riddle That Seems Impossible Even If You Know The Answer"

- Source: https://www.youtube.com/watch?v=iSNsgj1OCLA (Veritasium, 2022-06-30, 17:45, about 19 M views on 2026-12-11)
- Topic: the 100 prisoners problem, the loop strategy, 31%, and the limit 1 - ln 2.
- Fetched 2026-12-11 for `../PLAN.md` (video V1); the owner likes this explanation. How the plan uses it: the
  section "Against Veritasium's video" in the plan.
- Re-fetch the video (gitignored, 70 MB):
  `bash ~/.claude/skills/youtube-reference/scripts/yt_fetch.sh "https://www.youtube.com/watch?v=iSNsgj1OCLA" "<this folder>"`

## Key beats (from `transcript.txt`)

| time | beat |
|------|------|
| 0:00 | hook: "counterintuitive even if you know the answer"; reactions |
| 0:40 | setup: 100 prisoners, slips in 100 boxes, 50 openings, leave the room as found, no communication |
| 1:15 | random: (1/2)^100, "thirty zeros and then an eight"; grain-of-sand comparison |
| 2:00 | with the right plan nearly 1 in 3; "30 orders of magnitude" |
| 2:30 | Miltersen did not think of the strategy until a colleague pointed it out; left it as an exercise |
| 3:00 | the rule: open your own box, follow the slips |
| 4:00 | every box is on a closed loop: loops of 1, 2, ..., up to 100 |
| 5:00 | loop length decides; you start "at the farthest point from your slip"; all 51 on a 51-loop fail |
| 6:00 | counting loops of length 100 on a whiteboard: 100! rows, each loop written 100 ways, 100!/100, chance 1/100 |
| 8:40 | "general result": 1/99, 1/98, ...; sum 1/51 + ... + 1/100 = 0.69, so 31% |
| 9:20 | better than two prisoners guessing; each prisoner still 1/2, but not independent |
| 10:00 | 1000 runs: histograms of how many prisoners find their number (guessing vs loops) |
| 10:45 | the doubt "I might be on the wrong loop"; slip and box as Lego bricks, no dead ends |
| 12:15 | friendly guard: swap two slips, break the long loop in half, success guaranteed |
| 12:55 | malicious guard: one long loop; prisoners renumber the boxes ("add five"), back to 31% |
| 13:35 | more prisoners: Matt Parker's joke; 1000 prisoners 30.74%, a million 30.685% |
| 14:30 | rectangles under 1/x, integral from n to 2n = ln 2, success 1 - ln 2 = 30.7% |
| 15:50 | "win together or fail hard"; sponsor from 16:30 (skip) |

## Frames (`frames/`)

| file | what it shows |
|------|---------------|
| f01 (0:50), f03 (3:15), f15 (13:20) | the 10 x 10 grid of boxes with a prisoner figure; f15 renumbered by +5 |
| f02 (1:40) | P(success) = (1/2)^100 = 0. ... |
| f04 (4:10) | a row of boxes 1-7 |
| f05 (4:40) | a loop of 100 small boxes |
| f06 (5:25) | prisoner 16 with box 16 holding slip 23 |
| f07-f09 (6:35-8:10) | the whiteboard count of loops of length 100 |
| f10 (9:10) | distribution of the longest loop, 51-100 highlighted |
| f11, f12 (10:15, 10:30) | histograms of prisoners who found their number: guessing (bump at 50) and loops (31% at 100, 69% below 50) |
| f13 (11:30) | slips and boxes as physical bricks |
| f14 (12:35) | the host in a prison suit (guard segment) |
| f16 (14:45) | 1 - (1/51 + ... + 1/100) |
| f17 (15:05) | the bars under 1/x from 50 to 100 with the integral |
| f18 (16:10) | a prisoner walking a loop of about 50 boxes |
