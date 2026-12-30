# «1, 2, 4, 8, 16, հետո՞»: points on a circle, 31 pieces (V3, long video, 16:9)

Script, version 2 (2026-12-30), after the review `reviews/2026-12-30_codex_script.md`. What is said is `animations/narration/circle_31.hy.json` (same keys); this file says what happens on the
screen at which words. Every number is counted in `check_numbers.py` (circles really cut, up to a million points for the powers of two).
Length: about 6 minutes of speech, 7 to 8 minutes with the counting and the thinking pauses.

**Asked for by the owner (30 December 2026):** "Create that new vid, it can ve a long one as well". Claude (Opus 5.6) writes the script.
Title chosen by the owner on 30 December (Q37): «1, 2, 4, 8, 16, հետո՞».

## The problem

Put n points on a circle, join every two of them by a straight line, no three lines through one
point inside the circle. Pieces: 1, 2, 4, 8, 16, and then 31.

- **Rule:** a new line that crosses k earlier lines passes through k + 1 pieces and splits each: k + 1 more. So pieces = 1 + lines + crossings.
- **Lines:** two points each, C(6,2) = 15. **Crossings:** four points each (the diagonals of their quadrilateral), C(6,4) = 15; choosing four
  is leaving out two, so the same 15. Different fours give different crossings because no three lines meet. 1 + 15 + 15 = 31.
- **Why powers of two first:** C(n,2) = C(n-1,1) + C(n-1,2) and C(n,4) = C(n-1,3) + C(n-1,4), so the pieces are the sum of the first five
  numbers of row n - 1 of Pascal's triangle (rows counted from 0). Shown on the circle, not only claimed: with one chosen point, 5 of the 15 lines
  use it and 10 don't, 10 of the 15 crossings use it and 5 don't. Up to n = 5 that is the whole row, 2^(n-1); at n = 6 the last 1 is left out, 32 - 1 = 31.
- **It comes back once:** n = 10, row 9 has ten numbers and is symmetric, the first five are half of 512: 256. Up to a million points there is
  no other one (computer check, said as such, not as a proof).
- **For the comments (never answered):** a pizza, five straight cuts, the pieces stay in place (stacked, one could get 32): 1 + 5 + 10 = 16 pieces at most.

## Rules for the picture

- Title on top for the whole video. Circle on the left (centre x -3.5), numbers and formulas on the right.
- Colours: BLUE = lines and their count, ORANGE = crossings and their count (and "?" / the pause), INK = points, pieces, results,
  RED = what is lost or wrong (the crossed 32, the vanishing middle piece, the numbers of the row that are left out), MUTED = guides.
- **31 is not said or shown before the count is over**; the hook only asks.
- The six points stand so that the smallest piece is as big as possible: every piece can carry its number.

## Beats

