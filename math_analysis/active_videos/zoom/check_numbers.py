"""The numbers, anchors, stops and length of the microscope video (derivative and differential), beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/zoom/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here, exactly (fractions, `decimal` for roots); `show()` registers the
     string a screen may carry. Also what the eye can and cannot see in the lens, in pixels at 1080p;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat, and none is missing;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages; the stops, their pauses and that
     nothing said or shown before them answers them; the big moves; the length at 710 characters a minute with every pause,
     hold and beat gap.
"""
import json
import re
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import sin
from pathlib import Path

getcontext().prec = 40
ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_zoom.hy.json"
KEY = "ma_zoom"
RATE = 710                                                  # characters a minute
PAUSE = {"predict_ask": 7, "read_ask": 7, "line_ask": 8, "glue_ask": 8, "task_ask": 8}
HOLD = {"zoom": 2, "predict_answer": 1, "line_answer": 1, "task_answer": 2, "closing": 2}      # silence after the voice
PAD = 0.35                                                  # NarratedScene.PAD, after every beat
ZOOMS = [1, 10, 100, 1000]
STEPS = [F(1, z) for z in ZOOMS]
LENS_UP = F(315, 100)                                       # the lens shows 3 steps to each side, 3.15 up and down
PX = 135                                                    # one step is one manim unit: 1080 / 8 pixels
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


def dec(v, digits):
    """Decimal comma, rounded half up."""
    q = int(abs(F(v)) * 10**digits + F(1, 2))
    text = f"{q // 10**digits},{q % 10**digits:0{digits}d}" if digits else str(q)
    return "-" + text if v < 0 else text


def exact(v):
    """A terminating decimal without rounding."""
    v = F(v)
    return next(dec(v, d) for d in range(12) if (v * 10**d).denominator == 1)


def same(p, q, points=(F(-3, 7), F(1, 9), F(2), F(-5), F(11, 3), F(1, 1000))):
    """Two polynomials of degree at most 3 (or fractions of such) in h that agree at six points are the same."""
    return all(p(h) == q(h) for h in points)


def root(v):
    v = F(v)
    return (Decimal(v.numerator) / Decimal(v.denominator)).sqrt()


def quotient(f, x0, h):
    return (f(x0 + h) - f(x0)) / h


def square(x):
    return x * x


# ---- 1. the mathematics
def pitch():
    r, m = Decimal(6371000), Decimal(50)                    # mean radius of the Earth, half a pitch, in metres
    drop = (r - (r * r - m * m).sqrt()) * 1000
    show("hook", "50 m")
    show("hook", "≈ 0,2 mm", round(drop, 1) == Decimal("0.2"))
    check("hook", f"at 50 m the surface is {drop:.4f} mm below the tangent, m^2/(2R) says {m * m / (2 * r) * 1000:.4f}", abs(drop - m * m / (2 * r) * 1000) < Decimal("0.0001"))


