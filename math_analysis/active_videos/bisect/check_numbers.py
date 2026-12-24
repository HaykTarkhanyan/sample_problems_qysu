"""The numbers of the video about the Bolzano-Cauchy theorems, checked exactly (fractions), and the script against itself.

Run from anywhere (about 1 s; only the standard library; writes no file):
    python -I math_analysis/active_videos/bisect/check_numbers.py
Prints one line per check, exits 1 if any check fails.

1. The mathematics: the halving, the magnifier, the graphs with a jump, a hole and a gap, the hiker, cos x = x.
2. PLAN.md: every formula in its last column is in FORMULAS below, next to the calculation that proves it.
3. The narration: the numbers spoken in words, no Latin letters or digits, no answer before its stop, the closing question open.
4. Beats and anchors, "English" [Armenian], stand in both texts in the same order.
5. The stops: at least four, never more than 150 s apart; the pause sign comes with the last sentence of the beat and the ring
   starts after its last syllable with the length of the table; the length of the video; enough words over the moves.
   Times are estimates at 710 characters a minute; the voiced clips settle them.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from math import cos, pi, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_bisect.hy.json"
RATE = 710                                                                     # characters a minute
PAD = 0.35                                                                     # s after every beat (scenes/narration.py)
STOPS = {"hook": 6, "halve_ask": 8, "count_ask": 8, "limit_ask": 6, "break_ask": 8, "hiker_ask": 8, "task_ask": 8}
HOLDS = {"zoom": 1, "count_answer": 1, "hiker_answer": 2, "closing": 2}        # s held after the big moves and at the end
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    ok = bool(ok)
    if not ok:
        fails.append((beat, what))
    print(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def comma(v, n=2):
    return f"{float(v):.{n}f}".replace(".", ",")


def halve(fun, a, b, steps):
    """[(a_n, b_n)], n = 0 ... steps: always the half with a minus at the left and a plus at the right end."""
    out = [(a, b)]
    for _ in range(steps):
        m = (a + b) / 2
        value = fun(m)
        if value == 0:
            raise ValueError(f"the midpoint {m} is a zero")
        a, b = (m, b) if value < 0 else (a, m)
        out.append((a, b))
    return out


# --------------------------------------------------------------------------------------------- 1. the mathematics
def f(x):
    return x**3 + x - 1


def g(x):
    return 0.9 * sin(2.2 * x) + (x - 2) / 2


def jump(x):
    return -1 if x < F(3, 10) else 1


def two(x):
    return x**2 - 2


SEG = halve(f, F(0), F(1), 60)
ROOT_F = float(SEG[60][0])
DAY1 = [(8, F(0)), (11, F(3, 5)), (12, F(3, 5)), (18, F(1))]
DAY2 = [(8, F(1)), (10, F(9, 10)), (13, F(3, 10)), (14, F(3, 10)), (18, F(0))]


def on(line, t):
    for (t0, s0), (t1, s1) in zip(line, line[1:]):
        if t0 <= t <= t1:
            return s0 + (s1 - s0) * F(t - t0) / (t1 - t0)
    raise ValueError(t)


def halvings():
    check("equation", "f(0) = -1, f(1) = 1; f increases, so exactly one root in (0, 1)", f(0) == -1 and f(1) == 1)
    check("equation", "f increases: f(y) - f(x) = (y - x)(x^2 + xy + y^2 + 1), and the last factor is at least 1 (grid of 41 x 41 points)",
          all(f(y) - f(x) == (y - x) * (x * x + x * y + y * y + 1) and x * x + x * y + y * y >= 0
              for x in (F(i, 20) for i in range(-20, 21)) for y in (F(i, 20) for i in range(-20, 21))))
    check("equation", "the root is not rational: only 1 and -1 could be, and f(1) = 1, f(-1) = -3; so no midpoint hits it",
          f(1) == 1 and f(-1) == -3)
    check("first_half", "left half: minus and minus; right half: minus and plus", f(0) < 0 and f(F(1, 2)) < 0 < f(1))
    check("halve_ask", "the possible midpoints are 3/4, then 5/8 or 7/8, and all three values are in the table",
          (F(1, 2) + 1) / 2 == F(3, 4) and (F(1, 2) + F(3, 4)) / 2 == F(5, 8) and (F(3, 4) + 1) / 2 == F(7, 8))
    check("zoom", "right, left, right, left: [1/2, 1], [1/2, 3/4], [5/8, 3/4], [5/8, 11/16]",
          SEG[1:5] == [(F(1, 2), 1), (F(1, 2), F(3, 4)), (F(5, 8), F(3, 4)), (F(5, 8), F(11, 16))])
    check("zoom", "whoever keeps the right half at the second halving has two pluses: f(3/4) > 0 and f(1) > 0", f(F(3, 4)) > 0 and f(1) > 0)
    check("zoom", "the length after n halvings is 1/2^n, signs - and + at the ends, for n = 0 ... 60",
          all(b - a == F(1, 2**n) and f(a) < 0 < f(b) for n, (a, b) in enumerate(SEG)))
    check("count_answer", "10 is the smallest n with 1/2^n < 1/1000",
          [n for n in range(20) if F(1, 2**n) < F(1, 1000)][0] == 10)
    a, b = SEG[10]
    check("count_answer", "the tenth segment is [698/1024, 699/1024], in decimals rounded outwards 0,68164 and 0,68262",
          (a, b) == (F(698, 1024), F(699, 1024)) and F(68164, 100000) <= a and b <= F(68262, 100000)
          and comma(a, 5) == "0,68164" and comma(b, 5) == "0,68262")
    check("count_answer", "the shown decimals differ by 0,00098, that is 1/1024 rounded and below 1/1000",
          F(68262 - 68164, 100000) == F(98, 100000) and comma(F(1, 1024), 5) == "0,00098" and F(98, 100000) < F(1, 1000))
    check("count_answer", "the root is 0,68233, rounded 0,682, which is less than 1/1000 away from it",
          comma(ROOT_F, 5) == "0,68233" and comma(ROOT_F, 3) == "0,682" and abs(ROOT_F - 0.682) < 0.001)


def magnifier():
    high = 2.4
    check("zoom", "the slope at the root is 2,397, just below 2,4", comma(3 * ROOT_F**2 + 1, 3) == "2,397")
    check("zoom", "all end points of the segments 0 ... 10 lie inside the window of height 2,4 / 2^n",
          all(max(abs(float(f(a))), abs(float(f(b)))) <= high / 2**n for n, (a, b) in enumerate(SEG[:11])))
    bend = []
    for a, b in SEG[:11]:                                   # largest distance from the chord, as a share of the rise
        pts = [a + (b - a) * F(i, 40) for i in range(41)]
        rise = f(b) - f(a)
        bend.append(max(abs(float((f(p) - f(a) - rise * (p - a) / (b - a)) / rise)) for p in pts))
    check("zoom", f"the graph is straighter after every step: {', '.join(comma(z, 3) for z in bend[:5])}, ..., {comma(bend[10], 5)}",
          all(q < p for p, q in zip(bend, bend[1:])))


def other_graphs():
    ends = (g(0), g(4))
    grid = [i / 1000 for i in range(4001)]
    signs = [g(x) > 0 for x in grid]
    check("pen", "the free graph starts at -1, ends at 1,53 and crosses the axis three times",
          ends[0] == -1 and comma(ends[1]) == "1,53" and sum(p != q for p, q in zip(signs, signs[1:])) == 3)
    seg = halve(g, 0.0, 4.0, 40)
    check("theorem", "halving on the free graph: [2, 4], [2, 3], [2,5, 3], [2,5, 2,75], then the zero at 2,68",
          seg[1:5] == [(2, 4), (2, 3), (2.5, 3), (2.5, 2.75)] and comma(seg[40][0]) == "2,68")
    count = []
    for k in range(1, 100):
        level = ends[0] + (ends[1] - ends[0]) * k / 100
        up = [g(x) > level for x in grid]
        count.append(sum(p != q for p, q in zip(up, up[1:])))
    runs = [z for i, z in enumerate(count) if i == 0 or z != count[i - 1]]
    check("between", f"99 heights between the ends: every one is reached, the number of crossings goes {runs}", min(count) >= 1 and runs == [1, 3, 1])
    dg = lambda x: 1.98 * cos(2.2 * x) + 0.5
    turn = [halve(lambda x: s * dg(x), a, b, 50)[50][0] for s, a, b in ((-1, 0.2, 1.4), (1, 1.4, 2.6), (-1, 2.8, 3.95))]
    heights = [g(x) for x in turn]
    check("between", f"the graph turns at the heights {', '.join(comma(z) for z in heights)}; the first two lie between the ends, there it only touches the axis",
          [comma(z) for z in heights] == ["0,29", "-0,86", "1,71"] and ends[0] < heights[1] < heights[0] < ends[1] < heights[2])
    low, up = (lambda x: (x - F(1, 2))**2 - F(1, 16)), (lambda x: (x - F(1, 2))**2 + F(1, 16))
    check("theorem", "parabola: 3/16 at both ends and the zeros 1/4, 3/4; 1/8 higher it is at least 1/16, so no zero",
          low(0) == low(1) == F(3, 16) and low(F(1, 4)) == low(F(3, 4)) == 0 and up(0) == up(1) > 0 and up(F(1, 2)) == F(1, 16)
          and up(0) - low(0) == F(1, 8))


def broken():
    seg = halve(jump, F(-1), F(1), 50)
    check("break_answer", "the jump: -1 at -1, 1 at 1, never 0; the halving closes in on 0,3",
          jump(-1) == -1 and jump(1) == 1 and all(a < F(3, 10) <= b for a, b in seg) and abs(float(seg[50][0]) - 0.3) < 1e-12)
    check("break_answer", "the values stay -1 at the left ends and 1 at the right ends", all(jump(a) == -1 and jump(b) == 1 for a, b in seg))
    check("break_answer", "1/x: -1 at -1, 1 at 1; the first midpoint of [-1, 1] is 0, where it has no value",
          F(1, -1) == -1 and F(1, 1) == 1 and (F(-1) + 1) / 2 == 0)
    seg = halve(two, F(1), F(2), 40)
    check("rational", "x^2 - 2 on [1, 2]: new ends 3/2, 5/4, 11/8, 23/16, all rational, closing in on root 2 = 1,414",
          seg[1:5] == [(1, F(3, 2)), (F(5, 4), F(3, 2)), (F(11, 8), F(3, 2)), (F(11, 8), F(23, 16))]
          and comma(seg[40][0], 3) == comma(sqrt(2), 3) == "1,414")
    check("rational", "p^2 = 2 q^2 has no solution for q up to 300 (in general: root 2 is irrational)",
          all(p * p != 2 * q * q for q in range(1, 301) for p in (int(q * sqrt(2)), int(q * sqrt(2)) + 1)))


def hiker():
    check("hook", "both days last from 8 to 18; day 1 from 0 to the whole path, day 2 back",
          (DAY1[0], DAY1[-1], DAY2[0], DAY2[-1]) == ((8, 0), (18, 1), (8, 1), (18, 0)))
    ts = [8 + F(i, 60) for i in range(601)]
    d = [on(DAY1, t) - on(DAY2, t) for t in ts]
    check("hiker_answer", "the difference is -L at 8 and L at 18 and grows all the time, so in this example there is one meeting",
          d[0] == -1 and d[-1] == 1 and all(p < q for p, q in zip(d, d[1:])))
    t = F(23, 2)
    check("hiker_answer", "they meet at 11:30 at 3/5 of the path, during the rest of day 1; not in the middle of the day or of the path",
          on(DAY1, t) == on(DAY2, t) == F(3, 5) and DAY1[1][0] < t < DAY1[2][0] and t != 13 and F(3, 5) != F(1, 2))
    check("hiker_ask", "the wrong answer 'sum': L at both ends, no change of sign",
          on(DAY1, 8) + on(DAY2, 8) == on(DAY1, 18) + on(DAY2, 18) == 1)


def cosine():
    h = lambda x: cos(x) - x
    check("task_ask", "the bounds hold: cos 0 = 1, cos 1/2 = 0,88 > 0,8, cos 1 = 0,54 < 0,6",
          (cos(0), comma(cos(0.5)), comma(cos(1))) == (1, "0,88", "0,54") and cos(0.5) > 0.8 and cos(1) < 0.6)
    check("task_ask", "and without a calculator: cos x >= 1 - x^2/2 gives 7/8 > 0,8, cos x <= 1 - x^2/2 + x^4/24 gives 13/24 < 0,6",
          1 - F(1, 8) == F(7, 8) > F(8, 10) and 1 - F(1, 2) + F(1, 24) == F(13, 24) < F(6, 10))
    check("task_answer", "from the bounds: 1 - 0 > 0, 0,8 - 1/2 = 0,3 > 0, 0,6 - 1 = -0,4 < 0",
          h(0) == 1 and F(8, 10) - F(1, 2) == F(3, 10) and F(6, 10) - 1 == F(-4, 10))
    seg = halve(lambda x: -h(x), 0.0, 1.0, 40)
    check("task_answer", "halving keeps the right half first and ends at 0,739 (not shown)", seg[1] == (0.5, 1) and comma(seg[40][0], 3) == "0,739")
    check("task_answer", "in degrees the values would be different: cos 1 degree = 0,9998, so 'x in radians' is needed", cos(pi / 180) > 0.9998)


# ------------------------------------------------------------------------------ 2. the formulas shown, beat by beat
def formulas():
    given = True                                            # what the beat states or assumes, nothing to compute
    ten = SEG[10]
    root = {"f(a) · f(b) < 0": f(F(0)) * f(F(1)) < 0, "a < c < b": 0 < ROOT_F < 1, "f(c) = 0": abs(f(ROOT_F)) < 1e-15}
    j = halve(jump, F(-1), F(1), 4)
    two_seg = halve(two, F(1), F(2), 4)
    return {
        "equation": {"f(x) = x^3 + x - 1": given, "f(x) = 0": given, "f(0) = -1": f(0) == -1, "f(1) = 1": f(1) == 1},
        "first_half": {"(0 + 1) / 2 = 1/2": F(0 + 1, 2) == F(1, 2),
                       "f(1/2) = 1/8 + 1/2 - 1 = -3/8": f(F(1, 2)) == F(1, 8) + F(1, 2) - 1 == F(-3, 8)},
        "halve_ask": {"f(5/8) = -67/512": f(F(5, 8)) == F(-67, 512), "f(3/4) = 11/64": f(F(3, 4)) == F(11, 64),
                      "f(7/8) = 279/512": f(F(7, 8)) == F(279, 512)},
        "zoom": {"f(1/2) < 0": f(F(1, 2)) < 0, "f(3/4) > 0": f(F(3, 4)) > 0, "f(5/8) < 0": f(F(5, 8)) < 0,
                 "f(11/16) = 51/4096 > 0": f(F(11, 16)) == F(51, 4096) > 0},
        "count_ask": {"l_n = 1/2^n": all(b - a == F(1, 2**n) for n, (a, b) in enumerate(SEG)), "l_8 = 1/256": SEG[8][1] - SEG[8][0] == F(1, 256),
                      "l_n < 1/1000": given},
        "count_answer": {"2^10 = 1024": 2**10 == 1024,
                         "1/1024 < 1/1000": F(1, 1024) < F(1, 1000), "2^9 = 512": 2**9 == 512, "1/512 > 1/1000": F(1, 512) > F(1, 1000),
                         "698/1024 ≈ 0,68164": ten[0] == F(698, 1024) and comma(ten[0], 5) == "0,68164",
                         "699/1024 ≈ 0,68262": ten[1] == F(699, 1024) and comma(ten[1], 5) == "0,68262",
                         "x ≈ 0,682": comma(ROOT_F, 3) == "0,682"},
        "nested": {"f(a) < 0 < f(b)": f(0) < 0 < f(1), "m = (a_n + b_n) / 2": given, "f(m) = 0 ⇒ c = m": given,
                   "f(m) < 0 ⇒ a_(n+1) = m": all(q[0] == (a + b) / 2 for (a, b), q in zip(SEG, SEG[1:]) if f((a + b) / 2) < 0),
                   "f(m) > 0 ⇒ b_(n+1) = m": all(q[1] == (a + b) / 2 for (a, b), q in zip(SEG, SEG[1:]) if f((a + b) / 2) > 0),
                   "f(a_n) < 0 < f(b_n)": all(f(a) < 0 < f(b) for a, b in SEG),
                   "b_n - a_n = (b - a) / 2^n": all(b - a == F(1, 2**n) for n, (a, b) in enumerate(SEG)),
                   "a_n → c": abs(float(SEG[50][0]) - ROOT_F) < 1e-14, "b_n → c": abs(float(SEG[50][1]) - ROOT_F) < 1e-14},
        "limit_ask": {"f(a_n) < 0": all(f(a) < 0 for a, _ in SEG), "f(a_n) → f(c)": given, "f(c) < 0": given, "f(c) <= 0": given},
        "limit_answer": {"f(c) > 0 ⇒ f(a_n) > 0, n >= N": given, "-1/n → 0": abs(F(-1, 10**9)) < F(1, 10**8), "f(b_n) > 0": all(f(b) > 0 for _, b in SEG),
                         "f(b_n) → f(c)": given,
                         "f(c) >= 0": given, "f(c) <= 0": given, "f(c) = 0": root["f(c) = 0"]},
        "theorem": root,
        "break_ask": {"f(-1) = -1": jump(-1) == -1 == F(1, -1), "f(1) = 1": jump(1) == 1 == F(1, 1), "f(x) ≠ 0": given},
        "break_answer": {"f(c) = 0": given, "x ≠ 0": given, "f(a_n) = -1": all(jump(a) == -1 for a, _ in j), "f(b_n) = 1": all(jump(b) == 1 for _, b in j), "f(x) = 1/x": given},
        "rational": {"f(x) = x^2 - 2": given, "f(1) = -1": two(1) == -1, "f(2) = 2": two(2) == 2,
                     **{f"{z.numerator}/{z.denominator}": z in two_seg[i] for i, z in enumerate((F(3, 2), F(5, 4), F(11, 8), F(23, 16)), 1)},
                     "∩ ([a_n, b_n] ∩ Q) = ∅": all(p * p != 2 * q * q for q in range(1, 99) for p in range(1, 150)), "√2": given},
        "between": {"f(a) < C < f(b)": given, "φ(x) = f(x) - C": given, "φ(a) < 0 < φ(b)": g(0) - 0.5 < 0 < g(4) - 0.5,
                    "φ(c) = 0 ⇒ f(c) = C": given},
        "hiker_ask": {"s₁(8) = 0": on(DAY1, 8) == 0, "s₁(18) = L": on(DAY1, 18) == 1, "s₂(8) = L": on(DAY2, 8) == 1,
                      "s₂(18) = 0": on(DAY2, 18) == 0},
        "hiker_answer": {"d(t) = s₁(t) - s₂(t)": given, "d(8) = 0 - L < 0": on(DAY1, 8) - on(DAY2, 8) == 0 - 1 < 0,
                         "d(18) = L - 0 > 0": on(DAY1, 18) - on(DAY2, 18) == 1 - 0 > 0, "d(t₀) = 0 ⇒ s₁(t₀) = s₂(t₀)": on(DAY1, F(23, 2)) == on(DAY2, F(23, 2))},
        "task_ask": {"cos x = x": given, "cos 0 = 1": cos(0) == 1, "cos(1/2) > 0,8": cos(0.5) > 0.8, "cos 1 < 0,6": cos(1) < 0.6},
        "task_answer": {"f(x) = cos x - x": given, "f(0) = 1 > 0": cos(0) - 0 == 1, "f(1/2) > 0,3": cos(0.5) - 0.5 > 0.3, "f(1) < -0,4": cos(1) - 1 < -0.4},
        "takeaway": {**root, "f(m) = 0": given, "(b - a) / 2^n": SEG[7][1] - SEG[7][0] == F(1, 2**7)},
    }


def plan_beats():
    """(key, English narration, on screen, numbers) of every row of the beats table."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [z.strip() for z in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan_formulas():
    known, seen, used = formulas(), 0, set()
    for beat, _, _, numbers in plan_beats():
        for item in re.findall(r"`([^`]+)`", numbers):
            seen += 1
            used.add((beat, item))
            check(beat, f"shown: {item}", known.get(beat, {}).get(item, False))
    left = [(z, w) for z in known for w in known[z] if (z, w) not in used]
    check("plan", f"{seen} formulas of PLAN.md compared, none of the list is unused {left or ''}", seen > 60 and not left)


