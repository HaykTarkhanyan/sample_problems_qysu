"""The numbers of the brick tower video, computed (fractions and sympy), and the script itself: beats, anchors, stops, length.

Run from anywhere (about 1 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/harmonic/check_numbers.py
Prints one line per check, writes no file, exits 1 if any check fails.

1. mathematics: the tower (centres, jumps, overhangs), the two series of the slip, the groups of 1/2, the count of bricks, the
   columns against 1/x and 1/x^2, the two points of the final task, the closing question;
2. PLAN.md: every formula and every decimal of the last column belongs to its beat (FORMULAS, DECIMALS) and nothing listed is
   missing there; decimals in the "on screen" column are from the same list;
3. the numbers spoken in Armenian words (SPOKEN) are in the text and equal the computed ones after rounding;
4. every anchor stands in both languages in the order of the plan; no stop is answered before it (SPOILERS); the pauses, the
   holds and the moves with enough words over them; the time between the stops; the length.
"""
import json
import logging
import math
import re
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_harmonic.hy.json"
RATE = 710                                                                   # characters a minute, natural pauses included
GAP = 0.35                                                                   # seconds after each beat
STOPS = {"lean_ask": 6, "two_ask": 8, "slip_ask": 7, "count_ask": 8, "squares_ask": 8, "task_ask": 8}      # seconds of thinking time
HOLDS = {"tower": 1.5, "count_answer": 2, "closing": 2.5}                    # seconds without words
GAMMA = float(sp.EulerGamma)
log = logging.getLogger("check_numbers")
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def shown(v, digits):
    return f"{float(v):.{digits}f}".replace(".", ",")


def running(terms):
    out, s = [], F(0)
    for t in terms:
        s += t
        out.append(s)
    return out


H = [F(0), *running(F(1, j) for j in range(1, 1001))]                         # H[n], exact
Y = [F(0), *running(F(1, j * j) for j in range(1, 1001))]                     # 1 + 1/4 + ... + 1/n^2, exact


def h_far(n):
    """H_n for large n (Euler-Maclaurin, error below 1/(120 n^4))."""
    return math.log(n) + GAMMA + 1 / (2 * n) - 1 / (12 * n * n)


def y_far(n):
    return math.pi**2 / 6 - 1 / n + 1 / (2 * n * n) - 1 / (6 * n**3)


