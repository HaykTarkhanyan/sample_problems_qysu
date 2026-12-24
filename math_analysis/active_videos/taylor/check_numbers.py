"""The numbers of the Taylor video, computed (sympy, exact where possible), and the script itself: beats, anchors, stops, length.

Run from anywhere (about 4 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/taylor/check_numbers.py
Prints one line per check, writes no file, exits 1 if any check fails.

1. mathematics: coefficients, Peano's ratios, Lagrange's bounds against the true errors, and that each degree called "the
   smallest" is the smallest one Lagrange's bound allows;
2. PLAN.md: every formula and every decimal of the last column belongs to its beat (FORMULAS, DECIMALS) and nothing listed is
   missing there; decimals in the "on screen" column are from the same list;
3. the numbers spoken in Armenian words (SPOKEN) are in the text and equal the computed ones after rounding;
4. every anchor stands in both languages in the order of the plan; the stops; the length.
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
NARRATION = ROOT / "animations" / "narration" / "ma_taylor.hy.json"
RATE = 710                                                                   # characters a minute, natural pauses included
STOPS = {"hug_ask": 6, "sin_ask": 8, "degree_ask": 8, "slip_ask": 8, "task_ask": 8}      # seconds of thinking time
HOLDS = {"sin_run": 4, "closing": 2, "factorial": 0.6, "sin_answer": 0.3, "lagrange": 0.4, "lagrange_sin": 1.6, "degree_answer": 0.3,
         "shift": 0.5, "flat": 0.5, "task_answer": 0.3}                       # seconds without words, as in ma_taylor_narrated.py
RING_GOES = 0.3                                                              # after every thinking time
F, fac = sp.Rational, sp.factorial
x = sp.symbols("x", real=True)
log = logging.getLogger("check_numbers")
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def taylor(f, n, at=0):
    """Taylor polynomial from the definition: the derivatives at the point divided by k!."""
    return sum(sp.diff(f, x, k).subs(x, at) / fac(k) * (x - at) ** k for k in range(n + 1))


def err(f, p, at):
    return abs(float(sp.N((f - p).subs(x, at), 30)))


def shown(v, digits):
    return f"{float(sp.N(v, 30)):.{digits}f}".replace(".", ",")


def reach(n, tol=0.1):
    """The first x > 0 where the polynomial of sin of degree n is more than tol away: a grid of 0,01, then of 0,0001."""
    far = lambda t: abs(sum((-1) ** (k // 2) * t**k / math.factorial(k) for k in range(1, n + 1, 2)) - math.sin(t)) > tol
    a = next(i for i in range(1, 1000) if far(i / 100))
    return next(i for i in range(100 * (a - 1), 100 * a + 1) if far(i / 10**4)) / 10**4


def lagrange_degree(f, at, start, eps, top=1):
    """Smallest n whose error Lagrange's form guarantees to be below eps, when all derivatives are at most `top`. If the next
    coefficients are 0, P_n is also the polynomial of a higher degree, so the first non-zero term counts."""
    for n in range(40):
        m = n + 1
        while sp.diff(f, x, m).subs(x, start) == 0:
            m += 1
        if top * abs(sp.N(at - start, 30)) ** m / fac(m) < eps:
            return n


def cosine():
    a, b, c = 1 - x**2, 1 - x**2 / 2, 1 - x**2 / 4
    f = sp.cos(x)
    check("hug_answer", "the errors at 1/2: option b is by far the nearest (0,003 against 0,13 and 0,06)",
          err(f, b, F(1, 2)) < 0.003 and err(f, a, F(1, 2)) > 0.12 and err(f, c, F(1, 2)) > 0.05)
    check("hug_answer", "the first parabola is below the cosine, the third above it, on (0, 1,5]",
          all(float((a - f).subs(x, F(k, 100))) < 0 < float((c - f).subs(x, F(k, 100))) for k in range(1, 151)))
    check("why", "value 1 and slope 0 at zero for the cosine and all three parabolas",
          all(p.subs(x, 0) == 1 and sp.diff(p, x).subs(x, 0) == 0 for p in (f, a, b, c)))
    check("why", "second derivatives at zero: cosine -1; parabolas -2, -1, -1/2",
          [sp.diff(p, x, 2).subs(x, 0) for p in (f, a, b, c)] == [-1, -2, -1, F(-1, 2)] and sp.diff(x**2, x, 2) == 2)
    check("why", "the polynomial of degree 2 of the cosine is 1 - x^2/2", sp.expand(taylor(f, 2) - b) == 0)
    check("hug_ask", "why the question says 'near 0': at 2,2 the third parabola is the nearest one",
          err(f, c, F(11, 5)) < err(f, b, F(11, 5)) < err(f, a, F(11, 5)))
    r = [float(((f - b) / x**2).subs(x, F(k, 100))) for k in range(10, 51)]
    check("peano", "the ratio of the second parabola is positive and falls as x goes from 1/2 to 1/10", min(r) > 0 and r == sorted(r))
    check("factorial", "the third derivative of the cosine at zero is 0, so a_3 = 0", sp.diff(f, x, 3).subs(x, 0) == 0)
    check("peano", "error / x^2 goes to 1/2, 0, -1/4",
          [sp.limit((f - p) / x**2, x, 0) for p in (a, b, c)] == [F(1, 2), 0, F(-1, 4)])


def coefficients():
    check("factorial", "x^3 differentiated three times: 3x^2, 6x, 6 = 3!",
          [sp.diff(x**3, x, k) for k in (1, 2, 3)] == [3 * x**2, 6 * x, 6] and fac(3) == 6 == 3 * 2 * 1)
    a = sp.symbols("a0:7")
    p = sum(q * x**k for k, q in enumerate(a))
    check("factorial", "for a polynomial with letters as coefficients P^(k)(0) = k! a_k, k = 0..6",
          all(sp.expand(sp.diff(p, x, k).subs(x, 0) - fac(k) * a[k]) == 0 for k in range(7)))
    check("factorial", "after k derivatives at zero: x^m gives 0 for m < k and for m > k, k! for m = k",
          all(sp.diff(x**m, x, k).subs(x, 0) == (fac(k) if m == k else 0) for m in range(8) for k in range(8)))
    f = sp.exp(x) * sp.cos(2 * x)
    check("factorial", "the derivatives of P_n and f agree at zero for k <= n and in general not for k = n + 1 (example e^x cos 2x, n = 5)",
          [sp.diff(taylor(f, 5) - f, x, k).subs(x, 0) == 0 for k in range(7)] == [True] * 6 + [False])


def sine():
    f = sp.sin(x)
    p3 = taylor(f, 3)
    check("sin_ask", "value and derivatives at zero: 0, 1, 0, -1", [sp.diff(f, x, k).subs(x, 0) for k in range(4)] == [0, 1, 0, -1])
    check("sin_ask", "the four derivatives are sin, cos, -sin, -cos",
          [sp.diff(f, x, k) for k in range(4)] == [sp.sin(x), sp.cos(x), -sp.sin(x), -sp.cos(x)])
    check("sin_answer", "P_3 = x - x^3/6, at 1 it is 5/6", sp.expand(p3 - (x - x**3 / 6)) == 0 and p3.subs(x, 1) == F(5, 6))
    check("sin_answer", "a_3 = -1/3! = -1/6", sp.diff(f, x, 3).subs(x, 0) / fac(3) == -1 / fac(3) == F(-1, 6))
    check("sin_answer", "the wrong answers: 1 - 1 = 0, 1 - 1/3 = 2/3 (and 7/6 with the sign lost)", 1 - F(1, 3) == F(2, 3))
    marks = {n: reach(n) for n in (1, 3, 5, 7, 9, 11, 13)}
    check("sin_run", "error below 0,1 up to " + ", ".join(f"{n}: {shown(v, 2)}" for n, v in marks.items()),
          [shown(v, 2) for v in marks.values()] == DECIMALS["sin_run"].split())
    check("sin_run", "the mark of degree 1 is left of 1, that of degree 13 right of 5, they move to the right",
          marks[1] < 1 and marks[13] > 5 and list(marks.values()) == sorted(marks.values()))
    check("sin_run", "P_1 is the tangent at zero", taylor(f, 1) == x)
    check("sin_run", "degree 7 hugs a whole wave, from -pi to pi: its flag is beyond pi, that of degree 5 is not",
          marks[5] < math.pi < marks[7] and err(f, taylor(f, 7), sp.pi) < 0.1)

    check("lagrange_sin", "P_3 = P_4, so r_3 = r_4", sp.expand(taylor(f, 4) - p3) == 0)
    check("lagrange_sin", "at 1: true error 0,0081 at most 1/5! = 1/120", err(f, p3, 1) <= F(1, 120) and fac(5) == 120)
    check("lagrange_sin", "|sin x - P_n| <= |x|^(n+2)/(n+2)! for odd n up to 13 on a grid of [0, 7]", all(
        err(f, p, k) <= k ** (n + 2) / float(fac(n + 2)) for n in range(1, 14, 2) for p in [taylor(f, n)] for k in range(8)))

    check("degree_ask", "3! = 6, 5! = 120, 7! = 5040, 9! = 362880, 11! = 39916800",
          [fac(k) for k in (3, 5, 7, 9, 11)] == [6, 120, 5040, 362880, 39916800])
    check("degree_answer", "9 is the smallest degree Lagrange guarantees for sin 1 below a millionth",
          lagrange_degree(f, 1, 0, F(1, 10**6)) == 9)
    check("degree_ask", "why 'n is odd' stands beside the bound: for n = 8 the formula would say 1/10!, but P_8 = P_7, only 1/9! holds",
          1 / fac(10) < F(1, 10**6) < 1 / fac(9) and sp.expand(taylor(f, 8) - taylor(f, 7)) == 0)
    check("degree_answer", "among the odd factorials the first above a million is 11! (10! is above it too: do not say 'the first factorial')",
          fac(9) < 10**6 < fac(11) and fac(10) > 10**6)
    check("degree_answer", "the true error of degree 7 is above a millionth, that of degree 9 below",
          err(f, taylor(f, 7), 1) > 1e-6 > err(f, taylor(f, 9), 1))
    check("degree_answer", "1/9! = 2,8 e-6 is more than a millionth, 1/11! = 2,5 e-8", f"{float(1 / fac(9)):.1e} {float(1 / fac(11)):.1e}" == "2.8e-06 2.5e-08")
    p9 = taylor(f, 9)
    check("degree_answer", "P_9 has five terms, 1 - 1/3! + 1/5! - 1/7! + 1/9! at 1",
          len(sp.Add.make_args(sp.expand(p9))) == 5 and p9.subs(x, 1) == 1 - 1 / fac(3) + 1 / fac(5) - 1 / fac(7) + 1 / fac(9))
    check("degree_answer", "P_9(1) and sin 1 both round to 0,8414710; with eight places they differ",
          shown(p9.subs(x, 1), 7) == shown(sp.sin(1), 7) == "0,8414710" and shown(p9.subs(x, 1), 8) != shown(sp.sin(1), 8))

    check("shift", "sin 3 to a thousandth: degree 11 from zero, degree 1 from pi, by Lagrange",
          lagrange_degree(f, 3, 0, F(1, 1000)) == 11 and lagrange_degree(f, 3, sp.pi, F(1, 1000)) == 1)
    check("shift", "and by the true errors: degree 9 is not enough, 11 is; the tangent at pi is",
          err(f, taylor(f, 9), 3) > 1e-3 > err(f, taylor(f, 11), 3) and err(f, taylor(f, 1, sp.pi), 3) < 1e-3)
    check("shift", "at pi: value 0, derivatives -1, 0; tangent -(x - pi)",
          [sp.diff(f, x, k).subs(x, sp.pi) for k in range(3)] == [0, -1, 0] and sp.expand(taylor(f, 1, sp.pi) + (x - sp.pi)) == 0)
    check("shift", "at pi P_1 = P_2, so the bound is |3 - pi|^3/3!, and the true error is below it",
          sp.expand(taylor(f, 2, sp.pi) - taylor(f, 1, sp.pi)) == 0 and err(f, taylor(f, 1, sp.pi), 3) < float((sp.pi - 3) ** 3 / 6))


def logarithm():
    f = sp.log(1 + x)
    check("slip_ask", "coefficients (-1)^(k+1)/k, no factorial left: (k-1)!/k! = 1/k",
          all(sp.diff(f, x, k).subs(x, 0) / fac(k) == F((-1) ** (k + 1), k) and fac(k - 1) / fac(k) == F(1, k) for k in range(1, 9)))
    check("slip_ask", "P_4 = x - x^2/2 + x^3/3 - x^4/4", sp.expand(taylor(f, 4) - (x - x**2 / 2 + x**3 / 3 - x**4 / 4)) == 0)
    t = [F(3, 2) ** k / k for k in range(1, 61)]
    check("slip_why", "at 1,5 the fourth term divided by the third is 3/2 * 3/4 = 9/8; the denominator grows by 4/3 < 3/2",
          t[3] / t[2] == F(3, 2) * F(3, 4) == F(9, 8) and F(4, 3) < F(3, 2))
    check("slip_why", "from the third on every term is larger than the one before (up to 60)", all(p < q for p, q in zip(t[2:], t[3:])))
    n, z = sp.symbols("n z", positive=True)
    check("slip_why", "for every x > 1 the quotient of neighbouring terms goes to x, so the terms are unbounded",
          sp.limit(z * n / (n + 1), n, sp.oo) == z)
    check("slip_why", "P_n - P_(n-1) = (-1)^(n-1) x^n/n, n = 2..12",
          all(sp.expand(log_poly(m) - log_poly(m - 1) - F((-1) ** (m - 1), m) * x**m) == 0 for m in range(2, 13)))
    e = {m: err(f, log_poly(m), F(3, 2)) for m in range(1, 21)}
    check("slip_why", "single terms may help: at 1,01 0,312 becomes 0,198, at 1,5 0,584 becomes 0,541; from degree 2 on it grows there",
          [shown(err(f, log_poly(m), F(101, 100)), 3) for m in (1, 2)] == ["0,312", "0,198"] and [shown(e[m], 3) for m in (1, 2)] == ["0,584", "0,541"]
          and all(e[m] < e[m + 1] for m in range(2, 20)))
    v = [float(log_poly(m).subs(x, F(3, 2))) for m in range(1, 13)]
    check("slip_why", "the drawn values P_1(3/2) ... P_12(3/2) lie on alternating sides of ln 5/2 and inside the window of the plot, -6,4 to 6,4",
          all((q - math.log(2.5)) * (-1) ** i > 0 for i, q in enumerate(v)) and max(map(abs, v)) < 6.4)
    check("slip_why", "the right value is a positive number less than one", 0 < math.log(2.5) < 1)
    check("slip_why", "at 1,5 degree 20 is worse than 10, 10 worse than 5",
          err(f, log_poly(5), F(3, 2)) < err(f, log_poly(10), F(3, 2)) < err(f, log_poly(20), F(3, 2)))


def log_poly(n):
    return sum(F((-1) ** (k + 1), k) * x**k for k in range(1, n + 1))


def flat():
    f = sp.exp(-1 / x**2)
    # with t = 1/x the function is e^(-t^2) and d/dx = -t^2 d/dt, so the k-th derivative is Q_k(t) e^(-t^2) with
    # Q_(k+1) = -t^2 (Q_k' - 2t Q_k): again a polynomial, for every k. e^(-t^2) beats every polynomial as t -> oo, also
    # t Q_k(t), and that quotient f^(k)(x)/x is the one whose limit is f^(k+1)(0) = 0.
    t = sp.symbols("t")
    q, same = sp.Integer(1), []
    for k in range(5):
        same.append(sp.simplify(sp.diff(f, x, k) / f - q.subs(t, 1 / x)) == 0 and q.is_polynomial(t))
        q = sp.expand(-t**2 * (sp.diff(q, t) - 2 * t * q))
    check("flat", "the k-th derivative is a polynomial in 1/x times the function (recursion compared for k = 0..4), so all are 0 at zero",
          all(same) and sp.limit(t * q * sp.exp(-t**2), t, sp.oo) == 0)
    check("flat", "f(1) = 1/e, while every P_n(1) = 0", f.subs(x, 1) == 1 / sp.E)


def task():
    f, a = sp.cos(x), F(1, 5)
    check("task_answer", "2 is the smallest degree Lagrange guarantees for cos(1/5) below 1/10000", lagrange_degree(f, a, 0, F(1, 10**4)) == 2)
    check("task_answer", "P_2 = P_3", sp.expand(taylor(f, 2) - taylor(f, 3)) == 0)
    check("task_answer", "(1/5)^4/4! = 1/15000 < 1/10000; the tempting (1/5)^3/3! = 1/750 is too large",
          a**4 / fac(4) == F(1, 15000) < F(1, 10**4) < a**3 / fac(3) == F(1, 750))
    check("task_answer", "1 - 1/50 = 0,98 and the true error is below 1/15000",
          taylor(f, 2).subs(x, a) == 1 - F(1, 50) == F(98, 100) and err(f, taylor(f, 2), a) < F(1, 15000))
    check("task_ask", "derivatives of the cosine at zero: 1, 0, -1, 0, 1, 0", [sp.diff(f, x, k).subs(x, 0) for k in range(6)] == [1, 0, -1, 0, 1, 0])
    check("task_ask", "sizes at 1/5: 1/50, 1/750, 1/15000, 1/375000",
          [a**k / fac(k) for k in (2, 3, 4, 5)] == [F(1, 50), F(1, 750), F(1, 15000), F(1, 375000)])
    check("task_answer", "degrees 0 and 1 give 1 and fail: 1 - cos(1/5) >= 1/50 - 1/15000 > 1/10000",
          taylor(f, 0) == taylor(f, 1) == 1 and err(f, sp.Integer(1), a) >= F(1, 50) - F(1, 15000) > F(1, 10**4))
    check("closing", "1/(1 + x^2) has derivatives of every order on the whole line: the denominator has no real zero",
          sp.solveset(1 + x**2, x, sp.S.Reals) == sp.S.EmptySet)


# formulas in backticks each beat may show in the last column (spaces removed); each is the subject of a check above or a question
FORMULAS = {
    "hook": "sin1=? 1/1000000",
    "hug_ask": "1-x^2 1-x^2/2 1-x^2/4",
    "why": "(x^2)''=2",
    "factorial": "a_3=0 6=3·2·1 3! a_k=f^{(k)}(0)/k! P_n^{(k)}(0)=f^{(k)}(0) 0<=k<=n",
    "sin_ask": "P_3(x)=x+?·x^3 P_3(1)=?",
    "sin_answer": "P_3(1)=5/6 a_3=-1/3! P_3(x)=x-x^3/6 1-1=0 1-1/3=2/3",
    "sin_run": "|r_n(x)|<0,1",
    "lagrange": "r_n(x)=f^{(n+1)}(c)/(n+1)!x^{n+1} |f^{(n+1)}(t)|<=M |r_n(x)|<=M|x|^{n+1}/(n+1)!",
    "lagrange_sin": "M=1 P_3=P_4 r_3=r_4 |r_4(x)|<=|x|^5/5! 1/5!=1/120",
    "degree_ask": "|r_n(1)|<=1/(n+2)! 3!=6 5!=120 7!=5040 9!=362880 11!=39916800",
    "degree_answer": "n=9 n+2=11 P_7=P_8 1/9!>1/1000000",
    "shift": "P_1=P_2=-(x-π)",
    "slip_ask": "P_4(x)=x-x^2/2+x^3/3-x^4/4 x=3/2 (3/2)^4/4 (3/2)^3/3",
    "slip_why": "3/2·3/4=9/8 P_n(x)-P_{n-1}(x)=(-1)^{n-1}x^n/n",
    "flat": "f^{(k)}(0)=0 P_n(x)=0 P_n(1)=0 f(1)=1/e",
    "task_ask": "cos(1/5) 1/10000 n=? x^2/2!=1/50 x^3/3!=1/750 x^4/4!=1/15000 x^5/5!=1/375000",
    "task_answer": "n=2 P_2=P_3 r_2=r_3 |r_3(x)|<=x^4/4! 1/15000<1/10000 P_0=P_1=1 1-cos(1/5)>=1/50-1/15000 1-1/50=0,98",
    "closing": "1/(1+x^2) x_0=0",
}
# decimals of each beat as they are shown
DECIMALS = {
    "hug_answer": "0,8776 0,875 0,75 0,9375",
    "peano": "0,0103 0,0004",
    "sin_run": "0,85 1,67 2,46 3,24 4,02 4,79 5,55",
    "lagrange_sin": "0,0081 0,0083",
    "degree_answer": "0,8414710 2,5",
    "shift": "0,0044 0,0003 0,1416 0,1411 0,0005",
    "slip_why": "166,3 0,916 1,75 -2,40 -96,83",
    "flat": "0,368",
    "task_answer": "0,98 0,98007",
}
# places on the x axis and the tolerance of the flag, not results
PLACES = {"hug_ask": {"-2,2", "2,2"}, "peano": {"0,5", "0,1"}, "sin_run": {"0,1"}, "slip_why": {"2,5"}}


def values():
    """What the decimals are, in the order of DECIMALS."""
    c, s = sp.cos(x), sp.sin(x)
    half, tenth = F(1, 2), F(1, 10)
    q = lambda at: ((c - (1 - x**2 / 2)) / x**2).subs(x, at)
    p3 = x - x**3 / 6
    return {
        "hug_answer": [c.subs(x, half), 1 - half**3, 1 - half**2, 1 - half**4],
        "peano": [q(half), q(tenth)],
        "sin_run": [reach(n) for n in (1, 3, 5, 7, 9, 11, 13)],
        "lagrange_sin": [(s - p3).subs(x, 1), F(1, 120)],
        "degree_answer": [taylor(s, 9).subs(x, 1), 10**8 / fac(11)],
        "shift": [3**11 / fac(11), 3**13 / fac(13), sp.pi - 3, sp.sin(3), (sp.pi - 3) ** 3 / 6],
        "slip_why": [F(3, 2) ** 20 / 20, sp.log(F(5, 2))] + [log_poly(n).subs(x, F(3, 2)) for n in (5, 10, 20)],
        "flat": [sp.exp(-1)],
        "task_answer": [F(98, 100), sp.cos(F(1, 5))],
    }


# numbers the voice says in words: (beat, words, number said, exact value, places it is rounded to; None: exactly equal)
SPOKEN = [
    ("hug_answer", "կոսինուսը մոտ ութսունութ հարյուրերորդական", "0.88", sp.cos(F(1, 2)), 2),
    ("why", "Կոսինուսինը մինուս մեկ է", "-1", -sp.cos(0), None),
    ("factorial", "Վեցը երեք ֆակտորիալն է", "6", fac(3), None),
    ("sin_answer", "Հինգ վեցերորդ։", "5/6", 1 - F(1, 6), None),
    ("sin_answer", "եթե երկու երրորդ", "2/3", 1 - F(1, 3), None),
    ("sin_answer", "մինուս մեկ վեցերորդ", "-1/6", -1 / fac(3), None),
    ("lagrange_sin", "մեկ հարյուր քսաներորդից", "1/120", 1 / fac(5), None),
    ("degree_answer", "Հինգ գումարելի", "5", len(range(1, 10, 2)), None),
    ("slip_why", "Համարիչը մեծանում է մեկուկես անգամ", "3/2", F(3, 2) ** 4 / F(3, 2) ** 3, None),
    ("slip_why", "մոտ մինուս իննսունյոթ", "-97", log_poly(20).subs(x, F(3, 2)), 0),
    ("task_answer", "մեկ տասնհինգհազարերորդ", "1/15000", F(1, 5) ** 4 / fac(4), None),
    ("task_answer", "մեկ հանած մեկ հիսուներորդ", "49/50", 1 - F(1, 5) ** 2 / 2, None),
    ("task_answer", "զրո ամբողջ իննսունութ հարյուրերորդական", "0.98", 1 - F(1, 5) ** 2 / 2, None),
]


def beats():
    """(key, English, on screen, numbers) of every row of the beats table; a pipe inside a formula is written \\|."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip().replace("\0", "|") for q in line.replace("\\|", "\0").split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan_numbers(rows):
    val = values()
    for beat, want in DECIMALS.items():
        w = want.split()
        check(beat, f"computed: {want}", len(w) == len(val[beat]) and all(
            shown(v, len(k.split(",")[1])) == k for k, v in zip(w, val[beat])))
    dec = r"(?<![\w,])-?\d+,\d+(?![\d,])(?! s\b)"
    for beat, _, screen, numbers in rows:
        ticks = {re.sub(r"\s", "", q) for q in re.findall(r"`([^`]+)`", numbers)}
        want = set(FORMULAS.get(beat, "").split())
        check(beat, f"last column, formulas: {len(ticks)}" + (f", differing: {sorted(ticks ^ want)}" if ticks != want else ""), ticks == want)
        rest = set(re.findall(dec, re.sub(r"`[^`]+`", "", numbers))) | {q for t in ticks for q in re.findall(dec, t)} - PLACES.get(beat, set())
        listed = set(DECIMALS.get(beat, "").split())
        check(beat, f"last column, decimals: {len(rest)}" + (f", differing: {sorted(rest ^ listed)}" if rest != listed else ""), rest == listed)
        extra = set(re.findall(dec, screen)) - listed - PLACES.get(beat, set())
        check(beat, f"decimals in the screen column are the same ones{': ' + str(sorted(extra)) if extra else ''}", not extra)


