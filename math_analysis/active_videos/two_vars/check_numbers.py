"""The numbers of the video "how many ways lead to a point" (ma_two_vars), checked exactly, beat by beat.

Run from anywhere (about 3 s; needs sympy, so the system Python, not the manim environment):
    python -I math_analysis/active_videos/two_vars/check_numbers.py
Prints one line per check and a summary, writes no file, exits 1 if any check fails.

What is checked:
- every entry in the last column of the beats table in PLAN.md is recomputed here (NUMBERS), and nothing computed here for a
  beat is missing there;
- the numbers and claims of the voice (SPOKEN), tied to the words in both languages;
- the claims behind them: the limits along lines, the ridge of the second surface, the two bounds, delta = eps, the wrong
  answers named in the plan, the closing question (its answer must not stand in the narration or in the plan);
- PLAN.md and the narration: the same beats, every anchor "English" [Armenian] in both texts in the order of the plan;
- the stops: at least four, none more than 2:30 after the one before, the times in the plan's table; the length with every
  pause and every **hold n s** of the plan;
- enough words over the big moves, up to the word at which a move has to be finished; the speed of the turning line.
"""
import json
import logging
import re
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_two_vars.hy.json"
RATE = 710                                                       # Armenian characters a minute, breaks between beats included
PAUSES = {"predict_ask": 6, "choose_ask": 7, "slip_ask": 6, "slip_answer": 5, "bound_ask": 6, "task_ask": 8}
LONGEST_GAP, SHORTEST, LONGEST = 150, 7 * 60, 9 * 60             # seconds

log = logging.getLogger("check_numbers")
fails, done = [], [0]
x, y, k, t, r = sp.symbols("x y k t r", real=True)
pos = sp.symbols("s", positive=True)                             # a distance

f = x * y / (x**2 + y**2)
g = x**2 * y / (x**4 + y**2)
h = x**2 * y / (x**2 + y**2)
p = (x**2 - y**2) / (x**2 + y**2)
q = x**3 / (x**2 + y**2)
last = x * y**3 / (x**2 + y**6)
sheet = sp.Rational(1, 2) + 3 * x / 10 + y**2 / 5                # the neutral surface of `definition`


def check(beat, what, ok):
    ok = bool(ok)
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def same(a, b):
    return sp.simplify(a - b) == 0


def on(fn, way):
    """The function on the way y = way(x), simplified."""
    return sp.simplify(fn.subs(y, way))


def at(fn, a, b):
    """The exact value at a point with rational coordinates."""
    v = fn.subs({x: sp.Rational(a), y: sp.Rational(b)})
    return F(int(v.p), int(v.q))


def polar(fn):
    return sp.simplify(fn.subs({x: pos * sp.cos(t), y: pos * sp.sin(t)}))


def dec(v, digits):
    return f"{float(v):.{digits}f}".replace(".", ",")


def grid(n=41, size=F(5, 4)):
    """Rational points of the square around the picture's disc, without the origin."""
    step = 2 * size / (n - 1)
    pts = [(-size + i * step, -size + j * step) for i in range(n) for j in range(n)]
    return [(a, b) for a, b in pts if (a, b) != (0, 0)]


GRID = grid()
F_ = {"f": lambda a, b: a * b / (a * a + b * b), "g": lambda a, b: a * a * b / (a**4 + b * b),
      "h": lambda a, b: a * a * b / (a * a + b * b), "q": lambda a, b: a**3 / (a * a + b * b)}


def sheet_fits(delta, eps):
    """Is abs(sheet - 1/2) < eps on the whole disc 0 < r < delta? 3x/10 + y²/5 has no critical point (its slope in x is
    3/10), so its extremes over the closed disc lie on the rim; there it is a parabola in x."""
    c = sp.symbols("c", real=True)                               # x on the rim
    up = 3 * c / 10 + (delta**2 - c**2) / 5
    spots = [-delta, delta] + [z for z in sp.solve(sp.diff(up, c), c) if abs(z) <= delta]
    return max(abs(up.subs(c, z)) for z in spots) <= eps         # the rim itself is not in the disc, so <= is enough