# ------------------------------------------------------------------------------------------------ 3. the narration
SPOKEN = [                                                  # (beat, words that must be there, the number, computed)
    ("hook", "առավոտյան ութին", 8, DAY1[0][0]), ("hook", "երեկոյան վեցին", 18, DAY1[-1][0]),
    ("equation", "երբ իքսը զրո է, ստանում ենք մինուս մեկ", -1, f(0)), ("equation", "երբ իքսը մեկ է՝ մեկ", 1, f(1)),
    ("first_half", "Միջնակետը մեկ երկրորդն է", F(1, 2), F(0 + 1, 2)), ("first_half", "մինուս երեք ութերորդ", F(-3, 8), f(F(1, 2))),
    ("zoom", "Մեկ երկրորդում մինուս է", -1, -1 if f(F(1, 2)) < 0 else 1), ("zoom", "Երեք քառորդում պլյուս է", 1, 1 if f(F(3, 4)) > 0 else -1),
    ("zoom", "Հինգ ութերորդում մինուս է", -1, -1 if f(F(5, 8)) < 0 else 1),
    ("zoom", "Եվ ևս մեկ անգամ. պլյուս է", 1, 1 if f(F(11, 16)) > 0 else -1),
    ("count_ask", "մեկ բաժանած երկուսի էներորդ աստիճան", F(1, 2**7), SEG[7][1] - SEG[7][0]),
    ("count_ask", "մեկ հազարերորդից փոքր", F(1, 1000), F(1, 1000)), ("count_answer", "Տասը։", 10, min(n for n in range(99) if 2**n > 1000)),
    ("count_answer", "տասներորդ աստիճանը հազար քսանչորս", 1024, 2**10), ("count_answer", "իններորդը՝ միայն հինգ հարյուր տասներկու", 512, 2**9),
    ("count_answer", "զրո ամբողջ վեց հարյուր ութսուներկու հազարերորդական", F(682, 1000), F(round(ROOT_F * 1000), 1000)),
    ("break_ask", "Մինուս մեկից մեկ", -1, -1), ("break_answer", "միշտ մինուս մեկ է, աջում՝ մեկ", -1, jump(F(1, 4))),
    ("rational", "մեկից երկու", 2, 2), ("rational", "արմատ երկուսը", 2, 2),
    ("hiker_ask", "Առաջին օրն ութին այն զրո է", 0, on(DAY1, 8)), ("task_ask", "Զրոյից մեկ հատվածի", 1, 1),
]
FOR_LATER = [                                               # (the answer, in either text, not before this beat)
    ("zoom", r"պլյուս է, պահում|there is a plus, we keep"), ("count_answer", r"[Տտ]ասը|տասներորդ|1024|2\^10|= 512|2\^9"),
    ("limit_answer", r"[Զզ]րո լինել|can be zero|f\(c\) = 0"), ("break_answer", r"թռիչք|խզ|jump|discontinu"),
    ("hiker_answer", r"[Տտ]արբերությ|[Dd]ifference|s₁\(t\) - s₂|11:30"), ("task_answer", r"0,7|cos x - x|կոսինուս իքս հանած"),
]