def parabola():
    show("lens", "y = x^2")
    show("lens", "x_0 = 1")
    show("lens", "× 1")
    show("lens", "s = 1", STEPS[0] == 1)
    for h, value in zip(STEPS[1:], ("0,1", "0,01")):
        show("lens", value, exact(h) == value)
    for z, h in zip(ZOOMS[1:], STEPS[1:]):
        show("zoom", f"× {z}", h * z == 1)
        show("zoom", exact(h))
    check("zoom", "one step right the parabola is 2 + s steps up: 2 at zoom 1000 to 0,001 step", quotient(square, 1, STEPS[3]) == 2 + F(1, 1000))
    seen = []
    for h in STEPS:                                          # both halves of the lens, where graph and tangent are both inside it
        inside = [F(k, 1000) for k in range(-3000, 3001) if abs(2 * F(k, 1000)) <= LENS_UP and abs(2 * F(k, 1000) + h * F(k, 1000) ** 2) <= LENS_UP]
        seen.append(float(max(h * t * t for t in inside) * PX))
    check("zoom", "largest vertical gap to the tangent inside the lens, pixels at 1080p: " + "; ".join(f"x{z}: {q:.2f}" for z, q in zip(ZOOMS, seen)), True)
    check("zoom", "x10 clearly bent (over 20 px), x100 barely (2 to 5 px), x1000 below one pixel", seen[1] > 20 and 2 < seen[2] < 5 and seen[3] < 1)
    check("zoom", "PLAN.md names these pixels", f"is {seen[1]:.0f} pixels at zoom 10, {dec(F(seen[2]), 1)} at 100 and {dec(F(seen[3]), 1)} at 1000" in " ".join(PLAN.read_text(encoding="utf-8").split()))

    show("quotient", "f(1 + h) - f(1) = 2h + h^2", same(lambda h: square(1 + h) - 1, lambda h: 2 * h + h * h))
    show("quotient", "(2h + h^2)/h = 2 + h", same(lambda h: (2 * h + h * h) / h, lambda h: 2 + h))
    show("quotient", "2 + h → 2")
    show("quotient", "h = s")
    show("quotient", "h = -s")
    for h, right, left in zip(STEPS, ("3", "2,1", "2,01", "2,001"), ("1", "1,9", "1,99", "1,999")):
        show("quotient", right, exact(quotient(square, 1, h)) == right)
        show("quotient", left, exact(quotient(square, 1, -h)) == left)

    show("definition", "f'(x_0) = lim_{h→0} (f(x_0 + h) - f(x_0))/h")
    show("definition", "f'(1) = 2", abs(quotient(square, 1, F(1, 10**12)) - 2) == F(1, 10**12))
    show("definition", "h|h|/h = |h| → 0", all(h * abs(h) / h == abs(h) for q in STEPS for h in (q, -q)))
    show("definition", "|h|/h = 1", all(abs(h) / h == 1 for h in STEPS))
    show("definition", "|h|/h = -1", all(abs(-h) / -h == -1 for h in STEPS))

    show("gap", "(1 + s)^2 - (1 + 2s) = s^2", same(lambda h: (1 + h) ** 2 - (1 + 2 * h), lambda h: h * h))
    show("gap", "s^2/s = s → 0")
    for h, share in zip(STEPS[:3], ("1", "0,1", "0,01")):
        show("gap", share, exact((square(1 + h) - (1 + 2 * h)) / h) == share)

    show("formula", "f(x_0 + h) - f(x_0) = A·h + α(h)·h")
    show("formula", "α(h) → 0")
    show("formula", "(f(x_0 + h) - f(x_0))/h = A + α(h) → A")
    show("formula", "A = f'(x_0)")
    show("formula", "α(h) = (f(x_0 + h) - f(x_0))/h - f'(x_0) → 0")
    show("formula", "df(x_0) = f'(x_0)·h")
    check("formula", "for the parabola at 1: A = 2, α(h) = h, on both sides", all(quotient(square, 1, h) - 2 == h for q in STEPS for h in (q, -q)))
    show("window", "|t·α(st)| → 0", all(abs((square(1 + q * t) - 1) / q - 2 * t) == abs(t * (q * t)) <= 9 * q for q in STEPS for t in (F(-3), F(-1, 2), F(2), F(3))))
    show("window", "|t| <= 3")
    show("window", "A·h + α(h)·h → 0")


