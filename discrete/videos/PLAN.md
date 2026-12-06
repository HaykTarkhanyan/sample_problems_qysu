# Discrete math: three narrated counting videos (plan)

**Status:** draft for the owner's comments, 2026-12-06. Every number below is checked by brute force in
`discrete/videos/check_plan_numbers.py` (run it from the repo root; 0 failures required).

**The ask (owner, 2026-12-06):** shortlist the discrete problems that gain most from an animated walkthrough, then
"Videos can be longer as well, and more explantory as well and also include call to action as a follow up for a
student. I like your choices lets just narrow down to 3 and u start work on them afterwards".

**The three:** the top three of the shortlist, which also form one short series in course order. Each video leans on
the one before it, but each restates what it needs, so it also works on its own.

| # | problem | answer | scene key / class | target length |
|---|---------|--------|-------------------|---------------|
| 1 | Practice 6, #8: lattice paths from O(0,0) to A(7,8) through (3,4) | 35 · 70 = 2450 | `lattice_paths` / `LatticePathsNarrated` | 9-10 min |
| 2 | Practice 6, #9: 6 as a sum of three summands (ordered, zeros allowed) | C(8,2) = 28 | `stars_bars` / `StarsBarsNarrated` | 9-10 min |
| 3 | Practice 7, #12: x1+x2+x3 = 40 with 4 ≤ x1 ≤ 15, 9 ≤ x2 ≤ 18, 5 ≤ x3 ≤ 16 | 55 | `bounded_solutions` / `BoundedSolutionsNarrated` | 10-11 min |

