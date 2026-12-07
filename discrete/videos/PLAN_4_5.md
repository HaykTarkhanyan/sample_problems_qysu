# Discrete math: narrated videos 4 and 5 (plan, version 1)

**Status:** version 1, 2026-12-07, written by a Fable agent in the format of `discrete/videos/PLAN.md` (videos 1-3,
after their pedagogical review). Not yet seen by the owner. Every number below is checked by brute force in
`discrete/videos/check_plan_4_5_numbers.py` (run from the repo root: 173 checks, 0 failures; it also re-counts the
narration of every beat and checks every quoted anchor phrase against the narration). No scene, narration file or
render exists yet.

| # | problem (site page) | result | proposed scene key / class | planned length |
|---|---------------------|--------|----------------------------|----------------|
| 4 | Practice 5, 2.10 (`p5-combinatorics.html#p2-10`): among 6 people, each pair friends or strangers, there are 3 mutual friends or 3 mutual strangers | a proof; 6 is the smallest such number | `friends_strangers` / `FriendsStrangersNarrated` | about 9 min |
| 5 | Practice 8, 6 (`p8-recurrence.html#p6`): binary strings of length 10 that contain two zeros in a row | 1024 - 144 = 880 | `double_zero` / `DoubleZeroNarrated` | about 8.5 min |

## Read first: three things found while planning

**F1. The site states Practice 8, problem 6 the opposite way to the sheet.** The original sheet
(`discrete/Առաջադրանքներ/practice8-discrete.pdf`, read as an image at 300 dpi) says: «Ինչքան 0-երից և 1-երից
կազմված 10 երկարություն ունեցող տող կա, որոնց մեջ չկան երկու հարևան 0-եր։» That asks for the strings with **no** two
neighbouring zeros: 144. The site page and `translated_exercises/Practice8_Recurrence.md` ask for the strings that
**contain** two zeros in a row: 880. The likely cause: the PDF's text layer drops the letter «չ» everywhere
(`pdftotext` gives "mej kan erku har an 0-er", and "Inqan" for «Ինչքան»), so «չկան» was read as «կան». This plan
follows the brief and the site (880) and shows both numbers with their meaning (beat `table`). The owner decides
(Q9); what changes for the sheet's wording is listed under video 5, "If the owner picks the sheet's wording".

**F2. The sheet says "friends or enemies", the site says "friends or strangers".** Sheet (`practice5-discrete.pdf`,
page 2, problem 10): «... յուրաքանչյուր երկուսը ընկերներ են կամ թշնամի։ Ապացուցել, որ կան երեք մարդիկ կամ ընկերներ են
կամ թշնամի։» The site uses «ընկերներ» / «անծանոթներ». The plan follows the site (Q11).

**F3. The Armenian narration is not longer than the English one.** Measured on 9 beats of the built video 2
(`animations/narration/stars_bars.hy.json`, 41% of its text) against a faithful English version in the style used
below (the English texts are in the check script): 2610 Armenian characters against 2632 English, ratio 0.99 (per
beat 0.86 to 1.10). So the brief's budget of 5200-5800 English characters gives about 7.4-8.3 min of voice, not
9-10. The built videos, by their session log: 6748, 6262 and 7286 Armenian characters gave 9:47, 9:06 and 10:30.
This plan has 6141 characters for video 4 (about 9.2 min with the rings) and 5654 for video 5 (about 8.5 min). Each
budget section lists what to cut first, and Q14 asks which target the owner wants. One video and one translator's
style is a small sample: the first silent draft (`draft_narration.py`) will give the real length.

## The format, and what is specific to these two videos

The structure, the predict cards (`<key>_ask` / `<key>_answer`, a 6 s ring between them, three options from real
mistakes), the pacing rule (something appears or moves for every sentence) and the pipeline are those of `PLAN.md`.
Video 4 is a proof, so three slots are read as follows: "the count and the general formula" is the method in three
steps; "a check by a second road" is an exhaustive check done on screen (all 32 ways to join a sixth person to the
five-person picture that has no such triangle); "find the slip" shows flawed arguments instead of wrong numbers.

**Colours.** House palette only. In videos 1-3 RED means wrong or forbidden, and both new videos keep that.

- **Video 4: friends = ORANGE solid line, strangers = BLUE dashed line.** The site colours friends red and strangers
  blue dashed. The video keeps blue dashed for strangers (same meaning and same dash as the site) and replaces red by
  orange, because in this very video RED marks the failed attempt, the wrong options and the slips, and a red triangle
  of "three friends" next to a red wrong line would give red two meanings (finding 10 of the review of videos 1-3).
  Solid against dashed also carries the difference without colour. RED never colours a line between people. The
  legend stays on screen through the main part. The other option (follow the site's red and mark wrong things only
  with a cross) is Q10.
- **Video 5: a string's last symbol is BLUE if it is 1 and ORANGE if it is 0;** a pair of neighbouring zeros gets an
  ORANGE frame; good strings and their count are BLUE; RED is the forbidden second zero in the tree (a short stub with
  a cross) and the wrong numbers. The site's figure colours the fixed ending 1 red and 0 orange; the video keeps the
  orange zero and makes the one blue for the same reason as above.

**Spoken forms** (the narration has no Latin letters; the Armenian is written from the English below during the
build, through the `armenian-style-guide` skill):

- binomial coefficients as in A88: C(6,2) «զուգորդություն վեցից երկուական», C(8,3) «զուգորդություն ութից երեքական»;
  powers: 2^15 «երկուսի տասնհինգերորդ աստիճան».
- terms as on the site: «Դիրիխլեի սկզբունք», «միագույն եռանկյուն», «զույգ առ զույգ ընկերներ», «երեք փոխադարձ
  ընկերներ», «հնգանկյուն և հնգաստղ», «երկուական տող», «լավ տող», «լրացում», «ռեկուրենտ առնչություն», «Ֆիբոնաչիի
  թվեր»; places in a string «դիրք», gaps «տեղ» (as in video 2).
- "two zeros in a row": the site says «երկու հաջորդական զրո» and «երկու կից 0», the sheet and the glossary
  (adjacent = հարևան) say «երկու հարևան զրո». Draft choice: «հարևան» (Q13).
- letters said aloud: P, A, B, C, D, E as «պե, ա, բե, ցե, դե, ե»; f(n) as «էֆ էն»; the letters a, b, c of the final
  task of video 5 as «ա, բե, ցե». The narration below keeps them few; where the English says "these three" the
  Armenian should too. The vowels «ա» and «ե» as letter names are a risk for the voice (Q13).
- no sheet or problem numbers aloud; plural address.

**Pacing estimate:** seconds of a beat = characters x 60 / 700 (ratio 1.0, finding F3).

**The owner's review rules for narrated videos that apply here**
(`animations/tools/non_essential/codex_video_brief.md`, written for the analysis videos):

- a picture appears when the voice names it: every step in the tables below is tied to a phrase of its beat, to be
  passed to `until_phrase` as a string literal; no beat opens on an empty screen (step 1 of each beat says what is
  there from the first words);
- no still picture is held long (the owner's complaint, DECISIONS #39): the check script places every anchor in
  time by its position in the text, and the longest stretch between two anchored steps of a beat is 6.4 s in
  video 4 and 6.4 s in video 5 (135 and 128 anchors); the steps themselves take 0.5-2 s, the sweep 8 s;
- a search is shown as a search: the try that fails comes first and fails visibly (`sixth` in video 4, `naive` in
  video 5), then the argument;
- statements are built piece by piece (the claim in `hook` and `model`; the recurrence in `rule_answer`);
- emphasis by `Circumscribe`, `Indicate` or `soft_wiggle`, never manim's default `Wiggle`;
- the video works on its own: the narration never says "as on the site" or "as in the lecture";
- the simplest example that makes the point (3, 4 and 5 people; strings of length three);
- the takeaway card's rows appear as they are named; the closing frame (the end of the final task) stays.

---

## Video 4: six people, three mutual friends or three mutual strangers

### 4.1 Goal and misconceptions

**After the video the student can:** turn "people who are friends or strangers" into points and lines of two kinds;
give the proof (fix one person, Dirichlet's principle on the five lines, then the two cases for the lines between
three ends); say where the number 6 is used and why 5 is not enough; and reuse the same two steps in a new problem
(the final task).

**Misconceptions the video confronts:**

| # | misconception | where |
|---|---------------|-------|
| M1 | a few examples with a triangle prove the claim | `sixth`, `too_many`, slip 1 (for five people 1012 of 1024 colourings have such a triangle and the claim is still false) |
| M2 | Dirichlet's principle gives "three friends" (forgets it may be three strangers), or "exactly three" | card `pigeon`, beat `mirror`, slip 3 |
| M3 | to avoid a triangle, colour the three inside lines blue (forgets that the claim says "or") | card `cases` |
| M4 | the triangle always contains the chosen person; the chosen person must be special | `cases_answer` (the eighth case), `machine` (start from D) |
| M5 | "mutual friends" is passed on: A-B and B-C friends, so A, B, C are three friends | `model` (two orange sides and one blue), slip 2 |
| M6 | the number 6 is arbitrary; the same proof would work for 5 | `small`, `why_six` |

### 4.2 Working title (draft for the style guide)

«Վեց մարդ՝ երեք ընկեր կամ երեք անծանոթ» (37 characters; "Six people: three friends or three strangers"). Lint: 0
errors. A draft: it goes through the `armenian-style-guide` skill again with the narration (Q15).

### 4.3 Beats

Screen layout used in the table (frame 14.2 x 8, origin in the middle; the title stays at the top all video):

- **G**, the main graph, is the site's widget layout: six discs (radius 0.28, BG fill, INK stroke, letter in MathTex
  30) at A (-3.5, 1.70), B (-5.54, 0.21), C (-4.76, -2.19), D (-2.24, -2.19), E (-1.46, 0.21) and P (-3.5, -0.45),
  a pentagon of radius 2.15 round P. It never moves.
- **RP**, the right panel: x from 0.2 to 6.7 (centre 3.45), y from -2.9 to 2.9. Formulas, cards and small pictures.
- **LG**, the legend, bottom left at y = -3.4: an ORANGE solid sample with 'friends', a BLUE dashed sample with
  'strangers' (Text 22).
- Line kinds: **friend** = ORANGE solid, stroke 6; **stranger** = BLUE dashed, stroke 5; **unknown** = MUTED solid,
  stroke 2.5; **off** = MUTED at opacity 0.15. A **fill** is the triangle's area in the colour of its sides at
  opacity 0.25, behind the lines. The **marker** is a disc filled INK with its letter in BG (the chosen person).
- **S1** is the colouring with friend lines A-E, A-P, B-D, B-P, C-D, C-E, E-P (the other eight are stranger lines).
- In `small` the five-person picture has no letters yet; its corners are named here by the letters they get in
  `sixth`.
