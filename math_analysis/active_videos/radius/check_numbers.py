"""The numbers of the radius-of-convergence video, computed (sympy, exact where possible), and the script itself: beats, anchors,
pauses, stops, length.

Run from anywhere (about 6 s on a free machine; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/radius/check_numbers.py
Prints one line per check, writes no file, exits 1 if any check fails.

1. mathematics: the polynomials and errors, the remainder on the axis and in the plane, the radii from the singular points and,
   independently of them, from the coefficients;
2. PLAN.md: every formula and every decimal of the last column belongs to its beat (FORMULAS, DECIMALS) and nothing listed is
   missing there; decimals in the "on screen" column are from the same list;
3. the numbers spoken in Armenian words (SPOKEN) are in the text and equal the computed ones after rounding;
4. every anchor stands in both languages in the order of the plan; the pauses; the stops; the length.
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
NARRATION = ROOT / "animations" / "narration" / "ma_radius.hy.json"
SCENE = ROOT / "animations" / "scenes" / "ma_radius_narrated.py"
RATE = 710                                                                   # characters a minute, natural pauses included
STOPS = {"two_ask": 6, "slip_ask": 8, "i_ask": 7, "centre_ask": 6, "task_ask": 8}        # seconds of thinking time
SILENT = {"polys": 0.6, "jump": 2, "plane": 2.5, "disc": 3, "left": 0.5, "why": 1, "larger": 1.5, "breathe": 1, "closing": 2}   # stated in the plan: seconds without words
RING_GOES, BEAT_GAP = 0.3, 0.35                                              # after every thinking time; after every beat
F = sp.Rational
x, z = sp.symbols("x z")
n = sp.symbols("n", integer=True, nonnegative=True)
log = logging.getLogger("check_numbers")
fails, done = [], [0]
f = 1 / (1 + x**2)
g = 1 / (x**2 - 2 * x + 5)


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def shown(v, digits):
    return f"{float(sp.N(v, 30)):.{digits}f}".replace(".", ",")


def p(m, at=x):
    """P_(2m) of 1/(1 + x^2) with centre 0, built as the video says: from 1, each term times -x^2."""
    total = term = sp.Integer(1)
    for _ in range(m):
        term = sp.expand(term * -at**2)
        total += term
    return sp.expand(total)


def quadratic(b, c, count):
    """Taylor coefficients of 1/(c + b h + h^2) at h = 0, exact: c a_k + b a_(k-1) + a_(k-2) = 0."""
    a = [1 / F(c), -F(b) / F(c) ** 2]
    while len(a) < count:
        a.append(-(b * a[-1] + a[-2]) / F(c))
    return a


def about(x0, count):
    """Taylor coefficients of 1/(1 + x^2) at x0: 1 + (x0 + h)^2 = (1 + x0^2) + 2 x0 h + h^2."""
    return quadratic(2 * F(x0), 1 + F(x0) ** 2, count)


def value(a, h, degree):
    return sum(q * F(h) ** k for k, q in enumerate(a[: degree + 1]))


def root_test(a):
    """Radius from the coefficients alone (Cauchy-Hadamard): 1 / the largest |a_k|^(1/k) far out."""
    top = max(sp.Abs(a[k]).evalf(20) ** (sp.Float(1) / k) for k in range(len(a) // 2, len(a)) if a[k] != 0)
    return float(1 / top)


def flag(degree):
    """The first x > 0 where the error x^(degree+2)/(1 + x^2) reaches 0,1 (it grows with x)."""
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** (degree + 2) / (1 + mid**2) < 0.1 else (lo, mid)
    return lo


def polynomials():
    check("polys", "P_0, P_2, P_4, P_6 = 1; 1 - x^2; ... + x^4; ... - x^6",
          [p(m) for m in range(4)] == [1, 1 - x**2, 1 - x**2 + x**4, 1 - x**2 + x**4 - x**6])
    check("polys", "they are the Taylor polynomials: the derivatives of f at zero divided by k!, k = 0..7",
          [sp.diff(f, x, k).subs(x, 0) / sp.factorial(k) for k in range(8)] == [1, 0, -1, 0, 1, 0, -1, 0])
    check("hook", "for the sine the derivatives agree up to the degree, and the error at x = 12 goes to zero in the end",
          all(sp.diff(sp.series(sp.sin(x), x, 0, d + 1).removeO() - sp.sin(x), x, k).subs(x, 0) == 0 for d in (1, 3, 7) for k in range(d + 1))
          and 12.0**61 / math.factorial(61) < 1e-15)
    k = sp.symbols("k", integer=True, positive=True)
    check("takeaway", "the sine has R = oo: the quotient of neighbouring terms, r^2/((2k + 2)(2k + 3)), goes to 0 for every r",
          sp.limit(sp.Symbol("r", positive=True) ** 2 / ((2 * k + 2) * (2 * k + 3)), k, sp.oo) == 0)
    at_half = [p(m).subs(x, F(1, 2)) for m in range(4)]
    check("polys", "at 1/2: 1; 3/4; 13/16; 51/64, the true value 4/5", at_half == [1, F(3, 4), F(13, 16), F(51, 64)] and f.subs(x, F(1, 2)) == F(4, 5))
    e_half = [abs(q - F(4, 5)) for q in at_half]
    at_two = [p(m).subs(x, 2) for m in range(8)]
    e_two = [abs(q - F(1, 5)) for q in at_two]
    check("two_answer", "at 2: 1; 1 - 4 = -3; -3 + 16 = 13; 13 - 64 = -51, the true value 1/5",
          at_two[:4] == [1, 1 - 4, -3 + 16, 13 - 64] == [1, -3, 13, -51] and f.subs(x, 2) == F(1, 5))
    check("two_answer", "every step makes the error exactly 4 times smaller at 1/2 and exactly 4 times larger at 2",
          all(a == 4 * b for a, b in zip(e_half, e_half[1:])) and all(b == 4 * a for a, b in zip(e_two, e_two[1:])))
    check("two_answer", "f = 1 - x^2 f and P_(2n+2) = 1 - x^2 P_2n, n = 0..6, so r_(2n+2) = -x^2 r_2n",
          sp.simplify(f - 1 + x**2 * f) == 0 and all(sp.expand(p(m + 1) - 1 + x**2 * p(m)) == 0 for m in range(7))
          and all(sp.simplify((f - p(m + 1)) + x**2 * (f - p(m))) == 0 for m in range(7)))
    check("slip_answer", "at 2 the factor is -4, so |r_2n(2)| = 4^(n+1)/5", e_two == [F(4 ** (m + 1), 5) for m in range(8)]
          and all((F(1, 5) - b) == -4 * (F(1, 5) - a) for a, b in zip(at_two, at_two[1:])))
    check("slip_answer", "1 + x^2 has no real zero and is at least 1, so f is smooth on the whole line",
          sp.solveset(1 + x**2, x, sp.S.Reals) == sp.S.EmptySet and sp.minimum(1 + sp.Symbol("t", real=True) ** 2, sp.Symbol("t", real=True)) == 1)


def remainder():
    check("rest", "(1 + x^2)(1 - x^2 + x^4) = 1 + x^6, from the rows 1 - x^2 + x^4 and x^2 - x^4 + x^6",
          sp.expand((1 + x**2) * p(2)) == 1 + x**6 == p(2) + sp.expand(x**2 * p(2)) and sp.expand(x**2 * p(2)) == x**2 - x**4 + x**6)
    check("rest", "(1 + x^2) P_2n = 1 - (-x^2)^(n+1), n = 0..6; for n = 2 this is 1 + x^6",
          all(sp.expand((1 + x**2) * p(m) - 1 + (-x**2) ** (m + 1)) == 0 for m in range(7)) and sp.expand(1 - (-x**2) ** 3) == 1 + x**6)
    check("rest", "f - P_2n = (-x^2)^(n+1)/(1 + x^2), n = 0..6", all(sp.simplify(f - p(m) - (-x**2) ** (m + 1) / (1 + x**2)) == 0 for m in range(7)))
    check("rest", "and from n to n + 1: the remainder minus the next term is the next remainder (every n)",
          sp.simplify((-x**2) ** (n + 1) / (1 + x**2) - (-x**2) ** (n + 1) - (-x**2) ** (n + 1) * (-x**2) / (1 + x**2)) == 0)
    check("rest", "r_2n^(k)(0) = 0 for k <= 2n + 1 and not for k = 2n + 2, n = 0..3: P_2n is the Taylor polynomial of order 2n (and 2n + 1)",
          all([sp.diff((-x**2) ** (m + 1) / (1 + x**2), x, k).subs(x, 0) == 0 for k in range(2 * m + 3)] == [True] * (2 * m + 2) + [False] for m in range(4)))
    check("rest", "at 1 and -1: 1; 0; 1; 0, the error is always 1/2",
          all([p(m).subs(x, s) for m in range(4)] == [1, 0, 1, 0] and all(abs(p(m).subs(x, s) - F(1, 2)) == F(1, 2) for m in range(6)) for s in (1, -1)))
    marks = [flag(d) for d in (2, 6, 14, 30)]
    check("jump", "flags of degrees 2, 6, 14, 30: " + ", ".join(shown(q, 2) for q in marks) + "; they move to the right by less each time, below 1",
          marks == sorted(marks) and marks[-1] < 1 and marks[1] - marks[0] > marks[2] - marks[1] > marks[3] - marks[2])
    check("jump", "the flag is the first place: the error x^m/(1 + x^2) grows with x > 0 for m >= 2",
          all(sp.factor(sp.diff(x**m / (1 + x**2), x)).subs(x, F(k, 10)) > 0 for m in (4, 8, 16) for k in range(1, 26)))
    check("polys", "why the glass ends before 0,7: up to there the error of P_6 is below 0,05, nothing jumps off yet", 0.7**8 / 1.49 < 0.05)


def plane():
    check("plane", "1 + z^2 = 0 exactly at i and -i, distance 1 from zero",
          set(sp.solve(1 + z**2, z)) == {sp.I, -sp.I} and all(sp.Abs(a) == 1 for a in (sp.I, -sp.I)) and 1 + (-sp.I) ** 2 == 0)
    check("size", "at i the terms are 1; -i^2 = 1; i^4 = 1; -i^6 = 1, the sums 1; 2; 3; 4",
          [sp.expand((-sp.I**2) ** k) for k in range(4)] == [1] * 4 and [sp.expand(p(m, z).subs(z, sp.I)) for m in range(4)] == [1, 2, 3, 4])
    r, phi = sp.symbols("r phi", positive=True)
    check("size", "|(-z^2)^k| = |z|^(2k) in every direction, k = 1..4",
          all(sp.simplify(sp.Abs((-(r * sp.exp(sp.I * phi)) ** 2) ** k) - r ** (2 * k)) == 0 for k in range(1, 5)))
    check("size", "the bars of z at distance 0,8: 1; 0,64; 0,41; 0,26; 0,17", [shown(F(4, 5) ** (2 * k), 2) for k in range(5)] == ["1,00", "0,64", "0,41", "0,26", "0,17"])
    check("disc", "the remainder is the same in the plane: f - P_2n = (-z^2)^(n+1)/(1 + z^2)",
          all(sp.simplify(1 / (1 + z**2) - p(m, z) - (-z**2) ** (m + 1) / (1 + z**2)) == 0 for m in range(5)))
    check("disc", "the last term is P_2n - P_(2n-2) = (-z^2)^n", all(sp.expand(p(m, z) - p(m - 1, z) - (-z**2) ** m) == 0 for m in range(1, 6)))
    one = [sum(F(-3) ** k for k in range(d + 1)) for d in range(8)]
    check("left", "1/(1 - x) at -3: 1; -2; 7; -20, true value 1/4, the error is 3^(n+1)/4 and grows",
          one[:4] == [1, -2, 7, -20] and [abs(q - F(1, 4)) for q in one] == [F(3 ** (d + 1), 4) for d in range(8)])
    k = sp.symbols("k", integer=True, positive=True)
    check("left", "x + x^2/2 + x^3/3 + ...: at -1 it converges (to -ln 2), at 1 it does not",
          sp.simplify(sp.summation((-1) ** k / k, (k, 1, sp.oo)) + sp.log(2)) == 0 and sp.summation(1 / k, (k, 1, sp.oo)) == sp.oo)


def centres():
    a = about(1, 400)
    check("centre_ask", "the coefficients at 1 are f^(k)(1)/k!, k = 0..5", [sp.diff(f, x, k).subs(x, 1) / sp.factorial(k) for k in range(6)] == a[:6])
    check("centre_ask", "distance from 1 to i and to -i: 1^2 + 1^2 = 2, root of 2", sp.Abs(1 - sp.I) == sp.Abs(1 + sp.I) == sp.sqrt(2))
    check("larger", f"the coefficients alone give {root_test(a):.4f}", abs(root_test(a) - math.sqrt(2)) < 0.005)
    check("breathe", "2 is inside (2 - 1 < root of 2), and with centre 0 it is not", 2 - 1 < math.sqrt(2) and 2 > 1)
    check("breathe", "build note: the polynomial of degree 14 with centre 1 is within 0,05 of f on [-0,1; 2,1], but about 0,8 off at -0,41",
          all(abs(value(a, F(k, 20) - 1, 14) - f.subs(x, F(k, 20))) < 0.05 for k in range(-2, 43))
          and 0.7 < abs(value(a, F(-41, 100) - 1, 14) - f.subs(x, F(-41, 100))) < 0.9)
    rho, R = 1.6, math.sqrt(2)
    size = [abs(float(q)) for q in a[:200]]
    top = max(q * R**k for k, q in enumerate(size))
    check("larger", "the step |a_n| R^n <= M (R/rho)^n with |a_n| rho^n <= M: a geometric progression, sum M/(1 - R/rho) (200 terms, two values of M)",
          all(sum(m * (R / rho) ** k for k in range(200)) <= m / (1 - R / rho) + 1e-9 for m in (1.0, 7.5)) and R < rho)
    check("larger", "and it is a contradiction only for rho > R: the true |a_n| R^n stay bounded but do not go to 0, |a_n| 1,6^n are unbounded",
          top < 2 and size[190] * rho**190 > 1e6)
    e = sp.symbols("e", positive=True)
    check("larger", "|f(z)| for z = 1 + (1 - e)(i - 1) on the way to i goes to infinity",
          sp.limit(1 / sp.sqrt(sp.expand(sp.expand_complex((1 + (1 + (1 - e) * (sp.I - 1)) ** 2) * (1 + (1 + (1 - e) * (-sp.I - 1)) ** 2)))), e, 0) == sp.oo)
    im = lambda c, k: sp.expand_complex((-1) ** k * sp.im(sp.expand_complex(1 / (c - sp.I) ** (k + 1))))
    check("breathe", "build note: a_k = (-1)^k Im 1/(x0 - i)^(k+1), for x0 = 1, 3/4, -3/4 and k = 0..8",
          all(sp.simplify(im(c, k) - about(c, 9)[k]) == 0 for c in (F(1), F(3, 4), F(-3, 4)) for k in range(9)))
    signs = [math.copysign(1, ((-1) ** 14 * (1 / complex(1 - 0.0032 * j, -1)) ** 15).imag) for j in range(501)]
    check("breathe", "build note: a_14 changes its sign seven times while the centre goes from 1 to -0,6", sum(u != v for u, v in zip(signs, signs[1:])) == 7)
    c = sp.symbols("c", real=True)
    check("breathe", "R = sqrt(1 + x0^2), smallest at 0 with value 1", sp.Abs(c - sp.I) == sp.sqrt(1 + c**2) and sp.solve(sp.diff(1 + c**2, c), c) == [0])
    check("breathe", "from the coefficients at 3/4: " + f"{root_test(about(F(3, 4), 400)):.4f}", abs(root_test(about(F(3, 4), 400)) - 1.25) < 0.005)
    check("breathe", "2 leaves the disc exactly at x0 = 3/4 (R = 5/4); at -3/4 the left end is -2",
          sp.solve(sp.Eq((2 - c) ** 2, 1 + c**2), c) == [F(3, 4)] and F(3, 4) + F(5, 4) == 2 and F(-3, 4) - F(5, 4) == -2 and F(3, 4) ** 2 + 1 == F(5, 4) ** 2)


def two_fractions():
    s, q, a0 = sp.symbols("s q a0")
    check("why", "1/(1 + z^2) = 1/(2i) (1/(z - i) - 1/(z + i))", sp.simplify(1 / (1 + z**2) - (1 / (z - sp.I) - 1 / (z + sp.I)) / (2 * sp.I)) == 0)
    check("why", "1/(z - a) = -1/(a - x0) * 1/(1 - q) with q = (z - x0)/(a - x0)",
          sp.simplify(1 / (z - a0) + 1 / (a0 - s) / (1 - (z - s) / (a0 - s))) == 0)
    check("why", "1/(1 - q) - (1 + q + ... + q^m) = q^(m+1)/(1 - q), m = 1..5",
          all(sp.simplify(1 / (1 - q) - sum(q**k for k in range(m + 1)) - q ** (m + 1) / (1 - q)) == 0 for m in range(1, 6)))
    check("why", "near i the fraction is unbounded", sp.limit(sp.Abs(1 / (1 + (sp.I * (1 - sp.Symbol("e", positive=True))) ** 2)), sp.Symbol("e", positive=True), 0) == sp.oo)
    check("task_answer", "the same splitting with 1 + 2i and 1 - 2i", sp.simplify(
        1 / (z**2 - 2 * z + 5) - (1 / (z - 1 - 2 * sp.I) - 1 / (z - 1 + 2 * sp.I)) / (4 * sp.I)) == 0)


def task():
    a = quadratic(-2, 5, 400)
    check("task_ask", "the denominator (x - 1)^2 + 4 is at least 4: no real zero", sp.expand((x - 1) ** 2 + 4) == sp.denom(g) and sp.discriminant(sp.denom(g), x) < 0)
    check("task_answer", "(z - 1)^2 = -4: singular points 1 + 2i and 1 - 2i, distance from zero: 1^2 + 2^2 = 5, root of 5",
          set(sp.solve((z - 1) ** 2 + 4, z)) == {1 + 2 * sp.I, 1 - 2 * sp.I} and sp.Abs(1 + 2 * sp.I) == sp.sqrt(5))
    check("task_answer", f"the coefficients alone give {root_test(a):.4f}", abs(root_test(a) - math.sqrt(5)) < 0.01)
    check("task_answer", "2 < root of 5 < 2,5", 2**2 < 5 < F(5, 2) ** 2)
    check("task_ask", "the graph is a calm hill: highest point 1/4 at x = 1", sp.solve(sp.diff(g, x), x) == [1] and g.subs(x, 1) == F(1, 4))
    h = x / (sp.exp(x) - 1)
    check("closing", "x/(e^x - 1) goes to 1 at zero and the denominator has no other real zero", sp.limit(h, x, 0) == 1 and sp.solveset(sp.exp(x) - 1, x, sp.S.Reals) == {0})


# formulas in backticks each beat may show in the last column (spaces removed); each is the subject of a check above or a question
FORMULAS = {
    "hook": "P_n^{(k)}(0)=f^{(k)}(0) 0<=k<=n f(x)=1/(1+x^2)",
    "polys": "f(x)=1/(1+x^2) P_0(x)=1 P_2(x)=1-x^2 P_4(x)=1-x^2+x^4 P_6(x)=1-x^2+x^4-x^6 ·(-x^2) f(1/2)=4/5=0,8",
    "two_ask": "f(2)=1/5 x=2:",
    "two_answer": "P_0(2)=1 P_2(2)=1-4=-3 P_4(2)=-3+16=13 P_6(2)=13-64=-51 f=1-x^2·f P_{2n+2}=1-x^2·P_{2n} r_{2n+2}=-x^2·r_{2n} x=1/2:r:4 x=2:r·4",
    "jump": "|f(x)-P_n(x)|=0,1",
    "slip_ask": "f(x)=1/(1+x^2) P_n(2) f(2)",
    "slip_answer": "1+x^2>=1 r_{2n+2}(2)=-4·r_{2n}(2) r_n(x)=f(x)-P_n(x)→0?",
    "rest": "(1+x^2)(1-x^2+x^4) 1-x^2+x^4 x^2-x^4+x^6 =1+x^6 (1+x^2)·P_{2n}(x)=1-(-x^2)^{n+1} r_{2n}(x)=(-x^2)^{n+1}/(1+x^2) "
            "r_{2n}^{(k)}(0)=0 k<=2n+1 r_{2n}(x)→0⇔|x|<1 |r_{2n}(±1)|=1/2",
    "plane": "1+x^2=0 x^2=-1 i^2=-1 1+i^2=0 1+(-i)^2=0",
    "i_ask": "P_4(x)=1-x^2+x^4 x=i i^2=-1",
    "size": "-i^2=1 1,2,3,4 -i^2=-1 |(-z^2)^k|=|z|^{2k}",
    "disc": "|z|<1 |z|>=1 |r_{2n}(z)|=|z|^{2n+2}/|1+z^2|→0 P_{2n}(z)-P_{2n-2}(z)=(-z^2)^n |(-z^2)^n|>=1 (-1;1)",
    "left": "1-x^2+x^4-x^6+... R=1 |x-x_0|<R |x-x_0|>R 1/(1-x) P_n(x)=1+x+...+x^n 1/(1-(-3))=1/4 x+x^2/2+x^3/3+...",
    "centre_ask": "f(x)=1/(1+x^2) x_0=1 P_n(x)=a_0+a_1(x-1)+... d(1,i)=?",
    "centre_answer": "d(1,i)=√2 1^2+1^2=2 1+1=2 R=√2?",
    "why": "1/(1+z^2)=1/(2i)·(1/(z-i)-1/(z+i)) q=(z-x_0)/(a-x_0) a=±i 1/(z-a)=-(1+q+q^2+...)/(a-x_0) |q|<1⇔|z-x_0|<√2",
    "larger": "|a_n|ρ^n<=M |z-x_0|<=R Σ|a_n|R^n<=M/(1-R/ρ) |f(z)| →∞ R=√2",
    "breathe": "2-1<√2 R=√(1+x_0^2)",
    "task_ask": "f(x)=1/((x-1)^2+4) (z-1)^2=-4 x_0=0 R=?",
    "task_answer": "R=√5 2<√5<2,5 z=1±2i 1^2+2^2=5",
    "closing": "f(x)=x/(e^x-1) x≠0 f(0)=1 x_0=0 R=?",
}
# decimals of each beat as they are shown
DECIMALS = {
    "polys": "0,8 0,75 0,8125 0,797",
    "jump": "0,61 0,80 0,90 0,95",
    "breathe": "0,1875 0,199 0,200",
}
# places on the axes, sizes of the picture and the tolerance of the flag, not results
PLACES = {"polys": {"0,7"}, "jump": {"-2,6", "2,6", "0,1"}, "size": {"0,8"}, "breathe": {"-0,6"}, "task_ask": {"2,5"}, "task_answer": {"2,5"}}


def values():
    """What the decimals are, in the order of DECIMALS."""
    half, a = F(1, 2), about(1, 23)
    return {
        "polys": [F(4, 5)] + [p(m).subs(x, half) for m in (1, 2, 3)],
        "jump": [flag(d) for d in (2, 6, 14, 30)],
        "breathe": [value(a, 1, d) for d in (6, 14, 22)],
    }


EXACT = {"polys": {"0,8", "0,75", "0,8125"}, "breathe": {"0,1875"}}
# numbers the voice says in words: (beat, words, number said, exact value, places it is rounded to; None: exactly equal)
SPOKEN = [
    ("polys", "Ճիշտ արժեքը զրո ամբողջ ութ տասնորդական է", "0.8", f.subs(x, F(1, 2)), None),
    ("two_ask", "Ճիշտ արժեքը մեկ հինգերորդ է", "1/5", f.subs(x, 2), None),
    ("two_answer", "մեկ, մինուս երեք, տասներեք, մինուս հիսունմեկ", "-51", p(3).subs(x, 2), None),
    ("two_answer", "այն չորս անգամ փոքրանում է, երկուսում՝ չորս անգամ մեծանում", "4", F(2) ** 2, None),
    ("jump", "սխալանքը մեկ տասներորդ է", "0.1", flag(2) ** 4 / (1 + flag(2) ** 2), 9),
    ("slip_answer", "սխալանքն ամեն քայլում չորս անգամ մեծանում է", "4", F(2) ** 2, None),
    ("rest", "մեկ գումարած իքսի վեցերորդ աստիճան", "6", sp.degree(sp.expand((1 + x**2) * p(2)), x), None),
    ("size", "Մեկ, մեկ, մեկ, և հաջորդն էլ է մեկ", "4", p(3, z).subs(z, sp.I), None),
    ("disc", "Մեկ շառավղի դեպքում", "1", sp.Abs(sp.I), None),
    ("centre_answer", "Արմատ երկու. մեկ քայլ ձախ և մեկ քայլ վերև", "2", sp.Abs(1 - sp.I) ** 2, None),
    ("breathe", "մինուս հիսունմեկ", "-51", p(3).subs(x, 2), None),
    ("breathe", "ձգտում են մեկ հինգերորդի", "1/5", f.subs(x, 2), None),
    ("task_answer", "Շառավիղն արմատ հինգ է", "5", sp.Abs(1 + 2 * sp.I) ** 2, None),
]


def beats():
    """(key, English, on screen, numbers) of every row of the beats table; a pipe inside a formula is written \\|."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip().replace("\0", "|") for q in line.replace("\\|", "\0").split("|")]
        # the bars of a formula come back after the split, so a row has exactly four cells and two empty ends
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan_numbers(rows):
    val = values()
    for beat, want in DECIMALS.items():
        w = want.split()
        check(beat, f"computed: {want}", len(w) == len(val[beat]) and all(
            shown(v, len(k.split(",")[1])) == k for k, v in zip(w, val[beat])))
        exact = {k for k, v in zip(w, val[beat]) if sp.sympify(v).is_Rational and sp.sympify(v) == sp.Rational(k.replace(",", "."))}
        check(beat, f"exact without rounding: {len(exact)} of {len(w)}, the rest needs ≈", exact == EXACT.get(beat, set()))
    dec = r"(?<![\w,])-?\d+,\d+(?![\d,])(?! s\b)"
    for beat, _, screen, numbers in rows:
        ticks = {re.sub(r"\s", "", q) for q in re.findall(r"`([^`]+)`", numbers)}
        want = set(FORMULAS.get(beat, "").split())
        check(beat, f"last column, formulas: {len(ticks)}" + (f", differing: {sorted(ticks ^ want)}" if ticks != want else ""), ticks == want)
        used = {re.sub(r"\s", "", q) for q in re.findall(r"`([^`]+)`", screen)}
        check(beat, f"every formula of the last column is on the screen{': missing ' + str(sorted(ticks - used)) if ticks - used else ''}", ticks <= used)
        listed = set(DECIMALS.get(beat, "").split())
        rest = (set(re.findall(dec, re.sub(r"`[^`]+`", "", numbers))) | {q for t in ticks for q in re.findall(dec, t)}) - (PLACES.get(beat, set()) - listed)
        check(beat, f"last column, decimals: {len(rest)}" + (f", differing: {sorted(rest ^ listed)}" if rest != listed else ""), rest == listed)
        extra = set(re.findall(dec, screen)) - listed - PLACES.get(beat, set())
        check(beat, f"decimals in the screen column are the same ones{': ' + str(sorted(extra)) if extra else ''}", not extra)