def strict(name):
    """abs(fn) <= r everywhere and < eps on the open disc 0 < r < delta = eps, tried for several eps, points on the rim left out."""
    return all(F_[name](a, b)**2 <= a * a + b * b for a, b in GRID) and all(
        abs(F_[name](a, b)) < e for e in (F(1), F(1, 2), F(1, 5)) for a, b in GRID if a * a + b * b < e * e)


# every entry of the last column of the table, with its computation ------------------------------------------------------

def numbers():
    kx = k * x
    half, R = sp.Rational(1, 2), sp.Rational
    return {
        "definition": {
            "u = 1/2 + 3x/10 + y²/5": sheet.subs({x: 0, y: 0}) == half,
            "ε = 1/5": True, "δ = 1 fails": not sheet_fits(1, R(1, 5)), "δ = 1/2 fits": sheet_fits(half, R(1, 5)),
            "ε = 1/10": True, "δ = 1/2 fails": not sheet_fits(half, R(1, 10)), "δ = 1/4 fits": sheet_fits(R(1, 4), R(1, 10)),
            "(0,4; 0): 0,12 above A": sheet.subs({x: R(2, 5), y: 0}) - half == R(12, 100) and R(12, 100) > R(1, 10)
            and R(2, 5) < half,
        },
        "axes": {"f = xy/(x² + y²)": True, "y = 0: 0": on(f, 0) == 0, "x = 0: 0": f.subs(x, 0) == 0},
        "choose_ask": {"y = 2x": True},
        "choose_answer": {
            "x² + 4x² = 5x²": same(x**2 + (2 * x)**2, 5 * x**2),
            "2x²/(5x²) = 2/5": on(f, 2 * x) == R(2, 5) and same(x * 2 * x, 2 * x**2),
            "y = kx: k/(1 + k²)": same(on(f, kx), k / (1 + k**2)),
            "k ≠ 0: k/(1 + k²) ≠ 0": sp.solve(k / (1 + k**2), k) == [0],
        },
        "no_limit": {
            "ε = 1/10": True, "2ε = 1/5": 2 * F(1, 10) == F(1, 5), "2/5 - 0 = 2/5": on(f, 2 * x) - on(f, 0) == R(2, 5),
            "2/5 > 1/5": F(2, 5) > F(1, 5), "y = 0: 0": on(f, 0) == 0, "y = 2x: 2/5": on(f, 2 * x) == R(2, 5),
            "ε = abs(c)/4": F(2, 5) / 4 == F(1, 10) and all(2 * abs(c) / 4 < abs(c) for c in (F(3, 10), F(-1, 2), F(1, 100))),
        },
        "turn": {f"t = {d}°: {v}": same(polar(f), sp.sin(2 * t) / 2) and sp.sin(2 * sp.pi * d / 180) / 2 == R(v)
                 for d, v in ((0, "0"), (45, "1/2"), (90, "0"), (135, "-1/2"), (180, "0"))}
                | {"y = kx: f = k/(1 + k²)": same(on(f, kx), k / (1 + k**2))},
        "lines": {
            "g = x²y/(x⁴ + y²)": True, "y = 0: 0": on(g, 0) == 0, "x = 0: 0": g.subs(x, 0) == 0,
            "y = kx: kx/(x² + k²) → 0": same(on(g, kx), k * x / (x**2 + k**2))
            and all(sp.limit(on(g, n * x), x, 0) == 0 for n in (1, half, -1, 7, R(1, 100))),
            "x² + k² → k² > 0": sp.limit(x**2 + k**2, x, 0) == k**2,
        },
        "slip_answer": {"y = x²": True, "y² = x⁴": same((x**2)**2, x**4)},
        "parabola": {"x⁴/(2x⁴) = 1/2": on(g, x**2) == half and same(x**4 + (x**2)**2, 2 * x**4),
                     "y = x²: 1/2": on(g, x**2) == half},
        "crest": {
            "g(k, k²) = k⁴/(2k⁴) = 1/2": same(g.subs({x: k, y: k**2}), half) and same(k**4 + (k**2)**2, 2 * k**4),
            "(k, k²) → (0, 0)": sp.limit(k, k, 0, "+") == 0 and sp.limit(k**2, k, 0, "+") == 0,
            "k = 0,8": F(8, 10)**2 + F(8, 10)**4 < F(5, 4)**2, "k = 0,05": True,
        },
        "bound_ask": {"h = x²y/(x² + y²)": True, "y = 0: 0": on(h, 0) == 0, "x = 0: 0": h.subs(x, 0) == 0,
                      "h = y · x²/(x² + y²)": same(h, y * (x**2 / (x**2 + y**2)))},
        "bound_answer": {
            "y = 0, x ≠ 0: x²/(x² + y²) = 1": on(x**2 / (x**2 + y**2), 0) == 1,
            "0 ≤ x²/(x² + y²) ≤ 1": same(1 - x**2 / (x**2 + y**2), y**2 / (x**2 + y**2)),   # both shares are squares
            "abs(h) ≤ abs(y) ≤ r": all(abs(F_["h"](a, b)) <= abs(b) and b * b <= a * a + b * b for a, b in GRID),
        },
        "cones": {
            "-r ≤ h ≤ r": all(F_["h"](a, b)**2 <= a * a + b * b for a, b in GRID),
            "0 < r < δ = ε ⇒ abs(h) ≤ r < ε": strict("h"),
            **{f"ε = {e}: δ = {e}": all(abs(F_["h"](a, b)) < F(e.replace(",", ".")) for a, b in GRID
                                        if a * a + b * b < F(e.replace(",", "."))**2) for e in ("0,5", "0,2")},
        },
        "task_ask": {"p = (x² - y²)/(x² + y²)": True, "q = x³/(x² + y²)": True},
        "task_answer": {
            "y = 0: 1": on(p, 0) == 1, "x = 0: -1": sp.simplify(p.subs(x, 0)) == -1,
            "q = x · x²/(x² + y²)": same(q, x * (x**2 / (x**2 + y**2))),
            "0 < r < δ = ε ⇒ abs(q) ≤ r < ε": strict("q"),
            "abs(q) ≤ abs(x) ≤ r": all(abs(F_["q"](a, b)) <= abs(a) and a * a <= a * a + b * b for a, b in GRID),
        },
        "takeaway": {"near the point: abs(f - A) ≤ r": True},
        "closing": {"xy³/(x² + y⁶)": True, "x = 0: 0": last.subs(x, 0) == 0,
                    "y = kx: → 0": same(on(last, kx), k**3 * x**2 / (1 + k**6 * x**4))
                    and all(sp.limit(on(last, n * x), x, 0) == 0 for n in (1, -2, 9))},
    }


