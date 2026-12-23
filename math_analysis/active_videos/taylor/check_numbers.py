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
HOLDS = {"sin_run": 4, "closing": 2}                                         # seconds without words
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
    check("peano", "error / x^2 goes to 1/2, 0, -1/4",
          [sp.limit((f - p) / x**2, x, 0) for p in (a, b, c)] == [F(1, 2), 0, F(-1, 4)])


def coefficients():
    check("factorial", "x^3 differentiated three times: 3x^2, 6x, 6 = 3!",
          [sp.diff(x**3, x, k) for k in (1, 2, 3)] == [3 * x**2, 6 * x, 6] and fac(3) == 6 == 3 * 2 * 1)
    check("factorial", "x^4 differentiated four times is 4!", sp.diff(x**4, x, 4) == fac(4) == 24)
    a = sp.symbols("a0:7")
    p = sum(q * x**k for k, q in enumerate(a))
    check("factorial", "for a polynomial with letters as coefficients P^(k)(0) = k! a_k, k = 0..6",
          all(sp.expand(sp.diff(p, x, k).subs(x, 0) - fac(k) * a[k]) == 0 for k in range(7)))


def sine():
    f = sp.sin(x)
    p3 = taylor(f, 3)
    check("sin_ask", "value and derivatives at zero: 0, 1, 0, -1", [sp.diff(f, x, k).subs(x, 0) for k in range(4)] == [0, 1, 0, -1])
    check("sin_ask", "the four derivatives are sin, cos, -sin, -cos",
          [sp.diff(f, x, k) for k in range(4)] == [sp.sin(x), sp.cos(x), -sp.sin(x), -sp.cos(x)])
    check("sin_answer", "P_3 = x - x^3/6, at 1 it is 5/6", sp.expand(p3 - (x - x**3 / 6)) == 0 and p3.subs(x, 1) == F(5, 6))
    check("sin_answer", "the wrong answers: 1 - 1 = 0, 1 - 1/3 = 2/3 (and 7/6 with the sign lost)", 1 - F(1, 3) == F(2, 3))
    marks = {n: reach(n) for n in (1, 3, 5, 7, 9, 11, 13)}
    check("sin_run", "error below 0,1 up to " + ", ".join(f"{n}: {shown(v, 2)}" for n, v in marks.items()),
          [shown(v, 2) for v in marks.values()] == DECIMALS["sin_run"].split())
    check("sin_run", "the mark of degree 1 is left of 1, that of degree 13 right of 5, they move to the right",
          marks[1] < 1 and marks[13] > 5 and list(marks.values()) == sorted(marks.values()))
    check("sin_run", "P_1 is the tangent at zero", taylor(f, 1) == x)

    check("lagrange_sin", "P_3 = P_4", sp.expand(taylor(f, 4) - p3) == 0)
    check("lagrange_sin", "at 1: true error 0,0081 at most 1/5! = 1/120", err(f, p3, 1) <= F(1, 120) and fac(5) == 120)
    check("lagrange_sin", "|sin x - P_n| <= |x|^(n+2)/(n+2)! for odd n up to 13 on a grid of [0, 7]", all(
        err(f, p, k) <= k ** (n + 2) / float(fac(n + 2)) for n in range(1, 14, 2) for p in [taylor(f, n)] for k in range(8)))

    check("degree_ask", "3! = 6, 5! = 120, 7! = 5040, 9! = 362880, 11! = 39916800",
          [fac(k) for k in (3, 5, 7, 9, 11)] == [6, 120, 5040, 362880, 39916800])
    check("degree_answer", "9 is the smallest degree Lagrange guarantees for sin 1 below a millionth",
          lagrange_degree(f, 1, 0, F(1, 10**6)) == 9)
    check("degree_answer", "among the odd factorials the first above a million is 11! (10! is above it too: do not say 'the first factorial')",
          fac(9) < 10**6 < fac(11) and fac(10) > 10**6)
    check("degree_answer", "the true error of degree 7 is above a millionth, that of degree 9 below",
          err(f, taylor(f, 7), 1) > 1e-6 > err(f, taylor(f, 9), 1))
    check("degree_answer", "1/9! = 2,8 e-6, 1/11! = 2,5 e-8", f"{float(1 / fac(9)):.1e} {float(1 / fac(11)):.1e}" == "2.8e-06 2.5e-08")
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


