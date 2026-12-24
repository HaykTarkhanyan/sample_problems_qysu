"""The numbers, anchors, stops and length of the video on Weierstrass's theorems (ma_extremes), beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/extremes/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here, exactly (fractions, polynomials as lists of coefficients);
     `show()` registers the string a screen may carry;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat, and none is missing;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages; the stops, their pauses and that
     nothing said or shown before them answers them; the closing question stays open; the big moves; the length at 710
     characters a minute with every pause, hold and beat gap.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from math import atan, cos, pi
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_extremes.hy.json"
KEY = "ma_extremes"
RATE = 710                                                  # characters a minute
FAST = 750                                                  # the silent draft clips (draft_narration.py), for the moves
PAUSE = {"slip_ask": 6, "open_ask": 7, "break_ask": 8, "step_ask": 7, "box_ask": 8, "task_ask": 8}
HOLD = {"climb": 1, "land": 2, "task_answer": 1, "closing": 2}   # silence after the voice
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


def exact(v):
    """A terminating decimal without rounding, with a comma."""
    v = F(v)
    d = next(d for d in range(20) if (v * 10**d).denominator == 1)
    q = int(v * 10**d)
    return f"{q // 10**d},{q % 10**d:0{d}d}" if d else str(q)


# polynomials as lists of coefficients, lowest power first
def times(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += F(a) * b
    return out


def minus(p, q):
    n = max(len(p), len(q))
    return [F(p[i] if i < len(p) else 0) - F(q[i] if i < len(q) else 0) for i in range(n)]


def slope(p):
    return [F(i * a) for i, a in enumerate(p)][1:]


def at(p, x):
    return sum(F(a) * F(x) ** i for i, a in enumerate(p))


def zero(p):
    return not any(p)


# ---- 1. the mathematics
def joke():
    show("hook", "N ≠ 1 ⇒ N^2 > N", all(n * n > n for n in range(2, 1000)))                     # n^2 - n = n(n - 1) > 0
    show("hook", "N = 1", 1 * 1 == 1)
    show("slip_ask", "2 > 1", 2 > 1)
    show("slip_answer", "N ≠ 1 ⇒ N^2 > N", all(n * (n - 1) == n * n - n > 0 for n in range(2, 1000)))
    show("slip_answer", "N + 1 > N", all(n + 1 > n for n in range(1, 1000)))


SIDE = 12
V = times([0, 1], times([SIDE, -2], [SIDE, -2]))            # s (12 - 2s)^2


def box():
    show("box", "V(s) = s(12 - 2s)^2", V == [0, 144, -48, 4])
    show("box", "12")
    show("box", "0 < s < 6", all(SIDE - 2 * F(k, 10) > 0 for k in range(1, 60)) and SIDE - 2 * 6 == 0)
    show("box", "V'(s) = 0")
    show("box_ask", "V(s) = s(12 - 2s)^2")
    show("box_ask", "0 < s < 6")
    show("box_ask", "0 <= s <= 6")
    show("box_ask", "V(0) = V(6) = 0", at(V, 0) == at(V, 6) == 0)
    show("box_ask", "V'(s) = 12(6 - s)(2 - s)", zero(minus(slope(V), times([12], times([6, -1], [2, -1])))))
    show("box_answer", "s = 2", [s for s in range(1, 6) if at(slope(V), s) == 0] == [2])
    show("box_answer", "V(2) = 2 · 8 · 8 = 128", SIDE - 2 * 2 == 8 and 2 * 8 * 8 == at(V, 2) == 128)
    show("box_answer", "V = 128", at(V, 2) == 128)
    show("box_answer", "0 < 2 < 6", 0 < 2 < 6)
    check("box_ask", "the likely wrong ones: 2 · 10 · 10 = 200, 2 · 12 · 12 = 288; 6 is a zero of the formula too", 2 * (SIDE - 2) ** 2 == 200 and 2 * SIDE**2 == 288 and at(slope(V), 6) == 0)
    check("box_answer", "128 - V(s) = 4 (s - 2)^2 (8 - s), so V <= 128 on [0; 6], equal only at 2",
          zero(minus(minus([128], V), times([4], times(times([-2, 1], [-2, 1]), [8, -1])))))
    check("box", "low at s = 0,5 (base 11), narrow at s = 5 (base 2)", SIDE - 2 * F(1, 2) == 11 and SIDE - 2 * 5 == 2)


def line():
    show("open_ask", "f(x) = x")
    show("open_ask", "0 < x < 1")
    show("open_ask", "1")
    show("open_ask", "0,999…")
    show("climb", "x < (x + 1)/2 < 1", all(x < (x + 1) / 2 < 1 for x in (F(k, 97) for k in range(1, 97))))
    x = F(9, 10)
    for k, text in enumerate(["0,9", "0,95", "0,975", "0,9875"]):
        show("climb", text, exact(x) == text and 1 - x == F(1, 10) / 2**k)
        step = (x + 1) / 2
        check("climb", f"after hop {k + 1} the picture enlarged two times about (1, 1) shows the point at its old place", 2 * (1 - step) == 1 - x)
        x = step
    show("climb", "sup_{(0; 1)} f = 1", all(F(k, k + 1) < 1 and 1 - F(k, k + 1) == F(1, k + 1) for k in range(1, 200)))
    show("climb", "f(x) = x < 1")
    nines = [F(10**k - 1, 10**k) for k in range(1, 15)]
    check("climb", "finitely many nines: one more nine is larger, and all are below 1", all(a < b < 1 for a, b in zip(nines, nines[1:])))
    show("climb", "0,9…9 < 1", all(a < 1 for a in nines))
    show("climb", "0,(9) = 1", F(9, 10) / (1 - F(1, 10)) == 1)                                     # geometric series
    show("theorem", "f(1) = 1")
    show("theorem", "m = f(d) <= f(x) <= f(c) = M", all(0 <= F(k, 100) <= 1 for k in range(101)))  # in the picture d = 0, c = 1
    show("theorem", "x ∈ [a; b]")


def jump():
    def g(x, last=F(0)):
        return F(x) if x != 1 else F(last)
    grid = [F(k, 1000) for k in range(1001)]
    show("break_ask", "f(x) = x", all(g(p) == p for p in grid[:-1]))
    show("break_ask", "f(1) = ?")
    check("break_ask", "f(1) >= 1 gives a largest value, f(1) itself: 1 and 2 among them", all(max(g(p, w) for p in grid) == w for w in (1, F(3, 2), 2, 5)))
    check("break_ask", "f(1) < 1 gives none: (x + 1)/2 lies above every value x, and above f(1) as soon as x > 2 f(1) - 1",
          all(g((p + 1) / 2, w) > g(p, w) for w in (-1, 0, F(1, 2), F(99, 100)) for p in grid[:-1]) and all(2 * F(w) - 1 < 1 for w in (-1, 0, F(1, 2), F(99, 100))))
    show("break_answer", "f(1) < 1", all(max(g(p, F(1, 2)) for p in grid[:k]) < max(g(p, F(1, 2)) for p in grid[:k + 1]) for k in (500, 700, 999)))
    for w in (1, 2):
        show("break_answer", f"f(1) = {w}", g(1, w) == w)
        show("break_answer", f"max f = {w}", max(g(p, w) for p in grid) == w)
    show("break_answer", "f(1) = 0", g(1) == 0)
    show("break_answer", "f([0; 1]) = [0; 1)", all(0 <= g(p) < 1 for p in grid) and {g(p) for p in grid} == set(grid[:-1]))
    points = [F(n, n + 1) for n in range(1, 400)]
    show("step_ask", "x_n = f(x_n) = n/(n + 1)", all(g(p) == p for p in points))
    show("step_ask", "f(1) = 0", g(1) == 0)
    show("step_ask", "x_{n_k} → c")
    show("step_ask", "c ∈ [0; 1]")
    show("step_ask", "f(x_{n_k}) → f(c)")
    check("step_ask", "f(x_n) > 1 - 1/n for x_n = n/(n + 1), so these are points the proof may choose", all(g(p) > 1 - F(1, n) for n, p in enumerate(points, 1)))
    show("step_answer", "c = 1")
    show("step_answer", "n/(n + 1) → 1 ≠ 0 = f(1)", all(1 - p == F(1, n + 1) for n, p in enumerate(points, 1)) and g(1) == 0)
    show("step_answer", "c ∈ (0; 1)")
    show("step_answer", "c ∈ R")
    show("step_answer", "1 ∉ (0; 1)", not 0 < 1 < 1)
    show("step_answer", "0 ∉ (0; 1]", not 0 < 0 <= 1)
    show("step_answer", "arctan x < π/2", all(atan(k) < pi / 2 for k in range(-400, 400)))
    show("step_answer", "arctan n → π/2", all(pi / 2 - 1 / n < atan(n) for n in range(1, 400)))
    show("step_answer", "x_n = n → +∞")


def hills():
    """f(x) = 1 - cos(pi x) on [0,3; 3,8]; the points 1 - 0,42 q^((n-1)/2) for odd n, 3 + 0,3 q^((n-2)/2) for even n, q = 0,62."""
    f = lambda x: 1 - cos(pi * x)
    a, b, top, q = 0.3, 3.8, 2, 0.62
    grid = [a + (b - a) * k / 3500 for k in range(3501)]
    check("upper", "the highest points of the picture are x = 1 and x = 3 with M = 2, the lowest is x = 2 with 0", f(1) == f(3) == top and
          max(map(f, grid)) <= top and min(map(f, grid)) >= 0 and f(2) == 0 and a < 1 < 2 < 3 < b)
    x = [1 - 0.42 * q ** ((n - 1) // 2) if n % 2 else 3 + 0.3 * q ** ((n - 2) // 2) for n in range(1, 40)]
    show("upper", "M = sup_{[a; b]} f")
    show("upper", "f(x) <= M")
    show("upper", "f(x_n) > M - 1/n", all(f(p) > top - 1 / n and a <= p <= b for n, p in enumerate(x, 1)))
    check("upper", "and for every larger n: M - f <= (pi d)^2 / 2, which falls by q^2 = 0,38 a step, faster than 1/n", (pi * 0.42 * q**19) ** 2 / 2 < 1 / 39 and q**2 < 39 / 41)
    show("gather", "a <= x_n <= b", all(a <= p <= b for p in x))
    show("gather", "x_{n_k} → c", all(p < r < 1 for p, r in zip(x[::2], x[2::2])))                   # the odd ones climb the left hill
    show("gather", "a <= x_{n_k} <= b ⇒ a <= c <= b")
    check("gather", "x_1 to x_8 lie left, right, left, right", [p < 2 for p in x[:8]] == [True, False] * 4)
    show("land", "f(x_{n_k}) → f(c)")
    show("land", "0 <= M - f(x_{n_k}) < 1/n_k → 0", all(0 <= top - f(p) < 1 / n for n, p in list(enumerate(x, 1))[::2]))
    show("land", "f(x_{n_k}) → M", all(f(p) < f(r) < top for p, r in zip(x[:15:2], x[2:15:2])))
    show("land", "f(c) = M", f(1) == top)


def no_bound():
    show("bounded", "f(x_n) > n")
    show("bounded", "f(x_{n_k}) → f(c)")
    show("bounded", "f(x_{n_k}) > n_k → +∞")
    values = [F(k, 7) for k in (-9, 3, 12, 5)]
    show("bounded", "(-f)(d) = max(-f) ⇒ f(d) = min f", max(-v for v in values) == -min(values))


S = times([0, 1], [10, -1])                                 # x (10 - x)


def fence():
    show("task_ask", "20")
    show("task_ask", "S(x) = x(10 - x)", S == [0, 10, -1] and all(2 * (x + (10 - x)) == 20 for x in range(1, 10)))
    show("task_ask", "S'(x) = 10 - 2x", slope(S) == [10, -2])
    show("task_ask", "0 < x < 10")
    check("task_ask", "the rectangle of the picture, 2 by 8, has the perimeter 20", 2 * (2 + 8) == 20)
    show("task_answer", "25", at(S, 5) == 25)
    show("task_answer", "S(0) = S(10) = 0", at(S, 0) == at(S, 10) == 0)
    show("task_answer", "S(1) = 9 > 0", at(S, 1) == 9)
    show("task_answer", "10 - 2x = 0 ⇒ x = 5", at(slope(S), 5) == 0)
    show("task_answer", "S(5) = 25", 5 * 5 == at(S, 5) == 25)
    show("task_answer", "5 ∈ (0; 10)", 0 < 5 < 10)
    check("task_answer", "25 - S(x) = (x - 5)^2, so 25 is the largest value on (0; 10) too, only at 5", zero(minus(minus([25], S), times([-5, 1], [-5, 1]))))


def cards():
    show("takeaway", "m = f(d) <= f(x) <= f(c) = M")
    show("takeaway", "x ∈ [a; b]")
    show("takeaway", "N = 1")
    show("closing", "1")
    dent = [(F(0), F(0)), (F(3), F(0)), (F(3), F(3)), (F(3, 2), F(2)), (F(0), F(3))]
    flipped = [p if p != (F(3, 2), F(2)) else (F(3, 2), F(4)) for p in dent]                        # reflected in the line y = 3
    pairs = lambda p: list(zip(p, p[1:] + p[:1]))
    sides = lambda p: [(u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2 for u, v in pairs(p)]
    area = lambda p: abs(sum(u[0] * v[1] - v[0] * u[1] for u, v in pairs(p))) / 2
    check("closing", f"flipping a dent keeps every side and makes the area larger, here {area(dent)} to {area(flipped)}", sides(dent) == sides(flipped) and area(dent) < area(flipped))


# ---- 3. the voice
NINES = "0,999…"
WORDS = {"զրո ամբողջ, ինը, ինը, ինը": NINES, "զրո ամբողջ ինը տասնորդական": F(9, 10), "հարյուր քսանութ": 128, "երկու հարյուր": 200,
         "քսանհինգ": 25, "տասներկու": 12, "քսան": 20, "տասը": 10, "տասն": 10, "ութ": 8, "վեց": 6, "հինգ": 5, "չորս": 4, "երեք": 3, "երկու": 2,
         "մեկ": 1, "զրո": 0}
ENDING = r"(?:ը|ն|ի|ով|ից|ում|յից|յի|յին|յով|յում|ին|սը|սն|սի|սից)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|իննսուն|տաս|քսան|երեսուն|քառասուն|հիսուն|"
                       r"վաթսուն|յոթանասուն|հարյուր|հազար|միլիոն|կես|քառորդ|կրկնակի)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում"}                    # "in the comments"


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    want = {
        "hook": [1, 1, 1],                                  # the largest is one; if it is not one; so N is one
        "slip_ask": [2, 1, 4, 1],                           # 2 > 1; one of the four lines
        "slip_answer": [1],
        "box": [4, 0],                                      # four squares; derivative zero
        "open_ask": [0, 1, 1, NINES],
        "climb": [1, F(9, 10), 2, 1, 1],                    # the midpoint of x and 1; 0,9; two times; one is ahead; one is the bound
        "theorem": [1, 3],
        "break_ask": [],
        "break_answer": [1, 1, 2, 0, 1, 1],                 # below 1; 1; 2; zero; towards 1; 1 is no value
        "upper": [3, 1],                                    # three conditions; one over n
        "gather": [],
        "land": [2],                                        # two numbers, f(c) and M
        "step_ask": [0],
        "step_answer": [1, 1, 0],
        "bounded": [1, 2, 3],
        "box_ask": [0, F(SIDE, 2), 0, 0],                   # 0 to 6; volume 0; derivative 0
        "box_answer": [2, 2, SIDE - 4, SIDE - 4, at(V, 2), 0, at(V, 2)],
        "task_ask": [20, F(20, 2), 0, 10],
        "task_answer": [at(S, 5), 0, 5],
        "takeaway": [1, 1],                                 # one of the conditions; the joke
        "closing": [1],
    }
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        check(beat, f"voice: {', '.join(map(str, got)) or 'no number'}", got == want.get(beat))


# ---- 4. the plan against the narration
def table(marker, columns):
    """The rows of the table that follows <!-- marker --> in PLAN.md, header and rule left out; a pipe in a formula is \\|."""
    lines = PLAN.read_text(encoding="utf-8").split(f"<!-- {marker} -->")[1].strip().splitlines()
    rows = []
    for one in lines:
        if not one.startswith("|"):
            break
        cells = [c.strip().replace("\0", "|") for c in one.replace("\\|", "\0").strip().strip("|").split("|")]
        if len(cells) != columns:
            raise ValueError(f"{len(cells)} cells instead of {columns}: {one[:80]}")
        rows.append(cells)
    return rows[2:]


# what would answer a stop, and the beat that may say or show it first
SPOILERS = [("գոյություն", "slip_answer"), ("միջնակետ", "climb"), ("վերին եզր", "climb"), ("անընդհատությ", "break_answer"), ("մեկից փոքր", "break_answer"),
            ("Առանց անընդհատության", "step_answer"), ("արկտանգենս", "step_answer"), ("հարյուր քսանութ", "box_answer"), ("ոչ թե թեկնածու", "box_answer"),
            ("երաշխավորված", "takeaway"), ("ոչինչ չի ասում", "task_answer"), ("քսանհինգ", "task_answer"), ("շրջանագիծ", "closing")]
SCREEN_SPOILERS = [("exist", "slip_answer"), ("N + 1", "slip_answer"), ("(x + 1)/2", "climb"), ("sup_", "climb"), ("(1, 0)", "break_answer"), ("(1, 2)", "break_answer"),
                   ("f(1) = 0", "break_answer"), ("c = 1`", "step_answer"), ("≠ 0 = f(1)", "step_answer"), ("arctan", "step_answer"), ("128", "box_answer"), ("s = 2", "box_answer"),
                   ("V(2)", "box_answer"), ("S(5)", "task_answer"), ("no guarantee", "task_answer"), ("x = 5", "task_answer"), ("circle", "closing")]


def plan_against_voice(text):
    rows = table(f"beats:{KEY}", 4)
    keys = [r[0].strip("`") for r in rows]
    check("plan", f"the {len(keys)} beats of PLAN.md are the beats of the narration, in this order", keys == list(text))
    check("plan", "16 to 22 beats", 16 <= len(keys) <= 22)
    pairs = items = 0
    for key, (_, english, screen, numbers) in zip(keys, rows):
        place = [-1, -1]
        found = re.findall(r'"([^"]+)" \[([^\]]+)\]', screen)
        pairs += len(found)
        for en, hy in found:
            now = [english.find(en, place[0] + 1), text[key].find(hy, place[1] + 1)]
            if min(now) < 0:
                check(key, f'anchor "{en}" [{hy}] missing or out of order in '
                           f'{" and ".join(w for w, i in zip(("the English", "the Armenian"), now) if i < 0)}', False)
            place = [max(a, b) for a, b in zip(place, now)]
        check(key, f"{len(found)} anchors in both languages, every numbered step starts at one", len(found) >= 4
              and len(re.findall(r"(?:^|<br>)\d+\. ", screen)) == len(re.findall(r'(?:^|<br>)\d+\. At "', screen)) >= 4)
        listed = set(re.findall(r"`([^`]+)`", numbers))
        items += len(listed)
        if listed != shown.get(key, set()):
            check(key, f"last column and computed items differ: {sorted(listed ^ shown.get(key, set()))}", False)
        pause = re.findall(r"\[Դադար տվեք\] the pause sign; after the last syllable the ring: (\d+) s of thinking time", screen)
        if key in PAUSE:
            check(key, f"the sign comes with the words, the ring after the last syllable, {PAUSE[key]} s, as the last step", pause == [str(PAUSE[key])]
                  and found[-1][1] == "Դադար տվեք")
        hold = [h.replace(",", ".") for h in re.findall(r"\*\*Hold (\d+(?:,\d)?) s\*\*", screen)]
        check(key, f"silent hold in PLAN.md: {hold[0] if hold else 'none'}", hold == ([f"{HOLD[key]:g}"] if key in HOLD else []))
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")
    for words, first in SCREEN_SPOILERS:
        early = [k for k, r in zip(keys[:keys.index(first)], rows) if words in " ".join(r[1:])]
        check(first, f"'{words}' is neither said (English) nor shown before this beat{': ' + str(early) if early else ''}", not early)
    last = " ".join(rows[-1])
    check("closing", "existence is neither said nor shown beside the open question", "exist" not in last and "գոյություն" not in text["closing"])
    check("closing", "the takeaway card stays to the last frame, without its line 3", "stays to the last frame with its lines 1 and 2 only" in last)


def seconds(s):
    return len(s) / RATE * 60


def stops_and_length(text):
    order = list(text)
    for words, first in SPOILERS:
        early = [k for k in order[:order.index(first)] if words.lower() in text[k].lower()]
        check(first, f"«{words}» is not said before this beat{': ' + str(early) if early else ''}", not early)
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table(f"stops:{KEY}", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four", {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
    check("stops", "«Դադար տվեք» is said in these beats only", [k for k, t in text.items() if "Դադար տվեք" in t] == list(PAUSE))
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


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "Չորրորդ", None, 1.8),                                          # N slides to 1
    ("box", "կտրում ենք չորս", "Եթե դրանք փոքր", 3.0),                       # cut, then fold
    ("box", "տուփը ցածր է", "Ո՞ր տուփի", 2.4),                               # s down, then up
    ("climb", "միջնակետն", "Սկսենք զրո", 2.4),                               # two arrows, the inequality
    ("climb", "Սկսենք զրո", "Բարձրանանք միջնակետ", 2.4),                     # the point goes to 0,9, the picture comes closer
    ("climb", "Բարձրանանք միջնակետ", "ամեն ինչ նույնն է", 0.8 + 1.7),        # the first pair, slow
    ("climb", "Էլ ավելի մոտ", "երբեք չի հասնում", 0.6 + 0.9 + 0.2),              # the third pair; the second one starts 0,3 s before its words
    ("climb", "Մեկն արժեքների", None, 3.5),                                  # the line and its formulas
    ("theorem", "Հիմա ներառենք ծայրերը", "Վայերշտրասի", 1.2 + 1.4 + 0.6),    # back to full size, the run, the landing
    ("theorem", "երեք պայման", None, 3.0),                                   # three chips, one by one
    ("break_answer", "Մեկը կլրացներ", "Վերցնենք զրո", 2.4),                  # the dot at 1, then at 2
    ("upper", "Ընտրենք այդպիսի", None, 1.8),                                 # four points, one by one
    ("gather", "կետերը ցատկոտում", "Առաջին քայլ", 1.8),                      # four more
    ("gather", "ձգտում է մի ցե", "Երկրորդ քայլ", 1.4),                       # the chosen ones light up
    ("land", "Սահմանը միակն է", "Այս անգամ", 1.5),
    ("step_answer", "արժեքները ձգտում են", "իսկ ցե կետում", 1.5),            # the points light up towards the ring
    ("step_answer", "բաց միջակայքը", "Իսկ արկտանգենսի", 3.0),                # the end goes
    ("step_answer", "արկտանգենսի դեպքում", None, 5.0),                       # the new graph, the points
    ("bounded", "մեծ են մեկից", "Նույն քայլերով", 2.4),                      # four levels, four points
    ("box_answer", "ոչ թե թեկնածու", None, 5.0),                             # the graph from 0 to 6 with the box beside it
    ("task_answer", "միակ թեկնածուն", "այն մնում է", 1.5),                   # the graph and the square
    ("task_answer", "մեր առաջին", None, 4.0),                                # the first example, its end is taken away
    ("closing", "կարելի է փոխել", "Ի՞նչ է դեռ", 3.0),                        # the dent flips outwards
]


def moves(text):
    for beat, a, b, need in MOVES:
        s = text[beat]
        i, j = s.find(a), s.find(b) if b else len(s)
        have = len(s[i:j]) / FAST * 60 + (0 if b else HOLD.get(beat, 0) + PAD)
        check(beat, f"about {have:.1f} s for a move that needs {need:.1f} s", 0 <= i < j and have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    check("voice", "no Latin letter and no digit in the narration", not re.search(r"[A-Za-z0-9]", "".join(text.values())))
    for part in (joke, box, line, jump, hills, no_bound, fence, cards):
        part()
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
