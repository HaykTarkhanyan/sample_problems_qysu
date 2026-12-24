"""The numbers, anchors, stops and length of the curve-length video, checked beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/length/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here (fractions where it is rational, 50 digits where it is not),
     `show()` registers the string a screen may carry;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat, and the other way round;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages, the stops, the big moves, the
     length at 710 characters a minute with every pause, every hold and the short silence after each beat.
"""
import json
import re
import sys
import time
from decimal import ROUND_HALF_UP, Decimal as D, getcontext
from fractions import Fraction as F
from math import pi, sin
from pathlib import Path

getcontext().prec = 50
ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_length.hy.json"
RATE = 710                                                  # characters a minute
PAUSE = {"stairs_ask": 6, "rule_ask": 7, "piece_ask": 7, "slip_ask": 8, "task_ask": 8}
HOLD = {"stairs_run": 6, "integral": 1.5, "task_answer": 1.5, "closing": 2}   # silence after the voice, for the picture alone
PAD = 0.35                                                  # NarratedScene.PAD, after every beat
PI = D("3.14159265358979323846264338327950288419716939937510")
TINY = D(10) ** -40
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


def d(v):
    return D(v.numerator) / D(v.denominator) if isinstance(v, F) else D(v)


def root(v):
    return d(v).sqrt()


def dec(v, digits):
    """Decimal comma, rounded half up."""
    return str(d(v).quantize(D(1).scaleb(-digits), rounding=ROUND_HALF_UP)).replace(".", ",")


def same(a, b):
    return abs(d(a) - d(b)) < TINY


# ---- broken lines as lists of points
def stairs(n):
    """The staircase under the diagonal of the unit square: right, up, right, up, ..."""
    pts = [(F(0), F(0))]
    for i in range(1, n + 1):
        pts += [(F(i, n), F(i - 1, n)), (F(i, n), F(i, n))]
    return pts


def legs(pts):
    """The length of a line of horizontal and vertical pieces, exact."""
    if any(a[0] != b[0] and a[1] != b[1] for a, b in zip(pts, pts[1:])):
        raise ValueError("a piece is neither horizontal nor vertical")
    return sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))


def length(pts):
    return sum(((d(a[0]) - d(b[0])) ** 2 + (d(a[1]) - d(b[1])) ** 2).sqrt() for a, b in zip(pts, pts[1:]))


def moved_inside(pts):
    """Every outer corner: the half leg before it goes up, the half leg after it goes left. Joined pieces are merged."""
    out = [pts[0]]
    for a, corner, b in zip(pts[::2], pts[1::2], pts[2::2]):
        m1, m2 = ((a[0] + corner[0]) / 2, corner[1]), (corner[0], (corner[1] + b[1]) / 2)
        out += [m1, (m1[0], m2[1]), m2, b]
    keep = [out[0]]
    for q, r in zip(out[1:], out[2:] + [None]):
        p = keep[-1]
        if r is None or not (p[0] == q[0] == r[0] or p[1] == q[1] == r[1]):
            keep.append(q)
    return keep


def arc_points(n):
    """n + 1 points of the quarter circle from (0, 1) to (1, 0) at equal angles, n a power of two: by halving, no sine."""
    pts = [(D(0), D(1)), (D(1), D(0))]
    while len(pts) <= n:
        out = [pts[0]]
        for p, q in zip(pts, pts[1:]):
            x, y = p[0] + q[0], p[1] + q[1]
            r = (x * x + y * y).sqrt()
            out += [(x / r, y / r), q]
        pts = out
    return pts


def arc_stairs(n):
    """First right, then down: every outer corner lies above the arc."""
    pts = arc_points(n)
    out = [pts[0]]
    for p, q in zip(pts, pts[1:]):
        out += [(q[0], p[1]), q]
    return out