def voice(spoken):
    for beat, words, says, computed in SPOKEN:
        check(beat, f"«{words}» = {says}", words in spoken.get(beat, "") and says == computed)
    whole = " ".join(spoken.values())
    check("voice", "no Latin letters, no digits", not re.search(r"[A-Za-z0-9]", whole))
    check("voice", "no article «-ն» right before the spoken letter ա", not re.search(r"ն ա[ ,։]", whole))
    check("voice", "«անընդհատ» only as a property of a function: always before «է», «լիներ» or «ֆունկցիա»",
          all(re.match(r" (է|լիներ|ֆունկցիա)|ությունն", whole[z.end():]) for z in re.finditer("անընդհատ", whole)))
    check("voice", "c is named only from the proof on", not any(re.search(r"(?<!\w)ցե", spoken[z]) for z in list(spoken)[:8]))
    rows = plan_beats()
    order = [z[0] for z in rows]
    for beat, answer in FOR_LATER:
        early = [k for k, english, screen, numbers in rows if order.index(k) < order.index(beat)
                 and re.search(answer, " ".join((english, spoken.get(k, ""), numbers, *re.findall(r"'([^']+)'", screen))))]
        check(beat, f"its answer is in no earlier text, formula or label {early or ''}", not early)
    last = rows[-1]
    check("closing", "neither text nor screen gives the answer away",
          not re.search(r"տարբերությ|կիսապտույտ|կես պտույտ|difference|half turn|half round|sign change", " ".join((spoken["closing"], last[1], last[2]))))


