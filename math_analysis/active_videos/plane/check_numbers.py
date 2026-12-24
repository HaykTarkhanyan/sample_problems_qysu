"""The numbers of the video "a surface under the microscope" (ma_plane), checked exactly, beat by beat.

Run from anywhere (about 4 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/plane/check_numbers.py
Prints one line per check and a summary, writes no file, exits 1 if any check fails.

What is checked:
- every entry in the last column of the beats table in PLAN.md is recomputed here (numbers), and nothing computed here for a
  beat is missing there;
- the numbers and claims of the voice (spoken), tied to the words in both languages;
- the claims behind them: the wrong answers named in the plan, the example for "not necessary", what the eye sees at each zoom,
  the closing question (its answer must not stand in the narration or in the plan);
- no stop is answered before it, neither by the voice nor by the last column of an earlier beat;
- PLAN.md and the narration: the same beats, every anchor "English" [Armenian] in both texts in the order of the plan;
- the stops: at least four, none more than 2:30 after the one before, the times in the plan's table; the length with every
  pause, every **hold n s** of the plan and 0,35 s after each beat;
- enough words over the big moves; the pictures stay inside the lens.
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
NARRATION = ROOT / "animations" / "narration" / "ma_plane.hy.json"
RATE = 710                                                       # Armenian characters a minute
AFTER = 0.35                                                     # seconds after each beat
PAUSES = {"estimate_ask": 8, "predict_ask": 6, "diagonal_ask": 8, "condition_ask": 8, "task_ask": 8}
LONGEST_GAP, SHORTEST, LONGEST = 150, 7 * 60, 9 * 60             # seconds

log = logging.getLogger("check_numbers")
fails, done = [], [0]
Q, half, root = sp.Rational, sp.Rational(1, 2), sp.sqrt
x, y, dx, dy, w = sp.symbols("x y dx dy w", real=True)
t, h, r = sp.symbols("t h r", positive=True)

g = x**2 + y**2                                                  # the first surface, at (1; 1)
f = x**2 * y / (x**2 + y**2)                                     # the second one, 0 at the origin
p = x**2 * y**2 / (x**2 + y**2)                                  # the final task, 0 at the origin
q = x**3 * y / (x**4 + y**2)                                     # the closing question, 0 at the origin
Z = 2 + 2 * dx + 2 * dy                                          # the plane of the first surface
SHARE = 1 / (2 * root(2))


def check(beat, what, ok):
    ok = bool(ok)
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def same(a, b):
    return sp.simplify(sp.expand(a - b)) == 0


def at(fn, a, b):
    return sp.simplify(fn.subs({x: a, y: b}, simultaneous=True))


def rounds(value, shown, digits):
    return round(float(value), digits) == shown


def slope0(fn, a, b):
    """The slope at the origin in the direction (a; b), from its definition; the value at the origin is 0."""
    return sp.limit(at(fn, t * a, t * b) / t, t, 0)


def polar(fn):
    """fn at the distance r in the direction w."""
    return sp.simplify(at(fn, r * sp.cos(w), r * sp.sin(w)))


def error_g(a, b):
    """Bowl minus plane at the increments (a; b)."""
    return sp.expand(at(g, 1 + a, 1 + b) - Z.subs({dx: a, dy: b}))


def dist(a, b):
    return root(a**2 + b**2)


D1, D2 = (Q(1, 10), Q(2, 10)), (Q(1, 100), Q(2, 100))            # the increments of the two points of `estimate_*` and `ratio`
fx = sp.factor(sp.diff(f, x))
BOWL = {"z'_x = 2x": sp.diff(g, x) == 2 * x, "z'_y = 2y": sp.diff(g, y) == 2 * y}
FLAT = {"f'_x(0; 0) = 0": slope0(f, 1, 0) == 0, "f'_y(0; 0) = 0": slope0(f, 0, 1) == 0}
SECOND = {"f(x; y) = x²y/(x² + y²)": True, "f(0; 0) = 0": True}


# every entry of the last column of the table, with its computation ------------------------------------------------------

def numbers():
    zoom = lambda *values: {f"× {v}": True for v in values}
    diag = at(f, h, h)
    return {
        "hook": {**zoom(1, 10, 100), "s = 1": True, "s = 0,1": Q(1, 10) == 1 / Q(10), "s = 0,01": Q(1, 100) == 1 / Q(100)},
        "candidate": {
            "z = x² + y²": True, "P₀ = (1; 1)": True, "z₀ = 1 + 1 = 2": at(g, 1, 1) == 1 + 1 == 2, **BOWL,
            "z'_x(P₀) = 2": at(sp.diff(g, x), 1, 1) == 2, "z'_y(P₀) = 2": at(sp.diff(g, y), 1, 1) == 2,
            "Δx = x - 1": True, "Δy = y - 1": True,
            "Z = 2 + 2Δx + 2Δy": Z.subs({dx: 0, dy: 0}) == 2 and sp.diff(Z, dx) == 2 == sp.diff(Z, dy)},
        "estimate_ask": {
            "P = (1,1; 1,2)": (1 + D1[0], 1 + D1[1]) == (Q(11, 10), Q(12, 10)),
            "z = 1,21 + 1,44 = 2,65": at(g, Q(11, 10), Q(12, 10)) == Q(121, 100) + Q(144, 100) == Q(265, 100),
            "Z = 2 + 2Δx + 2Δy": True, "Z = ?": True, "z - Z = ?": True, "× 4": True, "s = 0,25": Q(25, 100) == 1 / Q(4)},
        "estimate_answer": {
            "Δx = 0,1": True, "Δy = 0,2": True,
            "Z = 2 + 0,2 + 0,4 = 2,6": Z.subs({dx: D1[0], dy: D1[1]}) == 2 + Q(2, 10) + Q(4, 10) == Q(26, 10),
            "2 + 2·1,1 + 2·1,2 = 6,6": 2 + 2 * Q(11, 10) + 2 * Q(12, 10) == Q(66, 10),
            "z - Z = 2,65 - 2,6 = 0,05": error_g(*D1) == Q(265, 100) - Q(26, 10) == Q(5, 100),
            "z - Z = Δx² + Δy² = ρ²": same(error_g(dx, dy), dx**2 + dy**2) and same(dist(dx, dy)**2, dx**2 + dy**2),
            "0,01 + 0,04 = 0,05": D1[0]**2 + D1[1]**2 == Q(1, 100) + Q(4, 100) == Q(5, 100), "ρ = √(Δx² + Δy²)": True},
        "ratio": {
            "ρ ≈ 0,22: E = 0,05, E/ρ ≈ 0,22": rounds(dist(*D1), 0.22, 2) and error_g(*D1) == Q(5, 100) and rounds(error_g(*D1) / dist(*D1), 0.22, 2),
            "P = (1,01; 1,02)": D2 == (D1[0] / 10, D1[1] / 10),
            "ρ ≈ 0,022: E = 0,0005, E/ρ ≈ 0,022": rounds(dist(*D2), 0.022, 3) and error_g(*D2) == Q(5, 10000) and rounds(error_g(*D2) / dist(*D2), 0.022, 3),
            **zoom(40, 400), "E = z - Z": True, "E/ρ = ρ²/ρ = ρ → 0": same(error_g(r * sp.cos(w), r * sp.sin(w)) / r, r)},
        "predict_ask": {"f(x; 0) = 0": f.subs(y, 0) == 0, "f(0; y) = 0": f.subs(x, 0) == 0, **FLAT},
        "predict_answer": {"Z = 0 + A·Δx + B·Δy": True, "A = 0, B = 0: Z = 0": all(FLAT.values())},
        "diagonal_ask": {**SECOND, "(h; h), h > 0": True, "ρ = √(h² + h²) = h√2": same(dist(h, h), h * root(2)),
                         "f(h; h) = ?": True, "f(h; h)/ρ → 0 ?": True},
        "diagonal_answer": {
            "f(h; h) = h³/(2h²) = h/2": same(diag, h**3 / (2 * h**2)) and same(diag, h / 2),
            "f(h; h)/ρ = (h/2)/(h√2) = 1/(2√2) = √2/4 ≈ 0,354": same(diag / dist(h, h), SHARE) and same(SHARE, root(2) / 4) and rounds(SHARE, 0.354, 3),
            "h = 1: 0,5": diag.subs(h, 1) == half, "h = 0,1: 0,05": diag.subs(h, Q(1, 10)) == Q(5, 100), "h = 0,01: 0,005": diag.subs(h, Q(1, 100)) == Q(5, 1000),
            "E = f(h; h) - 0": True},
        "microscope": {**zoom(10, 100, 1000, "10 000"), "f(tx; ty) = t·f(x; y), t > 0": same(at(f, t * x, t * y), t * f), "E/ρ ≈ 0,354": rounds(SHARE, 0.354, 3)},
        "definition": {"P₀ = (x₀; y₀)": True, "Δz = f(x₀ + Δx; y₀ + Δy) - f(x₀; y₀) = A·Δx + B·Δy + E": same(at(g, 1 + dx, 1 + dy) - 2, 2 * dx + 2 * dy + error_g(dx, dy)),
                       "ρ = √(Δx² + Δy²)": True, "ρ → 0: E/ρ → 0": sp.limit(r**2 / r, r, 0) == 0, "E = o(ρ)": True},
        "tangent": {"Δy = 0: Δz/Δx = A + E/Δx → A": sp.limit(sp.expand((at(g, 1 + dx, 1) - 2) / dx), dx, 0) == 2,
                    "A = f'_x(P₀)": at(sp.diff(g, x), 1, 1) == sp.diff(Z, dx), "B = f'_y(P₀)": at(sp.diff(g, y), 1, 1) == sp.diff(Z, dy), "Z = z₀ + A·Δx + B·Δy": True},
        "claim": {
            "abs(f(x; y)) = abs(y)·x²/(x² + y²) ≤ abs(y) → 0 = f(0; 0)": same(f, y * x**2 / (x**2 + y**2)) and same(1 - x**2 / (x**2 + y**2), y**2 / (x**2 + y**2)),
            **FLAT, "E/ρ = 1/(2√2)": same(diag / dist(h, h), SHARE)},
        "condition_ask": SECOND,
        "condition_answer": {
            "(x; y) ≠ (0; 0): f'_x = 2xy³/(x² + y²)²": same(fx, 2 * x * y**3 / (x**2 + y**2)**2),
            "v₁² + v₂² = 1: f(tv₁; tv₂)/t = f(v₁; v₂)": same(polar(f) / r, sp.cos(w)**2 * sp.sin(w)),
            "f'_x(h; h) = 2h⁴/(4h⁴) = 1/2": at(fx, h, h) == half == 2 * h**4 / (4 * h**4), "f'_x(0; 0) = 0": FLAT["f'_x(0; 0) = 0"]},
        "theorem": {**BOWL, "x²·sin(1/x)": sp.limit(x**2 * sp.sin(1 / x) / x, x, 0) == 0, "0 for x = 0": True, "E/ρ → 0": True},
        "steps": {"f'_x(P₀)": True, "f'_y(P₀)": True, "Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy": True, "E/ρ → 0 ?": True,
                  "E/ρ = 1/(2√2)": same(diag / dist(h, h), SHARE), "E/ρ = ρ → 0": same(error_g(r * sp.cos(w), r * sp.sin(w)) / r, r)},
        "task_ask": {"p(x; y) = x²y²/(x² + y²)": True, "p(0; 0) = 0": True, "ρ = √(x² + y²)": True, "Z = ?": True, "E/ρ → 0 ?": True},
        "task_answer": {
            "p(x; 0) = 0": p.subs(y, 0) == 0, "p(0; y) = 0": p.subs(x, 0) == 0, "Z = 0": slope0(p, 1, 0) == 0 == slope0(p, 0, 1),
            "0 ≤ x²/(x² + y²) ≤ 1": same(1 - x**2 / (x**2 + y**2), y**2 / (x**2 + y**2)),
            "p = y²·x²/(x² + y²) ≤ y² ≤ ρ²": same(p, y**2 * x**2 / (x**2 + y**2)) and same(y**2 - p, y**4 / (x**2 + y**2)),
            "0 ≤ E/ρ ≤ ρ²/ρ = ρ → 0": same(polar(p) / r, r * sp.cos(w)**2 * sp.sin(w)**2),
            "p(tx; ty) = t²·p(x; y)": same(at(p, t * x, t * y), t**2 * p), **zoom(1, 100)},
        "takeaway": {"Z = z₀ + f'_x(P₀)·Δx + f'_y(P₀)·Δy": True, "E = z - Z": True, "ρ → 0: E/ρ → 0": True, "x²y/(x² + y²)": True},
        "closing": {"q(x; y) = x³y/(x⁴ + y²)": True, "q(0; 0) = 0": True,
                    "v₁² + v₂² = 1: q(tv₁; tv₂)/t → 0": all(slope0(q, a, b) == 0 for a, b in ((1, 0), (0, 1), (Q(3, 5), Q(4, 5)), (Q(4, 5), -Q(3, 5)), (-1 / root(2), 1 / root(2))))
                    and sp.limit((q.subs({x: t * dx, y: t * dy}, simultaneous=True) / t).subs({dx: Q(5, 13), dy: Q(12, 13)}), t, 0) == 0,
                    "Z = 0 ?": True},
    }


# the voice: (beat, Armenian words, English words, is it true?) -----------------------------------------------------------

def spoken():
    ten = lambda e: sp.simplify(e(r) / e(r / 10))
    return [
        ("candidate", "իքս քառակուսի գումարած իգրեկ քառակուսի է", "x squared plus y squared", True),
        ("candidate", "երկու կոորդինատն էլ մեկ է, բարձրությունը՝ երկու", "both coordinates are one, the height is two", at(g, 1, 1) == 2),
        ("candidate", "այստեղ երկուսն էլ երկու են", "here both are two", at(sp.diff(g, x), 1, 1) == 2 == at(sp.diff(g, y), 1, 1)),
        ("candidate", "երկու է՝ գումարած իքսի և իգրեկի աճերի կրկնապատիկները", "two plus twice the increments of x and of y", Z == 2 + 2 * dx + 2 * dy),
        ("estimate_ask", "իքսը մեկ ամբողջ մեկ տասնորդական է, իգրեկը՝ մեկ ամբողջ երկու տասնորդական", "x is one point one, y is one point two", True),
        ("estimate_ask", "երկու ամբողջ վաթսունհինգ հարյուրերորդական", "two point six five", at(g, Q(11, 10), Q(12, 10)) == Q(265, 100)),
        ("estimate_answer", "Երկու ամբողջ վեց տասնորդական", "Two point six", Z.subs({dx: D1[0], dy: D1[1]}) == Q(26, 10)),
        ("estimate_answer", "Սխալանքը հինգ հարյուրերորդական է", "The error is five hundredths", error_g(*D1) == Q(5, 100)),
        ("estimate_answer", "աճերի քառակուսիների գումարն է՝ երկու կետերի հեռավորության քառակուսին", "the sum of the squares of the increments: the square of the distance",
         same(error_g(dx, dy), dist(dx, dy)**2)),
        ("ratio", "փոքրանում է տասն անգամ, սխալանքը փոքրանում է հարյուր անգամ", "ten times smaller, the error gets a hundred times smaller", ten(lambda d: error_g(d * sp.cos(w), d * sp.sin(w))) == 100),
        ("predict_ask", "երկու առանցքների վրա բարձրությունը զրո է", "on the two axes the height is zero", f.subs(y, 0) == 0 == f.subs(x, 0)),
        ("predict_ask", "երկու մասնակի ածանցյալն էլ զրո են", "both partial derivatives are zero", all(FLAT.values())),
        ("diagonal_ask", "համարիչը իքս քառակուսի անգամ իգրեկ է, հայտարարը՝ իքս քառակուսի գումարած իգրեկ քառակուսի", "the numerator is x squared times y, the denominator x squared plus y squared",
         same(f, x**2 * y / (x**2 + y**2))),
        ("diagonal_ask", "հաշ անգամ արմատ երկու է", "h times root two", same(dist(h, h), h * root(2))),
        ("diagonal_answer", "Բարձրությունը հաշի կեսն է", "The height is half of h", same(at(f, h, h), h / 2)),
        ("diagonal_answer", "մոտ երեսունհինգ հարյուրերորդական, որքան էլ փոքր լինի հաշը", "about thirty-five hundredths, however small h is", rounds(SHARE, 0.35, 2) and same(at(f, h, h) / dist(h, h), SHARE)),
        ("microscope", "բարձրությունն էլ է փոքրանում ճիշտ տասն անգամ", "the height too gets exactly ten times smaller", ten(lambda d: at(f, d * sp.cos(w), d * sp.sin(w))) == 10),
        ("claim", "սկզբնակետում այն անընդհատ է, մասնակի ածանցյալներ ունի, բայց դիֆերենցելի չէ", "at the origin it is continuous, it has partial derivatives, but it is not differentiable",
         sp.limit(polar(f), r, 0) == 0 and all(FLAT.values()) and SHARE != 0),
        ("condition_answer", "Սկզբնակետով անցնող ամեն ուղղի վրա մակերևույթն ուղիղ գիծ է", "On every line through the origin the surface is a straight line",
         same(at(f, dx * sp.cos(w), dx * sp.sin(w)), dx * sp.cos(w)**2 * sp.sin(w))),                       # dx: any sign, both halves of the line
        ("condition_answer", "ըստ իքսի ածանցյալը մեր ուղղի վրա մեկ երկրորդ է, հենց սկզբնակետում՝ զրո", "the derivative in x is one half on our line, and zero at the origin itself",
         at(fx, h, h) == half == at(fx, -h, -h) and FLAT["f'_x(0; 0) = 0"]),
        ("task_ask", "համարիչը իքս քառակուսի անգամ իգրեկ քառակուսի է", "the numerator is x squared times y squared", True),
        ("task_answer", "Առանցքների վրա բարձրությունը նորից զրո է", "On the axes the height is zero again", p.subs(y, 0) == 0 == p.subs(x, 0)),
        ("task_answer", "բարձրությունը մեծ չէ իգրեկի քառակուսուց, իսկ դա էլ՝ հեռավորության քառակուսուց", "the height is not greater than y squared, and that not greater than the square of the distance",
         same(y**2 - p, y**4 / (x**2 + y**2))),
        ("task_answer", "հարաբերությունը մեծ չէ հեռավորությունից և ձգտում է զրոյի", "the ratio is not greater than the distance and goes to zero", same(polar(p) / r, r * (sp.sin(2 * w) / 2)**2)),
        ("closing", "Համարիչը իքս խորանարդ անգամ իգրեկ է, հայտարարը՝ իքսի չորրորդ աստիճան գումարած իգրեկ քառակուսի", "The numerator is x cubed times y, the denominator x to the fourth plus y squared",
         same(q, x**3 * y / (x**4 + y**2))),
    ]


def claims():
    """What stands behind the pictures and in the text around the table."""
    check("estimate_ask", "wrong answers: 6,6 with the coordinates, 2,3 without the slopes", 2 + 2 * Q(11, 10) + 2 * Q(12, 10) == Q(66, 10) and 2 + D1[0] + D1[1] == Q(23, 10))
    check("predict_ask", "a plane with slope 0 along both axes is Z = 0; every other one leaves an axis", sp.solve([slope0(dx * x + dy * y, 1, 0), slope0(dx * x + dy * y, 0, 1)], [dx, dy]) == {dx: 0, dy: 0})
    check("diagonal_ask", "wrong answer 1/2: divided by the leg h, not by the distance", same(at(f, h, h) / h, half))
    check("diagonal_ask", "for h < 0 the ratio is -1/(2√2)", same(at(f, -h, -h) / dist(h, h), -SHARE))
    check("task_ask", "on y = x the ratio is h/(2√2) and goes to 0", same(at(p, h, h) / dist(h, h), h / (2 * root(2))))
    check("task_answer", "the sharper bound of the brief: p ≤ ρ²/4", same(polar(p), r**2 * sp.sin(2 * w)**2 / 4))
    top = max(math.cos(a)**2 * math.sin(a) for a in (math.radians(k / 10) for k in range(3600)))
    check("build", f"the largest height of the second surface on the circle of radius 1: {top:.4f} = 2/(3√3)", abs(top - 2 / (3 * math.sqrt(3))) < 1e-5)
    # not necessary: x² sin(1/x) is differentiable at the origin, its derivative in x has no limit there
    n = sp.symbols("n", integer=True, positive=True)
    d = 2 * x * sp.sin(1 / x) - sp.cos(1 / x)
    one, two = (sp.limit(sp.simplify(d.subs(x, 1 / (sp.pi * k))), n, sp.oo) for k in (2 * n, 2 * n + 1))
    check("theorem", f"x²·sin(1/x): derivative {one} and {two} along two sequences to 0, and E ≤ x² ≤ ρ²", same(sp.diff(x**2 * sp.sin(1 / x), x), d) and (one, two) == (-1, 1))
    check("theorem", "the second function violates the condition: 1/2 on y = x, 0 at the origin", at(fx, h, h) != 0)
    # the closing question
    way = at(q, h, h**2)
    share = sp.limit(way / dist(h, h**2), h, 0)
    check("closing", f"there is a way with the share {share} (never shown or said)", same(way, h / 2) and share == half)
    plain = re.sub(r"[\s·*`]", "", PLAN.read_text(encoding="utf-8"))
    voice = NARRATION.read_text(encoding="utf-8")
    check("closing", "its answer stands neither in PLAN.md nor in the narration",
          not any(c in plain for c in ("y=x²", "(h;h²)", "parabola", "պարաբոլ")) and "պարաբոլ" not in voice and "կորով" not in voice)


# the picture -------------------------------------------------------------------------------------------------------------

U, X0, Y0 = 1.65, -4.1, -0.35                                     # screen units for one step, the place of P0
LENS = (-6.6, -1.6, -3.1, 3.1)
M, S = (56, -68), (84, -68)


def inside_the_lens():
    """The three surfaces and their planes over the disc of radius one step, projected as View does it (persp left out)."""
    def box(points, cam):
        ph, th = (math.radians(c) for c in cam)
        shown = [(X0 - a * math.sin(th) + b * math.cos(th), Y0 + c * math.sin(ph) - (a * math.cos(th) + b * math.sin(th)) * math.cos(ph)) for a, b, c in points]
        xs, ys = zip(*shown)
        return min(xs), max(xs), min(ys), max(ys)

    disc = [(d * math.cos(math.radians(k)), d * math.sin(math.radians(k))) for k in range(0, 360, 5) for d in (0.25, 0.5, 0.75, 1)]
    bowl = lambda s: lambda u, v: 0.5 * (2 * u + 2 * v + s * (u * u + v * v))
    second = lambda u, v: u * u * v / (u * u + v * v)
    third = lambda s: lambda u, v: s * u * u * v * v / (u * u + v * v)
    for name, fn, cam in (("the bowl, zoom 1", bowl(1), M), ("the bowl, zoom 100, and its plane", bowl(0), M), ("the second surface", second, M),
                          ("the second surface in S", second, S), ("the third surface, zoom 1", third(1), M)):
        x0, x1, y0, y1 = box([(U * u, U * v, U * fn(u, v)) for u, v in disc], cam)
        check("picture", f"{name}: x {x0:.2f} to {x1:.2f}, y {y0:.2f} to {y1:.2f}", x0 > LENS[0] + 0.2 and x1 < LENS[1] - 0.2 and y0 > LENS[2] + 0.2 and y1 < LENS[3] - 0.2)
    pixels = lambda gap, cam=M: gap * U * math.sin(math.radians(cam[0])) * 135
    seen = [pixels(0.5 / z) for z in (1, 10, 100)]
    check("picture", f"gap between bowl and plane at the edge: {seen[0]:.0f}, {seen[1]:.1f} and {seen[2]:.2f} pixels at zoom 1, 10 and 100", seen[0] > 60 and 4 < seen[1] < 15 and seen[2] < 1)
    check("picture", f"the error of the estimate: 0,2 step at zoom 4, {pixels(0.1):.0f} pixels; the point is inside the window", error_g(*D1) * 4 == Q(2, 10) and dist(*D1) * 4 < 1 and pixels(0.1) > 12)
    out = 2 / (3 * math.sqrt(3))
    check("picture", f"the second surface stands out of its plane by {pixels(out):.0f} pixels in M and {pixels(out, S):.0f} in S, at every zoom", pixels(out) > 50)


# the plan and the narration ----------------------------------------------------------------------------------------------

def beats_of_plan():
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]) and cells[1].strip("`") not in [c[0] for c in out]:
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


# what would give a stop away: words of the voice, entries of the last column. Looked for in every beat up to and with the stop
SPOILERS = {
    "estimate_ask": (("վեց տասնորդական", "հինգ հարյուրերորդական։", "քառակուսիների գումար"), ("0,4 = 2,6", "0,05", "Δx = 0,1", "ρ²")),
    "predict_ask": (("թեկնածու", "մյուս ուղղություն", "դիֆերենցելի", "բավական"), ("x²y", "Z = 0", "0,354")),
    "diagonal_ask": (("հաշի կես", "երեսունհինգ", "կրճատ", "չի ձգտում"), ("h/2", "0,354", "1/(2√2)", "t·f(x; y)")),
    "condition_ask": (("թեորեմ", "մեկ երկրորդ", "բավարար է", "ուղիղ գիծ է"), ("2xy³", "= 1/2", "f(v₁; v₂)", "2h⁴")),
    "task_ask": (("հարթվում", "այո՝", "մեծ չէ"), ("p(x; 0)", "t²·p", "y² ≤ ρ²")),
}


def plan_and_narration(beats, voice):
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order", [c[0] for c in beats] == list(voice))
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
            a, b = en_text.find(en, i + 1), voice[beat].find(hy, j + 1)
            if a < 0 or b < 0:
                check(beat, f'anchor "{en}" [{hy}] missing or out of order in {"English" if a < 0 else "Armenian"}', False)
            i, j = max(i, a), max(j, b)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)
    order = list(voice)
    for stop, (words, shown) in SPOILERS.items():
        upto = order[:order.index(stop) + 1]
        said = [c for c in words for b in upto if c.lower() in voice[b].lower()]
        there = [c for c in shown for b in beats if b[0] in upto and any(c in e for e in re.findall(r"`([^`]+)`", b[3]))]
        check(stop, f"not answered before it ({len(words)} wordings, {len(shown)} entries looked for){': ' + str(said + there) if said + there else ''}", not said and not there)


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
            check(key, f"stop at {clock(now)}, {clock(now - since)} after the one before, pause {PAUSES[key]} s", now - since <= LONGEST_GAP and 5 <= PAUSES[key] <= 8)
            now += PAUSES[key]
            since = now
            asked = next(c[2] for c in beats if c[0] == key)
            check(key, "the sign comes with its words, the ring after the last word",
                  '"Pause the video" [Դադար տվեք] the pause sign' in asked and f"after the last word the ring, **{PAUSES[key]} s**" in asked)
            check(key, "no hold besides the pause", holds[key] == 0)
        now += holds[key] + AFTER
    check("stops", f"{len(rows)} stops, at least four", len(rows) >= 4)
    check("stops", "no pause prompt outside the stops", not [key for key, text in voice.items() if "Դադար տվեք" in text and key not in PAUSES])
    table = [[c.strip() for c in line.split("|")] for line in PLAN.read_text(encoding="utf-8").splitlines()]
    table = [(c[2].strip("`"), c[4], c[5], int(c[6].split()[0])) for c in table if len(c) == 9 and c[1].isdigit()]
    check("stops", "the table of the stops in PLAN.md has these times", table == rows)
    if table != rows:
        log.error(f"      computed: {rows}")
    size, silent, between = sum(map(len, voice.values())), sum(holds.values()), AFTER * len(voice)
    check("length", f"{clock(now)} in all, between 7 and 9 minutes", SHORTEST <= now <= LONGEST)
    quiet = sum(PAUSES.values()) + silent + between
    slowest = math.ceil(size / (LONGEST - quiet) * 60)
    comma = lambda v: f"{v:g}".replace(".", ",")
    named = (f"{len(voice)} beats, {size} Armenian characters. At {RATE} characters a minute {clock(size / RATE * 60)} of voice, "
             f"{sum(PAUSES.values())} s of pauses, {comma(silent)} s of holds, {comma(round(between, 2))} s between beats: **{clock(now)}.** "
             f"Nine minutes are reached below {slowest} characters a minute.")
    check("length", f"PLAN.md says: {named}", named in re.sub(r"\s+", " ", PLAN.read_text(encoding="utf-8")))


# (beat, the move starts at these words, it has to be finished at the start of these, or at the end of the beat, seconds needed)
MOVES = [
    ("hook", "մանրադիտակի տակ", "Իսկ ի՞նչ", 3.0),                                   # the curve gets straight
    ("hook", "ի՞նչ կլինի մակերևույթի", "Խոշորացնենք", 1.5),                         # the bowl comes in
    ("hook", "Խոշորացնենք", "Հարյուր անգամ", 4.5),                                  # zoom 1 to 100
    ("candidate", "այստեղ երկուսն էլ", "միայն մեկ հարթություն", 3.0),               # two pieces with stairs
    ("candidate", "միայն մեկ հարթություն", "Դրա բարձրությունը", 2.0),               # the sheet opens
    ("estimate_ask", "մոտակա մի կետ", "Ճշգրիտ բարձրությունն", 2.0),                 # zoom 1 to 4
    ("estimate_answer", "աճերի քառակուսիների", None, 4.0),                           # the difference, the flat map
    ("ratio", "Մանրադիտակն ամեն ինչ", "միաձուլվում է հարթությանը", 4.5),          # zoom 4 to 40
    ("ratio", "միաձուլվում է հարթությանը", "ձգտում է զրոյի", 4.0),                  # zoom on to 400
    ("predict_ask", "երկու առանցքների վրա", "երկու մասնակի", 2.0),                 # two lines
    ("predict_answer", "գոնե մեկ առանցքի", "միակ թեկնածուն", 3.0),                  # the tilted sheet
    ("diagonal_answer", "որքան էլ փոքր", "նույն արագությամբ", 5.0),                # h from 1 to 0,01
    ("microscope", "Բացենք", "Տասն անգամ", 3.5),                                     # cover off, net grows
    ("microscope", "Տասն անգամ", "երբ հեռավորությունը", 6.0),                      # zoom 1 to 10 000
    ("microscope", "Ավելի ուժեղ մանրադիտակը", "խոսում էին միայն երկու", 5.0),     # camera M to S, 2,3 s, then rest
    ("definition", "ինչպես էլ մոտենանք", None, 1.8),                                 # the disc shrinks
    ("condition_answer", "Սկզբնակետով անցնող ամեն", "ուրեմն թեքությունն", 4.5),    # half a turn of the line
    ("task_answer", "Մանրադիտակի տակ", None, 3.5),                                   # zoom 1 to 100, the hold comes on top
]


def moves(voice):
    for beat, first, end, need in MOVES:
        text = voice[beat]
        i = text.find(first)
        j = len(text) if end is None else text.find(end, i + 1)
        have = (j - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s of voice for a move that needs {need} s", have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    log.setLevel(logging.INFO)
    out = logging.StreamHandler(sys.stdout)
    out.setFormatter(logging.Formatter("%(message)s"))
    log.addHandler(out)
    voice = {c["key"]: c["text"] for c in json.loads(NARRATION.read_text(encoding="utf-8"))}
    claims()
    inside_the_lens()
    beats = beats_of_plan()
    plan_and_narration(beats, voice)
    stops_and_length(beats, voice)
    moves(voice)
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