def the_staircase():
    r2 = root(2)
    show("hook", "1")
    show("hook", "√2 ≈ 1,41", dec(r2, 2) == "1,41")
    show("hook", "2", legs(stairs(1)) == 2)
    far = lambda n: max((x - y) ** 2 / 2 for x, y in stairs(n))          # squared distance from the line y = x
    for n, item in ((1, "0,71"), (2, "0,35"), (4, "0,18")):
        show("hook", item, dec(root(far(n)), 2) == item)
    show("stairs_ask", "n = 1024")
    show("stairs_ask", "√2")
    show("stairs_ask", "2")
    check("stairs_ask", "option b is right: the staircase with 1024 steps has the length 2", legs(stairs(1024)) == 2)

    runs = [2**k for k in range(11)]
    for n in (1, 2, 4):
        show("stairs_answer", f"n = {n}", legs(stairs(n)) == 2)
    show("stairs_answer", "2,000", dec(legs(stairs(4)), 3) == "2,000")
    show("stairs_answer", "1/2 + 1/2 + 1/2 + 1/2 = 2",
         [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(stairs(2), stairs(2)[1:])] == [F(1, 2)] * 4)
    check("stairs_answer", "moving every corner inside turns n steps into 2n steps, n = 1, 2, 4, ..., 512",
          all(moved_inside(stairs(n)) == stairs(2 * n) for n in runs[:-1]))
    for n in runs[3:]:
        show("stairs_run", f"n = {n}", legs(stairs(n)) == 2)
    show("stairs_run", "2,000", all(dec(legs(stairs(n)), 3) == "2,000" for n in runs))

    show("paradox", "√2 = 2", r2 != 2 and D(2) ** 2 != 2)                # stands under an INK cross
    show("paradox", "1/(n√2) → 0", all(far(n) == F(1, 2 * n * n) for n in runs))
    show("paradox", "n = 1024")
    show("paradox", "≈ 0,0007", dec(root(far(1024)), 4) == "0,0007")

    for n in (4, 64, 1024):
        show("lens", f"1/{n}", stairs(n)[1][0] == F(1, n))
    show("lens", "2/n : √2/n = √2", all(same(d(F(2, n)) / (r2 / n), r2) for n in runs))
    check("lens", "a step has legs 1/n and 1/n, its piece of the diagonal is √2/n",
          all(same(length([stairs(n)[0], stairs(n)[2]]), r2 / n) for n in runs))


def the_arc():
    st = arc_stairs(4)
    right = sum(b[0] - a[0] for a, b in zip(st, st[1:]))
    down = sum(a[1] - b[1] for a, b in zip(st, st[1:]))
    show("arc", "1 + 1 = 2", same(right, 1) and same(down, 1) and all(same(legs(arc_stairs(n)), 2) for n in (1, 2, 4, 8, 64)))
    show("arc", "2π/4 = π/2", same(2 * PI / 4, PI / 2))
    show("arc", "π/2 ≈ 1,57", dec(PI / 2, 2) == "1,57")

    on = [same(x * x + y * y, 1) for x, y in st]
    check("rule_answer", "four steps on the arc: five vertices on it, four outside, every second one", on == [True, False] * 4 + [True])
    check("rule_answer", "the outer ones lie above the arc", all(x * x + y * y > 1 for (x, y), o in zip(st, on) if not o))
    check("rule_answer", "without the outer vertices the four chords of `grow` are left", st[::2] == arc_points(4))
    show("rule_answer", "2048 · 1/1024 = 2", len(stairs(1024)) - 1 == 2048 and 2048 * F(1, 1024) == 2)
    show("rule_ask", "0,001")
    show("rule_answer", "1/1024 < 0,001", F(1, 1024) < F(1, 1000))
    show("rule_answer", "1/(1024√2) ≈ 0,0007 < 0,001", dec(root(F(1, 2 * 1024**2)), 4) == "0,0007")
    check("rule_answer", "option c fails for n = 1, 2, 3, 4, 64, 1024: every outer vertex of the staircase is off the diagonal",
          all(x != y for n in (1, 2, 3, 4, 64, 1024) for x, y in stairs(n)[1::2]))

    p = {n: length(arc_points(n)) for n in (1, 2, 4, 8, 16, 256)}
    show("grow", "√2 ≈ 1,4142", same(p[1], root(2)) and dec(p[1], 4) == "1,4142")
    for n, item in ((2, "1,5307"), (4, "1,5607"), (8, "1,5683")):
        show("grow", f"≈ {item}", dec(p[n], 4) == item)
    check("grow", "the lengths grow and stay below π/2, which is below 2", sorted(p.values()) == list(p.values()) and p[256] < PI / 2 < 2)
    a, m, b = arc_points(2)
    show("grow", "AB < AM + MB", length([a, b]) < length([a, m, b]))
    show("grow", "√(a² + b²) < a + b", all(x * x + y * y < (x + y) ** 2 for x in range(1, 20) for y in range(1, 20)))
    show("grow", "2")
    check("grow", "every chord is shorter than its step, n = 1, 2, 4, 8", all(
        length([u, w]) < legs([u, v, w]) for n in (1, 2, 4, 8) for s in [arc_stairs(n)] for u, v, w in zip(s[::2], s[1::2], s[2::2])))
    check("grow", "p for two chords is 2√(2 - √2)", same(p[2], 2 * root(2 - root(2))))

    show("definition", "sup p < +∞", all(v < 2 for v in p.values()))
    show("definition", "l = sup p")
    # n chords: p_n = 2n sin(π/(4n)); s - s³/6 < sin s < s bounds the difference to π/2
    show("definition", "2n·sin(π/(4n)) → π/2", all(
        2 * n * (s - s**3 / 6) < v < 2 * n * s and same(2 * n * s, PI / 2) for n, v in p.items() for s in [PI / (4 * n)]))
    cut = [F(0), F(1, 10), F(3, 10), F(7, 10), F(1)]
    show("definition", "p = √2", same(length([(t, t) for t in cut]), root(2)))
    show("definition", "l = √2")


