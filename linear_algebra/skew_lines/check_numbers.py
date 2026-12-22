"""Exact check (sympy) of every number the skew lines video shows or says, beat by beat (PLAN.md has the same keys),
and a check of the script itself: beats, anchor phrases and length of PLAN.md against the Armenian narration.

Run:  python -I linear_algebra/skew_lines/check_numbers.py        (about 3 s; exit code 1 if anything fails)
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
R, sqrt = sp.Rational, sp.sqrt
V = lambda *a: sp.Matrix(a)
t, r, z, f = sp.symbols("t r z varphi", real=True)
fails = []


def check(beat, what, ok):
    ok = bool(ok)
    print(f"{'ok  ' if ok else 'FAIL'} {beat:<10} {what}")
    if not ok:
        fails.append((beat, what))


def same(a, b):
    return sp.simplify(a - b) == 0


def comma(x, digits=2):
    return f"{float(x):.{digits}f}".replace(".", ",")


def shadow(p, d):
    """Orthographic shadow of p when looking along d (the part of p perpendicular to d)."""
    return sp.simplify(p - d * p.dot(d) / d.dot(d))


def gap_seen(p, u, q, v, d):
    """The gap between the shadows of the lines p + t u and q + r v along d; None if the shadows are not parallel."""
    a, b, w = shadow(u, d), shadow(v, d), shadow(q - p, d)
    if sp.simplify(a.cross(b)) != sp.zeros(3, 1):
        return None
    return sp.simplify((w - a * w.dot(a) / a.dot(a)).norm())


A, B, C, D = V(1, 3, 1), V(2, 4, 3), V(0, -1, -4), V(2, 1, 2)
d1, d2 = B - A, D - C
L1, L2 = A + t * d1, C + r * d2
gap = 3 / sqrt(2)

print("== the two lines (exercise E.2.13)")
check("data", "d1 = AB = (1, 1, 2), d2 = CD = (2, 2, 6)", d1 == V(1, 1, 2) and d2 == V(2, 2, 6))
check("data", "blue: (1 + t, 3 + t, 1 + 2t); orange: (2r, -1 + 2r, -4 + 6r)",
      L1 == V(1 + t, 3 + t, 1 + 2 * t) and L2 == V(2 * r, -1 + 2 * r, -4 + 6 * r))

print("== hook, front")
P1, P2 = L1.subs(t, 2), L2.subs(r, R(3, 2))
check("front", "t = 2 gives (3, 5, 5), r = 3/2 gives (3, 2, 5)", P1 == V(3, 5, 5) and P2 == V(3, 2, 5))
check("front", "looking along y both are one point; their real distance is 3",
      shadow(P1, V(0, 1, 0)) == shadow(P2, V(0, 1, 0)) and (P1 - P2).norm() == 3)
sol = sp.solve([L1[0] - L2[0], L1[2] - L2[2]], [t, r])
check("front", "it is the only crossing seen from the front", sol == {t: 2, r: R(3, 2)})

print("== skew")
check("skew", "from above: y - x = 2 on the blue line, y - x = -1 on the orange one",
      sp.expand(L1[1] - L1[0]) == 2 and sp.expand(L2[1] - L2[0]) == -1)
check("skew", "2 d1 = (2, 2, 4), d2 = (2, 2, 6): not proportional", 2 * d1 == V(2, 2, 4) and d1.cross(d2) != sp.zeros(3, 1))
check("skew", "no common point", sp.solve(list(L1 - L2), [t, r]) == [])

print("== ask, answer: the three segments")
K = L2.subs(r, sp.solve((L2 - A).dot(d2), r)[0])
M, N = L1.subs(t, R(-5, 2)), C
check("answer", "1: the false crossing, length 3", (P1 - P2).norm() == 3)
check("answer", f"2: A to K = (20/11, 9/11, 16/11), sqrt(62/11) = {comma(sqrt(R(62, 11)))}",
      K == V(R(20, 11), R(9, 11), R(16, 11)) and same((K - A).norm(), sqrt(R(62, 11))) and comma(sqrt(R(62, 11))) == "2,37")
check("answer", "2 is perpendicular to the orange line only", (K - A).dot(d2) == 0 and (K - A).dot(d1) == R(-5, 11))
check("answer", f"3: M = (-3/2, 1/2, -4) to C, 3/sqrt2 = {comma(gap)}",
      M == V(R(-3, 2), R(1, 2), -4) and same((C - M).norm(), gap) and comma(gap) == "2,12")
check("answer", "3 < 2 < 1 in length", gap < sqrt(R(62, 11)) < 3)

seen = lambda d: [comma(shadow(b - a, d).norm()) for a, b in ((P1, P2), (A, K), (M, C))]
deg = sp.pi / 180
e = lambda phi, theta: V(sp.sin(phi * deg) * sp.cos(theta * deg), sp.sin(phi * deg) * sp.sin(theta * deg), sp.cos(phi * deg))
check("ask", "from phi 80, theta -135 the three look equally long", seen(e(80, -135)) == ["2,15", "2,14", "2,12"])
check("ask", "from the side view (60, -196) they do not", seen(e(60, -196)) == ["2,91", "2,16", "1,39"])

print("== slide: C stays, the other end runs along the blue line")
check("slide", "|XC|^2 = 9/2 + 6 (t + 5/2)^2", same((C - L1).dot(C - L1), R(9, 2) + 6 * (t + R(5, 2)) ** 2))
check("slide", f"at A (t = 0): sqrt42 = {comma(sqrt(42))}; at M: {comma(gap)}; past M it grows again",
      same((C - A).norm(), sqrt(42)) and comma(sqrt(42)) == "6,48" and (C - L1.subs(t, -4)).norm() > gap)
check("slide", "at M the segment is perpendicular to the blue line", (C - M).dot(d1) == 0)

print("== system (the way of the book)")
eqs = [sp.expand((L2 - L1).dot(d1)), sp.expand((L2 - L1).dot(d2))]
check("system", "-6t + 16r = 15 and -16t + 44r = 40", eqs == [-6 * t + 16 * r - 15, -16 * t + 44 * r - 40])
check("system", "solution t = -5/2, r = 0", sp.solve(eqs, [t, r]) == {t: R(-5, 2), r: 0})

print("== shadow: nothing is shorter")
check("shadow", "the shadow of the first segment is 3 long and at 45 degrees to the shadow lines",
      (P2 - P1)[2] == 0 and same(abs((P2 - P1).dot(V(1, 1, 0))) / (3 * sqrt(2)), 1 / sqrt(2)))
check("shadow", "gap of the shadow lines from above = 3/sqrt2", same(gap_seen(A, d1, C, d2, V(0, 0, 1)), gap))

print("== lift: a level segment between the lines at height z")
E1, E2 = L1.subs(t, (z - 1) / 2), L2.subs(r, (z + 4) / 6)
len2 = sp.expand((E1 - E2).dot(E1 - E2))
check("lift", "length^2 = 9/2 + (z + 4)^2 / 18: 3 at z = 5, least at z = -4",
      same(len2, R(9, 2) + (z + 4) ** 2 / 18) and len2.subs(z, 5) == 9)
check("lift", "at z = -4 its ends are M and C, and it is perpendicular to both lines",
      E1.subs(z, -4) == M and E2.subs(z, -4) == C and (C - M).dot(d1) == (C - M).dot(d2) == 0)
check("lift", "1 + 2t = -4 gives t = -5/2; MC = (3/2, -3/2, 0)",
      sp.solve(1 + 2 * t + 4, t) == [R(-5, 2)] and C - M == V(R(3, 2), R(-3, 2), 0))

print("== any: which directions show parallel lines")
check("any", "d2 - 2 d1 = (0, 0, 2): the vertical lies in the plane of d1 and d2", d2 - 2 * d1 == V(0, 0, 2))
e = V(-sp.sin(f), -sp.sin(f), sqrt(2) * sp.cos(f))                    # theta = -135, phi from 90 to 0
check("any", "every view with theta = -135 lies in that plane", same(e.dot(d1.cross(d2)), 0))
check("any", "and shows parallel lines with the gap 3/sqrt2 (phi = 90, 60, 45, 30, 0)",
      all(same(gap_seen(A, d1, C, d2, sp.simplify(e.subs(f, sp.pi * k / 180))), gap) for k in (90, 60, 45, 30, 0)))
check("any", "none of these views looks along a line (no phi makes e parallel to d1 or d2)",
      all(sp.solveset(sp.Eq(e[0] * d[2] - e[2] * d[0], 0), f, sp.Interval(0, sp.pi / 2)) == sp.EmptySet for d in (d1, d2)))
check("any", "the front view is not in that plane: there the shadows cross", V(0, 1, 0).dot(d1.cross(d2)) != 0)

print("== formula")
n = d1.cross(d2)
check("formula", "n = d1 x d2 = (2, -2, 0), |n| = 2 sqrt2", n == V(2, -2, 0) and same(n.norm(), 2 * sqrt(2)))
check("formula", "AC = (-1, -4, -5), AC.n = 6, 6 / (2 sqrt2) = 3/sqrt2",
      C - A == V(-1, -4, -5) and (C - A).dot(n) == 6 and same(6 / n.norm(), gap))
check("formula", "sliding the ends does not change the product with n", sp.expand((L2 - L1).dot(n)) == 6)
a = sp.Matrix(3, 3, sp.symbols("a:3 b:3 c:3"))
check("zero", "AC.(d1 x d2) is the determinant with the rows AC, d1, d2",
      sp.expand(a.det() - a[0, :].T.dot(a[1, :].T.cross(a[2, :].T))) == 0
      and sp.Matrix([(C - A).T, d1.T, d2.T]).det() == 6)

print("== task (problem 91)")
p, u, q, v = V(9, -2, 0), V(4, -3, 1), V(0, -7, 2), V(-2, 9, 2)
m = V(-3, -2, 6)
check("task", "2u - v = (10, -15, 0) = 5 (2, -3, 0)", 2 * u - v == V(10, -15, 0) == 5 * V(2, -3, 0))
check("task", "along (2, -3, 0) the lines look parallel, gap 7", gap_seen(p, u, q, v, V(2, -3, 0)) == 7)
check("task", "u x v = 5 (-3, -2, 6), length of (-3, -2, 6) is 7", u.cross(v) == 5 * m and m.norm() == 7)
check("task", "between the given points (-9, -5, 2), product 27 + 10 + 12 = 49, 49/7 = 7",
      q - p == V(-9, -5, 2) and [(q - p)[i] * m[i] for i in range(3)] == [27, 10, 12] and R(49, 7) == 7)
s2 = sp.solve([((q + r * v) - (p + t * u)).dot(u), ((q + r * v) - (p + t * u)).dot(v)], [t, r])
F1, F2 = p + s2[t] * u, q + s2[r] * v
print(f"     for the picture: t = {s2[t]}, r = {s2[r]}, ends {list(F1)} and {list(F2)}, difference {list(F2 - F1)}")
check("task", "the shortest segment of problem 91 has length 7", (F2 - F1).norm() == 7)
check("task", "problem 87's test: the lines are not parallel and do not meet", sp.Matrix([(q - p).T, u.T, v.T]).det() == 245)

print("== question (problem 92): production note, never shown or said")
p, u, q, v = V(-3, 6, 3), V(4, -3, 2), V(4, -1, -7), V(8, -3, 3)
check("question", "distance 13", abs((q - p).dot(u.cross(v))) / u.cross(v).norm() == 13)

print("== script: PLAN.md against animations/narration/skew_lines.hy.json")
here = Path(__file__).resolve().parent
beats = json.loads((here.parents[1] / "animations/narration/skew_lines.hy.json").read_text(encoding="utf-8"))
table = (here / "PLAN.md").read_text(encoding="utf-8").split("<!-- beats:skew_lines -->")[1].split("<!-- /beats -->")[0]
rows = [re.split(r"(?<!\\)\|", x)[1:-1] for x in table.strip().splitlines()[2:]]          # \| is a bar inside a cell
check("script", f"{len(beats)} beats, the same keys in the same order", [x[0].strip(" `") for x in rows] == [b["key"] for b in beats])
missing = [(b["key"], q) for x, b in zip(rows, beats) for q in re.findall("«(.+?)»", x[2]) if q not in b["text"]]
check("script", f"every anchor phrase is in its beat {missing or ''}", not missing)
check("script", "no Latin letters or digits in the voice", not any(re.search("[A-Za-z0-9]", b["text"]) for b in beats))
size = sum(len(b["text"]) for b in beats)
print(f"     {size} characters, about {size / 700:.1f} min at 700 characters a minute, pauses included")

print(f"\nfailures: {len(fails)}")
sys.exit(1 if fails else 0)
