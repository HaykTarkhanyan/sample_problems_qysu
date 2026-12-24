"""The numbers, anchors, stops and length of the Newton-Leibniz video, beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/newton_leibniz/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here, `show()` registers the string a screen may carry. Exact with
     fractions wherever the function allows it; areas under the sine, the cosine and the general graph by Simpson's rule;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages, the stops and that nothing said
     before them answers them, the big moves, the length at 710 characters a minute with every pause, hold and beat gap.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from math import cos, pi, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_newton_leibniz.hy.json"
KEY = "ma_newton_leibniz"
RATE = 710                                                  # characters a minute
PAUSE = {"predict_ask": 7, "strip_ask": 8, "jump_ask": 6, "arch_ask": 7, "slip_ask": 8, "task_ask": 8}
HOLD = {"sweep": 1.5, "formula": 1, "task_answer": 2, "closing": 2}  # silence after the voice, for the picture alone
PAD = 0.35                                                  # NarratedScene.PAD, after every beat
fails, done, shown = [], [0], {}


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    print(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def show(beat, item, ok=True):
    """The string may stand on the screen in this beat, and it is true."""
    shown.setdefault(beat, set()).add(item)
    check(beat, f"screen: {item}", bool(ok))


def near(a, b, eps=1e-9):
    return abs(a - b) < eps


def dec(v, digits):
    """Decimal comma, rounded half up."""
    q = int(F(v) * 10**digits + F(1, 2))
    return f"{q // 10**digits},{q % 10**digits:0{digits}d}"


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * k + 1) * h) for k in range(n // 2)) + 2 * sum(f(a + 2 * k * h) for k in range(1, n // 2)))


def slope(g, x, h=1e-5):
    return (g(x + h) - g(x - h)) / (2 * h)


# ---- exact areas
def cube3(x):
    """The area under t² from 0 to x."""
    return F(x) ** 3 / 3


def steps(x):
    """The area from 0 to x under 1 on [0, 1), 3 on [1, 2]."""
    x = F(x)
    return x if x <= 1 else 1 + 3 * (x - 1)


CORNERS = [(F(0), F(0)), (F(1), F(2)), (F(2), F(0)), (F(3), F(-1)), (F(4), F(0))]


def flow(t):
    for (a, u), (b, v) in zip(CORNERS, CORNERS[1:]):
        if a <= t <= b:
            return u + (v - u) * (t - a) / (b - a)
    raise ValueError(t)


def flow_area(x):
    """Trapezoids between the corners: exact, the graph is made of straight pieces."""
    p = [a for a, _ in CORNERS if a < x] + [F(x)]
    return sum((flow(u) + flow(v)) / 2 * (v - u) for u, v in zip(p, p[1:]))


def wavy(t):
    return 1 + .8 * sin(1.5 * t)


def wavy_area(x):
    return x + 8 / 15 * (1 - cos(1.5 * x))


def sweep():
    show("hook", "y = t²")
    show("rule", "f(t) = cos t")
    show("rule", "F(x) = ∫_0^x f(t) dt", all(near(simpson(cos, 0, x), sin(x)) for x in (.5, 1, 2, 4, 6)))
    show("rule", "0 ≤ x ≤ 2π")
    show("rule", "F(0) = 0", sin(0) == 0)
    grid = [2 * pi * k / 400 for k in range(401)]
    top = max(grid, key=sin)
    show("predict_ask", "x = 0")
    show("predict_ask", "x = π/2", near(top, pi / 2))
    show("predict_ask", "x = 2π")
    check("predict_ask", "the largest value is at one place only, a and c give 0", sum(near(sin(x), 1) for x in grid) == 1
          and near(simpson(cos, 0, 2 * pi), 0))
    for beat, item, x, v in (("sweep", "F(π) = 0", pi, 0), ("sweep", "F(2π) = 0", 2 * pi, 0),
                             ("harvest", "F(π/2) = 1", pi / 2, 1), ("harvest", "F(3π/2) = -1", 3 * pi / 2, -1)):
        show(beat, item, near(simpson(cos, 0, x), v))
    check("sweep", "the ORANGE half up to π is the mirror image of the BLUE one", all(near(cos(pi / 2 + u), -cos(pi / 2 - u)) for u in (.2, .7, 1.3)))
    check("sweep", "the last growth takes back exactly the loss below zero, nothing after π/2 is higher",
          all(sin(x) < 1 for x in grid if x > 1.6) and near(simpson(cos, 3 * pi / 2, 2 * pi), -sin(3 * pi / 2)))
    q = [simpson(cos, k * pi / 2, (k + 1) * pi / 2) for k in range(4)]
    check("sweep", "up, down, down, up by exactly 1 in the four quarters", all(near(a, b) for a, b in zip(q, (1, -1, -1, 1))))
    check("sweep", "in the first quarter the growth slows down", all(cos(a) > cos(b) for a, b in zip(grid[:100], grid[1:101])))
    show("read", f"cos(π/6) ≈ {dec(cos(pi / 6), 2)}", dec(cos(pi / 6), 2) == "0,87")
    show("read", "cos(π/2) = 0", near(cos(pi / 2), 0))
    show("read", "cos π = -1", near(cos(pi), -1))
    check("read", "the tangents below have these slopes", all(near(slope(sin, x), cos(x), 1e-8) for x in (pi / 6, pi / 2, pi)))


def strip():
    show("strip_ask", "f(t) = t²")
    show("strip_ask", "x = 1")
    show("strip_ask", "h = 0,1")
    show("strip_ask", "? < (F(1,1) - F(1))/0,1 < ?")
    ratio = lambda h: (cube3(1 + h) - cube3(1)) / h
    h = F(1, 10)
    show("strip_answer", "1 · 0,1 / 0,1 = 1", 1 * h / h == 1)
    show("strip_answer", "1,21 · 0,1 / 0,1 = 1,21", F(121, 100) * h / h == F(121, 100))
    show("strip_answer", "1,1² = 1,21", F(11, 10) ** 2 == F(121, 100))
    show("strip_answer", "1 < (F(1,1) - F(1))/0,1 < 1,21", 1 < ratio(h) < F(121, 100))
    show("strip_answer", "1 · 0,1 = 0,1", 1 * h == F(1, 10))
    show("strip_answer", "1,21 · 0,1 = 0,121", F(121, 100) * h == F(121, 1000))
    check("strip_answer", f"not shown: the quotient is about {dec(ratio(h), 4)}, with h = 0,01 about {dec(ratio(F(1, 100)), 4)}",
          (dec(ratio(h), 4), dec(ratio(F(1, 100)), 4)) == ("1,1033", "1,0100"))
    show("thinner", "h = 0,01")
    show("thinner", "1 < (F(1,01) - F(1))/0,01 < 1,0201", F(101, 100) ** 2 == F(10201, 10000) and 1 < ratio(F(1, 100)) < F(10201, 10000))
    show("thinner", f"1,0201 ≈ {dec(F(10201, 10000), 2)}", dec(F(10201, 10000), 2) == "1,02")
    show("thinner", "(1+h)² ≤ (F(1+h) - F(1))/h ≤ 1, -1 < h < 0", all((1 - k) ** 2 <= ratio(-k) <= 1 for k in (F(j, 100) for j in range(1, 100))))
    show("thinner", "F'(1) = lim (F(1+h) - F(1))/h = 1 = f(1)", all(abs(ratio(s * F(1, 10**k)) - 1) < F(2, 10**k) for k in range(1, 9) for s in (1, -1)))

    for item in ("m_h = inf f on I_h", "M_h = sup f on I_h"):
        show("theorem", item)
    x, ok, close = 1.6, True, []
    for k in (.6, .1, .01, .001):
        for d in (k, -k):
            pts = [wavy(x + d * j / 500) for j in range(501)]
            q = (wavy_area(x + d) - wavy_area(x)) / d
            ok &= min(pts) <= q <= max(pts)
            close.append((k, max(abs(min(pts) - wavy(x)), abs(max(pts) - wavy(x)))))
    show("theorem", "m_h ≤ (F(x+h) - F(x))/h ≤ M_h", ok)
    show("theorem", "m_h → f(x), M_h → f(x), h → 0", all(e < 1.3 * k for k, e in close))
    show("theorem", "F'(x) = f(x), a < x < b", all(near(slope(wavy_area, x), wavy(x), 1e-8) for x in (.5, 1.6, 2.2, 3.5)))
    show("theorem", "F(x) = ∫_a^x f(t) dt", all(near(simpson(wavy, 0, x), wavy_area(x)) for x in (1, 1.6, 3)))
    show("theorem", "F(x+h) - F(x) = ∫_x^{x+h} f(t) dt", all(near(wavy_area(x + d) - wavy_area(x), simpson(wavy, x, x + d)) for d in (.6, .1, -.6, -.1)))
    show("theorem", "h ≠ 0, x + h ∈ [a, b]")
    show("theorem", "h < 0: (-∫_{x+h}^x f)/(-abs(h)) = 1/abs(h) · ∫_{x+h}^x f",
         all(near((wavy_area(x + d) - wavy_area(x)) / d, simpson(wavy, x + d, x) / abs(d)) for d in (-.6, -.1)))
    check("theorem", "the drawn strip: f falls from 1,54 to 0,87, so the RED piece is large", (dec(wavy(1.6), 2), dec(wavy(2.2), 2)) == ("1,54", "0,87")
          and all(wavy(1.6 + .006 * j) > wavy(1.606 + .006 * j) for j in range(100)))
    check("theorem", "x + (8/15)(1 - cos(1,5x)) is the area under the general graph", all(near(simpson(wavy, 0, b), wavy_area(b)) for b in (1, 2.5, 4)))


def jump():
    show("jump_ask", "f(t) = 1, 0 ≤ t < 1")
    show("jump_ask", "f(t) = 3, 1 ≤ t ≤ 2")
    hs = [F(1, k) for k in range(1, 200)]
    show("jump_answer", "abs(F(1+h) - F(1)) ≤ 3 · abs(h)", all(abs(steps(1 + s * h) - steps(1)) <= 3 * h for h in hs for s in (1, -1)))
    grid = [F(k, 50) for k in range(101)]
    show("jump_answer", "abs(F(x+h) - F(x)) ≤ K · abs(h)", all(abs(steps(u) - steps(v)) <= 3 * abs(u - v) for u in grid for v in grid))
    show("jump_answer", "K = sup abs(f) on [a, b]", max(1, 3) == 3)
    check("jump_answer", "the lower graph: x up to 1, then 3x - 2", all(steps(x) == (x if x <= 1 else 3 * x - 2) for x in grid))
    show("jump_answer", "F'_-(1) = 1", all((steps(1 - h) - steps(1)) / -h == 1 for h in hs))
    show("jump_answer", "F'_+(1) = 3", all((steps(1 + h) - steps(1)) / h == 3 for h in hs))
    show("jump_answer", "F'(x) = f(x)", all((steps(x + e) - steps(x - e)) / (2 * e) == (1 if x < 1 else 3) for e in [F(1, 1000)] for x in grid[1:-1] if x != 1))


def formula():
    show("constant", "F'(x) = f(x), a < x < b")
    show("constant", "F'_+(a) = f(a), F'_-(b) = f(b)", near(wavy_area(1e-6) / 1e-6, wavy(0), 1e-5) and near((wavy_area(4) - wavy_area(4 - 1e-6)) / 1e-6, wavy(4), 1e-5))
    other = lambda x: wavy_area(x) + 1.3
    show("constant", "D = Φ - F, D' = f - f = 0", all(near(slope(other, x) - slope(wavy_area, x), 0, 1e-8) for x in (.3, 1, 2, 3.7)))
    show("constant", "D(v) - D(u) = D'(ξ)(v - u) = 0", near((other(3.25) - wavy_area(3.25)) - (other(1.95) - wavy_area(1.95)), 0))
    show("constant", "u < ξ < v")
    show("constant", "Φ(x) = F(x) + C", all(near(other(x) - wavy_area(x), other(0)) for x in (0, .3, 1, 2, 4)))
    show("formula", "F(a) = 0", wavy_area(0) == 0)
    show("formula", "Φ(a) = C", other(0) == 1.3)
    show("formula", "Φ(b) = F(b) + C", near(other(4), wavy_area(4) + 1.3))
    show("formula", "∫_a^b f(t) dt = Φ(b) - Φ(a)", near(simpson(wavy, 0, 4), other(4) - other(0)))
    check("formula", "Φ is an antiderivative of f", all(near(slope(other, x), wavy(x), 1e-8) for x in (.3, 1, 2, 3.7)))

    show("harvest", "(t³/3)' = t²", all((cube3(x + e) - cube3(x - e)) / (2 * e) - F(x) ** 2 == e * e / 3 for x in (0, 1, 2) for e in (F(1, 10), F(1, 1000))))
    show("harvest", "F(x) = x³/3 - 0 = x³/3", all(near(simpson(lambda t: t * t, 0, x), float(cube3(x) - cube3(0))) for x in (F(1, 2), 1, F(5, 4))))
    show("harvest", "F(1) = 1/3", cube3(1) - cube3(0) == F(1, 3))
    show("harvest", "(sin t)' = cos t", all(near(slope(sin, x), cos(x), 1e-8) for x in (0, 1, 2, 5)))
    show("harvest", "F(x) = sin x - sin 0 = sin x", all(near(simpson(cos, 0, x), sin(x) - sin(0)) for x in (.7, 2, 4, 6)))

    show("arch_ask", "∫_0^π sin t dt = ?")
    show("arch_ask", "(-cos t)' = sin t", all(near(slope(lambda t: -cos(t), x), sin(x), 1e-8) for x in (0, 1, 2, 3)))
    show("arch_ask", "cos 0 = 1", cos(0) == 1)
    show("arch_ask", "cos π = -1", near(cos(pi), -1))
    show("arch_ask", "∫_a^b f(t) dt = Φ(b) - Φ(a)")
    show("arch_answer", "-cos π - (-cos 0) = 1 - (-1) = 2", near(-cos(pi) - (-cos(0)), 2) and 1 - (-1) == 2 and near(simpson(sin, 0, pi), 2))
    show("arch_answer", "1 - 1 = 0", near(-cos(pi) - cos(0), 0))
    show("arch_answer", "2 > 0")
    check("arch_answer", "the arch is above the axis", all(sin(pi * k / 100) > 0 for k in range(1, 100)))


def slip():
    show("slip_ask", "1/t² > 0", all(F(1) / F(k, 7) ** 2 > 0 for k in range(-7, 8) if k))
    phi = lambda t: -1 / F(t)
    show("slip_ask", "(-1/t)' = 1/t²", all((phi(t + e) - phi(t - e)) / (2 * e) - 1 / F(t) ** 2 == e * e / (F(t) ** 2 * (F(t) ** 2 - e * e))
                                            for t in (-1, F(-1, 2), F(1, 2), 1) for e in (F(1, 100), F(1, 10**6))))
    show("slip_ask", "-1/1 - (-1/(-1)) = -1 - 1 = -2", phi(1) - phi(-1) == -1 - 1 == -2)
    show("slip_ask", "∫_{-1}^1 dt/t² = [-1/t]_{-1}^1 = -2", phi(1) - phi(-1) == -2)
    show("slip_ask", "∫_{-1}^1 dt/t² = [-1/t]_{-1}^1")
    show("slip_answer", "t ≠ 0")
    show("slip_answer", "∫_{-1}^1 dt/t²")
    show("slip_answer", "-1/t", all(phi(F(-1, 10**k)) == 10**k and phi(F(1, 10**k)) == -10**k for k in range(9)))
    show("slip_answer", "-2", phi(1) - phi(-1) == -2)
    show("slip_answer", "0 ∈ [-1, 1]", -1 <= 0 <= 1)
    check("slip_answer", "1/t² is not bounded near 0", all(1 / F(1, 10**k) ** 2 == 10 ** (2 * k) for k in range(9)))


def task():
    grid = [F(k, 60) for k in range(241)]
    level = {x: 3 + flow_area(x) for x in grid}
    show("task_ask", "V(0) = 3", level[F(0)] == 3)
    show("task_ask", "0 ≤ t ≤ 4", (CORNERS[0][0], CORNERS[-1][0]) == (0, 4))
    show("task_ask", "2", max(flow(t) for t in grid) == flow(F(1)) == 2)
    show("task_ask", "-1", min(flow(t) for t in grid) == flow(F(3)) == -1)
    show("task_answer", "1/2 · 2 · 2 = 2", F(1, 2) * 2 * 2 == flow_area(2) == 2)
    show("task_answer", "3 + 2 = 5", max(level.values()) == level[F(2)] == 5 and sum(v == 5 for v in level.values()) == 1)
    show("task_answer", "1/2 · 2 · 1 = 1", F(1, 2) * 2 * 1 == flow_area(2) - flow_area(4) == 1)
    show("task_answer", "5 - 1 = 4", level[F(4)] == 4)
    show("task_answer", "3 + 2 + 1 = 6", 3 + 2 + 1 == 6)
    show("task_answer", "V(x) = V(0) + ∫_0^x f(t) dt")
    check("task_answer", "the table of the curves: 3, 4, 5, 4,5, 4", [level[F(k)] for k in range(5)] == [3, 4, 5, F(9, 2), 4])
    show("takeaway", "F(x) = ∫_a^x f(t) dt")
    show("takeaway", "F'(x) = f(x), a < x < b")
    show("takeaway", "∫_a^b f(t) dt = Φ(b) - Φ(a)")
    show("task_answer", "2", flow_area(2) == 2)
    for item in ("a < c < b", "G(x) = ∫_a^x g(t) dt", "G = F ?", "G'(c) = g(c) ?"):
        show("closing", item)


# ---- the numbers in the voice; a multiple of pi is the pair ("π", factor)
def P(q):
    return "π", F(q)


WORDS = {"մեկ ամբողջ քսանմեկ հարյուրերորդական": F(121, 100), "մեկ ամբողջ երկու հարյուրերորդական": F(102, 100),
         "մեկ տասներորդ": F(1, 10), "մեկ հարյուրերորդ": F(1, 100), "մեկ երրորդ": F(1, 3), "երեք պի երկրորդ": P(F(3, 2)),
         "պի երկրորդ": P(F(1, 2)), "երկու պի": P(2), "պի": P(1), "մինուս մեկ": F(-1), "մինուս երկու": F(-2), "զրո": F(0),
         "մեկ": F(1), "երկու": F(2), "երեք": F(3), "եռապատիկ": F(3), "չորս": F(4), "հինգ": F(5), "վեց": F(6), "տասն": F(10),
         "իննսունինը": F(99)}
ENDING = r"(?:ը|ն|ի|ով|ից|յից|յի|յին|յով|յում)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|իննսուն|տաս|քսան|երեսուն|քառասուն|հիսուն|"
                       r"վաթսուն|յոթանասուն|հարյուր|հազար|միլիոն|կես|քառորդ|կրկնակի|եռապատիկ|պի)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում", "կեսում"}          # "in the comments", "in the half"


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    up = lambda h: (1 + h) ** 2
    about = lambda v: F(int(v * 100 + F(1, 2)), 100)
    want = {
        "hook": [2, 1],                                     # two sums; one number
        "rule": [0, P(2), 0, 0, 0],                         # [0, 2π]; from 0 to x; at 0 the area is 0
        "predict_ask": [P(2), 0, P(F(1, 2)), 0, P(2)],
        "sweep": [P(F(1, 2)), 0, P(1), 0, P(F(3, 2)), 0],   # at π/2 the strip has height 0; at π the area is 0; at the end 0
        "read": [0],
        "strip_ask": [1, F(1, 10), 2, 2],                   # x = 1, step 1/10; two columns; two numbers
        "strip_answer": [1, up(F(1, 10)), 2],               # the two ends
        "thinner": [F(1, 100), about(up(F(1, 100))), 0, 2, 1, 1],
        "theorem": [2],
        "jump_ask": [1, 3],
        "jump_answer": [2, 3, 1, 3],                        # both sides; three times the width; the slopes
        "constant": [2, 0, 2],                              # two antiderivatives; derivative 0; two points
        "formula": [1, 0, 2],                               # any one of them; area 0; two ends
        "harvest": [3, 0, cube3(0), cube3(1), 0, 0],        # t³/3; at 0 it is 0; 1/3; at 0 the sine is 0
        "arch_ask": [1, 0, P(1)],
        "arch_answer": [2, 1, -1, 1, -1, 0, 1],             # 2; 1 and -1; 1 minus -1; got 0; one minus lost
        "slip_ask": [1, -1, 1, -2],                         # 1/t²; from -1 to 1; -2
        "slip_answer": [0, 2],                              # near 0; two pieces
        "task_ask": [3, 4],
        "task_answer": [3 + flow_area(2), flow_area(2), 3, 2, 5, flow_area(2) - flow_area(4), 3 + flow_area(4)],
        "takeaway": [2],
        "closing": [1],
    }
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        say = ", ".join(str(v) if isinstance(v, F) else f"{v[1]}π" for v in got)
        check(beat, f"voice: {say or 'no number'}", got == want.get(beat))


# ---- the plan against the narration
def table(marker, columns):
    """The rows of the table that follows <!-- marker --> in PLAN.md, header and rule left out."""
    lines = PLAN.read_text(encoding="utf-8").split(f"<!-- {marker} -->")[1].strip().splitlines()
    rows = []
    for line in lines:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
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
        check(key, f"{len(found)} anchors in both languages", len(found) >= 3 and len(re.findall(r"\d+\. At ", screen)) >= 3)
        for item in re.findall(r"`([^`]+)`", numbers):
            items += 1
            if item not in shown.get(key, ()):
                check(key, f"PLAN.md shows {item}, which is not computed here", False)
        unused = shown.get(key, set()) - set(re.findall(r"`([^`]+)`", numbers))
        if unused:
            check(key, f"computed but not in PLAN.md: {sorted(unused)}", False)
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")


# (words that would answer the stop, the beat that may say them first)
SPOILERS = [("ամենաբարձր", "sweep"), ("սինուս", "sweep"), ("քսանմեկ", "strip_answer"), ("երկու հարյուրերորդական", "strip_answer"),
            ("երաշխավորված", "jump_answer"), ("Ճիշտ երկու", "arch_answer"), ("սահմանափակ չէ", "slip_answer"),
            ("գոյություն չունի", "jump_answer"), ("Հինգ", "task_answer"), ("միայն մեկ կետում", "closing")]


def stops_and_length(text):
    order = list(text)
    for words, first in SPOILERS:
        early = [k for k in order[:order.index(first)] if words.lower() in text[k].lower().replace("կոսինուս", "")]
        check(first, f"«{words}» is not said before this beat", not early)
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table(f"stops:{KEY}", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four", {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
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
    check("length", line, 420 <= t <= 540)
    check("length", "PLAN.md says the same", line in " ".join(PLAN.read_text(encoding="utf-8").split()))


def seconds(s):
    return len(s) / RATE * 60


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "և այն ներքևում", "Ի՞նչ ֆունկցիա", 6.0),                       # the wall from 0 to 1 with the point below
    ("sweep", "Շարժենք պատը", "Պի երկրորդ կետում", 8.0),                    # first quarter
    ("sweep", "Պի երկրորդ կետում", "Հիմա շերտերն", 2.0),                    # rest at the top
    ("sweep", "Հիմա շերտերն", "Պի կետում", 5.0),                            # second quarter
    ("sweep", "Պի կետում", "հետո նորից", 1.0 + 4.5),                        # rest at π, third quarter
    ("sweep", "հետո նորից", None, 5.0 + 1.5),                               # fourth quarter, 1,5 s for the whole picture
    ("read", "Որտեղ կոսինուսը", "Կարծես", 6.0),                             # two places
    ("thinner", "Շերտը նեղացնենք", "Երբ քայլը", 5.0),                       # the lens zooms once
    ("thinner", "Երբ քայլը", "Պատը ձախ", 6.0),                              # the RED piece goes, secant to tangent
    ("theorem", "Եթե ֆունկցիան", "Ուրեմն", 5.0),                            # both levels close in
    ("jump_answer", "Բայց ձախից", "Ինտեգրելի", 4.0),                        # the wall from 0 to 2
    ("formula", "Աջից հանենք", "Ուրեմն", 2.5),                              # the arrow glides to b
    ("thinner", "Պատը ձախ", "Իսկ շերտը", 3.0),                              # the strip on the left side
    ("task_answer", "Քանի դեռ", "Առաջին եռանկյան", 3.5),                    # water rises
    ("task_answer", "Հետո մեկ լիտր", None, 2.5 + 2.0),                      # water falls, the two wrong answers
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
    check("voice", "no Latin letter and no digit in the narration", not re.search(r"[A-Za-z0-9]", "".join(text.values())))
    sweep()
    strip()
    jump()
    formula()
    slip()
    task()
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