def three_graphs():
    show("predict_ask", "x_0 = 0")
    for item in ("|x|", "x|x|", "∛x"):
        show("predict_ask", item)
    for h, share in zip(STEPS, ("1", "0,1", "0,01", "0,001")):
        ok = h * abs(h) / h == h and exact(h) == share and -h * abs(-h) == -(h * h)
        check("predict_answer", f"x|x| one step from 0 is {share} step high, on the left the same below the axis", ok)
    show("predict_answer", "s^2/s = s", same(lambda h: h * h / h, lambda h: h))
    show("predict_answer", "0,001", exact(STEPS[3]) == "0,001")
    show("predict_answer", "1", all(abs(h) / h == 1 for h in STEPS))
    show("predict_answer", "-1", all(abs(-h) / -h == -1 for h in STEPS))
    check("predict_answer", "|x|: |st|/s = |t| for every s > 0, so the picture is the same at every zoom", all(abs(h * t) / h == abs(t) for h in STEPS for t in (F(-2), F(-1, 3), F(1, 7), F(3))))
    show("predict_answer", "∛s/s")
    show("predict_answer", "100", F(1, 10) ** 3 == STEPS[3] and F(1, 10) / STEPS[3] == 100)
    show("predict_answer", "f'(0) = +∞", [F(1, c) / F(1, c**3) for c in (1, 2, 10, 100)] == [1, 4, 100, 10000])
    check("predict_answer", "at zoom 1000 ∛x leaves the small lens (1,8 steps up) within a pixel of the vertical", (F(18, 10) * STEPS[3]) ** 3 / STEPS[3] * PX < 1)


def read_off():
    cell = F(1, 100)
    show("read_ask", "x_0 = 4")
    show("read_ask", "0,01", exact(cell) == "0,01")
    show("read_ask", "f'(4) ≈ ?")
    for cells, up in ((4, 1), (-4, -1)):
        off = (root(4 + cells * cell) - 2) / Decimal("0.01") - up
        check("read_ask", f"{cells} cells to the side the root is about {up} cell up, off by {float(off):.4f} cell (below 0,005)", 0 < abs(off) < Decimal("0.005"))
    show("read_answer", "Δy/Δx ≈ 0,01/0,04 = 1/4", F(1, 100) / F(4, 100) == F(1, 4))
    show("read_answer", "0,04/0,01 = 4", F(4, 100) / F(1, 100) == 4)
    show("read_answer", "f(x) = √x")
    show("read_answer", "(4, 2)", 2 * 2 == 4)
    pairs = [F(9, 1) - 4, F(25, 4) - 4, F(1) - 4, F(81, 16) - 4]                                    # 4 + h is a square of a fraction
    r = {h: F(int(root((4 + h) * 16)), 4) for h in pairs}
    show("read_answer", "(√(4 + h) - 2)/h = 1/(√(4 + h) + 2)", all(r[h] ** 2 == 4 + h and (r[h] - 2) / h == 1 / (r[h] + 2) for h in pairs))
    show("read_answer", "f'(4) = 1/4", F(1, 2 + 2) == F(1, 4))
    check("read_ask", "the likely wrong 0,0025 is a quarter times the cell", F(1, 4) * cell == F(25, 10000))

    line, true = 2 + F(1, 4) * F(4, 100), root(F(404, 100))
    show("root", "√4,04 ≈ 2 + 1/4 · 0,04 = 2,01", line == F(201, 100))
    show("root", "2,01^2 = 4,0401 > 4,04", line**2 == F(40401, 10000) and line**2 > F(404, 100))
    error = Decimal("2.01") - true
    show("root", "2,01 - √4,04 = 0,0001/(2,01 + √4,04) ≈ 0,000025", abs(error - Decimal("0.0001") / (Decimal("2.01") + true)) < Decimal("1e-30")
         and round(error, 6) == Decimal("0.000025") and line**2 - F(404, 100) == F(1, 10000))