| key | on the screen (words in « » are the cue) |
|-----|------------------------------------------|
| `hook` | 1, 2, 4, 8, 16 pop up big, each with its word; «Ո՞րն է» an orange ?. «մի պարզ նկարից» under each number its small circle with 1 to 5 points, under ? an empty one |
| `rules` | «շրջան» the circle; «մի քանի կետ» four points; «յուրաքանչյուր երկու կետ» the six lines, one by one; «Միայն մեկ պայման» on the right a small circle with three lines through one point, crossed out; «մասերի» the pieces get their tints; «քանի՞ մաս» the question |
| `small`, `small_2` | The table points / pieces on the right. For each case (1 to 3, then 4 and 5 points) the new point and its lines come, the pieces are numbered, the column is filled; at 4 points the first crossing gets an orange dot. «կրկնապատկվում» x2 between the columns |
| `ask` | The sixth point and five lines, the tints, no numbers; ? in the table. «Դադար տվեք» pause sign, ring of 6 s |
| `count` | After the words, without voice: the pieces are numbered 1 to 31 from the outside in, a big counter on the right; the last one is the small one in the middle |
| `result` | 31 goes into the table; «երեսուներկու» 32 appears and is crossed out in red; the last x2 is crossed out |
| `doubt` | «Տեղաշարժենք» the points glide, the pieces with them, the counter stays 31. «երեք գիծ» they glide to a regular hexagon, the red middle piece shrinks to nothing, 30. «Մեր պայմանով» back. «երբեք» 32 crossed out |
| `why` | «Ջնջենք» all lines go, six points and one piece stay; on the right: 1 |
| `line` | First line: +1. Second line crosses it: orange dot, the two pieces it goes through light up, +1 +1. Third line: two dots, +1 +1 +1. |
| `line_2` | «հատվածների» the third line falls into three parts, «ամեն հատված» the three pieces it goes through light up one by one; «ամեն նոր գիծ» the blue +1 pulse, «ամեն հատում» the orange ones; «միայն մեկ անգամ» every dot with its own +1 |
| `rule` | The rule in words, coloured: pieces = 1 + lines + crossings. Four points: six lines, one crossing, 1 + 6 + 1 = 8 |
| `lines` | Six points. «Ամեն կետից» five lines from one point; 6 x 5 = 30; «երկու անգամ» one line with both ends lit; 30 : 2 = 15; all fifteen lines stay on the screen, pale |
| `cross_ask` | One crossing gets a ring; ? ; thinking ring 4 s |
| `cross_answer` | «Չորս» its two lines and four ends light up. «ցանկացած չորս կետ», «Տարբեր քառյակները» other fours one after the other: quadrilateral, diagonals, dot. «վեց կետից ընտրել չորսը» C(6,4) |
| `cross_count` | «երկուսը դուրս թողնել» the two points left out are joined by their blue line, for several fours. C(6,4) = C(6,2) = 15, all 15 dots. 1 + 15 + 15 = 31 |
| `formula` | 1 + C(n,2) + C(n,4), the row 1 2 4 8 16 31 under it |
| `puzzle` | A brace over the first five: 2^0 to 2^4, «ինչո՞ւ» |
| `pascal` | Rows 0 to 5 of the triangle; 4 + 6 = 10 with arrows; one number goes down twice, left and right; the sums of the rows on the right |
| `meaning` | Next to the triangle the circle with 15 lines, one point ringed: its 5 lines, the 10 others, 5 + 10 = 15; then the 10 crossings that use it and the 5 that don't, 10 + 5 = 15 |
| `fold` | Row 6 comes under them; 1, 15, 15 light up; 5 + 10 and 10 + 5 with arrows from row 5; the frame around 1 5 10 10 5, sum 31 |
| `secret` | Row 6 goes; at every row the number of points. Frames around the full rows of 1 to 5 points (mathematical rows 0 to 4), then around the first five of the row of six points (row 5); the last 1 turns red, 32 - 1 = 31 |
| `seven` | The next row: 6 and 1 red, 64 - 7 = 57 |
| `ten` | The circle with ten points; the row 1 9 36 84 126 126 84 36 9 1, the mirror line, the first five framed, 512 : 2 = 256 = 2^8. «մեկ միլիոն» n up to 1 000 000: 1, 2, 4, 8, 16, 256 |
| `lesson` | The numbers of the hook again, 31 in the place of the ?; two lines to take away |
| `yours` | A pizza, two cuts off the centre as an example, «the pieces stay in place», the question, comments |

## Words on the screen

«1, 2, 4, 8, 16, հետո՞», «կետեր», «մասեր», «գծեր», «հատումներ», «Քանի՞ մաս», «Դադար տվեք և հաշվեք», «սովորական դասավորություն», «երեք գիծ նույն կետով»,
«երբեք», «6 կետից 4-ը», «ինչո՞ւ», «տողի գումարը», «Օրինակները՝ կռահելու համար», «Ապացույցը՝ համոզվելու համար», «5 ուղիղ կտրվածք», «կտորները մնում են տեղում», «ամենաշատը քանի՞ կտոր»,
«Պատասխանը գրեք մեկնաբանություններում».