# --------------------------------------------------------------------------------- 4. and 5. the plan and the voice
def anchors(spoken):
    beats = plan_beats()
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order", [z[0] for z in beats] == list(spoken))
    check("plan", "16 to 22 beats", 16 <= len(beats) <= 22)
    pairs = 0
    for beat, english, screen, _ in beats:
        at_en = at_hy = -1
        found = re.findall(r'"([^"]+)" \[([^\]]+)\]', screen)
        check(beat, f"{len(found)} anchors", len(found) >= 3)
        for en, hy in found:
            pairs += 1
            i, j = english.find(en, at_en + 1), spoken.get(beat, "").find(hy, at_hy + 1)
            if i < 0 or j < 0:
                check(beat, f'anchor "{en}" [{hy}]: missing or out of order in the '
                            f'{" and the ".join(z for z, bad in (("English", i < 0), ("Armenian", j < 0)) if bad)}', False)
            at_en, at_hy = max(at_en, i), max(at_hy, j)
        for spot in re.findall(r"\[([^\]]*[Ա-և][^\]]*)\]", screen):
            if spot not in [z[1] for z in found]:
                check(beat, f"the Armenian anchor [{spot}] has no English partner", False)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)


def clock(s):
    return f"{int(round(s)) // 60}:{int(round(s)) % 60:02d}"