def spoken_numbers(text):
    for beat, words, said, val, places in SPOKEN:
        said, val = sp.Rational(said), sp.sympify(val)
        ok = sp.simplify(val - said) == 0 if places is None else abs(float(val) - float(said)) <= 0.5 * 10**-places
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
    seconds = {beat: [float(q.replace(",", ".")) for q in re.findall(r"(?:Then|Held) (\d+(?:,\d+)?) s\b", screen)] for beat, _, screen, _ in rows}
    check("plan", "the seconds without words in the plan are the ones that are counted", {k: v for k, v in seconds.items() if v} == {k: [v] for k, v in SILENT.items()})


def pauses(rows, text):
    """The sign comes with the words, the ring after the last syllable, the thinking time is the same everywhere."""
    asks = [k for k, t in text.items() if "Դադար տվեք" in t]
    check("stops", f"the {len(asks)} beats that say «Դադար տվեք» are the stops of the plan (at least four)", asks == list(STOPS) and len(asks) >= 4)
    plan = PLAN.read_text(encoding="utf-8")
    table = {k: float(s) for k, s in re.findall(r"^\| \d \| `(\w+)` \|.*\| (\d+) s \|$", plan, re.M)}
    check("stops", f"the pauses in the table of the stops: {table}", table == STOPS)
    for beat, english, screen, _ in rows:
        if beat not in STOPS:
            continue
        last = screen.split("<br>")[-1]
        ok = 'At "Pause the video" [Դադար տվեք] the pause sign, then ' + f"{STOPS[beat]} s of thinking time" in last
        check(beat, "the sign comes with «Դադար տվեք», the full thinking time after it, nothing else on the screen later", ok)
        check(beat, "the words of the pause are the last sentence in both languages, so the ring starts after the last syllable",
              re.split(r"[.?] ", english)[-1].startswith("Pause the video") and text[beat].split("։ ")[-1].startswith("Դադար տվեք"))
    scene = SCENE.read_text(encoding="utf-8")
    think = {k: int(v) for k, v in re.findall(r'"(\w+)": (\d+)', re.search(r"^THINK = \{(.*?)\}", scene, re.M)[1])}
    check("stops", f"the scene gives the same thinking times: {think}", think == STOPS)
    check("stops", "every stop of the scene ends with the sign, then the ring (self.think)", all(
        re.search(rf'def b_{k}\(.*?until_phrase\("Դադար տվեք"\)\s+stop = self\.stop_sign\(.*?self\.think\(THINK\["{k}"\]\)', scene, re.S) for k in STOPS))
    check("stops", "5 to 8 s each", all(5 <= s <= 8 for s in STOPS.values()))


