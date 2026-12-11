# Standalone video ideas: interesting problems with solutions

2026-12-11. These are not exercise walkthroughs. They are problems an undergrad would pick on their own and share. Two
independent sources: my own web pass, and a separate Codex brainstorm (gpt-6-astra, xhigh, ~80 web searches; full
report in `CODEX_IDEAS.md`). Codex got only the brief and the list of videos already made, not my ideas. Where we both
picked something it is an independent vote, marked **[both]**; Codex-only ideas are marked **[Codex]**.

The model is the Josephus video you liked: a concrete game anyone understands, small cases on screen, a pattern, a
proof by induction or an invariant, and a closed form that feels like magic.

IDs are `V1`, `V2`, ... so you can answer "V4 yes, V9 no".

## How I ranked them

- **Surprise:** the answer is not what the viewer guesses (31%, not 0%; 31 regions, not 32).
- **Fits in ~10 min:** the full proof, not "and then a 100-page paper".
- **Moves on screen:** something to animate, not a page of algebra.
- **Links to a course:** recursion, induction, invariants, expectation, series, IVT, interpolation, eigenvalues. Then
  the video doubles as a "why your course matters" piece.
- **Coverage:** famous in English is fine (there is almost nothing like this in Armenian), but a fresh angle is a plus.

## Top picks (merged)

| ID | title | the hook | links to | votes |
|----|-------|----------|----------|-------|
| V1 | 100 prisoners and 100 boxes (plan: `prisoners_100/PLAN.md`) | each opens 50 boxes; one plan saves everyone 31% of the time | permutations, cycles, harmonic numbers | both, both top |
| V2 | Conway's soldiers | an army can send a soldier 4 rows up, never 5 | invariants, geometric series, golden ratio | both, both top |
| V37 | Every 4-digit PIN in 10,003 keystrokes | 40,000 presses the naive way, 10,003 with de Bruijn | Euler circuits, graphs | Codex top 2 |
| V3 | 1, 2, 4, 8, 16, ... 31 | the obvious pattern breaks at the 6th step | Euler's formula, binomials | mine |
| V6 | Nim, then Wythoff and the golden ratio | win by "adding without carrying" | binary XOR (very Josephus) | both |
| V20 | Penney's game | pick any 3 coin flips, I pick after you and win | overlaps, conditional probability | both |
| V4 | Hat puzzle -> Hamming codes | 7 prisoners guess hat colours, win 7/8 | parity, linear algebra over F2 | mine |
| V38 | The chessboard coin puzzle | flip one coin to send 6 bits | XOR, parity checks | Codex top 3 |
| V5 | Share a secret so any 3 of 5 can open it | 2 people learn nothing, 3 learn everything | Lagrange interpolation (numerical course) | mine |
| V39 | The napkin ring | drill a small and a huge sphere, same volume left | Cavalieri, integration | Codex top 5 |
| V7 | The World Cup album | 980 stickers, the math says about 1045 packs | expectation, harmonic series | mine |
| V30 | Lights Out with linear algebra | some patterns can never be switched off | Gaussian elimination mod 2 | both |

Close behind: V8 (Catalan, sequel to the lattice paths video), V9 (IVT surprises, sequel to Bolzano-Cauchy), V10
(Newton's fractal, numerical course), V11 (secretary problem), V12 (e draws to pass 1).

Where Codex and I disagree: Codex rates Penney's game and the napkin ring higher than I do (I think both proofs are
short enough that the video risks padding; Codex says the same in its critique). I rate Moser's 31, Shamir and the
sticker album higher, mostly for the course links and the timely hook, which Codex had no reason to weigh.

## Full list

### Games, invariants and parity

**V2. Conway's soldiers.** [both]
Hook: soldiers stand anywhere below a line and move by jumping over each other (the jumped one leaves). Getting one
soldier 1, 2, 3, 4 rows up needs 2, 4, 8, 20 soldiers. Row 5: impossible, with any finite army.
Aha: weight each square by q^d, d = distance to the target, q = (sqrt(5) - 1)/2. Because q + q^2 = 1, a jump toward the
target keeps the total weight and every other jump lowers it. The whole half-plane has weight exactly 1, a finite army
less, the target alone 1: contradiction (sum checked numerically: 1.0000).
Fresh angle (Codex): derive the weights backwards from "a forward jump must keep the total". Covered by Mathologer.