def logarithm():
    f = sp.log(1 + x)
    check("slip_ask", "coefficients (-1)^(k+1)/k, no factorial left: (k-1)!/k! = 1/k",
          all(sp.diff(f, x, k).subs(x, 0) / fac(k) == F((-1) ** (k + 1), k) and fac(k - 1) / fac(k) == F(1, k) for k in range(1, 9)))
    check("slip_ask", "P_4 = x - x^2/2 + x^3/3 - x^4/4", sp.expand(taylor(f, 4) - (x - x**2 / 2 + x**3 / 3 - x**4 / 4)) == 0)
    t = [F(3, 2) ** k / k for k in range(1, 61)]
    check("slip_why", "terms at 1,5: the second and the third are 9/8, the fourth 81/64 is larger", t[1] == t[2] == F(9, 8) and t[3] == F(81, 64))
    check("slip_why", "from the third on every term is larger than the one before (up to 60)", all(p < q for p, q in zip(t[2:], t[3:])))
    n = sp.symbols("n", positive=True)
    check("slip_why", "ratio of neighbouring terms at 1,5: of x^n/n it goes to 1,5 > 1 (unbounded), of x^n/n! to 0",
          sp.limit(F(3, 2) * n / (n + 1), n, sp.oo) == F(3, 2) and sp.limit(F(3, 2) / (n + 1), n, sp.oo) == 0)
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


def task():
    f, a = sp.cos(x), F(1, 5)
    check("task_answer", "2 is the smallest degree Lagrange guarantees for cos(1/5) below 1/10000", lagrange_degree(f, a, 0, F(1, 10**4)) == 2)
    check("task_answer", "P_2 = P_3", sp.expand(taylor(f, 2) - taylor(f, 3)) == 0)
    check("task_answer", "(1/5)^4/4! = 1/15000 < 1/10000; the tempting (1/5)^3/3! = 1/750 is too large",
          a**4 / fac(4) == F(1, 15000) < F(1, 10**4) < a**3 / fac(3) == F(1, 750))
    check("task_answer", "1 - 1/50 = 0,98 and the true error is below 1/15000",
          taylor(f, 2).subs(x, a) == 1 - F(1, 50) == F(98, 100) and err(f, taylor(f, 2), a) < F(1, 15000))
    check("task_answer", "degrees 0 and 1 really fail: the error is about 0,02", abs(err(f, sp.Integer(1), a) - 0.02) < 1e-3)
    check("closing", "1/(1 + x^2) has derivatives of every order on the whole line: the denominator has no real zero",
          sp.solveset(1 + x**2, x, sp.S.Reals) == sp.S.EmptySet)


# formulas in backticks each beat may show in the last column (spaces removed); each is the subject of a check above or a question
FORMULAS = {
    "hook": "sin1=? 1/1000000",
    "hug_ask": "1-x^2 1-x^2/2 1-x^2/4",
    "why": "(x^2)''=2",
    "factorial": "6=3·2·1 3! 4! P^{(k)}(0)=k!a_k a_k=f^{(k)}(0)/k!",
    "sin_ask": "P_3(1)=?",
    "sin_answer": "P_3(x)=x-x^3/6 P_3(1)=5/6 1-1=0 1-1/3=2/3",
    "lagrange": "r_n(x)=f^{(n+1)}(c)/(n+1)!x^{n+1} |r_n(x)|<=M|x|^{n+1}/(n+1)!",
    "lagrange_sin": "P_3=P_4 1/5!=1/120",
    "degree_ask": "3!=6 5!=120 7!=5040 9!=362880 11!=39916800",
    "degree_answer": "n=9 n+2=11",
    "slip_ask": "P_4(x)=x-x^2/2+x^3/3-x^4/4",
    "flat": "f^{(k)}(0)=0 P_n(x)=0",
    "task_ask": "cos(1/5) 1/10000 n=?",
    "task_answer": "n=2 P_2=P_3 (1/5)^3/3!=1/750 (1/5)^4/4!=1/15000 1/15000<1/10000 1-1/50=0,98",
    "closing": "1/(1+x^2) x_0=0",
}
# decimals of each beat as they are shown
DECIMALS = {
    "hug_answer": "0,8776 0,875 0,75 0,9375",
    "peano": "0,510 0,010 -0,240 0,500 0,000 -0,250",
    "sin_answer": "0,8333 0,8415 0,0081",
    "sin_run": "0,85 1,67 2,46 3,24 4,02 4,79 5,55",
    "lagrange_sin": "0,0081 0,0083",
    "degree_answer": "2,8 0,8414710 2,5",
    "shift": "0,0044 0,0003 0,1416 0,1411 0,0005",
    "slip_ask": "0,4073 0,4055 1,5",
    "slip_why": "1,125 1,266 166,3 0,916 1,75 -2,40 -96,83",
    "flat": "0,000015 0,368",
    "task_answer": "0,98 0,98007",
}
# places on the x axis named in the "on screen" column, not results
PLACES = {"hug_ask": {"-2,2", "2,2"}, "peano": {"0,5", "0,1"}, "slip_ask": {"1,5"}, "slip_why": {"1,5", "2,5"}, "flat": {"0,3"}}