# the voice: (beat, Armenian words, English words, is it true?) -----------------------------------------------------------

def spoken():
    half = sp.Rational(1, 2)
    rim = max(abs(sp.sin(2 * sp.pi * d / 180) / 2) for d in range(0, 360, 5))
    return [
        ("choose_answer", "երկու հինգերորդ", "two fifths", on(f, 2 * x) == sp.Rational(2, 5)),
        ("choose_answer", "երկու իքս քառակուսի", "two x squared", same(x * (2 * x), 2 * x**2)),
        ("choose_answer", "հինգ իքս քառակուսի", "five x squared", same(x**2 + (2 * x)**2, 5 * x**2)),
        ("choose_answer", "այն էլ զրո չէ", "it is not zero either", sp.solve(on(f, k * x), k) == [0]),
        ("choose_answer", "երկայնքով բարձրությունը հաստատուն է", "Along each line the height is constant",
         sp.diff(on(f, k * x), x) == 0 and f.subs(x, 0) == 0),
        ("no_limit", "զրոյի և երկու հինգերորդի", "to zero and to two fifths", on(f, 0) == 0 and on(f, 2 * x) == sp.Rational(2, 5)),
        ("no_limit", "էպսիլոնը մեկ տասներորդ. շերտի լայնությունը մեկ հինգերորդ", "one tenth: the layer is one fifth wide",
         2 * F(1, 10) == F(1, 5)),
        ("no_limit", "երկուսը միասին շերտի մեջ չեն տեղավորվում", "the two do not fit", F(2, 5) - 0 >= 2 * F(1, 10)),
        ("turn", "որտեղ բարձրությունը զրո է", "where the height is zero", polar(f).subs(t, 0) == 0),
        ("turn", "միշտ հորիզոնական", "always horizontal", sp.diff(polar(f), pos) == 0),
        ("turn", "Ամենից բարձր է, երբ իգրեկը հավասար է իքսի՝ մեկ երկրորդ", "highest when y equals x: one half",
         rim == half and on(f, x) == half),
        ("turn", "մինուս մեկ երկրորդ", "minus one half", on(f, -x) == -half),
        ("turn", "Ուղղի թողած հետքը", "The trace of the line", same(polar(f).subs(t, t + sp.pi), polar(f))),
        ("lines", "համարիչը ձգտում է զրոյի, հայտարարը՝ ոչ", "the denominator does not",
         sp.limit(k * x, x, 0) == 0 and sp.limit(x**2 + k**2, x, 0) == k**2),
        ("slip_answer", "երկու գումարելին հավասար են", "terms of the denominator are equal", same(x**4, (x**2)**2)),
        ("parabola", "Մեկ երկրորդ", "One half", on(g, x**2) == half),
        ("parabola", "դրա կրկնապատիկը", "twice that", same(x**4 + (x**2)**2, 2 * x**4)),
        ("crest", "հատում է ևս մեկ կետում", "at one more point",
         sorted(sp.solve(sp.Eq(3 * x, x**2), x)) == [0, 3] and same((k * x - x**2), x * (k - x))),
        ("crest", "բարձրությունը մեկ երկրորդ է", "the height is one half", same(on(g, k * x).subs(x, k), half)),
        ("crest", "Ամեն ուղիղ առանձին տանում է զրոյի", "Each line on its own leads to zero",
         all(sp.limit(on(g, n * x), x, 0, d) == 0 for n in (1, 3, -2, sp.Rational(1, 20)) for d in "+-")),
        ("crest", "ցանկացած շրջանի մեջ այդպիսի կետեր կան", "in any disc there are such points",
         sp.limit(sp.sqrt(k**2 + k**4), k, 0, "+") == 0),
        ("bound_answer", "Մեկ", "One", on(x**2 / (x**2 + y**2), 0) == 1),
        ("cones", "Շրջանի ներսում հեռավորությունը փոքր է էպսիլոնից", "Inside the disc the distance is less than epsilon", strict("h")),
        ("task_answer", "տանում է մեկի", "leads to one", on(p, 0) == 1),
        ("task_answer", "մինուս մեկի", "to minus one", sp.simplify(p.subs(x, 0)) == -1),
        ("task_answer", "Երկրորդի սահմանը զրո է", "The limit of the second is zero", same(polar(q), pos * sp.cos(t)**3)),
        ("closing", "Բոլոր ուղիղները տանում են զրոյի", "All lines lead to zero", sp.limit(on(last, 5 * x), x, 0) == 0),
    ]


