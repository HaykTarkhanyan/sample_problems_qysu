"""The numbers of the video on Euler's formula, computed (fractions and sympy, exact where possible), and the script itself: beats,
anchors, pauses, stops, answers that come too early, length.

Run from anywhere (about 6 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/euler/check_numbers.py
Prints one line per check, writes no file, exits 1 if any check fails.

1. mathematics: the walks for 10, 10i, i and i*phi, the two series, the period, the product, the double angle, (1 + i)^10;
2. PLAN.md: every formula and every decimal of the last column belongs to its beat (FORMULAS, DECIMALS) and nothing listed is
   missing there; decimals in the "on screen" column are from the same list;
3. the numbers spoken in Armenian words (SPOKEN) are in the text and equal the computed ones after rounding;
4. every anchor stands in both languages in the order of the plan, and the first match in the Armenian text is the meant one: until_phrase
   takes the first match, so «սինուսի» would be found inside «կոսինուսի»; the same for every until_phrase / due of the scene;
5. no answer stands before its stop (EARLY); the pauses; the stops; the length.
"""
import json
import logging
import math
import re
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_euler.hy.json"
SCENE = ROOT / "animations" / "scenes" / "ma_euler_narrated.py"
RATE = 710                                                                   # characters a minute, natural pauses included
STOPS = {"ten_ask": 6, "one_ask": 7, "slip_ask": 8, "double_ask": 8, "task_ask": 8}      # seconds of thinking time
SILENT = {"ten_walk": 1, "breathe": 1, "euler": 1, "double_answer": 1, "task_answer": 1, "closing": 2}   # stated in the plan: seconds without words
RING_GOES, BEAT_GAP = 0.3, 0.35                                              # after every thinking time; after every beat
I, PI = sp.I, sp.pi
p, s, u, v = sp.symbols("p s u v", real=True)
log = logging.getLogger("check_numbers")
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def shown(q, digits):
    return f"{float(q):.{digits}f}".replace(".", ",")


def walk(phi, n):
    """S_1, ..., S_n for z = i*phi as pairs of fractions, and the lengths of the steps: right, up, left, down, right, ..."""
    a = b = Q(0)
    step, points, steps = Q(1), [], []
    for k in range(n):
        a += (step, 0, -step, 0)[k % 4]
        b += (0, step, 0, -step)[k % 4]
        points.append((a, b))
        steps.append(step)
        step = step * phi / (k + 1)
    return points, steps


def dist(q, to=(0, 0)):
    return math.hypot(float(q[0]) - to[0], float(q[1]) - to[1])


