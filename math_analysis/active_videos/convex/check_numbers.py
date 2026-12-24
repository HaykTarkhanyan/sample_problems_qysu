"""The numbers, anchors, stops and length of the video about beads on a wire (convex functions, Jensen), beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/convex/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here, exactly (fractions; roots and logarithms through whole numbers,
     sines in floating point); `show()` registers the string a screen may carry. Also the two walks of the centre;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat, and none is missing;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages; the stops, their pauses and that
     nothing said or shown before them answers them; the big moves; the length at 710 characters a minute with every pause,
     hold and beat gap.
"""
import json
import random
import re
import sys
import time
from fractions import Fraction as F
from math import exp, isclose, log, pi, prod, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_convex.hy.json"
KEY = "ma_convex"
RATE = 710                                                  # characters a minute
PAUSE = {"predict_ask": 6, "compute_ask": 8, "line_ask": 7, "break_ask": 8, "means_ask": 8, "task_ask": 8}
HOLD = {"many": 1, "line_answer": 2, "second": 1, "task_answer": 1, "closing": 2}                            # silence after the voice
PAD = 0.35                                                  # NarratedScene.PAD, after every beat
UNIT = 6.05 / 19                                            # height of the plot over its range -2 ... 17, in manim units
FOUR = (-2, 0, 2, 4)
WALK = [(25, 25, 25, 25), (5, 5, 10, 80), (80, 10, 5, 5), (1, 49, 49, 1), (2, 90, 4, 4), (25, 25, 25, 25)]
ROLL = [(25, 25, 25, 25), (5, 5, 10, 80), (80, 10, 5, 5), (25, 25, 25, 25)]
fails, done, shown = [], [0], {}
rng = random.Random(509)


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    print(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def show(beat, item, ok=True):
    """The string may stand on the screen in this beat, and it is true."""
    shown.setdefault(beat, set()).add(item)
    check(beat, f"screen: {item}", bool(ok))


def dec(v, digits):
    """Decimal comma, rounded half up."""
    q = int(abs(v) * 10**digits + 0.5)
    return ("-" if v < 0 else "") + f"{q // 10**digits},{q % 10**digits:0{digits}d}"


def square(x):
    return x * x


def cube(x):
    return x**3


def centre(weights, places, f=square):
    """Centre of gravity of beads on the graph of f, exact."""
    total = sum(weights)
    return F(sum(w * x for w, x in zip(weights, places)), total), F(sum(w * f(x) for w, x in zip(weights, places)), total)


def fractions(n, low=-6, high=6):
    return [F(rng.randint(low * 12, high * 12), 12) for _ in range(n)]


# ---- 1. the mathematics
def first_picture():
    for w, y in ((1, F(7)), (10, F(5, 2))):
        show("predict_answer", str(w), centre((1, w, 1), (-2, 1, 4)) == (1, y))
    check("predict_answer", "beads -2, 1, 4 with weights 1, w, 1: the centre is at (1; (20 + w)/(w + 2)), straight above the lowest bead, for w = 1 ... 60",
          all(centre((1, w, 1), (-2, 1, 4)) == (1, F(20 + w, w + 2)) and F(20 + w, w + 2) > 1 for w in range(1, 61)))
    radius = 0.155 * 10**0.2                                # the grown bead; the dot of the centre has the radius 0.105
    check("predict_answer", f"at w = 10 it is 1,5 above the graph, {dec(1.5 * UNIT, 2)} units on the screen: dot and bead do not touch", 1.5 * UNIT > radius + 0.105 + 0.1)
    show("centre", "f(x) = x^2")
    show("centre", "x̄ = (-2 + 1 + 4)/3 = 1", F(-2 + 1 + 4, 3) == 1 == centre((1, 1, 1), (-2, 1, 4))[0])
    show("centre", "ȳ = (4 + 1 + 16)/3 = 7", F(4 + 1 + 16, 3) == 7 == centre((1, 1, 1), (-2, 1, 4))[1])
    show("centre", "x̄ = (-2 + 2·1 + 4)/4 = 1", centre((1, 2, 1), (-2, 1, 4))[0] == F(-2 + 2 * 1 + 4, 4) == 1)
    show("centre", "ȳ = (4 + 2·1 + 16)/4 = 5,5", centre((1, 2, 1), (-2, 1, 4))[1] == F(4 + 2 * 1 + 16, 4) == F(55, 10))
    show("centre", "ȳ - 1 = 18/(w + 2) > 0", all(centre((1, w, 1), (-2, 1, 4))[1] - 1 == F(18, w + 2) > 0 for w in range(1, 200)))


def two_beads():
    c = centre((1, 3), (0, 4))
    show("compute_ask", "(0; 0)", square(0) == 0)
    show("compute_ask", "(4; 16)", square(4) == 16)
    show("compute_ask", "w_1 = 1")
    show("compute_ask", "w_2 = 3")
    show("compute_ask", "x̄ = (w_1 x_1 + w_2 x_2)/(w_1 + w_2) = ?")
    show("compute_ask", "ȳ = (w_1 f(x_1) + w_2 f(x_2))/(w_1 + w_2) = ?")
    show("compute_ask", "f(x̄) = ?")
    show("compute_answer", "x̄ = (1·0 + 3·4)/4 = 3", c[0] == F(1 * 0 + 3 * 4, 4) == 3)
    show("compute_answer", "ȳ = (1·0 + 3·16)/4 = 12", c[1] == F(1 * 0 + 3 * 16, 4) == 12)
    show("compute_answer", "(2; 8)", centre((1, 1), (0, 4)) == (2, 8))
    show("compute_answer", "f(3) = 9", square(3) == 9)
    show("compute_answer", "12 - 9 = 3", c[1] - square(c[0]) == 12 - 9 == 3)
    check("compute_ask", "exchanged weights give (1; 4); the gap is 3 there, too", centre((3, 1), (0, 4)) == (1, 4) and 4 - square(1) == 3)
    show("chord", "w_1 + w_2 = 4", 1 + 3 == 4)
    shares = [F(i, 40) for i in range(41)]
    ok = all(centre((40 - i, i), (0, 4)) == (4 * s, 16 * s) for i, s in enumerate(shares))
    show("chord", "x̄ = (1 - λ)·0 + λ·4 = 4λ", ok)
    show("chord", "ȳ = (1 - λ)·0 + λ·16 = 16λ", ok)
    show("chord", "λ = 3/4", (4 * F(3, 4), 16 * F(3, 4)) == c)
    show("chord", "λ = 1/2", (4 * F(1, 2), 16 * F(1, 2)) == (2, 8))
    show("chord", "(2; 8)", centre((2, 2), (0, 4)) == (2, 8))
    ok = True
    for _ in range(200):
        x, y = fractions(2)
        s = F(rng.randint(0, 24), 24)
        ok = ok and (1 - s) * x**2 + s * y**2 - ((1 - s) * x + s * y) ** 2 == s * (1 - s) * (x - y) ** 2 >= 0
    show("convex", "(1 - λ)x^2 + λy^2 - ((1 - λ)x + λy)^2 = λ(1 - λ)(x - y)^2 >= 0", ok)
    show("convex", "f((1 - λ)x + λy) <= (1 - λ)f(x) + λf(y)")
    show("convex", "0 <= λ <= 1")


def walk(path, steps=40):
    """All centres of a walk whose shares move on straight lines between the given ones."""
    return [centre([p + F((q - p) * t, steps) for p, q in zip(a, b)], FOUR) for a, b in zip(path, path[1:]) for t in range(steps + 1)]


def four_beads():
    show("many", "α_i = w_i/(w_1 + ... + w_n)")
    show("many", "α_1 + α_2 + α_3 + α_4 = 1", all(sum(p) == 100 for p in WALK + ROLL))
    show("many", "25 %", F(1, 4) == F(25, 100))
    check("many", "no share is ever 0", min(min(p) for p in WALK + ROLL) >= 1)
    stations = [centre(p, FOUR) for p in WALK]
    check("many", "stations (1; 6), (3,3; 13,4), (-1,3; 4,2), (1; 2,16), (0,2; 0,88), (1; 6); graph 10,89; 1,69; 1; 0,04",
          stations == [(1, 6), (F(33, 10), F(134, 10)), (F(-13, 10), F(42, 10)), (1, F(216, 100)), (F(20, 100), F(88, 100)), (1, 6)]
          and [square(x) for x, _ in stations[1:5]] == [F(1089, 100), F(169, 100), 1, F(4, 100)])
    gaps = [y - x * x for x, y in walk(WALK)]
    check("many", f"smallest gap of the walk {dec(min(gaps), 2)}, {dec(float(min(gaps)) * UNIT, 2)} units on the screen", min(gaps) == F(84, 100) and dec(float(min(gaps)) * UNIT, 2) == "0,27")
    check("many", "under the lower side of the polygon the graph is at most 1 lower, a visible " + dec(UNIT, 2) + " units",
          all(centre((1, 1), (a, a + 2))[1] - square(F(2 * a + 2, 2)) == 1 for a in (-2, 0, 2)) and UNIT > 0.29)
    x, y = centre((1, 1, 1, 1), FOUR)
    show("line_ask", "ℓ(x) = kx + b")
    show("line_ask", "Σα_i ℓ(x_i) = kx̄ + b = ℓ(x̄)", all(mean_of_line() for _ in range(100)))
    show("line_ask", "ȳ - ℓ(x̄) = Σα_i(f(x_i) - ℓ(x_i)) >= 0", all(mean_gap_rule() for _ in range(100)))
    show("line_ask", "α_i = 1/4", len(FOUR) == 4)
    show("line_ask", "x̄ = 1", x == 1)
    show("line_ask", "ȳ = 6", y == 6)
    lines = {"y = 0": (0, 0), "y = 2x - 1": (2, -1), "y = 4x - 4": (4, -4)}
    for (item, (k, b)), touch in zip(lines.items(), (0, 1, 2)):
        ok = all(q * q - (k * q + b) == (q - touch) ** 2 for q in fractions(50))
        show("line_ask", item, ok and k == 2 * touch)
    check("line_ask", "the first line, y = x/4 - 1, is under the graph; mean of the four gaps = 6 - (1/4 - 1)",
          all(q * q - (q / 4 - 1) > 0 for q in fractions(200)) and sum(F(q * q) - (F(q, 4) - 1) for q in FOUR) / 4 == 6 - (F(1, 4) - 1))
    at = [k * x + b for k, b in lines.values()]
    show("line_answer", "ℓ_2(1) = 1 = f(1)", at[1] == 1 == square(x))
    show("line_answer", "ℓ_1(1) = ℓ_3(1) = 0", at[0] == at[2] == 0)
    gaps = [q * q - (2 * q - 1) for q in FOUR]
    show("line_answer", "9", gaps[0] == gaps[3] == 9)
    show("line_answer", "1", gaps[1] == gaps[2] == 1)
    show("line_answer", "(9 + 1 + 1 + 9)/4 = 5 = 6 - 1", F(sum(gaps), 4) == 5 == y - 1)
    show("line_answer", "x^2 - (2x̄x - x̄^2) = (x - x̄)^2 >= 0", all(p * p - (2 * m * p - m * m) == (p - m) ** 2 for p, m in zip(fractions(99), fractions(99))))
    ok = all(y - x * x > 0 and all(q * q >= 2 * x * q - x * x for q in FOUR) for x, y in walk(ROLL))
    check("line_answer", "while it rolls no bead is under the tangent and the centre is above it; the place runs from 1 to 3,3, to -1,3 and back",
          ok and [centre(p, FOUR)[0] for p in ROLL] == [1, F(33, 10), F(-13, 10), 1])
    for item in ("x̄ = α_1 x_1 + ... + α_n x_n", "ȳ = α_1 f(x_1) + ... + α_n f(x_n)", "α_i > 0", "α_1 + ... + α_n = 1"):
        show("jensen", item)
    tests, between = [], []
    for _ in range(200):
        n = rng.randint(2, 6)
        places = fractions(n)
        x, y = centre([rng.randint(1, 9) for _ in range(n)], places)
        tests.append(y >= x * x)
        between.append(min(places) <= x <= max(places))
    show("jensen", "min x_i <= x̄ <= max x_i", all(between))
    show("jensen", "f(x̄) <= ȳ", all(tests))
    show("jensen", "f(α_1 x_1 + ... + α_n x_n) <= α_1 f(x_1) + ... + α_n f(x_n)", all(tests))


def mean_of_line():
    """The mean of the heights of a line is its height at the mean place."""
    n = rng.randint(2, 6)
    w, places, (k, b) = [rng.randint(1, 9) for _ in range(n)], fractions(n), fractions(2)
    mean = lambda values: sum(a * v for a, v in zip(w, values)) / sum(w)
    return mean([k * p + b for p in places]) == k * mean(places) + b


def mean_gap_rule():
    """For any beads and any line: height of the centre above the line = mean of the heights of the beads above it."""
    n = rng.randint(2, 6)
    w, places, heights, (k, b) = [rng.randint(1, 9) for _ in range(n)], fractions(n), fractions(n), fractions(2)
    total = sum(w)
    mean = lambda values: sum(a * v for a, v in zip(w, values)) / total
    return mean(heights) - (k * mean(places) + b) == mean([h - (k * p + b) for h, p in zip(heights, places)])


def cubes():
    show("break_ask", "f(x) = x^3")
    show("break_ask", "w_1 = w_2 = 1")
    show("break_ask", "a = ?")
    show("break_ask", "b = ?")
    x, y = centre((1, 1), (-2, 0), cube)
    show("break_answer", "x̄ = (-2 + 0)/2 = -1", x == F(-2 + 0, 2) == -1)
    show("break_answer", "ȳ = (-8 + 0)/2 = -4", y == F(-8 + 0, 2) == -4)
    show("break_answer", "f(-1) = -1", cube(-1) == -1)
    show("break_answer", "-4 < -1", y < cube(x))
    pairs = [(a, b) for a, b in zip(fractions(300), fractions(300)) if a != b]
    gap = lambda a, b: (a**3 + b**3) / 2 - ((a + b) / 2) ** 3
    show("break_answer", "(a^3 + b^3)/2 - ((a + b)/2)^3 = 3(a + b)(a - b)^2/8", all(gap(a, b) == 3 * (a + b) * (a - b) ** 2 / 8 for a, b in pairs))
    show("break_answer", "a + b < 0", all((gap(a, b) < 0) == (a + b < 0) for a, b in pairs))
    check("break_answer", "beads at 1 and 2: centre 9/2 above the graph 27/8; at -1 and 1 it is exactly on the graph",
          centre((1, 1), (1, 2), cube) == (F(3, 2), F(9, 2)) and cube(F(3, 2)) == F(27, 8) < F(9, 2) and gap(F(-1), F(1)) == 0)
    check("changes", f"with -1 and 0 the gap would be 3/8, {dec(3 / 8 * 6.05 / 17.8, 2)} units on the plot; with -2 and 0 it is 3",
          gap(F(-1), F(0)) == F(-3, 8) and gap(F(-2), F(0)) == -3 and dec(3 / 8 * 6.05 / 17.8, 2) == "0,13")
    show("second", "f''(x) >= 0")
    show("second", "x ≠ x̄")
    show("second", "f(x) - f(x̄) = f'(c)(x - x̄)", lagrange_step())
    show("second", "f(x) - ℓ(x) = (f'(c) - f'(x̄))(x - x̄) >= 0", lagrange_step())
    second = lambda p, h=F(1, 1000): (cube(p + h) - 2 * cube(p) + cube(p - h)) / h**2                      # exact for a cube
    show("concave", "f''(x) <= 0")
    show("concave", "(x^3)'' = 6x <= 0", all(second(p) == 6 * p and (6 * p <= 0) == (p <= 0) for p in fractions(50)))
    show("concave", "(-f)'' >= 0")
    ok = True
    for _ in range(200):                                    # x^3 on x <= 0: -f is convex, the centre is not above the graph
        n = rng.randint(2, 6)
        x, y = centre([rng.randint(1, 9) for _ in range(n)], fractions(n, -5, 0), cube)
        ok = ok and -cube(x) <= -y and cube(x) >= y
    show("concave", "-f(x̄) <= -ȳ", ok)
    show("concave", "f(x̄) >= ȳ", ok)


def lagrange_step():
    """x^2 and x^3 on x > 0: a point c between m and x, and f' larger on the right of m and smaller on the left of it."""
    for _ in range(200):
        m, x = fractions(2, 1, 9)
        if x == m:
            continue
        c = (x + m) / 2                                     # x^2: f' = 2x
        c2 = (x * x + x * m + m * m) / 3                    # x^3: c^2, f' = 3c^2
        if not (min(x, m) < c < max(x, m) and x * x == m * m + 2 * c * (x - m) >= m * m + 2 * m * (x - m)):
            return False
        if x * x - (m * m + 2 * m * (x - m)) != (2 * c - 2 * m) * (x - m) or (c - m) * (x - m) <= 0:              # both factors have one sign
            return False
        if not (min(x, m) ** 2 < c2 < max(x, m) ** 2 and x**3 == m**3 + 3 * c2 * (x - m) >= m**3 + 3 * m * m * (x - m)):
            return False
    return True


def means():
    show("means_ask", "2")
    show("means_ask", "8")
    show("means_ask", "(2 + 8)/2 = 5", F(2 + 8, 2) == 5)
    show("means_ask", "√(2·8) = 4", 4**2 == 2 * 8)
    show("means_ask", "x^2")
    show("means_ask", "e^x")
    show("means_ask", "1/x")
    show("means_ask", "x > 0")
    for item in ("√2", "√8", "ln 2", "ln 8"):                 # their squares and exponentials are 2 and 8
        show("means_ask", item)
    show("means_ask", "1/2", 1 / F(1, 2) == 2)
    show("means_ask", "1/8", 1 / F(1, 8) == 8)
    show("means_answer", "(ln 2 + ln 8)/2 = ln 4", 2 * 8 == 4**2)                                          # ln 16 = 2 ln 4
    show("means_answer", "(e^x)'' = e^x > 0")
    show("means_answer", "e^{ln 4} = 4 <= 5", 4 <= 5)
    show("means_answer", "x_i = ln a_i")
    show("means_answer", "α_i = 1/n")
    show("means_answer", "a_i > 0")
    ok = True
    for _ in range(200):                                    # without roots: a_1 ... a_n <= (mean)^n
        a = fractions(rng.randint(2, 6), 1, 9)
        product = F(1)
        for v in a:
            product *= v
        ok = ok and product <= (sum(a) / len(a)) ** len(a)
    show("means_answer", "x̄ = (ln a_1 + ... + ln a_n)/n")
    show("means_answer", "e^x̄ = (a_1·...·a_n)^{1/n}", all(
        isclose(exp(sum(log(v) for v in a) / len(a)), prod(a) ** (1 / len(a))) for a in ([2, 8], [1, 5, 9], [3, 3, 7, 11])))
    show("means_answer", "(a_1·...·a_n)^{1/n} <= (a_1 + ... + a_n)/n", ok)
    show("means_answer", "4,5", F(2 + 8 + 2 * 4, 4) == F(45, 10) <= 5)                                     # ((√2 + √8)/2)^2 with √2·√8 = 4
    show("means_answer", "4", 4**2 == 2 * 8)
    show("means_answer", "3,2", 1 / ((F(1, 2) + F(1, 8)) / 2) == F(32, 10) <= 5)
    check("means_answer", "only e^x gives 4", F(45, 10) != 4 and F(32, 10) != 4)


def triangle():
    d = lambda t: sin(t * pi / 180)
    show("task_ask", "A, B, C > 0")
    show("task_ask", "A + B + C = 180°")
    show("task_ask", "sin A + sin B + sin C <= ?")
    for t, item, v in ((30, "sin 30° = 1/2", 0.5), (45, "sin 45° = √2/2", sqrt(2) / 2), (60, "sin 60° = √3/2", sqrt(3) / 2), (90, "sin 90° = 1", 1)):
        show("task_ask", item, isclose(d(t), v))
    best, right = 3 * sqrt(3) / 2, 1 + sqrt(2)
    show("task_answer", "3 sin 60° = 3√3/2 ≈ 2,598", isclose(3 * d(60), best) and dec(best, 3) == "2,598")
    show("task_answer", "x̄ = (A + B + C)/3 = 60°", F(180, 3) == 60)
    show("task_answer", "(sin x)'' = -sin x < 0", all(-d(t) < 0 for t in range(1, 180)))
    show("task_answer", "0 < x < π")
    grid = [d(a) + d(b) + d(180 - a - b) for a in range(2, 178, 2) for b in range(2, 180 - a, 2)]
    show("task_answer", "(sin A + sin B + sin C)/3 <= sin 60°", max(grid) <= best + 1e-12)
    check("task_answer", "the likely wrong answer 1 + √2 ≈ 2,414 is smaller, 3 is larger", isclose(d(90) + 2 * d(45), right) and dec(right, 3) == "2,414" and right < best < 3)
    show("task_answer", "A = B = C = 60°", isclose(max(grid), best))
    check("task_answer", f"{len(grid)} triangles: none above, only the equilateral one reaches it", sum(isclose(g, best, abs_tol=1e-9) for g in grid) == 1)
    check("task_answer", "every right triangle stays at or under 1 + √2", all(1 + d(b) + d(90 - b) <= right + 1e-12 for b in range(1, 90)))
    check("task_answer", "the triangles of the picture have 180 degrees", all(sum(t) == 180 for t in ((30, 40, 110), (20, 70, 90), (35, 50, 95), (60, 60, 60))))
    for item in ("α_i > 0", "α_1 + ... + α_n = 1", "f(x̄) <= ȳ", "f(x̄) >= ȳ", "x̄ = Σα_i x_i", "ȳ = Σα_i f(x_i)", "f'' >= 0", "f'' <= 0"):
        show("takeaway", item)


# ---- 3. the voice
WORDS = {"հարյուր ութսուն": 180, "վաթսուն": 60, "տասներկու": 12, "մինուս երկու": -2, "մինուս չորս": -4, "մինուս մեկ": -1, "զրո": 0, "մեկ": 1,
         "երկու": 2, "երեք": 3, "չորս": 4, "հինգ": 5, "վեց": 6, "ութ": 8, "ինն": 9, "կես": F(1, 2)}
ENDING = r"(?:ը|ն|ի|ով|ից|ում|յից|յում|սը|սն|ին)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|ինն|իննսուն|տաս|քսան|երեսուն|քառասուն|հիսուն|"
                       r"վաթսուն|յոթանասուն|հարյուր|հազար|միլիոն|կես|քառորդ|կրկնակի|մինուս)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում"}                    # "in the comments"


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "").replace("մինուս ֆունկցիան", "")                       # -f, no number
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    x, y = centre((1, 3), (0, 4))
    middle = centre((1, 1), (0, 4))
    m = centre((1, 1), (-2, 0), cube)
    want = {
        "hook": [3],
        "predict_ask": [], "predict_answer": [],            # "first", "second", "third" are not numbers here
        "centre": [2, 2],
        "compute_ask": [2, 0, 1, 4, 3],
        "compute_answer": [x, y, 2, 1 + 3, *middle, square(x), y - square(x)],
        "chord": [F(1, 2), F(1, 2), 2],
        "convex": [2],
        "many": [len(FOUR)],
        "line_ask": [centre((1, 1, 1, 1), FOUR)[0], 3, 1],  # "none of them", literally "not one"
        "line_answer": [2, 0],
        "jensen": [],
        "break_ask": [2],
        "break_answer": [-2, 0, m[1], cube(m[0]), 2, 0],
        "second": [],
        "concave": [0],
        "means_ask": [2, 2, 8, F(2 + 8, 2), 4, 1],          # 1 over x
        "means_answer": [2, 8, 4, 4, 5],
        "task_ask": [180, 3],
        "task_answer": [3, F(180, 3), 3, F(180, 3), 3, 1],
        "takeaway": [2],                                    # "the two cases"
        "closing": [1, 3],
    }
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        check(beat, f"voice: {', '.join(map(str, got)) or 'no number'}", got == want.get(beat))
    whole = " ".join(text.values())
    check("voice", "no Latin letter and no digit in the narration", not re.search(r"[A-Za-z0-9]", whole))
    check("voice", "«անընդհատ» is not said", "անընդհատ" not in whole.lower())
    check("voice", "the wire is named before `convex` only, and never together with the chord", all(
        "մետաղալար" not in t.lower() for k, t in text.items() if list(text).index(k) > list(text).index("centre")))
    check("voice", "one term for the centre", "զանգված" not in whole and "ծանրության կենտրոն" in text["hook"])


