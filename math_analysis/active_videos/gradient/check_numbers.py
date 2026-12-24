"""The numbers of the video "in which direction is the climb steepest?" (ma_gradient), checked exactly, beat by beat.

Run from anywhere (about 2 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/gradient/check_numbers.py
Prints one line per check and a summary, writes no file, exits 1 if any check fails.

What is checked:
- every entry in the last column of the beats table in PLAN.md is recomputed here (numbers), and nothing computed here for a
  beat is missing there;
- the numbers and claims of the voice (spoken), tied to the words in both languages;
- the claims behind them: the steepest direction among many, the wrong answers named in the plan, the points and scales of the
  map, the zoom, the closing question (its answer must not stand in the narration or in the plan);
- no stop is answered before it, neither by the voice nor by the last column of an earlier beat;
- PLAN.md and the narration: the same beats, every anchor "English" [Armenian] in both texts in the order of the plan;
- the stops: at least four, none more than 2:30 after the one before, the times in the plan's table; the length with every
  pause, every **hold n s** of the plan and 0,35 s after each beat;
- enough words over the big moves; the speed of the turning arrow; the pictures stay inside the left part of the screen.
"""
import json
import logging
import math
import re
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_gradient.hy.json"
RATE = 710                                                       # Armenian characters a minute
AFTER = 0.35                                                     # seconds after each beat
PAUSES = {"predict_ask": 6, "compute_ask": 8, "largest_ask": 7, "zero_ask": 7, "slip_ask": 7, "task_ask": 8}
LONGEST_GAP, SHORTEST, LONGEST = 150, 7 * 60, 9 * 60             # seconds

log = logging.getLogger("check_numbers")
fails, done = [], [0]
Q, half, root = sp.Rational, sp.Rational(1, 2), sp.sqrt
x, y, a, b, v1, v2, s = sp.symbols("x y a b v1 v2 s", real=True)
t = sp.symbols("t", positive=True)

f = 10 - x**2 - 2 * y**2
round_hill = 10 - x**2 - y**2
h = x * y / (x**2 + y**2)                                        # outside the origin; h(0, 0) = 0
P0, P1, TOP = (-1, -1), (-2, -1), (0, 0)
NORTH, EAST, TO_TOP = (0, 1), (1, 0), (1 / root(2), 1 / root(2))
V, BEST = (Q(3, 5), Q(4, 5)), (1 / root(5), 2 / root(5))


def check(beat, what, ok):
    ok = bool(ok)
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def same(p, q):
    return sp.simplify(sp.expand(p - q)) == 0


def at(fn, p):
    return fn.subs({x: p[0], y: p[1]}, simultaneous=True)


def grad(fn, p=None):
    g = (sp.diff(fn, x), sp.diff(fn, y))
    return g if p is None else tuple(at(c, p) for c in g)


def dot(p, q):
    return sp.simplify(p[0] * q[0] + p[1] * q[1])


def norm(p):
    return root(dot(p, p))


def slope(fn, p, v):
    """The derivative in the direction v from its definition: the limit of the quotient for t -> 0 (v has length 1)."""
    assert norm(v) == 1, v
    return sp.limit(sp.expand((at(fn, (p[0] + t * v[0], p[1] + t * v[1])) - at(fn, p)) / t), t, 0)


def path_on_the_line():
    """The walker's level line as a path: γ(s) with γ(0) = P₀; its height is 7 for every s, and its velocity at 0 is a multiple of (2, -1)."""
    k = root(3)
    s0 = sp.pi + sp.atan(root(2))                                                                   # cos s0 = -1/√3, sin s0 = -√2/√3
    way = (k * sp.cos(s0 + s), k / root(2) * sp.sin(s0 + s))
    start = tuple(sp.simplify(c.subs(s, 0)) for c in way)
    speed = tuple(sp.simplify(sp.diff(c, s).subs(s, 0)) for c in way)
    return start == P0 and sp.simplify(at(f, way)) == 7, dot(grad(f, P0), speed) == 0 and speed != (0, 0) and same(speed[0], -2 * speed[1])


def rounds(value, shown, digits=2):
    return round(float(value), digits) == shown


def turned(deg):
    """The arrow of length 1 at the angle deg from the gradient of P0, counter-clockwise."""
    c, z = sp.cos(sp.pi * Q(deg) / 180), sp.sin(sp.pi * Q(deg) / 180)
    return (sp.simplify(c * BEST[0] - z * BEST[1]), sp.simplify(z * BEST[0] + c * BEST[1]))