def one_piece():
    x, y, h = F(4, 5), F(3, 5), F(1, 400)
    dx, dy = 2 * h * F(3, 5), -2 * h * F(4, 5)
    show("piece_ask", "(0,8; 0,6)", x * x + y * y == 1 and (x, y) == (F(8, 10), F(6, 10)))
    show("piece_ask", "Δx = 0,003", dx == F(3, 1000))
    show("piece_ask", "Δy = -0,004", dy == F(-4, 1000))
    t = root(1 - h * h)
    ends = [(t * d(x) + k * d(h) * d(F(3, 5)), t * d(y) - k * d(h) * d(F(4, 5))) for k in (-1, 1)]
    check("piece_ask", "both ends of the chord lie on the circle", all(same(u * u + v * v, 1) for u, v in ends))
    check("piece_ask", "their difference is (0,003; -0,004)", same(ends[1][0] - ends[0][0], dx) and same(ends[1][1] - ends[0][1], dy))
    show("piece_answer", "√(0,003² + 0,004²) = 0,005", dx**2 + dy**2 == F(5, 1000) ** 2 and same(length(ends), F(5, 1000)))
    show("piece_answer", "0,003 + 0,004 = 0,007", dx + abs(dy) == F(7, 1000))
    show("piece_answer", "√(Δx² + Δy²) = √(1 + (Δy/Δx)²)·Δx", all(
        u * u + v * v == (1 + F(v, u) ** 2) * u * u for u in range(1, 12) for v in range(-12, 12)))
    show("piece_answer", "Δy/Δx = -4/3", dy / dx == F(-4, 3))
    show("piece_answer", "√(1 + 16/9) = 5/3", 1 + F(4, 3) ** 2 == 1 + F(16, 9) == F(5, 3) ** 2)
    show("piece_answer", "5/3 · 0,003 = 0,005", F(5, 3) * dx == F(5, 1000))
    check("piece_answer", "stop 3, root forgotten: 0,000025", dx**2 + dy**2 == F(25, 10**6))
    show("slope", "Δy/Δx = f'(c)")
    show("slope", "f(x) = √(1 - x²)", F(1) - x * x == y * y)
    show("slope", "f'(0,8) = -4/3", -x / y == F(-4, 3))                  # f'(x) = -x/√(1 - x²)
    check("slope", "c = 0,8 lies between the ends of the piece", ends[0][0] < d(x) < ends[1][0])


def f(x):
    return d(x) * root(x)                                                # x√x, the graph of the task