- A phrase in straight double quotes is an anchor: the step waits for the voice to reach it (`until_phrase`).
  On-screen words are given in English in single quotes; the Armenian is written in the build.

<!-- beats:v4 -->
| key | narration (English, complete) | animation | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Here is the problem. Six people are in a room, and any two of them are either friends or strangers. Prove that there are always three who are pairwise friends, or three who are pairwise strangers. Let us draw it: each person is a point, two friends are joined by a solid orange line, two strangers by a dashed blue line. | 1. From the first words RP shows part 1 of the site's sentence (the room; Text 24, lines up to 36 characters, top at y 2.7); at "Six people are in a room" the six discs of G pop in one by one with their letters (1.5 s); at "any two of them" thin MUTED lines flash between four pairs of discs, one pair after another (2 s).<br>2. At "Prove that" part 2 of the sentence appears under part 1; at "three who are pairwise friends" the discs A, E, P get INK rings (1.5 s); at "three who are pairwise strangers" the discs A, B, C.<br>3. At "each person is a point" the six discs pulse once.<br>4. At "two friends are joined" the line C-D is drawn as a friend line (0.8 s) and the first legend item fades in.<br>5. At "two strangers by" the line A-B is drawn as a stranger line and the second legend item fades in. | 6 people |
| `model` | Six people make fifteen pairs, combinations of six taken two at a time: fifteen lines. Three pairwise friends are a triangle with all sides orange; three pairwise strangers, a triangle with all sides blue. Two orange sides and one blue give neither. The claim is: however the fifteen lines are coloured, some triangle has one colour. | 1. At "Six people make fifteen pairs" the sentence in RP fades; the other 13 lines are drawn in the unknown style one after another (2.5 s) while a counter in RP runs from 2 to 15; at "combinations of six taken two at a time" `\binom{6}{2}=\frac{6\cdot 5}{2}=15` (MathTex 40, RP top, y 2.2).<br>2. At "Three pairwise friends" all 15 lines take the colours of S1 (1.2 s), then triangle A-E-P gets its fill; RP row 1: a small orange triangle and 'three pairwise friends' (Text 24).<br>3. At "three pairwise strangers" triangle A-B-C gets its BLUE fill; RP row 2: a small blue dashed triangle and 'three pairwise strangers'.<br>4. At "Two orange sides and one blue" an INK outline runs round triangle A-B-P (1 s, held 1.5 s, removed); RP row 3: a small triangle with two orange sides and one blue, and 'neither' in MUTED.<br>5. At "The claim is" the three rows dim and a framed line appears under them: '15 lines, 2 colours: some triangle in one colour' (Text 26); at "some triangle has one colour" the fills of A-E-P and A-B-C pulse on G. | C(6,2) = 15; S1: one-colour triangles A-E-P (friends) and A-B-C (strangers); A-B-P has two friend sides and one stranger side |
| `small` | Is that obvious? Try fewer people. With three it is easy to avoid such a triangle: two sides orange, one blue. With four too: the square orange, its diagonals blue. Even with five: the pentagon orange, the star inside it blue. Any three of the five include two neighbours, an orange line, and two non-neighbours, a blue line. | 1. G, the fills and RP fade (LG stays). At "Try fewer people" three sets of discs appear across the frame: 3 people at (-4.7, -0.2), radius 0.95; 4 people at (-1.0, -0.2), radius 1.05; 5 people at (3.6, -0.2), radius 1.55; under each '3', '4', '5 people' (Text 24, y -2.3).<br>2. At "With three it is easy" the three discs of the first picture pulse; at "two sides orange, one blue" two friend lines and one stranger line are drawn one by one; a BLUE check under the picture.<br>3. At "With four too" the four sides are drawn as friend lines, then the two diagonals as stranger lines; check.<br>4. At "Even with five" the five sides are drawn as friend lines along the cycle (1.2 s), then the five diagonals as stranger lines in one star stroke (1.2 s).<br>5. At "Any three of the five" the corners A, B, D get INK rings; at "two neighbours" the side A-B pulses; at "two non-neighbours" the diagonal A-D pulses; then the rings jump to A, C, D and side C-D and diagonal A-C pulse (1.2 s); check under the picture. | pictures without a one-colour triangle for 3, 4 and 5 people (not shown: 6 of 8, 18 of 64 and 12 of 1024 colourings avoid one) |
| `sixth` | Now a sixth person walks in; call this person P. P needs a line to each of the five, and we try to stay safe. Friends with A and C: fine, A and C are strangers. Strangers with D and E: fine, D and E are friends. One line is left, to B. Orange? Then P, A and B are three friends. Blue? Then P, B and D are three strangers. The fifteenth line has no colour left. | 1. The 3- and 4-person pictures fade; the 5-person picture moves and grows into G's pentagon (1.2 s) and the letters A to E appear; at "a sixth person walks in" P pops in at the centre with the marker and a soft wiggle; at "P needs a line to each of the five" five lines from P appear one by one in the unknown style (1.5 s).<br>2. At "Friends with A and C" P-A and P-C become friend lines; at "A and C are strangers" the diagonal A-C pulses.<br>3. At "Strangers with D and E" P-D and P-E become stranger lines; at "D and E are friends" the side D-E pulses.<br>4. At "One line is left" the line P-B, still unknown, gets a '?' on a plate at its middle; RP: '14 of 15 lines' (Text 26).<br>5. At "Orange?" P-B becomes a friend line and triangle P-A-B gets its fill; RP: 'P, A, B: three friends' with a RED cross.<br>6. At "Blue?" P-B becomes a stranger line and the fill jumps to triangle P-B-D; RP: 'P, B, D: three strangers' with a RED cross.<br>7. At "The fifteenth line has no colour left" P-B goes back to unknown, the fill goes, the '?' wiggles. | 14 lines without a one-colour triangle; the 15th closes P-A-B (orange) or P-B-D (blue) |
| `too_many` | Were we just unlucky? There are two to the fifteenth power pictures, thirty-two thousand seven hundred and sixty-eight. Trying them all by hand is hopeless, and would not tell us why. We need one argument for all of them at once. | 1. RP clears. From the first words G flickers through random colourings of all 15 lines (seed 509; about 30 pictures until step 4, from 0.6 s each down to 0.3 s); in each one a one-colour triangle gets its fill.<br>2. At "two to the fifteenth power" RP: `2\cdot 2\cdots 2` with a brace '15 lines', then `2^{15}`; at "thirty-two thousand" `=32\,768` (MathTex 46).<br>3. At "Trying them all by hand is hopeless" a counter 'picture' `k` 'of' `32\,768` under the formula runs with the flicker.<br>4. At "We need one argument" the flicker stops and all lines go to the unknown style (1 s); RP: 'one argument for all 32 768' (Text 26, ORANGE). | 2^15 = 32 768 |
| `pigeon_ask` | So take any picture and any person in it; call this person P again. P has five lines, each orange or blue. What is certain about them? First option: at least three are orange. Second: at least three have the same colour, but we do not know which. Third: exactly three have one colour and two the other. Pause the video and try. | 1. RP clears; every line of G is in the unknown style. At "any person in it" the marker hops A, D, P (0.4 s each) and stays on P.<br>2. At "P has five lines" P's five lines turn INK, stroke 5; a `5` on a plate beside P.<br>3. At "First option" the predict card fades in in RP (centre (3.45, -0.2); options in Text 24 and short, so that G with P's five lines stays in view while the student thinks): question 'What is certain about P's five lines?' and option a) 'at least 3 are orange'; at "Second" option b) 'at least 3 have the same colour'; at "Third" option c) 'exactly 3 and 2'; at "Pause the video and try" the pause sign of the card pulses.<br>4. After the clip: the ring, 6 s, under the card. | 5 lines |
| `pigeon_answer` | The second. The five lines fall into two groups, orange and blue. If each group had at most two lines, there would be at most four, but there are five. So some group has at least three: this is Dirichlet's principle. Here are all the ways to split five. Every time one colour has three or more. The first option forgets that the big group may be blue. The third forgets four and one, and five and zero. | 1. The right-answer mark on option b.<br>2. At "The five lines fall into two groups" the card fades; RP: two frames, one ORANGE and one BLUE (2.2 x 1.4 each, y 1.6).<br>3. At "If each group had at most two lines" five short INK tokens fly over from P's lines: two into each frame, the fifth hovers between them; at "at most four" `2+2=4<5` (MathTex 40) under the frames; at "So some group has at least three" the fifth token drops into the orange frame, which thickens, with a tag `\geq 3`.<br>4. At "this is Dirichlet's principle" the name (Text 28, ORANGE) and `\lceil 5/2\rceil=3` under it.<br>5. At "Here are all the ways to split five" the frames go; a row of six small stars (a dot with five spokes, spoke 0.38) across RP at y -0.9, 1.05 apart: 5+0, 4+1, 3+2, 2+3, 1+4, 0+5 friend and stranger spokes, the split under each (MathTex 28); they appear one by one (0.45 s each); at "Every time one colour has three or more" the bigger group of each star thickens, star after star.<br>6. At "The first option forgets" the three stars whose bigger group is blue get a BLUE Circumscribe.<br>7. At "The third forgets" the stars 4+1 and 5+0 wiggle. | 2 + 2 = 4 < 5; ceil(5/2) = 3; the six splits, bigger group 5, 4, 3, 3, 4, 5 |
| `trio` | Suppose the big group is orange: P has at least three friends. Name three of them A, B and C. The other two people will not matter. Everything now depends on the three lines between A, B and C. | 1. The row of stars fades. At "the big group is orange" P-A, P-B, P-C become friend lines one by one.<br>2. At "Name three of them" the discs A, B, C get ORANGE rings.<br>3. At "The other two people will not matter" D, E and the seven lines that touch them go to off.<br>4. At "the three lines between" A-B, B-C, C-A turn INK, stroke 5, each with a '?' on a plate. | 3 friends of P; 3 lines between them |
| `cases_ask` | These three lines can be coloured in eight ways. In how many of them is there a one-colour triangle among P, A, B and C: in two, in seven, or in all eight? Pause the video and try. | 1. At "eight ways" RP: `2\cdot 2\cdot 2=8` (MathTex 40, y 2.3).<br>2. At "In how many of them" the predict card in RP (centre (3.45, -0.3)): question 'In how many of the 8 is there a one-colour triangle among P, A, B, C?' (two lines); the options appear as they are read: `2` at "in two", `7` at "in seven", `8` at "in all eight"; at "Pause the video and try" the pause sign pulses.<br>3. After the clip: the ring, 6 s. | 2^3 = 8 |
| `cases_answer` | In all eight. If the line between A and B is orange, then with the two orange lines from P it closes an orange triangle: P, A and B are three friends. The same for the other two lines. So one orange line inside is enough: seven colourings out of eight. In the last one all three lines are blue, and then A, B and C themselves are three strangers. Seven misses this last case. Two looks only at the triangle A, B, C and forgets P. | 1. The right-answer mark on `8`.<br>2. At "If the line between A and B is orange" the card fades and on G A-B becomes a friend line; at "the two orange lines from P" P-A and P-B wiggle; at "it closes an orange triangle" triangle P-A-B gets its fill.<br>3. At "The same for the other two lines" A-B goes back to '?'; B-C becomes a friend line with the fill P-B-C (0.8 s) and goes back; then C-A with the fill P-A-C.<br>4. At "seven colourings out of eight" RP: a 2 x 4 grid of small kites (P on top with three friend lines down to A, B, C; each 1.1 x 1.2; x 0.9, 2.5, 4.1, 5.7; y 1.1 and -1.0): the seven with a friend line inside appear one by one (0.35 s each), each with a triangle through P filled ORANGE; a tally `7` under the grid.<br>5. At "In the last one all three lines are blue" the eighth kite appears with a BLUE frame, its inside triangle filled BLUE, and on G A-B, B-C, C-A become stranger lines; at "A, B and C themselves are three strangers" triangle A-B-C gets its fill on G; tally `7+1=8`.<br>6. At "Seven misses this last case" the eighth kite wiggles; at "Two looks only at" the two kites whose inside triangle has one colour get MUTED rings and a `2`. | 7 of the 8 colourings: a friend triangle through P; 1: the stranger triangle A-B-C; the inside triangle alone has one colour in 2 of the 8 |
| `mirror` | And if P's big group is blue? Swap the two colours and the two words: a blue line inside gives three strangers with P, no blue line inside gives three friends. Nothing else can happen, so the claim is proved. | 1. The grid shrinks to two kites, 'a friend line inside' and 'all strangers inside', in a left column of RP (x 1.6) under the heading '3 friends of P'.<br>2. At "Swap the two colours" copies of the two kites slide to a right column (x 5.0) and swap their line kinds (1 s) under the heading '3 strangers of P'; on G the same swap runs on P-A, P-B, P-C and the three inside lines.<br>3. At "a blue line inside" the BLUE fill of the upper right kite wiggles; at "no blue line inside" the ORANGE fill of the lower right kite wiggles.<br>4. At "the claim is proved" a framed line under both columns: 'every picture has a one-colour triangle' with `\blacksquare` in BLUE; Circumscribe. | none new |
| `machine` | Watch the proof on our first picture. Start from P: three orange lines, to A, B and E; the line between A and E is orange, so P, A and E are three friends. Now start from D: three blue lines, to A, E and P. Is any line between these three blue? No. So A, E and P are three friends, and this triangle does not contain D. Any person can be the starting point. | 1. RP clears and G takes the colouring S1 (1 s). At "Start from P" the marker is on P, its friend lines P-A, P-B, P-E thicken and A, B, E get rings.<br>2. At "the line between A and E is orange" A-E wiggles and triangle P-A-E gets its fill; RP line 1: 'from P: P, A, E'.<br>3. At "Now start from D" the fill and rings go; the marker moves to D; its stranger lines D-A, D-E, D-P thicken; rings on A, E, P.<br>4. At "Is any line between these three blue?" A-E, E-P, P-A flash one after another (all friend lines).<br>5. At "So A, E and P are three friends" triangle A-E-P gets its fill; RP line 2: 'from D: A, E, P, without D'.<br>6. At "Any person can be the starting point" the marker hops round all six discs (0.3 s each) and returns to P. | S1 from P: friend lines to A, B, E; A-E friends; triangle P-A-E. From D: stranger lines to A, E, P; no stranger line between them; triangle A-E-P |
| `sweep` | Now a check on the pentagon and the star. The sixth person can choose the five lines in thirty-two ways; watch them all. Each time three lines of one colour end at three corners of the pentagon. If they are orange, two of those corners are neighbours: an orange triangle. If they are blue, two are not neighbours: a blue triangle. Thirty-two out of thirty-two. That is why our last line had no chance. | 1. RP clears; on G the ten lines among A to E take the pentagon-and-star colouring (1 s); at "The sixth person can choose" P's five lines appear in the unknown style, each with a '?'.<br>2. At "thirty-two ways" RP: `2^5=32` (MathTex 44, y 2.2), a counter `0/32` and two tallies with a small orange and a small blue triangle, both at 0.<br>3. At "watch them all" the 32 choices run in Gray-code order (one line changes per step, 0.25 s per step, 8 s): P's lines switch kind, the triangle the proof finds gets its fill, the counter and the tallies run; from "Each time three lines of one colour" on, the three lines of the bigger group are drawn thicker in every picture.<br>4. At "If they are orange" G shows the choice 'friend lines to A, C, D' with rings on A, C, D; at "two of those corners are neighbours" the side C-D wiggles and triangle P-C-D gets its fill.<br>5. At "If they are blue" the choice 'stranger lines to A, B, D' with rings on A, B, D; at "two are not neighbours" the diagonal A-D wiggles and triangle P-A-D gets its fill.<br>6. At "Thirty-two out of thirty-two" RP: `16+16=32` and 'without a triangle: 0' with a BLUE check.<br>7. At "our last line had no chance" G returns to the end of beat `sixth` (P-A, P-C friend lines; P-D, P-E stranger lines; P-B unknown) and the '?' wiggles. | 2^5 = 32 choices; a one-colour triangle through P in all 32: 16 orange, 16 blue; 0 without |
| `why_six` | Where did we use that there are six people? In one place: P has five lines, and five is more than two plus two. With five people P has four lines, and four can split into two and two: the argument stops. And it must stop: the pentagon and the star show that for five people the claim is false. Six is the smallest number for which it is true; it is called a Ramsey number. | 1. RP clears; all lines of G unknown; from the first words the six discs pulse one after another while RP counts up to `6`; the marker on P. At "P has five lines" P's five lines turn INK, stroke 5; RP: `5>2+2` (MathTex 44, y 1.8).<br>2. At "With five people" the disc E and its five lines fade (1 s); of P's four lines two become friend lines (P-A, P-B) and two stranger lines (P-C, P-D); RP: `4=2+2`; at "the argument stops" a RED cross on a small tag `\geq 3` beside it.<br>3. At "the pentagon and the star" RP bottom (y -1.2): a small 5-person picture (radius 1.1) with the pentagon and star and '5 people: no one-colour triangle'.<br>4. At "Six is the smallest number" E and its lines return in the unknown style; `R(3,3)=6` (MathTex 44, BLUE) replaces the two formulas; at "Ramsey number" the words 'Ramsey number' (Text 24, MUTED) under it. | 5 > 2 + 2; 4 = 2 + 2; R(3,3) = 6 |
| `mistakes` | Now find the slip. First: I tried ten colourings, each had such a triangle, so it is proved. What is forgotten? Examples are not a proof: for five people one thousand and twelve of the one thousand and twenty-four colourings have such a triangle, and the claim is still false. Second: A and B are friends, B and C are friends, so all three are friends. Forgotten: the line between A and C may be blue. Third: five lines, so P has three friends. Forgotten: they may be strangers. | 1. G, LG and RP fade; the heading 'Find the slip' (Text 32, ORANGE) at the top left.<br>2. At "I tried ten colourings" line 1 in INK (Text 24, up to 60 characters): 'I tried 10 colourings, each had such a triangle, so it is proved'; at "What is forgotten?" a '?' pulses beside it for 2 s.<br>3. At "Examples are not a proof" the line turns RED and the reason appears under it (Text 24, RED): 'examples are not a proof'; at "one thousand and twelve" to its right `1012`; at "one thousand and twenty-four" 'of' `1024` 'have a triangle'; at "the claim is still false" a small 5-person pentagon and star with `12` 'do not' in BLUE.<br>4. At "Second" line 2: 'A-B friends, B-C friends, so A, B, C are three friends'; beside it a small triangle is built: at "A and B are friends" its first friend side, at "B and C are friends" the second, at "so all three are friends" a '?' on the missing third side; at "the line between A and C may be blue" the third side is drawn as a stranger line, the line of text turns RED, reason: 'the third line may be blue'.<br>5. At "Third" line 3: '5 lines, so P has 3 friends' with a small star 1+4; at "they may be strangers" its four stranger spokes thicken, the line turns RED, reason: 'or 3 strangers'. | 1012 of 1024 colourings of five people have a one-colour triangle; 12 do not |
| `takeaway` | Let us sum up. People are points; every pair is a line in one of two colours. Fix one point: at least three of its five lines have the same colour. Look inside those three: a line of that colour closes a triangle with our point; if there is none, the three form a triangle of the other colour. Six is the smallest number for which this always works. | The takeaway card, centred at y -0.2; each row appears when it is named.<br>1. At "People are points" row 1: a friend and a stranger sample line, 'people are points, a pair is a line in one of two colours'.<br>2. At "Fix one point" row 2: a small star 3+2 with the three thick, `5` 'lines:' `\geq 3` 'in one colour (Dirichlet's principle)'.<br>3. At "Look inside those three" row 3 opens with a small star whose three thick ends are ringed; at "a line of that colour closes a triangle" the first small kite with 'a line of that colour inside: a triangle with the point'; at "if there is none" the second kite with 'none: the three form a triangle of the other colour'.<br>4. At "Six is the smallest number" row 4: a small pentagon and star, 'with 5 it fails;' `R(3,3)=6`. | 5 lines, at least 3; R(3,3) = 6 |
| `final_ask` | And the final task. Seventeen scientists write letters to each other, and every pair discusses exactly one of three topics. Prove that some three of them all discuss the same topic. Start as before, with one scientist, who writes to sixteen others. At least how many of them share one topic with him: five, six or eight? Pause the video and try. | 1. The card fades. At "Seventeen scientists" 17 small discs (radius 0.16) appear on a circle of radius 2.5 round (-3.6, -0.4) (1.5 s) and RP top shows '17 scientists' (Text 24); at "write letters to each other" thin MUTED lines flash between several pairs of discs; at "exactly one of three topics" three sample lines between discs in the three kinds (topic 1 ORANGE solid, topic 2 BLUE dashed, topic 3 INK dotted) and the RP line 'each pair: one of 3 topics'; at "Prove that some three" the RP line 'prove: some three all share one topic' and a small one-kind triangle beside it.<br>2. At "with one scientist" the leftmost disc grows and gets the marker; the other 16 slide into an arc to its right (radius 2.7 round it, from -70 to 70 degrees); 16 lines from it in the unknown style; `16` beside the arc.<br>3. At "At least how many" the predict card in RP (centre (3.45, -0.9)): question 'At least how many share one topic with him?'; at "five, six or eight" the options `5`, `6`, `8`; at "Pause the video and try" the pause sign pulses.<br>4. After the clip: the ring, 6 s. | 17 scientists, 16 others, 3 topics |
| `final_answer` | Six. If each topic had at most five people, that would be fifteen at most, and there are sixteen. Five rounds sixteen thirds down; eight divides by two, as if there were two topics. So six people share one topic with him, say the first. If two of the six discuss the first topic with each other, they and our scientist are the three we need. If not, the six use only the other two topics: six people, two kinds of lines. That is today's theorem. This problem was set at the International Mathematical Olympiad in nineteen sixty-four. | 1. The right-answer mark on `6`.<br>2. At "If each topic had at most five" the card fades; RP top: `5+5+5=15` (MathTex 40, y 2.2); at "and there are sixteen" `<16` joins it and the 16 lines take their kinds in three blocks from the top: 6 of topic 1, 5 of topic 2, 5 of topic 3, with `6`, `5`, `5` beside the blocks.<br>3. At "Five rounds sixteen thirds down" `\lfloor 16/3\rfloor=5` appears in MUTED and turns RED; at "eight divides by two" `16/2=8` likewise; both fade with the first formula.<br>4. At "So six people share one topic" the ten other discs and their lines go to off; the six topic-1 discs move to a hexagon (centre (1.4, -0.5), radius 1.5), their ORANGE lines stretching from the chosen scientist.<br>5. At "If two of the six discuss the first topic" one side of the hexagon is drawn ORANGE; at "they and our scientist are the three we need" the triangle with the chosen scientist gets an ORANGE fill and a BLUE check.<br>6. At "If not" that side goes and all 15 lines among the six are drawn in the kinds of topics 2 and 3 (the pattern of S1); at "six people, two kinds of lines" the words '6 people, 2 kinds of lines' (Text 24) under the hexagon.<br>7. At "That is today's theorem" a frame round the hexagon with the words 'today's theorem' at its right (x 4.9); a one-kind triangle of the pattern gets its fill.<br>8. At "International Mathematical Olympiad" the bottom caption 'International Mathematical Olympiad, 1964' (Text 24, MUTED); everything stays; wait 3 s (the closing frame). | 5 + 5 + 5 = 15 < 16; at least 6 (16 = 6 + 5 + 5); floor(16/3) = 5; 16/2 = 8; 1964 |