# every entry of the last column of the table, with its computation ------------------------------------------------------

def numbers():
    moved = {x: -1 + a, y: -1 + b}
    quotient = (at(f, (-1 + t * v1, -1 + t * v2)) - 7) / t
    general = {"∂f/∂v(P₀) = (grad f(P₀), v)": all(same(slope(f, P0, v), dot(grad(f, P0), v)) for v in (NORTH, EAST, TO_TOP, V, BEST))}
    ends = {f"θ = {d}°: {w}": same(slope(f, P0, turned(d)), c) for d, w, c in
            ((0, "√20", root(20)), (90, "0", 0), (180, "-√20", -root(20)), (270, "0", 0), (360, "√20", root(20)))}
    return {
        "slopes": {"f(x, y) = 10 - x² - 2y²": True, "P₀ = (-1, -1)": True, "f(P₀) = 10 - 1 - 2 = 7": at(f, P0) == 10 - 1 - 2 == 7,
                   "f'_x = -2x": grad(f)[0] == -2 * x, "f'_y = -4y": grad(f)[1] == -4 * y,
                   "f'_x(P₀) = 2": grad(f, P0)[0] == 2 == slope(f, P0, EAST), "f'_y(P₀) = 4": grad(f, P0)[1] == 4 == slope(f, P0, NORTH)},
        "plane": {"deviation / step: 1,2 → 0,12": all(same(c * Q(12, 10) * (Q(3, 4) + 2 * Q(1, 4)), v) for c, v in ((Q(8, 10), Q(12, 10)), (Q(8, 100), Q(12, 100)))),   # a step of 1,2 at 30° from the east
                  "f(-1 + a, -1 + b) = 7 + 2a + 4b - (a² + 2b²)": same(f.subs(moved, simultaneous=True), 7 + 2 * a + 4 * b - (a**2 + 2 * b**2))},
        "formula": {"v = (v₁, v₂)": True, "abs(v) = √(v₁² + v₂²) = 1": True, "t → 0": True, "t ≠ 0": True,
                    "(f(P₀ + tv) - f(P₀))/t = 2v₁ + 4v₂ - t(v₁² + 2v₂²)": same(quotient, 2 * v1 + 4 * v2 - t * (v1**2 + 2 * v2**2)),
                    "∂f/∂v(P₀) = lim (f(P₀ + tv) - f(P₀))/t = 2v₁ + 4v₂": same(sp.limit(sp.expand(quotient), t, 0), 2 * v1 + 4 * v2)
                    and same(sp.limit(sp.expand(quotient.subs(t, -t)), t, 0), 2 * v1 + 4 * v2)},                # from both sides
        "compute_ask": {"v = (3/5, 4/5)": True, "9/25 + 16/25 = 1": V[0]**2 + V[1]**2 == Q(9, 25) + Q(16, 25) == 1},
        "compute_answer": {
            "2·(3/5) + 4·(4/5) = 22/5 = 4,4": slope(f, P0, V) == Q(22, 5) == Q(44, 10), "4,4 > 4": Q(44, 10) > slope(f, P0, NORTH) == 4,
            "w = (1, 1): 2 + 4 = 6": dot((2, 4), (1, 1)) == 6, "abs(w) = √2": norm((1, 1)) == root(2),
            "6/√2 = 3√2 ≈ 4,24 < 4,4": same(6 / root(2), 3 * root(2)) and same(slope(f, P0, TO_TOP), 3 * root(2)) and rounds(3 * root(2), 4.24)
            and 18 < Q(44, 10)**2},
        "largest_ask": {"g = (2, 4)": grad(f, P0) == (2, 4), "∂f/∂v(P₀) = 2v₁ + 4v₂ = (g, v)": dot((2, 4), (v1, v2)) == 2 * v1 + 4 * v2,
                        "(g, v) = abs(g)·abs(v)·cos φ = abs(g)·cos φ": all(same(dot((2, 4), turned(d)), root(20) * sp.cos(sp.pi * Q(d) / 180)) for d in (0, 45, 90, 180))},
        "gradient": {
            "abs(g) = √(2² + 4²) = √20 ≈ 4,47": norm((2, 4)) == root(20) and rounds(root(20), 4.47), "cos φ ≤ 1": True, "cos φ = 1: φ = 0°": sp.cos(0) == 1,
            "grad f(P₀) = (f'_x(P₀), f'_y(P₀)) = (2, 4)": grad(f, P0) == (2, 4),
            "4 < 3√2 < 4,4 < √20": 16 < 18 < Q(44, 10)**2 < 20},
        "zero_ask": {"(g, w)/abs(w) = 0": same(slope(f, P0, tuple(c / root(5) for c in (2, -1))), 0), "g = (2, 4)": True, "w ≠ (0, 0)": True},
        "turn": {"2·2 + 4·(-1) = 0": dot((2, 4), (2, -1)) == 0, "w = (2s, -s), s ≠ 0": sp.solve(2 * v1 + 4 * v2, v1) == [-2 * v2],
                 "∂f/∂v(P₀) = √20·cos θ": all(same(slope(f, P0, turned(d)), root(20) * sp.cos(sp.pi * Q(d) / 180)) for d in range(0, 360, 30)), **ends},
        "level": {"f(x, y) = c": True, "c = 3, 4, ..., 9": True, "c = 7: x² + 2y² = 3": same(7 - f, x**2 + 2 * y**2 - 3),
                  "γ(0) = P₀, f(γ(s)) = 7": path_on_the_line()[0], "0 = (f∘γ)'(0) = (grad f(P₀), γ'(0))": path_on_the_line()[1]},
        "map": {"10 - x² - y²: grad = -2·(x, y)": grad(round_hill) == (-2 * x, -2 * y)},
        "slip_ask": {"h(x, y) = xy/(x² + y²)": True, "h(0, 0) = 0": True, "h(x, 0) = 0": h.subs(y, 0) == 0, "h(0, y) = 0": h.subs(x, 0) == 0,
                     "h'_x(0, 0) = h'_y(0, 0) = 0": sp.limit(h.subs({x: t, y: 0}) / t, t, 0) == 0 == sp.limit(h.subs({x: 0, y: t}) / t, t, 0),
                     "h(x, x) = ?": True, "x ≠ 0": True},
        "slip_answer": {
            "h(x, x) = x²/(2x²) = 1/2": sp.simplify(h.subs(y, x)) == half, "x ≠ 0": True,
            "v = (1, 1)/√2: (h(tv) - h(0, 0))/t = 1/(2t)": same(at(h, (t / root(2), t / root(2))) / t, 1 / (2 * t)),
            "t → 0+: 1/(2t) → +∞": sp.limit(1 / (2 * t), t, 0, "+") == sp.oo},
        "theorem": {
            **general, "abs(v) = 1": True, "(f(P₀ + tv) - f(P₀))/t = (grad f(P₀), v) + ε(t)": True,
            "t → 0: ε(t) → 0": all(sp.limit(sp.expand((at(f, (p[0] + t * V[0], p[1] + t * V[1])) - at(f, p)) / t - dot(grad(f, p), V)), t, 0) == 0 for p in (P0, P1, TOP)),
            "grad f(P₀) = (0, 0): ∂f/∂v(P₀) = 0": grad(f, TOP) == (0, 0) and all(slope(f, TOP, v) == 0 for v in (NORTH, EAST, TO_TOP, V, BEST))},
        "task_ask": {"f(x, y) = 10 - x² - 2y²": True, "f'_x = -2x": grad(f)[0] == -2 * x, "f'_y = -4y": grad(f)[1] == -4 * y, "P₁ = (-2, -1)": at(f, P1) == 4,
                     "grad f(P₁) = ( ? ; ? )": True, "abs(grad f(P₁)) = ?": True},
        "task_answer": {
            "grad f(P₁) = (4, 4)": grad(f, P1) == (4, 4),
            "abs(grad f(P₁)) = √32 = 4√2 ≈ 5,66": norm(grad(f, P1)) == root(32) == 4 * root(2) and rounds(root(32), 5.66),
            "(0, 0) - P₁ = (2, 1)": (0 - P1[0], 0 - P1[1]) == (2, 1),
        },
        "takeaway": {"grad f(P₀) ≠ (0, 0)": True, "∂f/∂v(P₀) = (grad f(P₀), v) = abs(grad f(P₀))·cos φ": all(general.values()), "abs(v) = 1": True},
        "closing": {"P₀ = (-1, -1)": True, "grad f(x, y) = (-2x, -4y)": grad(f) == (-2 * x, -4 * y)},
    }