def length(text):
    t = last = 0.0
    since = {}
    for key, words in text.items():
        t += len(words) / RATE * 60
        if key in STOPS:
            since[key] = t - last
            check("stops", f"{key}: {since[key]:.0f} s after the one before (at most 150)", since[key] <= 150)
            t += STOPS[key] + RING_GOES
            last = t
        t += SILENT.get(key, 0) + BEAT_GAP
    check("stops", f"after the last stop {t - last:.0f} s (at most 150)", t - last <= 150)
    told = dict(re.findall(r"^\| \d \| `(\w+)` \| (\d+) s", PLAN.read_text(encoding="utf-8"), re.M))
    check("stops", f"the seconds in the table of the stops are these: {told}", {k: int(v) for k, v in told.items()} == {k: round(v) for k, v in since.items()})
    size = sum(map(len, text.values()))
    mmss = lambda s: f"{int(round(s)) // 60}:{int(round(s)) % 60:02d}"
    voice = size / RATE * 60
    slow = size / (540 - (t - voice)) * 60
    line = (f"{len(text)} beats, {size} Armenian characters: {mmss(voice)} of voice at {RATE} characters a minute, "
            f"{mmss(voice + sum(STOPS.values()))} with the {sum(STOPS.values())} s of thinking time, {mmss(t)} with everything")
    limit = f"9:00 is passed below {slow:.0f} characters a minute"
    log.info(f"{line}; {limit}")
    plan = re.sub(r"[\s*]+", " ", PLAN.read_text(encoding="utf-8"))
    check("length", "the plan states this length and this limit", line in plan and limit in plan)
    check("length", "16 to 22 beats, 7 to 9 minutes with all pauses", 16 <= len(text) <= 22 and 420 <= t <= 540)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    rows = beats()
    for part in (polynomials, remainder, plane, centres, two_fractions, task):
        part()
    plan_numbers(rows)
    spoken_numbers(text)
    anchors(rows, text)
    pauses(rows, text)
    length(text)
    for beat, what in fails:
        log.error(f"FAILED [{beat}] {what}")
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
