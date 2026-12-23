"""Exact check (sympy) of every number and formula of the skew lines video, beat by beat, and of the script itself.

Each check names its beat and the formulas it covers, written exactly as in PLAN.md. At the end the script compares: every
formula in a beat's row of PLAN.md must be covered by a check of that same beat, and every covered formula must be in that
row. Then the anchor phrases (all in their beat, in the order of the events), the voice and the length.

Run:  python -I linear_algebra/skew_lines/check_numbers.py        (about 5 s; exit code 1 if anything fails)
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
R, sqrt = sp.Rational, sp.sqrt
V = lambda *a: sp.Matrix(a)
t, r, z, f = sp.symbols("t r z varphi", real=True)
O3 = sp.zeros(3, 1)
RATE, RING, LIMIT = 700, 6, 600                       # characters a minute; seconds of a thinking ring; seconds in all
fails, covered = [], defaultdict(set)


def check(beat, what, ok, *formulas):
    ok = bool(ok)
    covered[beat].update(formulas)
    print(f"{'ok  ' if ok else 'FAIL'} {beat:<11} {what}")
    if not ok:
        fails.append((beat, what))


def same(a, b):
    return sp.simplify(a - b) == 0


def comma(x, digits=2):
    return f"{float(x):.{digits}f}".replace(".", ",")


def shadow(p, d):
    """Orthographic shadow of p when looking along d (the part of p perpendicular to d)."""
    return p - d * p.dot(d) / d.dot(d)


def gap_seen(p, u, q, v, d):
    """The gap between the shadows of the lines p + t u and q + r v along d; None if the shadows are not parallel."""
    a, b, w = shadow(u, d), shadow(v, d), shadow(q - p, d)
    if sp.simplify(a.cross(b)) != O3:
        return None
    return sp.simplify((w - a * w.dot(a) / a.dot(a)).norm())


def eye(phi, theta):
    """Direction to the camera, angles as in _la3d.View, as floats."""
    a, b = sp.rad(sp.Rational(str(phi))), sp.rad(sp.Rational(str(theta)))
    return V(sp.sin(a) * sp.cos(b), sp.sin(a) * sp.sin(b), sp.cos(a)).evalf()


def angle_seen(u, v, e):
    """The angle in degrees between the directions u and v on the screen (0 to 90)."""
    a, b = shadow(u, e), shadow(v, e)
    return float(sp.deg(sp.acos(min(1, abs(a.dot(b)) / (a.norm() * b.norm())))))


A, B, C, D = V(1, 3, 1), V(2, 4, 3), V(0, -1, -4), V(2, 1, 2)
d1, d2 = B - A, D - C
L1, L2 = A + t * d1, C + r * d2
P1, P2 = L1.subs(t, 2), L2.subs(r, R(3, 2))
K = L2.subs(r, sp.solve((L2 - A).dot(d2), r)[0])
M = L1.subs(t, R(-5, 2))
n = d1.cross(d2)
gap = 3 / sqrt(2)

check("hook", "the two points behind each other are 3 apart", (P1 - P2).norm() == 3, "3")
check("data", "d1 = AB and d2 = CD", d1 == V(1, 1, 2) and d2 == V(2, 2, 6),
      "A = (1, 3, 1)", "B = (2, 4, 3)", "C = (0, -1, -4)", "D = (2, 1, 2)", "d1 = (1, 1, 2)", "d2 = (2, 2, 6)")
check("data", "both parametrizations", L1 == V(1 + t, 3 + t, 1 + 2 * t) and L2 == V(2 * r, -1 + 2 * r, -4 + 6 * r),
      "A + t d1 = (1 + t, 3 + t, 1 + 2t)", "C + r d2 = (2r, -1 + 2r, -4 + 6r)")
check("front", "t = 2 and r = 3/2 give the two points", P1 == V(3, 5, 5) and P2 == V(3, 2, 5),
      "t = 2: (3, 5, 5)", "r = 3/2: (3, 2, 5)", "5 - 2 = 3")
check("front", "it is the only crossing seen along y",
      sp.solve([L1[0] - L2[0], L1[2] - L2[2]], [t, r]) == {t: 2, r: R(3, 2)})
check("skew", "on the blue line y = x + 2, on the orange one y = x - 1",
      sp.expand(L1[1] - L1[0]) == 2 and sp.expand(L2[1] - L2[0]) == -1, "y = x + 2", "y = x - 1")
check("skew", "no common point", sp.solve(list(L1 - L2), [t, r]) == [])
k = sp.Symbol("k")
check("parallel", "the first coordinates force k = 2, then the third would be 4, not 6",
      sp.solve(d2[0] - k * d1[0], k) == [2] and 2 * d1[2] == 4 and d2[2] == 6 and n != O3,
      "d2 = k d1", "2 = k · 1", "k = 2", "2 · 2 = 4 ≠ 6")
check("distance", "different segments can have equal lengths: C to t = -1 and to t = -4, both sqrt18",
      (C - L1.subs(t, -1)).norm() == (C - L1.subs(t, -4)).norm() == sqrt(18))

OPTIONS = ((P1, P2), (A, K), (M, C))
e = eye(55, 63)
seen = [float(shadow(b - a, e).norm()) for a, b in OPTIONS]
check("ask", f"from phi 55, theta 63 the three look almost equally long: {[comma(x) for x in seen]}",
      [comma(x) for x in seen] == ["2,05", "2,14", "2,05"] and min(seen) / max(seen) > 0.95)
check("ask", f"there the lines are not parallel on the screen: {angle_seen(d1, d2, e):.1f} degrees", angle_seen(d1, d2, e) > 12)
angles = [(angle_seen(b - a, d1, e), angle_seen(b - a, d2, e)) for a, b in OPTIONS]
check("ask", "no option looks perpendicular to a line: " + ", ".join(f"{a:.0f}/{b:.0f}" for a, b in angles),
      max(max(p) for p in angles) < 66)
cross = sp.solve(list(L1 + f * e - L2), [t, r, f])
heights = [float(L1[2].subs(cross)), float(L2[2].subs(cross))]
check("ask", f"the apparent crossing is above the drawn part (heights {heights[0]:.1f} and {heights[1]:.1f})", min(heights) > 9)
check("answer", "1 is 3 long", (P1 - P2).norm() == 3, "3")
check("answer", "2 ends at K = (20/11, 9/11, 16/11), length sqrt(62/11)", K == V(R(20, 11), R(9, 11), R(16, 11))
      and same((K - A).norm(), sqrt(R(62, 11))) and comma((K - A).norm()) == "2,37", "≈ 2,37")
check("answer", "2 is perpendicular to the orange line only", (K - A).dot(d2) == 0 and (K - A).dot(d1) == R(-5, 11))
check("answer", "3 is the shortest of the three", same((C - M).norm(), gap) and comma(gap) == "2,12"
      and gap < sqrt(R(62, 11)) < 3, "≈ 2,12")
check("slide", "|XC|^2 = 9/2 + 6 (t + 5/2)^2", same((C - L1).dot(C - L1), R(9, 2) + 6 * (t + R(5, 2)) ** 2))
over = L1.subs(t, R(-14, 5))
check("slide", "from A (6,48, said as six and a half) down to M (2,12), then up to 2,24 at t = -14/5",
      comma((C - A).norm()) == "6,48" and comma((C - M).norm()) == "2,12" and comma((C - over).norm()) == "2,24",
      "≈ 6,48", "≈ 2,12", "≈ 2,24")
check("slide", "the end stays above the floor of the test shot (z = -4,7): z = -4,6", over[2] == R(-23, 5))
check("slide", "at M the segment is perpendicular to the blue line", (C - M).dot(d1) == 0)
check("triangle", "right angle at M in A, M, C and at K in A, K, C", (A - M).dot(C - M) == 0 and (A - K).dot(C - K) == 0)
check("triangle", "both steps make CA shorter", (C - M).norm() < (C - A).norm() and (A - K).norm() < (C - A).norm())
check("triangle", "seen face-on from (-1, -1, 1) and from (-7, -2, 3)",
      (A - M).cross(C - M).cross(V(-1, -1, 1)) == O3 and (A - K).cross(C - K).cross(V(-7, -2, 3)) == O3)
check("shadow", "CA: horizontal leg = its shadow sqrt17, vertical leg 5, hypotenuse sqrt42",
      V(*(C - A)[:2]).norm() == sqrt(17) and (C - A)[2] == -5 and 17 + 25 == 42 == (C - A).dot(C - A))
check("gap", "segment 1 is horizontal, 3 long and along y; the shadows have the direction (1, 1): 45 degrees",
      P2 - P1 == V(0, -3, 0) and d1[0] == d1[1] and d2[0] == d2[1]
      and same(V(0, 1, 0).dot(V(1, 1, 0)) / sqrt(2), sp.cos(sp.pi / 4)), "3", "(0, 1)", "(1, 1)", "45°")
s = sp.Symbol("s", positive=True)
check("gap", "two equal legs s and the hypotenuse 3: s = 3/sqrt2", same(sp.solve(2 * s**2 - 9, s)[0], gap),
      "s² + s² = 3²", "s = 3/√2 ≈ 2,12")
check("gap", "it is the gap of the lines seen from above", same(gap_seen(A, d1, C, d2, V(0, 0, 1)), gap),
      "length ≥ shadow ≥ 3/√2")

E1, E2 = L1.subs(t, (z - 1) / 2), L2.subs(r, (z + 4) / 6)                      # the two points at the height z
step = E2 - E1                                                                 # from blue to orange
check("lift", "length^2 = 9/2 + (z + 4)^2 / 18: 3 at z = 5, and it falls until z = -4",
      same(step.dot(step), R(9, 2) + (z + 4) ** 2 / 18) and step.subs(z, 5).norm() == 3, "z = 5", "3")
check("lift", "at the pause z = -1 the shadow (1, -2) is not perpendicular to (1, 1)", step.subs(z, -1) == V(1, -2, 0), "z = -1")
check("stop", "changes along the shadow: dx = (5 - z)/6, dy = dx - 3, sum = -(z + 4)/3; at the pause 1 - 2 = -1",
      same(step[0], (5 - z) / 6) and same(step[1], step[0] - 3) and same(step[0] + step[1], -(z + 4) / 3)
      and list(step.subs(z, -1))[:2] == [1, -2], "Δx + Δy = 1 - 2 = -1", "(Δx, Δy) · (1, 1)")
check("stop", "the sum is zero only at z = -4", sp.solve(step[0] + step[1], z) == [-4]
      and list(step.subs(z, -4))[:2] == [R(3, 2), R(-3, 2)], "Δx + Δy = 3/2 - 3/2 = 0", "z = -4")
check("stop", "the heights give t = -5/2 and r = 0, the points M and C",
      sp.solve(L1[2] + 4, t) == [R(-5, 2)] and sp.solve(L2[2] + 4, r) == [0]
      and M == V(R(-3, 2), R(1, 2), -4) and L2.subs(r, 0) == C,
      "1 + 2t = -4", "t = -5/2", "-4 + 6r = -4", "r = 0", "M = (-3/2, 1/2, -4)", "C = (0, -1, -4)")
check("stop", "MC is perpendicular to both lines and 3/sqrt2 long",
      (C - M).dot(d1) == (C - M).dot(d2) == 0 and same((C - M).norm(), gap), "d = 3/√2 ≈ 2,12")

XY = L2 - L1
one, two = sp.expand(XY.dot(d1)), sp.expand(XY.dot(d2) / 4)
check("system", "the vector XY and the two products",
      XY == V(2 * r - t - 1, 2 * r - t - 4, 6 * r - 2 * t - 5) and one == -6 * t + 16 * r - 15 and two == -4 * t + 11 * r - 10,
      "XY = (2r - t - 1, 2r - t - 4, 6r - 2t - 5)", "XY · d1 = 0", "XY · d2 = 0", "-6t + 16r = 15", "-4t + 11r = 10")
check("system", "three times the second minus twice the first is r = 0, then t = -5/2",
      sp.expand(3 * two - 2 * one) == r and sp.solve([one, two], [t, r]) == {t: R(-5, 2), r: 0}, "r = 0, t = -5/2")

u = V(*sp.symbols("u1:4", real=True))
v = V(*sp.symbols("v1:4", real=True))
a, b, c = sp.symbols("a b c", real=True)
N = u.cross(v)
w = a * u + b * v + c * N
flat = lambda m: m.applyfunc(sp.expand)
check("general", "any lines: moving t by a and r by -b cancels the part in the plane, c n is left",
      flat(w + (-b) * v - a * u - c * N) == O3, "n = d1 × d2", "w = a d1 + b d2 + c n")
check("general", "the part along n never changes, and w is never shorter than it",
      sp.expand((w + r * v - t * u).dot(N) - c * N.dot(N)) == 0
      and sp.expand(w.dot(w) - (a * u + b * v).dot(a * u + b * v) - c**2 * N.dot(N)) == 0)
check("general", "the picture: segment 1 = -9/2 d1 + 3/2 d2 + 3/4 n, so t goes 2 to -5/2 and r goes 3/2 to 0",
      P2 - P1 == R(-9, 2) * d1 + R(3, 2) * d2 + R(3, 4) * n and R(3, 4) * n == C - M
      and 2 - R(9, 2) == R(-5, 2) and R(3, 2) - R(3, 2) == 0)
check("formula", "n, AC and their product", n == V(2, -2, 0) and C - A == V(-1, -4, -5) and (C - A).dot(n) == 6
      and same(n.norm(), 2 * sqrt(2)), "n = (2, -2, 0)", "AC = (-1, -4, -5)", "AC · n = -2 + 8 + 0 = 6", "|n| = 2√2")
check("formula", "6 / (2 sqrt2) = 3/sqrt2", same(6 / n.norm(), gap), "d = |AC · n| / |n|", "6/(2√2) = 3/√2")
q3 = sp.Matrix(3, 3, sp.symbols("q:9"))
check("zero", "w.(u x v) is the determinant with the rows w, u, v",
      sp.expand(q3.det() - q3[0, :].T.dot(q3[1, :].T.cross(q3[2, :].T))) == 0,
      "det[x2 - x1, y2 - y1, z2 - z1; d1; d2] = 0")
check("zero", "zero and not parallel: w = a u + b v, and the lines meet at t = a, r = -b",
      flat((a * u + b * v) + (-b) * v - a * u) == O3)
g = a * u + b * v                                                              # any direction in the plane of u and v
check("any", "for any lines n is perpendicular to every direction in the plane of d1 and d2", sp.expand(g.dot(N)) == 0)
check("any", "so on the screen n is at a right angle to both lines and keeps its length",
      sp.expand((u * g.dot(g) - g * u.dot(g)).dot(N)) == 0 and sp.expand((v * g.dot(g) - g * v.dot(g)).dot(N)) == 0)
turn = V(-sp.sin(f), -sp.sin(f), sqrt(2) * sp.cos(f))                          # the turn from above: theta = -135, phi from 0
check("any", "our turn (phi 0 to 70, theta -135) stays in that plane and never looks along a line",
      same(turn.dot(n), 0) and all(sp.solveset(sp.Eq(turn[0] * d[2] - turn[2] * d[0], 0), f, sp.Interval(0, sp.pi / 2))
                                   == sp.EmptySet for d in (d1, d2)))
check("any", "and the gap stays 3/sqrt2 (phi = 0, 30, 45, 60 and 70,5)",
      all(same(gap_seen(A, d1, C, d2, x), gap)
          for x in (*(turn.subs(f, sp.pi * j / 180) for j in (0, 30, 45, 60)), V(-1, -1, R(1, 2)))), "3/√2")
check("any", "from above is such a view", d2 - 2 * d1 == V(0, 0, 2), "d2 - 2 d1 = (0, 0, 2)")
check("takeaway", "the formula of the beats general and formula", same(abs((C - A).dot(n)) / n.norm(), gap),
      "d = |AC · n| / |n|", "n = d1 × d2")

p, u, q, v, m = V(9, -2, 0), V(4, -3, 1), V(0, -7, 2), V(-2, 9, 2), V(-3, -2, 6)          # the task
F1, F2 = p - 2 * u, q + v
check("task_ask", "the task as printed", (p, u, q, v) == (V(9, -2, 0), V(4, -3, 1), V(0, -7, 2), V(-2, 9, 2)),
      "(9, -2, 0) + t(4, -3, 1)", "(0, -7, 2) + r(-2, 9, 2)")
path = [eye(70, x) for x in range(200, 159, -5)]
check("task_ask", "the camera path (phi 70, theta 200 to 160) stays far from every view that shows the distance",
      all(float(x.dot(m)) > 4 and angle_seen(u, v, x) > 35 for x in path))
check("task_view", "twice the first minus the second is horizontal", 2 * u - v == V(10, -15, 0) == 5 * V(2, -3, 0),
      "u = (4, -3, 1)", "v = (-2, 9, 2)", "2u - v = (10, -15, 0)")
check("task_view", "along it the lines are parallel with the gap 7", gap_seen(p, u, q, v, V(2, -3, 0)) == 7)
check("task_answer", "the vector product is 5 m, m is 7 long", u.cross(v) == V(-15, -10, 30) == 5 * m and m.norm() == 7,
      "u × v = (-15, -10, 30)", "= 5 · (-3, -2, 6)", "m = (-3, -2, 6)", "|m| = 7")
check("task_answer", "the given points and the quotient", q - p == V(-9, -5, 2)
      and [(q - p)[i] * m[i] for i in range(3)] == [27, 10, 12] and R(49, 7) == 7,
      "(-9, -5, 2) · m = 27 + 10 + 12 = 49", "49/7 = 7")
check("task_answer", "the shortest segment goes from (1, 4, -2) to (-2, 2, 4)", F1 == V(1, 4, -2) and F2 == V(-2, 2, 4)
      and (F2 - F1).dot(u) == (F2 - F1).dot(v) == 0 and (F2 - F1).norm() == 7)
p, u, q, v = V(-3, 6, 3), V(4, -3, 2), V(4, -1, -7), V(8, -3, 3)                          # the closing question
m = u.cross(v)
check("question", "production note, never shown or said: 13, one direction (0, -3, 1)",
      abs((q - p).dot(m)) / m.norm() == 13 and 2 * u - v == V(0, -3, 1) and gap_seen(p, u, q, v, V(0, -3, 1)) == 13,
      "(-3, 6, 3) + t(4, -3, 2)", "(4, -1, -7) + r(8, -3, 3)")
e = eye(60, 120)
check("question", f"the picture (phi 60, theta 120) does not show the distance; lines at {angle_seen(u, v, e):.0f} degrees",
      abs(float(e.dot(m)) / float(m.norm())) > 0.7 and angle_seen(u, v, e) > 15)

print("\n== PLAN.md against animations/narration/skew_lines.hy.json")
here = Path(__file__).resolve().parent
beats = json.loads((here.parents[1] / "animations/narration/skew_lines.hy.json").read_text(encoding="utf-8"))
plan = (here / "PLAN.md").read_text(encoding="utf-8")
table = plan.split("<!-- beats:skew_lines -->")[1].split("<!-- /beats -->")[0]
rows = [re.split(r"(?<!\\)\|", x)[1:-1] for x in table.strip().splitlines()[2:]]          # \| is a bar inside a cell
rows = {x[0].strip(" `"): [cell.replace("\\|", "|") for cell in x[1:]] for x in rows}
text = {x["key"]: x["text"] for x in beats}
check("script", f"{len(beats)} beats, the same keys in the same order", list(rows) == list(text))
wrong = []
for key, cells in rows.items():
    at = -1
    for phrase in re.findall("«(.+?)»", cells[1]):
        pos = text.get(key, "").find(phrase)                      # the first place, as until_phrase() finds it
        if pos <= at:
            wrong.append((key, phrase, "missing" if pos < 0 else "out of order"))
        at = max(at, pos)
anchors = sum(len(re.findall("«(.+?)»", x[1])) for x in rows.values())
check("script", f"{anchors} anchor phrases, each in its own beat and in the order of the events {wrong or ''}", not wrong)
spans = {key: set(re.findall("`(.+?)`", cells[1] + cells[2])) for key, cells in rows.items()}
loose = [(key, x) for key, found in spans.items() for x in found - covered[key]]
absent = [(key, x) for key in rows for x in covered[key] - spans[key]]
check("script", f"{sum(map(len, spans.values()))} formulas, each checked in its own beat {loose or ''}{absent or ''}",
      not loose and not absent)
check("script", "no Latin letters or digits in the voice", not any(re.search("[A-Za-z0-9]", x) for x in text.values()))
size = sum(map(len, text.values()))
rings = sum("Դադար տվեք" in x for x in text.values())
seconds = size / RATE * 60 + rings * RING
check("script", f"{size} characters and {rings} thinking rings: {seconds:.0f} s = {int(seconds // 60)}:{seconds % 60:02.0f}, "
      f"at most {LIMIT // 60} min", seconds <= LIMIT)
listed = dict(re.findall(r"^\| `(\w+)` \| (\d+) \|", plan, flags=re.M))
check("script", "the length table of PLAN.md is up to date", listed == {key: str(len(x)) for key, x in text.items()})

print(f"\nfailures: {len(fails)}")
sys.exit(1 if fails else 0)