# the voice: (beat, Armenian words, English words, is it true?) -----------------------------------------------------------

def spoken():
    return [
        ("hook", "գագաթը ճիշտ հյուսիս-արևելքում է", "the top is exactly to the north-east", (0 - P0[0]) == (0 - P0[1]) > 0 and grad(f, TOP) == (0, 0)),
        ("slopes", "տասը հանած իքս քառակուսի, հանած երկու իգրեկ քառակուսի", "ten minus x squared, minus two y squared", True),
        ("slopes", "երկու կոորդինատն էլ մինուս մեկ է, բարձրությունը՝ յոթ", "Both coordinates of the walker are minus one, the height is seven", at(f, P0) == 7),
        ("slopes", "Դեպի արևելք թեքությունը երկու է, դեպի հյուսիս՝ չորս", "To the east the slope is two, to the north four",
         slope(f, P0, EAST) == 2 and slope(f, P0, NORTH) == 4),
        ("formula", "երկու անգամ առաջին կոորդինատն է՝ գումարած չորս անգամ երկրորդը", "two times the first coordinate plus four times the second",
         grad(f, P0) == (2, 4)),
        ("compute_ask", "երեք հինգերորդ դեպի արևելք, չորս հինգերորդ դեպի հյուսիս", "three fifths to the east, four fifths to the north", norm(V) == 1),
        ("compute_ask", "հյուսիսի և հյուսիս-արևելքի միջև", "between the north and the north-east", 0 < V[0] < V[1]),
        ("compute_answer", "Քսաներկու հինգերորդ, այսինքն՝ չորս ամբողջ չորս տասնորդական", "Twenty-two fifths, that is, four point four", slope(f, P0, V) == Q(22, 5)),
        ("compute_answer", "մեկ, մեկ վեկտորը։ Գումարը վեց է", "The vector one, one looks there. The sum is six", dot((2, 4), (1, 1)) == 6 and same(TO_TOP[0], TO_TOP[1])),
        ("compute_answer", "մեկ չէ, այլ արմատ երկու", "is not one but root two", norm((1, 1)) == root(2)),
        ("compute_answer", "մոտ չորս ամբողջ քսանչորս հարյուրերորդական", "about four point two four", rounds(slope(f, P0, TO_TOP), 4.24)),
        ("compute_answer", "առաջին երկու տարբերակը ճիշտ չեն", "the first two options are not right", slope(f, P0, V) > slope(f, P0, TO_TOP) > slope(f, P0, NORTH)),
        ("largest_ask", "վեկտոր՝ երկու, չորս", "a vector: two, four", grad(f, P0) == (2, 4)),
        ("gradient", "Արմատ քսան՝ մոտ չորս ամբողջ քառասունյոթ հարյուրերորդական", "Root twenty: about four point four seven", rounds(norm((2, 4)), 4.47)),
        ("gradient", "Սլաքը հյուսիսի և հյուսիս-արևելքի միջև է", "The arrow is between the north and the north-east", 0 < BEST[0] < BEST[1]),
        ("turn", "երկու և մինուս մեկ. չորս հանած չորս՝ զրո", "two and minus one: four minus four is zero", dot((2, 4), (2, -1)) == 4 - 4 == 0),
        ("turn", "հակառակ կողմում վայրէջքն է ամենակտրուկը", "on the opposite side it is the descent that is steepest", same(slope(f, P0, turned(180)), -root(20))),
        ("level", "Այս գծով գնալիս բարձրությունը մնում է յոթ", "Going along this line the height stays seven", path_on_the_line()[0]),
        ("map", "գագաթից բացի բոլոր կետերում գրադիենտը կնայեր գագաթին", "at every point except the top the gradient would look at the top", grad(round_hill) == (-2 * x, -2 * y)),
        ("slip_ask", "երկու մասնակի ածանցյալն էլ զրո են", "both partial derivatives are zero", h.subs(y, 0) == 0 == h.subs(x, 0)),
        ("slip_answer", "Այդ ուղղի վրա արժեքը մեկ երկրորդ է, իսկ հենց սկզբնակետում՝ զրո", "On this line the value is one half, but at the origin itself zero", sp.simplify(h.subs(y, x)) == half),
        ("theorem", "եթե գրադիենտը զրո է, ինչպես գագաթում, բոլոր ուղղություններով թեքությունը զրո է", "if the gradient is zero, as at the top, the slope is zero in all directions",
         grad(f, TOP) == (0, 0) and dot((0, 0), (v1, v2)) == 0),
        ("task_ask", "իքսը մինուս երկու է, իգրեկը՝ մինուս մեկ", "x is minus two, y is minus one", P1 == (-2, -1)),
        ("task_answer", "Գրադիենտը չորս, չորս է", "The gradient is four, four", grad(f, P1) == (4, 4)),
        ("task_answer", "թեքությունը՝ արմատ երեսուներկու", "the slope is root thirty-two", norm(grad(f, P1)) == root(32)),
        ("task_answer", "երկու միավոր դեպի արևելք է և միայն մեկ միավոր դեպի հյուսիս", "two units to the east and only one unit to the north", (0 - P1[0], 0 - P1[1]) == (2, 1)),
        ("task_answer", "տանում էր դեպի գագաթ, բայց ամենակտրուկը չէր", "led to the top, but it was not the steepest", slope(f, P0, TO_TOP)**2 < 20),
        ("task_answer", "Այստեղ հակառակն է", "Here it is the other way round", slope(f, P1, TO_TOP) == root(32) and 2 * 1 - 1 * 1 != 0),
    ]