Working titles (Armenian, linted): «Ցանցային ճանապարհներ՝ բառեր և ստուգակետ», «Աստղեր և ձողիկներ՝ գումարելիների
հաշվումը», «Եզրերով լուծումներ՝ աստղեր, ձողիկներ և կցման-արտաքսման սկզբունք». The notation follows the site pages
(`site/discrete/p6-combinations.html` #p8, #p9; `p7-partitions.html` #p12): R and U for the steps, ⋆ and | for stars
and bars, «եզր» for a bound, the shift y_i = x_i - (lower bound).

## The format all three share

Longer and more explanatory than the analysis intros, with the student doing something along the way.

1. **Hook:** the real problem on screen in the first seconds, and why counting it by hand is hopeless.
2. **A small case by hand** that the viewer can do in their head.
3. **The idea as a picture** (a path is a word; boxes become bars; solutions are dots in a triangle).
4. **Why it always works:** the matching in both directions, not only "it gives the right number".
5. **The count and the general formula**, checked on the small case.
6. **The actual problem, step by step**, every number written on screen as it is said.
7. **A check by a second road** (the site's checks, plus one new one in video 3).
8. **Common mistakes:** each wrong line appears, turns red, and the voice says what it forgot.
9. **Takeaway card** in the plot's colours (stays a few seconds).
10. **«Ձեր հերթն է» card (call to action):** 3-4 tasks, easiest first, the last one a challenge; the voice reads
    each one; where the answers are (Q3); one line on the next video. The card stays on the last frame.

**Pause prompts:** 2-3 per video. A card «Կանգնեցրեք տեսանյութը և փորձեք» with the question, the voice asks it,
a 3-second ring fills, then the answer comes. They are the only places the video waits on purpose.

The owner's review rules for narrated videos apply in full (`animations/tools/non_essential/codex_video_brief.md`,
rules 1-13 where they are not analysis-specific): every picture appears when the voice names it (`until_phrase`),
emphasis with Circumscribe / Indicate / `soft_wiggle`, no beat opens on an empty screen, the closing card stays on
the last frame, every number computed in the scene. Narration rules from the same brief: plural address, symbols
spoken in words, no Latin letters in the narration text, no asides between two commas, lint 0 errors.

**Colours (house palette only):** the path / good objects BLUE, the second piece / emphasis ORANGE, the checkpoint
and anything bad RED, counted-twice dots ORANGE with a glow, grid and labels MUTED. One colour keeps one meaning
inside a video.

**Length budget:** the Armenian voice speaks about 700 characters a minute (measured on three manifests:
sequence_limit 732, function_limit 706, monotone_e 690), so 9-10 min is about 6300-7000 characters of narration,
plus the pause rings and holds.

## Video 1: «Ցանցային ճանապարհներ՝ բառեր և ստուգակետ» (Practice 6, #8)

**Goal:** the student sees why a path is a word and a word is a choice of positions (the idea behind every C(n,k)
in the course), can count paths to any point two ways, and knows to cut at a checkpoint and multiply.

| beat | voice (gist) | screen |
|------|--------------|--------|
| `hook` | Streets of a city; walk from corner O to corner A, each block to the right or up. How many routes pass through the point (3,4)? | 7×8 grid, O and A; three monotone paths drawn one after another; (3,4) glows red; the problem as a formula row |
| `too_many` | Drawing them all is hopeless: there are thousands. We need to count without drawing. | 20 paths flicker fast, a counter runs, a question mark |
| `small` | Start small: from (0,0) to (2,2). **Pause prompt:** how many paths? | zoomed 2×2 grid; pause card |
| `small_all` | All six, one by one. | 6 mini grids in two rows |
| `word` | Walk one path and write each step: R for right, U for up. Every path to (2,2) is a word with two R and two U. | the path drawn step by step, letters appear under it in sync; each mini grid gets its word |
| `both_ways` | And back: any such word draws exactly one path. Paths and words match one to one («փոխմիարժեք համապատասխանություն»), so counting words counts paths. | a typed word (UURR) draws its path; a double arrow ճանապարհ ⟷ բառ |
| `positions` | A word is fixed once we choose where the R's go: 4 places, choose 2. C(4,2) = 6. | 4 empty slots, two fill with R, the rest U; C(4,2) = 4·3/2 = 6 |
| `general` | To reach (a,b): a right and b up steps, a+b in all, choose the a places of R: C(a+b, a). From O to A: 15 steps, C(15,7) = 6435. | the formula with a, b coloured; back on the big grid, 6435 |
| `pascal_rule` | A second way to see the same numbers: how many paths reach each point? The last step came from the left or from below, so the count is left + below; the edges are all 1. | zoomed region 0..3 × 0..4 (spacing ~0.9 units so the numbers stay readable); arrows from the left and from below into one node |
| `pascal_fill` | Fill it in. **Pause prompt:** what number stands at (2,3)? It is 10. At (3,4) we get 35. | numbers fill in diagonal waves; pause card at (2,3); 35 glows |
| `pascal_check` | 35 = C(7,3): the two ways agree. Turned on its corner, these numbers are Pascal's triangle. | 35 = C(7,3); the grid rotates 45° so the rows 1 / 1 1 / 1 2 1 / 1 3 3 1 show |
| `split` | Now the checkpoint. Every path through (3,4) falls into two pieces: from O to (3,4), then from (3,4) to A. | a path through (3,4): first piece BLUE, second ORANGE, the point RED |
| `leg1` | The first piece: 3 right and 4 up, C(7,3) = 35, the number we just found. | the lower-left sub-grid lit; 35 |
| `leg2` | The second piece is a path on its own grid starting at (3,4): 7-3 = 4 right, 8-4 = 4 up. C(8,4) = 70. | the upper-right sub-grid lit, its own little axes; 70 |
| `multiply` | **Pause prompt:** add or multiply? Any first piece goes with any second piece, and the choice of one does not limit the other: product rule, 35 · 70 = 2450. | pause card «Գումարե՞լ, թե՞ բազմապատկել»; first piece fixed while the second cycles, then the first changes; a 35 × 70 rectangle; 2450 boxed |
| `check` | Is it plausible? Of all 6435 paths, 2450 pass through (3,4), about 38 %: the point sits near the middle, where many paths go. Enumerating all 6435 by computer also gives 2450. | a bar 2450 of 6435 |
| `mistakes` | Three slips: adding, 35 + 70 = 105; ignoring the point, C(15,7) = 6435; counting the second piece from O, with 7 and 8 steps instead of 4 and 4. | each wrong line appears, turns red, gets crossed out |
| `takeaway` | A path is a word; a word is a choice of places, C(a+b, a); through a point: cut it there and multiply. | takeaway card |
| `your_turn` | Your turn (below). Next video: stars and bars, the same "choose the places" idea for sums. | «Ձեր հերթն է» card |

**«Ձեր հերթն է» tasks** (answers checked):

1. Practice 6, #1: bit strings of length 9 with 5 zeros and 4 ones. Hint: a path in disguise. Answer C(9,4) = 126.
2. Paths from O to A that **avoid** (3,4). Answer 6435 - 2450 = 3985 (not given in the takeaway on purpose).
3. Paths through both (2,2) and (5,5). Answer 6 · 20 · 10 = 1200.
4. Challenge: paths through (3,4) **or** (5,2). Answer 2450 + 588 = 3038, because no monotone path visits both
   (from (5,2) to (3,4) needs a step to the left). Through (5,2) alone: 21 · 28 = 588.

## Video 2: «Աստղեր և ձողիկներ՝ գումարելիների հաշվումը» (Practice 6, #9)

**Goal:** the student sees why a row of stars and bars matches a solution one to one (the step nobody gets from the
text), derives C(n+k-1, k-1), handles positive summands by a shift (needed in video 3), and knows when stars and bars
does not apply (distinct objects, unordered sums).

| beat | voice (gist) | screen |
|------|--------------|--------|
| `hook` | Six identical candies, three children, some may get none: in how many ways? Same as writing 6 as x1 + x2 + x3. | 6 stars drop into three boxes x1, x2, x3 -> (2,1,3); the equation |
| `convention` | What counts as different: order matters (the children differ, so 1+2+3 is not 3+2+1) and zero is allowed, as in the lecture's 4 = x1 + x2, which has 5 solutions. | the five solutions 4+0 ... 0+4 |
| `list` | By hand first, sorted by x1: x1 = 0 leaves x2 + x3 = 6, 7 solutions; x1 = 1, 6; ... x1 = 6, 1. Total 7+6+5+4+3+2+1 = 28. | each solution a dot, rows of 7, 6, ..., 1 build a **triangle** (the picture video 3 needs) |
| `doesnt_scale` | Fine for 6, but 20 split into 5 summands has 10626 solutions. We need a trick. | the number 10626 |
| `boxes_to_bars` | Put the boxes side by side: only the walls between them matter, two walls. Drop the outer walls and a row of 6 stars and 2 bars is left. ⋆⋆|⋆|⋆⋆⋆ is (2,1,3). | the outer walls fade, the inner walls become bars; braces with counts under the groups |
| `read_row` | How to read a row: stars before the first bar are x1, between the bars x2, after the second bar x3. | a highlight walks along the row |
| `zeros` | Zeros are two bars side by side, or a bar at an end. **Pause prompt:** which row is (0,6,0)? It is |⋆⋆⋆⋆⋆⋆|. And (6,0,0) is ⋆⋆⋆⋆⋆⋆||. | pause card; the rows |
| `both_ways` | Every row gives exactly one solution, and every solution gives exactly one row: write x1 stars, a bar, x2 stars, a bar, x3 stars. One to one. | **the key shot:** the bars slide along the row, the readout (x1, x2, x3) updates, and the matching dot of the triangle lights up |
| `count_rows` | So count rows: 8 places, choose 2 for the bars, C(8,2) = 28, as the list said. | 8 slots, 2 chosen; 28 = 28 ✓ next to the triangle |
| `general` | n stars, k summands: k-1 bars, n+k-1 places, C(n+k-1, k-1). The lecture's example: C(5,1) = 5 ✓. | the formula with n and k coloured |
| `same_as_paths` | You have seen this: star = a step right, bar = a step up, and the row is a lattice path from (0,0) to (6,2). C(8,2) again. | the row folds into a path on a 6×2 grid |
| `positive` | Variant: every child gets at least one. **Pause prompt:** how many? Give each one candy first: 3 left, C(5,2) = 10. Or: bars only in the 5 gaps between stars, at most one per gap. | pause card; stars with their 5 gaps; two bars drop into gaps |
| `identical_matters` | The stars must be identical. Six different books to three students is 3^6 = 729: each book picks its student. | books 1..6, an arrow from each to a student |
| `unordered` | If order did not matter (4+1+1 the same as 1+4+1), it is a different, harder question: with positive parts only 3 are left, {4,1,1}, {3,2,1}, {2,2,2}. Our problem is the ordered one. | the site's three-row table |
| `mistakes` | C(8,3) = 56 (as many bars as summands; it should be one fewer); forgetting that zero is allowed (10 instead of 28); stars and bars for different objects. | wrong lines turn red |
| `takeaway` | Solutions are rows of stars and bars; C(n+k-1, k-1); "at least one" = give one first. | takeaway card |
| `your_turn` | Your turn (below). Teaser: what if each summand is **at most** 3? That is the next video. | «Ձեր հերթն է» card |

**«Ձեր հերթն է» tasks** (answers checked):

1. Practice 6, #10: a shop sells three kinds of cakes; in how many ways can you buy 7? Answer C(9,2) = 36.
2. x1 + x2 + x3 + x4 = 10, all x_i ≥ 0. Answer C(13,3) = 286.
3. x1 + x2 + x3 + x4 = 12, all x_i ≥ 1. Answer C(11,3) = 165.
4. Teaser (answered at the start of video 3): x1 + x2 + x3 = 6 with every x_i ≤ 3. Answer 10.

## Video 3: «Եզրերով լուծումներ՝ աստղեր, ձողիկներ և կցման-արտաքսման սկզբունք» (Practice 7, #12)

**Goal:** inclusion-exclusion as something you can see: the solutions are dots in a triangle, each "too big" case is
a corner cut off, corners that overlap were cut twice. Plus the shift for lower bounds, the +1 for "exceeds", and a
second road that is new (not on the site).

| beat | voice (gist) | screen |
|------|--------------|--------|
| `hook` | The system on screen. It looks heavy; with one picture, where every solution is a dot, it becomes three easy counts. | the system |
| `recall` | From the last video: the 28 solutions of x1 + x2 + x3 = 6 sit in a triangle. A dot's distances to the three sides are x1, x2, x3; the corners are (6,0,0), (0,6,0), (0,0,6). | the 28-dot triangle; one dot (2,1,3) with three coloured distance segments |
| `warmup` | The teaser: every x_i ≤ 3. "x1 too big" means x1 ≥ 4: give x1 four first, 2 left, C(4,2) = 6 dots, a small copy of the triangle in a corner. **Pause prompt:** how many dots in each corner? Three corners of 6, no dot in two corners (that needs 8 > 6). 28 - 18 = 10. | cut lines sweep in; corners red; 10 blue survivors |
| `shift` | Back to the system. First the lower bounds: hand out 4, 9 and 5 at the start, 18 used, 22 left. With y_i = x_i minus its lower bound, y1 + y2 + y3 = 22, all y_i ≥ 0. | the equation transforms; 18 stars handed out |
| `shift_caps` | The upper bounds move too: y1 ≤ 15 - 4 = 11, y2 ≤ 18 - 9 = 9, y3 ≤ 16 - 5 = 11. Forgetting to move them is a classic slip. | three caps, the subtractions written out |
| `big_triangle` | Without caps: C(24,2) = 276 dots, 23 on a side. The dot y = (6,6,10) is x = (10,15,15). | 276 dots grow row by row; one dot with its readout |
| `corner1` | "y1 too big" means y1 ≥ 12, not 11. The line y1 = 12 runs parallel to a side and cuts off a corner. Give y1 twelve first: 10 left, C(12,2) = 66 dots. | the line sweeps in; corner red; 66 |
| `corner2` | y2 ≥ 10: 12 left, C(14,2) = 91. | second corner |
| `corner3` | y3 ≥ 12: 66 again. | third corner |
| `subtract` | 276 - 66 - 91 - 66 = 53. But is every dot in at most one corner? | the subtraction; a question mark |
| `overlap` | **Pause prompt:** which dots were cut twice? Corners 1 and 2 share one dot, (12,10,0): 12 + 10 already uses all 22. Corners 2 and 3 share (0,10,12). Corners 1 and 3 share none: 12 + 12 = 24 > 22. Each shared dot was subtracted twice, so it is added back once. | the two dots flash ORANGE with "-2", then "+1" |
| `triple` | All three at once would need 12 + 10 + 12 = 34 > 22: none. | the term 0 |
| `formula` | The inclusion-exclusion principle: 276 - (66 + 91 + 66) + (1 + 1 + 0) - 0 = 55. | the ledger built term by term, each term lighting its region |
| `survivors` | The 55 good dots form a smaller upside-down triangle, 10 on a side, rows of 1, 2, ..., 10. In x its corners are (15,18,7), (15,9,16), (6,18,16). Fixing x1 = 6, 7, ..., 15 gives 1, 2, ..., 10 solutions, the site's second check. | survivors BLUE; rows highlighted in turn |
| `flip` | A second road: measure each x from its upper bound, u1 = 15 - x1, u2 = 18 - x2, u3 = 16 - x3. Then u1 + u2 + u3 = 49 - 40 = 9, and the old lower bounds become u1 ≤ 11, u2 ≤ 9, u3 ≤ 11, which a total of 9 can never break. Plain stars and bars: C(11,2) = 55. It works here because 9 is small; in general you need the corners. | the upside-down triangle relabelled as a fresh 9-star triangle |
| `mistakes` | y2 ≥ 9 instead of ≥ 10; stopping at 53 without adding back; 40 instead of 22; caps not shifted. | wrong lines turn red |
| `method` | The recipe: shift the lower bounds; stars and bars; subtract each cap broken (give it cap + 1 first); add back pairs; subtract triples; a negative remainder gives 0. | numbered steps |
| `takeaway` | Solutions are dots; a broken cap cuts a corner; corners cut twice are added back. | takeaway card |
| `your_turn` | Your turn (below). | «Ձեր հերթն է» card |

**«Ձեր հերթն է» tasks** (answers checked):

1. Three dice: in how many ways can the sum be 10? (Each die gives 1 to 6, the dice are told apart.) Answer 27.
2. And a sum of 9? Answer 25. Both sums split into three parts in 6 unordered ways, yet 10 comes up more often:
   Galileo explained why about 400 years ago (his short note on dice, written around 1620). This ties back to
   ordered versus unordered in video 2.
3. x1 + x2 + x3 + x4 = 20 with 1 ≤ x_i ≤ 7. Answer 969 - 880 + 60 = 149. Does the second road (the flip) avoid the
   corners here? No: the flipped total is 8, larger than a cap of 6.

## Shared visuals: `animations/scenes/_discrete.py`

- `Grid(a, b, unit)`: lines, nodes, O / A / coordinate labels; `node(x, y)` gives a point.
- `path_mob(word, grid, color)` and `draw_path(word)`: the path and its R / U letters written in sync.
- `Slots(n)`: n boxes in a row for "choose the places" (R's, bars).
- `StarRow(stars, bars)`: ⋆ and | with braces and counts; `slide_bar()` for the key shot of video 2.
- `DotTriangle(n)`: all solutions of y1 + y2 + y3 = n as dots, placed by their coordinates (barycentric), with
  `corner(i, m)` (the dots with y_i ≥ m), `cut_line(i, m)` and a readout for one dot. Used in videos 2 and 3.
- `pause_card(text)` with the 3-second ring, `your_turn_card(tasks)`, `takeaway_card(lines)`.

## Pipeline and checks

1. This plan: the owner's comments (`PLAN.html`, opened with html-review) and one Codex review of the plan
   (repo practice since the optimization videos, DECISIONS #36).
2. `scenes/_discrete.py`, then per video: narration `narration/<key>.hy.json` (lint 0 errors), scene
   `scenes/<key>_narrated.py`, `check_anchors.py` 0 problems, a silent draft render (`draft_narration.py`,
   `NARRATION_DRAFT=1`) checked with `render_check.py --holds`.
3. Voice after the owner's OK on spend: about 3 × 9.5 min = 28.5 min of audio at about $0.01 per 45 s is about $0.38,
   with re-takes about $0.5. Then `soften_breaths.py` and `level_narration.py` as for every narrated video.
4. 720p review renders (the laptop, one at a time, or the VM split render, DECISIONS #35); the owner's review; final
   1080p.
5. Later and separate: publishing (channel, playlist) and the site hookup (clips plus tasks on the p6 and p7 pages,
   as DECISIONS #40 did for the sequence limit).

## Open questions

- **Q3:** where do the answers to the «Ձեր հերթն է» tasks live? (a) on the site page, a short "tasks from the video"
  block with answer checks (recommended: the page can check an answer, a video cannot, and it sends students to the
  widgets); (b) shown at the very end of the video after a pause; (c) in the YouTube description.
- **Q4:** publishing: a new umath playlist «Դիսկրետ մաթեմատիկա՝ անիմացիաներով», Unlisted first as for the analysis
  videos (DECISIONS #37)? Decided later, after the review.
- **Q5:** voice spend of about $0.5 for all three (above the $0.25 line): OK to voice each video once its silent draft
  passes the checks?
