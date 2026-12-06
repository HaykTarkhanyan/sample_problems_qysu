# Discrete math: three narrated counting videos (plan, version 2)

**Status:** version 2, 2026-12-06, after a pedagogical review by a Fable agent (owner: "Once plans are done ask fable
to review them, and think critically and pedagogically") and the owner's answers Q1, Q3, Q5. Every number below is
checked by brute force in `discrete/videos/check_plan_numbers.py` (run from the repo root; 113 checks, 0 failures).
What changed and why: "Review findings and what was done" at the end.

**The ask (owner, 2026-12-06):** "Videos can be longer as well, and more explantory as well and also include call to
action as a follow up for a student. I like your choices lets just narrow down to 3 and u start work on them
afterwards"; "each topic gets its own video".

**Owner's answers so far:**
- Q3: the call to action is at the end of the video: "instead do one interesting one and present it well, no need to
  dump tasks". So each video ends with one interesting task: posed, a pause, then solved on screen.
- Q5: no voice yet. Silent drafts only, no paid calls.
- Q1: "Tex s are extremely old". The **site pages** are the reference for statements, notation and answers, not the
  `.tex` files.

| # | problem (site page) | answer | scene key / class | target length |
|---|---------------------|--------|-------------------|---------------|
| 1 | Practice 6, #8 (`p6-combinations.html#p8`): monotone lattice paths O(0,0) to A(7,8) through (3,4) | 35 · 70 = 2450 | `lattice_paths` / `LatticePathsNarrated` | 9-10 min |
| 2 | Practice 6, #9 (`#p9`): 6 as a sum of three summands, ordered, zeros allowed | C(8,2) = 28 | `stars_bars` / `StarsBarsNarrated` | 9-10 min |
| 3 | Practice 7, #12 (`p7-partitions.html#p12`): x1+x2+x3 = 40, 4 ≤ x1 ≤ 15, 9 ≤ x2 ≤ 18, 5 ≤ x3 ≤ 16 | 55 | `bounded_solutions` / `BoundedSolutionsNarrated` | 10-11 min |

Titles (Armenian, at most about 40 characters at size 34, AUTHORING.md): «Ցանցային ճանապարհներ՝ բառեր և ստուգակետ»,
«Աստղեր և ձողիկներ՝ գումարելիների հաշվումը», «Եզրերով լուծումներ և կցում-արտաքսում».

## The format all three share

1. **Hook:** the sheet's own sentence on screen in the first seconds, then the picture that will carry the video.
2. **A small case by hand.**
3. **The idea as a picture** and **why it works both ways** (shown, not asserted: every object of one kind meets
   exactly one of the other, swept through on screen).
4. **The count and the general formula**, in the site's notation (binomial coefficients) and once in the lecture's
   (Cₙᵏ; C̄ for combinations with repetition).
5. **The actual problem step by step.**
6. **A check by a second road**, done on screen (never "a computer also gives ...").
7. **"Find the slip":** each typical wrong answer appears for 2-3 s with the question "what did it forget?", then the
   voice says it and the line turns red.
8. **Takeaway card.**
9. **One final task (the call to action):** posed with its picture, a predict-style pause, then solved properly on
   screen. It always links to the next idea of the series.

**Predict cards (in-video pauses, 2-3 per video).** DECISIONS #40 found that most viewers never pause, so each card
works for both kinds of viewer: a question with **three options taken from real mistakes** (as the site's
«Կանխատեսեք» blocks), a 5-6 s ring, then the answer **with the reason each wrong option is wrong**. A card is two
beats, `<key>_ask` and `<key>_answer`, with the ring between them (`NarratedScene` plays one clip per beat, so a
question and its answer in one beat leave no gap). The card's header: «Կանգնեցրեք տեսանյութը և փորձեք».

**Spoken forms** (the narration has no Latin letters): steps are said «աջ» and «վեր», never the letter names (U read
aloud is «ու», "and"); the screen shows R and U with a one-time gloss, as on the site. Variables: x_i «իքս մեկ»,
y_i «իգրեկ մեկ», z_i «զետ մեկ» (not u: «ու մեկ»). C(8,2) is read «զուգորդություն ութից երկուական» (owner, Q6;
style guide A88). Sheet and problem numbers are not read aloud (as the owner asked for the optimization videos,
DECISIONS #39); the screen may show them.

**Colours (house palette):** first path piece and good objects BLUE, second path piece INK, the checkpoint an ORANGE
ring (as the site's widget), emphasis and counted-twice dots ORANGE, RED only for wrong answers and forbidden or cut
dots, the grid and the families of parallel rows MUTED / INK.

**Pacing:** about 700 characters of narration a minute (measured on three manifests: 732, 706, 690). Every beat has
something moving or appearing for each sentence (owner's complaint about long still holds, DECISIONS #39); a beat
of one sentence is merged with its neighbour; a beat whose voice runs past its picture gets more picture or less voice.

## Video 1: «Ցանցային ճանապարհներ՝ բառեր և ստուգակետ» (Practice 6, #8)

**Goal:** a path is a word, a word is a choice of places (the idea behind every C(n,k) in the course); cut at a
checkpoint and multiply, and know why it is multiply here but add in the fill.

| beat | voice (gist) | screen |
|------|--------------|--------|
| `hook` | The problem as the sheet states it. Streets of a city, blocks only to the right or up; how many routes through (3,4)? Drawing them is hopeless, there are thousands; we will count without drawing. | the sheet's sentence; 7×8 grid, O and A; paths flicker one after another while a counter runs; (3,4) gets the ORANGE ring |
| `small` | Start small: (0,0) to (2,2). Here we can list them: one, two, ..., six. | zoomed 2×2 grid; the six paths drawn one by one, each into its own mini grid as the voice counts |
| `word` | Walk one path and write each step: a step to the right, a step up (R and U on screen). Every path to (2,2) is a word with two R and two U. | the path step by step with its letters in sync; each mini grid gets its word |
| `both_ways` | And back: any such word draws exactly one path. All six words, all six paths, none twice, none missing: a one-to-one matching («փոխմիարժեք համապատասխանություն»). | the six words typed, each drawing its path; a double arrow ճանապարհ ⟷ բառ |
| `positions` | A word is fixed once we choose where the R's go: 4 places, choose 2. The lecture writes it C₄²; we write it as the site does. | 4 slots; two fill with R, the rest U; C(4,2) = 4·3/2 = 6, and C₄² = C(4,2) once |
| `general` | To reach (a,b): a+b steps, choose the a places of R, or equally the b places of U: C(a+b, a) = C(a+b, b). From O to A: 15 steps, C(15,7) = C(15,8) = 6435. | the formula with a, b coloured; the big grid, 6435 |
| `split` | Now the checkpoint. Every path through (3,4) falls into two pieces: from O to (3,4), then from (3,4) to A. | a path through (3,4): first piece BLUE, second INK, the point ORANGE |
| `leg1` | The first piece: 3 right and 4 up, C(7,3) = 35. | the lower-left part lit; 35 |
| `leg2_ask` | **Predict:** how many steps right and up from (3,4) to A? Options 4 and 4; 7 and 8; 3 and 4. | predict card, 5-6 s ring |
| `leg2_answer` | 4 and 4: subtract the coordinates. 7 and 8 counts from O again; 3 and 4 are the checkpoint's own coordinates. C(8,4) = 70: the second piece is a path on its own little grid. | the upper-right part with its own little axes; 70 |
| `multiply_ask` | **Predict:** how many paths through (3,4)? Options 105; 2450; 6435. | predict card |
| `multiply_answer` | 2450: any first piece goes with any second, and choosing one does not limit the other: product rule. 105 adds (that would count paths taking one piece or the other); 6435 forgets the checkpoint. | the first piece fixed while the second cycles, then the first changes; a 35 × 70 rectangle; 2450 boxed |
| `fill_check` | A second road. Count the paths to every point: the last step came from the left or from below, so each number is left + below. Up to (3,4) this gives 35 again. Past (3,4) we count only paths through it: every number is 35 times the small table, and A gets 35 · 70 = 2450. | zoomed blocks (spacing about 0.9 units, numbers on backing plates): first 0..3 × 0..4, then 3..7 × 4..8 with the factor 35 visible |
| `add_vs_mult` | Why add there and multiply here? In the fill a path arrives from the left OR from below, two separate groups: add. At the checkpoint a path is a first piece AND a second piece: multiply. The site's case (0,8): one path; adding would give 2. | the two rules side by side; the (0,8) path |
| `pascal` | Turned on its corner, the small table is Pascal's triangle; left + below is its rule. | the 0..3 × 0..4 block turned by 135° with numbers kept upright; rows 1 / 1 1 / 1 2 1 / 1 3 3 1 lit |
| `mistakes` | Find the slip: 105 (added); 6435 (ignored the point); 35 · 6435 = 225225 (second piece counted from O: more than all paths, so impossible); 2¹⁵ = 32768 (two options per step: counts all 15-letter words, not those with exactly 7 R). | each wrong line 2-3 s, then the reason, then red |
| `takeaway` | A path is a word; a word is a choice of places, C(a+b, a); through a point: cut there and multiply. | takeaway card |
| `final_ask` | **The final task:** how many paths pass through (3,4) **or** (5,6)? Pause and try. | both points ringed; predict card with 5222, 3962, 2450 |
| `final_answer` | Through (5,6): C(11,5) · C(4,2) = 2772. Adding 2450 + 2772 counts twice every path through both points; those are 35 · 6 · 6 = 1260. So 2450 + 2772 - 1260 = 3962. Subtracting what was counted twice is the idea of the third video. Next video: stars and bars. | paths through both points flash ORANGE; the subtraction built term by term |

## Video 2: «Աստղեր և ձողիկներ՝ գումարելիների հաշվումը» (Practice 6, #9)

**Goal:** see why a row of stars and bars matches a solution one to one (the step nobody gets from the text), derive
the formula in both the site's and the lecture's form, handle "at least one" by a shift, and know when stars and bars
does not apply.

| beat | voice (gist) | screen |
|------|--------------|--------|
| `hook` | The sheet's sentence: write 6 as a sum of three summands; the lecture's example 16 asks the same for 4 and two summands. Picture: six identical candies into three boxes. | the sentence; 6 stars drop into boxes x1, x2, x3 -> (2,1,3) |
| `convention` | What counts as different: order matters, zeros allowed. The lecture's 4 = x1 + x2 has 5 solutions. | the five solutions built one by one, 4+0 ... 0+4 |
| `list` | By hand, sorted by x1: x1 = 0 leaves 7 solutions, x1 = 1 leaves 6, ..., x1 = 6 leaves 1; 28. | each solution a dot; rows of 7, 6, ..., 1 build a triangle (the picture of video 3) |
| `doesnt_scale` | For 20 split into 5 summands the list has 10626 lines. We need a trick. | a list scrolls fast while a counter runs to 10626 |
| `boxes_to_bars` | Put the boxes side by side: only the walls between them matter, two walls. Drop the outer walls: 6 stars and 2 bars. ⋆⋆\|⋆\|⋆⋆⋆ is (2,1,3). | outer walls fade, inner walls become bars; braces with counts |
| `read_row` | Reading a row: before the first bar x1, between the bars x2, after the second x3. Zeros: two bars together, or a bar at an end: (0,6,0) is \|⋆⋆⋆⋆⋆⋆\|, (6,0,0) is ⋆⋆⋆⋆⋆⋆\|\|. | a highlight walks along the row; the two zero rows |
| `both_ways` | Every row gives exactly one solution, and every solution exactly one row. Watch all 28 bar placements in order: each lights one dot, no dot twice, none left dark. | **the key shot:** the bars sweep through all 28 placements, the readout updates, each matching dot lights and stays lit |
| `count_rows_ask` | **Predict:** how many rows of 6 stars and 2 bars? Options 21; 28; 56. | predict card |
| `count_rows_answer` | 28: 8 places, choose 2 for the bars. 21 puts the bars into the 7 gaps (the 5 between stars and the 2 ends), at most one per gap, and misses the 7 rows where the two bars stand together; 56 chooses 3 places. | 8 slots, 2 chosen; the 7 missing rows shown; 28 = 28 ✓ beside the triangle |
| `general` | n stars, k summands: k-1 bars, n+k-1 places: C(n+k-1, k-1) = C(n+k-1, n). The lecture writes C̄₃⁶ = C₈⁶, the same number. Its example: C(5,1) = C₅⁴ = 5 ✓. | the formula, n and k coloured; the lecture's form once |
| `same_as_paths` | A dictionary: star = a step right, bar = a step up, and the row is a lattice path from (0,0) to (6,2); the lecture's proof uses zeros and ones. Each time: a word of two letters is a choice of places. | the row folds into a path on a 6×2 grid; a three-row card R/U, ⋆/\|, 0/1 |
| `positive` | Variant: every summand at least 1. Give each one first: 3 left, C(5,2) = 10. | three stars handed out; a 3-star row |
| `positive_gaps` | Second view: now bars may stand only in the 5 gaps between stars, at most one per gap: C(5,2) = 10. Gaps work here because two bars may not touch; for 28 they may, which is why 21 was wrong. | 6 stars with 5 gaps, two bars drop into gaps |
| `identical_matters` | The stars must be identical. Six different books to three students: each book picks its student, 3⁶ = 729. | books 1..6, an arrow from each to a student |
| `unordered` | If order did not matter, it is a different question. The 10 positive solutions fall into three kinds: {4,1,1} in 3 orders, {3,2,1} in 6, {2,2,2} in 1. Ordered: 10; unordered: 3. | the 10 dots grouped into three colour groups |
| `mistakes` | Find the slip: 84 (as many bars as summands: 9 places, C(9,3)); 56 (the letters of the lecture's formula swapped, C(8,3)); 21 (the two bars never together); 10 (forgot that zero is allowed). | each wrong line 2-3 s, the reason, red |
| `takeaway` | Solutions are rows of stars and bars; C(n+k-1, k-1); "at least one": give one first. | takeaway card |
| `final_ask` | **The final task:** expand (x+y+z)⁶ and collect like terms. How many different terms? Options 7; 28; 729. | (x+y+z)⁶ and a few of its terms |
| `final_answer` | 28. Each term is x^a y^b z^c with a + b + c = 6: x²yz³ is ⋆⋆\|⋆\|⋆⋆⋆. 7 is the count for two letters, (x+y)⁶; 729 = 3⁶ counts the products before collecting. Next video: what if each summand also has an upper bound? | terms flying onto their dots of the triangle |

## Video 3: «Եզրերով լուծումներ և կցում-արտաքսում» (Practice 7, #12)

**Goal:** inclusion-exclusion as something you can see. The solutions are dots in a triangle, each broken cap cuts a
corner, and dots in two corners were cut twice. The student meets a real overlap they can count, discovers that 53
is wrong before being told, and gets a second road (the flip).

| beat | voice (gist) | screen |
|------|--------------|--------|
| `hook` | The system as the sheet states it. It looks heavy; in a picture where every solution is a dot it becomes a few easy counts. | the system; the dot triangle starts to appear beside it |
| `recall` | Stars and bars, briefly: x1 + x2 + x3 = 6 has C(8,2) = 28 solutions (6 stars, 2 bars, 8 places), and they sit in a triangle, rows of 7, 6, ..., 1. A dot's x1 is its row counted from the bottom; x2 and x3 count the rows parallel to the other two sides. | one star row beside its dot; the three families of parallel rows in INK |
| `warmup_caps` | A warm-up on this triangle: x1 ≤ 1 and x2 ≤ 2. "x1 too big" means x1 ≥ 2: give it 2 first, 4 left, C(6,2) = 15 dots, a corner. "x2 too big": x2 ≥ 3, 3 left, C(5,2) = 10. | two cut lines between rows; corners RED |
| `warmup_overlap` | 28 - 15 - 10 = 3? Count the good dots directly: x1 can be 0 or 1, x2 0, 1 or 2: 6. Three dots sit in both corners and were cut twice: give 2 and 3 first, 1 left, C(3,2) = 3. 28 - 25 + 3 = 6. | the three shared dots flash ORANGE "-2" then "+1"; 6 BLUE survivors in a 2 × 3 block |
| `shift` | The real system. First the lower bounds: hand out 4, 9 and 5 at the start, 18 used, 22 left. y_i = x_i minus its lower bound: y1 + y2 + y3 = 22, all y_i ≥ 0. | 18 stars handed out; the new equation cross-fades in |
| `shift_caps` | The caps move too: y1 ≤ 15 - 4 = 11, y2 ≤ 18 - 9 = 9, y3 ≤ 16 - 5 = 11. | the three subtractions written out |
| `big_triangle` | Without caps: 22 stars, 2 bars, 24 places, C(24,2) = 276 dots, rows of 23, 22, ..., 1. The dot y = (6,6,10) is x = (10,15,15). On the site the same dots stand in a right-angled picture. | 276 dots grow row by row; one dot with its readout; a 3 s shear to the site's right-angled shape and back |
| `corner1` | "y1 too big" is y1 ≥ 12, not 11: 11 itself is allowed. Give y1 twelve first: 10 left, C(12,2) = 66, rows of 11, ..., 1. | the cut between rows 11 and 12; corner RED; 66 |
| `corner2_ask` | **Predict:** how many dots have y2 too big? Options 91; 105; 66. | predict card |
| `corner2_answer` | 91: y2 ≥ 10, 12 left, C(14,2). 105 cuts at y2 ≥ 9 and throws away allowed dots; 66 copies corner 1. And y3 ≥ 12: 66 again. | corners 2 and 3 cut; 91, 66 |
| `subtract` | 276 - 66 - 91 - 66 = 53. Now count the blue dots that are left, row by row: 1 + 2 + ... + 10 = 55. Two are missing from our subtraction. | the subtraction; rows of the survivors highlighted in turn; 53 ≠ 55 |
| `overlap_ask` | **Predict:** which dots did we lose? Options: dots in two corners at once; dots on the cut lines; the three corner points of the big triangle. | predict card |
| `overlap_answer` | Dots in two corners: corners 1 and 2 share (12,10,0), since 12 + 10 already uses all 22 (C(2,2) = 1); corners 2 and 3 share (0,10,12); corners 1 and 3 need 24 > 22, none; all three need 34, none. Each shared dot was subtracted twice; add it back once: 53 + 2 = 55. No dot lies on a cut line, the lines run between rows. | a magnified inset of each shared dot, "-2" then "+1" |
| `formula` | The inclusion-exclusion principle: name A_i = "y_i too big". The bad dots: \|A1 ∪ A2 ∪ A3\| = 223 - 2 + 0 = 221. The good ones: 276 - 221 = 55. The same principle runs through problems 3-9 of the sheet. | a ledger column beside the triangle, each term lighting its region |
| `flip` | A second road: measure each x from its upper bound, z1 = 15 - x1, z2 = 18 - x2, z3 = 16 - x3. Then z1 + z2 + z3 = 49 - 40 = 9, and the old lower bounds become z1 ≤ 11, z2 ≤ 9, z3 ≤ 11. | the three z defined one at a time |
| `flip_count` | A total of 9 never exceeds any of these caps (9 ≤ 9, 11, 11), so no cap can break: plain stars and bars, C(11,2) = 55. The survivors are exactly a fresh triangle of 9 stars. This works only when the total does not exceed any flipped cap; otherwise you need the corners. | the survivors relabelled as a 9-star triangle, rows 1, ..., 10 |
| `mistakes` | Find the slip: 105 (cut at y2 ≥ 9); 53 (nothing added back); C(42,2) = 861 (40 not reduced to 22); caps not shifted. | each wrong line 2-3 s, the reason, red |
| `method` | The recipe: shift the lower bounds; stars and bars; subtract each broken cap (give it cap + 1 first); add back the pairs; subtract the triples; a negative remainder gives 0. | numbered steps |
| `takeaway` | Solutions are dots; a broken cap cuts a corner; corners cut twice are added back. | takeaway card |
| `final_ask` | **The final task, Galileo's dice:** with three dice, the sums 9 and 10 can each be made in 6 ways if order is ignored, yet 10 comes up more often. Count both with the dice told apart. | the two lists of six; predict card |
| `final_answer` | Each die gives 1 to 6: shift to 0 to 5. Sum 10: 7 left, 36 dots, each cap broken by y_i ≥ 6, 1 left, 3 dots: 36 - 9 = 27. Sum 9: 6 left, 28 dots, corners of 1: 28 - 3 = 25. 27 > 25: order matters, as in video 2. Galileo explained this about 400 years ago. | two small triangles side by side, corners cut; 27 and 25 |

## Shared visuals: `animations/scenes/_discrete.py`

Built and rendered once (`DiscreteHelpersDemo`, 2026-12-06): `Grid(a, b)` with `p(x, y)`, `walk`, `path_mob`,
`path_steps`, `word_tex` (upright R and U, equal gaps), `slots`, `star_row`, `counts_to_row` / `row_to_counts`,
`DotTriangle(n)` with `pos`, `dot`, `where` and `cut_line` (drawn between rows), `pause_card` (to be turned into the
three-option predict card), `takeaway_card`, `your_turn_card` (to be replaced by the final-task layout), and the base
class `DiscreteNarrated`. Still to add: the predict card, number plates for grid nodes, a magnified inset, the ledger
column.

## Pipeline and checks

1. This plan: the owner's comments (`PLAN.html` with html-review).
2. Per video: narration `animations/narration/<key>.hy.json` (lint 0 errors), scene `animations/scenes/<key>_narrated.py`,
   `check_anchors.py` 0 problems, a silent draft render (`draft_narration.py` writes silent clips of the estimated
   length; `NARRATION_DRAFT=1`), `render_check.py --holds` for the layout and the holds.
3. Voice only after the owner says so (Q5): about $0.5 for all three with re-takes.
4. Later and separate: publishing and the site hookup (clips and tasks on the p6 and p7 pages, as DECISIONS #40).

## Open questions

- **Q6 (answered):** C(8,2) is read «զուգորդություն ութից երկուական» (A88 in the style guide).
- **Q4 (later):** publishing: a new umath playlist «Դիսկրետ մաթեմատիկա՝ անիմացիաներով», Unlisted first?

## Review findings and what was done

Fable review of version 1 (13 findings, 5 suggestions; its numbers were re-run in `check_plan_numbers.py`):

| # | finding | done |
|---|---------|------|
| 1 | V3 never shows a real overlap the student can count | warm-up replaced by x1 ≤ 1, x2 ≤ 2 (corners 15 and 10, a 3-dot overlap); pairs in the main problem counted the same way (C(2,2) = 1) |
| 2 | pause prompts: no gap in one beat, useless to non-pausers, in the wrong places | predict cards with three options from real mistakes, 5-6 s ring, reasons; `_ask` / `_answer` beats; moved to V1 `leg2`, `multiply`; V2 `count_rows`; V3 `corner2`, `overlap` |
| 3 | V2: "C(8,3) = 56, as many bars as summands" is wrong; lecture notation; the gaps slip missing | 84 and 56 each with its true cause; both forms of the formula; 21 added with the contrast in `positive_gaps` |
| 4 | V1: the real problem waits until beat 12; the check was an assertion | reordered (general, split, legs, multiply, then the fill as the check, ×35); `add_vs_mult` with the (0,8) case |
| 5 | V3 calls 53 wrong before the student has a reason to doubt it | survivors counted by rows (55) right after 53, then "where are the two?" |
| 6 | V3 does not restate stars and bars; never names the formula | `recall` and `big_triangle` restate it; `formula` names A_i and the union |
| 7 | spoken forms undecided; U = «ու», u1 = «ու մեկ» | «աջ» / «վեր» in the voice; z_i; Q6 for the reading of C(8,2) |
| 8 | the card points to answers that do not exist yet | moot: Q3, the final task is solved in the video |
| 9 | pacing: crowded, thin and outrun beats | crowded beats split (`warmup`, `flip`, `multiply`, `positive`), thin ones merged (`too_many`, `small_all`, `corner3`, `triple`), more picture where the voice outran it |
| 10 | colours differ from the site; red has two meanings | second piece INK, checkpoint ORANGE ring, red only for wrong; INK for the parallel rows; a short shear to the site's right-angled picture |
| 11 | feasibility (135° turn, plates, inset, cut lines, ledger, title length, Transform) | all taken; V3 title shortened to 36 characters |
| 12 | tasks | mostly moot (Q3); its "(3,4) or (5,6)" became V1's final task |
| 13 | statements (integers, flip condition, hook wording, missing 2^15 slip, Galileo date) | taken; the flip condition now says "the total does not exceed any flipped cap" |
| S1 | sweep all 28 bar placements | taken (`both_ways`) |
| S2 | flip on the teaser first | dropped: the teaser is gone (Q3) |
| S3 | mistakes as "find the slip" | taken in all three videos |
| S4 | a recurring dictionary card | taken in V2 `same_as_paths` |
| S5 | site task block recognising typical wrong answers | kept for the site hookup |