### 4.4 Predict cards

| card | where | question | options | right | why the others are wrong (said in the answer beat) |
|------|-------|----------|---------|-------|-----------------------------------------------------|
| `pigeon` | RP, beside G with P's five lines lit | What is certain about P's five lines? | a) at least 3 are orange; b) at least 3 have the same colour (the voice adds: we do not know which); c) exactly 3 of one colour and 2 of the other | b | a) the bigger group may be the blue one (3 of the 6 splits); c) the splits 4+1 and 5+0 exist |
| `cases` | RP, beside G | The 3 lines between A, B, C can be coloured in 8 ways. In how many is there a one-colour triangle among P, A, B, C? | 2; 7; 8 | 8 | 7 finds the orange triangles through P and thinks "all blue inside" escapes; 2 looks only at the triangle A, B, C (all orange or all blue) and forgets P |
| `final` | RP | One scientist writes to 16 others on 3 topics. At least how many of them share one topic with him? | 5; 6; 8 | 6 | 5 rounds 16/3 down (3 x 5 = 15 < 16); 8 divides by two as in the main problem |

The site's page asks two predict questions on this problem: "at least how many of the five are in the same relation
with P: 2, 3, 4" and "with the pentagon and star on A to E, can P's five lines be coloured without a one-colour
triangle". The card `pigeon` stands at the same step as the first but asks what the principle does and does not say
(which colour, "at least" against "exactly"), so the two do not repeat each other. The site's second question is not
asked again: the video shows it, first as the failed attempt (`sixth`), then as the sweep of all 32 choices.