def claims():
    """What stands behind the pictures and in the text around the table."""
    check("crest", "1/2 is the greatest height of g: (x² - y)² >= 0 gives 2x²y <= x⁴ + y²",
          sp.expand((x**2 - y)**2) == sp.expand(x**4 + y**2 - 2 * x**2 * y))
    check("crest", "the crossing (k, k²) comes closer to the origin when k gets smaller",
          all(F(a, 10)**2 + F(a, 10)**4 < F(a + 1, 10)**2 + F(a + 1, 10)**4 for a in range(1, 12)))
    check("crest", "at k = 0,8 it is on the floor disc of radius 1,25, at k = 0,05 inside a disc of radius 0,1",
          F(8, 10)**2 + F(8, 10)**4 < F(5, 4)**2 and F(5, 100)**2 + F(5, 100)**4 < F(1, 10)**2)
    check("crest", "one half of a slanted line comes to 0 from below: g < 0 at x < 0 on y = x, so no walker 'has to pass' the ridge",
          at(g, "-1/10", "-1/10") < 0 < at(g, "1/10", "1/10"))
    check("no_limit", "the two points at the distance δ/2 lie in the disc and have the heights 0 and 2/5 for every δ",
          all(sp.simplify(f.subs({x: d / 2, y: 0})) == 0
              and sp.simplify(f.subs({x: d / (2 * sp.sqrt(5)), y: 2 * d / (2 * sp.sqrt(5))})) == sp.Rational(2, 5)
              and sp.simplify((d / (2 * sp.sqrt(5)))**2 * 5 - (d / 2)**2) == 0 for d in (1, sp.Rational(1, 5), pos)))
    check("cones", "h is a straight ray on every direction: r cos²t sin t", same(polar(h), pos * sp.cos(t)**2 * sp.sin(t)))
    check("takeaway", "the first function is not bounded by the distance: at (1/100, 1/100) it is 1/2",
          at(f, "1/100", "1/100") == F(1, 2))
    check("stops", "wrong answer of stop 6: p is 0 on y = x and y = -x", on(p, x) == 0 and on(p, -x) == 0)
    check("stops", "wrong answer of stop 2: 2/3 comes from x² + 2x²", sp.simplify(2 * x**2 / (x**2 + 2 * x**2)) == sp.Rational(2, 3))
    check("stops", "wrong answer of stop 4: 1 comes from x⁴ in the denominator only once", sp.simplify(x**4 / x**4) == 1)
    check("closing", "the parabola y = x² gives 0 in the closing question", sp.limit(on(last, x**2), x, 0) == 0)
    check("closing", "the closing question has the answer of the brief (never shown or said)",
          sp.simplify(last.subs(x, y**3)) == sp.Rational(1, 2))
    plain = re.sub(r"\s", "", PLAN.read_text(encoding="utf-8"))
    voice = NARRATION.read_text(encoding="utf-8")
    check("closing", "its answer stands neither in PLAN.md nor in the narration",
          "x=y³" not in plain and "x=y^3" not in plain and "իգրեկի խորանարդ" not in voice)