def friend():
    show("line_ask", "× 100", STEPS[2] * 100 == 1)
    show("line_ask", "h = 0,01", exact(STEPS[2]) == "0,01")
    show("line_ask", "2 + h")
    show("line_ask", "3")
    show("line_answer", "3 - 2,01 = 0,99", 3 - quotient(square, 1, STEPS[2]) == F(99, 100) and exact(quotient(square, 1, STEPS[2])) == "2,01")
    show("line_answer", "3 - (2 + s) = 1 - s → 1", same(lambda h: 3 - (2 + h), lambda h: 1 - h))
    for h, share in zip(STEPS[:3], ("0", "0,9", "0,99")):
        show("line_answer", share, exact((3 * h - (2 * h + h * h)) / h) == share)
    show("line_answer", "|(2 + s) - k| → |2 - k|", all(abs(abs(2 + h - k) - abs(2 - k)) <= h for h in STEPS for k in (0, 1, 2, 3, F(5, 2))))
    check("line_ask", "at zoom 1 the friend's line meets the parabola one step to the right, at (2, 4)", 1 + 3 * 1 == 2**2)
    check("line_ask", "both differences go to 0: at s = 0,01 they are 0,0099 and 0,0001", (F(1, 100) - F(1, 10**4), F(1, 10**4)) == (F(99, 10**4), F(1, 10**4)))


def glue():
    show("glue_ask", "g(x) = x^2")
    show("glue_ask", "g(x) = kx + b")
    show("glue_ask", "(1, 1)", square(1) == 1)
    show("glue_ask", "k = ?")
    show("glue_ask", "b = ?")
    k = 2
    show("glue_answer", "y = 1 + k(x - 1)", 1 + k * (1 - 1) == square(1))                            # passes through (1, 1) for every k
    show("glue_answer", "k = 2", all(quotient(square, 1, -h) == 2 - h for h in STEPS))                # slope from the left
    show("glue_answer", "y = 2x - 1", same(lambda x: 1 + k * (x - 1), lambda x: 2 * x - 1))
    show("glue_answer", "y = x", 1 == square(1) and 1 != 2)                                          # meets the point, slope 1
    show("glue_answer", "y = 2x", 2 * 1 != square(1))                                                # slope 2, value 2 at the point


def cube():
    h = F(2, 100)
    show("task_ask", "f(x) = x^3")
    show("task_ask", "y = 1 + k(x - 1)", 1**3 == 1)
    show("task_ask", "h = 0,02", exact(h) == "0,02")
    show("task_ask", "(1 + h)^3 = 1 + 3h + 3h^2 + h^3", same(lambda h: (1 + h) ** 3, lambda h: 1 + 3 * h + 3 * h**2 + h**3))
    show("task_ask", "1,02^3 ≈ ?")
    show("task_answer", "(f(1 + h) - f(1))/h = 3 + 3h + h^2 → 3", same(lambda h: ((1 + h) ** 3 - 1) / h, lambda h: 3 + 3 * h + h * h))
    show("task_answer", "1 + 3·0,02 = 1,06", 1 + 3 * h == F(106, 100))
    show("task_answer", "3h^2 + h^3 > 0", 3 * h**2 + h**3 > 0)
    show("task_answer", "1,061208 - 1,06 = 0,001208", exact((1 + h) ** 3) == "1,061208" and exact(3 * h**2 + h**3) == "0,001208" and (1 + h) ** 3 - (1 + 3 * h) == 3 * h**2 + h**3)
    check("task_ask", "likely wrong ones: with 3h^2 1,0612; with slope 1 1,02; with slope 2 1,04", (1 + 3 * h + 3 * h**2, 1 + h, 1 + 2 * h) == (F(10612, 10**4), F(102, 100), F(104, 100)))


def cards():
    show("takeaway", "f'(x_0) = lim_{h→0} (f(x_0 + h) - f(x_0))/h")
    show("takeaway", "f(x_0 + h) = f(x_0) + A·h + α(h)·h")
    show("takeaway", "α(h) → 0")
    show("takeaway", "A = f'(x_0)")
    show("takeaway", "f(x_0 + h) ≈ f(x_0) + f'(x_0)·h")
    show("closing", "f(x) = x^2 sin(1/x)")
    show("closing", "f(0) = 0")
    signs = [sin(k / 10) > 0 for k in range(30, 10000)]                                             # 1/x from 3 to 1000
    check("closing", f"sin(1/x) changes its sign {sum(a != b for a, b in zip(signs, signs[1:]))} times for 1/x from 3 to 1000", sum(a != b for a, b in zip(signs, signs[1:])) > 300)