def claims():
    """What stands behind the pictures and in the text around the table."""
    g = (2.0, 4.0)
    all_slopes = [(g[0] * math.cos(math.radians(d / 10)) + g[1] * math.sin(math.radians(d / 10)), d / 10) for d in range(3600)]
    top = max(all_slopes)
    check("gradient", f"steepest of 3600 directions: {top[0]:.4f} at {top[1]}° from the east, between the north-east (45°) and the north (90°)",
          abs(top[0] - math.sqrt(20)) < 1e-4 and abs(top[1] - math.degrees(math.atan2(2, 1))) < 0.06 and 45 < top[1] < 90)
    check("gradient", "the gradient and the way to the top differ by 18,4°", rounds(sp.deg(sp.acos(dot(BEST, TO_TOP))), 18.4, 1))
    check("compute_ask", "wrong answers: 22 without the fifths (length 5), 3 as the mean of 2 and 4", dot((2, 4), (3, 4)) == 22 and norm((3, 4)) == 5)
    check("zero_ask", "wrong answers: (-2, -4) gives -20, (-1, 2) gives 6", dot((2, 4), (-2, -4)) == -20 and dot((2, 4), (-1, 2)) == 6)
    check("zero_ask", "swapped with one sign changed is right: (4, -2) and (-4, 2)", dot((2, 4), (4, -2)) == 0 == dot((2, 4), (-4, 2)))
    check("level", "(2, -1) is the direction of the tangent of x² + 2y² = 3 at (-1, -1)", dot(grad(x**2 + 2 * y**2, P0), (2, -1)) == 0)
    check("map", "the line through P₀ along the gradient passes the top at the distance 1/√5",
          same(sp.Abs((0 - P0[0]) * BEST[1] - (0 - P0[1]) * BEST[0]), 1 / root(5)))
    pts = {(-1, 1): 7, (root(3), 0): 7, (1, -root(Q(5, 2))): 4, (-root(6), 0): 4}
    check("map", "the four points of the build notes lie on the lines 7, 7, 4, 4", all(at(f, p) == n for p, n in pts.items()))
    check("map", "none of them is the task point or a mirror image of it", not any((abs(p[0]), abs(p[1])) == (2, 1) for p in pts))
    check("map", "at 1 : 4 every tip would lie on the x axis", same(y + grad(f)[1] / 4, 0))
    check("map", "P₀ lies on the line 7, P₁ on the line 4, the foot of the hill is the line 2: x² + 2y² = 8", at(f, P0) == 7 and at(f, P1) == 4 and same(f - 2, 8 - x**2 - 2 * y**2))
    check("slopes", "a whole unit step gains 1 to the east and 2 to the north, and loses 1,2 in the direction of slope 0: slope is not the climb of a step",
          at(f, (0, -1)) - 7 == 1 and at(f, (-1, 0)) - 7 == 2 and same(at(f, (-1 + 2 / root(5), -1 - 1 / root(5))) - 7, -Q(12, 10)))
    c, p1, p2 = sp.symbols("c p1 p2", positive=True)
    check("plane", "the piece in units of v: (f(P₀ + c p) - 7)/c = 2p₁ + 4p₂ - c(p₁² + 2p₂²), the quotient of `formula`",
          same((at(f, (-1 + c * p1, -1 + c * p2)) - 7) / c, 2 * p1 + 4 * p2 - c * (p1**2 + 2 * p2**2)))
    check("plane", "at c = 0,8 the top lies at the distance √2/0,8 ≈ 1,77 of the picture, outside the piece of radius 1,52", rounds(root(2) / Q(8, 10), 1.77))
    check("slip_answer", "the surface does not change under zoom in the plane: h(cx, cy) = h(x, y)", same(h.subs({x: t * x, y: t * y}, simultaneous=True), h))
    check("slip_answer", "from the other side the quotient goes to -∞, so not even an infinite limit exists", sp.limit(half / s, s, 0, "-") == -sp.oo)
    check("task_ask", "wrong answers: the direction (2, 1) has the slope 5,37, the north 4, both below 5,66", slope(f, P1, (2 / root(5), 1 / root(5))) < root(32) and slope(f, P1, NORTH) == 4)
    # the closing question: the way y = c(x) of steepest climb has c' = f'_y / f'_x = 2y/x
    way = -x**2
    check("closing", "the way of the answer starts at P₀, ends at the top and follows the gradient everywhere (never shown or said)",
          way.subs(x, -1) == -1 and way.subs(x, 0) == 0 and same(sp.diff(way, x), grad(f)[1].subs(y, way) / grad(f)[0]))
    check("map", "no point with a gradient lies on it (but P₀)", all(way.subs(x, p[0]) != p[1] for p in pts))
    plain = re.sub(r"[\s·*`]", "", PLAN.read_text(encoding="utf-8"))
    voice = NARRATION.read_text(encoding="utf-8")
    check("closing", "its answer stands neither in PLAN.md nor in the narration",
          not any(w in plain for w in ("y=-x²", "y=x²", "-x²=y", "parabola", "պարաբոլ")) and "պարաբոլ" not in voice)