**V6. Nim, then Wythoff and the golden ratio.** [both]
Hook: piles of 3, 4 and 5 counters; one move makes the position lost for your opponent, and ordinary addition will not
find it.
Aha: write the piles in binary and XOR them; XOR 0 is losing, from nonzero XOR a move to 0 always exists. Second act:
Wythoff's game (take from one pile or equally from both), whose losing positions are (floor(n phi), floor(n phi^2)),
and Beatty's theorem that these two sequences split the natural numbers. Codex's variant of act 2 is Euclid's game
(V45). Covered: Mathologer for Nim; Wythoff rarely.

**V48. Hex: no draws, and the first player wins, but nobody knows how.** [Codex]
A full board always has a winner (follow the border between colours), and strategy stealing shows the first player
has a winning strategy without constructing one. The payoff: existence vs construction.

**V53. The 15-puzzle you cannot solve.** [Codex]
Swap 14 and 15 and no sequence of moves fixes it: permutation parity plus the colour of the blank's square is
invariant. Heavily covered (Mathologer), very accessible.

**V16. Bulgarian solitaire.**
Hook: split 15 cards into piles any way you like. Each move: take one card from every pile and make a new pile.
Whatever you start with, you end at 5, 4, 3, 2, 1.
Aha: a potential function that never increases and is minimal only at the staircase; for n = k(k+1)/2 it takes at most
k^2 - k moves. A simple game, a fixed point, an invariant proof. Rarely covered.

### Discrete math and combinatorics

**V1. 100 prisoners and 100 boxes.** [both]
Hook: 100 prisoners, 100 boxes with their numbers in random order; each may open 50. All must find their own number
or all die. Guessing gives (1/2)^100. There is a plan that wins 31% of the time.
Aha: open the box with your own number, then the box whose number you found, and so on: you walk your own cycle of
the permutation. Everyone wins exactly when no cycle is longer than 50. P = 1 - (1/51 + ... + 1/100) = 0.3118, which
tends to 1 - ln 2. Codex's angle: the real discovery is dependence; each person still has 50%, but now they win or
lose together.
Viewer task (Codex): a helper may swap two labels before the game. Can success be guaranteed? Yes: split the one
cycle longer than 50.

**V37. Every 4-digit PIN in 10,003 keystrokes (de Bruijn sequences).** [Codex]
Hook: a lock checks the last 4 digits typed. Trying all PINs one by one takes 40,000 presses; 10,003 is enough.
Aha: L presses contain only L - 3 windows, so 10,003 is a lower bound. Make 2-digit (then 3-digit) strings the nodes
of a graph, codes its edges; every node has equal in- and out-degree, so an Euler circuit exists, and reading it gives a
string with every code exactly once. Start with binary on screen.
Viewer task: shortest string containing every 4-bit word: 2^4 + 3 = 19.