MOVES = [                                                   # from this phrase, to the end of that one, least seconds
    ("pen", "սկսվում է առանցքից", "չի կտրվում", 5),
    ("zoom", "Մեկ երկրորդում", "Եվ ևս մեկ անգամ. պլյուս է, պահում ենք ձախը", 13),
    ("zoom", "Մեկ երկրորդում", "ամբողջ լայնությամբ", 3), ("zoom", "Երեք քառորդում", "պահում ենք ձախը", 3),
    ("zoom", "Հինգ ութերորդում", "պահում ենք աջը", 3), ("zoom", "Եվ ևս մեկ անգամ", "պահում ենք ձախը", 3),
    ("count_answer", "Շարունակենք", "բռնված է", 6),
    ("nested", "երկու ծայրն էլ", "այդ կետին", 2.5),
    ("break_answer", "Կիսենք", "զրո կլիներ", 5), ("break_answer", "օրինակ՝ այս թռիչքը", "աջում՝ մեկ", 4),
    ("rational", "Կիսելիս", "ռացիոնալ կետ չունենք", 5),
    ("between", "երկրորդ թեորեմն է", "բոլոր արժեքները", 7),
    ("hiker_answer", "մեկը բարձրանում է", "անպայման կհանդիպեն", 6),
]


def timing(spoken):
    now = last = 0.0
    plan = PLAN.read_text(encoding="utf-8")
    screens = {z[0]: z[2] for z in plan_beats()}
    for beat, words in spoken.items():
        now += len(words) / RATE * 60
        if beat in STOPS:
            check(beat, f"stop {clock(now - last)} after the one before (at most 2:30), {STOPS[beat]} s", now - last <= 150 and 5 <= STOPS[beat] <= 8)
            check(beat, "the voice asks for the pause in its last sentence", re.search(r"Դադար տվեք և [^։]+։$", words))
            check(beat, "on screen: the sign with these words, the ring after the last syllable, the full length, nothing after it",
                  screens[beat].endswith(f'At "Pause the video" [Դադար տվեք] the pause sign; after the last syllable the ring runs, {STOPS[beat]} s.'))
            row = re.search(rf"^\|[^|]+\| `{beat}` \| (\d):(\d\d) \|.*\| (\d) s \|$", plan, re.M)
            check(beat, "the table of the stops in PLAN.md says the same", row and int(row[3]) == STOPS[beat]
                  and abs(int(row[1]) * 60 + int(row[2]) - (now - last)) <= 1)
            now += STOPS[beat]
            last = now
        check(beat, f"held {HOLDS.get(beat, 0)} s, in PLAN.md too", [int(z) for z in re.findall(r"Held (\d) s", screens[beat])] ==
              ([HOLDS[beat]] if beat in HOLDS else []))
        now += HOLDS.get(beat, 0) + PAD
    check("stops", f"{len(STOPS)} stops, at least four; no other beat asks for a pause", len(STOPS) >= 4 and
          {z for z in spoken if "Դադար տվեք" in spoken[z]} == set(STOPS))
    size = sum(map(len, spoken.values()))
    check("length", f"{len(spoken)} beats, {size} characters, {clock(size / RATE * 60)} of voice, {clock(now)} with {sum(STOPS.values())} s of "
                    f"stops, {sum(HOLDS.values())} s of holds and {PAD} s after every beat: 7 to 9 minutes", 420 <= now <= 540)
    check("length", "PLAN.md says the same", all(z in plan for z in (f"{size} Armenian characters", clock(size / RATE * 60), clock(now),
                                                                     f"{sum(STOPS.values())} s of the seven stops")))
    print(f"     9:00 is reached at {size / (540 - now + size / RATE * 60) * 60:.0f} characters a minute")
    for beat, first, end, need in MOVES:
        i = spoken[beat].find(first)
        j = spoken[beat].find(end, i)
        have = (j + len(end) - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"{have:.1f} s of words over a move that needs {need} s («{first}» ... «{end}»)", have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    spoken = {z["key"]: z["text"] for z in json.loads(NARRATION.read_text(encoding="utf-8"))}
    for part in (halvings, magnifier, other_graphs, broken, hiker, cosine, plan_formulas):
        part()
    for part in (voice, anchors, timing):
        part(spoken)
    print(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    for beat, what in fails:
        print(f"  FAILED [{beat}] {what}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