# ---- 4. the plan against the narration
def table(marker, columns):
    """The rows of the table that follows <!-- marker --> in PLAN.md, header and rule left out; a pipe in a formula is \\|."""
    lines = PLAN.read_text(encoding="utf-8").split(f"<!-- {marker} -->")[1].strip().splitlines()
    rows = []
    for line in lines:
        if not line.startswith("|"):
            break
        cells = [c.strip().replace("\0", "|") for c in line.replace("\\|", "\0").strip().strip("|").split("|")]
        if len(cells) != columns:
            raise ValueError(f"{len(cells)} cells instead of {columns}: {line[:80]}")
        rows.append(cells)
    return rows[2:]


def plan_against_voice(text):
    rows = table(f"beats:{KEY}", 4)
    keys = [r[0].strip("`") for r in rows]
    check("plan", f"the {len(keys)} beats of PLAN.md are the beats of the narration, in this order", keys == list(text))
    check("plan", "16 to 22 beats", 16 <= len(keys) <= 22)
    pairs = items = 0
    for key, (_, english, screen, numbers) in zip(keys, rows):
        at = [-1, -1]
        found = re.findall(r'"([^"]+)" \[([^\]]+)\]', screen)
        pairs += len(found)
        for en, hy in found:
            now = [english.find(en, at[0] + 1), text[key].find(hy, at[1] + 1)]
            if min(now) < 0:
                check(key, f'anchor "{en}" [{hy}] missing or out of order in '
                           f'{" and ".join(w for w, i in zip(("the English", "the Armenian"), now) if i < 0)}', False)
            at = [max(a, b) for a, b in zip(at, now)]
        check(key, f"{len(found)} anchors in both languages, every numbered step starts at one", len(found) >= 3
              and len(re.findall(r"(?:^|<br>)\d+\. ", screen)) == len(re.findall(r'(?:^|<br>)\d+\. At "', screen)) >= 3)
        listed = set(re.findall(r"`([^`]+)`", numbers))
        items += len(listed)
        if listed != shown.get(key, set()):
            check(key, f"last column and computed items differ: {sorted(listed ^ shown.get(key, set()))}", False)
        pause = re.findall(r"\[Դադար տվեք\] the pause sign; after the last syllable the ring: (\d+) s of thinking time", screen)
        if key in PAUSE:
            check(key, f"the sign comes with the words, the ring after the last syllable, {PAUSE[key]} s, as the last step", pause == [str(PAUSE[key])]
                  and found[-1][1] == "Դադար տվեք")
        hold = re.findall(r"\*\*Hold (\d+) s\*\*", screen)
        check(key, f"silent hold in PLAN.md: {hold[0] if hold else 'none'}", hold == ([str(HOLD[key])] if key in HOLD else []))
        check(key, "the closing question is not answered here", not re.search(r"linear|modulus|\bcorner|\bequality|գծային|մոդուլ", english + screen + text[key]))
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")
    for words, first in SCREEN_SPOILERS:
        early = [k for k, r in zip(keys[:keys.index(first)], rows) if words in " ".join(r[2:])]
        check(first, f"'{words}' is not on the screen before this beat{': ' + str(early) if early else ''}", not early)