# the picture -------------------------------------------------------------------------------------------------------------

def inside_the_frame():
    """The piece of the slope and the hill, projected as View does it (persp left out), stay in the left part of the screen."""
    X0, Y0 = -3.3, 0.2

    def box(points, cam):
        ph, th = (math.radians(c) for c in cam)
        q = [(X0 - p * math.sin(th) + r * math.cos(th), Y0 + z * math.sin(ph) - (p * math.cos(th) + r * math.sin(th)) * math.cos(ph)) for p, r, z in points]
        xs, ys = zip(*q)
        return min(xs), max(xs), min(ys), max(ys)

    hill = lambda p, r: 10 - p * p - 2 * r * r
    turn = [math.radians(3 * i) for i in range(120)]
    M, T = (56, -68), (0, -90)
    U, V_, rho, below = 1.25, 0.1875, 1.52, 2.1                      # screen units for the length of v, for one unit of height, the radius of the piece, the map
    for c in (0.8, 0.08):
        g = lambda p, r: 2 * p + 4 * r - c * (p * p + 2 * r * r)
        ground = [(U * d * math.cos(w), U * d * math.sin(w), V_ * g(d * math.cos(w), d * math.sin(w))) for w in turn for d in (0.4, 0.8, 1.2, rho)]
        check("picture", f"c = {c}: the lowest ground is {min(p[2] for p in ground) + below:.2f} above the map", min(p[2] for p in ground) > -below + 0.05)
        x0, x1, y0, y1 = box(ground + [(U * 1.85 * math.cos(w), U * 1.85 * math.sin(w), -below) for w in turn], M)
        check("picture", f"piece of the slope, c = {c}, in M: x {x0:.2f} to {x1:.2f}, y {y0:.2f} to {y1:.2f}", x0 > -6.8 and x1 < 0.4 and y0 > -3.1 and y1 < 3.4)
    U, k = 0.95, 0.3
    pts = [(d * math.sqrt(8) * math.cos(w), 2 * d * math.sin(w)) for w in turn for d in (0.02, 0.25, 0.5, 0.75, 1)]
    for name, cam, up in (("M", M, k * U), ("T", T, 0)):
        x0, x1, y0, y1 = box([(U * p, U * r, up * (hill(p, r) - 2)) for p, r in pts] + [(U * p, U * r, 0) for p, r in pts], cam)
        check("picture", f"the hill in {name}: x {x0:.2f} to {x1:.2f}, y {y0:.2f} to {y1:.2f}", x0 > -6.8 and x1 < 0.2 and y0 > -3.1 and y1 < 3.4)
    check("picture", "the walker's side of the hill is turned to the eye in M", -1 * math.cos(math.radians(-68)) - 2 * math.sin(math.radians(-68)) > 0)