### 4.5 The final task

**Statement (on screen and aloud):** 17 scientists write letters to each other; every pair discusses exactly one of
three topics. Prove that some three of them all discuss the same topic. (International Mathematical Olympiad 1964,
problem 4; checked on the AoPS wiki.)

**Card:** the first step as a number: of the 16 others, at least how many share one topic with the chosen scientist:
5, 6 or 8.

**Solution on screen** (beat `final_answer`): 16 lines in three kinds; if each kind had at most 5 there would be at
most 15, so one kind has at least 6 (16 = 6 + 5 + 5 is the tightest split). Take six people joined to him by
topic 1. Either two of them discuss topic 1 with each other: a triangle of topic 1 with him. Or none do: then the
six use only topics 2 and 3, which is six people with two kinds of lines, and the theorem of the video gives three
with one topic. Not said in the video: 17 is exact (a colouring of 16 people without such a triangle exists; the
check script builds one).

**Why this task and not "why exactly 6"** (the idea in the brief): see "Ideas from the brief" at the end.

### 4.6 Find the slip

| line on screen | what it forgot |
|----------------|----------------|
| I tried 10 colourings, each had such a triangle, so it is proved | examples are not a proof: for 5 people 1012 of the 1024 colourings have such a triangle, and the claim is false there (12 colourings avoid it, all of them a pentagon with a star) |
| A-B friends, B-C friends, so A, B, C are three friends | the third line A-C may be blue; "mutual" needs all three lines |
| 5 lines, so P has 3 friends | the three may be strangers; then the two colours swap roles |

Slips met earlier, at the place where they happen: "colour the three inside lines blue" (card `cases`, option 7),
"exactly three" (card `pigeon`, option c), "the same proof works for five people" (`why_six`).

### 4.7 Takeaway card

