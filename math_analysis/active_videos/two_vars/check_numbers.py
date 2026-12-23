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
- the stops: at least four, none more than 2:30 after the one before, the times in the plan's table; the length;
- enough words over the big moves.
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


# every entry of the last column of the table, with its computation ------------------------------------------------------

def numbers():
    kx = k * x
    half, R = sp.Rational(1, 2), sp.Rational
    return {
        "definition": {
            "u = 1/2 + 3x/10 + y²/5": sheet.subs({x: 0, y: 0}) == half,
            "ε = 1/5": True, "δ = 1 fails": not sheet_fits(1, R(1, 5)), "δ = 1/2 fits": sheet_fits(half, R(1, 5)),
            "ε = 1/10": True, "δ = 1/4 fits": sheet_fits(R(1, 4), R(1, 10)),
        },
        "axes": {"f = xy/(x² + y²)": True, "y = 0: 0": on(f, 0) == 0, "x = 0: 0": f.subs(x, 0) == 0},
        "choose_ask": {"y = 2x": True},
        "choose_answer": {
            "x² + 4x² = 5x²": same(x**2 + (2 * x)**2, 5 * x**2),
            "2x²/(5x²) = 2/5": on(f, 2 * x) == R(2, 5) and same(x * 2 * x, 2 * x**2),
            "y = kx: k/(1 + k²)": same(on(f, kx), k / (1 + k**2)),
            "k = 1: 1/2": on(f, x) == half, "k = 3: 3/10": on(f, 3 * x) == R(3, 10),
            "k = -1: -1/2": on(f, -x) == -half, "k = 1/2: 2/5": on(f, x / 2) == R(2, 5),
        },
        "turn": {
            "sin(2t)/2": same(polar(f), sp.sin(2 * t) / 2),
            **{f"t = {d}°: {v}": sp.sin(2 * sp.pi * d / 180) / 2 == R(v)
               for d, v in ((0, "0"), (45, "1/2"), (90, "0"), (135, "-1/2"))},
        },
        "no_limit": {
            "ε = 1/4": True, "2ε = 1/2": 2 * F(1, 4) == F(1, 2), "1/2 - (-1/2) = 1": F(1, 2) - F(-1, 2) == 1,
            "1 > 1/2": 1 > F(1, 2), "y = x: 1/2": on(f, x) == half, "y = -x: -1/2": on(f, -x) == -half,
        },
        "lines": {
            "g = x²y/(x⁴ + y²)": True, "y = 0: 0": on(g, 0) == 0, "x = 0: 0": g.subs(x, 0) == 0,
            "y = kx: kx/(x² + k²) → 0": same(on(g, kx), k * x / (x**2 + k**2))
            and all(sp.limit(on(g, n * x), x, 0) == 0 for n in (1, half, -1, 7, R(1, 100))),
            "x = 0,1: 0,099": dec(at(g, "1/10", "1/10"), 3) == "0,099",
            "x = 0,01: 0,010": dec(at(g, "1/100", "1/100"), 3) == "0,010",
        },
        "slip_answer": {"y = x²": True, "y² = x⁴": same((x**2)**2, x**4)},
        "parabola": {"x⁴/(2x⁴) = 1/2": on(g, x**2) == half and same(x**4 + (x**2)**2, 2 * x**4),
                     "y = x²: 1/2": on(g, x**2) == half},
        "crest": {
            "x = k: k²/(2k²) = 1/2": same(on(g, kx).subs(x, k), half),
            "k = 0,8: distance 1,02": dec(sp.sqrt(R(8, 10)**2 + R(8, 10)**4), 2) == "1,02",
            "k = 0,1: distance 0,10": dec(sp.sqrt(R(1, 10)**2 + R(1, 10)**4), 2) == "0,10",
        },
        "bound_ask": {"h = x²y/(x² + y²)": True, "y = 0: 0": on(h, 0) == 0, "x = 0: 0": h.subs(x, 0) == 0,
                      "h = y · x²/(x² + y²)": same(h, y * (x**2 / (x**2 + y**2)))},
        "bound_answer": {
            "x²/(x² + y²) ≤ 1": same(1 - x**2 / (x**2 + y**2), y**2 / (x**2 + y**2)),       # the rest is not negative
            "abs(h) ≤ abs(y) ≤ r": all(abs(F_["h"](a, b)) <= abs(b) and b * b <= a * a + b * b for a, b in GRID),
        },
        "cones": {
            "-r ≤ h ≤ r": all(F_["h"](a, b)**2 <= a * a + b * b for a, b in GRID),
            **{f"ε = {e}: δ = {e}": all(abs(F_["h"](a, b)) < F(e.replace(",", ".")) for a, b in GRID
                                        if a * a + b * b < F(e.replace(",", "."))**2) for e in ("0,5", "0,2")},
        },
        "task_ask": {"p = (x² - y²)/(x² + y²)": True, "q = x³/(x² + y²)": True},
        "task_answer": {
            "y = 0: 1": on(p, 0) == 1, "x = 0: -1": sp.simplify(p.subs(x, 0)) == -1,
            "y = ±x: 0": on(p, x) == 0 and on(p, -x) == 0, "q = x · x²/(x² + y²)": same(q, x * (x**2 / (x**2 + y**2))),
            "abs(q) ≤ abs(x) ≤ r": all(abs(F_["q"](a, b)) <= abs(a) and a * a <= a * a + b * b for a, b in GRID),
        },
        "takeaway": {"abs(f - A) ≤ r": True},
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
        ("choose_answer", "իր հաստատուն բարձրությունը", "its own constant height", sp.diff(on(f, k * x), x) == 0),
        ("turn", "միշտ հորիզոնական", "always horizontal", sp.diff(polar(f), pos) == 0),
        ("turn", "ամենամեծն է՝ մեկ երկրորդ", "greatest, one half", rim == half and on(f, x) == half),
        ("turn", "մինուս մեկ երկրորդ", "minus one half", on(f, -x) == -half),
        ("turn", "Երկրորդ կես պտույտում նույնն է", "the same", same(polar(f).subs(t, t + sp.pi), polar(f))),
        ("no_limit", "էպսիլոնը մեկ քառորդ. շերտի լայնությունը մեկ երկրորդ", "one quarter: the layer is one half wide",
         2 * F(1, 4) == F(1, 2)),
        ("no_limit", "երկուսը միասին շերտի մեջ չեն տեղավորվում", "the two do not fit", F(1, 2) - F(-1, 2) > 2 * F(1, 4)),
        ("lines", "համարիչը ձգտում է զրոյի, հայտարարը՝ ոչ", "the denominator does not",
         sp.limit(x**2 + k**2, x, 0) == k**2),
        ("slip_answer", "երկու գումարելին հավասար են", "terms of the denominator are equal", same(x**4, (x**2)**2)),
        ("parabola", "Մեկ երկրորդ", "One half", on(g, x**2) == half),
        ("parabola", "դրա կրկնապատիկը", "twice that", same(x**4 + (x**2)**2, 2 * x**4)),
        ("crest", "հատում է ևս մեկ կետում", "at one more point",
         sorted(sp.solve(sp.Eq(3 * x, x**2), x)) == [0, 3] and same((k * x - x**2), x * (k - x))),
        ("crest", "բարձրությունը մեկ երկրորդ է", "the height is one half", same(on(g, k * x).subs(x, k), half)),
        ("crest", "Միայն դրանից հետո", "Only after that",
         same(sp.diff(on(g, k * x), x), k * (k**2 - x**2) / (x**2 + k**2)**2)),       # grows up to x = k, falls from there to 0
        ("bound_answer", "Մեկ", "One", on(x**2 / (x**2 + y**2), 0) == 1),
        ("cones", "հավասար էպսիլոնի", "equal to epsilon", all(F_["h"](a, b)**2 <= a * a + b * b for a, b in GRID)),
        ("task_answer", "տանում է մեկի", "leads to one", on(p, 0) == 1),
        ("task_answer", "մինուս մեկի", "to minus one", sp.simplify(p.subs(x, 0)) == -1),
        ("task_answer", "տարել են զրոյի", "led to zero", on(p, x) == 0 and on(p, -x) == 0),
        ("task_answer", "Երկրորդի սահմանը զրո է", "The limit of the second is zero", same(polar(q), pos * sp.cos(t)**3)),
        ("closing", "Բոլոր ուղիղները տանում են զրոյի", "All lines lead to zero", sp.limit(on(last, 5 * x), x, 0) == 0),
    ]