# the plan and the narration ----------------------------------------------------------------------------------------------

def beats_of_plan():
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


# what would give a stop away: words of the voice, entries of the last column. Looked for in every beat up to and with the stop
SPOILERS = {
    "predict_ask": (("գրադիենտ", "արմատ", "հինգերորդ"), ("(3/5, 4/5)", "4,4", "√")),
    "compute_ask": (("քսաներկու", "չորս տասնորդական", "գրադիենտ"), ("22/5", "4,4", "4,24", "√20")),
    "largest_ask": (("արմատ քսան", "քառասունյոթ", "գրադիենտ", "ճիշտ է երրորդ"), ("√20", "4,47", "(1, 2)/√5", "grad f")),
    "zero_ask": (("ուղղահայաց", "երկու և մինուս մեկ", "մակարդակի", "շոշափող", "նորից զրո"), ("(2, -1)", "90°", "(2s, -s)", "cos φ = 0")),
    "slip_ask": (("դիֆերենցելի", "մեկ երկրորդ", "գոյություն չունի", "պայման", "սխալ", "ճիշտ չէ"), ("= 1/2", "1/(2t)", "ε")),
    "task_ask": (("չորս, չորս", "երեսուներկու", "երկու միավոր"), ("(4, 4)", "√32", "5,66", "(2, 1)")),
}


