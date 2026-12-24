# math_analysis/active_videos/

Narrated Armenian videos for Mathematical analysis 1 in which the student has to act (owner, 2026-12-24: "a lot more videos
like this but with more action items for students and for topics that really need an animation ... no need to do it for the
sake of doing it"). Model: the two limits videos (`sequence_limit`, `function_limit`), plus what they lack. Of the 17
analysis narrations written so far 16 never ask the viewer to do anything (sequence_limit has one short "count them").

## Candidates (Musoyan part 1; PDF page = printed page + 1)

Chosen by one test: does a motion carry the argument, and is the book's page silent about it? On pages 29-342 the book has
about 25 figures; the proofs of chapters 4 and 5 have almost none, chapters 7 and 8 have one.

| ID | topic (section, PDF pages) | what moves | what the student does | state |
|----|------|------|------|------|
| A1 | uniform continuity (3.2.4; 82-86) | one delta window slides along 1/x and breaks | looks for one delta for all points; finds a bad pair | **in work:** `uniform/` |
| A2 | mean value theorem (4.4.2-4.4.3; 109-112) | the chord slides parallel until it touches; the graph is sheared into Rolle's case | counts tangents, computes c, breaks a condition | **in work:** `lagrange/` |
| A3 | Taylor's formula (4.6; 117-123) | polynomials of growing degree hug the graph | guesses the parabola, chooses the degree for a given error | **in work:** `taylor/` |
| A4 | the integral, Darboux sums (5.2; 145-153) | columns from below and above close in | how many parts for 0,01; which functions never close | **in work:** `darboux/` |
| A5 | limit in two variables (7.2-7.3; 194-208) | a ray turns, the surface rises and falls with it | chooses a path to the origin and computes the limit | **in work:** `two_vars/` |
| A6 | derivative and differential (4.1, 4.2; 94-105) | zoom until the curve is straight | reads the slope from the zoom, finds where it fails | **in work:** `zoom/` |
| A7 | intermediate value theorem (3.2.1; 76-78) | halving closes in on the zero | makes four halvings by hand | **in work:** `bisect/` |
| A8 | integral as a function of its upper end, Newton-Leibniz (5.5-5.6; 160-162) | the area sweeps and draws its own graph | sketches F from f before it appears | **in work:** `newton_leibniz/` |
| A9 | rearranging a series (9.4.2; 290-292) | the sum is steered to any number | chooses the target and the first ten terms | **in work:** `rearrange/` |
| A10 | extremum in two variables (8.4.2; 251-254) | a cut turns round the point: up, up, down | finds the direction that goes down in x^2 + 3xy + y^2 | **in work:** `saddle/` |
| A11 | directional derivative, gradient (8.1.8; 234-235) | an arrow turns, the slope follows as a cosine | finds the direction of slope 0 | **in work:** `gradient/` |
| A12 | length of a curve (6.3; 183-187) | a broken line against a staircase that stays at 2 | says which one is wrong and why | **in work:** `length/` |
| A13 | upper and lower limit (2.3.2; 51-52) | the sup of the tail comes down like a lid | reads both limits off three sequences | **in work:** `limsup/` |
| A14 | Weierstrass theorems (3.2.3; 80-82) | the maximum escapes when a condition is dropped | builds a counterexample for each condition | **in work:** `extremes/` |
| A15 | volume by sections (6.2.3-6.2.4; 180-182) | one plane rises through half ball and cylinder without cone: disc and ring stay equal | guesses how many cones fill the bowl; finds the section of two crossed cylinders | **in work:** `volume/` |
| A16 | convex functions, Jensen (4.8; 131-136) | beads on a bent wire, their centre of mass walks while the weights change | computes a centre, breaks convexity with x^3, finds the triangle with the largest sum of sines | **in work:** `convex/` |
| A17 | harmonic series, integral test (9.1-9.2; 262, 267, 275-277) | a tower of bricks leans out, its shifts fold into blocks of 1/2 | guesses how far it can lean, computes shifts, compares with 1/k^2 | **in work:** `harmonic/` |
| A18 | radius of convergence (9.5.1, 9.8; 297-299, 324-328) | the line opens into the complex plane, the disc grows until it touches i and -i | computes the polynomials at 2, the radius for other centres; sequel of A3's closing question | **in work:** `radius/` |
| A19 | differentiable in two variables, tangent plane (8.1.2-8.1.4; 224-229) | two microscopes: one surface becomes flat, the other never changes | computes the error over the distance, decides for x^2 y^2/(x^2 + y^2) | **in work:** `plane/` |
| A20 | area in polar coordinates (6.1.5; 175-177) | a turning ray leaves a fan of sectors; the spiral's sectors match the columns under x^2 | says why it is half of r^2 and not r; finds the slip of a formula that is right for one circle; the lemniscate | **in work:** `polar/` |
| A21 | Euler's formula (9.8.3; 327-328) | the series of e^(i*phi) as a walk that turns left at every step and always ends on the circle | walks the first four steps for phi = 1; computes (1 + i)^10 | **in work:** `euler/` |

A15-A21 come from a second pass through the table of contents in the night of 24 Dec, by the same test.

Left out on purpose, because a picture adds nothing to the calculation: arithmetic of limits and of continuous functions,
Stolz, L'Hopital, differentiation rules, integration techniques, Hoelder and Minkowski, the tests of Raabe, Kummer,
Bertrand and Gauss, infinite products.

## What "active" means here

At least four stops in every video, spread over it, each with a pause sign and a real pause (5 to 8 s), then the answer:

1. **predict** before anything moves: three options made from real mistakes;
2. **compute** one small number on paper that the next step needs;
3. **find the slip** or **break a condition**: a wrong argument or a missing hypothesis;
4. **final task,** solved in the video, that needs the main idea and not only new numbers in the same formula;
5. a **closing question** that the video does not answer (never answered by accident either).

Between two stops at most about two minutes. The tasks are written so that they can later become the checked tasks of a site
page like `site/math-analysis/sequence-limit.html` (DECISIONS #40).

## Rules

- All in Armenian; the course's notation and Musoyan's theorem numbers where they help, but the video works without the book
  (`animations/tools/non_essential/codex_video_brief.md`, owner's rules 1-13). Wording decided for this course: A82-A84 of the
  style guide («գոյություն ունի», «ցանկացած», «էպսիլոնից ավելի փոքր չափով»).
- Length 7 to 9 minutes with all pauses.
- Colours: `animations/AUTHORING.md`; eps ORANGE, delta and the function BLUE, what fails RED; more in each brief.
- Older scenes of the same topic are quarries for pictures and helpers, not models: their texts never stop.
- First-semester students. One idea per beat, short sentences, rigour on the screen in one short formula at the right word.
- Stage reached without the owner (he asked for silent videos and no questions): script, Codex review, full silent draft at
  1080p. No paid voice before his OK. Open wordings are collected, not decided silently.

Each folder: `BRIEF.md` (story and exact data), `PLAN.md` (script), `check_numbers.py`, `reviews/`. Scene
`animations/scenes/ma_<key>_narrated.py`, narration `animations/narration/ma_<key>.hy.json`.