def the_integral():
    b, whole = F(4, 3), d(F(56, 27))
    slope2 = lambda c: 1 + F(9, 4) * c                                   # 1 + f'(c)², with f'(c) = (3/2)√c
    sums = []
    for n in (6, 12, 24, 48):
        xs = [b * i / n for i in range(n + 1)]
        chords = length([(x, f(x)) for x in xs])
        riemann = D(0)
        for u, v in zip(xs, xs[1:]):
            k = (f(v) - f(u)) / d(v - u)
            c = (2 * k / 3) ** 2                                         # f'(c) = k
            if not d(u) < c < d(v):
                check("integral", f"c outside its part for n = {n}", False)
            riemann += (1 + k * k).sqrt() * d(v - u)
        sums.append((chords, riemann))
    show("integral", "p = Σ √(1 + f'(c_i)²)·Δx_i", all(same(p, r) for p, r in sums))
    show("integral", "λ = max Δx_i → 0")
    show("integral", "l = ∫_a^b √(1 + f'(x)²) dx", all(abs(p - whole) < D(1) / n**2 for (p, _), n in zip(sums, (6, 12, 24, 48))))
    show("integral", "p ≤ l", [p for p, _ in sums] == sorted(p for p, _ in sums) and sums[-1][0] < whole)

    show("task_ask", "f(x) = x√x = x^(3/2)", all(same(f(x) ** 2, d(x) ** 3) for x in (F(0), F(1, 3), F(1), b)))
    show("task_ask", "0 ≤ x ≤ 4/3")
    eps = D(10) ** -12
    show("task_ask", "f'(x) = (3/2)√x", all(
        abs((f(d(x) + eps) - f(d(x) - eps)) / (2 * eps) - D("1.5") * root(x)) < D(10) ** -10 for x in (F(1, 9), F(1, 2), F(1), b)))
    show("task_ask", "l = ∫_a^b √(1 + f'(x)²) dx")
    show("task_ask", "l = ∫_0^(4/3) √( ? ) dx")
    show("task_answer", "((3/2)√x)² = (9/4)x", F(3, 2) ** 2 == F(9, 4))
    show("task_answer", "1 + (9/4)x")
    show("task_answer", "u = 1 + (9/4)x")
    show("task_answer", "dx = (4/9) du", 1 / F(9, 4) == F(4, 9))
    show("task_answer", "x = 0: u = 1", slope2(F(0)) == 1)
    show("task_answer", "x = 4/3: u = 4", slope2(b) == 4)
    show("task_answer", "(4/9)∫_1^4 √u du = (8/27)(8 - 1) = 56/27", F(4, 9) * F(2, 3) == F(8, 27) and 4 * 2 == 8 and F(8, 27) * 7 == F(56, 27))
    show("task_answer", "56/27 ≈ 2,07", dec(F(56, 27), 2) == "2,07")

    chord, up = length([(F(0), D(0)), (b, f(b))]), d(b) + f(b)
    check("task_check", "the chord squared is 16/9 + 64/27 = 112/27", same(chord**2, b**2 + b**3) and b**2 + b**3 == F(112, 27))
    show("task_check", "√(112/27) ≈ 2,04", dec(chord, 2) == "2,04")
    show("task_check", "2,04 < 2,07 < 2,87", chord < whole < up)
    # ∫ (3/2)√x dx = x√x, so the false root gives the way along the axis and up: the staircase
    show("task_check", "∫_0^(4/3) (1 + (3/2)√x) dx = 4/3 + f(4/3) ≈ 2,87", dec(up, 2) == "2,87")
    show("task_check", "√(a² + b²) < a + b")
    check("task_check", "a staircase on the graph has the same length, 1 to 40 steps", all(
        same(legs([q for i in range(n) for q in ((d(b * i / n), f(b * i / n)), (d(b * (i + 1) / n), f(b * i / n)))] + [(d(b), f(b))]), up)
        for n in range(1, 41)))


def the_slip():
    gap = 2 - root(2)
    under = lambda n: sum(F(1, n) * F(i, n) for i in range(n))
    ns = (1, 2, 3, 10, 100, 1024)
    show("slip_ask", "1/(2n²)", all((F(1, 2) - under(n)) / n == F(1, 2 * n * n) for n in ns))
    show("slip_ask", "(2 - √2)/n ≈ 0,59/n", dec(gap, 2) == "0,59")
    show("slip_answer", "n · 1/(2n²) = 1/(2n) → 0", all(F(1, 2) - under(n) == F(1, 2 * n) for n in ns))
    show("slip_answer", "n · (2 - √2)/n = 2 - √2 ≈ 0,59", all(same(d(legs(stairs(n))) - length([(0, 0), (1, 1)]), gap) for n in ns))
    for n, one, every, step in ((10, "0,005", "0,05", "0,059"), (100, "0,00005", "0,005", "0,0059")):
        show("slip_answer", one, dec(F(1, 2 * n * n), len(one) - 2) == one and F(one.replace(",", ".")) == F(1, 2 * n * n))
        show("slip_answer", every, F(every.replace(",", ".")) == F(1, 2 * n))
        show("slip_answer", f"≈ {step}", dec(gap / n, len(step) - 2) == step)
        show("slip_answer", "≈ 0,59", dec(gap, 2) == "0,59")