def claims():
    """What stands behind the pictures and in the text around the table."""
    check("crest", "1/2 is the greatest height of g: (x² - y)² >= 0 gives 2x²y <= x⁴ + y²",
          sp.expand((x**2 - y)**2) == sp.expand(x**4 + y**2 - 2 * x**2 * y))
    check("crest", "the crossing (k, k²) comes closer to the origin when k gets smaller",
          all(F(a, 10)**2 + F(a, 10)**4 < F(a + 1, 10)**2 + F(a + 1, 10)**4 for a in range(1, 12)))
    check("crest", "at k = 0,8 the high point is inside the floor disc of radius 1,25", F(8, 10)**2 + F(8, 10)**4 < F(5, 4)**2)
    check("crest", "at k = 0,1 it is inside the last disc, radius 0,2", F(1, 10)**2 + F(1, 10)**4 < F(2, 10)**2)
    check("cones", "h is a straight ray on every direction: r cos²t sin t", same(polar(h), pos * sp.cos(t)**2 * sp.sin(t)))
    check("takeaway", "the first function is not bounded by the distance: at (1/100, 1/100) it is 1/2",
          at(f, "1/100", "1/100") == F(1, 2))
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


def stops_and_length(voice):
    now, since, rows = 0.0, 0.0, []
    for key, text in voice.items():
        now += len(text) / RATE * 60
        if key in PAUSES:
            check(key, "ends with the pause prompt", re.search(r"Դադար տվեք և (մտածեք|հաշվեք)։$", text))
            rows.append((key, clock(now), clock(now - since), PAUSES[key]))
            check(key, f"stop at {clock(now)}, {clock(now - since)} after the one before, pause {PAUSES[key]} s",
                  now - since <= LONGEST_GAP and 5 <= PAUSES[key] <= 8)
            now += PAUSES[key]
            since = now
    check("stops", f"{len(rows)} stops, at least four", len(rows) >= 4)
    others = [key for key, text in voice.items() if "Դադար տվեք" in text and key not in PAUSES]
    check("stops", "no pause prompt outside the stops", not others)
    table = [[c.strip() for c in line.split("|")] for line in PLAN.read_text(encoding="utf-8").splitlines()]
    table = [(c[2].strip("`"), c[4], c[5], int(c[6].split()[0])) for c in table if len(c) == 9 and c[1].isdigit()]
    check("stops", "the table of the stops in PLAN.md has these times", table == rows)
    if table != rows:
        log.error(f"      computed: {rows}")
    size = sum(map(len, voice.values()))
    check("length", f"{size} characters, {clock(size / RATE * 60)} of voice at {RATE} a minute, {clock(now)} with "
                    f"{sum(PAUSES.values())} s of pauses, between 7 and 9 minutes", SHORTEST <= now <= LONGEST)
    check("length", "PLAN.md names this size and this length",
          f"{size} Armenian characters" in PLAN.read_text(encoding="utf-8")
          and f"{clock(size / RATE * 60)} of voice, **{clock(now)} with" in PLAN.read_text(encoding="utf-8"))


