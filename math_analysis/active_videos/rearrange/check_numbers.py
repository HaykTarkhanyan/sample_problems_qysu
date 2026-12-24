"""The numbers of the rearrangement video, computed (fractions and sympy), and the script itself: beats, anchors, stops, length.

Run from anywhere (about 3 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/rearrange/check_numbers.py
Prints one line per check, writes no file, exits 1 if any check fails.

1. mathematics: the usual order, "one plus, two minus" = half, the steered walks (1,5; 0; 1 for the squares), the groups of a
   quarter, P and Q, the three series of the final task;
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
NARRATION = ROOT / "animations" / "narration" / "ma_rearrange.hy.json"
RATE = 710                                                                   # characters a minute, natural pauses included
GAP = 0.35                                                                   # seconds after each beat
STOPS = {"reorder_ask": 6, "steer_ask": 8, "hundred_ask": 7, "slip_ask": 8, "task_ask": 8}      # seconds of thinking time
HOLDS = {"reorder_answer": 2, "run": 2, "riemann": 1, "closing": 2.5}        # seconds without words
log = logging.getLogger("check_numbers")
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def shown(v, digits):
    return f"{float(v):.{digits}f}".replace(".", ",")


def steer(target, plus, minus, n):
    """The rule of the video: while the sum is at most the target take the next plus, otherwise the next minus.
    plus(k), minus(k) are the sizes of the k-th terms, k = 1, 2, ...; returns [(term, partial sum)]."""
    p = q = 1
    s, out = 0 * target, []
    for _ in range(n):
        if s <= target:
            a, p = plus(p), p + 1
        else:
            a, q = -minus(q), q + 1
        s += a
        out.append((a, s))
    return out


def signs(walk):
    return "".join("+" if a > 0 else "-" for a, _ in walk)


def odd(k):
    return F(1, 2 * k - 1)


def even(k):
    return F(1, 2 * k)


def usual(n):
    return sum(F((-1) ** (k + 1), k) for k in range(1, n + 1))


def new_order(groups):
    """One plus, two minus: the terms of the first groups."""
    return [t for k in range(1, groups + 1) for t in (odd(k), -even(2 * k - 1), -even(2 * k))]


def sums(terms):
    out, s = [], F(0)
    for t in terms:
        s += t
        out.append(s)
    return out


WALK = steer(F(3, 2), odd, even, 60)                                          # the walk of steer_ask, steer_answer, run
SQUARES = steer(F(1), lambda k: odd(k) ** 2, lambda k: even(k) ** 2, 60)      # the friend's walk
P, Q = math.pi**2 / 8, math.pi**2 / 24                                        # all plus, all minus terms of 1 - 1/4 + 1/9 - ...
k = sp.symbols("k", integer=True, positive=True)


def orders():
    check("hook", "the ten numbers give 1627/2520", usual(10) == F(1627, 2520))
    check("walker", "the first partial sums are 1, 1/2, 5/6, 7/12; the sum of the series is ln 2",
          [usual(n) for n in (1, 2, 3, 4)] == [1, F(1, 2), F(5, 6), F(7, 12)]
          and sp.summation((-1) ** (k + 1) / k, (k, 1, sp.oo)) == sp.log(2))
    a = [usual(n) for n in range(1, 402)]
    check("walker", "the odd partial sums fall, the even ones rise, every even one is below every odd one, distance 1/(2n+1) (n up to 200)",
          all(x > y for x, y in zip(a[0::2], a[2::2])) and all(x < y for x, y in zip(a[1::2], a[3::2])) and max(a[1::2]) < min(a[0::2])
          and all(a[2 * n] - a[2 * n - 1] == F(1, 2 * n + 1) for n in range(1, 201)))
    row = new_order(200)
    check("reorder_ask", "the new row starts 1 - 1/2 - 1/4 + 1/3 - 1/6 - 1/8", row[:6] == [1, F(-1, 2), F(-1, 4), F(1, 3), F(-1, 6), F(-1, 8)])
    check("reorder_ask", "after 200 groups exactly the first 200 plus and the first 400 minus terms have been used, each once",
          sorted(row) == sorted([odd(j) for j in range(1, 201)] + [-even(j) for j in range(1, 401)]) and len(set(row)) == 600)
    check("reorder_answer", "1 - 1/2 = 1/2, 1/3 - 1/6 = 1/6, 1/5 - 1/10 = 1/10",
          [odd(j) - even(2 * j - 1) for j in (1, 2, 3)] == [F(1, 2), F(1, 6), F(1, 10)])
    group = 1 / (2 * k - 1) - 1 / (4 * k - 2) - 1 / (4 * k)
    check("reorder_answer", "every group is half of the pair 1/(2k-1) - 1/(2k), so A'_(3n) = A_(2n)/2 (also added up to n = 200)",
          sp.simplify(group - (1 / (2 * k - 1) - 1 / (2 * k)) / 2) == 0
          and all(s == usual(2 * n) / 2 for n, s in enumerate(sums(row)[2::3][:60], 1)) and sums(row)[-1] == usual(400) / 2)
    check("stops", "two minuses together are smaller than the plus before them: 1/(2k-1) - 1/(4k-2) - 1/(4k) = 1/(4k(2k-1)) > 0",
          sp.simplify(group - 1 / (4 * k * (2 * k - 1))) == 0)
    s = [F(0)] + sums(row)
    check("reorder_answer", "after n whole groups the next one or two terms add 1/(2n+1) or 1/(4n+2) (n up to 199), so all of A'_n goes to A/2",
          all(s[3 * n + 1] - s[3 * n] == F(1, 2 * n + 1) and s[3 * n + 2] - s[3 * n] == F(1, 4 * n + 2) for n in range(1, 200)))


def s400(walk, i):
    return walk[i][1]


def steering():
    s = [v for _, v in WALK]
    check("steer_answer", "the first five steps are + + + - +: only the fourth goes to the left", signs(WALK)[:5] == "+++-+")
    check("steer_answer", "before step 3 the point is at 4/3 <= 3/2, so the rule says plus; after it 23/15 > 3/2",
          s[1] == F(4, 3) <= F(3, 2) < s[2] == F(23, 15))
    check("run", "after the fifth step four plus steps up to 1/15 pass 1,5, then -1/4, five plus, -1/6",
          signs(WALK)[5:16] == "++++-+++++-" and WALK[8][0] == F(1, 15) and WALK[9][0] == F(-1, 4) and WALK[15][0] == F(-1, 6))
    check("run", "up to step 60 every later block is five plus, one minus", signs(WALK)[4:58] == "+++++-" * 9)
    long = signs(steer(1.5, lambda j: 1 / (2 * j - 1), lambda j: 1 / (2 * j), 20000))
    blocks = [len(b) for b in long.split("-")[1:-1]]
    six = 5 + sum(b + 1 for b in blocks[: blocks.index(6)])                     # the first step of the first block of six
    check("run", f"but not for ever: the block that starts at step {six} is the first one with six plus (never say 'always 5')",
          set(blocks) == {5, 6} and six > 60 and long[six - 1: six + 6] == "++++++-")
    crossed = [i for i in range(1, 60) if (s[i] > F(3, 2)) != (s[i - 1] > F(3, 2))]
    swing = [abs(s[i] - F(3, 2)) for i in crossed]
    check("run", "in the steps shown each swing to the right is smaller than the one before, to the left as well",
          all(a > b for side in (swing[0::2], swing[1::2]) for a, b in zip(side, side[1:])))
    walk = steer(F(3, 2), odd, even, 400)
    last, ok = None, True
    for i in range(1, 400):
        if (walk[i][1] > F(3, 2)) != (walk[i - 1][1] > F(3, 2)):
            last = abs(walk[i][0])
        ok &= last is None or abs(walk[i][1] - F(3, 2)) <= last
    check("overshoot", "from step 3 on the distance to 1,5 is at most the last step that crossed it (400 steps, exact)", ok and crossed[0] == 2)
    check("overshoot", "step 9: 1/15 > A'_9 - 3/2 > 0; step 10: 1/4 > 3/2 - A'_10 > 0", F(1, 15) > s[8] - F(3, 2) > 0
          and WALK[9][0] == F(-1, 4) and F(1, 4) > F(3, 2) - s[9] > 0)
    eps = F(1, 10)
    start = next(i for i in range(1, 400) if (s400(walk, i) > F(3, 2)) != (s400(walk, i - 1) > F(3, 2)) and all(abs(a) < eps for a, _ in walk[i:]))
    check("why_all", f"with eps = 1/10 the crossing at step {start + 1} is the first after which all steps are shorter: every later row ends in the strip",
          start + 1 == 33 and all(abs(v - F(3, 2)) < eps for _, v in walk[start:]))

    zero = steer(F(0), odd, even, 400)
    check("riemann", "steering to 0 starts 1 - 1/2 - 1/4 - 1/6 - 1/8 + 1/3 and repeats one plus, four minus (400 steps)",
          [a for a, _ in zero[:6]] == [1, F(-1, 2), F(-1, 4), F(-1, 6), F(-1, 8), F(1, 3)] and signs(zero) == "+----" * 80)
    # for every k: E_k = sum after k groups, B_k = E_k + 1/(8k) = sum before the last minus of group k. E rises to 0, B falls to 0,
    # so E_k < 0 < B_k: after four minuses, and never earlier, the point is at 0 or to the left of it. The limit is 0 because E_k is
    # H_(2k) - H_k/2 - H_(4k)/2 and ln(2k) - (ln k)/2 - (ln 4k)/2 = 0.
    up = sp.together(1 / (2 * k + 1) - sum(1 / (4 * k + j) for j in (1, 2, 3, 4)) / 2)
    down = sp.together(up + 1 / (8 * (k + 1)) - 1 / (8 * k))
    j = sp.symbols("j", nonnegative=True)
    positive = lambda e: all(c > 0 for q in sp.fraction(sp.factor(e.subs(k, j + 1))) for c in sp.Poly(sp.expand(q), j).all_coeffs())
    check("riemann", "and it does so for ever: E_(k+1) > E_k, B_(k+1) < B_k for all k, both go to 0", positive(up) and positive(-down)
          and sp.simplify(sp.expand_log(sp.log(2 * k) - sp.log(k) / 2 - sp.log(4 * k) / 2)) == 0)


def supplies():
    check("hundred_ask", "the 1st, 10th, 100th, 1000th positive term are 1, 1/19, 1/199, 1/1999",
          [odd(n) for n in (1, 10, 100, 1000)] == [1, F(1, 19), F(1, 199), F(1, 1999)])
    groups = [[odd(n) for n in range(2**m + 1, 2 ** (m + 1) + 1)] for m in range(10)]
    check("hundred_answer", "groups of 1, 2, 4, ... positive terms after the 1: 1/3; 1/5, 1/7; 1/9 ... 1/15",
          groups[0] == [F(1, 3)] and groups[1] == [F(1, 5), F(1, 7)] and groups[2] == [F(1, 9), F(1, 11), F(1, 13), F(1, 15)]
          and [t for g in groups for t in g] == [odd(n) for n in range(2, 1025)])
    check("hundred_answer", "in group m every term is greater than 1/(4*2^m), so the group is greater than 1/4 (m = 0..9)",
          all(len(g) == 2**m and min(g) > F(1, 4 * 2**m) for m, g in enumerate(groups)) and all(sum(g) > F(1, 4) for g in groups))
    minus = [[even(n) for n in range(2**m + 1, 2 ** (m + 1) + 1)] for m in range(10)]
    check("why_all", "the same for the negative ones: 1/6 + 1/8 > 1/4 and every later group", minus[1] == [F(1, 6), F(1, 8)]
          and F(1, 6) + F(1, 8) > F(1, 4) and all(sum(g) > F(1, 4) for g in minus[1:]))
    P_, Q_ = sums([odd(n) for n in range(1, 402)]), sums([even(n) for n in range(1, 401)])
    check("why_all", "term by term 1/(2j) > 1/(2j+1), so Q_m > P_(m+1) - 1 (m up to 400)", all(even(n) > odd(n + 1) for n in range(1, 401))
          and all(Q_[m - 1] > P_[m] - 1 for m in range(1, 401)))
    guess = lambda n: math.log(n) / 2 + math.log(2) + float(sp.EulerGamma) / 2
    exact = float(sum(odd(n) for n in range(1, 401)))
    power = float((200 - 2 * sp.log(2) - sp.EulerGamma) / sp.log(10))
    check("hundred_answer", f"P_k = (ln k)/2 + ln 2 + gamma/2 + small: at k = 400 off by {abs(exact - guess(400)):.0e}; it is 100 at 10^{power:.2f}",
          abs(exact - guess(400)) < 1e-6 and round(power) == 86)


def squares():
    check("dirichlet", "P = pi^2/8, Q = pi^2/24, P - Q = pi^2/12",
          sp.summation(1 / (2 * k - 1) ** 2, (k, 1, sp.oo)).equals(sp.pi**2 / 8) and sp.summation(1 / (2 * k) ** 2, (k, 1, sp.oo)) == sp.pi**2 / 24)
    check("slip_ask", "the friend's first three steps: +1 (at 1 the rule still says plus), +1/9, -1/4: 1, 10/9, 31/36",
          [a for a, _ in SQUARES[:3]] == [1, F(1, 9), F(-1, 4)] and [s for _, s in SQUARES[:3]] == [1, F(10, 9), F(31, 36)])
    left, needed = P - 10 / 9, 5 / 36
    check("slip_answer", "left 0,1226 < needed 5/36 = 0,1389, so from step 4 on only plus steps, and 1/16 is never used",
          left < needed and 1 - F(31, 36) == F(5, 36) and signs(SQUARES)[2:] == "-" + "+" * 57)
    check("slip_answer", "with two decimals the shown numbers fit: 1,23 - 1,11 = 0,12; 0,86 + 0,12 = 0,98; 1 - 0,86 = 0,14; 1,23 - 0,41 = 0,82",
          [round(v, 2) for v in (P, 10 / 9, left, 31 / 36, 31 / 36 + left, needed, Q, P - Q)] == [1.23, 1.11, 0.12, 0.86, 0.98, 0.14, 0.41, 0.82])
    check("slip_answer", "with three they would not: 1,234 - 0,411 = 0,823, shown 0,822", round(round(P, 3) - round(Q, 3), 3) != round(P - Q, 3))
    check("stops", "the likely wrong answer of stop 4, '0,23 is left', would say yes: 0,86 + 0,23 > 1", 31 / 36 + (P - 1) > 1)


    order = [2, 0, 5, 1, 3, 7, 4, 6]                                         # the order in which the strip lights up (scene)
    lit, K = [], 4
    for i in order:
        lit.append(i)
        if set(range(K)) <= set(lit):
            part = sum(odd(j + 1) ** 2 for j in lit)
            check("dirichlet", f"strip: after {len(lit)} of its steps the first {K} are lit, P_K <= P'_n <= P", len(lit) >= 5
                  and sum(odd(j + 1) ** 2 for j in range(K)) <= part <= P)
            break


def task():
    first = steer(F(3, 2), lambda n: F(1, 4 * n - 3), lambda n: F(1, 4 * n - 1), 60)
    check("task_answer", "series 1 (1/(2n-1)) to 1,5: over the mark at step 7, then back by 1/3", signs(first)[:8] == "+++++++-"
          and first[6][1] > F(3, 2) >= first[5][1] and first[7][0] == F(-1, 3))
    check("task_ask", "its P and Q are infinite: 1/(4n-3) and 1/(4n-1) are greater than 1/(4n)",
          all(min(F(1, 4 * n - 3), F(1, 4 * n - 1)) > F(1, 4 * n) for n in range(1, 200)))
    half = sp.Rational(1, 4) ** (k - 1)
    check("task_ask", "series 2: P = 1 + 1/4 + ... = 4/3, Q = 1/2 + 1/8 + ... = 2/3, difference 2/3",
          sp.summation(half, (k, 1, sp.oo)) == sp.Rational(4, 3) and sp.summation(half / 2, (k, 1, sp.oo)) == sp.Rational(2, 3))
    check("task_answer", "by the rule it takes only plus steps, 4/3 < 3/2",
          F(4, 3) < F(3, 2) and signs(steer(F(3, 2), lambda n: F(1, 4 ** (n - 1)), lambda n: F(2, 4**n), 60)) == "+" * 60)
    third = steer(F(3, 2), lambda n: F(1), lambda n: F(1), 60)
    check("task_answer", "series 3 by the rule: 1, 2, 1, 2, ..., always 1/2 away from 1,5",
          [int(s) for _, s in third] == [1, 2] * 30 and all(abs(s - F(3, 2)) == F(1, 2) for _, s in third))
    check("task_answer", "in any order its partial sums are whole numbers, and no whole number is nearer to 3/2 than 1/2",
          min(abs(z - F(3, 2)) for z in range(-50, 51)) == F(1, 2))


# formulas in backticks each beat may show in the last column (spaces removed); each is the subject of a check above, a definition
# or a question
FORMULAS = {
    "hook": "1-1/2+1/3-...-1/10",
    "walker": "A_{2n+1}-A_{2n}=1/(2n+1)→0 A_n=a_1+a_2+...+a_n A_n→A A=ln2",
    "reorder_ask": "1-1/2+1/3-1/4+... 1-1/2-1/4+1/3-1/6-1/8+...",
    "reorder_answer": "1-1/2=1/2 1/3-1/6=1/6 1/5-1/10=1/10 1/2-1/4+1/6-1/8+... A'_{3n}=A_{2n}/2 A'_{3n+1}-A'_{3n}=1/(2n+1)→0 "
                      "A'_{3n+2}-A'_{3n}=1/(4n+2)→0 A'=A/2",
    "same_terms": "A=ln2 A'=A/2",
    "steer_ask": "3/2 A'_n<=3/2:+ A'_n>3/2:- A'_2=4/3",
    "steer_answer": "4/3<=3/2",
    "overshoot": "1/15>A'_9-3/2 1/4>3/2-A'_{10} |A'_n-3/2|<=|c_n| a_n→0",
    "hundred_ask": "p_1=1 p_{10}=1/19 p_{100}=1/199 p_{1000}=1/1999 1/5+1/7?1/4",
    "hundred_answer": "1/3>1/4 1/5+1/7>2/8=1/4 1/9+1/11+1/13+1/15>4/16=1/4 P_k=1+1/3+...+1/(2k-1)→+∞ ≈10^86",
    "why_all": "1/2>1/3,1/4>1/5,... Q_m=1/2+1/4+...+1/(2m)>P_{m+1}-1→+∞ 3/2±ε c_n→0 A'=3/2",
    "riemann": r"A_n=P_k-Q_m→A |a_1|+...+|a_n|=P_k+Q_m→+∞ P_k→+∞ Q_m→+∞ \forallα\inR A'=α -1/24 1-1/2-1/4-1/6-1/8+1/3-... A'=0",
    "slip_ask": "1-1/4+1/9-1/16+... P 1+1/9 1+1/9-1/4",
    "slip_answer": "P-1-1/9 1-31/36=5/36 P>1 P<+∞",
    "dirichlet": "P=1+1/9+1/25+... Q=1/4+1/16+1/36+... P_K<=P'_n<=P P'_n→P P-Q |a_1|+|a_2|+...=P+Q<+∞ A'=A",
    "task_ask": "1-1/3+1/5-1/7+... P=+∞ Q=+∞ 1-1/2+1/4-1/8+... P=4/3 Q=2/3 1-1+1-1+... A'=3/2",
    "task_answer": r"1/(2n-1)→0 4/3<3/2 4/3-2/3=2/3 A'_n\inZ |A'_n-3/2|>=1/2",
    "closing": "1-1/2+1/3-1/4+... A'_n→+∞",
}
# decimals of each beat as they are shown
DECIMALS = {
    "hook": "0,646",
    "walker": "0,5 0,833 0,583 0,693",
    "same_terms": "0,693 0,347 0,646",
    "steer_ask": "1,333 0,2 0,143 0,5 0,25",
    "steer_answer": "1,333 1,533 1,033 1,176",
    "run": "1,176 1,287 1,378 1,455 1,522 1,272 1,514 1,348 0,022",
    "overshoot": "0,022 0,228",
    "slip_ask": "1,23 1,11 0,86",
    "slip_answer": "0,12 0,14 0,98",
    "dirichlet": "1,23 0,41 0,82",
}
# marks on the axis, not results; 1,5 is the wanted number
PLACES = {"overshoot": {"1,5"}, "why_all": {"1,5"}}


def values():
    """What the decimals are, in the order of DECIMALS."""
    s = [v for _, v in WALK]
    return {
        "hook": [usual(10)],
        "walker": [usual(2), usual(3), usual(4), math.log(2)],
        "same_terms": [math.log(2), math.log(2) / 2, usual(10)],
        "steer_ask": [s[1], odd(3), odd(4), even(1), even(2)],
        "steer_answer": s[1:5],
        "run": [*s[4:10], s[14], s[15], s[8] - F(3, 2)],
        "overshoot": [s[8] - F(3, 2), F(3, 2) - s[9]],
        "slip_ask": [P, F(10, 9), F(31, 36)],
        "slip_answer": [P - 10 / 9, F(5, 36), F(31, 36) + P - 10 / 9],
        "dirichlet": [P, Q, P - Q],
    }


# numbers the voice says in words: (beat, words, number said, exact value, places it is rounded to; None: exactly equal)
SPOKEN = [
    ("hook", "տասը թիվ՝ մեկ, մինուս մեկ երկրորդ, մեկ երրորդ", 10, 10, None),
    ("walker", "լոգարիթմ երկու, մոտ զրո ամբողջ վաթսունինը հարյուրերորդական", 0.69, math.log(2), 2),
    ("reorder_answer", "Մեկ հանած մեկ երկրորդ՝ մեկ երկրորդ", F(1, 2), 1 - F(1, 2), None),
    ("reorder_answer", "Մեկ երրորդ հանած մեկ վեցերորդ՝ մեկ վեցերորդ", F(1, 6), F(1, 3) - F(1, 6), None),
    ("run", "այս անգամ մոտ երկու հարյուրերորդականով", 0.02, WALK[8][1] - F(3, 2), 2),
    ("hundred_answer", "Մեկ երրորդը մեծ է մեկ քառորդից", F(1, 3), odd(2), None),
    ("hundred_answer", "մոտ տասի ութսունվեցերորդ աստիճան քայլ", 86, (200 - 2 * math.log(2) - float(sp.EulerGamma)) / math.log(10), 0),
    ("riemann", "ճիշտ չորս բացասական", 4, signs(steer(F(0), odd, even, 6)).count("-"), None),
    ("slip_ask", "մոտ մեկ ամբողջ քսաներեք հարյուրերորդական", 1.23, P, 2),
    ("slip_ask", "Երեք քայլ արդեն արել է", 3, 3, None),
    ("slip_answer", "Մնացել է մոտ տասներկու հարյուրերորդական", 0.12, P - 10 / 9, 2),
    ("slip_answer", "պակասում է մոտ տասնչորս հարյուրերորդական", 0.14, F(5, 36), 2),
    ("dirichlet", "մոտ մեկ ամբողջ քսաներեք հարյուրերորդական", 1.23, P, 2),
    ("dirichlet", "մոտ քառասունմեկ հարյուրերորդական", 0.41, Q, 2),
    ("task_answer", "չորս երրորդ են՝ մեկուկեսից փոքր", F(4, 3), 1 / (1 - F(1, 4)), None),
    ("task_answer", "գումարը միշտ երկու երրորդ է", F(2, 3), F(4, 3) - F(2, 3), None),
]

# what must not be seen or heard before a stop is over: (first beat where it may come, Armenian words, entries of the last column)
SPOILERS = [
    ("reorder_answer", ["երկու անգամ", "կիսով", "բաժանած երկուսի"], ["0,347", "A'=A/2"]),
    ("steer_answer", ["Միայն չորրորդը", "անցնում է մեկուկեսից"], ["1,533", "1,033", "4/3<=3/2"]),
    ("why_all", ["ճիշտ մեկուկես", "անվերջ շատ անգամ"], ["A'=3/2", "c_n→0"]),
    ("hundred_answer", ["անսպառ", "ցանկացած թվից"], ["+∞", "1/3>1/4", "10^86"]),
    ("slip_answer", ["տասներկու", "տասնչորս", "վերջավոր է"], ["0,12", "0,14", "0,98", "5/36"]),
    ("task_answer", ["թակարդ", "չեն կարճանում"], ["4/3<3/2", "|A'_n-3/2|>=1/2", "1/(2n-1)→0"]),
    ("closing", ["պլյուս անվերջ"], ["A'_n→+∞", "A'=+∞", "±∞"]),
]

# the moves with the most to show: (beat, from these words, to these words; None: to the end with the hold, seconds they need)
MOVES = [
    ("walker", "աջ մեկով", "Աջ կանգառները նվազում են", 4),           # four steps in step with the voice
    ("walker", "Աջ կանգառները նվազում են", "դրանց հեռավորությունը", 3),     # twelve quick steps
    ("reorder_answer", "բաժանած երկուսի", None, 3),                  # the extra terms of a group, then the conclusion
    ("steer_ask", "Առաջին երկու քայլն", "Հաջորդ երեք քայլից", 2),    # two tiles fly
    ("run", "Եվս չորս քայլ աջ", "նորից անցանք", 1.6),                # four even steps
    ("run", "Հինգ քայլ աջ", "Նայեք՝ կետը", 2.1),                    # six even steps
    ("run", "Նայեք՝ կետը", None, 7),                                # the funnel closes, 24 steps
    ("overshoot", "ամենաշատն իր վերջին քայլի", "քայլերը ձգտում են զրոյի", 6),       # two brackets, five rows
    ("why_all", "մեկուկեսից անցնում է", "ճիշտ մեկուկես", 8),
    ("riemann", "զրոյի դեպքում", None, 7),                          # two rounds of one plus, four minus
    ("slip_ask", "Երեք քայլ", "Որքա՞ն է մնացել", 1.5),
    ("slip_answer", "մեկից այլևս չի անցնի", "հաջորդ բացասականի հերթը", 1.5),
    ("dirichlet", "Ինչ հերթականությամբ էլ", "դրանց տարբերությունն է", 3),
    ("task_answer", "երկու պաշարն էլ անսպառ են", "Երկրորդում", 4),   # ten steps
    ("task_answer", "Երրորդը թակարդ է", "չեն կարճանում", 3),        # 1, 2, 1, 2
]


def beats():
    """(key, English, on screen, numbers) of every row of the beats table; a pipe inside a formula is written \\|."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip().replace("\0", "|") for q in line.replace("\\|", "\0").split("|")]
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
        rest = set(re.findall(dec, re.sub(r"`[^`]+`", "", numbers)))
        listed = set(DECIMALS.get(beat, "").split())
        check(beat, f"last column, decimals: {len(rest)}" + (f", differing: {sorted(rest ^ listed)}" if rest != listed else ""), rest == listed)
        extra = set(re.findall(dec, screen)) - listed - PLACES.get(beat, set())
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
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)


def spoilers(rows, text):
    keys = list(text)
    for beat, words, entries in SPOILERS:
        before = keys[: keys.index(beat)]
        heard = [(b, w) for b in before for w in words if w in text[b]]
        seen = [(b, e) for b, _, _, numbers in rows if b in before for e in entries
                if e in ticked(numbers) | set(re.findall(r"\d+,\d+", numbers)) or (e in ("+∞", "10^86") and e in numbers)]
        check(beat, f"nothing of the answer is heard or listed before it{': ' + str(heard + seen) if heard or seen else ''}", not heard and not seen)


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
    check("holds", "the holds are written in the plan", all(re.search(rf"(held|Held|Then) {comma(s)} s", screen[b]) for b, s in HOLDS.items()))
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
    for part in (orders, steering, supplies, squares, task):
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