def the_cards():
    show("takeaway", "2")
    show("takeaway", "√2")
    show("takeaway", "l = sup p")
    show("takeaway", "l = ∫_a^b √(1 + f'(x)²) dx")
    show("closing", "f(x) = x·sin(π/(2x)), 0 < x ≤ 1")
    show("closing", "f(0) = 0")
    show("closing", "-x ≤ f(x) ≤ x", all(abs(k / 5000 * sin(pi / (2 * k / 5000))) <= k / 5000 for k in range(1, 5001)))


# ---- the numbers in the voice
HUNDREDTHS = "{} ամբողջ {} հարյուրերորդական"
R2, PI2 = "√2", "π/2"
WORDS = {HUNDREDTHS.format("մեկ", "քառասունմեկ"): F(141, 100), HUNDREDTHS.format("մեկ", "հիսունյոթ"): F(157, 100),
         HUNDREDTHS.format("զրո", "հիսունինը"): F(59, 100), HUNDREDTHS.format("երկու", "յոթ"): F(207, 100),
         HUNDREDTHS.format("երկու", "չորս"): F(204, 100), HUNDREDTHS.format("երկու", "ութսունյոթ"): F(287, 100),
         "մեկ հազարերորդական": F(1, 1000), "երեք հազարերորդական": F(3, 1000), "չորս հազարերորդական": F(4, 1000), "հինգ հազարերորդական": F(5, 1000),
         "հիսունվեց քսանյոթերորդ": F(56, 27), "մինուս չորս երրորդ": F(-4, 3), "չորս երրորդ": F(4, 3), "հինգ երրորդ": F(5, 3),
         "երեք երկրորդ": F(3, 2), "ինը քառորդ": F(9, 4), "շրջանագծի քառորդ": F(1, 4), "արմատ երկու": R2, "պի երկրորդ": PI2,
         "հազար քսանչորս": F(1024), "տասնվեց": F(16), "կրկնակի": F(2),
         "զրո": F(0), "մեկ": F(1), "երկու": F(2), "երեք": F(3), "չորս": F(4), "յոթ": F(7), "ութ": F(8)}
ENDING = r"(?:սը|սն|սի|սին|սով|ը|ն|ի|ով|ից|յից|յի)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|տաս|քսան|երեսուն|քառասուն|հիսուն|վաթսուն|"
                       r"յոթանասուն|ութսուն|իննսուն|հարյուր|հազար|միլիոն|կես|քառորդ|կրկնակի)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում"}                    # "in the comments"


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    about = lambda v: F(dec(v, 2).replace(",", "."))
    dx, dy = F(3, 1000), F(4, 1000)
    chord = F(5, 1000)
    b = F(4, 3)
    want = {
        "hook": [1, R2, about(root(2)), legs(stairs(1)), 2, 4],
        "stairs_ask": [1024, R2, 2],
        "stairs_answer": [legs(stairs(1024)), 2],                       # exactly two; twice as many
        "stairs_run": [8, 16],
        "paradox": [2, R2, 2],
        "lens": [R2],
        "arc": [1, F(1, 4), 1, 1, 2, PI2, about(PI / 2)],
        "rule_ask": [F(1, 1000), F(1, 1000)],
        "rule_answer": [1024, 2, legs(stairs(1024)), 1],                # the first two conditions; the length; one chord is left
        "grow": [1, R2, 1, 1, 2, 2, 4, 8, 2],                           # one chord; one more vertex; one side, two sides; ...
        "definition": [PI2, R2],
        "piece_ask": [dx, dy],
        "piece_answer": [chord, dx * 1000, dy * 1000, (dx + dy) * 1000, 1, -dy / dx, F(5, 3), dx, F(5, 3) * dx],
        "integral": [1],                                                # one plus the square
        "slip_ask": [0, 1, 2],                                          # to zero; one step; two errors
        "slip_answer": [1, 2, 0, about(2 - root(2)), 1],                # one over two n; to zero; 0,59; one step
        "task_ask": [0, b],
        "task_answer": [1, F(3, 2) ** 2, F(9, 4), F(3, 2), 1, 1 + F(9, 4) * b, F(56, 27), about(F(56, 27))],
        "task_check": [about(root(b**2 + b**3)), about(d(b) + f(b))],
        "closing": [0, 1, 2],
    }
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        good = [v if isinstance(v, str) else F(v) for v in want.get(beat, [])]
        check(beat, f"voice: {', '.join(map(str, got)) or 'no number'}", got == good)
    for word in ("անվերջ", "ուղղելի", "տարամետ"):
        check("closing", f"the closing question is not answered by the voice: no «{word}» anywhere", word not in " ".join(text.values()))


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
    rows = table("beats:ma_length", 4)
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
        steps = len(re.findall(r"\d+\. At ", screen))
        check(key, f"{len(found)} anchors in both languages for {steps} steps", len(found) >= steps >= 3)
        on_screen = set(re.findall(r"`([^`]+)`", numbers))
        for item in on_screen:
            items += 1
            if item not in shown.get(key, ()):
                check(key, f"PLAN.md shows {item}, which is not computed here", False)
        unused = shown.get(key, set()) - on_screen
        if unused:
            check(key, f"computed but not in PLAN.md: {sorted(unused)}", False)
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")