def first(cond, lo, hi):
    """The first n in (lo, hi] with cond(n); cond changes once from False to True there."""
    assert not cond(lo) and cond(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if cond(mid) else (mid, hi)
    return hi


def tower():
    """Built from below: the edge of the table is 0, centres[i] are the centres of the bricks, the newest brick is the last one."""
    centres, shifts, jumps, right_ends, balanced = [], [], [], [], True
    for k in range(1, 32):
        centres.append(F(-1, 2))                                              # the new brick, its end at the edge
        c = sum(centres) / k
        jumps.append(c)
        centres = [x - c for x in centres]                                    # all pushed until the common centre is at the edge
        shifts.append(-c)
        right_ends.append(centres[0] + F(1, 2))
        balanced &= sum(centres) == 0 and all(sum(centres[:j]) / j == centres[j] + F(1, 2) for j in range(1, k))
    check("hook", "one brick: the centre is over the edge when half of it is out", shifts[0] == F(1, 2) == right_ends[0])
    check("rule", "in every tower up to 31 bricks the centre of the top j bricks is exactly the end of the brick below, for every j", balanced)
    check("tower", "the new brick makes the centre jump by 1/(2k) to the left, the push has the same length (k up to 31)",
          all(-j == s == F(1, 2 * k) for k, (j, s) in enumerate(zip(jumps, shifts), 1)))
    check("two_ask", "the centres of the two bricks are at 0 and -1/2, the common one at (1 * 0 - 1/2)/2 = -1/4", (1 * F(0) - F(1, 2)) / 2 == F(-1, 4) == jumps[1])
    check("two_answer", "pushed by 1/2 the common centre is 1/4 beyond the edge: the pair falls", F(1, 2) - F(1, 4) == F(1, 4) > 0)
    check("tower", "(2 * 0 - 1/2)/3 = -1/6, (3 * 0 - 1/2)/4 = -1/8, in general ((k - 1) * 0 - 1/2)/k = -1/(2k)",
          jumps[2:4] == [F(-1, 6), F(-1, 8)] and all(((k - 1) * 0 - F(1, 2)) / k == F(-1, 2 * k) for k in range(1, 32)))
    check("tower", "the bars on the line, from the edge: 1/8 + 1/6 + 1/4 + 1/2 = 25/24", sum(shifts[3::-1]) == F(25, 24) and shifts[3::-1] == [F(1, 8), F(1, 6), F(1, 4), F(1, 2)])
    cs = [sum(centres[:j]) / j for j in range(1, 32)]
    check("rule", "each centre is over the surface where the bricks touch: from the left end of the upper to the right end of the lower brick",
          all(centres[j - 1] - F(1, 2) <= cs[j - 1] <= centres[j] + F(1, 2) and centres[j] - F(1, 2) <= cs[j - 1] for j in range(1, 31)))
    check("tower", "overhangs 1/2, 3/4, 11/12, 25/24: only with four bricks greater than 1",
          right_ends[:4] == [F(1, 2), F(3, 4), F(11, 12), F(25, 24)] and right_ends[2] < 1 < right_ends[3])
    check("tower", "the left end of the top brick is then 1/24 beyond the edge", right_ends[3] - 1 == F(1, 24) > 0)
    check("series", "the overhang of k bricks is H_k/2 (k up to 31)", all(r == H[k] / 2 for k, r in enumerate(right_ends, 1)))
    n, best = 200, True
    for j in range(2, n + 1):                                                 # brick j the farthest one, the others above it as weights
        best &= F(1, 2) + F(j - 1, 2 * j) + (H[n] - H[j]) / 2 <= H[n] / 2
    check("rule", "with one brick on each level no brick gets further than H_n/2 (bound of the build notes, n = 200)", best)


def slip():
    halves = running(F(1, 2**j) for j in range(1, 60))
    check("slip_answer", "1/2 + 1/4 + ... + 1/2^n = 1 - 1/2^n < 1, each step is half of what is left", all(
        s == 1 - F(1, 2**n) < 1 and 1 - s == F(1, 2**n) for n, s in enumerate(halves, 1)))
    check("slip_answer", "2 * 1/4 = 4 * 1/8 = 8 * 1/16 = 1/2, and so for every group of 2^m terms", all(
        2**m * F(1, 2 ** (m + 1)) == F(1, 2) for m in range(40)))
    second = [F(1, 2 ** (m + 1)) for m in range(8) for _ in range(2**m)]
    check("slip_answer", "its terms never grow and tend to 0; after m groups the sum is m/2", second == sorted(second, reverse=True)
          and all(running(second)[2 ** (m + 1) - 2] == F(m + 1, 2) for m in range(8)))
    check("slip_answer", "the first terms as shown: 1/2, 1/4, 1/4, 1/8, 1/8, 1/8, 1/8", second[:7] == [F(1, 2), *[F(1, 4)] * 2, *[F(1, 8)] * 4])
    ours = [F(1, j) for j in range(2, len(second) + 2)]
    check("blocks", "every term after the 1 is at least the term of the second series in the same place", all(a >= b for a, b in zip(ours, second)))


def groups():
    check("blocks", "1/3 > 1/4; 1/3 + 1/4 = 7/12 > 1/2", F(1, 3) > F(1, 4) and F(1, 3) + F(1, 4) == F(7, 12) > F(1, 2))
    check("blocks", "1/5 + 1/6 + 1/7 + 1/8 > 4 * 1/8 = 1/2", sum(F(1, j) for j in range(5, 9)) > 4 * F(1, 8) == F(1, 2))
    check("blocks", "1/9 + ... + 1/16 > 8 * 1/16 = 1/2", H[16] - H[8] > 8 * F(1, 16) == F(1, 2))
    check("blocks", "1/(n+1) + ... + 1/(2n) >= n/(2n) = 1/2, equal only for n = 1 (n up to 500)",
          H[2] - H[1] == F(1, 2) and all(H[2 * n] - H[n] > F(1, 2) for n in range(2, 501)))
    check("infinite", "the partial sums grow with every term, and m >= 2A gives 1 + m/2 > A; H_n > 2A gives L_n = H_n/2 > A",
          all(a < b for a, b in zip(H, H[1:])) and all(1 + F(2 * a, 2) > a for a in range(1, 100)))


def count():
    check("count_ask", "H_2 = 3/2, H_4 = 25/12 > 2; four bricks have the overhang 25/24 < 2", H[2] == F(3, 2) and H[4] == F(25, 12) > 2 > H[4] / 2)
    check("count_answer", "H_8 > 5/2, H_16 > 3, H_32 > 7/2, H_64 > 4", H[8] > F(5, 2) and H[16] > 3 and H[32] > F(7, 2) and H[64] > 4)
    check("count_answer", "H_(2^m) >= 1 + m/2 (m up to 9), equal only for m = 0 and 1; 1 + m/2 = 4 for m = 6, and 2^6 = 64",
          H[1] == 1 and H[2] == F(3, 2) and all(H[2**m] > 1 + F(m, 2) for m in range(2, 10)) and 1 + F(6, 2) == 4 and 2**6 == 64)
    check("count_answer", "31 is the first number of bricks with an overhang above 2: H_30/2 < 2 < H_31/2", H[30] / 2 < 2 < H[31] / 2)


def areas():
    x, k, n = sp.symbols("x k n", positive=True)
    check("cover", "the integral of 1/x from 1 to n is ln n", sp.simplify(sp.integrate(1 / x, (x, 1, n)) - sp.log(n)) == 0)
    check("cover", "1/(k+1) < ln((k+1)/k) < 1/k (k up to 1000): columns above the graph, shifted ones below",
          all(1 / (j + 1) < math.log((j + 1) / j) < 1 / j for j in range(1, 1001)))
    check("cover", "H_n > ln(n+1) > ln n (n up to 1000)", all(float(H[j]) > math.log(j + 1) > math.log(j) for j in range(1, 1001)))
    check("fit", "1/2 + ... + 1/n <= ln n, so ln n < H_n <= 1 + ln n (n up to 1000), equal only for n = 1",
          H[1] == 1 and all(float(H[j]) - 1 < math.log(j) - 1e-9 for j in range(2, 1001)))
    check("fit", "for 1000 terms: 6,9 < ln 1000 < ln 1001 < H < 1 + ln 1000 < 8", 6.9 < math.log(1000) < math.log(1001) < H[1000] < 1 + math.log(1000) < 8)
    check("squares_ask", "the integral of 1/x^2 from 1 to n is 1 - 1/n < 1", sp.simplify(sp.integrate(1 / x**2, (x, 1, n)) - (1 - 1 / n)) == 0)
    step = sp.simplify(sp.integrate(1 / x**2, (x, k, k + 1)))
    check("squares_answer", "1/(k+1)^2 < the integral from k to k+1 = 1/(k(k+1)) < 1/k^2", sp.simplify(step - 1 / (k * (k + 1))) == 0
          and all(F(1, (j + 1) ** 2) < F(1, j * (j + 1)) < F(1, j * j) for j in range(1, 1000)))
    check("squares_answer", "1 + 1/4 + ... + 1/n^2 <= 2 - 1/n < 2 (n up to 1000), the same bound as with 1/(k(k-1))",
          all(Y[j] <= 2 - F(1, j) < 2 for j in range(1, 1001)) and 1 + sum(F(1, j * (j - 1)) for j in range(2, 301)) == 2 - F(1, 300))
    check("stops", "the likely wrong answer 1 of stop 5 is refuted by two terms: 1 + 1/4 > 1", Y[2] == F(5, 4) > 1)
    f = lambda t: 1 / (1 + t) + math.exp(-t)                                  # any positive decreasing function: here one that is neither
    area = lambda b: math.log((1 + b) / 2) + math.exp(-1) - math.exp(-b)
    check("test", "integral from 1 to n+1 <= S_n <= f(1) + integral from 1 to n, tried on f(x) = 1/(1+x) + e^-x (n up to 300)",
          all(area(n_ + 1) <= sum(f(j) for j in range(1, n_ + 1)) <= f(1) + area(n_) + 1e-12 for n_ in range(1, 301)))
    check("test", "from 1 to infinity: 1 for 1/x^2, infinite for 1/x",
          sp.integrate(1 / x**2, (x, 1, sp.oo)) == 1 and sp.integrate(1 / x, (x, 1, sp.oo)) == sp.oo)
    check("squares_answer", "the reciprocals of the squares in the voice: 1, 1/4, 1/9, 1/16", [F(1, j * j) for j in (1, 2, 3, 4)] == [1, F(1, 4), F(1, 9), F(1, 16)])


def points():
    check("task_ask", "the formulas for large n agree with the exact sums at 1000", abs(h_far(1000) - float(H[1000])) < 1e-12 and abs(y_far(1000) - float(Y[1000])) < 1e-12)
    check("task_ask", "after 1000 steps: first point below 1, second above 1,5", H[1000] / 10 < 1 and Y[1000] > F(3, 2))
    check("task_ask", "up to there the first one is behind at every step", all(H[j] / 10 < Y[j] for j in range(1, 1001)))
    ahead = first(lambda j: h_far(j) / 10 > y_far(j), 1000, 10**8)
    check("task_answer", f"it is ahead from step {ahead} on, at {h_far(ahead) / 10:.4f}; from step 11 on its steps are the longer ones, so it stays ahead",
          ahead == 7819442 and F(1, 100) == F(1, 10 * 10) and all(F(1, 10 * j) > F(1, j * j) for j in range(11, 1000))
          and h_far(ahead - 1) / 10 - y_far(ahead - 1) < -1e-9 and h_far(ahead) / 10 - y_far(ahead) > 1e-9)
    twenty = first(lambda j: h_far(j) > 20, 1000, 10**9)
    check("task_answer", f"H_n passes 20 at step {twenty}, then x_n > 2 > y_n; fewer than 273 million, but 272 million are not enough (x = {h_far(272 * 10**6) / 10:.5f})",
          twenty == 272400600 < 273 * 10**6 and y_far(twenty) < 2 and h_far(272 * 10**6) < 20)
    check("task_answer", "at a thousand million steps the point is at 2,13, clearly right of the wall", shown(h_far(10**9) / 10, 2) == "2,13")


def closing():
    crossed = [9, 19, 91]
    check("closing", "the terms with a stroke are the ones with a digit 9, up to 20 no others", [j for j in range(1, 21) if "9" in str(j)] + [91] == crossed and "9" in "91")
    part = sum(1 / j for j in range(1, 100000) if "9" not in str(j))
    check("closing", f"d-digit numbers without 9: at most 8 * 9^(d-1) terms, each at most 1/10^(d-1), together below 80 (up to 99999: {part:.2f}); never shown",
          abs(8 / (1 - 0.9) - 80) < 1e-9 and part < 80)


# formulas in backticks each beat may show in the last column (spaces removed); each is the subject of a check above, a definition
# or a question
FORMULAS = {
    "hook": "1/2",
    "lean_ask": "L 1 L<1 L<2",
    "rule": "",
    "two_ask": "1/2",
    "two_answer": "1/4 -1/2 (1·0-1/2)/2=-1/4 L_2=1/2+1/4=3/4",
    "tower": "-1/2 (2·0-1/2)/3=-1/6 (3·0-1/2)/4=-1/8 L_4=1/8+1/6+1/4+1/2=25/24>1",
    "series": "((k-1)·0-1/2)/k=-1/(2k) 1/2+1/4+1/6+...=1/2·(1+1/2+1/3+...) H_n=1+1/2+1/3+...+1/n L_n=1/2·H_n",
    "slip_ask": "a_k>0 a_k→0",
    "slip_answer": "1/2,1/4,1/8,1/16,...→0 1/2,1/4,1/4,1/8,1/8,1/8,1/8,...→0 1/2+1/4+...+1/2^n=1-1/2^n<1 2·1/4=1/2 4·1/8=1/2 8·1/16=1/2 m·1/2→+∞",
    "blocks": "1/3>1/4 H_2=1+1/2 H_4>1+2·1/2 H_8>1+3·1/2 H_{16}>1+4·1/2 H_{2^m}>=1+m·1/2 1/(n+1)+...+1/(2n)>=n·1/(2n)=1/2",
    "infinite": "H_{2^m}>=1+m·1/2 H_{n+1}>H_n H_n→+∞ >=1/2 H_n>2A⇒L_n>A",
    "count_ask": "L_n=1/2·H_n =3/2 >2 +1/2 L_n>2",
    "count_answer": "H_n>4 L_n=1/2·H_n >5/2 >3 >7/2 >4 L_{31}≈ L_{30}<2<L_{31}",
    "cover": r"y=1/x \int_1^ndx/x=lnn H_n>lnn H_n>ln(n+1)",
    "fit": "1/2+...+1/n<=lnn 1 lnn<H_n<=1+lnn ln1001<H_{1000}<1+ln1000",
    "squares_ask": r"Q_n=1+1/4+...+1/n^2 y=1/x^2 \int_1^ndx/x^2=1-1/n<1 Q_n<=",
    "squares_answer": "2 Q_n<=1+(1-1/n)<2",
    "test": r"y=f(x) [1,+\infty) a_k=f(k) S_n=a_1+...+a_n \int_1^{n+1}f(x)dx<=S_n S_n<=f(1)+\int_1^nf(x)dx 1/x^2 1/x",
    "task_ask": "x_n=1/10·(1+1/2+...+1/n) y_n=1+1/4+...+1/n^2 n=1000",
    "task_answer": "y_n<2 H_n>20⇒x_n>2 x_n>2>y_n n=272400600",
    "takeaway": "a_k>0 a_k→0 1/(n+1)+...+1/(2n)>=1/2 H_n→+∞ lnn<H_n<=1+lnn 1+1/4+...+1/n^2<2",
    "closing": "1/9 1/19 1/91",
}
# decimals of each beat as they are shown
DECIMALS = {"count_answer": "2,01", "fit": "6,909 7,485 7,908", "task_ask": "0,75 1,64"}


def values():
    """What the decimals are, in the order of DECIMALS."""
    return {"count_answer": [H[31] / 2], "fit": [math.log(1001), H[1000], 1 + math.log(1000)], "task_ask": [H[1000] / 10, Y[1000]]}


# numbers the voice says in words: (beat, words, number said, exact value, places it is rounded to; None: exactly equal)
SPOKEN = [
    ("two_ask", "ներքևի աղյուսինը՝ մեկ երկրորդով ձախ", F(1, 2), F(1, 2), None),
    ("two_answer", "Մեկ քառորդով։", F(1, 4), (0 + F(1, 2)) / 2, None),
    ("two_answer", "Ելուստն արդեն երեք քառորդ է", F(3, 4), H[2] / 2, None),
    ("tower", "Բաժանում ենք երեքի. ընդհանուր կենտրոնը շարժվում է ձախ մեկ վեցերորդով", F(1, 6), F(1, 2) / 3, None),
    ("tower", "բաժանում ենք չորսի՝ մեկ ութերորդ", F(1, 8), F(1, 2) / 4, None),
    ("tower", "քսանհինգ քսանչորսերորդ են, մեկից մեծ", F(25, 24), H[4] / 2, None),
    ("slip_answer", "երկու հատ մեկ քառորդ, չորս հատ մեկ ութերորդ", F(1, 2), 2 * F(1, 4), None),
    ("blocks", "Հաջորդ չորսից ամեն մեկն առնվազն մեկ ութերորդ է", F(1, 8), min(F(1, j) for j in range(5, 9)), None),
    ("count_ask", "Երկու աղյուսի դեպքում գումարը մեկուկես է", F(3, 2), H[2], None),
    ("count_ask", "գումարն արդեն մեծ է երկուսից", 2, 1 + F(2, 2), None),
    ("count_answer", "Վաթսունչորսի։ Գումարը պետք է մեծ լինի չորսից", 64, 2 ** (2 * (2 * 2 - 1)), None),
    ("count_answer", "Ութ աղյուսի դեպքում այն մեծ է երկուսուկեսից, տասնվեցի՝ երեքից, երեսուներկուսի՝ երեքուկեսից, վաթսունչորսի՝ չորսից", 4, 1 + F(6, 2), None),
    ("count_answer", "բավական է արդեն երեսունմեկը", 31, next(n for n in range(1, 100) if H[n] / 2 > 2), None),
    ("fit", "վեց ամբողջ ինը տասնորդականի և ութի միջև", 6.9, math.log(1000), 1),
    ("squares_ask", "մեկ, մեկ քառորդ, մեկ իններորդ, մեկ տասնվեցերորդ", F(1, 16), F(1, 4**2), None),
    ("squares_answer", "Երկուսը։", 2, 1 + 1, None),
    ("task_ask", "տասն անգամ փոքրացրած", 10, 10, None),
    ("task_ask", "Հազար քայլից հետո", 1000, 1000, None),
    ("task_answer", "մեծ են քսանից, և առաջին կետն արդեն երկուսից աջ է", 2, F(20, 10), None),
    ("task_answer", "երկու հարյուր յոթանասուներեք միլիոնից պակաս քայլ", 273, math.ceil(272.4006), None),
]

# what must not be seen or heard before a stop is over: (first beat where it may come, Armenian words, entries of the last column)
SPOILERS = [
    ("two_answer", ["քառորդ"], ["1/4", "(1·0-1/2)/2=-1/4", "L_2=1/2+1/4=3/4"]),
    ("tower", ["մեկից մեծ", "ամբողջությամբ"], ["L_4=1/8+1/6+1/4+1/2=25/24>1"]),
    ("infinite", ["երրորդ տարբերակը", "անվերջ է"], ["H_n→+∞", "H_n>2A⇒L_n>A"]),
    ("slip_answer", ["խումբ", "խմբ", "անվերջ"], ["m·1/2→+∞", "4·1/8=1/2", "1/2+1/4+...+1/2^n=1-1/2^n<1"]),
    ("count_answer", ["աթսունչորս", "երեսունմեկ", "տասնվեցի"], [">5/2", ">4", "H_n>4", "L_{30}<2<L_{31}", "2,01"]),
    ("squares_answer", ["Երկուսը։", "զուգամետ", "հայտանիշ"], ["Q_n<=1+(1-1/n)<2", "2"]),
    ("task_answer", ["քսանից", "այն կողմ", "միլիոն"], ["y_n<2", "H_n>20⇒x_n>2", "x_n>2>y_n"]),
]
NEVER = ["ութսուն", "80", "<+∞"]                                               # the answer of the closing question, in no beat

# the moves with the most to show: (beat, from these words, to these words; None: to the end with the hold, seconds they need)
MOVES = [
    ("hook", "հրենք աղյուսը", "Եվս մի քիչ", 4),                      # the push to the middle, the measure
    ("hook", "Եվս մի քիչ", "շա՞տ են", 1.8),                          # the brick tips and falls
    ("rule", "Դնենք այն", "Կառուցենք ներքևից", 4),                    # two bricks and their centre move to the end of the support
    ("two_ask", "Տակը դնենք", "Վերևի աղյուսի կենտրոնը", 2.5),        # the second brick comes in, the first goes up
    ("two_answer", "մեջտեղում", "Հրում ենք", 0.8),
    ("two_answer", "Հրում ենք", "Ելուստն արդեն", 2),                 # the push
    ("tower", "Երրորդ աղյուսը", "նորինը", 4),                        # brick 3 comes in
    ("tower", "Բաժանում ենք երեքի", "հրում ենք աջ", 4),              # the discs glide together
    ("tower", "Չորրորդի դեպքում", "Բոլոր տեղաշարժերը", 4),           # brick 4: in, glide, push
    ("tower", "Բոլոր տեղաշարժերը", "ամբողջությամբ սեղանից", 5),      # four bars fall onto the line
    ("tower", "ամբողջությամբ սեղանից", None, 5),
    ("series", "Բոլոր տեղաշարժերից", "հարմոնիկ շարքը", 4),           # the bars leave the tower, stand up and double
    ("slip_answer", "Առաջինում ամեն", "Երկրորդում՝ մեկ", 7),
    ("slip_answer", "Երկրորդում՝ մեկ", "ճիշտ մեկ երկրորդ", 6),       # 1 + 2 + 4 + 8 tiles
    ("blocks", "Մեկ երրորդը մեծ է", "Հաջորդ չորսից", 6),             # 1/3 stands on 1/4
    ("blocks", "Հաջորդ չորսից", "Հաջորդ ութը", 6),                   # four stack up
    ("blocks", "Հաջորդ ութը", None, 6),                              # eight stack up, the general line
    ("infinite", "ինչ թիվ էլ ասեք", "ելուստը՝ նույնպես", 4),         # the pile passes the level twice
    ("count_answer", "Իսկ իրականում", None, 6),                      # the zoom, the measure
    ("cover", "Սյուները միասին", "լոգարիթմ էն է", 6),                # the graph and the area
    ("cover", "դրանից մեծ է", None, 1),
    ("fit", "տեղաշարժենք մեկով", "Բացի առաջինից", 1.5),              # all columns move by one
    ("fit", "Հազար անդամի", None, 4),                                # three numbers
    ("squares_answer", "Տեղաշարժենք սյուները", "մնացածը միասին", 3),
    ("test", "նախ ծածկում են", "Ուրեմն գումարն", 5),                 # both positions
    ("test", "Ուրեմն գումարն", None, 8),                             # the two bounds, the two rows
    ("task_ask", "Առաջինի քայլերը", "Հազար քայլից հետո", 7),
    ("task_answer", "մասնակի գումարներն", "երկուսից աջ է", 5),       # the counter from 1000 to 272 million
]


def beats():
    """(key, English, on screen, numbers) of every row of the beats table."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip() for q in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def ticked(numbers):
    return {re.sub(r"\s", "", q) for q in re.findall(r"`([^`]+)`", numbers)}


def plan_numbers(rows):
    val = values()
    for beat, want in DECIMALS.items():
        w = want.split()
        check(beat, f"computed: {want}", len(w) == len(val[beat]) and all(
            shown(v, len(d.split(",")[1])) == d for d, v in zip(w, val[beat])))
    dec = r"(?<![\w,])-?\d+,\d+(?![\d,])(?! s\b)"
    for beat, _, screen, numbers in rows:
        ticks, want = ticked(numbers), set(FORMULAS.get(beat, "").split())
        check(beat, f"last column, formulas: {len(ticks)}" + (f", differing: {sorted(ticks ^ want)}" if ticks != want else ""), ticks == want)
        used = ticked(screen)
        check(beat, f"formulas of the screen column are in the last one{': ' + str(sorted(used - ticks)) if used - ticks else ''}", used <= ticks)
        rest = set(re.findall(dec, re.sub(r"`[^`]+`", "", numbers)))
        listed = set(DECIMALS.get(beat, "").split())
        check(beat, f"last column, decimals: {len(rest)}" + (f", differing: {sorted(rest ^ listed)}" if rest != listed else ""), rest == listed)
        extra = set(re.findall(dec, screen)) - listed
        check(beat, f"decimals in the screen column are the same ones{': ' + str(sorted(extra)) if extra else ''}", not extra)


def spoken_numbers(text):
    for beat, words, said, value, places in SPOKEN:
        ok = said == value if places is None else abs(float(value) - float(said)) <= 0.5 * 10**-places
        check(beat, f"the voice says {said}: «{words}»", ok and words in text[beat])
    check("narration", "no Latin letters and no digits in the text", not re.search(r"[A-Za-z0-9]", "".join(text.values())))


def anchors(rows, text):
    check("plan", f"the {len(rows)} beats of PLAN.md are the beats of the narration, in the same order", [r[0] for r in rows] == list(text))
    pairs = 0
    for beat, english, screen, _ in rows:
        at_en = at_hy = -1
        for en, hy in re.findall(r'"([^"]+)" \[([^\]]+)\]', screen):
            pairs += 1
            i, j = english.find(en, at_en + 1), text.get(beat, "").find(hy, at_hy + 1)
            if i < 0 or j < 0:
                check(beat, f'anchor "{en}" [{hy}]{" missing or out of order in the English" if i < 0 else ""}'
                            f'{" missing or out of order in the Armenian" if j < 0 else ""}', False)
            at_en, at_hy = max(at_en, i), max(at_hy, j)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 110)


def spoilers(rows, text):
    keys = list(text)
    for beat, words, entries in SPOILERS:
        before = keys[: keys.index(beat)]
        heard = [(b, w) for b in before for w in words if w in text[b]]
        seen = [(b, e) for b, _, _, numbers in rows if b in before for e in entries if e in ticked(numbers) | set(re.findall(r"\d+,\d+", numbers))]
        check(beat, f"nothing of the answer is heard or listed before it{': ' + str(heard + seen) if heard or seen else ''}", not heard and not seen)
    check("closing", "the answer of the closing question is nowhere in the voice or in the list of numbers",
          not any(w in t for w in NEVER for t in text.values()) and not any(w in ticked(r[3]) or f" {w}" in r[3] for w in NEVER for r in rows))


def moves(text):
    for beat, start, end, need in MOVES:
        t = text[beat]
        i = t.find(start)
        j = len(t) if end is None else t.find(end, i + 1)
        have = (j - i) / RATE * 60 + (HOLDS.get(beat, 0) if end is None else 0)
        check(beat, f"«{start}» to {'the end' if end is None else f'«{end}»'}: {have:.1f} s, needs {need}", 0 <= i < j and have >= need)


def stops_and_length(rows, text):
    screen = {r[0]: r[2] for r in rows}
    asks = [b for b, t in text.items() if "Դադար տվեք" in t]
    check("stops", f"the {len(asks)} beats that say «Դադար տվեք» are the stops of the plan (at least four)", asks == list(STOPS) and len(asks) >= 4)
    check("stops", "each stop ends its beat and gives 5 to 8 s", all(
        text[b].rstrip("։").rfind("Դադար տվեք") > text[b].rstrip("։").rfind("։") for b in asks) and all(5 <= s <= 8 for s in STOPS.values()))
    for b, s in STOPS.items():
        check("stops", f"{b}: the plan shows the sign at the words and gives the full {s} s after them",
              f'At "Pause the video" [Դադար տվեք] the pause sign, then {s} s of thinking time' in screen[b])
    comma = lambda v: f"{v:g}".replace(".", ",")
    held = {b: re.findall(r"(?:held|Held|Then) (\d+(?:,\d+)?) s", r) for b, r in screen.items()}
    check("holds", "the holds are written in the plan, and no other ones", all(v == ([comma(HOLDS[b])] if b in HOLDS else []) for b, v in held.items()))
    plan, t, last = PLAN.read_text(encoding="utf-8"), 0.0, 0.0
    for key, words in text.items():
        t += len(words) / RATE * 60
        if key in STOPS:
            gap = t - last
            check("stops", f"{key}: {gap:.0f} s after the one before (at most 150; the table of the stops says the same)",
                  gap <= 150 and re.search(rf"\| `{key}` \| {gap:.0f} s", plan))
            t += STOPS[key]
            last = t
        t += HOLDS.get(key, 0) + GAP
    size = sum(map(len, text.values()))
    mmss = lambda s: f"{int(round(s)) // 60}:{int(round(s)) % 60:02d}"
    silent = sum(STOPS.values()) + sum(HOLDS.values()) + GAP * len(text)
    log.info(f"narration: {len(text)} beats, {size} characters, {mmss(size / RATE * 60)} of voice at {RATE} characters a minute; "
             f"{sum(STOPS.values())} s of thinking time, {sum(HOLDS.values()):g} s of holds, {GAP * len(text):g} s between the beats: {mmss(t)}; "
             f"9:00 is reached at {size / (540 - silent) * 60:.0f} characters a minute")
    check("length", "the numbers in PLAN.md are these", all(s in plan for s in (
        f"{len(text)} beats, {size} Armenian characters: {mmss(size / RATE * 60)}", f"**{mmss(t)} with everything**",
        f"about {size / (540 - silent) * 60:.0f} characters a minute")))
    check("length", "16 to 22 beats, 7 to 9 minutes with all pauses", 16 <= len(text) <= 22 and 420 <= t <= 540)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    rows = beats()
    for part in (tower, slip, groups, count, areas, points, closing):
        part()
    plan_numbers(rows)
    spoken_numbers(text)
    anchors(rows, text)
    spoilers(rows, text)
    moves(text)
    stops_and_length(rows, text)
    for beat, what in fails:
        log.error(f"FAILED [{beat}] {what}")
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
