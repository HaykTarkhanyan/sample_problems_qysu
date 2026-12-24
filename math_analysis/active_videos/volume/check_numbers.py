"""The numbers, anchors, stops and length of the volume video, checked exactly, beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/volume/check_numbers.py
Prints one line per check and exits 1 if any check fails. Areas and volumes of round bodies are fractions in units of pi. Parts:
  1. the mathematics: every number shown is computed here, `show()` registers the string a screen may carry;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages, no answer on the screen before its
     stop, the stops, the big moves, the length at 710 characters a minute with every pause, hold and the silence after each beat.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from math import pi, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_volume.hy.json"
RATE = 710                                                  # characters a minute
PAUSE = {"guess_ask": 6, "compare_ask": 8, "gap_ask": 7, "cone_ask": 7, "slip_ask": 7, "task_ask": 7, "square_ask": 8}
HOLD = {"guess_answer": 1, "rise": 1.5, "shift": 1, "cone_answer": 1, "task_answer": 1.5, "closing": 2}
PAD = 0.35                                                  # NarratedScene.PAD, after every beat
GAP = 120                                                   # seconds between two stops, at most (README: about two minutes)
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


def dec(v, digits=2):
    """Decimal comma, rounded half up."""
    q = int(v * 10**digits + (F(1, 2) if isinstance(v, F) else 0.5))
    return f"{q // 10**digits},{q % 10**digits:0{digits}d}"


def integral(poly, a, b):
    """Exact integral of poly[0] + poly[1] x + poly[2] x^2 + ... from a to b."""
    return sum(F(c) * (F(b) ** (k + 1) - F(a) ** (k + 1)) / (k + 1) for k, c in enumerate(poly))


# ---- squares of radii at height x; areas are in units of pi
def disc(x):
    """Half ball of radius 1, flat side at height 0: leg of a right triangle with hypotenuse 1 and leg x."""
    return 1 - F(x) ** 2


def cone_radius(x):
    """Tip at height 0, radius 1 at height 1: straight between the two."""
    return 0 + (1 - 0) * F(x)


def ring(x):
    return F(1) ** 2 - cone_radius(x) ** 2


GRID = [F(k, 60) for k in range(61)]


def stacks(area, n, a=0, b=1):
    """Areas on the inner and outer cylinders of n equal layers, from the lowest layer up; the area is monotone on each layer."""
    p = [F(a) + F(b - a) * i / n for i in range(n + 1)]
    pairs = [(area(u), area(v)) for u, v in zip(p, p[1:])]
    return [min(q) for q in pairs], [max(q) for q in pairs], F(b - a) / n


def sums(area, n, a=0, b=1):
    low, high, h = stacks(area, n, a, b)
    return sum(low) * h, sum(high) * h


BOWL, CUP, CYLINDER = integral([1, 0, -1], 0, 1), integral([0, 0, 1], 0, 1), integral([1], 0, 1)


def vessels():
    show("guess_ask", "1,5")
    show("guess_ask", "2", BOWL / CUP == 2)
    show("guess_ask", "3", CYLINDER / CUP == 3)
    show("guess_answer", "1/2", CUP / BOWL == F(1, 2))
    # a cap of depth d of the bowl holds d^2 (3 - d) / 3 (units of pi): the integral of its sections 1 - (1 - t)^2 = 2t - t^2
    held = lambda d: integral([0, 2, -1], 0, d)
    check("guess_answer", "depth d of the bowl holds pi d^2 (3 - d)/3", all(held(d) == d * d * (3 - d) / 3 for d in GRID))
    lo, hi = F(0), F(1)
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if held(mid) < CUP else (lo, mid)
    show("guess_answer", f"depth ≈ {dec(lo)}", dec(lo) == "0,65" and abs(float(lo) - (1 - 2 * sin(pi / 18))) < 1e-9)
    check("guess_answer", "level h of the cup holds pi h^3/3", all(integral([0, 0, 1], 0, h) == h**3 / 3 for h in GRID))
    show("guess_answer", "π/2")                             # half disc of radius 1
    show("guess_answer", "1", F(1, 2) * 2 * 1 == 1)         # triangle with base 2 and height 1
    show("guess_answer", "π/2 : 1 ≈ 1,57", dec(pi / 2) == "1,57")


def sections():
    show("cut", "R = 1")
    show("cut", "0 ≤ x ≤ 1")
    for item, x in (("r(0) = 0", 0), ("r(1) = 1", 1)):
        show("ring", item, cone_radius(x) == x)
    show("ring", "r(x) = x", all(cone_radius(x) == x for x in GRID))
    x = F(6, 10)
    show("compare_ask", "x = 0,6")
    show("compare_ask", "1")
    show("compare_ask", "0,6", cone_radius(x) == x)
    show("compare_ask", "r = ?")
    show("compare_answer", "r² = 1 - 0,6² = 0,64", disc(x) == F(64, 100))
    show("compare_answer", "0,64π", disc(x) == ring(x) == F(64, 100))
    show("compare_answer", "π - π·0,6² = 0,64π", 1 - x * x == F(64, 100))
    show("compare_answer", "1 - 0,36", x * x == F(36, 100))
    show("compare_answer", "π(1 - 0,6)² = 0,16π", (1 - x) ** 2 == F(16, 100) < ring(x))
    check("rise", "disc and ring have equal areas at 61 heights", all(disc(x) == ring(x) for x in GRID))
    show("rise", "x = 0: π, π", disc(0) == ring(0) == 1)
    show("rise", "x = 1: 0, 0", disc(1) == ring(1) == 0)
    for k in range(1, 10):                                  # the number of the last tenth passed: two exact decimals
        v = disc(F(k, 10))
        show("rise", f"{dec(v)}π", v * 100 == int(v * 100) and ring(F(k, 10)) == v)
    show("rise", "π - πx²", all(1 - x * x == disc(x) for x in GRID))
    check("rise", "both areas fall on the whole way up", all(disc(u) > disc(v) for u, v in zip(GRID, GRID[1:])))


def layers():
    low, high, h = stacks(disc, 4)
    s, S = sums(disc, 4)
    show("slices", "n = 4")
    show("slices", "s < V < S", s < BOWL < S)
    check("slices", "the top layer has no inner cylinder", low[-1] == 0)
    for a in high:
        show("gap_ask", "π" if a == 1 else f"{a * 16}π/16", (a * 16).denominator == 1)
    for a in low:
        show("gap_ask", "0" if a == 0 else f"{a * 16}π/16", (a * 16).denominator == 1)
    show("gap_ask", "h = 1/4", h == F(1, 4))
    show("gap_ask", "S - s = ?")
    show("shift", "S - s = π/4", S - s == F(1, 4))
    check("shift", "an outer cylinder, one layer lower, is the inner one of that layer", high[1:] == low[:-1])
    show("shift", "π · 1/4", high[0] * h == F(1, 4))
    show("shift", f"{S * 64}π/64 - {s * 64}π/64 = {(S - s) * 64}π/64", (S * 64, s * 64) == (50, 34))
    diff = lambda n, f=disc: sums(f, n)[1] - sums(f, n)[0]
    show("shift", "S - s = π/n", all(diff(n) == F(1, n) for n in range(1, 41)))
    check("gap_ask", "the differences of the four layers are 7, 5, 3, 1 sixteenths from the top down",
          [(b - a) * 16 for a, b in zip(low, high)][::-1] == [7, 5, 3, 1])
    check("gap_ask", "wrong answers of the table: pi without the height, 4 times the first difference with the height is pi/16",
          high[0] == 1 and 4 * (high[0] - low[0]) * h == F(1, 16))
    for n in (10, 40):
        show("integral", f"S - s = π/{n}", diff(n) == F(1, n) and sums(disc, n)[0] < BOWL < sums(disc, n)[1])
    for item in ("s = Σ m_i Δx_i", "S = Σ M_i Δx_i"):
        show("integral", item)
    show("integral", "s ≤ V ≤ S", all(sums(disc, n)[0] <= 2 * CUP <= sums(disc, n)[1] for n in range(1, 41)))
    show("integral", "s ≤ ∫_a^b P(x) dx ≤ S", all(sums(disc, n)[0] <= integral([1, 0, -1], 0, 1) <= sums(disc, n)[1] for n in range(1, 41)))
    show("integral", "V = ∫_a^b P(x) dx", BOWL == F(2, 3))
    check("integral", "both bodies have the same s and the same S, 1 to 40 layers", all(sums(disc, n) == sums(ring, n) for n in range(1, 41)))
    check("integral", "nested sections: discs shrink, the holes of the rings grow, both inside the section below",
          all(disc(u) >= disc(v) and cone_radius(u) <= cone_radius(v) for u, v in zip(GRID, GRID[1:])))
    show("integral", "V_1 = V_2 - V_3", BOWL == CYLINDER - CUP)


def cone():
    show("cone_ask", "π·1²·1 = π", CYLINDER == 1)
    for item in ("r = x", "P(x) = ?", "V = ∫_0^1 P(x) dx = ?"):
        show("cone_ask", item)
    show("cone_answer", "V = π/3", CUP == F(1, 3))
    show("cone_answer", "P(x) = πx²", all(cone_radius(x) ** 2 == x * x for x in GRID))
    show("cone_answer", "∫_0^1 πx² dx = π/3", integral([0, 0, 1], 0, 1) == F(1, 3))
    show("cone_answer", "∫_0^1 πx dx = π/2", integral([0, 1], 0, 1) == F(1, 2))
    show("cone_answer", "π - π/3 = 2π/3", CYLINDER - CUP == F(2, 3) == BOWL)
    show("cone_answer", "2π/3 = 2 · π/3", BOWL == 2 * CUP)


def slip():
    show("slip_ask", "1/2", F(1, 2) * 1 * 1 == F(1, 2))
    show("slip_ask", "V = π/2 ?")
    show("slip_ask", "V = π/3", CUP == F(1, 3))
    # near triangle r <= x, far triangle r >= x in the square 0 <= r, x <= 1; a thin strip at distance r sweeps 2 pi r times its area
    near, far = 2 * (integral([0, 1], 0, 1) - integral([0, 0, 1], 0, 1)), 2 * integral([0, 0, 1], 0, 1)
    check("slip_answer", "near triangle one third, far triangle two thirds, by strips parallel to the axis", (near, far) == (F(1, 3), F(2, 3)))
    show("slip_answer", "1/2", integral([1, -1], 0, 1) == integral([0, 1], 0, 1) == F(1, 2))
    side, d1, d2 = F(1, 5), F(1, 4), F(3, 4)
    swept = lambda d: ((d + side / 2) ** 2 - (d - side / 2) ** 2) * side
    corners = lambda r, x: [(r + i * side / 2, x + j * side / 2) for i in (-1, 1) for j in (-1, 1)]
    check("slip_answer", "the squares lie inside their triangles", all(0 <= r <= x <= 1 for r, x in corners(d1, d2)) and all(0 <= x <= r <= 1 for r, x in corners(d2, d1)))
    show("slip_answer", "1/4")
    show("slip_answer", "3/4")
    show("slip_answer", "2π·1/4 = π/2", 2 * d1 == F(1, 2))
    show("slip_answer", "2π·3/4 = 3π/2", 2 * d2 == F(3, 2))
    show("slip_answer", "3", d2 / d1 == swept(d2) / swept(d1) == 3 and swept(d1) == 2 * d1 * side**2)
    show("slip_answer", "π/3 + 2π/3 = π", near + far == CYLINDER)
    show("slip_answer", "areas ≈ 1,57", dec(pi / 2) == "1,57")
    show("slip_answer", "volumes 2", BOWL / CUP == 2)
    show("revolve", "P(x) = πf(x)²", all(sqrt(disc(x)) ** 2 - float(disc(x)) < 1e-12 for x in GRID))
    show("revolve", "V = π ∫_a^b f(x)² dx")


def crossed():
    """Common part of u^2 + x^2 <= 1 and v^2 + x^2 <= 1; the plane is at height x, u and v run along the axes."""
    show("task_ask", "r = 1")
    show("task_ask", "-1 ≤ x ≤ 1")
    pts = [F(k, 20) for k in range(-24, 25)]
    inside = lambda u, v, x: u * u + x * x <= 1 and v * v + x * x <= 1
    check("task_ask", "at 13 heights the section is the square abs(u), abs(v) <= sqrt(1 - x^2)", all(
        inside(u, v, x) == (max(u * u, v * v) <= 1 - x * x) for x in pts[4:-4:4] for u in pts for v in pts))
    show("square_ask", "2√(1 - x²)")
    show("square_ask", "-1 ≤ x ≤ 1")
    check("square_ask", "the unit ball lies in the body and touches the sides of the square, tried at height 3/5",
          all(inside(u, v, x) for x in pts[4:-4:4] for u in pts for v in pts if u * u + v * v + x * x <= 1)
          and inside(F(4, 5), 0, F(3, 5)) and not inside(F(4, 5) + F(1, 10**6), 0, F(3, 5)) and disc(F(3, 5)) == F(4, 5) ** 2)
    ball = integral([1, 0, -1], -1, 1)
    show("square_ask", "2 · 2π/3 = 4π/3", 2 * BOWL == ball == F(4, 3))
    show("square_ask", "V = ?")
    body = integral([4, 0, -4], -1, 1)
    show("task_answer", "V = 16/3", body == F(16, 3))
    show("task_answer", "P_1 = π(1 - x²)", all(disc(x) == 1 - x * x for x in GRID))
    show("task_answer", "P_2 = 4(1 - x²)", all((2 * F(1)) ** 2 * (1 - x * x) == 4 * (1 - x * x) for x in GRID))
    show("task_answer", "P_1 = π/4 · P_2", all(disc(x) == F(1, 4) * 4 * (1 - x * x) for x in GRID))
    show("task_answer", "4π/3 = π/4 · V", ball == F(1, 4) * body)
    show("task_answer", "∫_{-1}^{1} 4(1 - x²) dx = 16/3", body == F(16, 3))
    show("task_answer", "16/3 ≈ 5,33", dec(body) == "5,33")
    show("task_answer", "4π/3 ≈ 4,19", dec(4 * pi / 3) == "4,19")
    low, high = sums(lambda x: 4 * disc(x), 20, -1, 1)
    check("task_answer", "20 layers of squares enclose 16/3", low < body < high)
    check("square_ask", "wrong answers of the table: half of the body 8/3; pi^2/3 is smaller than the ball", integral([4, 0, -4], 0, 1) == F(8, 3) and pi**2 / 3 < 4 * pi / 3)
    show("takeaway", "V = ∫_a^b P(x) dx")
    show("takeaway", "P_1(x) = P_2(x)")
    show("takeaway", "V_1 = V_2")
    show("takeaway", "V = π ∫_a^b f(x)² dx")
    for item in ("6", "V = ?", "R = ?"):
        show("closing", item)


# ---- the numbers in the voice
WORDS = {"զրո ամբողջ վեց տասնորդական": F(6, 10), "զրո ամբողջ վաթսունչորս հարյուրերորդական": F(64, 100),
         "տասնվեց երրորդ": F(16, 3), "չորս երրորդ": F(4, 3), "մեկ երրորդ": F(1, 3), "մեկ քառորդ": F(1, 4), "երեք քառորդ": F(3, 4),
         "մեկուկես": F(3, 2), "կես": F(1, 2), "զրո": F(0), "մեկ": F(1), "երկու": F(2), "երեք": F(3), "չորս": F(4), "վեց": F(6)}
ENDING = r"(?:սը|սն|սի|ը|ն|ի|ով|ից|յից|յի|յում)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|տաս|քսան|երեսուն|քառասուն|հիսուն|վաթսուն|"
                       r"յոթանասուն|հարյուր|հազար|կես|քառորդ|կրկնակի)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում"}                    # "in the comments"


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    x = F(6, 10)
    s, S = sums(disc, 4)
    want = {
        "guess_ask": [F(3, 2), BOWL / CUP, CYLINDER / CUP],
        "guess_answer": [BOWL / CUP, CUP / BOWL, BOWL / CUP, F(3, 2), F(3, 2)],  # two; the half; exactly two; the guess; about 1,57
        "cut": [1],
        "ring": [cone_radius(0), cone_radius(1)],
        "compare_ask": [x],
        "compare_answer": [disc(x), 1],                     # 0,64 pi; subtracted from one
        "rise": [2, 2, 2, disc(1), 2],                      # two numbers; both sections; both are zero; both areas
        "slices": [0, 4],
        "gap_ask": [F(1, 4)],
        "shift": [1 / (S - s), 1, F(1, 4)],                 # pi over four; by one layer; height one quarter
        "integral": [0, 2, 2],
        "cone_answer": [1 / CUP, 0, 1, integral([0, 0, 1], 0, 1), F(1, 2), CYLINDER / CUP, 1, BOWL / CUP],
        "slip_ask": [F(1, 2), 2, F(1, 2), F(1, 2), F(1, 2), CUP],
        "slip_answer": [F(1, 2), F(1, 2), 2, 1, 2, F(1, 4), F(3, 4), 1, 3, 3, F(3, 2)],
        "task_ask": [2, 2, 1, 2],                           # two cylinders; both radii are one; both axes
        "square_ask": [1, 2, 2 * BOWL],                     # radius one; two bowls; four thirds
        "task_answer": [F(16, 3), 4],                       # pi over four
        "closing": [6],
    }
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        check(beat, f"voice: {', '.join(map(str, got)) or 'no number'}", got == [F(v) for v in want.get(beat, [])])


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


# (stop, strings of its answer): none of them may stand in the table on or before the beat of the stop
SECRET = [
    ("compare_ask", ["0,64", "1 - 0,36", "equal areas"]),
    ("gap_ask", ["π/4", "50π", "34π", "π/n", "is left over"]),
    ("cone_ask", ["π/3", "P(x) = πx²", "one third", "three cups fill"]),
    ("slip_ask", ["does not stay", "3/4", "far from", "three times"]),
    ("task_ask", ["√(1 - x²)", "crossed", "16/3"]),
    ("square_ask", ["16/3", "π/4 · P_2", "4(1 - x²)", "Sixteen"]),
    ("closing", ["`36π", " 36π", "= 36", "Thirty", "does not depend", "any ball"]),
]


def plan_against_voice(text):
    rows = table("beats:ma_volume", 4)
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
        cells = re.findall(r"`([^`]+)`", numbers)
        items += len(cells)
        for item in cells:
            if item not in shown.get(key, ()):
                check(key, f"PLAN.md shows {item}, which is not computed here", False)
        unused = shown.get(key, set()) - set(cells)
        if unused:
            check(key, f"computed but not in PLAN.md: {sorted(unused)}", False)
        hold = re.findall(r"\*\*hold ([\d,]+) s", screen)
        check(key, f"hold in the table: {hold or 'none'}", [float(h.replace(",", ".")) for h in hold] == ([float(HOLD[key])] if key in HOLD else []))
        if key in PAUSE:
            check(key, "the ring starts after the voice and has the length of the pause", f"after the voice the ring, {PAUSE[key]} s" in screen)
    for stop, words in SECRET:
        until = rows[:keys.index(stop) + 1]
        early = [(k[0], w) for k in until for w in words if w in k[1] + k[2] + k[3]]
        check(stop, f"nothing of the answer said or written up to this beat{': ' + str(early) if early else ''}", not early)
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")


def seconds(s):
    return len(s) / RATE * 60


def stops_and_length(text):
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table("stops:ma_volume", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four", {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
    t = last = 0
    for key, s in text.items():
        gap = t + seconds(s) - last                         # the ring starts after the last syllable
        t += seconds(s) + PAD
        if key in PAUSE:
            check(key, f"stop {gap:.0f} s after the last one (PLAN.md: {rows.get(key, (0,))[0]}), at most {GAP}",
                  gap <= GAP and abs(gap - rows.get(key, (0,))[0]) < 1)
            check(key, "the voice asks to pause in its last sentence", s.rstrip("։").split("։")[-1].strip().startswith("Դադար տվեք"))
            t += PAUSE[key]
            last = t
        t += HOLD.get(key, 0)
    size, quiet = sum(map(len, text.values())), sum(PAUSE.values()) + sum(HOLD.values())
    line = (f"{len(text)} beats, {size} characters, {int(t // 60)}:{int(t % 60):02d} with {quiet:g} s of pauses and holds and "
            f"{PAD * len(text):.1f} s after the beats.")
    check("length", line, 420 <= t <= 540)
    check("length", "PLAN.md says the same", line in " ".join(PLAN.read_text(encoding="utf-8").split()))


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "Բաժակը լցնում ենք", "Քանի՞ բաժակ", 3.5),                       # the cup fills, glides, tilts
    ("guess_answer", "Առաջին բաժակից", "երկրորդից հետո", 2.0),
    ("guess_answer", "երկրորդից հետո", "Ինչո՞ւ ճիշտ", 1.8),
    ("cut", "Շրջենք այն", "Սեղանին զուգահեռ", 1.6 + 0.8),                    # the turn, then the scale
    ("ring", "դրա միջից հանենք", "սեղանի մակարդակում", 1.5 + 1.0),
    ("rise", "Շարժենք հարթությունը", "Սեղանի մակարդակում", 2.6),
    ("rise", "Բարձրանալիս", "Ամենավերևում", 7.0),
    ("slices", "չորս շերտի", "ներսի գլանը", 2.5),
    ("slices", "դրսինը", None, 0.8 + 1.5 + 2.0),
    ("shift", "Իջեցնենք դրսի", "որովհետև շերտի", 2.0 + 1.5),                 # the outer cylinders sink, three pairs flash
    ("integral", "Շերտերը շատացնելիս", "Մեր երկու գումարը", 4.0),
    ("cone_answer", "երեք բաժակը", "Մեկը հանենք", 3 * 1.1),
    ("cone_answer", "հենց դրանք", None, 2.0 + 1.0),
    ("slip_ask", "Երկուսն էլ պտտենք", "Կեսը մնում է", 5.0),
    ("slip_answer", "Մեկ պտույտի", "երեք անգամ մեծ", 3.0),
    ("revolve", "պտտենք", "Հատույթը շրջան", 2.0),
    ("task_ask", "Երկու գլանի", "Դրանց ընդհանուր", 5.0),
    ("square_ask", "ամեն գլանից", "Մարմնի մեջ", 5.0),
    ("task_answer", "բոլոր բարձրությունների", "ծավալների հարաբերությունը", 2.5),
]


def moves(text):
    for beat, a, b, need in MOVES:
        s = text[beat]
        i = s.find(a)
        j = s.find(b, i + 1) if b else len(s)
        have = seconds(s[i:j]) + (0 if b else HOLD.get(beat, 0) + PAD)
        check(beat, f"about {have:.1f} s for a move that needs {need:.1f} s", 0 <= i < j and have >= need)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    check("voice", "no Latin letter and no digit in the narration", not re.search(r"[A-Za-z0-9]", "".join(text.values())))
    vessels()
    sections()
    layers()
    cone()
    slip()
    crossed()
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