def ten():
    pts, steps = walk(Q(10), 60)
    e10 = sp.exp(10)
    check("hook", "e^10 = " + shown(sp.N(e10, 20), 2) + ", more than 22 thousand", e10 > 22000)
    check("line", "the steps for x = 10: 1; 10; 50; 167 (rounded), and they are 10^k/k!",
          [round(float(q)) for q in steps[:4]] == [1, 10, 50, 167] and steps[:3] == [1, 10, 50] and all(q == Q(10**k, math.factorial(k)) for k, q in enumerate(steps)))
    check("line", f"the steps grow up to number 10, number 11 is as long ({shown(steps[9], 2)}), then they get shorter",
          all(a < b for a, b in zip(steps[:9], steps[1:10])) and steps[9] == steps[10] and all(a > b for a, b in zip(steps[10:], steps[11:])) and round(float(steps[9])) == 2756)
    check("line", "the sum of the first 60 steps is e^10 up to 1e-9: the path for 10 ends there, the path for 10i is as long", abs(float(sum(steps)) - math.exp(10)) < 1e-9)
    check("ten_ask", "the terms of the series at 10i have the same lengths, each is the one before times i*10/(k + 1)",
          all(abs((10j) ** k / math.factorial(k)) == abs(complex(*map(float, (a, b)))) or math.isclose(abs((10j) ** k / math.factorial(k)), math.hypot(float(a), float(b)))
              for k, (a, b) in enumerate([pts[0]] + [(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(pts, pts[1:20])]))
          and all(sp.expand((10 * I) ** (k + 1) / sp.factorial(k + 1) - I * sp.Rational(10, k + 1) * (10 * I) ** k / sp.factorial(k)) == 0 for k in range(12)))
    check("ten_walk", "one to the right, ten up, fifty to the left: 1; 1 + 10i; -49 + 10i", pts[:3] == [(1, 0), (1, 10), (-49, 10)])
    d = [dist(q) for q in pts]
    check("ten_walk", f"after the tenth step {d[9]:.2f} away from zero, farther than any other point", round(d[9]) == 2056 and max(d) == d[9] > 2000)
    check("ten_walk", "from there the distance falls at every step until number 26: the path curls inwards", all(a > b for a, b in zip(d[9:25], d[10:26])))
    end = (math.cos(10), math.sin(10))
    check("ten_answer", "the end: after 34 steps less than 0,0001 away from (cos 10; sin 10), distance 1; the rest of the path is shorter than that",
          dist(pts[33], end) < 1e-4 and float(sum(steps[34:])) < 1e-4 and math.isclose(math.hypot(*end), 1))
    check("ten_answer", "build note: all |x|, |y| < 1459; 416 after 16 steps, 7,2 after 22; path covered after 10 steps 10 087; 2000/3,3 = 606",
          all(abs(c) < 1459 for q in pts for c in q) and round(d[15]) == 416 and shown(d[21], 1) == "7,2" and round(float(sum(steps[:10]))) == 10087
          and round(2000 / 3.3) == 606 and shown(1459 / 606, 2) == "2,41")
    check("ten_answer", "build note: S_10 = (1458,94; 1448,27)", (shown(pts[9][0], 2), shown(pts[9][1], 2)) == ("1458,94", "1448,27"))


def turns():
    check("turn", "1*i = i, i*i = -1, -1*i = -i, -i*i = 1", [sp.expand(q * I) for q in (1, I, -1, -I)] == [I, -1, -I, 1])
    check("turn", "i(a + bi) = -b + ai: the same length, at a right angle, to the left (positive orientation)",
          sp.expand(I * (u + v * I)) == -v + u * I and u * -v + v * u == 0 and sp.expand(u * u - v * -v) == u**2 + v**2)
    z = u + I * v
    check("define", "|z^k/k!| = |z|^k/k!, k = 0..5, and the sum of |z|^k/k! is e^|z|: absolute convergence for every z",
          all(sp.expand(z**k * (u - I * v) ** k - (u**2 + v**2) ** k) == 0 for k in range(6))
          and all(math.isclose(sum(r**k / math.factorial(k) for k in range(80)), math.exp(r)) for r in (0.5, 3, 10)))


def one():
    pts, steps = walk(Q(1), 24)
    check("one_ask", "the lengths 1; 1; 1/2; 1/6", steps[:4] == [1, 1, Q(1, 2), Q(1, 6)])
    check("one_answer", "S_4 = (1 - 1/2; 1 - 1/6) = (1/2; 5/6); the wrong way: 1 + 1/6 = 7/6; all lengths added: 8/3",
          pts[3] == (Q(1, 2), Q(5, 6)) and 1 + Q(1, 6) == Q(7, 6) and sum(steps[:4]) == Q(8, 3))
    r2 = pts[3][0] ** 2 + pts[3][1] ** 2
    check("one_answer", f"(1/2)^2 + (5/6)^2 = 34/36 < 1, distance {math.sqrt(r2):.3f}", r2 == Q(34, 36) < 1)
    check("one_answer", "steps 5 and 6: 1/24 to the right, 1/120 up", pts[4] == (pts[3][0] + Q(1, 24), pts[3][1]) and pts[5] == (pts[4][0], pts[4][1] + Q(1, 120)))
    d = [dist(q) for q in pts]
    check("one_answer", f"S_4 and S_5 are inside the circle, S_6 and S_7 outside: {d[5]:.4f}, {d[6]:.4f}", d[3] < d[4] < 1 < d[6] < d[5] and shown(d[5], 4) == "1,0009" and shown(d[6], 4) == "1,0002")
    check("one_answer", "from S_2 on every point is closer to the circle than the one before (up to S_12)", all(abs(a - 1) > abs(b - 1) for a, b in zip(d[1:11], d[2:12])))
    check("one_answer", "the end is (cos 1; sin 1)", dist(pts[-1], (math.cos(1), math.sin(1))) < 1e-12)


def growing():
    k = sp.symbols("k", integer=True, positive=True)
    q = sp.symbols("q", positive=True)
    check("breathe", "every step except the first gets longer with phi: the derivative of phi^k/k! is positive for k >= 1", sp.simplify(sp.diff(q**k / sp.factorial(k), q)).is_positive is True)
    fine = [walk(Q(math.pi * j / 80), 26)[0] for j in range(1, 81)]
    xs, ys = [float(a) for w in fine for a, _ in w], [float(b) for w in fine for _, b in w]
    check("breathe", f"build note: corners for 0 < phi <= pi: x from {min(xs):.2f} to {max(xs):.2f}, y from {min(ys):.2f} to {max(ys):.2f}",
          -3.94 <= min(xs) and max(xs) <= 1 and -2.03 <= min(ys) and max(ys) <= 3.15)
    check("breathe", "after 25 steps the point is within 0,0001 of (cos phi; sin phi) for every phi up to pi",
          all(dist(w[24], (math.cos(math.pi * j / 80), math.sin(math.pi * j / 80))) < 1e-4 for j, w in enumerate(fine, 1)))
    far = max(fine[-1], key=dist)
    check("breathe", f"phi = pi: the farthest corner is S_3 = (1 - pi^2/2; pi), {dist(far):.2f} away; the end is -1",
          fine[-1].index(far) == 2 and math.isclose(float(far[0]), 1 - math.pi**2 / 2) and math.isclose(float(far[1]), math.pi) and sp.exp(I * PI) == -1)
    full = [dist(c) for j in range(81, 161) for c in walk(Q(math.pi * j / 80), 40)[0]]
    check("slip_answer", f"build note: from pi to 2 pi the corners go as far as {max(full):.0f} away", round(max(full)) == 66)


def series():
    cos_part = lambda n: sum((-1) ** j * p ** (2 * j) / sp.factorial(2 * j) for j in range(n))
    sin_part = lambda n: sum((-1) ** j * p ** (2 * j + 1) / sp.factorial(2 * j + 1) for j in range(n))
    total, ok = sp.Integer(0), True
    for n in range(1, 17):
        total = sp.expand(total + (I * p) ** (n - 1) / sp.factorial(n - 1))
        ok &= sp.expand(total - cos_part((n + 1) // 2) - I * sin_part(n // 2)) == 0
    check("split", "S_n = (partial sum of the cosine series) + i (partial sum of the sine series), n = 1..16: nothing is reordered", ok)
    check("split", "these are the Taylor series: 1 - p^2/2! + p^4/4! - ..., p - p^3/3! + p^5/5! - ...",
          sp.expand(sp.series(sp.cos(p), p, 0, 12).removeO() - cos_part(6)) == 0 and sp.expand(sp.series(sp.sin(p), p, 0, 13).removeO() - sin_part(6)) == 0)
    check("split", "for phi = 1 they begin with 1 - 1/2 and 1 - 1/6", cos_part(2).subs(p, 1) == 1 - sp.Rational(1, 2) and sin_part(2).subs(p, 1) == 1 - sp.Rational(1, 6))
    check("euler", "e^(i p) = cos p + i sin p, |e^(i p)| = 1", sp.simplify(sp.exp(I * p).rewrite(sp.cos) - sp.cos(p) - I * sp.sin(p)) == 0 and sp.Abs(sp.exp(I * p)) == 1
          and sp.simplify(sp.cos(p) ** 2 + sp.sin(p) ** 2) == 1)


def period():
    check("slip_answer", "cos 2 pi + i sin 2 pi = 1 = e^0, and 2 pi i is not 0", sp.cos(2 * PI) + I * sp.sin(2 * PI) == 1 == sp.exp(0) and 2 * PI * I != 0)
    k = sp.symbols("k", integer=True)
    check("slip_answer", "e^(i(p + 2 pi k)) = e^(i p); and cos d = 1 on [0; 2 pi) only for d = 0, so equal values mean full turns",
          sp.simplify(sp.cos(p + 2 * PI * k) - sp.cos(p)) == 0 and sp.simplify(sp.sin(p + 2 * PI * k) - sp.sin(p)) == 0
          and sp.solveset(sp.cos(p) - 1, p, sp.Interval.Ropen(0, 2 * PI)) == sp.FiniteSet(0))
    check("slip_answer", "for real x the function e^x increases strictly", sp.diff(sp.exp(p), p).is_positive is True)
    rest = 10 - 2 * PI
    check("slip_answer", f"10 = a full turn + {float(rest):.4f}, a little more than half a turn ({math.degrees(rest):.0f} degrees)", bool(PI < rest) and bool(rest < sp.Rational(5, 4) * PI))


def product():
    z, w = sp.symbols("z w")
    check("multiply", "sum over k of z^k/k! * w^(n-k)/(n-k)! = (z + w)^n/n!, n = 0..9",
          all(sp.expand(sum(z**k / sp.factorial(k) * w ** (n - k) / sp.factorial(n - k) for k in range(n + 1)) - (z + w) ** n / sp.factorial(n)) == 0 for n in range(10)))
    pair = sp.expand((sp.cos(p) + I * sp.sin(p)) * (sp.cos(s) + I * sp.sin(s)))
    check("multiply", "the same with cos and sin: the angles are added", sp.simplify(sp.re(pair) - sp.cos(p + s)) == 0 and sp.simplify(sp.im(pair) - sp.sin(p + s)) == 0)
    check("multiply", "i = e^(i pi/2)", sp.exp(I * PI / 2) == I)
    check("multiply", "the diagonal of degree 2: w^2/2! + z w + z^2/2! = (z + w)^2/2!; the period: e^(2 pi i) = 1, so e^(z + 2 pi i) = e^z",
          sp.expand(w**2 / 2 + z * w + z**2 / 2 - (z + w) ** 2 / 2) == 0 and sp.exp(2 * PI * I) == 1 and sp.simplify(sp.exp(z + 2 * PI * I) - sp.exp(z)) == 0)
    q = sp.Rational(3, 5) + sp.Rational(4, 5) * I
    sq = sp.expand(q**2)
    check("double_ask", "3/5 + 4/5 i is on the circle", sp.Abs(q) == 1 == sp.Rational(3, 5) ** 2 + sp.Rational(4, 5) ** 2)
    check("double_answer", "its square is 9/25 - 16/25 + 2*12/25 i = -7/25 + 24/25 i, again on the circle",
          sq == sp.Rational(9 - 16, 25) + 2 * sp.Rational(12, 25) * I == sp.Rational(-7, 25) + sp.Rational(24, 25) * I and sp.Abs(sq) == 1 and sp.expand((sp.Rational(4, 5) * I) ** 2) == sp.Rational(-16, 25))
    a = math.atan2(4, 3)
    check("double_answer", f"with the angles: {shown(math.degrees(a), 2)} and {shown(math.degrees(2 * a), 2)} degrees",
          math.isclose(math.cos(2 * a), -7 / 25) and math.isclose(math.sin(2 * a), 24 / 25) and (shown(math.degrees(a), 2), shown(math.degrees(2 * a), 2)) == ("53,13", "106,26"))
    check("double_answer", "wrong answers: 2p = 6/5 + 8/5 i has the distance 2; without the minus 1 + 24/25 i; each coordinate squared 9/25 + 16/25 i: none is on the circle",
          sp.expand(2 * q) == sp.Rational(6, 5) + sp.Rational(8, 5) * I and sp.Abs(2 * q) == 2 and sp.Abs(1 + sp.Rational(24, 25) * I) != 1 and sp.Abs(sp.Rational(9, 25) + sp.Rational(16, 25) * I) != 1)
    sq = sp.expand((sp.cos(p) + I * sp.sin(p)) ** 2)
    check("double_answer", "with letters: cos 2p = cos^2 p - sin^2 p, sin 2p = 2 sin p cos p",
          sp.expand(sq - (sp.cos(p) ** 2 - sp.sin(p) ** 2 + 2 * I * sp.sin(p) * sp.cos(p))) == 0 and sp.simplify(sp.cos(p) ** 2 - sp.sin(p) ** 2 - sp.cos(2 * p)) == 0
          and sp.simplify(2 * sp.sin(p) * sp.cos(p) - sp.sin(2 * p)) == 0)


def task():
    z = 1 + I
    check("task_answer", "1 + i: distance root of 2, angle pi/4", sp.Abs(z) == sp.sqrt(2) and sp.arg(z) == PI / 4)
    check("task_answer", "(1 + i)^10 = 32 i, multiplied out; (root of 2)^10 = 2^5 = 32; 10*45 = 450 = 360 + 90", sp.expand(z**10) == 32 * I and sp.sqrt(2) ** 10 == 2**5 == 32 and 10 * 45 == 450 == 360 + 90)
    check("task_answer", "the powers in the picture", [sp.expand(z**k) for k in range(1, 11)] == [z, 2 * I, -2 + 2 * I, -4, -4 - 4 * I, -8 * I, 8 - 8 * I, 16, 16 + 16 * I, 32 * I])
    check("task_answer", "wrong: 1^10 + i^10 = 1 - 1 = 0; 2^10 = 1024; and the other right way (2i)^5 = 32i", 1 + I**10 == 0 and I**10 == -1 and 2**10 == 1024 and sp.expand((2 * I) ** 5) == 32 * I)
    r1, r2 = sp.symbols("r1 r2", positive=True)
    check("polar", "r1 e^(ip) r2 e^(is) = r1 r2 e^(i(p + s))", sp.simplify(r1 * sp.exp(I * p) * r2 * sp.exp(I * s) - r1 * r2 * sp.exp(I * (p + s))) == 0)
    check("takeaway", "(r e^(ip))^n = r^n e^(inp), n = 1..8", all(sp.simplify((r1 * sp.exp(I * p)) ** n - r1**n * sp.exp(I * n * p)) == 0 for n in range(1, 9)))


# formulas in backticks each beat may show in the last column (one per item, spaces removed); each is the subject of a check above or a question
FORMULAS = {
    "hook": ["e^{10}≈22026,47", "e^{10i}=?", "i^2=-1"],
    "line": ["e^x=1+x+x^2/2!+x^3/3!+...", "x∈R", "10^k/k!", "≈2756", "≈22026,47", "S_n→e^{10}"],
    "define": ["|z^k/k!|=|z|^k/k!", "e^{|z|}", "e^z=1+z+z^2/2!+z^3/3!+...", "z∈C"],
    "turn": ["1·i=i", "i·i=-1", "-1·i=-i", "-i·i=1", "i·(a+bi)=-b+ai", "(a;b)=a+bi", "|i·z|=|z|"],
    "ten_ask": ["|(10i)^k/k!|=10^k/k!", "(10i)^{k+1}/(k+1)!=i·10/(k+1)·(10i)^k/k!"],
    "ten_walk": ["|S_{10}|≈2056", "|z|=1"],
    "ten_answer": ["≈22026,47", "1"],
    "one_ask": ["e^i=1+i+i^2/2!+i^3/3!+...", "1;1;1/2;1/6", "S_4=(?;?)"],
    "one_answer": ["1-1/2=1/2", "1-1/6=5/6", "1+1/6=7/6", "(1/2)^2+(5/6)^2=34/36<1", "|S_6|≈1,0009", "S_n→(cos1;sin1)≈(0,540;0,841)"],
    "breathe": ["e^{iφ}", "φ>0", "φ^k/k!", "φ=π", "≈5,04", "-1"],
    "split": ["1-1/2", "1-1/6", "S_n=A_n+iB_n", "A_n=1-φ^2/2!+φ^4/4!-...", "A_n→cosφ", "B_n=φ-φ^3/3!+φ^5/5!-...", "B_n→sinφ"],
    "euler": ["S_n→cosφ+isinφ", "e^{iφ}=cosφ+isinφ", "φ∈R", "cos^2φ+sin^2φ=1", "|e^{iφ}|=1", "π=180°"],
    "slip_ask": ["e^{iφ}=cosφ+isinφ", "e^{2πi}=1", "e^0=1", "e^{2πi}=e^0"],
    "slip_answer": ["2πi≠0", "cos2π+isin2π=1", "x,y∈R", "e^x=e^y⇒x=y", "e^{iφ}=e^{iψ}⇔φ-ψ=2πk", "φ,ψ∈R", "k∈Z", "10-2π≈3,72", "e^{10i}≈-0,839-0,544i"],
    "multiply": ["e^z·e^w=e^{z+w}", "z,w∈C", "w^2/2!+z·w+z^2/2!=(z+w)^2/2!", "Σ_{n≥0}(z+w)^n/n!=e^{z+w}", "e^{z+2πi}=e^z·e^{2πi}=e^z", "e^{iφ}·e^{iψ}=e^{i(φ+ψ)}", "i=e^{iπ/2}"],
    "double_ask": ["p=3/5+4/5·i", "(3/5)^2+(4/5)^2=1", "p=e^{iφ}", "e^{i·2φ}=(?;?)", "e^{iφ}·e^{iψ}=e^{i(φ+ψ)}"],
    "double_answer": ["e^{iφ}·e^{iφ}=e^{i·2φ}", "p^2=9/25-16/25+2·12/25·i=-7/25+24/25·i", "(4/5·i)^2=-16/25", "(cosφ+isinφ)^2=cos^2φ-sin^2φ+2isinφcosφ",
                      "cos2φ=cos^2φ-sin^2φ", "sin2φ=2sinφcosφ", "2p=6/5+8/5·i"],
    "polar": ["2p=2·e^{iφ}", "z=r·e^{iφ}", "r=|z|>0", "z_1,z_2≠0", "z_1z_2=r_1r_2·e^{i(φ_1+φ_2)}"],
    "task_ask": ["1+i", "r=?", "φ=?", "(1+i)^{10}=?"],
    "task_answer": ["(1+i)^{10}=32i", "r=√(1^2+1^2)=√2", "φ=45°=π/4", "(r·e^{iφ})^n=r^n·e^{inφ}", "(√2)^{10}=2^5=32", "10·45°=450°=360°+90°", "32", "1^{10}+i^{10}=1-1=0"],
    "closing": ["i^i=?", "e^w=i", "i^i=e^{iw}"],
}
# decimals of each beat as they are shown, all rounded: value and digits after the comma
DECIMALS = {
    "hook": {"22026,47": math.exp(10)},
    "line": {"22026,47": math.exp(10)},
    "ten_answer": {"22026,47": math.exp(10)},
    "one_answer": {"0,540": math.cos(1), "0,841": math.sin(1), "1,0009": dist(walk(Q(1), 6)[0][5])},
    "breathe": {"5,04": math.hypot(1 - math.pi**2 / 2, math.pi)},
    "slip_answer": {"3,72": 10 - 2 * math.pi, "0,839": -math.cos(10), "0,544": -math.sin(10)},
}
PLACES = {"breathe": {"2,3", "0,7"}}                                               # where a motion turns round, not a result
# numbers the voice says in words: (beat, words, number said, exact value, "=" exactly equal, "~" nearest at this size, ">" more than)
SPOKEN = [
    ("hook", "մեծ է քսաներկու հազարից", 22000, math.exp(10), ">"),
    ("line", "մեկ, տասը, հիսուն", 50, Q(10**2, 2), "="),
    ("turn", "իննսուն աստիճանով", 90, sp.arg(I) * 180 / PI, "="),
    ("ten_walk", "Տասներորդ քայլից հետո զրոյից հեռու ենք ավելի քան երկու հազարով", 2000, dist(walk(Q(10), 10)[0][-1]), ">"),
    ("ten_answer", "Ճանապարհը քսաներկու հազարից երկար է", 22000, float(sum(walk(Q(10), 60)[1])), ">"),
    ("ten_answer", "վերջը զրոյից մեկ հեռավորության վրա է", 1, sp.Abs(sp.exp(10 * I)), "="),
    ("one_ask", "մեկ, մեկ, մեկ երկրորդ, մեկ վեցերորդ", Q(1, 6), Q(1, math.factorial(3)), "="),
    ("one_answer", "մնում է մեկ երկրորդ", Q(1, 2), walk(Q(1), 4)[0][-1][0], "="),
    ("one_answer", "մնում է հինգ վեցերորդ", Q(5, 6), walk(Q(1), 4)[0][-1][1], "="),
    ("one_answer", "Ով ստացավ յոթ վեցերորդ", Q(7, 6), 1 + Q(1, 6), "="),
    ("breathe", "մոտ հինգ միավոր հեռու", 5, math.hypot(1 - math.pi**2 / 2, math.pi), "~"),
    ("double_ask", "երեք հինգերորդ և չորս հինգերորդ", 1, Q(3, 5) ** 2 + Q(4, 5) ** 2, "="),
    ("double_answer", "մինուս յոթ քսանհինգերորդ", Q(-7, 25), Q(3, 5) ** 2 - Q(4, 5) ** 2, "="),
    ("double_answer", "քսանչորս քսանհինգերորդ", Q(24, 25), 2 * Q(3, 5) * Q(4, 5), "="),
    ("polar", "հեռավորությունը զրոյից դառնում է երկու", 2, sp.Abs(sp.Rational(6, 5) + sp.Rational(8, 5) * I), "="),
    ("task_answer", "պատասխանը երեսուներկու ի է", 32, sp.im(sp.expand((1 + I) ** 10)), "="),
    ("task_answer", "Հեռավորությունն արմատ երկու է", 2, sp.Abs(1 + I) ** 2, "="),
    ("task_answer", "քառասունհինգ աստիճան", 45, sp.arg(1 + I) * 180 / PI, "="),
    ("task_answer", "մեկ լրիվ պտույտ և իննսուն աստիճան", 90, 10 * 45 - 360, "="),
]
# what gives an answer away: must not stand in the beats before the answer, neither in the formulas nor in the voice
EARLY = {
    "ten_walk": (["|z|=1", "cosφ", "|e^{iφ}|=1"], ["շրջանագ", "կոսինուս"]),
    "one_answer": (["1-1/2", "5/6", "34/36"], ["հինգ վեցերորդ"]),
    "slip_answer": (["2πk", "2πi=0", "2πi≠0", "cos2π"], ["պարբերական", "լրիվ պտույտ", "կրկնվում"]),
    "double_answer": (["p^2", "-7/25", "cos2φ", "e^{iφ}·e^{iφ}"], ["ինքն իրենով", "կրկնակի", "կրկնապատկ"]),
    "task_answer": (["32", "√2", "45°", "π/4"], ["երեսուներկու", "քառասունհինգ", "արմատ"]),
}


def beats():
    """(key, English, on screen, numbers) of every row of the beats table; a pipe inside a formula is written \\|."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip().replace("\0", "|") for q in line.replace("\\|", "\0").split("|")]
        # the bars of a formula come back after the split, so a row has exactly four cells and two empty ends
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def formulas(cell):
    return {re.sub(r"\s", "", q) for q in re.findall(r"`([^`]+)`", cell)}


def plan_numbers(rows):
    dec = r"(?<![\w,])\d+,\d+(?![\d,])(?! s\b)"
    for beat, _, screen, numbers in rows:
        ticks, want = formulas(numbers), set(FORMULAS.get(beat, []))
        check(beat, f"last column, formulas: {len(ticks)}" + (f", differing: {sorted(ticks ^ want)}" if ticks != want else ""), ticks == want)
        missing = ticks - formulas(screen)
        check(beat, f"every formula of the last column is on the screen{': missing ' + str(sorted(missing)) if missing else ''}", not missing)
        listed = DECIMALS.get(beat, {})
        found = {q for t in ticks for q in re.findall(dec, t)}
        check(beat, f"last column, decimals: {len(found)}", found == set(listed) and all(shown(val, len(q.split(',')[1])) == q for q, val in listed.items()))
        check(beat, "every rounded number carries ≈", not [t for t in ticks if re.search(dec, t) and "≈" not in t])
        extra = set(re.findall(dec, re.sub(r"(?<=\d) (?=\d{3}\b)", "", screen))) - set(listed) - PLACES.get(beat, set())
        check(beat, f"decimals in the screen column are the same ones{': ' + str(sorted(extra)) if extra else ''}", not extra)


def spoken_numbers(text):
    for beat, words, said, val, how in SPOKEN:
        ok = {"=": lambda: sp.simplify(sp.sympify(val) - sp.sympify(said)) == 0, "~": lambda: round(float(val)) == said, ">": lambda: float(val) > said}[how]()
        check(beat, f"the voice says {said} ({how}): «{words}»", bool(ok) and words in text[beat])
    check("narration", "no Latin letters and no digits in the text", not re.search(r"[A-Za-z0-9]", "".join(text.values())))


def early(rows, text):
    order = list(text)
    screen = {key: formulas(shows) for key, _, shows, _ in rows}
    for answer, (marks, words) in EARLY.items():
        before = order[: order.index(answer)]
        seen = [(b, m) for b in before for m in marks for t in screen[b] if m in t] + [(b, w) for b in before for w in words if w in text[b].lower()]
        check(answer, f"not on the screen and not in the voice before it{': ' + str(seen) if seen else ''}", not seen)
        check(answer, "and it is there afterwards (the search words are not stale)", any(m in t for m in marks for b in order[order.index(answer):] for t in screen[b])
              and any(w in text[b].lower() for w in words for b in order[order.index(answer):]))


def check_first(beat, phrase, text, meant):
    """until_phrase and due take the first match: it has to be the meant place and the beginning of a word."""
    i = text.find(phrase)
    if i >= 0 and i != meant:
        check(beat, f"anchor «{phrase}» is found first at character {i}, but character {meant} is meant", False)
    if i > 0 and text[i - 1].isalpha():
        check(beat, f"anchor «{phrase}» is found inside the word «{re.search(r'[^ ]*$', text[:i])[0]}{phrase.split()[0]}»", False)


def scene_anchors(text):
    """The same for the phrases of the scene, in the order of the code; `due` looks ahead, so only until_phrase has to go forward."""
    if not SCENE.exists():
        log.info("no scene yet")
        return
    code = SCENE.read_text(encoding="utf-8")
    n = 0
    for m in re.finditer(r"^    def b_(\w+)\(self\):\n(.*?)(?=^    def |^class |\Z)", code, re.M | re.S):
        beat, at = m[1], -1
        for call, phrase in re.findall(r'\b(until_phrase|due|run_to)\("([^"]+)"', m[2]):
            n += 1
            i = text[beat].find(phrase)
            if i < 0:
                check(beat, f"phrase of the scene missing in the narration: «{phrase}»", False)
                continue
            later = text[beat].find(phrase, max(at, 0)) if call != "due" else i
            check_first(beat, phrase, text[beat], later if later >= 0 else i)
            if call != "due":
                if i < at:
                    check(beat, f"«{phrase}» stands before the phrase the scene has already waited for", False)
                at = i
    check("scene", f"{n} phrases of the scene: each is found at the meant place first, at the beginning of a word", n > 90)


def anchors(rows, text):
    check("plan", f"the {len(rows)} beats of PLAN.md are the beats of the narration, in the same order", [r[0] for r in rows] == list(text))
    pairs = 0
    for beat, english, screen, _ in rows:
        at_en = at_hy = -1
        for en, hy in re.findall(r'"([^"]+)" \[([^\]]+)\]', screen):
            pairs += 1
            i, j = english.find(en, at_en + 1), text.get(beat, "").find(hy, at_hy + 1)
            check_first(beat, hy, text.get(beat, ""), j)
            if i < 0 or j < 0:
                check(beat, f'anchor "{en}" [{hy}]{" missing or out of order in the English" if i < 0 else ""}'
                            f'{" missing or out of order in the Armenian" if j < 0 else ""}', False)
            at_en, at_hy = max(at_en, i), max(at_hy, j)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)
    seconds = {beat: [float(q.replace(",", ".")) for q in re.findall(r"(?:Then|Held) (\d+(?:,\d+)?) s\b", screen)] for beat, _, screen, _ in rows}
    check("plan", "the seconds without words in the plan are the ones that are counted", {k: q for k, q in seconds.items() if q} == {k: [q] for k, q in SILENT.items()})


def pauses(rows, text):
    """The sign comes with the words, the ring after the last syllable, the thinking time is the same everywhere."""
    asks = [k for k, t in text.items() if "Դադար տվեք" in t]
    check("stops", f"the {len(asks)} beats that say «Դադար տվեք» are the stops of the plan (at least four)", asks == list(STOPS) and len(asks) >= 4)
    table = {k: float(q) for k, q in re.findall(r"^\| \d \| `(\w+)` \|.*\| (\d+) s \|$", PLAN.read_text(encoding="utf-8"), re.M)}
    check("stops", f"the pauses in the table of the stops: {table}", table == STOPS)
    for beat, english, screen, _ in rows:
        if beat not in STOPS:
            continue
        ok = 'At "Pause the video" [Դադար տվեք] the pause sign, then ' + f"{STOPS[beat]} s of thinking time" in screen.split("<br>")[-1]
        check(beat, "the sign comes with «Դադար տվեք», the full thinking time after it, nothing else on the screen later", ok)
        check(beat, "the words of the pause are the last sentence in both languages, so the ring starts after the last syllable",
              re.split(r"[.?] ", english)[-1].startswith("Pause the video") and text[beat].split("։ ")[-1].startswith("Դադար տվեք"))
    check("stops", "5 to 8 s each", all(5 <= q <= 8 for q in STOPS.values()))
    if SCENE.exists():
        scene = SCENE.read_text(encoding="utf-8")
        think = {k: int(q) for k, q in re.findall(r'"(\w+)": (\d+)', re.search(r"^THINK = \{(.*?)\}", scene, re.M)[1])}
        check("stops", f"the scene gives the same thinking times: {think}", think == STOPS)
        check("stops", "every stop of the scene ends with the sign, then the ring (self.think)", all(
            re.search(rf'def b_{k}\(.*?until_phrase\("Դադար տվեք"\)\s+stop = self\.stop_sign\(.*?self\.think\(THINK\["{k}"\]\)', scene, re.S) for k in STOPS))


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
    plan = PLAN.read_text(encoding="utf-8")
    told = dict(re.findall(r"^\| \d \| `(\w+)` \| (\d+) s", plan, re.M))
    check("stops", f"the seconds in the table of the stops are these: {told}", {k: int(q) for k, q in told.items()} == {k: round(q) for k, q in since.items()})
    size = sum(map(len, text.values()))
    mmss = lambda q: f"{int(round(q)) // 60}:{int(round(q)) % 60:02d}"
    voice = size / RATE * 60
    slow = size / (540 - (t - voice)) * 60
    line = (f"{len(text)} beats, {size} Armenian characters: {mmss(voice)} of voice at {RATE} characters a minute, "
            f"{mmss(voice + sum(STOPS.values()))} with the {sum(STOPS.values())} s of thinking time, {mmss(t)} with everything")
    limit = f"9:00 is passed below {slow:.0f} characters a minute"
    log.info(f"{line}; {limit}")
    plan = re.sub(r"[\s*]+", " ", plan)
    check("length", "the plan states this length and this limit", line in plan and limit in plan)
    check("length", "16 to 22 beats, 8:30 to 8:50 with all pauses", 16 <= len(text) <= 22 and 510 <= t <= 530)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    rows = beats()
    for part in (ten, turns, one, growing, series, period, product, task):
        part()
    plan_numbers(rows)
    spoken_numbers(text)
    early(rows, text)
    anchors(rows, text)
    scene_anchors(text)
    pauses(rows, text)
    length(text)
    for beat, what in fails:
        log.error(f"FAILED [{beat}] {what}")
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