def plan_and_narration(beats, voice):
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order",
          [c[0] for c in beats] == list(voice))
    check("plan", "16 to 22 beats", 16 <= len(beats) <= 22)
    text = "".join(voice.values())
    check("plan", "no Latin letters and no digits in the narration", not re.search(r"[A-Za-z0-9]", text))
    known, seen = numbers(), 0
    for beat, _, _, shown in beats:
        here = re.findall(r"`([^`]+)`", shown)
        for item in here:
            seen += 1
            check(beat, f"shown: {item}", known.get(beat, {}).get(item, False))
        for item in set(known.get(beat, {})) - set(here):
            check(beat, f"computed here but not in the plan: {item}", False)
    check("plan", f"{seen} entries of the last column recomputed", seen > 60)
    english = {c[0]: c[1] for c in beats}
    for beat, hy, en, true in spoken():
        check(beat, f"said: {en}", true and hy in voice[beat] and en in english[beat])
    pairs = 0
    for beat, en_text, screen, _ in beats:
        i = j = -1
        for en, hy in re.findall(r'"([^"]+)" \[([^\]]+)\]', screen):
            pairs += 1
            p, c = en_text.find(en, i + 1), voice[beat].find(hy, j + 1)
            if p < 0 or c < 0:
                check(beat, f'anchor "{en}" [{hy}] missing or out of order in {"English" if p < 0 else "Armenian"}', False)
            i, j = max(i, p), max(j, c)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)
    order = list(voice)
    for stop, (words, shown) in SPOILERS.items():
        upto = order[:order.index(stop) + 1]
        said = [q for q in words for c in upto if q.lower() in voice[c].lower()]
        seen_ = [q for q in shown for c in beats if c[0] in upto and any(q in e for e in re.findall(r"`([^`]+)`", c[3]))]
        check(stop, f"not answered before it ({len(words)} wordings, {len(shown)} entries looked for){': ' + str(said + seen_) if said + seen_ else ''}",
              not said and not seen_)


def clock(sec):
    return f"{int(sec) // 60}:{int(sec) % 60:02d}"


def stops_and_length(beats, voice):
    now, since, rows = 0.0, 0.0, []
    holds = {c: sum(float(v.replace(",", ".")) for v in re.findall(r"\*\*hold ([\d,]+) s\*\*", screen)) for c, _, screen, _ in beats}
    for key, text in voice.items():
        now += len(text) / RATE * 60
        if key in PAUSES:
            check(key, "ends with the pause prompt", re.search(r"Դադար տվեք և (մտածեք|հաշվեք|ընտրեք|լուծեք)։$", text))
            rows.append((key, clock(now), clock(now - since), PAUSES[key]))
            check(key, f"stop at {clock(now)}, {clock(now - since)} after the one before, pause {PAUSES[key]} s",
                  now - since <= LONGEST_GAP and 5 <= PAUSES[key] <= 8)
            now += PAUSES[key]
            since = now
            asked = next(c[2] for c in beats if c[0] == key)
            check(key, "the sign comes with its words, the ring after the last word",
                  '"Pause the video" [Դադար տվեք] the pause sign' in asked and f"after the last word the ring, **{PAUSES[key]} s**" in asked)
            check(key, "no hold besides the pause", holds[key] == 0)
        now += holds[key] + AFTER
    check("stops", f"{len(rows)} stops, at least four", len(rows) >= 4)
    others = [key for key, text in voice.items() if "Դադար տվեք" in text and key not in PAUSES]
    check("stops", "no pause prompt outside the stops", not others)
    table = [[c.strip() for c in line.split("|")] for line in PLAN.read_text(encoding="utf-8").splitlines()]
    table = [(c[2].strip("`"), c[4], c[5], int(c[6].split()[0])) for c in table if len(c) == 9 and c[1].isdigit()]
    check("stops", "the table of the stops in PLAN.md has these times", table == rows)
    if table != rows:
        log.error(f"      computed: {rows}")
    size, silent, between = sum(map(len, voice.values())), sum(holds.values()), AFTER * len(voice)
    check("length", f"{clock(now)} in all, between 7 and 9 minutes", SHORTEST <= now <= LONGEST)
    comma = lambda v: f"{v:g}".replace(".", ",")
    named = (f"{len(voice)} beats, {size} Armenian characters. At {RATE} characters a minute {clock(size / RATE * 60)} of voice, "
             f"{sum(PAUSES.values())} s of pauses, {comma(silent)} s of holds, {comma(round(between, 2))} s between beats: **{clock(now)}.**")
    check("length", f"PLAN.md says: {named}", named in re.sub(r"\s+", " ", PLAN.read_text(encoding="utf-8")))