def spoken_numbers(text):
    for beat, words, said, value, places in SPOKEN:
        said, value = sp.Rational(said), sp.sympify(value)
        ok = sp.simplify(value - said) == 0 if places is None else abs(float(value) - float(said)) <= 0.5 * 10**-places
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


def stops_and_length(text):
    asks = [k for k, t in text.items() if "Դադար տվեք" in t]
    check("stops", f"the {len(asks)} beats that say «Դադար տվեք» are the stops of the plan (at least four)", asks == list(STOPS) and len(asks) >= 4)
    check("stops", "each stop ends its beat and gives 5 to 8 s", all(
        text[k].rstrip("։").rfind("Դադար տվեք") > text[k].rstrip("։").rfind("։") for k in asks) and all(5 <= s <= 8 for s in STOPS.values()))
    t = last = 0.0
    for key, words in text.items():
        t += len(words) / RATE * 60
        if key in STOPS:
            check("stops", f"{key}: {t - last:.0f} s after the one before (at most 150)", t - last <= 150)
            t += STOPS[key] + RING_GOES
            last = t
        t += HOLDS.get(key, 0)
    size = sum(map(len, text.values()))
    mmss = lambda s: f"{int(round(s)) // 60}:{int(round(s)) % 60:02d}"
    log.info(f"narration: {len(text)} beats, {size} characters, {mmss(size / RATE * 60)} of voice at {RATE} characters a minute, "
             f"{mmss(size / RATE * 60 + sum(STOPS.values()))} with {sum(STOPS.values())} s of thinking time, {mmss(t)} with the silent holds")
    check("length", "16 to 22 beats, 7 to 9 minutes with all pauses", 16 <= len(text) <= 22 and 420 <= t <= 540)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    rows = beats()
    for part in (cosine, coefficients, sine, logarithm, flat, task):
        part()
    plan_numbers(rows)
    spoken_numbers(text)
    anchors(rows, text)
    stops_and_length(text)
    for beat, what in fails:
        log.error(f"FAILED [{beat}] {what}")
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