# (beat, from the start of these words, to the end of these, least seconds the picture needs there)
MOVES = [
    ("definition", "համապատասխանեցնում է թիվ", "կստացվի մակերևույթ", 5.0),          # camera T to M, posts, sheet
    ("definition", "ամբողջ մակերևույթը պետք է", "շերտի մեջ լինի", 2.5),             # the disc shrinks
    ("turn", "Այն միշտ հորիզոնական է", "մինուս մեկ երկրորդ", 14.0),                   # 0 to 135 degrees with two short stands
    ("turn", "Երկրորդ կես պտույտում", "մակերևույթն է", 6.0),                          # 135 to 360 degrees
    ("no_limit", "Փորձենք սահման գտնել", "մեկ քառորդ", 2.5),                        # camera M to S
    ("no_limit", "Ինչ Ա թիվ էլ", "գոյություն չունի", 5.0),                           # the layer slides
    ("crest", "Ուղիղը մոտեցնենք", "մոտենում է սկզբնակետին", 4.0),                    # k from 0,8 to 0,1
    ("cones", "Ամեն կետից", "դրանց միջև է", 6.0),                                    # camera M to S, two cones
]


def moves(voice):
    for beat, first, end, need in MOVES:
        s = voice[beat]
        i, j = s.find(first), s.find(end)
        have = (j + len(end) - i) / RATE * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s of voice over a move that needs {need} s", have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    log.setLevel(logging.INFO)
    out = logging.StreamHandler(sys.stdout)
    out.setFormatter(logging.Formatter("%(message)s"))
    log.addHandler(out)
    voice = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    claims()
    plan_and_narration(beats_of_plan(), voice)
    stops_and_length(voice)
    moves(voice)
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