def values():
    """What the decimals are, in the order of DECIMALS."""
    c, s, l = sp.cos(x), sp.sin(x), sp.log(1 + x)
    half, tenth = F(1, 2), F(1, 10)
    q = lambda a, at: ((c - (1 - a * x**2)) / x**2).subs(x, at)
    p3 = x - x**3 / 6
    return {
        "hug_answer": [c.subs(x, half), 1 - half**3, 1 - half**2, 1 - half**4],
        "peano": [q(1, half), q(half, half), q(F(1, 4), half), q(1, tenth), q(half, tenth), q(F(1, 4), tenth)],
        "sin_answer": [F(5, 6), sp.sin(1), sp.sin(1) - F(5, 6)],
        "sin_run": [reach(n) for n in (1, 3, 5, 7, 9, 11, 13)],
        "lagrange_sin": [(s - p3).subs(x, 1), F(1, 120)],
        "degree_answer": [10**6 / fac(9), taylor(s, 9).subs(x, 1), 10**8 / fac(11)],
        "shift": [3**11 / fac(11), 3**13 / fac(13), sp.pi - 3, sp.sin(3), (sp.pi - 3) ** 3 / 6],
        "slip_ask": [log_poly(5).subs(x, half), sp.log(F(3, 2)), F(3, 2)],
        "slip_why": [F(9, 8), F(81, 64), F(3, 2) ** 20 / 20, sp.log(F(5, 2))] + [log_poly(n).subs(x, F(3, 2)) for n in (5, 10, 20)],
        "flat": [sp.exp(-1 / F(3, 10) ** 2), sp.exp(-1)],
        "task_answer": [F(98, 100), sp.cos(F(1, 5))],
    }


# numbers the voice says in words: (beat, words, number said, exact value, places it is rounded to; None: exactly equal)
SPOKEN = [
    ("hug_answer", "կոսինուսը մոտ ութսունութ հարյուրերորդական", "0.88", sp.cos(F(1, 2)), 2),
    ("why", "Կոսինուսինը մինուս մեկ է", "-1", -sp.cos(0), None),
    ("factorial", "Վեցը երեք ֆակտորիալն է", "6", fac(3), None),
    ("sin_answer", "Հինգ վեցերորդ։", "5/6", 1 - F(1, 6), None),
    ("sin_answer", "եթե երկու երրորդ", "2/3", 1 - F(1, 3), None),
    ("sin_answer", "Հինգ վեցերորդը մոտ ութսուներեք հարյուրերորդական", "0.83", F(5, 6), 2),
    ("sin_answer", "սինուս մեկը՝ մոտ ութսունչորս", "0.84", sp.sin(1), 2),
    ("lagrange_sin", "մեկ հարյուր քսաներորդից", "1/120", 1 / fac(5), None),
    ("degree_answer", "Հինգ գումարելի", "5", len(range(1, 10, 2)), None),
    ("slip_why", "մոտ իննսուներկու հարյուրերորդական", "0.92", sp.log(F(5, 2)), 2),
    ("slip_why", "մոտ մինուս իննսունյոթ", "-97", log_poly(20).subs(x, F(3, 2)), 0),
    ("task_answer", "մեկ տասնհինգհազարերորդ", "1/15000", F(1, 5) ** 4 / fac(4), None),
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
            shown(v, len(k.split(",")[1])).replace("-0,000", "0,000") == k for k, v in zip(w, val[beat])))
    dec = r"(?<![\w,])-?\d+,\d+(?![\d,])(?! s\b)"
    for beat, _, screen, numbers in rows:
        ticks = {re.sub(r"\s", "", q) for q in re.findall(r"`([^`]+)`", numbers)}
        want = set(FORMULAS.get(beat, "").split())
        check(beat, f"last column, formulas: {len(ticks)}" + (f", differing: {sorted(ticks ^ want)}" if ticks != want else ""), ticks == want)
        rest = set(re.findall(dec, re.sub(r"`[^`]+`", "", numbers))) | {q for t in ticks for q in re.findall(dec, t) if "," in t}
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
            t += STOPS[key]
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