def seconds(s):
    return len(s) / RATE * 60


def stops_and_length(text):
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table("stops:ma_length", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four",
          {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
    t = last = 0
    for key, s in text.items():
        gap = t + seconds(s) - last                         # the ring starts after the last syllable
        t += seconds(s) + PAD
        asks = s.rstrip("։").split("։")[-1].strip().startswith("Դադար տվեք")
        check(key, "the voice asks to pause in its last sentence" if key in PAUSE else "no pause is asked for", asks == (key in PAUSE)
              and s.count("Դադար տվեք") == (key in PAUSE))
        if key in PAUSE:
            check(key, f"stop {gap:.0f} s after the last one (PLAN.md: {rows.get(key, (0,))[0]}), at most 150",
                  gap <= 150 and abs(gap - rows.get(key, (0,))[0]) < 1)
            t += PAUSE[key]
            last = t
        t += HOLD.get(key, 0)
    size, quiet = sum(map(len, text.values())), sum(PAUSE.values()) + sum(HOLD.values())
    line = (f"{len(text)} beats, {size} characters, {int(t // 60)}:{int(t % 60):02d} with {quiet:g} s of pauses and holds and "
            f"{PAD * len(text):.1f} s after the beats")
    check("length", line, 420 <= t <= 540)
    check("length", "PLAN.md says the same", line in " ".join(PLAN.read_text(encoding="utf-8").split()))


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "երկու աստիճան", "Սանդուղքը գնալով", 1.6),                    # two cross-fades
    ("stairs_answer", "հորիզոնական կտորը", "Կտորները նույնն են", 2.8),     # two glides
    ("stairs_answer", "Նույնն անենք", None, 2.0),                          # two corners at once
    ("stairs_run", "Ութ աստիճան", "Տասնվեց", 1.0),
    ("stairs_run", "Տասնվեց", "Հետևեք միայն", 0.7),
    ("stairs_run", "Հետևեք միայն", None, 1.0 + 0.9 + 0.8 + 0.7 + 0.6 + 0.6 + 1.5),   # six refinements and a still look
    ("lens", "Նույն ուղիղ անկյունն", "Աստիճանը գնում է", 3.0),             # n runs back, the picture in the lens stays
    ("arc", "մեկ միավոր աջ", "ուրեմն սանդուղքի", 2.4),                    # both groups of pieces, 1,2 s each
    ("rule_answer", "մնացածները հերթով", None, 4 * 0.6 + 1.0),
    ("grow", "Եռանկյան մեկ", "Երկու լար, չորս", 3.0),
    ("grow", "Երկու լար, չորս", "բայց երկուսին", 2.4),
    ("definition", "Մեր աղեղի", "Իսկ անկյունագծին", 2.5),
    ("piece_answer", "Լարի բանաձևում", "Այստեղ թեքությունը", 5.0),
    ("integral", "տրոհումը մանրացնելիս", "Դա էլ գրաֆիկի", 3.0),
    ("slip_answer", "Մեկ աստիճանի սխալանքը", "Մակերեսի համար", 5.0),      # the table for 10 and 100
    ("task_answer", "Հատվածի սկզբում", None, 9.0),                         # substitution and integral, to be read
    ("task_check", "հենց սանդուղքի", None, 6.0),
    ("closing", "Այն անընդհատ է", "Այս կորն", 3.0 + 1.0),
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
    the_staircase()
    the_arc()
    one_piece()
    the_integral()
    the_slip()
    the_cards()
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
