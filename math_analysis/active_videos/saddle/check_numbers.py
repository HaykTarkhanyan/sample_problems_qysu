"""The numbers of the video "up on all four sides: is it a minimum?" (ma_saddle), checked exactly, beat by beat.

Run from anywhere (about 5 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/saddle/check_numbers.py
Prints one line per check and a summary, writes no file, exits 1 if any check fails.

What is checked:
- every entry in the last column of the beats table in PLAN.md is recomputed here (numbers), and nothing computed here for a
  beat is missing there;
- the numbers and claims of the voice (spoken), tied to the words in both languages;
- the claims behind them: the sections and their coefficient, the points a student may choose at stops 2 and 4, the rule and its
  proof, the wrong answers named in the plan, the closing question (its answer must not stand in the narration or in the plan);
- no stop is answered before it, neither by the voice nor by the last column of an earlier beat;
- PLAN.md and the narration: the same beats, every anchor "English" [Armenian] in both texts in the order of the plan;
- the stops: at least four, none more than 2:30 after the one before, the times in the plan's table; the length with every
  pause, every **hold n s** of the plan and 0,35 s after each beat;
- enough words over the big moves; the speed of the turning section; every surface stays inside the left part of the screen.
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
NARRATION = ROOT / "animations" / "narration" / "ma_saddle.hy.json"
RATE = 710                                                       # Armenian characters a minute
AFTER = 0.35                                                     # seconds after each beat
PAUSES = {"predict_ask": 6, "find_ask": 8, "family_ask": 7, "square_ask": 8, "slip_ask": 7, "task_ask": 8}
LONGEST_GAP, SHORTEST, LONGEST = 150, 7 * 60, 9 * 60             # seconds

log = logging.getLogger("check_numbers")
fails, done = [], [0]
Q, half = sp.Rational, sp.Rational(1, 2)
x, y, b, t, p, k = sp.symbols("x y b t p k", real=True)          # p is the angle φ
a11, a12, a22 = sp.symbols("a11 a12 a22", real=True)
r = sp.symbols("r", positive=True)

fam = x**2 + b * x * y + y**2
f = fam.subs(b, 3)
g, h = (x + y)**2 + x**4, (x + y)**2 - x**4
u = x**3 - 3 * x + y**2
w = (y - x**2) * (y - 2 * x**2)
form = (a11 * sp.cos(p)**2 + 2 * a12 * sp.cos(p) * sp.sin(p) + a22 * sp.sin(p)**2) / 2      # k(φ) of the general function


def check(beat, what, ok):
    ok = bool(ok)
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def same(a, c):
    return sp.simplify(sp.expand_trig(sp.expand(a - c))) == 0


def at(fn, a, c):
    return fn.subs({x: Q(a), y: Q(c)})


def coef(fn, deg=None):
    """k(φ): the value over the distance squared, as a formula or at an angle in degrees."""
    q = sp.simplify(fn.subs({x: r * sp.cos(p), y: r * sp.sin(p)}) / r**2)
    return q if deg is None else sp.simplify(q.subs(p, sp.pi * Q(deg) / 180))


def second(fn, a=0, c=0):
    """(a11, a12, a22) at a point."""
    return tuple(at(sp.diff(fn, *v), a, c) for v in ((x, x), (x, y), (y, y)))


def det(q):
    return q[0] * q[2] - q[1]**2


def slope0(fn, a, c):
    return at(sp.diff(fn, x), a, c) == 0 and at(sp.diff(fn, y), a, c) == 0


FLAT = [math.degrees(math.pi + math.asin(Q(2, 3))) / 2, math.degrees(2 * math.pi - math.asin(Q(2, 3))) / 2]     # k = 0 for b = 3


# every entry of the last column of the table, with its computation ------------------------------------------------------

def numbers():
    k3 = 1 + Q(3, 2) * sp.sin(2 * p)
    square = (x + Q(3, 2) * y)**2 - Q(5, 4) * y**2
    D = a11 * a22 - a12**2
    general = {"D = a₁₁a₂₂ - a₁₂²": same(D, sp.Matrix([[a11, a12], [a12, a22]]).det())}
    flat = lambda d: abs(1 + 1.5 * math.sin(math.radians(2 * d)))
    points = {"(1, 0)": slope0(u, 1, 0), "(-1, 0)": slope0(u, -1, 0)
              and sorted(s[x] for s in sp.solve([sp.diff(u, x), sp.diff(u, y)], [x, y], dict=True)) == [-1, 1]}
    alone = form.subs(a12, -a11 * sp.cos(p) / sp.sin(p))         # k(φ) in the direction where the first square is 0
    return {
        "cross": {"f(x, y) = x² + 3xy + y²": True, "f(0, 0) = 0": at(f, 0, 0) == 0, "y = 0: f = x²": f.subs(y, 0) == x**2,
                  "x = 0: f = y²": f.subs(x, 0) == y**2},
        "find_ask": {"f(x, y) < 0 ?": True, "x² ≥ 0": True, "y² ≥ 0": True, "f(1, y) = 1 + 3y + y²": same(f.subs(x, 1), 1 + 3 * y + y**2)},
        "find_answer": {
            "f(1, -1) = 1 - 3 + 1 = -1": at(f, 1, -1) == 1 - 3 + 1 == -1, "0 < t < 1": True,
            "f(tx, ty) = t²·f(x, y)": same(f.subs({x: t * x, y: t * y}, simultaneous=True), t**2 * f),
            "∃δ > 0: f(P) ≥ f(P₀)": True, "P ∈ B(P₀, δ)": True,
        },
        "turn": {**{f"φ = {d}°": coef(f, d) == v for d, v in ((0, 1), (45, Q(5, 2)), (90, 1), (135, -half), (180, 1))},
                 "φ ≈ 110,9°": round(FLAT[0], 1) == 110.9 and flat(FLAT[0]) < 1e-12,
                 "φ ≈ 159,1°": round(FLAT[1], 1) == 159.1 and flat(FLAT[1]) < 1e-12},
        "coefficient": {
            "f = r²·k(φ)": same(coef(f), k3),
            "k(φ) = cos²φ + 3 cos φ sin φ + sin²φ = 1 + (3/2)·sin 2φ": same(sp.cos(p)**2 + 3 * sp.cos(p) * sp.sin(p) + sp.sin(p)**2, k3),
            "k(0°) = 1": coef(f, 0) == 1, "k(45°) = 5/2": coef(f, 45) == Q(5, 2), "k(90°) = 1": coef(f, 90) == 1,
            "k(135°) = -1/2": coef(f, 135) == -half,
        },
        "family_ask": {"f(x, y) = x² + bxy + y²": True, "b ≥ 0": True, "b = 0: f = x² + y²": fam.subs(b, 0) == x**2 + y**2, "y = -x": True,
                       "k(φ) = 1 + (b/2)·sin 2φ": same(coef(fam), 1 + b / 2 * sp.sin(2 * p)),
                       "sin(2·135°) = -1": sp.sin(2 * sp.pi * Q(135, 180)) == -1},
        "bend": {
            "f(x, -x) = x² - bx² + x² = (2 - b)x²": same(fam.subs(y, -x), (2 - b) * x**2) and same(x**2 - b * x**2 + x**2, (2 - b) * x**2),
            "k(135°) = 1 - b/2": same(coef(fam, 135), 1 - b / 2),
            "b = 1: k(135°) = 1/2": coef(fam.subs(b, 1), 135) == half,
            "b = 2: f = (x + y)² ≥ 0": same(fam.subs(b, 2), (x + y)**2) and fam.subs({b: 2, y: -x}) == 0,
            "b = 3: k(135°) = -1/2": coef(fam.subs(b, 3), 135) == -half,
        },
        "general": {
            "f'_x(P₀) = f'_y(P₀) = 0": slope0(f, 0, 0), "f'_x = 2x + 3y": same(sp.diff(f, x), 2 * x + 3 * y),
            "f'_y = 3x + 2y": same(sp.diff(f, y), 3 * x + 2 * y), "r = √(Δx² + Δy²)": True,
            "Δf = f(P) - f(P₀) = r²·(k(φ) + ε)": rest_is_small(), "r → 0: ε → 0": rest_is_small(),
            "a₁₁ = f''_xx(P₀)": True, "a₁₂ = f''_xy(P₀)": sp.diff(fam, x, y) == sp.diff(fam, y, x), "a₂₂ = f''_yy(P₀)": True,
        },
        "square_ask": {"f = (x + (3/2)y)² - (5/4)y²": same(f, square)},
        "square_answer": {
            "(3/2) + (3/2)·(-1) = 0": Q(3, 2) + Q(3, 2) * -1 == 0, "f(3/2, -1) = -5/4": at(f, Q(3, 2), -1) == -Q(5, 4),
            "x = -(3/2)y, y ≠ 0: f = -(5/4)y² < 0": same(f.subs(x, -Q(3, 2) * y), -Q(5, 4) * y**2),
            "k(φ) = (a₁₁cos²φ + 2a₁₂cos φ sin φ + a₂₂sin²φ)/2": same(coef((a11 * x**2 + 2 * a12 * x * y + a22 * y**2) / 2), form)
            and same(coef(fam), form.subs(dict(zip((a11, a12, a22), second(fam))))),
            "2a₁₁·k(φ) = (a₁₁cos φ + a₁₂sin φ)² + D·sin²φ":
                same(2 * a11 * form, (a11 * sp.cos(p) + a12 * sp.sin(p))**2 + D * sp.sin(p)**2),
            "a₁₁cos φ + a₁₂sin φ = 0: k(φ) = D·sin²φ/(2a₁₁)":
                sp.simplify(alone - (D * sp.sin(p)**2 / (2 * a11)).subs(a12, -a11 * sp.cos(p) / sp.sin(p))) == 0, **general,
        },
        "rule": {
            "m = min abs(k(φ)) > 0": rule_holds(), "0 < r < δ: abs(ε) < m": rest_is_small(),
            "D < 0: k(0) = a₁₁/2": same(form.subs(p, 0), a11 / 2), "k = D·sin²φ/(2a₁₁)": rule_holds(),
            "a₁₁ = 0: a₁₂ ≠ 0, directions (1, t) and (1, -t)": all(
                (2 * B * s + C * s * s) * (-2 * B * s + C * s * s) < 0 for B in (Q(-3), half, Q(2)) for C in (Q(-5), Q(0), Q(4)) for s in (Q(1, 100),)),
            "a₁₁ = 2, a₁₂ = b, a₂₂ = 2: D = 4 - b²": second(fam) == (2, b, 2) and same(det(second(fam)), 4 - b**2),
            "b = 2: D = 0": det(second(fam.subs(b, 2))) == 0},
        "slip_ask": {"b = 2: f = (x + y)² ≥ 0": same(fam.subs(b, 2), (x + y)**2), "g = (x + y)² + x⁴": True, "h = (x + y)² - x⁴": True,
                     "(0, 0): a₁₁ = a₁₂ = a₂₂ = 2, D = 0": second(g) == second(h) == (2, 2, 2) and det(second(g)) == 0
                     and slope0(g, 0, 0) and slope0(h, 0, 0)},
        "slip_answer": {
            "g(x, -x) = x⁴": same(g.subs(y, -x), x**4), "h(x, -x) = -x⁴ < 0": same(h.subs(y, -x), -x**4), "x ≠ 0": True,
            "g ≥ 0 = g(0, 0)": at(g, 0, 0) == 0 and same(g, (x + y)**2 + (x**2)**2),                      # a sum of two squares
            "b = 2: k(135°) = 0": coef(fam.subs(b, 2), 135) == 0,
            "Δf = r²·(0 + ε)": all(sp.limit(fn.subs({x: r / sp.sqrt(2), y: -r / sp.sqrt(2)}) / r**2, r, 0) == 0 for fn in (g, h)),
        },
        "task_example": {
            "u(x, y) = x³ - 3x + y²": True, "u'_x = 3x² - 3": same(sp.diff(u, x), 3 * x**2 - 3), "u'_y = 2y": same(sp.diff(u, y), 2 * y), **points,
            "a₁₁ = 6x, a₁₂ = 0, a₂₂ = 2": (sp.diff(u, x, x), sp.diff(u, x, y), sp.diff(u, y, y)) == (6 * x, 0, 2),
            "D = 6·2 - 0² = 12": det(second(u, 1, 0)) == 6 * 2 - 0 == 12, "a₁₁ = 6": second(u, 1, 0)[0] == 6, "u(1, 0) = -2": at(u, 1, 0) == -2,
            "u(-3, 0) = -18 < -2": at(u, -3, 0) == -27 + 9 == -18,
        },
        "task_ask": {"u(-1 + s, 0) - u(-1, 0) = s²(s - 3)": same(u.subs({x: -1 + t, y: 0}) - at(u, -1, 0), t**2 * (t - 3)),
                     "u(-1, y) - u(-1, 0) = y²": same(u.subs(x, -1) - at(u, -1, 0), y**2)},
        "task_answer": {
            "0 < abs(s) < 3: s²(s - 3) < 0": all(s * s * (s - 3) < 0 for s in (Q(n, 100) for n in range(-299, 300)) if s != 0), "y ≠ 0: y² > 0": True,
            "D = -6·2 - 0² = -12": det(second(u, -1, 0)) == -6 * 2 - 0 == -12,
        },
        "takeaway": {"f'_x(P₀) = f'_y(P₀) = 0": True, **general, **{c: True for c in ("D > 0", "a₁₁ > 0", "a₁₁ < 0", "D < 0", "D = 0")}},
        "closing": {"w(x, y) = (y - x²)(y - 2x²)": True},
    }


def rule_holds():
    """The rule for many triples (a11, a12, a22) and many directions, exactly: D > 0 gives k(φ) one sign, that of a11 (so by continuity
    the smallest |k| is positive); D < 0 gives both signs, for a11 != 0 along x and where the first square is 0; D = 0 a direction with k = 0."""
    grid = [Q(n, 2) for n in range(-4, 5)]
    turn = [(Q(1 - s * s, 1 + s * s), Q(2 * s, 1 + s * s)) for s in (Q(n, 6) for n in range(-18, 19))] + [(-1, 0)]      # rational directions
    twice = lambda A, B, C, c, s: A * c * c + 2 * B * c * s + C * s * s
    bad = 0
    for A in grid:
        for B in grid:
            for C in grid:
                D = A * C - B * B
                if D > 0:
                    bad += not all(twice(A, B, C, *q) * A > 0 for q in turn)
                elif D < 0:
                    tiny = Q(1, 100)
                    pair = ((1, 0), (-B, A)) if A != 0 else ((1, tiny), (1, -tiny))
                    v = [twice(A, B, C, *q) for q in pair]
                    bad += not v[0] * v[1] < 0
                    bad += A != 0 and v[1] != D * A * A / A                  # 2k·(length²) = D sin²φ / a11 for the direction (-a12, a11)
                else:
                    bad += twice(A, B, C, *((-B, A) if A != 0 else (1, 0))) != 0
    return bad == 0


def rest_is_small():
    """Δf/r² - k(φ) goes to 0 with r, for every function of the video at the points where it is used."""
    out = True
    for fn, a, c in ((fam, 0, 0), (g, 0, 0), (h, 0, 0), (u, 1, 0), (u, -1, 0)):
        move = {x: a + r * sp.cos(p), y: c + r * sp.sin(p)}
        eps = sp.expand((fn.subs(move, simultaneous=True) - at(fn, a, c)) / r**2 - form.subs(dict(zip((a11, a12, a22), second(fn, a, c)))))
        eps = sp.expand(sp.simplify(eps))
        out = out and (eps == 0 or all(sp.degree(m, r) >= 1 for m in sp.Add.make_args(eps)))
    return out


# the voice: (beat, Armenian words, English words, is it true?) -----------------------------------------------------------

def spoken():
    return [
        ("cross", "մնում է իքս քառակուսին, իգրեկների առանցքի վրա՝ իգրեկ քառակուսին", "x squared is left, on the y axis y squared",
         f.subs(y, 0) == x**2 and f.subs(x, 0) == y**2),
        ("find_answer", "երբ իգրեկը մինուս մեկ է. մեկ հանած երեք գումարած մեկ՝ մինուս մեկ",
         "when y is minus one: one minus three plus one is minus one", at(f, 1, -1) == -1),
        ("find_answer", "դրական տե թվով, արժեքը կբազմապատկվի տե քառակուսով", "by a positive number t, the value is multiplied by t squared",
         same(f.subs({x: t * x, y: t * y}, simultaneous=True), t**2 * f)),
        ("turn", "Կտրուկ է դառնում, նորից մեղմանում", "It becomes steep, then gentle again", coef(f, 45) > coef(f, 0) == coef(f, 90)),
        ("turn", "բացվում է, պառկում և շրջվում վար", "it opens, lies down and turns over", 90 < FLAT[0] < 135 and coef(f, 135) < 0),
        ("turn", "նորից պառկում է և բարձրանում", "it lies down again and rises", 135 < FLAT[1] < 180 and coef(f, 180) > 0),
        ("coefficient", "մեկ գումարած մեկուկես անգամ կրկնակի անկյան սինուսն է", "one plus one and a half times the sine of the double angle",
         same(coef(f), 1 + Q(3, 2) * sp.sin(2 * p))),
        ("coefficient", "Երկու առանցքի վրա էլ այն մեկ է", "On both axes it is one", coef(fam, 0) == coef(fam, 90) == 1),
        ("family_ask", "նույն հեռավորության վրա ամենացածր կետերը միշտ այս ուղղի վրա են՝ իգրեկը հավասար է մինուս իքսի",
         "at the same distance, the lowest points are always on this line: y equals minus x",
         same(coef(fam), 1 + b / 2 * sp.sin(2 * p)) and sp.sin(3 * sp.pi / 2) == -1),
        ("bend", "Երկուսից հետո", "After two", all((fam.subs({b: n, x: 1, y: -1}) < 0) == (n > 2) for n in (0, 1, 2, Q(201, 100), 3))
         and same(fam, (x + b * y / 2)**2 + (1 - b**2 / 4) * y**2)),                       # so for 0 <= b <= 2 it is never negative
        ("bend", "երկու հանած բե-ն է՝ բազմապատկած իքս քառակուսով", "two minus b, multiplied by x squared", same(fam.subs(y, -x), (2 - b) * x**2)),
        ("bend", "Մեկի դեպքում այն դեռ գնում է վեր", "At one it still goes up", coef(fam.subs(b, 1), 135) == half),
        ("bend", "ամբողջ ուղիղը զրո բարձրության վրա է", "the whole line is at height zero", fam.subs({b: 2, y: -x}) == 0),
        ("general", "Բայց մեր թամբի կետում էլ են զրո", "at our saddle point they are zero too", slope0(f, 0, 0)),
        ("square_ask", "մեկուկես իգրեկի գումարի քառակուսին է՝ հանած հինգ քառորդ իգրեկ քառակուսի",
         "one and a half y, minus five quarters of y squared", same(f, (x + Q(3, 2) * y)**2 - Q(5, 4) * y**2)),
        ("square_answer", "Բացասական։ Օրինակ՝ մեկուկես և մինուս մեկ", "Negative. For example one and a half and minus one", Q(3, 2) + Q(3, 2) * -1 == 0),
        ("square_answer", "մնում է մինուս հինգ քառորդ", "minus five quarters is left", at(f, Q(3, 2), -1) == -Q(5, 4)),
        ("square_answer", "Ձեր կետում էլ նշանը նույնն է", "At your point, too, the sign is the same", same(f.subs(x, -Q(3, 2) * y), -Q(5, 4) * y**2)),
        ("rule", "գործակիցը ոչ մի ուղղությամբ զրո չի դառնում", "the coefficient does not become zero in any direction", rule_holds()),
        ("rule", "փոքր մնացորդը նրա նշանը չի փոխում", "the small rest does not change its sign", rest_is_small()),
        ("rule", "չորս հանած բե քառակուսի", "four minus b squared", same(det(second(fam)), 4 - b**2)),
        ("slip_ask", "եթե բե-ն երկու է, ֆունկցիան իքսի և իգրեկի գումարի քառակուսին է", "if b is two, the function is the square of the sum of x and y",
         same(fam.subs(b, 2), (x + y)**2) and det(second(fam.subs(b, 2))) == 0),
        ("slip_ask", "որոշիչը դարձյալ զրո է", "the determinant is zero again", det(second(g)) == det(second(h)) == 0),
        ("slip_answer", "Առաջին դեպքում մնում է իքսի չորրորդ աստիճանը. ֆունկցիան ոչ մի տեղ բացասական չէ",
         "In the first case x to the fourth is left: the function is not negative anywhere", same(g.subs(y, -x), x**4) and same(g, (x + y)**2 + (x**2)**2)),
        ("slip_answer", "մինուս իքսի չորրորդ աստիճանը, և մինիմում չկա", "minus x to the fourth, and there is no minimum",
         same(h.subs(y, -x), -x**4) and at(h, 0, 0) == 0),
        ("task_example", "իգրեկը զրո է, իսկ իքսը՝ մեկ կամ մինուս մեկ", "y is zero, and x is one or minus one", slope0(u, 1, 0) and slope0(u, -1, 0)),
        ("task_example", "որոշիչը տասներկու է, իսկ ա մեկ մեկը՝ վեց", "the determinant is twelve, and a one one is six",
         det(second(u, 1, 0)) == 12 and second(u, 1, 0)[0] == 6),
        ("task_example", "լոկալ մինիմում է՝ միայն մոտ կետերի մեջ", "a local minimum: only among the near points", at(u, -3, 0) < at(u, 1, 0)),
        ("task_answer", "Իքսերի ուղղությամբ աճը բացասական է, իգրեկների ուղղությամբ՝ դրական",
         "In the direction of x the increment is negative, in the direction of y positive",
         same(u.subs(x, -1 + t).subs(y, 0) - 2, t**2 * (t - 3)) and same(u.subs(x, -1) - 2, y**2)),
        ("task_answer", "մինուս տասներկու", "minus twelve", det(second(u, -1, 0)) == -12),
        ("closing", "ցանկացած ուղղի վրա սկզբնակետը լոկալ մինիմումի կետ է", "On every line through the origin the origin is a local minimum point",
         lines_go_up()),
    ]


def lines_go_up():
    """On every line through the origin the closing function is positive near it: x²(k - x)(k - 2x), 2x⁴, y²."""
    return (same(w.subs(y, k * x), x**2 * (k - x) * (k - 2 * x)) and sp.limit((k - x) * (k - 2 * x), x, 0) == k**2
            and same(w.subs(y, 0), 2 * x**4) and same(w.subs(x, 0), y**2))


def claims():
    """What stands behind the pictures and in the text around the table."""
    lo, hi = (-3 - sp.sqrt(5)) / 2, (-3 + sp.sqrt(5)) / 2
    check("find_ask", "negative points: y/x between -(3+√5)/2 ≈ -2,62 and -(3-√5)/2 ≈ -0,38",
          set(sp.solve(1 + 3 * k + k**2, k)) == {lo, hi} and round(float(lo), 2) == -2.62 and round(float(hi), 2) == -0.38)
    check("find_ask", "(1, -2) and (1, -1/2) are negative, (1, -3) gives 1, (1, 1) gives 5",
          all(at(f, *q) < 0 for q in ((1, -2), (1, -half))) and at(f, 1, -3) == 1 and at(f, 1, 1) == 5)
    check("find_ask", "wrong answer -3: the square of -1 taken as -1", 1 - 3 - 1 == -3)
    deg = lambda q: math.degrees(math.atan2(q[1], q[0])) % 180
    check("turn", "every point a student may have found lies between the two flat directions",
          all((at(f, *q) < 0) == (FLAT[0] < deg(q) < FLAT[1]) for q in ((i, -j) for i in range(1, 9) for j in range(1, 9))))
    check("turn", "half a turn draws the whole surface: f(-P) = f(P)", same(f.subs({x: -x, y: -y}, simultaneous=True), f))
    check("predict_ask", "all three terms have degree 2, so near the origin nothing changes: halving divides each by 4",
          all(same(m.subs({x: x / 2, y: y / 2}, simultaneous=True), m / 4) for m in (x**2, 3 * x * y, y**2)))
    check("square_answer", "the direction of (3/2, -1) is one that goes down", FLAT[0] < deg((3, -2)) < FLAT[1])
    check("square_ask", "wrong answer: at (3/2, 1) the first square is 9, the value positive", at(f, Q(3, 2), 1) > 0 and (Q(3, 2) + Q(3, 2))**2 == 9)
    check("rule", "the rule for 729 triples (a₁₁, a₁₂, a₂₂) and 38 directions", rule_holds())
    check("slip_ask", "wrong answer 'the square is larger near the origin': true off the line, e.g. at (x, 0) for |x| < 1", all(at(h, Q(n, 10), 0) > 0 for n in range(1, 10)))
    check("task_ask", "at (-1, 0) the two axes disagree: a₁₁ < 0 < a₂₂", second(u, -1, 0)[0] < 0 < second(u, -1, 0)[2])
    check("task_example", "local form: u(1 + s, y) + 2 = 3s² + s³ + y², positive for 0 < |s| < 3 and for s = 0, y ≠ 0",
          same(u.subs(x, 1 + t) + 2, 3 * t**2 + t**3 + y**2) and same(3 * t**2 + t**3, t**2 * (3 + t)))
    check("closing", "'local' is needed: on y = x the function is negative at x = 3/4", at(w, Q(3, 4), Q(3, 4)) == -Q(9, 128))
    check("closing", "at the origin D = 0, the rule is silent", slope0(w, 0, 0) and det(second(w)) == 0)
    check("closing", "the closing question has the answer of the brief (never shown or said)", same(w.subs(y, Q(3, 2) * x**2), -x**4 / 4))
    plain = re.sub(r"[\s·*]", "", PLAN.read_text(encoding="utf-8"))
    voice = NARRATION.read_text(encoding="utf-8")
    check("closing", "its answer stands neither in PLAN.md nor in the narration",
          not any(s in plain for s in ("1,5x²", "(3/2)x²", "3/2x²", "1.5x²")) and "մեկուկես իքս" not in voice and "պարաբոլ" not in voice[voice.find('"closing"'):])


# the picture -------------------------------------------------------------------------------------------------------------

def inside_the_frame():
    """Every surface over the floor disc, projected as View does it (persp left out), stays in the left part of the screen. The disc is
    always 2,625 units wide on each side; heights: V units for 1."""
    X0, HALF = -2.9, 2.625
    cams = {"C": (62, -100), "M": (56, -68)}
    fs = [(f"b = {n}", lambda a, c, n=n: a * a + n * a * c + c * c, 1.5, 0.49) for n in (0, 1, 2, 3)]
    fs += [("b = 3, up to 2", lambda a, c: a * a + 3 * a * c + c * c, 2.0, 0.49 * 2.25 / 4)]
    fs += [(f"(x + y)² {s}", lambda a, c, e=e: (a + c)**2 + e * a**4, 1.4, 0.49 * 2.25 / 1.96) for s, e in (("+ x⁴", 1), ("- x⁴", -1))]
    fs += [(f"u around ({n}, 0)", lambda s, c, n=n: 3 * n * s * s + s**3 + c * c, 1.0, 0.6) for n in (1, -1)]
    for name, fn, R, V in fs:
        for cam, (phi, theta) in cams.items():
            if cam == "M" and name != "b = 3":
                continue
            ph, th, U, Y0 = math.radians(phi), math.radians(theta), HALF / R, 0.4 if name == "u around (-1, 0)" else -0.4
            pts = []
            for i in range(144):
                q = math.radians(2.5 * i)
                for d in (0.25 * R, 0.5 * R, 0.75 * R, R):
                    a, c = d * math.cos(q), d * math.sin(q)
                    for z in (V * fn(a, c), 0.0):
                        side = -a * math.sin(th) + c * math.cos(th)
                        up = z * math.sin(ph) - U * (a * math.cos(th) + c * math.sin(th)) * math.cos(ph)
                        pts.append((X0 + U * side, Y0 + up))
            xs, ys = zip(*pts)
            check("picture", f"{name} in {cam}: x {min(xs):.2f} to {max(xs):.2f}, y {min(ys):.2f} to {max(ys):.2f}",
                  min(xs) > -6.8 and max(xs) < 0.6 and min(ys) > -2.6 and max(ys) < 3.4)
    check("picture", "(1, -1) lies on the floor disc of radius 1,5, (3/2, -1) on the one of radius 2", 2 < 1.5**2 and Q(9, 4) + 1 < 4)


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
    "predict_ask": (("թամբ", "մինիմում", "մինուս"), ("-1", "< 0")),
    "find_ask": (("թամբ", "մինիմումի կետ չէ", "մինուս"), ("f(1, -1)", "-1/4")),
    "family_ask": (("երկու հանած", "երկուսից", "երկուսի դեպքում"), ("(2 - b)", "1 - b/2", "(x + y)²")),
    "square_ask": (("մինուս հինգ", "մեկուկես և մինուս", "որոշիչ"), ("f(3/2, -1)", "-(5/4)y² < 0", "D")),
    "slip_ask": (("մինուս իքսի չորրորդ", "անհետանում", "կանոնը ոչինչ"), ("x⁴)", "= x⁴", "= -x⁴")),
    "task_ask": (("մինուս տասներկու", "աճը բացասական"), ("D = -6", "= -12", "< 0: s", "s²(s - 3) < 0", "y² > 0")),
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
            a, c = en_text.find(en, i + 1), voice[beat].find(hy, j + 1)
            if a < 0 or c < 0:
                check(beat, f'anchor "{en}" [{hy}] missing or out of order in {"English" if a < 0 else "Armenian"}', False)
            i, j = max(i, a), max(j, c)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)
    order = list(voice)
    for stop, (words, shown) in SPOILERS.items():
        upto = order[:order.index(stop) + 1]
        said = [q for q in words for c in upto if q.lower() in voice[c].lower()]
        seen_ = [q for q in shown for c in beats if c[0] in upto and any(q in e for e in re.findall(r"`([^`]+)`", c[3]))]
        check(stop, f"not answered before it ({len(words)} wordings, {len(shown)} entries looked for){': ' + str(said + seen_) if said + seen_ else ''}",
              not said and not seen_)


def clock(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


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
    ("hook", "Դեպի արևելք", "Մնացածը", 6.0),                                        # four pieces of ground
    ("find_answer", "մոտեցնենք սկզբնակետին", "ճիշտ է երրորդը", 4.0),               # the RED dot goes along its way
    ("turn", "Ստացվեց թամբ", None, 2.5),                                             # camera C to M
    ("coefficient", "Որտեղ գործակիցը", "ահա թե ինչու", 7.0),                        # the same half turn, evenly, with the graph
    ("family_ask", "Ե՞րբ է կորչում", "Երեքի փոխարեն", 0.8),                         # the picture dissolves
    ("bend", "Նայեք՝ բե-ն աճում է", "Մեկի դեպքում", 3.5),                           # b from 0 to 1
    ("bend", "Մեկի դեպքում", "Երկուսի դեպքում", 2.8),                               # a short rest at 1, then on to 2
    ("bend", "Իսկ հետո", "դարձավ թամբ", 2.8),                                        # b from 2 to 3
    ("rule", "մինիմում է", "որոշիչը բացասական է", 2.0),                             # the bowl upside down and back
    ("slip_answer", "մնում է իքսի չորրորդ", "Երկրորդ դեպքում", 3.0),                # x⁴ comes in
    ("slip_answer", "Երկրորդ դեպքում", "մինուս իքսի չորրորդ", 0.6),                # cut to the other surface
    ("task_example", "Սա լոկալ մինիմում է", None, 2.0),
]
# the turning section: it is at this angle when the voice reaches these words
TURN = [(0, "Կտրուկ է դառնում"), (90, "Իսկ հիմա բացվում"), (FLAT[0], "պառկում և"), (135, "Ձեր գտած կետն"), (FLAT[1], "նորից պառկում է"),
        (180, "Ստացվեց թամբ")]


def moves(voice):
    for beat, first, end, need in MOVES:
        s = voice[beat]
        i, j = s.find(first), len(s) if end is None else s.find(end)
        have = (j - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s of voice for a move that needs {need} s", have >= need)
    s, i = voice["turn"], 0
    for (a, first), (c, end) in zip(TURN, TURN[1:]):
        i = s.find(first, i)
        j = s.find(end, i + 1)
        have = (j - i) / RATE * 60 if 0 <= i < j else 0.01
        check("turn", f"{a:.1f}° to {c:.1f}° in about {have:.1f} s, {(c - a) / have:.0f}° a second", 5 <= (c - a) / have <= 25)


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