# (beat, the move starts at these words, it has to be finished at the start of these, or at the end of the beat, seconds needed)
MOVES = [
    ("slopes", "Դեպի արևելք", "դեպի հյուսիս", 1.5),                                # the slope arrow to the east
    ("plane", "որքան խոշորացնում ենք", "քայլը կարելի է բաժանել", 4.0),            # zoom 1 to 10
    ("plane", "իքսերի առանցքի", "Բարձրության փոփոխությունները", 2.5),             # the two legs
    ("formula", "ձգտում է զրոյի", "Այս սահմանը", 3.0),                              # the step shrinks
    ("compute_ask", "մի ուղղություն հյուսիսի", "երեք հինգերորդ", 1.8),            # v turns into the arc
    ("compute_answer", "Բաժանենք", "առաջին երկու տարբերակը", 3.0),                  # w shrinks to the circle
    ("gradient", "միայն երբ սլաքը", "կոչվում է գրադիենտ", 3.0),                    # v turns onto the gradient
    ("level", "Մառախուղը ցրվում է", "Նայենք վերևից", 3.0),                         # dissolve, the net grows
    ("level", "Նայենք վերևից", "Նույն բարձրության կետերը", 2.8),                   # camera M to T, 2,3 s
    ("level", "Այս գծով գնալիս", "շոշափողի ուղղությամբ", 4.0),                    # the dot along the line and back
    ("map", "Մյուս կետերում", "կլոր լիներ", 2.4),                                   # four arrows
    ("map", "կլոր լիներ", "ձգված է", 5.0),                                          # the second map
    ("slip_answer", "Որքան էլ փոքր", "ածանցյալ գոյություն չունի", 5.0),           # the second dot comes nearer
    ("theorem", "մանրադիտակի տակ", "եթե գրադիենտը զրո է", 3.0),                   # zoom once more
    ("theorem", "եթե գրադիենտը զրո է", "չի առանձնանում", 3.0),
    ("task_answer", "Առաջին կետում", "Այստեղ հակառակն է", 4.0),                   # the first point again
]
# the turning arrow: it is at this angle from the gradient when the voice reaches these words; 360° at the end of the beat
TURN = [(0, "Գրադիենտի ուղղությամբ"), (90, "ուղղահայաց դիրքում"), (180, "հակառակ կողմում"), (270, "նորից զրո է"), (360, "կոսինուսի գրաֆիկ")]


def moves(voice):
    for beat, first, end, need in MOVES:
        text = voice[beat]
        i = text.find(first)
        j = len(text) if end is None else text.find(end, i + 1)
        have = (j - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s of voice for a move that needs {need} s", have >= need)
    text, i = voice["turn"], 0
    for (c0, first), (c1, end) in zip(TURN, TURN[1:]):
        i = text.find(first, i)
        j = text.find(end, i + 1)
        have = (j - i) / RATE * 60 if 0 <= i < j else 0.01
        check("turn", f"{c0}° to {c1}° in about {have:.1f} s, {(c1 - c0) / have:.0f}° a second", 10 <= (c1 - c0) / have <= 50)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    log.setLevel(logging.INFO)
    out = logging.StreamHandler(sys.stdout)
    out.setFormatter(logging.Formatter("%(message)s"))
    log.addHandler(out)
    voice = {c["key"]: c["text"] for c in json.loads(NARRATION.read_text(encoding="utf-8"))}
    claims()
    inside_the_frame()
    beats = beats_of_plan()
    plan_and_narration(beats, voice)
    stops_and_length(beats, voice)
    moves(voice)
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