1. People are points; a pair is a line in one of two colours.
2. One point, 5 lines, 2 colours: at least 3 lines in one colour (Dirichlet's principle).
3. Look inside those three: a line of that colour gives a triangle with the point; none gives a triangle of the
   other colour among the three.
4. With 5 people it fails (pentagon and star); 6 is the smallest number: R(3,3) = 6.

### 4.8 Length budget and layout risks

<!-- budget:v4 -->
| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 320 | 27 |
| `model` | 333 | 29 |
| `small` | 325 | 28 |
| `sixth` | 360 | 31 |
| `too_many` | 229 | 20 |
| `pigeon_ask` | 327 | 28 |
| `pigeon_answer` | 402 | 34 |
| `trio` | 193 | 17 |
| `cases_ask` | 180 | 15 |
| `cases_answer` | 429 | 37 |
| `mirror` | 208 | 18 |
| `machine` | 357 | 31 |
| `sweep` | 401 | 34 |
| `why_six` | 372 | 32 |
| `mistakes` | 478 | 41 |
| `takeaway` | 349 | 30 |
| `final_ask` | 345 | 30 |
| `final_answer` | 533 | 46 |
| total | 6141 | 526 |

Planned range for this video: 5800-6200 English characters (ratio 1.0, finding F3). Voice about 8.8 min; with three
rings (18 s), the pads after 18 beats (6 s) and the closing hold the video is about 9.2 min. This is above the
brief's 5200-5800. **Cut order** if the owner wants the brief's budget or the Armenian comes out longer: `machine`
(-357; the hop of the marker in `pigeon_ask` and the eighth kite then carry M4), the third slip (-77), `too_many`
merged into the first sentence of `pigeon_ask` (about -150).

**Layout risks:**

- The centre of G is crowded: five lines meet at P and the star's diagonals pass 0.38 units from P's disc. Lines
  must stop at the disc borders, and a fill must sit behind the lines.
- A dashed and a solid line cannot be morphed into each other (a `Transform` between `Line` and `DashedLine` looks
  garbled): every line of G holds both versions and switches their stroke opacity (never `set_opacity`, which fills
  shapes; `_learnings/2026-11-28-1015`). This matters most in `sweep` (32 steps of 0.25 s) and `too_many`.
- The card `pigeon` has text options and must fit RP (6.5 wide) so that G stays in view: options in Text 24, each
  under about 33 Armenian characters (5.5 units); the full wording is in the voice. The question of the card `cases`
  goes on two lines.
- `cases_answer`: eight kites of 1.1 x 1.2 in RP with a tally under them; the vertical budget is 2 x 1.2 + gap 0.9 +
  tally 0.5 = 3.8 of the 5.8 available. The discs of a kite are dots without letters; P is told apart by its place
  on top and an INK dot.
- `pigeon_answer`: six stars at 1.05 apart are 6.0 wide in a 6.5 panel; the labels under them at MathTex 28.
- `mistakes`: three sentences as lines of text; in Armenian they will be near the 60-character limit of a size-24
  line. Reasons go under the lines, small pictures to the right of x = 3.
- `final_answer`: 16 lines of three kinds meet at one disc; INK dotted against BLUE dashed needs clearly different
  dash lengths (0.05 against 0.2). The six ORANGE lines to the hexagon are long (from x -6.1 to about 1); the
  formulas of step 2 must be gone before the hexagon forms.
- Letters said aloud (A, B, C, D, E, P) are many in `sixth`, `cases_answer` and `machine`; see Q13.

### 4.9 New helpers (in `animations/scenes/_discrete.py`)

- `PeopleGraph(names, points, disc=0.28)`: a complete graph on named discs. `line(u, v)` is a holder with a solid, a
  dashed and a dotted version between the two disc borders; `set_kind(u, v, kind)` returns the animation that switches
  to `'friend'`, `'stranger'`, `'third'`, `'unknown'` or `'off'` by stroke opacity, colour and width;
  `colour(mapping)` does it for many lines in one `play`; `fill(u, v, w)` returns the triangle polygon in the colour
  of its sides (opacity 0.25, z-index under the lines); `mark(u)` and `ring(u)`; `p(u)` follows moves and scaling (as
  `Grid.p`). `swap()` returns the animation that exchanges friend and stranger lines (beat `mirror`).
- `pentagon_points(centre, radius)`: A to E at 90, 162, 234, 306, 18 degrees and P at the centre, as the site's
  widget.
- `mini_graph(n, colouring, radius)`, `mini_star(friends, strangers)`, `mini_kite(ab, bc, ca, first='friend')`: small
  pictures without letters for `small`, `pigeon_answer`, `cases_answer`, `mirror`, `mistakes`, `takeaway`.
- `legend()`: the two sample lines with their words.
- Pure functions, shared with the check script's logic: `one_colour_triangles(n, colouring)`, `pentagon_star()`,
  `proof_triangle(colouring, person)` (the bigger group, three of its ends, the line inside or none: the triangle the
  video shows), `gray_code(5)`. The scene computes every fill from these, nothing is typed by hand.
- `tally(icon, value)`: a small icon with a number that the scene updates in the sweep (a new `MathTex` per value;
  32 values at most, so no `always_redraw`).

---

## Video 5: binary strings and two zeros in a row

### 5.1 Goal and misconceptions

**After the video the student can:** see why "contains the block at least once" is counted through the opposite;
build the strings that avoid the block one symbol at a time and read a recurrence off that growth; state it in the
site's form (split by the last symbol); fill the table from hand-counted first values; check the result by a second
method; and set up a recurrence for a new rule (the final task).

**Misconceptions the video confronts:**

| # | misconception | where |
|---|---------------|-------|
| N1 | choose a place for the block and fill the rest freely: 9 x 2^8 = 2304 | `naive` (more than all 1024 strings), slip 1 |
| N2 | a pattern seen in a few numbers is a reason (2, 3, 5, 8, so 12 or 13) | card `pattern` |
| N3 | every string can be extended by either symbol, so the count doubles | card `pattern` (option 16), the red stubs of the tree |
| N4 | the strings that end in 0 are as many as f(n-1), or half of all | card `rule` |
| N5 | the first values are the "usual" Fibonacci numbers 1, 2 (or the table stops one step early) | `table` (by hand: 2 and 3), slip 3 |
| N6 | 144 is the answer (the subtraction is forgotten) | `table`, slip 2 |

### 5.2 Working title (draft for the style guide)

«Տողեր առանց երկու հարևան զրոյի» (30 characters; "Strings without two neighbouring zeros"). Lint: 0 errors. It names
what the video counts and fits both wordings of the problem (finding F1). Alternative: «Երկու հարևան զրո՝ հաշվենք
հակառակը» (34 characters; "Two neighbouring zeros: let us count the opposite"). Drafts for the style guide (Q15).

### 5.3 Beats

Screen layout used in the table:

- A **string** is a row of MathTex digits at equal spacing (0.21 at size 30); its last symbol is BLUE if it is 1 and
  ORANGE if it is 0, the other symbols are INK. A **pair frame** is an ORANGE rounded frame round two neighbouring
  zeros.
- **TR**, the tree of good strings, grows from left to right from a start dot at x = -6.7: column n holds the good
  strings of length n at x = -6.1, -5.05, -3.75, -2.2, -0.35 (n = 1 to 5), in the site's order (0 before 1) from
  top to bottom. There are 13 leaf rows 0.44 apart, from y 2.45 down to -2.83; a parent sits at the mean height of
  its children, so nothing moves when a column is added. Above column n stands its length n (MUTED, y 2.95), under
  it `f(n)=...` (MathTex 30, BLUE, y -3.4). A branch for 'add a 1' is a thin BLUE line, for 'add a 0' a thin ORANGE
  line; a **stub** is a short RED line (0.35) ending in a RED cross: the forbidden second zero.
- **RP**, the right panel: x from 1.2 to 6.8 while the tree has five columns, from -1.0 while it has four.
- A phrase in straight double quotes is an anchor; on-screen words are in English in single quotes.

<!-- beats:v5 -->
| key | narration (English, complete) | animation | numbers shown |
|-----|-------------------------------|-----------|---------------|
| `hook` | Here is the problem. A binary string is a row of zeros and ones. How many binary strings of length ten contain two zeros in a row? This string has such a pair, this one has two, and this one has none. In all there are two to the tenth power strings, one thousand and twenty-four, since each of the ten places holds a zero or a one. | 1. From the first words the site's sentence stands under the title (Text 24, two lines, y 2.3 to 3.05).<br>2. At "A binary string is a row of zeros and ones" a row of ten cells (0.55 wide) centred at (-1.5, 1.2) fills with 1011001110 symbol by symbol (1.2 s); at "of length ten" the place numbers 1 to 10 appear under the cells; at "contain two zeros in a row" a sample block `00` in an ORANGE frame appears above the row.<br>3. At "This string has such a pair" the frame drops onto symbols 5 and 6.<br>4. At "this one has two" a second row at y 0.2: 1001110010, with pair frames on symbols 2-3 and 7-8.<br>5. At "this one has none" a third row at y -0.8: 0101101011, with a BLUE check beside it.<br>6. At "two to the tenth power" `2^{10}` (MathTex 44, y -2.3); at "one thousand and twenty-four" `=1024`; at "each of the ten places" a small `2` replaces each place number under the first row, one by one. | 1011001110: one pair; 1001110010: two; 0101101011: none; 2^10 = 1024 |
| `naive` | A first idea: choose where the pair of zeros stands. It can start at any of nine places, and the other eight places are free: two to the eighth power, two hundred and fifty-six ways. Nine times that is two thousand three hundred and four. But there are only one thousand and twenty-four strings! What went wrong? A string with several pairs was counted several times: the string of ten zeros, nine times. | 1. Rows 2 and 3 and the frames fade; row 1 becomes a row of ten empty cells at y 1.3 with a two-cell ORANGE block `00` on cells 1-2 and a MUTED `?` in the other eight.<br>2. At "any of nine places" the block slides cell by cell to cells 9-10 (nine positions, 0.3 s each) while a counter above it runs from 1 to 9.<br>3. At "the other eight places are free" the eight `?` pulse; at "two to the eighth power" `2^8` (MathTex 36) at the right of the row; at "two hundred and fifty-six" `=256`.<br>4. At "Nine times that" `9\cdot 256=2304` (MathTex 46, y -0.2).<br>5. At "But there are only" `2304>1024`: the 2304 turns RED with a soft wiggle; 'all strings: 1024' in MUTED; at "What went wrong?" a '?' beside the 2304.<br>6. At "A string with several pairs" the string 1001110010 of the hook returns at y -1.5 with its two pair frames and the words 'counted 2 times' in RED; at "the string of ten zeros" a row of ten zeros replaces it and a pair frame slides over its nine positions (0.3 s each) with a RED tally from 1 up; at "nine times" the tally stands at 9 with the words 'counted 9 times'. | 9 places; 2^8 = 256; 9 x 256 = 2304 > 1024; 1001110010 is counted 2 times, 0000000000 9 times |
| `complement` | It is easier to count the opposite. Call a string good if it has no two zeros in a row, and let f of n be the number of good strings of length n. Check on length three: of the eight strings five are good, and the other three, zero zero zero, zero zero one and one zero zero, contain a pair. Eight minus five is three. For our problem the answer is two to the tenth power minus f of ten, so all we need is f of ten. | 1. Everything but the title fades. At "count the opposite" a bar (10 wide, 0.6 high, y 2.0) with `2^{10}=1024` above it; a divider splits it into a BLUE part 'no pair' and an ORANGE part 'contain a pair' (not to scale yet).<br>2. At "Call a string good" under the BLUE part: 'good string: no two zeros in a row' (Text 26, BLUE); at "let f of n be" the line `f(n)` 'is the number of good strings of length' `n` (y 0.9).<br>3. At "Check on length three" the eight strings of length three in one row (MathTex 38, y -0.4, 1.5 apart): 000, 001, 010, 011, 100, 101, 110, 111.<br>4. At "five are good" 010, 011, 101, 110, 111 turn BLUE; `f(3)=5` at the right.<br>5. At "zero zero zero" pair frames appear on 000 (two frames, one after the other), then on 001 and 100 as each is read.<br>6. At "Eight minus five is three" `8-5=3` (MathTex 40, y -1.6) with a BLUE check.<br>7. At "two to the tenth power minus f of ten" `2^{10}-f(10)` in a box (MathTex 44, y -2.7); the label of the BLUE part of the bar becomes `f(10)=?`. | length three: 8 strings, 5 good, 3 with a pair (000, 001, 100); 8 - 5 = 3; answer = 2^10 - f(10) |
| `tree` | Let us build good strings one symbol at a time, left to right. Length one: zero and one. Now add a symbol at the end. After a one we may write either symbol. After a zero, only a one: a second zero would make the forbidden pair. So there are three good strings of length two and five of length three. Every good string appears in this tree exactly once: its own symbols say which branches to take. | 1. The row of strings and the formulas fade; the boxed `2^{10}-f(10)` shrinks to the top right corner (MathTex 30, MUTED) and stays there as the goal. At "one symbol at a time" the start dot appears with the lengths `1` to `5` in MUTED above the places of the five columns (y 2.95). At "Length one" column 1 of TR: `0` and `1`, each on a branch from the start dot; `f(1)=2` under the column.<br>2. At "After a one we may write either symbol" from `1` an ORANGE branch to `10` and a BLUE branch to `11`.<br>3. At "After a zero, only a one" from `0` a BLUE branch to `01`; at "a second zero would make the forbidden pair" a stub from `0` with a small RED `00`; at "three good strings of length two" `f(2)=3` and column 2 pulses.<br>4. At "five of length three" column 3 grows: the BLUE branches first (011, 101, 111), then the ORANGE ones (010, 110), and a stub from `10`; `f(3)=5`.<br>5. At "Every good string appears in this tree exactly once" all ten strings of the tree pulse once; at "its own symbols say which branches to take" the path from the start dot through 1 and 10 to 101 is traced with a thick INK copy of its branches (1.5 s) and 101 gets a frame. | columns 0, 1; 01, 10, 11; 010, 011, 101, 110, 111; f(1) = 2, f(2) = 3, f(3) = 5 |
| `pattern_ask` | One more step gives eight strings of length four. Two, three, five, eight. How many good strings of length five are there: twelve, thirteen or sixteen? Pause the video and try. | 1. The traced path fades. At "One more step" column 4 grows: BLUE branches to 0101, 0111, 1011, 1101, 1111, ORANGE branches to 0110, 1010, 1110, stubs from 010 and 110; `f(4)=8`.<br>2. At "Two, three, five, eight" the four counts under the columns pulse in turn and a `?` appears where the count of column 5 will stand.<br>3. At "How many good strings of length five" the predict card in RP (centre (3.3, 0.2)): question 'How many good strings of length 5?'; at "twelve, thirteen or sixteen" the options `12`, `13`, `16`; at "Pause the video and try" the pause sign pulses.<br>4. After the clip: the ring, 6 s. | column 4: 0101, 0110, 0111, 1010, 1011, 1101, 1110, 1111; f(4) = 8 |
| `pattern_answer` | Thirteen. Watch length five grow out of length four. Each of the eight strings may get a one at the end: eight new strings. A zero may be added only after a one. And how many of the eight end in a one? Exactly the five strings of length three with a one added. So five more: eight plus five, thirteen. Sixteen adds a zero everywhere and creates forbidden pairs. Twelve continues the differences one, two, three with a four: a pattern guessed from four numbers, with no reason behind it. | 1. The right-answer mark on `13`.<br>2. At "Each of the eight strings may get a one" the card fades; from all eight strings of column 4 BLUE branches grow to eight new strings in column 5 (2 s); at "eight new strings" RP: `8` (MathTex 44, BLUE, at (4.2, 1.8)).<br>3. At "A zero may be added only after a one" the three strings of column 4 that end in 0 get stubs; at "how many of the eight end in a one" the five that end in 1 get frames.<br>4. At "Exactly the five strings of length three" the five BLUE branches from column 3 to column 4 thicken and the five strings of column 3 get frames; RP: `5=f(3)`.<br>5. At "So five more" each of the five framed strings of column 4 gets an ORANGE branch to a new string; RP: `+5` in ORANGE; at "eight plus five, thirteen" RP: `f(5)=8+5=13`, under it `f(5)=f(4)+f(3)`; the count under column 5.<br>6. At "Sixteen adds a zero everywhere" RP: `2\cdot 8=16` in RED; the three stubs of column 4 wiggle.<br>7. At "Twelve continues the differences" RP: `2,\ 3,\ 5,\ 8`; at "one, two, three" `+1`, `+2`, `+3` between the numbers; at "a pattern guessed from four numbers" a RED `+4\to 12`. | length 5: 8 strings end in 1, 5 end in 0, 13 in all; of the 8 strings of length 4, 5 end in 1 and 3 in 0; 16 = 2 x 8; 12 = 8 + 4 |
| `rule_ask` | Now for any length. Take the good strings of length n that end in a zero. How many are there: as many as good strings of length n minus one, as many as good strings of length n minus two, or half of all good strings of length n? Pause the video and try. | 1. RP clears and TR dims to 0.35. At "Take the good strings of length n" RP top (y 2.0): a long MUTED frame with the words 'n symbols' whose last cell holds an ORANGE `0`.<br>2. At "How many are there" the predict card in RP (centre (3.9, -0.6)): question 'How many good strings of length n end in 0?'; the options appear as they are read: `f(n-1)` at "as many as good strings of length n minus one", `f(n-2)` at "as many as good strings of length n minus two", `f(n)/2` at "or half of all good strings"; at "Pause the video and try" the pause sign pulses.<br>3. After the clip: the ring, 6 s. | none |
| `rule_answer` | As many as good strings of length n minus two. Before the last zero there must be a one, so the string ends in one, zero, and before these two symbols stands any good string of length n minus two. The first option forgets the forced one. Half is wrong: of the eight strings of length four, five end in a one and three in a zero. And a string that ends in a one has before it any good string of length n minus one. Every good string is of exactly one of the two kinds, so f of n is f of n minus one plus f of n minus two. | 1. The right-answer mark on `f(n-2)`.<br>2. At "Before the last zero there must be a one" the card and TR fade; in the middle, row B (y -0.2): the cell `0` in ORANGE at the right end; a cell `1` in BLUE drops in before it while a RED ghost `0` bounces off the same place; at "so the string ends in one, zero" one frame goes round the two cells.<br>3. At "any good string of length n minus two" a block with a BLUE frame (3.4 wide) with the words 'good string, length' `n-2` joins on the left; `f(n-2)` at the right of the row; at "The first option forgets the forced one" the BLUE cell `1` wiggles.<br>4. At "Half is wrong" at the right edge (x 5.4, y 1.9): the strings of column 4 in two groups, five that end in 1 and three that end in 0; at "five end in a one and three in a zero" `5` and `3` under the groups; it fades after 4 s.<br>5. At "a string that ends in a one" row A above (y 1.2) starts with a BLUE cell `1`; at "any good string of length n minus one" a block (4.2 wide) with 'good string, length' `n-1` joins on its left and `f(n-1)` appears at the right.<br>6. At "exactly one of the two kinds" a brace joins the two rows on the left: 'every good string of length' `n`.<br>7. At "f of n is" `f(n)=f(n-1)+f(n-2)` in a box (MathTex 46, y -1.9) with `n\geq 3` in MUTED. | length 4: 5 end in 1, 3 end in 0; f(n) = f(n-1) + f(n-2) |
| `table` | The first two values we counted by hand: two and three. The rest is addition: five, eight, thirteen, twenty-one, thirty-four, fifty-five, eighty-nine, one hundred and forty-four. These are the Fibonacci numbers; the counting found them by itself. So f of ten is one hundred and forty-four, and the answer is one thousand and twenty-four minus one hundred and forty-four: eight hundred and eighty. | 1. The two rows shrink away and the boxed rule moves up to y 2.4. A table at y 0.9: a row `n` with 1 to 10 and a row `f(n)`, cells 1.05 wide; at "two and three" `2` and `3` appear in BLUE with a small tag 'by hand'.<br>2. At "The rest is addition" two short arcs run from `2` and `3` into the next cell; then each value appears as it is read, with its two arcs (they fade after 0.6 s): 5, 8, 13 at "five, eight, thirteen"; 21, 34 at "twenty-one, thirty-four"; 55, 89 at "fifty-five, eighty-nine"; 144 at "one hundred and forty-four".<br>3. At "These are the Fibonacci numbers" the words 'Fibonacci numbers' (Text 24, MUTED) under the table.<br>4. At "f of ten is" the cell 144 gets a BLUE frame.<br>5. At "the answer is" the bar of beat `complement` returns at y -1.7, now to scale: 1.41 units BLUE with `144` and 'no pair', 8.59 units ORANGE with 'contain a pair'; at "one thousand and twenty-four minus" `1024-144` (MathTex 48, y -2.9); at "eight hundred and eighty" `=880` in a box, and `880` on the ORANGE part of the bar. | f = 2, 3, 5, 8, 13, 21, 34, 55, 89, 144; 1024 - 144 = 880 |
| `check` | Let us check one hundred and forty-four by another road. Take the good strings with exactly three zeros, so with seven ones. Write the seven ones in a row: around them there are eight gaps, counting the two ends. Each zero needs its own gap, because two zeros may not touch. Three gaps out of eight: combinations of eight taken three at a time, fifty-six. Doing the same for zero to five zeros gives one, ten, thirty-six, fifty-six, thirty-five and six. The sum is one hundred and forty-four again. | 1. From the first words the table and the bar fade while `f(10)=144` moves to the top right; at "by another road" an empty box with a `?` appears beside it, joined to it by an equals sign. At "exactly three zeros" on the left 'three' `0` ', seven' `1` (y 2.0).<br>2. At "Write the seven ones in a row" seven BLUE `1`s (MathTex 44, 0.75 apart) from (-5.9, 0.9) to (-1.4, 0.9).<br>3. At "eight gaps" eight ORANGE ticks under the gaps, the two ends included, counted from 1 to 8.<br>4. At "Each zero needs its own gap" three ORANGE `0`s drop into gaps 1, 3 and 6; under the row the string 0110111011 assembles; a RED ghost zero tries a taken gap and bounces off.<br>5. At "Three gaps out of eight" `\binom{8}{3}` (MathTex 44, left, y -1.5); at "fifty-six" `=56`.<br>6. At "Doing the same for zero to five zeros" RP: the heads of six rows (MathTex 32, from y 1.6, 0.6 apart): `k=0:\ \binom{11}{0}`, `k=1:\ \binom{10}{1}`, `k=2:\ \binom{9}{2}`, `k=3:\ \binom{8}{3}`, `k=4:\ \binom{7}{4}`, `k=5:\ \binom{6}{5}`; the values appear as they are read: `=1` and `=10` at "gives one, ten", `=36` and then `=56` at "thirty-six", `=35` and `=6` at "thirty-five and six"; the row k = 3 has an ORANGE frame.<br>7. At "The sum is" `1+10+36+56+35+6=144` in BLUE with a check (y -2.3); the `?` in the box beside `f(10)=144` becomes `144`. | 3 zeros and 7 ones: 8 gaps, C(8,3) = 56; k zeros: C(11-k, k) = 1, 10, 36, 56, 35, 6; sum 144 |
| `mistakes` | Now find the slip. First answer: two thousand three hundred and four. Forgotten: a string with several pairs is counted several times. Second: one hundred and forty-four. That is the number of strings without a pair; the subtraction is forgotten. Third: nine hundred and thirty-five, one thousand and twenty-four minus eighty-nine. Either the table stopped one step early, or it started from one and two, the usual Fibonacci numbers, not from the two and three that we counted by hand. | 1. Everything fades; the heading 'Find the slip' (Text 32, ORANGE) at the top left.<br>2. At "First answer" `9\cdot 2^8=2304` (MathTex 40, INK) with a '?' beside it; at "Forgotten" it turns RED; reason (Text 24, RED): 'strings with several pairs are counted several times', and `2304>1024`.<br>3. At "Second" `f(10)=144` in INK; at "That is the number of strings without a pair" it turns RED; at "the subtraction is forgotten" the reason: 'the opposite question: subtract from 1024'.<br>4. At "Third" `935` in INK; at "minus eighty-nine" it grows into `1024-89=935` with the 89 in ORANGE; at "Either the table stopped one step early" a small row `\dots,\ 55,\ 89,\ 144` with `f(9)` under the 89; at "or it started from one and two" the row `1,\ 2,\ 3,\ 5,\ \dots,\ 89`; at "not from the two and three" the row `2,\ 3,\ 5,\ 8,\ \dots,\ 144` above it with 'by hand'; the answer turns RED; reason: 'first values by hand: 2 and 3'. | 2304; 144; 935 = 1024 - 89; 89 = f(9) = the tenth number of 1, 2, 3, 5, ... |
| `takeaway` | Let us sum up. To count strings that contain a block at least once, count the strings that avoid it and subtract from all. To count those, look at how a string can end: each ending leaves a shorter good string, and that gives a recurrence relation. And the first values are always counted by hand. | The takeaway card, centred at y -0.2; each row appears when it is named.<br>1. At "count the strings that avoid it" row 1: a small bar in BLUE and ORANGE and 'contain at least once = all - avoid'; at "subtract from all" `2^n-f(n)`.<br>2. At "look at how a string can end" row 2 opens with two cells, `1` and `0`; at "each ending leaves a shorter good string" they grow into the two small block rows (a block and `1`; a shorter block and `1`, `0`); at "that gives a recurrence relation" `f(n)=f(n-1)+f(n-2)`.<br>3. At "the first values are always counted by hand" row 3: `f(1)=2,\ f(2)=3` and 'by hand'. | 2^n - f(n); f(n) = f(n-1) + f(n-2); f(1) = 2, f(2) = 3 |
| `final_ask` | And the final task. Words are written with three letters, a, b and c, and the letters a and b must never stand next to each other. There are three such words of length one and seven of length two: all nine except a b and b a. How many are there of length three: fifteen, seventeen or twenty-one? And what is the rule for any length? Pause the video and try. | 1. The card fades. At "Words are written with three letters" the statement under the title (Text 24, y 2.6): 'words of the letters' `a, b, c`; at "must never stand next to each other" its second half: `a` 'and' `b` 'never next to each other', with the samples `ab` and `ba` crossed out in RED beside it.<br>2. At "three such words of length one" row 1 (y 1.7): `a`, `b`, `c` (MathTex 40) and the count `3` at the right.<br>3. At "seven of length two" row 2 (y 0.8): `aa`, `ac`, `bb`, `bc`, `ca`, `cb`, `cc` at x from -5.9 to 0.7, 1.1 apart; at "all nine except" the crossed `ab` and `ba` fly from the statement to the end of the row; `9-2=7`.<br>4. At "How many are there of length three" the predict card in RP (centre (4.3, -1.3)): question 'How many words of length 3?'; at "fifteen, seventeen or twenty-one" the options `15`, `17`, `21`; at "the rule for any length" a line under them: 'and the rule for any length?'; at "Pause the video and try" the pause sign pulses.<br>5. After the clip: the ring, 6 s. | 3 words of length 1; 9 - 2 = 7 of length 2 |
| `final_answer` | Seventeen. Grow the words as we grew the strings. After a, or after b, there are two choices: the same letter again, or c. After c all three letters are allowed. So each of the seven words gives two new ones, fourteen, and each word ending in c gives one more. Those are the three words of length one with a c added. Fourteen plus three, seventeen. Twenty-one allows every letter everywhere. Fifteen removes twelve bad words from twenty-seven, but a b a and b a b were counted twice. For any length: twice the previous number plus the one before it; next come forty-one and ninety-nine. Turning such a rule into a formula is the next topic. | 1. The right-answer mark on `17`.<br>2. At "After a, or after b, there are two choices" the card fades; under `aa`, `bb`, `ca`, `cb` two children each (MathTex 30, stacked 0.42 apart): aaa, aac; bbb, bbc; caa, cac; cbb, cbc.<br>3. At "After c all three letters are allowed" under `ac`, `bc`, `cc` three children each: aca, acb, acc; bca, bcb, bcc; cca, ccb, ccc; the third child of each is ORANGE.<br>4. At "each of the seven words gives two new ones" `7\cdot 2=14` (MathTex 38, left, y -1.3).<br>5. At "each word ending in c gives one more" the three ORANGE children wiggle; `+3` beside the 14.<br>6. At "Those are the three words of length one" thin arrows from `a`, `b`, `c` of row 1 to `ac`, `bc`, `cc`.<br>7. At "Fourteen plus three" `g(3)=2\cdot 7+3=17` in BLUE.<br>8. At "Twenty-one allows" RP: `7\cdot 3=21` in RED; at "Fifteen removes" `27-12=15` in RED; at "were counted twice" `aba`, `bab` and 'counted twice' in ORANGE under it.<br>9. At "For any length" `g(n)=2g(n-1)+g(n-2)` in a box (MathTex 44, y -2.3); at "next come" the row `3,\ 7,\ 17,\ 41,\ 99` beside it.<br>10. At "the next topic" the bottom caption 'Next: from a recurrence relation to a formula' (Text 24, MUTED); everything stays; wait 3 s (the closing frame). | 7 x 2 = 14; 3 words end in c (ac, bc, cc); 14 + 3 = 17; 21 = 7 x 3; 15 = 27 - 12 (really 10 bad words; aba and bab counted twice); g(n) = 2g(n-1) + g(n-2); 3, 7, 17, 41, 99 |

### 5.4 Predict cards

| card | where | question | options | right | why the others are wrong (said in the answer beat) |
|------|-------|----------|---------|-------|-----------------------------------------------------|
| `pattern` | RP, beside the four columns of the tree | How many good strings of length 5? | 12; 13; 16 | 13 | 16 doubles (adds a 0 after every string, also after a 0); 12 continues the differences 1, 2, 3 with a 4, a guess with no reason |
| `rule` | RP, the tree dimmed | How many good strings of length n end in 0? | f(n-1); f(n-2); f(n)/2 | f(n-2) | f(n-1) forgets that the symbol before the last 0 is forced to be 1; "half" is false already at length 4 (5 end in 1, 3 in 0) |
| `final` | RP, beside the rows of words | How many words of length 3? And the rule for any length? | 15; 17; 21 | 17 | 21 = 7 x 3 allows every letter after every word; 15 = 27 - 12 takes away 2 places x 2 pairs x 3 letters, which counts aba and bab twice (there are 10 bad words) |

The site's page asks one predict question on this problem: "of the good strings of length 5, how many end in 0:
8, 5, 13". The card `pattern` asks for the next count before any reason is known, and `rule` asks the site's
question for a general n with the mistakes behind the wrong options named. The same mechanism, three different
questions, so a student who does the page after the video still has to think. The widget's button «Կառուցել քայլ առ
քայլ» is the video's tree, column by column; the page is the place to try other lengths.

### 5.5 The final task

**Statement:** words written with the letters a, b, c in which a and b never stand next to each other (neither ab
nor ba). How many are there of length 3, and what is the rule for any length? This is problem 7 of the same sheet:
«Քանի բառ կարելի է կազմել a, b, c տառերից, այնպես որ a և b տառերը չլինեն հարևան։» The sheet gives no length; the
video asks for length 3 on the card and for the rule. (Read as "each letter once" the answer would be 2, acb and
bca; on a sheet about recurrence relations the general length is the natural reading.)

**Card:** 15, 17 or 21.

**Solution on screen** (beat `final_answer`): the 7 words of length 2 in a row with their children under them.
After a or after b: two choices (the same letter, or c). After c: three. So 7 x 2 = 14, plus one more for each word
that ends in c; those are the 3 words of length 1 with c added: 17. In general g(n) = 2g(n-1) + g(n-2), g(1) = 3,
g(2) = 7: 3, 7, 17, 41, 99. This is the recurrence of problem 5 of the sheet (a_n = 2a_{n-1} + a_{n-2}) with other
first values (in fact g(n) = a_n + a_{n+1}), which is the bridge to the next topic: solving a linear recurrence
relation (problems 2-5).

### 5.6 Find the slip

| wrong answer on screen | what it forgot |
|------------------------|----------------|
| 9 x 2^8 = 2304 | a string with several pairs is counted several times (the ten zeros 9 times); 2304 is more than all 1024 strings |
| 144 | that is f(10), the strings without a pair; the subtraction 1024 - 144 is forgotten |
| 1024 - 89 = 935 | 89 is f(9): the table stopped one step early, or it started from 1, 2 (the usual Fibonacci numbers) instead of the hand-counted 2, 3 |

Slips met earlier, at the place where they happen: doubling (card `pattern`, option 16), f(n-1) for the strings
that end in 0 (card `rule`).

### 5.7 Takeaway card

1. "Contains the block at least once" = all strings minus the strings that avoid it: 2^n - f(n).
2. Avoiding a block: look at how the string ends; each ending leaves a shorter good string:
   f(n) = f(n-1) + f(n-2).
3. The first values are counted by hand: f(1) = 2, f(2) = 3.

### 5.8 Length budget and layout risks

<!-- budget:v5 -->
| beat | characters | seconds |
|------|-----------:|--------:|
| `hook` | 331 | 28 |
| `naive` | 404 | 35 |
| `complement` | 414 | 35 |
| `tree` | 397 | 34 |
| `pattern_ask` | 176 | 15 |
| `pattern_answer` | 486 | 42 |
| `rule_ask` | 253 | 22 |
| `rule_answer` | 520 | 45 |
| `table` | 396 | 34 |
| `check` | 498 | 43 |
| `mistakes` | 485 | 42 |
| `takeaway` | 297 | 25 |
| `final_ask` | 357 | 31 |
| `final_answer` | 640 | 55 |
| total | 5654 | 485 |

Planned range for this video: 5400-5800 English characters, inside the brief's budget. Voice about 8.1 min; with
three rings, the pads after 14 beats and the closing hold about 8.5 min. Nothing is padded to reach 9 min.
**Cut order** if the Armenian comes out longer: the "half" sentence and picture in `rule_answer` (-91), the
example string in `check` (keep only the six rows), the row of next values in `final_answer`.

**Layout risks:**

- TR with five columns: 13 leaf rows 0.44 apart with MathTex 30 are close; the counts under the columns sit 0.57
  under the lowest leaf. Stubs are drawn for columns 1 to 4 only (7 stubs).
- Column 5 ends at about x 0.2, so RP is 5.6 wide then: numeric cards fit, long text does not. The card `rule` has
  formulas as options, which are short.
- `rule_answer` clears the tree to make room for the two block rows (about 6 units wide with their counts); the
  small "5 and 3" picture at x 5.4 must not touch the `f(n-1)` at the right end of row A (keep it under x 4.4).
- `table`: ten columns of 1.05 plus the head column are 11.8 wide of the 13.2 available; the arcs must stay above
  the row of values, not through the digits.
- `check`: the six rows of the ledger and the sum are 4.4 high; the sum line (about 6 wide at MathTex 32) spans RP.
- `final_answer`: rows at y 1.7 (length 1) and 0.8 (length 2), children down to y -0.5, formulas at -1.3 and -2.3,
  caption at -3.4: the vertical budget is tight; the card of `final_ask` at x 4.3 must clear the seven columns,
  which end at x 0.7 (check `cc` and its three children).
- Digits read aloud ("zero zero one", "one, zero"): the voice may run them together; write them in the Armenian with
  commas and listen to the first take.
- The letters a, b, c read aloud in the final task (Q13).

### 5.9 New helpers (in `animations/scenes/_discrete.py`)

- `bits(s, size=30, spacing=None, colour_last=True)`: a string as one MathTex part per symbol at equal spacing
  (`bits(s)[i]` is symbol i); with `colour_last` the last symbol is BLUE for 1 and ORANGE for 0.
- `bit_cells(s, w=0.55)`: ten framed cells with symbols (built on `slots(n, numbers=False)`), for `hook` and `naive`.
- `pair_frame(row, i)`: the ORANGE rounded frame round symbols i and i + 1 of a `bits` or `bit_cells` row.
- `StringTree(depth=5, xs, top, step)`: the tidy left-to-right tree. `node(s)`, `branch(s)` (the line into node s,
  BLUE or ORANGE by its last symbol), `stub(s)` (the RED stub after a node that ends in 0), `column(n)`, `count(n)`;
  `grow(n)` returns two lists of animations (the "add a 1" children, then the "add a 0" children and stubs), so the
  scene can play them at two phrases. Leaf rows are fixed for the full depth, parents at the mean height of their
  children.
- `block_row(length_tex, ending)`: the site's "shorter good string + fixed ending" row: a BLUE-framed block with its
  words and one or two symbol cells.
- `value_table(ns, values)`: the two-row table with `cell(n)`; `sum_arcs(table, n)` gives the two arcs into cell n.
- `split_bar(total, part, width)`: a bar in two parts to scale with their labels (1024 = 144 + 880).
- `gap_row(k_ones)`: the ones with their gap ticks; `drop(zero, gap)` gives the animation of a zero into a gap.
- `children_columns(parents, children)`: the row of words with their children stacked under each (final task).
- Pure functions: `good_strings(n)` (lexicographic, which is the tree's order from top to bottom),
  `pair_positions(s)`, `abc_words(n)`.

### If the owner picks the sheet's wording (Q9)

The sheet asks for the strings with no two neighbouring zeros: 144. The same material in another order: `hook`
states the sheet's sentence and shows the three example strings (the good one marked); `tree`, `pattern`, `rule`,
`table` follow at once and end at 144, boxed; then one beat "and the opposite question": `naive` (2304) and the
subtraction 1024 - 144 = 880; `check` as now; in `mistakes` the second slip becomes "880: answered the opposite
question". `complement` shrinks to the definition of f(n). The narration changes in 5 beats; no new picture is needed.

---

## How the two videos connect to videos 1-3 and to the site pages

- **To videos 1-3.** Video 4 reuses the binomial reading (C(6,2), A88) and the product rule (2^15; in video 1 the
  same number 2^15 was a slip, here every line really has two free choices). Its sweep of all 32 choices is the same
  kind of shot as the sweep of the 28 bar placements in video 2: a claim about "all" is checked by running through
  all. "Examples are not a proof" (slip 1) meets "a pattern is not a reason" in video 5 (card `pattern`).
  Video 5 reuses "a word is a choice of places" from video 1 (binary strings), the overcount that video 3 repaired by
  inclusion-exclusion (here the overlaps are too tangled, so we count the opposite), and in `check` the gaps of
  video 2: there the gaps method was right exactly when two bars may not touch, and here two zeros may not touch.
- **To the site, Practice 5.** Notation P, A, B, C, D, E and the layout of the widget; the pentagon and star as on
  the page. Colours differ in one point (friends orange instead of red). Suggested hookup, as on the analysis page
  (DECISIONS #40): the clip of `sixth` before the page's second predict block, the clip of `sweep` after it; the
  widget's «Ապացույցը» button repeats `machine` on the student's own colouring (from P only). A possible page task
  from the widget's status line: "why are there always at least two such triangles?" (not in the video).
- **To the site, Practice 8.** Notation f(n), "good" strings, the split by the last symbol; the page's figure of the
  two cases is rebuilt in `rule_answer`, its table in `table`, its check for n = 3 in `complement`. The page's typical
  mistakes (89 and 935, the forgotten subtraction) are the video's slips 2 and 3. The page states the problem as the
  video does; if Q9 is answered for the sheet's wording, the page needs the same decision.

## Ideas from the brief: kept, moved, replaced

| idea in the brief | what the plan does | why |
|-------------------|--------------------|-----|
| V4 final task: why exactly 6 (5 is not enough; add a 6th person to the pentagon and show every choice makes a triangle) | moved into the body: `small` (3, 4, 5 people can avoid), `sixth` (the 6th person's last line is doomed, as the hook of the proof), `sweep` (all 32 choices, the check), `why_six` (where the proof uses 6) | it is the best motivation and the best check of the proof, so it should carry the video instead of following it; it is also the page's own second predict block; a final task should make the student reuse the method |
| (new) V4 final task: 17 scientists, three topics | posed and solved | the same two steps (one person, Dirichlet's principle, look inside the group) with the video's theorem as the last step; an Olympiad problem a first-year student can now solve |
| V5 final task: the sheet's problem 7, pick a length | kept: length 3 on the card (15, 17, 21), then the rule for any length | length 3 can be tried in a pause; the rule 2g(n-1) + g(n-2) is found from the same growth picture and is the sheet's problem 5 recurrence |
| V5 slips: 2304, wrong first values, the forgotten subtraction | kept; 2304 is also the discovery that opens the video (`naive`) | "more strings than exist" is found by the student before it is called wrong, as 53 against 55 in video 3 |
| a 6-point coloured complete graph, a growing tree of strings | both specified (4.9, 5.9) | |

## Pipeline and checks

As in `PLAN.md`: this plan and the owner's comments; then per video the Armenian narration
`animations/narration/<key>.hy.json` (lint 0 errors), the scene, `check_anchors.py`, an import test and a
`manim --dry_run` (`_learnings/2026-12-07-0030`), a silent draft (`draft_narration.py`, `NARRATION_DRAFT=1`),
`render_check.py --holds`. No voice until the owner says so.

`python discrete/videos/check_plan_4_5_numbers.py`: all colourings of 3, 4, 5 and 6 people, the proof run from
every person of every colouring of six, the 32 choices in Gray-code order, the splits of 5, 4 and 16, a colouring of
16 people in three colours without a one-colour triangle; all binary strings up to length 10, the tree columns in
their order, the recurrence, the gaps count, the words of a, b, c up to length 10; the narration lengths and the
anchor phrases of this file. Not brute-forced: the claim for 17 people and three topics (3^136 pictures): the script
checks the two steps of its proof and runs them on 300 random pictures.

## Open questions

- **Q9:** Practice 8, problem 6: the sheet asks for strings with no two neighbouring zeros (144), the site for
  strings that contain them (880). The plan follows the site and shows both numbers. Keep it, or use the sheet's
  wording (the reordering is described under video 5)? Should the site page be changed too?
- **Q10:** video 4 colours: friends ORANGE solid, strangers BLUE dashed (the site: red and blue dashed), RED only for
  wrong. Or the site's red for friends, with wrong things marked by a cross only?
- **Q11:** video 4 follows the site's "friends or strangers" («անծանոթներ»); the sheet says "enemies" («թշնամի»). Keep?
- **Q12:** the final tasks: 17 scientists and three topics for video 4 (instead of "why exactly 6", which moved into
  the body), and the sheet's problem 7 with length 3 and the general rule for video 5. Agreed?
- **Q13:** spoken forms: the letters P, A, B, C, D, E and a, b, c («պե, ա, բե, ցե, դե, ե»), f(n) («էֆ էն»), and
  "two zeros in a row" as «երկու հարևան զրո» (sheet, glossary) or «երկու հաջորդական զրո» / «երկու կից զրո» (site).
- **Q14:** length: with the measured ratio of 0.99 the brief's 5200-5800 English characters give about 8 min. Video 4
  is planned at 6141 (about 9.2 min), video 5 at 5654 (about 8.5 min). Keep, cut to the brief's budget (cut orders in
  4.8 and 5.8), or extend video 5?
- **Q15:** the two working titles, and the scene keys `friends_strangers` and `double_zero`.

---

## Revisions after the Codex review and the owner's answers (2026-12-07; these override the sections above)

Codex (gpt-6.1-sol, xhigh) reviewed this plan as Fable wrote it: 11 findings, each checked; the numbers are in
`revisions()` of the check script. The owner answered Q9, Q12, Q13 and Q14.

**Owner's answers.**
- **Q9** ("take the one thats better pedagogically"): video 5 uses the **sheet's wording**, strings with no two
  neighbouring zeros, answer **144**, with the reorder of "If the owner picks the sheet's wording". Why: it is the
  question the students are given, and the recurrence (lecture 8's topic) becomes the main event instead of a step;
  "contains 00" stays as the opposite question, 1024 - 144 = 880, so the complement is still taught. The site page
  (`p8-recurrence.html` #p6) answers the opposite question; changing it is a separate, public change put to the owner
  with the exact edit.
- **Q12** ("are u suggesting putting imo level problems for undergad students? :)"): the 17-scientists final task is
  dropped. Video 4's final task is now a textbook exercise built on the video's theorem: **among 10 people there are 3
  mutual friends or 4 mutual strangers.** Predict card: "P has 9 relations. If at most 3 are friends, at least how
  many are strangers?" options 4, 5, 6 (6 = 9 - 3; 5 is the majority of 9, true but not what the proof needs; 4 is
  "more than 3"). Solution on screen: case 1, P has at least 4 friends: a friendship among them closes a triangle with
  P (6 pairs to look at), otherwise the 4 are mutual strangers; case 2, P has at least 6 strangers: the 6-person
  theorem among them gives 3 mutual friends, or 3 mutual strangers who with P make 4. Codex #1 (the 17-scientists
  card) is moot.
- **Q13:** the letters are read «պե, ա, բե, ցե, դե, ե» (and «ա, բե, ցե» in video 5's task); "two zeros in a row" is
  «երկու հարևան զրո», the sheet's word.
- **Q14:** the lengths stay (about 9.2 and 8.5 min; video 5 grows with the explanations added below).
- Defaults taken without asking: **Q10** friends ORANGE solid, strangers BLUE dashed, RED only for wrong; **Q11**
  «անծանոթներ» as on the site; **Q15** titles and scene keys as drafted.

**Codex findings and what the build does.**
1. Video 4 final card with no unique answer: moot (task replaced, above).
2. Video 5 `rule_ask` / `rule_answer`: "for n ≥ 3" is said aloud and stands on the card and the takeaway formula.
3. Video 5 final task: g(n) is defined, and the general argument is shown (each good word of length n-1 extends by
   the letters allowed after its last one: two after a, two after b, three after c; the words ending in c are the good
   words of length n-2 with c appended), ending with g(1) = 3, g(2) = 7, g(n) = 2g(n-1) + g(n-2) for n ≥ 3.
4. Video 5 `check` (zeros into the gaps): k zeros leave 10 - k ones and 11 - k gaps, so C(11-k, k); six separated
   zeros would need 6 + 5 = 11 places, so the ledger stops at k = 5: 1 + 10 + 36 + 56 + 35 + 6 = 144.
5. Video 4 `small` / `why_six`: the pentagon/star claim is shown at one vertex (its two orange neighbours are joined
   blue, its two blue neighbours orange), then the same highlight goes round all five vertices.
6. The predict card is too wide for a side panel: a compact card variant in `_discrete.py` (header in two lines,
   question wrapped, options at Text 24 or more, width set by the panel) instead of shrinking the whole card.
7. Length: no cut takes a video under the owner's lengths; video 5 gains the explanations of 3 and 4.
8. Animation timing between cues: checked in the silent-draft render (holds and overruns), sweeps shortened where
   they cannot fit.
9. Video 4 `small`: each diagram appears on its own phrase ("with three", "with four", "even with five").
10. Video 5 option 15: built as 2 positions × 2 forbidden pairs × 3 letters = 12 occurrences, aba and bab counted
    twice, 27 - (12 - 2) = 17.
11. Video 4 `sweep`: the tallies say "orange majority" / "blue majority" (16 / 16) and the voice says the proof picks
    one triangle per picture; by triangle colour the 32 pictures are 11 orange only, 11 blue only, 10 both.