# the plan and the narration ----------------------------------------------------------------------------------------------

def beats_of_plan():
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan_and_narration(beats, voice):
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order",
          [b[0] for b in beats] == list(voice))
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
    check("plan", f"{seen} entries of the last column recomputed", seen > 40)
    english = {b[0]: b[1] for b in beats}
    for beat, hy, en, true in spoken():
        check(beat, f"said: {en}", true and hy in voice[beat] and en in english[beat])
    pairs = 0
    for beat, en_text, screen, _ in beats:
        i = j = -1
        for en, hy in re.findall(r'"([^"]+)" \[([^\]]+)\]', screen):
            pairs += 1
            a, b = en_text.find(en, i + 1), voice[beat].find(hy, j + 1)
            if a < 0 or b < 0:
                check(beat, f'anchor "{en}" [{hy}] missing or out of order in {"English" if a < 0 else "Armenian"}', False)
            i, j = max(i, a), max(j, b)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 90)


def clock(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def stops_and_length(beats, voice):
    now, since, rows = 0.0, 0.0, []
    holds = {b: sum(float(v.replace(",", ".")) for v in re.findall(r"\*\*hold ([\d,]+) s\*\*", screen)) for b, _, screen, _ in beats}
    check("length", "no other silence is named in the table", not re.search(r"\b[Hh]eld \d|for \d+(,\d)? s\b",
                                                                             " ".join(b[2] for b in beats)))
    for key, text in voice.items():
        now += len(text) / RATE * 60
        if key in PAUSES:
            check(key, "ends with the pause prompt", re.search(r"Դադար տվեք և (մտածեք|հաշվեք)։$", text))
            rows.append((key, clock(now), clock(now - since), PAUSES[key]))
            check(key, f"stop at {clock(now)}, {clock(now - since)} after the one before, pause {PAUSES[key]} s",
                  now - since <= LONGEST_GAP and 5 <= PAUSES[key] <= 8)
            now += PAUSES[key]
            since = now
            asked = next(b[2] for b in beats if b[0] == key)
            check(key, "the plan starts the ring after the last word", f"after the last word the ring, **{PAUSES[key]} s**" in asked)
        now += holds[key]
    check("stops", f"{len(rows)} stops, at least four", len(rows) >= 4)
    others = [key for key, text in voice.items() if "Դադար տվեք" in text and key not in PAUSES]
    check("stops", "no pause prompt outside the stops", not others)
    table = [[c.strip() for c in line.split("|")] for line in PLAN.read_text(encoding="utf-8").splitlines()]
    table = [(c[2].strip("`"), c[4], c[5], int(c[6].split()[0])) for c in table if len(c) == 9 and c[1].isdigit()]
    check("stops", "the table of the stops in PLAN.md has these times", table == rows)
    if table != rows:
        log.error(f"      computed: {rows}")
    size, silent = sum(map(len, voice.values())), sum(holds.values())
    check("length", f"{size} characters, {clock(size / RATE * 60)} of voice at {RATE} a minute, {clock(now)} with "
                    f"{sum(PAUSES.values())} s of pauses and {silent:g} s of holds, between 7 and 9 minutes",
          SHORTEST <= now <= LONGEST)
    named = (f"{len(voice)} beats, {size} Armenian characters. At {RATE} characters a minute {clock(size / RATE * 60)} of voice, "
             f"{sum(PAUSES.values())} s of pauses, {silent:g} s of holds: **{clock(now)}.**").replace("7.5", "7,5")
    flat = re.sub(r"\s+", " ", PLAN.read_text(encoding="utf-8"))
    check("length", "PLAN.md names this size and this length", named in flat)
    if named not in flat:
        log.error(f"      computed: {named}")


# (beat, the move starts at these words, it has to be finished at the start of these, or at the end of the beat, seconds needed)
MOVES = [
    ("definition", "Ֆունկցիայի արժեքը", "կստացվի մակերևույթ", 3.5),                  # camera T to M, posts
    ("definition", "մակերևույթը պետք է", "միայն կենտրոնը", 2.5),                    # the disc shrinks for the first time
    ("definition", "ցանկացած էպսիլոնի", "սահմանն է", 5.0),                           # layer thinner, old disc fails, new disc
    ("choose_answer", "Ամեն ուղղի երկայնքով", None, 2.5),
    ("no_limit", "երկու ճանապարհ տանում են", "զրոյի և", 1.2),                       # the side view dissolves in
    ("no_limit", "Ցանկացած շրջանի մեջ", "Ինչ Ա թիվ էլ", 4.0),                       # the disc shrinks with its two points
    ("no_limit", "Ինչ Ա թիվ էլ", "չեն տեղավորվում", 3.5),                           # the layer slides up and back to the middle
    ("turn", "պտտենք ուղիղը", "Սկսենք իքսերի", 1.9),                                # back to the true heights, nothing turns
    ("crest", "Ուղիղը մոտեցնենք", "Ամեն ուղիղ", 5.0),                               # k from 0,8 to 0,15
    ("crest", "ցանկացած շրջանի մեջ", None, 3.0),                                     # the disc and k down to 0,05
    ("cones", "Ամեն կետից", "երկու կոն", 4.0),                                       # camera M to S, r up and down
    ("cones", "երկու կոն", "Ցանկացած էպսիլոնի", 3.5),                                # half a turn sweeps out both
    ("cones", "Սահմանը զրո է", None, 4.0),                                           # eps and delta shrink, three dots
]
# the turning line: it is at this angle when the voice reaches these words
TURN = [(0, "Ուղիղը միշտ"), (45, "իգրեկը հավասար է իքսի"), (90, "նորից զրո է"), (135, "մինուս մեկ երկրորդ"),
        (180, "ամեն ինչ որոշում")]


def moves(voice):
    for beat, first, end, need in MOVES:
        s = voice[beat]
        i, j = s.find(first), len(s) if end is None else s.find(end)
        have = (j - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s of voice for a move that needs {need} s", have >= need)
    s = voice["turn"]
    for (a, first), (b, end) in zip(TURN, TURN[1:]):
        i, j = s.find(first), s.find(end)
        have = (j - i) / RATE * 60 if 0 <= i < j else 0.01
        check("turn", f"{a}° to {b}° in about {have:.1f} s, {(b - a) / have:.0f}° a second", 5 <= (b - a) / have <= 25)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    log.setLevel(logging.INFO)
    out = logging.StreamHandler(sys.stdout)
    out.setFormatter(logging.Formatter("%(message)s"))
    log.addHandler(out)
    voice = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    claims()
    beats = beats_of_plan()
    plan_and_narration(beats, voice)
    stops_and_length(beats, voice)
    moves(voice)
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
