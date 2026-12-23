"""The numbers of the video about Rolle's and Lagrange's theorems, checked exactly (sympy), and the script against itself.

Run from anywhere (about 2 s; needs sympy, so the system Python, not the manim environment; writes no file):
    python -I math_analysis/active_videos/lagrange/check_numbers.py
Prints one line per check, exits 1 if any check fails.

1. The mathematics: every curve of PLAN.md has the ends, the slopes and the touching points the script says it has.
2. PLAN.md: every formula in its last column is in FORMULAS below, where it stands next to the calculation that proves it.
3. The narration: the numbers spoken in words, no Latin letters or digits, the closing question stays unanswered.
4. Beats and anchors, "English" [Armenian], stand in both texts in the same order.
5. The stops: at least four, never more than 150 s apart, each with a pause sign in the voice; the length; enough words over
   the two big moves. Times are estimates at 710 characters a minute; the voiced clips settle them.
"""
import json
import re
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_lagrange.hy.json"
RATE = 710                                                                     # characters a minute
STOPS = {"count_ask": 6, "middle_ask": 8, "rolle_ask": 8, "tilt_ask": 6, "break_ask": 8, "task_ask": 8}      # s of silence
HOLDS = {"slide": 2, "tilt": 2}                                                # s held after the two big moves
R = sp.Rational
x, a, b, c, k, h, u, p, q, r, M = sp.symbols("x a b c k h u p q r M", real=True)
t3 = sp.sqrt(3)
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    ok = bool(ok)
    if not ok:
        fails.append((beat, what))
    print(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def d(f, at=None):
    g = sp.diff(f, x)
    return g if at is None else sp.simplify(g.subs(x, at))


def slope(f, lo, hi):
    return sp.simplify((f.subs(x, hi) - f.subs(x, lo)) / (hi - lo))


def inner(f, lo, hi):
    """All points strictly inside (lo, hi) where the derivative is the slope of the chord."""
    s = sp.solveset(sp.Eq(d(f), slope(f, lo, hi)), x, sp.Interval.open(lo, hi))
    return sorted(s, key=float)


def comma(v, n=2):
    return f"{float(v):.{n}f}".replace(".", ",")


# --------------------------------------------------------------------------------------------- 1. the mathematics
road = 140 * x - 30 * x**2 + R(10, 3) * x**3
other = 110 * x - R(10, 3) * x**3
hill = 1 + x * (3 - x) * (6 - x) / 5
pit = R(31, 10) - x * (3 - x) * (6 - x) / 5
cube = x**3
phi = cube - 9 * x


def roads():
    check("road", "s(0) = 0, s(3) = 240", road.subs(x, 0) == 0 and road.subs(x, 3) == 240)
    check("road", "240 km in 3 h: the slope of the chord is 80", slope(road, 0, 3) == 80)
    check("road", "the speed is 140 at the start, 50 at the end and falls all the way, so the car never goes back",
          d(road, 0) == 140 and d(road, 3) == 50 and sp.solveset(sp.diff(road, x, 2) >= 0, x, sp.Interval.Ropen(0, 3)) == sp.S.EmptySet)
    check("road", "exactly one c, 3 - sqrt 3 = 1,27, not the middle 1,5",
          inner(road, 0, 3) == [3 - t3] and comma(3 - t3) == "1,27")
    gap = sp.expand(road - 80 * x)
    check("road", "above the chord inside, so the line slides up; largest height 20 sqrt 3 = 34,6 km at c",
          sp.solveset(gap <= 0, x, sp.Interval.open(0, 3)) == sp.S.EmptySet
          and sp.simplify(gap.subs(x, 3 - t3) - 20 * t3) == 0 and comma(20 * t3, 1) == "34,6")
    for height, n in ((10, 2), (30, 2), (R(346, 10), 2), (35, 0)):
        got = [z for z in sp.Poly(gap - height, x).nroots(n=20) if abs(sp.im(z)) < 1e-9 and 0 < sp.re(z) < 3]
        check("slide", f"{float(height):g} km higher the line meets the graph {n} times", len(got) == n)
    check("touch", "the other road: 240 km in 3 h, never backwards, above the chord, c = sqrt 3",
          other.subs(x, 0) == 0 and other.subs(x, 3) == 240 and d(other, 3) == 20 and inner(other, 0, 3) == [t3]
          and sp.solveset(other - 80 * x <= 0, x, sp.Interval.open(0, 3)) == sp.S.EmptySet)
    real = 60 * x + 20 * x**2 - R(40, 9) * x**3
    far = max(abs(sp.N((real - 80 * x).subs(x, z))) for z in inner(real, 0, 3))
    check("changes", "a road with 60 km/h at both cameras stays within 6 km of the chord",
          real.subs(x, 3) == 240 and d(real, 0) == d(real, 3) == 60 and 5 < far < 6)


def sine_and_parabola():
    f = sp.sin(x)
    pts = [sp.pi / 2, 3 * sp.pi / 2, 5 * sp.pi / 2]
    check("count_answer", "sine on [0, 3 pi]: chord of slope 0, tangents parallel to it at pi/2, 3 pi/2, 5 pi/2 only",
          slope(f, 0, 3 * sp.pi) == 0 and inner(f, 0, 3 * sp.pi) == pts)
    check("count_answer", "up to height 1 it touches two of them at once, down to -1 the third",
          [f.subs(x, z) for z in pts] == [1, -1, 1])
    check("middle_answer", "x^2 on [1, 5]: from 1 to 25, growth 24, length 4, slope 6, c = 3 = the middle",
          5**2 - 1 == 24 and 5 - 1 == 4 and slope(x**2, 1, 5) == 6 and inner(x**2, 1, 5) == [3] and R(1 + 5, 2) == 3)
    check("middle_answer", "the wrong answers: 24 undivided; the middle of the values 13, so sqrt 13, is not 3",
          R(1 + 25, 2) == 13 and sp.sqrt(13) != 3)
    check("middle_answer", "the parabola is below its chord inside, so the line slides down",
          sp.solveset(x**2 - (1 + 6 * (x - 1)) >= 0, x, sp.Interval.open(1, 5)) == sp.S.EmptySet)
    g = p * x**2 + q * x + r
    check("cube", "every parabola, every segment: the slope of the chord is the derivative at the midpoint",
          sp.simplify((g.subs(x, b) - g.subs(x, a)) / (b - a) - d(g).subs(x, (a + b) / 2)) == 0)
    check("cube", "x^3 on [0, 3]: slope 9, c = sqrt 3 = 1,73, right of the middle 1,5; the graph is below the chord",
          slope(cube, 0, 3) == 9 and inner(cube, 0, 3) == [t3] and comma(t3) == "1,73" and t3 > R(3, 2)
          and sp.solveset(cube - 9 * x >= 0, x, sp.Interval.open(0, 3)) == sp.S.EmptySet)


def rolle():
    top = 3 - t3
    check("rolle_ask", "the hill: equal ends 1, one top inside at 3 - sqrt 3, slopes 3,6 and -1,8 at the ends",
          hill.subs(x, 0) == hill.subs(x, 3) == 1 and inner(hill, 0, 3) == [top] and d(hill, 0) == R(18, 5)
          and d(hill, 3) == R(-9, 5) and sp.N(hill.subs(x, top)) > 1)
    sec = lambda f, z: sp.N((f.subs(x, z) - f.subs(x, top)) / (z - top))
    pts = [R(i, 10) for i in range(31)]
    check("rolle_ask", "secants to the top: from the left >= 0, from the right <= 0 (31 points)",
          all(sec(hill, z) >= 0 if z < top else sec(hill, z) <= 0 for z in pts))
    check("slip_answer", "the pit: equal ends, highest at both ends, slopes there not 0, lowest inside, signs exchanged",
          pit.subs(x, 0) == pit.subs(x, 3) and inner(pit, 0, 3) == [top] and d(pit, 0) != 0 and d(pit, 3) != 0
          and all(pit.subs(x, z) <= pit.subs(x, 0) for z in pts)
          and all(sec(pit, z) <= 0 if z < top else sec(pit, z) >= 0 for z in pts))
    check("slip_answer", "the pit is not the tilted graph of the next beat: its bottom is at 1,27, not at 1,73", top != t3)


def tilt():
    v = x**3 - 9 * u * x
    check("tilt_ask", "the chord 9x is 9, 18, 27 high at 1, 2, 3 (never below 0, so every point goes down or stays)",
          [9 * z for z in (1, 2, 3)] == [9, 18, 27])
    check("tilt", "at every moment u the tangent at sqrt 3 and the chord have the same slope 9(1 - u)",
          sp.simplify(sp.diff(v, x).subs(x, t3) - 9 * (1 - u)) == 0
          and sp.simplify((v.subs(x, 3) - v.subs(x, 0)) / 3 - 9 * (1 - u)) == 0)
    check("tilt", "u = 1: 0 at both ends, below 0 inside, lowest at sqrt 3 with -6 sqrt 3 = -10,39",
          phi.subs(x, 0) == phi.subs(x, 3) == 0 and inner(phi, 0, 3) == [t3]
          and sp.solveset(phi >= 0, x, sp.Interval.open(0, 3)) == sp.S.EmptySet
          and sp.simplify(phi.subs(x, t3) + 6 * t3) == 0 and comma(-6 * t3) == "-10,39")
    check("tilt", "at 1,5: slope 6,75 before, 6,75 - 9 = -2,25 after, still falling; height -10,125",
          d(cube, R(3, 2)) == R(27, 4) and d(phi, R(3, 2)) == R(-9, 4) and phi.subs(x, R(3, 2)) == R(-81, 8))
    check("tilt", "x^3 itself is lowest at 0 on [0, 3]; 0 does not move", v.subs(x, 0) == 0 and all(
        cube.subs(x, R(i, 10)) > 0 for i in range(1, 31)))
    check("tilt", "the lowest point of the graphs in between is at sqrt(3u), from 0 to sqrt 3",
          sp.simplify(sp.diff(v, x).subs(x, sp.sqrt(3 * sp.Symbol("w", positive=True)))
                      .subs(u, sp.Symbol("w", positive=True))) == 0)


def broken():
    check("break_answer", "|x| on [-1, 1]: equal ends, slope -1 on the left, 1 on the right, one-sided slopes at 0 differ",
          abs(-1) == abs(1) == 1 and sp.limit(sp.Abs(h) / h, h, 0, "-") == -1 and sp.limit(sp.Abs(h) / h, h, 0, "+") == 1)
    soft = sp.sqrt(R(96, 100) * x**2 + R(4, 100))
    check("break_answer", "the rounded corner: height 1 at both ends, horizontal at 0 only, height 0,2 there",
          soft.subs(x, 1) == soft.subs(x, -1) == 1 and sp.solve(d(soft), x) == [0] and soft.subs(x, 0) == R(1, 5))
    check("break_answer", "x on [0, 1), 0 at 1: equal ends 0, derivative 1 inside, limit 1 at the end but value 0",
          d(x) == 1 and sp.limit(x, x, 1, "-") == 1)
    grid = [R(i, 4) for i in range(-16, 17)]
    check("use", "|sin a - sin b| <= |a - b| on a grid of 33 x 33 points",
          all(abs(float(sp.sin(v)) - float(sp.sin(w))) <= abs(float(v - w)) + 1e-12 for v in grid for w in grid))


def task():
    check("task_answer", "f(0) = 1, f' <= 2: at most 1 + 2 * 3 = 7, reached by 1 + 2x",
          (1 + 2 * x).subs(x, 3) == 7 and d(1 + 2 * x) == 2 and (1 + 2 * x).subs(x, 0) == 1)
    ends = []
    for f in (1 + 2 * x - x**2 / 9, 1 + x + sp.sin(x), 1 + 2 * sp.sin(x)):
        pts = [i / 50 for i in range(151)]
        fn, dn = sp.lambdify(x, f, "math"), sp.lambdify(x, d(f), "math")
        ends.append(comma(fn(3)))
        check("task_answer", f"{f}: starts at 1, derivative at most 2, stays under 1 + 2x",
              f.subs(x, 0) == 1 and all(dn(z) <= 2 + 1e-12 and fn(z) <= 1 + 2 * z + 1e-12 for z in pts))
    check("task_answer", "they end at 6; 4,14; 1,28", ends == ["6,00", "4,14", "1,28"])
    check("task_answer", "the driver: at most 70 km/h gives 210 km in 3 h, 30 less than 240", 70 * 3 == 210 and 240 - 210 == 30)


# ------------------------------------------------------------------------------ 2. the formulas shown, beat by beat
def formulas():
    lag = "f'(c) = (f(b) - f(a)) / (b - a)"
    F = sp.Function("F")
    gen = F(x) - F(a) - k * (x - a)
    kk = (F(b) - F(a)) / (b - a)
    definition = True                                       # what the beat states or assumes, nothing to compute
    return {
        "chord": {"240 / 3 = 80": R(240, 3) == 80},
        "slide": {"k = 80": slope(road, 0, 3) == 80},
        "touch": {"s'(c) = 80": d(road, 3 - t3) == 80},
        "count_ask": {"f(x) = sin x": definition, "k = 0": slope(sp.sin(x), 0, 3 * sp.pi) == 0},
        "count_answer": {"cos c = 0": all(sp.cos(z) == 0 for z in inner(sp.sin(x), 0, 3 * sp.pi))},
        "theorem": {"a < c < b": definition, lag: definition},
        "middle_ask": {"f(x) = x^2": definition},
        "middle_answer": {"(25 - 1) / (5 - 1) = 6": R(25 - 1, 5 - 1) == 6, "2c = 6": d(x**2, 3) == 6, "c = 3": inner(x**2, 1, 5) == [3]},
        "cube": {"(b^2 - a^2) / (b - a) = a + b": sp.simplify((b**2 - a**2) / (b - a) - a - b) == 0,
                 "2c = a + b": sp.solve(2 * c - (a + b), c) == [(a + b) / 2],
                 "(27 - 0) / (3 - 0) = 9": R(27, 3) == 9, "3c^2 = 9": d(cube, t3) == 9, "c = √3 ≈ 1,73": comma(t3) == "1,73"},
        "rolle_ask": {"f(a) = f(b)": hill.subs(x, 0) == hill.subs(x, 3), "(f(x) - f(c)) / (x - c) >= 0": definition,
                      "(f(x) - f(c)) / (x - c) <= 0": definition, "f'(c) = 0": d(hill, 3 - t3) == 0},
        "slip_answer": {"M = m": definition, "f'(c) = 0": d(pit, 3 - t3) == 0},
        "tilt_ask": {"f(x) = x^3": definition, "k = 9": slope(cube, 0, 3) == 9},
        "tilt": {"6,75 - 9 = -2,25": R(675, 100) - 9 == R(-225, 100)},
        "tilt_why": {"φ(x) = f(x) - f(a) - k(x - a)": definition,
                     "φ(x) = x^3 - 9x": sp.expand(gen.subs(F(x), cube).subs(F(a), 0).subs({a: 0, k: 9}) - phi) == 0,
                     "φ(a) = φ(b) = 0": sp.simplify(gen.subs(x, a)) == 0 and sp.simplify(gen.subs(x, b).subs(k, kk)) == 0,
                     "φ'(c) = f'(c) - k = 0": sp.simplify(sp.diff(gen, x) - sp.diff(F(x), x) + k) == 0,
                     "f'(c) = k": d(cube, t3) == 9},
        "break_answer": {"f(x) = |x|": definition, "f'(x) = -1": sp.diff(-x, x) == -1, "f'(x) = 1": sp.diff(x, x) == 1,
                         "f(x) = x": definition, "f(1) = 0": definition},
        "use": {"f(b) - f(a) = f'(c)(b - a)": definition, "|cos c| <= 1": sp.calculus.util.maximum(sp.cos(x), x) == 1,
                "|sin a - sin b| <= |a - b|": definition},
        "task_ask": {"f(0) = 1": definition, "f'(x) <= 2": definition},
        "task_answer": {"(f(3) - 1) / 3 = f'(c) <= 2": definition, "f(3) <= 1 + 6 = 7": 1 + 2 * 3 == 1 + 6 == 7,
                        "f(x) = 1 + 2x": definition, "70 · 3 = 210": 70 * 3 == 210, "210 < 240": 210 < 240},
        "takeaway": {lag: definition, "f(b) - f(a) <= M(b - a)": definition},
    }


def plan_beats():
    """(key, English narration, on screen, numbers) of every row of the beats table."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [z.strip().replace("\\|", "|") for z in re.split(r"(?<!\\)\|", line)]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan_formulas():
    known, seen, used = formulas(), 0, set()
    for beat, _, _, numbers in plan_beats():
        for item in re.findall(r"`([^`]+)`", numbers):
            seen += 1
            used.add((beat, item))
            check(beat, f"shown: {item}", known.get(beat, {}).get(item, False))
    left = [(z, w) for z in known for w in known[z] if (z, w) not in used]
    check("plan", f"{seen} formulas of PLAN.md compared, none of the list is unused {left or ''}", seen > 40 and not left)


# ------------------------------------------------------------------------------------------------ 3. the narration
SPOKEN = [                                                  # (beat, words that must be there, the number, computed)
    ("hook", "երկու հարյուր քառասուն կիլոմետր", 240, road.subs(x, 3)), ("hook", "երեք ժամում", 3, 3),
    ("hook", "ամենաշատը յոթանասուն", 70, 70),
    ("chord", "երկու հարյուր քառասուն բաժանած երեքի է՝ ութսուն", 80, R(240, 3)),
    ("slide", "միշտ ութսուն է", 80, slope(road, 0, 3)), ("touch", "ճիշտ ութսուն", 80, d(road, 3 - t3)),
    ("count_ask", "մինչև երեք պի", 3, 3), ("count_answer", "Երեք կետում", 3, len(inner(sp.sin(x), 0, 3 * sp.pi))),
    ("middle_ask", "մեկից հինգ", 5, 5), ("middle_answer", "Թեքությունը վեց է", 6, slope(x**2, 1, 5)),
    ("middle_answer", "ցե կետը՝ երեք", 3, inner(x**2, 1, 5)[0]), ("middle_answer", "աճել է քսանչորսով", 24, 25 - 1),
    ("middle_answer", "երկարությունը չորս է", 4, 5 - 1), ("cube", "զրոյից երեք", 3, 3),
    ("cube", "թեքությունն ինը է", 9, slope(cube, 0, 3)), ("cube", "արմատ երեքում", t3, inner(cube, 0, 3)[0]),
    ("cube", "մեկ ամբողջ յոթանասուներեք հարյուրերորդական", R(173, 100), sp.Rational(round(float(t3), 2)).limit_denominator(100)),
    ("cube", "մեկուկեսն է", R(3, 2), R(0 + 3, 2)), ("tilt", "Արմատ երեքում", t3, inner(phi, 0, 3)[0]),
    ("break_answer", "մինուս մեկ է, աջ՝ մեկ", -1, sp.diff(-x, x)), ("break_answer", "ամենուր մեկ է", 1, sp.diff(x, x)),
    ("task_ask", "արժեքը մեկ է", 1, 1), ("task_ask", "երկուսից մեծ չէ", 2, 2),
    ("task_answer", "Յոթ։", 7, 1 + 2 * 3), ("task_answer", "ամենաշատը վեցով", 6, 2 * 3),
    ("task_answer", "Մեկ գումարած երկու իքս ուղիղը հասնում է յոթի", 7, (1 + 2 * x).subs(x, 3)),
    ("task_answer", "երկու հարյուր տասը կիլոմետր", 210, 70 * 3), ("task_answer", "անցել է երկու հարյուր քառասուն", 240, 240),
]


def voice(spoken):
    for beat, words, says, computed in SPOKEN:
        check(beat, f"«{words}» = {says}", words in spoken.get(beat, "") and sp.simplify(says - computed) == 0)
    whole = " ".join(spoken.values())
    check("voice", "no Latin letters, no digits", not re.search(r"[A-Za-z0-9]", whole))
    check("voice", "no article «-ն» right before the spoken letter ա", not re.search(r"ն ա[ ,։]", whole))
    check("voice", "c is named only from the theorem on", not any(
        re.search(r"(?<!\w)ցե", spoken[z]) for z in ("hook", "chord", "slide", "touch", "count_ask", "count_answer")))
    hints = ("կոորդինատ", "պրոյեկ", "վեկտոր", "ուղղահայաց", "coordinate", "component", "projection")
    check("closing", "neither text gives the answer away",
          not any(z in whole or any(z in row[1] for row in plan_beats()) for z in hints))


# --------------------------------------------------------------------------------- 4. and 5. the plan and the voice
def anchors(spoken):
    beats = plan_beats()
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order",
          [z[0] for z in beats] == list(spoken))
    check("plan", "16 to 22 beats", 16 <= len(beats) <= 22)
    pairs = 0
    for beat, english, screen, _ in beats:
        at_en = at_hy = -1
        found = re.findall(r'"([^"]+)" \[([^\]]+)\]', screen)
        check(beat, f"{len(found)} anchors", len(found) >= 3)
        for en, hy in found:
            pairs += 1
            i, j = english.find(en, at_en + 1), spoken.get(beat, "").find(hy, at_hy + 1)
            if i < 0 or j < 0:
                check(beat, f'anchor "{en}" [{hy}]: missing or out of order in the '
                            f'{" and the ".join(z for z, bad in (("English", i < 0), ("Armenian", j < 0)) if bad)}', False)
            at_en, at_hy = max(at_en, i), max(at_hy, j)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 80)


def clock(s):
    return f"{int(round(s)) // 60}:{int(round(s)) % 60:02d}"


MOVES = [                                                   # from this phrase, to the end of that one, least seconds
    ("slide", "սահեցնենք վեր", "մնաց մեկը", 12),
    ("tilt", "Լարն իջնում է", "պառկեց առանցքի վրա", 11),
    ("count_answer", "Սահեցնենք լարը վեր", "երկու գագաթը", 3),
    ("count_answer", "սահեցնել նաև ներքև", "մեկ կետ", 2.5),
    ("cube", "երեք իքս քառակուսի", "արմատ երեքում", 3),
    ("break_answer", "Կլորացնենք անկյունը", "կհայտնվի", 4),
]


def timing(spoken):
    now = last = 0.0
    plan = PLAN.read_text(encoding="utf-8")
    for beat, words in spoken.items():
        now += len(words) / RATE * 60
        if beat in STOPS:
            check(beat, f"stop {clock(now - last)} after the one before (at most 2:30), {STOPS[beat]} s",
                  now - last <= 150 and "Դադար տվեք" in words and 5 <= STOPS[beat] <= 8)
            row = re.search(rf"^\|[^|]+\| `{beat}` \| (\d):(\d\d)[^|]*\|.*\| (\d) s \|$", plan, re.M)
            check(beat, "the table of the stops in PLAN.md says the same", row and int(row[3]) == STOPS[beat]
                  and abs(int(row[1]) * 60 + int(row[2]) - (now - last)) <= 2)
            now += STOPS[beat]
            last = now
        now += HOLDS.get(beat, 0)
    check("stops", f"{len(STOPS)} stops, at least four; no other beat asks for a pause", len(STOPS) >= 4 and
          {z for z in spoken if "Դադար տվեք" in spoken[z]} == set(STOPS))
    size = sum(map(len, spoken.values()))
    check("length", f"{len(spoken)} beats, {size} characters, {clock(size / RATE * 60)} of voice, {clock(now)} with "
                    f"{sum(STOPS.values())} s of stops and {sum(HOLDS.values())} s of holds: 7 to 9 minutes", 420 <= now <= 540)
    check("length", "PLAN.md says the same", all(z in plan for z in (f"{size} Armenian characters", clock(size / RATE * 60), clock(now))))
    for beat, first, end, need in MOVES:
        i = spoken[beat].find(first)
        j = spoken[beat].find(end, i)
        have = (j + len(end) - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"{have:.1f} s of words over a move that needs {need} s", have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    spoken = {z["key"]: z["text"] for z in json.loads(NARRATION.read_text(encoding="utf-8"))}
    for part in (roads, sine_and_parabola, rolle, tilt, broken, task, plan_formulas):
        part()
    for part in (voice, anchors, timing):
        part(spoken)
    print(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    for beat, what in fails:
        print(f"  FAILED [{beat}] {what}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