# ---- 3. the voice
WORDS = {"զրո ամբողջ երկու տասնորդական": F(2, 10), "երկու ամբողջ մեկ տասնորդական": F(21, 10), "երկու ամբողջ մեկ հարյուրերորդական": F(201, 100),
         "չորս ամբողջ չորս հարյուրերորդական": F(404, 100), "մեկ ամբողջ երկու հարյուրերորդական": F(102, 100),
         "մեկ ամբողջ վեց հարյուրերորդական": F(106, 100), "վեց հարյուրերորդական": F(6, 100), "մեկ հարյուրերորդական": F(1, 100),
         "մեկ հարյուրերորդ": F(1, 100), "մեկ տասներորդ": F(1, 10), "իննսունինը հարյուրերորդ": F(99, 100),
         "քսանհինգ միլիոներորդական": F(25, 10**6), "մեկ քառորդ": F(1, 4), "մինուս մեկ": F(-1), "զրո": F(0), "մեկ": F(1), "երկու": F(2),
         "երեք": F(3), "չորս": F(4), "տասն": F(10), "հիսուն": F(50), "հարյուր": F(100), "հազար": F(1000)}
ENDING = r"(?:ը|ն|ի|ով|ից|ում|յից|յի|յին|յով|յում|սը|սն|սի|սից)?"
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
    slope = lambda h: quotient(square, 1, h)
    h1, h2 = STEPS[1], STEPS[2]
    want = {
        "hook": [50, F(2, 10)],
        "lens": [1, 2],                                     # at x = 1; in two directions
        "zoom": [10, 100, 1000, 1, 2],                      # one step right, two up
        "predict_ask": [3, 0, 1],                           # three functions; the point 0; "none", literally "not one"
        "predict_answer": [0, 1, 2],                        # one step from 0; two pieces
        "quotient": [2, 2, 2, 1, slope(F(1)), 10, slope(h1), 2],
        "definition": [0, 0, 0, 1, -1],                     # h to 0; at 0 it is 0
        "read_ask": [1, 4, 2, F(1, 100)],                   # one more graph; x = 4; two directions; the cell
        "read_answer": [F(1, 4), 4, 1, 0, F(1, 4)],
        "root": [F(404, 100), 4, 4, 1, 2 + F(1, 4) * F(4, 100), F(25, 10**6)],
        "gap": [1, 10, h1**2 / h1, 100, h2**2 / h2, 0],     # one step right; shares of the step
        "line_ask": [3, 0, 100, 1],
        "line_answer": [1, 1 - h2, 0, 0, 1],
        "formula": [2, 0],
        "window": [0, 2, 0, 0],
        "glue_ask": [1],
        "glue_answer": [2, 1, 1, 2, 2, 2],                  # 2x - 1; value 1; slope 2 on both sides; 2x
        "task_ask": [F(102, 100), 1],
        "task_answer": [1 + 3 * F(2, 100), 0, 3, 1, 3, 3],
        "takeaway": [0, 0],
        "closing": [1, 0, 0, 0, 0],                         # 1/x; at 0 take 0; near 0; at 0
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
    for line in lines:
        if not line.startswith("|"):
            break
        cells = [c.strip().replace("\0", "|") for c in line.replace("\\|", "\0").strip().strip("|").split("|")]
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
        check(key, f"{len(found)} anchors in both languages, every numbered step starts at one", len(found) >= 3
              and len(re.findall(r"(?:^|<br>)\d+\. ", screen)) == len(re.findall(r'(?:^|<br>)\d+\. At "', screen)) >= 3)
        listed = set(re.findall(r"`([^`]+)`", numbers))
        items += len(listed)
        if listed != shown.get(key, set()):
            check(key, f"last column and computed items differ: {sorted(listed ^ shown.get(key, set()))}", False)
        pause = re.findall(r"\[Դադար տվեք\] the pause sign; after the last syllable the ring: (\d+) s of thinking time", screen)
        if key in PAUSE:
            check(key, f"the sign comes with the words, the ring after the last syllable, {PAUSE[key]} s, as the last step", pause == [str(PAUSE[key])]
                  and found[-1][1] == "Դադար տվեք")
        hold = re.findall(r"\*\*Hold (\d+) s\*\*", screen)
        check(key, f"silent hold in PLAN.md: {hold[0] if hold else 'none'}", hold == ([str(HOLD[key])] if key in HOLD else []))
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")
    for words, first in SCREEN_SPOILERS:
        early = [k for k, r in zip(keys[:keys.index(first)], rows) if words in " ".join(r[2:])]
        check(first, f"'{words}' is not on the screen before this beat{': ' + str(early) if early else ''}", not early)


# what would answer a stop, and the beat that may say or show it first
SPOILERS = [("պառկում", "predict_answer"), ("անկյուն", "predict_answer"), ("քառորդ", "read_answer"), ("քառակուսի արմատ", "read_answer"),
            ("իննսունինը", "line_answer"), ("Երկու իքս", "glue_answer"), ("վեց հարյուրերորդական", "task_answer"), ("տատանվում", "closing")]
SCREEN_SPOILERS = [("lies down", "predict_answer"), ("1/4", "read_answer"), ("√", "read_answer"), ("0,99", "line_answer"), ("1 - s", "line_answer"),
                   ("2x - 1", "glue_answer"), ("1 + k(x - 1)", "glue_answer"), ("1,06", "task_answer"), ("→ 3", "task_answer"), ("sin(1/x)", "closing")]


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
    ("zoom", "Խոշորացնենք և հետևենք", "Հազար անգամ", 10.5),                 # the high point: three decades at one speed, 3.5 s each
    ("zoom", "Գծենք այդ ուղիղը", None, 1.5 + 2.0),                           # the tangent runs under the curve, 2 s for the picture
    ("predict_answer", "Զրոյից մեկ քայլ", "Այն կազմված է", 6.0),             # x|x| from 1 to 1000
    ("predict_answer", "Մոդուլի գրաֆիկն", "Իսկ խորանարդ", 4.5),              # |x| from 1 to 1000
    ("predict_answer", "Իսկ խորանարդ", None, 6.0),                           # the cube root from 1 to 1000, then the vertical line
    ("quotient", "տասն անգամ", None, 7.0),                                   # the zoom to 1000, both rows of the table
    ("definition", "Հատողը մոտենում է", "Մեր երկրորդ", 3.0),                 # the secant turns into the tangent
    ("read_answer", "Չորս վանդակ աջ", "Վանդակի չափը", 2.0),                  # the stairs through the cells, one motion
    ("root", "Չորսից գնում ենք", "մինչև երկու", 3.5),                        # the same stairs along the tangent
    ("gap", "Վերադառնանք պարաբոլին", "Մեկ քայլ աջ", 2.5),                    # back from 1000 to 1, the curve opens
    ("gap", "տասն անգամ խոշորացնելիս", "հարյուր անգամ", 2.5),                # 1 to 10
    ("gap", "հարյուր անգամ", "Այսինքն", 2.0),                                # 10 to 100
    ("line_answer", "Տարբերությունն իսկապես", "իսկ մանրադիտակը", 4.0),       # 1 to 100 with the friend's line
    ("window", "ձգտում է զրոյի, դրա", "Աճի երկու", 4.0),                     # the RED area closes
    ("glue_answer", "Իգրեկ հավասար իքսն", "երկու իքսի դեպքում", 2.5),        # the wrong line with its corner
    ("glue_answer", "երկու իքսի դեպքում", None, 2.0),                        # the wrong line with its break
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
    for part in (pitch, parabola, three_graphs, read_off, friend, glue, cube, cards):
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