**V3. 1, 2, 4, 8, 16, ... 31 (Moser's circle problem).**
Hook: n points on a circle, connect all pairs, count regions: 1, 2, 4, 8, 16. Guess the next one. It is 31.
Aha: Euler's formula V - E + F = 2; every crossing is picked by 4 points, so regions = 1 + C(n,2) + C(n,4): 1, 2, 4, 8,
16, 31, 57. Lesson worth saying aloud: a pattern from 5 cases proves nothing. Covered by 3Blue1Brown (2015).

**V8. Catalan numbers and the reflection trick.**
Hook: balanced brackets, mountain ranges, polygon triangulations, binary trees: 1, 2, 5, 14, 42 each time. Why?
Aha: paths that cross the diagonal are reflected at the first crossing; bad paths become all paths to a shifted point,
so C_n = C(2n,n) - C(2n,n+1) = C(2n,n)/(n+1). Reuses the grid and path helpers of the lattice paths video.

**V27. Necklaces: why you cannot just divide by 6, and Fermat's little theorem for free.** [both, merged]
Hook (Codex): 6 beads, 2 colours, 64 strings, rotations do not count as different. 64/6 is not even an integer.
Aha: orbits have different sizes; count (colouring, rotation fixing it) pairs. The six rotations fix 64, 2, 4, 8, 4, 2
colourings, average 84/6 = 14 (Burnside). Then with p beads, p prime, every non-single-colour orbit has exactly p
members, so p divides a^p - a. Links the group theory course.

**V54. Odd parts vs distinct parts.** [Codex]
Partitions of n into odd parts and into distinct parts are always equally many: merge equal blocks in pairs (binary
again). 3+3+3+1+1+1+1 becomes 6+3+4. Clean, less dramatic.

**V13. Tower of Hanoi, binary counting and the Sierpinski triangle.**
64 discs at one move per second take 585 billion years; draw every position as a dot and every move as a line and the
Sierpinski triangle appears. The disc moved at step k is the lowest set bit of k. Covered by 3Blue1Brown (2016).

**V14. The five-card trick (Fitch Cheney).**
A viewer picks 5 cards, the assistant shows 4, the magician names the 5th. Pigeonhole gives two cards of one suit;
one is at most 6 steps clockwise from the other; the order of the other 3 cards (3! = 6) encodes the step. Viewer
task: the largest deck the trick can work with (124).

**V15. Dobble (Spot It!) and the projective plane.**
Any two cards share exactly one symbol. Cards are lines, symbols points of the projective plane of order 7:
57 points and lines, 8 per line. The shop deck has 55 cards: two are missing. Build the 7-card Fano version on
screen.

**V17. Pigeonhole surprises.**
Two people in Yerevan with the same number of hairs; any 10 distinct numbers contain an increasing or decreasing run
of 4 (Erdos-Szekeres); 5 points on a sphere, 4 lie in a closed hemisphere (Putnam 2002 A2).

**V18. Perfect shuffles: 8 shuffles restore a deck.**
Card i goes to 2i mod 51 under a perfect out-shuffle, so the answer is the order of 2 mod 51 = 8; the in-shuffle needs
the order of 2 mod 53 = 52.

### Probability

**V7. The World Cup album: how many packs?**
Hook: the Panini 2026 album has 980 stickers. Reuters said "over 1,000 packs".
Aha: the k-th new sticker takes 980/(980 - k + 1) tries on average, so the total is 980 * H_980 = 7316 stickers =
about 1045 packs of 7. H_n grows like ln n, which is why the last 20 stickers cost as much as the first 500.

**V20. Penney's game.** [both]
Hook: HHT and THH each have probability 1/8, yet THH comes first 3 times as often. Whatever 3-flip pattern you pick,
I can pick one that wins at least 2/3 of the time. Also: you wait 6 flips for HH on average, only 4 for HT.
Aha (Codex's short proof): unless the first two flips are HH, a T comes before the first HH, so THH wins: 3/4. Then
overlaps of a pattern with itself and a small state diagram. Viewer task: HHH vs THH, THH wins 7/8.

**V40. Dice that refuse to be ranked.** [Codex]
Efron's dice A = (0,0,4,4,4,4), B = (3,...,3), C = (2,2,2,2,6,6), D = (1,1,1,5,5,5): A beats B, B beats C, C beats D,
D beats A, each 2/3 (I checked all four). Short; Codex says it needs viewer participation to fill 10 minutes.

**V41. The bus that comes every 10 minutes but makes you wait 8.** [Codex]
Gaps alternate 2 and 18 minutes; a random arrival waits (2^2 + 18^2)/(2 * 20) = 8.2 minutes on average, in general
mu/2 + sigma^2/(2 mu). The inspection paradox; relatable with a (fictional) Yerevan commute.

**V11. The secretary problem (the 37% rule).** [both]
Reject the first 37% of candidates, then take the first one better than all of them; you get the best with
probability about 37%. P(skip the first r - 1) = ((r-1)/n) * sum_{k=r}^{n} 1/(k-1), which tends to -x ln x,
maximised at 1/e. Codex flags that proving cutoff rules optimal takes real time. Viewer task: 4 candidates, skip 1,
win 11/24.

**V12. When does a sum of random numbers pass 1?**
On average after e = 2.718... draws. P(more than n draws) = P(U1 + ... + Un < 1) = 1/n! (volume of a simplex), so
E[N] = sum 1/n! = e. Pair with V19 in one "e where you do not expect it" video.

**V19. Secret Santa: how often does someone draw themselves?**
Timely in December: with 6 people, 63% of draws have someone pulling their own name. Inclusion-exclusion (as in our
bounded solutions video) gives D_n/n! -> 1/e.

**V21. A drunk man finds his way home, a drunk bird may not (Polya).** [+ Codex's V42]
A random walk on a line or a grid returns home for sure; in 3D only with probability 0.34. Expected returns = sum of
P(back at step 2n), about 1/sqrt(n), 1/n, 1/n^(3/2) in 1D, 2D, 3D: diverges, diverges, converges.
**V42** [Codex] is the 1D companion: you reach home with probability 1, yet the expected time is infinite (a moving
barrier at M gives expected time at least M - 1 for every M). Could be act 1 of the same video.

**V22. Bertrand's paradox: what is a random chord?**
Probability that a random chord beats the inscribed triangle's side: 1/3, 1/2 or 1/4, depending on what "random"
means. Follows our Buffon video.

**V23. The random walk on a clock.**
A bug walks randomly from 12 until it has visited every hour. Every one of the other 11 hours is equally likely to be
the last one. From Peter Winkler's puzzle books.

### Analysis and calculus

**V9. Intermediate value surprises.**
A wobbly square table can be stabilised by turning it; two opposite points on the equator have the same temperature
right now; a monk walking up one day and down the next is at the same spot at the same time. One function, one sign
change: a sequel to our Bolzano-Cauchy video. (The table needs mild conditions on the floor; say so.)

**V39. The napkin ring.** [Codex]
Drill a cylinder through a sphere so the ring left has height h. The volume is pi h^3 / 6, whatever the sphere's size:
each slice is pi((h/2)^2 - z^2), the radius cancels (Cavalieri). Viewer task: h = 6 gives 36 pi. Strong visual
(Vsauce did it); the proof is short, so it needs a second derivation or prediction rounds.

**V24. How far can a stack of books lean?**
With 4 books the top one is entirely past the table edge; with enough books, any overhang. Best overhang H_n / 2.
Pair with the ant on a stretching rubber rope.

**V46. The Gaussian integral by squaring it.** [Codex]
integral of e^(-x^2) = sqrt(pi): square it, switch to polar coordinates, rings of area 2 pi r e^(-r^2) dr. Extremely
covered in English (3Blue1Brown), still a fine Armenian calculus episode.

**V25. Gabriel's horn.** [both]
Finite volume (pi), infinite surface. Codex's extra: for y = x^(-p), finite volume needs p > 1/2, finite area p > 1, an
exponent slider shows both thresholds. Overdone; maybe a segment.

**V26. Continuous everywhere, smooth nowhere (Weierstrass function).**
Zoom forever and it never straightens. A sketch plus the zoom fits; the full proof is long.

**V47. An area that proves 22/7 > pi.** [Codex]
integral_0^1 x^4 (1-x)^4 / (1 + x^2) dx = 22/7 - pi (Putnam 1968 A1). Codex itself rates it weakest: closest to an
exercise walkthrough.

Already have a scene: Riemann's rearrangement theorem (Codex's #15) is `scenes/series_rearrangement.py`.

### Number theory

**V28. Every fraction exactly once: the Calkin-Wilf tree.** [both]
Children a/(a+b) and (a+b)/b; every positive fraction appears exactly once, because the parent is unique and going up
lowers a + b. Next-term formula x -> 1/(2 floor(x) - x + 1). Viewer task (Codex): the address of 5/3 is right, left,
right.

**V43. 142857.** [Codex]
Its first six multiples rotate its digits: 1/7 = 0.(142857), and 10^j mod 7 runs through 1, 3, 2, 6, 4, 5. The trick is
familiar; the remainder wheel must carry the episode.

**V44. Which numbers are sums of consecutive integers?** [Codex]
15 = 7+8 = 4+5+6 = 1+2+3+4+5, but 8, 16, 32 refuse. The number of ways equals the number of odd divisors, so powers of
two are exactly the exceptions. 45 has 5 ways with two or more terms.

**V45. Euclid's game.** [Codex]
Subtract a multiple of the smaller pile from the larger; positions with ratio below phi lose. From (8, 13) move to
(5, 8). Could be act 2 of V6.

**V29. Golden ratio, sunflowers and the most irrational number.**
Seeds at 137.5 degrees fill the disc evenly, rational turns make spokes; continued fractions say phi is the hardest
number to approximate. Links our golden-section search video.

### Linear algebra and CS

**V4. The hat puzzle that becomes Hamming codes.**
3 prisoners with random red or blue hats see the others and may guess or pass; random play wins 1/2, a plan 3/4; with 7
prisoners 7/8. They lose exactly when the hats form a Hamming(7,4) codeword, 1/8 of all patterns.

**V38. The chessboard coin puzzle.** [Codex]
64 coins in any state, a secret square, you flip exactly one coin, your partner reads the square. Label squares 0-63,
take the XOR of the labels of heads; flipping coin j changes it by j, so flip (current XOR) XOR (target). Covered by
3Blue1Brown and Stand-up Maths. Pairs well with V4 (both are parity codes).

**V5. Share a secret so that any 3 of 5 can open it (Shamir).**
The secret is p(0) of a random degree-2 polynomial; 3 points fix a parabola (Lagrange interpolation from the numerical
course), 2 points fit every value of p(0). Over a finite field, "nothing" is exact.

**V30. Lights Out.** [both]
Each press is a vector mod 2; solve A x = b over F2. Codex's angle: use a 2x3 board on screen (rank 4, so 16 of 64
patterns are solvable, brute-force checked) and mention the 5x5 (rank 23, a quarter solvable) without doing it.
Corner parity is a one-line impossibility certificate.

**V10. Newton's method draws a fractal.**
Colour each start by the root of z^3 = 1 that Newton's method reaches: fractal borders where all three colours meet.
Ties to the convergence theorem in the numerical course. Covered by 3Blue1Brown (2021).

**V31. Stable matching (Gale-Shapley).** [both]
At most n^2 proposals, no blocking pair; best for the proposing side, worst for the other. 2012 economics Nobel.
Codex suggests students and projects instead of marriages.

**V49. PageRank.** [Codex]
"A page is important if important pages link to it": circular, yet with teleportation the iteration is a contraction
with a unique fixed point. Strong for CS students, weaker surprise.

**V50. Four numbers keep averaging and spiral to agreement.** [Codex]
x_i' = (x_i + x_{i+1})/2 on 4 numbers: eigenvalues 1, 0, (1 +- i)/2, so a hidden 45 degree rotation while shrinking.
Introduces eigenvalues through visible behaviour; little covered.

**V52. Karatsuba: multiply faster by skipping one multiplication.** [Codex]
Three half-size products instead of four, so n^1.585 instead of n^2. Good for CS students, low emotion.

**V32. Twelve coins, three weighings.**
24 cases, 27 outcomes, so it is possible in principle; then the actual plan. The same counting gives the n log n lower
bound for sorting.

### Geometry and topology

**V33. Pick's theorem.** [both]
A = I + B/2 - 1 for any lattice polygon. Codex warns the convincing proof (rectangles, right triangles, any triangle,
gluing) takes longer than the statement.

**V51. The windmill (IMO 2011 problem 2).** [Codex]
A rotating line that changes pivot at every point it hits; start through the median point and every point is visited
infinitely often. 3Blue1Brown's treatment is outstanding; 11-12 minutes.

**V34. Sperner's lemma: fair rent and a fixed point.**
Three roommates, three rooms, one rent: there is always an envy-free split (Francis Su). Crumple a map of Armenia and
drop it on the map: one point lies exactly above itself (Brouwer). Door-counting parity proof.

**V35. A cube passes through a hole in itself, and a shape that cannot (2025).**
A cube of side up to 3 sqrt(2)/4 = 1.06 fits through a tunnel in a unit cube. Ends with the 2025 Noperthedron
(Steininger and Yurkevich): a 90-vertex convex polyhedron that provably cannot, disproving a 2017 conjecture
(computer-assisted).

**V36. The moving sofa (solved 2024).**
Compute Hammersley's sofa (pi/2 + 2/pi = 2.207) on screen; Gerver's 18-piece sofa is 2.2195; in November 2024 Jineon
Baek posted a proof that Gerver's is optimal (not yet through full peer review in the 2025 reports). Story plus one
real calculation.

## Local and timely angles

- **Secret Santa (V19)** fits December; it could go out within weeks.
- **World Cup 2026 (V7):** the album numbers are still fresh.
- **Draw Armenian shapes with epicycles:** Fourier series drawing the eternity sign or the letter Ա. 3Blue1Brown did the
  method; the Armenian picture makes it shareable here.
- **Nardi probability:** which distance is easiest to hit with two dice, how often doubles come. Very relatable in
  Armenia; the numbers depend on which nardi (long or short) is meant, so I have not computed them.

## Probably skip

- Monty Hall, the birthday paradox, 0.999... = 1, 1 + 2 + 3 + ... = -1/12: overdone and short on proof.
- Collatz, twin primes, Riemann: no solution to show (the Riemann/Lean video is its own project).
- Banach-Tarski, Kakeya: the proof does not fit in 10 minutes (Kakeya's 3D case, proved in 2025 by Hong Wang and Joshua
  Zahl, works as news, not as a solution video).
- Monte Carlo pi, colliding blocks: beautiful, but 3Blue1Brown owns them.

## Checks

Numbers I recomputed: 100 prisoners 0.3118; coupon 980 * H_980 = 7316 (1045 packs of 7); Moser 1, 2, 4, 8, 16, 31, 57;
derangements 1/e and 63% for 6 people; book overhang H_4 / 2 = 1.042; Conway half-plane weight 1.0000; Lights Out 2x3
16 solvable patterns; and by hand every Codex viewer-task answer (necklaces 14 and 8, Penney 3/4 and 7/8, Efron's dice
2/3 and 4/9, bus 8.2 and 6.25, secretary 11/24, walk 21, Calkin-Wilf 5/3, 45's five sums, Euclid (8,13), napkin 36 pi,
Pick 11, PageRank 1/4 and 3/4, averaging eigenvalues, Nim (7,11,13), chessboard XOR 6). The video links inside
`CODEX_IDEAS.md` come from Codex's searches and were not opened one by one.

## Sources

- Numberphile, "The Josephus Problem" (Daniel Erman): https://www.numberphile.com/videos/the-josephus-problem
- Peter Winkler's puzzle collection (free edition): https://math.dartmouth.edu/news-resources/electronic/puzzlebook/
- Panini 2026 album, 980 stickers: https://www.paninigroup.com/en/wc26pack-contents ; Reuters estimate via SI:
  https://www.si.com/soccer/how-much-cost-complete-panini-world-cup-2026-sticker-album
- Moving sofa, Baek's preprint: https://arxiv.org/abs/2411.19826 ; Quanta:
  https://www.quantamagazine.org/the-largest-sofa-you-can-move-around-a-corner-20250214/
- Noperthedron: https://arxiv.org/abs/2508.18475 ; https://mathworld.wolfram.com/Noperthedron.html
- SoME winners: https://www.3blue1brown.com/blog/some2 ; https://3blue1brown.substack.com/p/some3-results ;
  https://3blue1brown.substack.com/p/some4-prizes
- 3Blue1Brown puzzles index: https://www.3blue1brown.com/topics/puzzles