# what would answer a stop, and the beat that may say or show it first
SPOILERS = [("մոտենում է այդ", "predict_answer"), ("տասներկու", "compute_answer"), ("շոշափ", "line_ask"), ("ճիշտ կենտրոնի տակ", "line_answer"),
            ("մինուս", "break_answer"), ("բացասական է", "break_answer"), ("լոգարիթմ", "means_answer"), ("գոգավոր", "concave"), ("վաթսուն", "task_answer"),
            ("հավասարակողմ", "task_answer"), ("Յենսեն", "jensen")]
SCREEN_SPOILERS = [("12", "compute_answer"), ("f(3)", "compute_answer"), ("(1; 1)", "line_answer"), ("x̄^2", "line_answer"), ("-4 <", "break_answer"),
                   ("a + b < 0", "break_answer"), ("ln 4", "means_answer"), ("4,5", "means_answer"), ("3,2", "means_answer"), ("concave", "concave"),
                   ("= 60°", "task_answer"), ("equilateral", "task_answer"), ("2,598", "task_answer")]


def seconds(s):
    return len(s) / RATE * 60


def stops_and_length(text):
    order = list(text)
    for words, first in SPOILERS:
        early = [k for k in order[:order.index(first)] if words.lower() in text[k].lower()]
        check(first, f"«{words}» is not said before this beat{': ' + str(early) if early else ''}", not early)
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table(f"stops:{KEY}", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four", {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
    check("stops", "«Դադար տվեք» is said in these beats only", [k for k, t in text.items() if "Դադար տվեք" in t] == list(PAUSE))
    check("stops", "every pause is 5 to 8 s long", all(5 <= p <= 8 for p in PAUSE.values()))
    t = last = 0
    for key, s in text.items():
        gap = t + seconds(s) - last                         # the ring starts after the last syllable
        t += seconds(s) + PAD
        if key in PAUSE:
            check(key, f"stop {gap:.0f} s after the last one (PLAN.md: {rows.get(key, (0,))[0]}), at most 150",
                  gap <= 150 and abs(gap - rows.get(key, (0,))[0]) < 1)
            check(key, "the voice asks to pause in its last sentence", s.rstrip("։").split("։")[-1].strip().startswith("Դադար տվեք"))
            t += PAUSE[key]
            last = t
        t += HOLD.get(key, 0)
    size, quiet = sum(map(len, text.values())), sum(PAUSE.values()) + sum(HOLD.values())
    line = (f"{len(text)} beats, {size} characters, {int(t // 60)}:{int(t % 60):02d} with {quiet:g} s of pauses and holds and "
            f"{PAD * len(text):.1f} s after the beats")
    slow = size / (540 - quiet - PAD * len(text)) * 60
    plan = " ".join(PLAN.read_text(encoding="utf-8").split())
    check("length", line, 420 <= t <= 540)
    check("length", "PLAN.md says the same", line in plan)
    check("length", f"nine minutes are reached at {slow:.0f} characters a minute, PLAN.md says the same", f"reached at {slow:.0f} characters a minute" in plan)


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "երեք ուլունք", "Որտե՞ղ", 6.0),                                 # beads slide on, then change their weights
    ("predict_answer", "Ծանրացնենք ամենացածր", "մոտենում է այդ", 6.0),       # the weight 1 to 20, the centre comes down
    ("centre", "ընդհանուր կշռի վրա", None, 4.0),                             # weight 2, both fractions change, then the general line
    ("chord", "Կենտրոնը սահում", "կշռի կեսը", 4.5),                          # the centre slides along the chord to its middle
    ("chord", "կշռի կեսը", "Գրաֆիկի երկու", 4.0),                            # and on, almost to the left bead
    ("many", "փոխենք բոլոր", "Ի՞նչն է պահում", 14.5),                        # high point 1
    ("line_ask", "բարձրությունները հաշվենք", "Հիմա կենտրոնի", 4.0),          # arrows from the line to the beads
    ("line_answer", "Շոշափողը գլորվում", None, 11.0),                            # high point 2: the tangent rolls
    ("break_answer", "Միայն դրական", "Զրոյից ձախ", 3.0),                     # the beads go to the right half
    ("second", "Ուրեմն շոշափման", None, 8.0),                               # the product of the two factors on both sides, then two beads
    ("concave", "մինուս ֆունկցիան", "Այսպիսի", 4.0),                         # the picture is mirrored and comes back
    ("means_answer", "Ցանկացած դրական", None, 9.0),                          # the step with the logarithms, then the finished line
    ("task_answer", "չի փոխվում", "երկրորդ ածանցյալը", 5.0),                 # the triangle changes, the centre stays at 60 degrees
    ("task_answer", "հավասարակողմ", None, 5.0),                              # the beads run together
]


def moves(text):
    for beat, a, b, need in MOVES:
        s = text[beat]
        i, j = s.find(a), s.find(b) if b else len(s)
        have = seconds(s[i:j]) + (0 if b else HOLD.get(beat, 0) + PAD)
        check(beat, f"about {have:.1f} s for a move that needs {need:.1f} s", 0 <= i < j and have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    for part in (first_picture, two_beads, four_beads, cubes, means, triangle):
        part()
    voice(text)
    plan_against_voice(text)
    stops_and_length(text)
    moves(text)
    print(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    for beat, what in fails:
        print(f"  failed: [{beat}] {what}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
