"""The numbers, anchors, stops and length of the video on area in polar coordinates, beat by beat.

Run from anywhere (about 1 s, standard library only, writes no file):
    python -I math_analysis/active_videos/polar/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: sums and shares of the disc exactly (fractions, multiples of pi as fractions), integrals of cosines by their
     antiderivative and by Simpson's rule; `show()` registers the string a screen may carry;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat, and the other way round;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages, listed strings that would give an answer
     away (what only a picture gives away has to be judged on the frames), the stops, the big moves, the length at 710 characters a
     minute with every pause, every hold and the short silence after each beat.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_polar.hy.json"
RATE = 710                                                  # characters a minute
SLOW = 690                                                  # a slower voice must still fit into nine minutes
PAUSE = {"guess_ask": 5, "share_ask": 7, "red_ask": 7, "slip_ask": 7, "task_ask": 8, "area_ask": 8}
HOLD = {"fold": 1.5, "match": 1.5, "formula": 1, "area_answer": 1, "closing": 2}  # silence after the voice, for the picture alone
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


def dec(v, digits):
    """Decimal comma, rounded half up."""
    q = int(F(v) * 10**digits + F(1, 2))
    return f"{q // 10**digits},{q % 10**digits:0{digits}d}"


def simpson(f, a, b, n=600):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


# ---- the spiral: after the part x of the turn the point is at the distance x; everything as a part of the unit disc
def sector(r, part):
    """Part of the unit disc that a sector of radius r over `part` of the turn covers: (pi r^2 part) / pi."""
    return F(r) ** 2 * F(part)


def inner(n):
    return sum(sector(F(i, n), F(1, n)) for i in range(n))


def outer(n):
    return sum(sector(F(i + 1, n), F(1, n)) for i in range(n))


def column_sums(n):
    """Lower and upper sum of x^2 on [0, 1], n equal parts (x^2 increases, so the bounds are at the ends)."""
    return (sum(F(1, n) * F(i, n) ** 2 for i in range(n)), sum(F(1, n) * F(i + 1, n) ** 2 for i in range(n)))


def spiral():
    third = F(1, 3)                                         # integral of x^2 from 0 to 1: [x^3/3]
    for item in ("1/2", "1/3", "1/4"):
        show("guess_ask", item)
    check("guess_ask", "right is one third: 1/2 the integral of (t/2pi)^2 over the turn is pi/3",
          isclose(simpson(lambda t: (t / (2 * pi)) ** 2, 0, 2 * pi) / 2, pi / 3))

    show("share_ask", "r = 1")
    show("share_ask", "n = 4")
    show("share_ask", "r = 3/4", min(F(k, 100) for k in range(75, 101)) == F(3, 4))
    show("share_answer", "9/64", sector(F(3, 4), F(1, 4)) == F(9, 64))
    show("share_answer", "(3/4)² = 9/16", F(3, 4) ** 2 == F(9, 16))
    show("share_answer", "9/16 · 1/4 = 9/64", F(9, 16) * F(1, 4) == F(9, 64))
    show("share_answer", "3/4 · 1/4 = 3/16", F(3, 4) * F(1, 4) == F(3, 16) != F(9, 64))

    s4, S4, s8, S8 = inner(4), outer(4), inner(8), outer(8)
    show("fan", "(0 + 1/16 + 4/16 + 9/16) · 1/4 = 14/64", s4 == F(0 + 1 + 4 + 9, 16) / 4 == F(14, 64))
    show("fan", "(1/16 + 4/16 + 9/16 + 16/16) · 1/4 = 30/64", S4 == F(1 + 4 + 9 + 16, 16) / 4 == F(30, 64))
    show("fan", f"s = 14/64 ≈ {dec(s4, 2)}", s4 == F(14, 64) and dec(s4, 2) == "0,22")
    show("fan", f"S = 30/64 ≈ {dec(S4, 2)}", S4 == F(30, 64) and dec(S4, 2) == "0,47")
    show("fan", "14/64 < P/π < 30/64", s4 < third < S4)
    show("fan", "1/2 = 32/64", F(1, 2) == F(32, 64))
    show("fan", "32/64 > 30/64", F(1, 2) > S4)
    check("fan", "the last term of the sum is the student's sector", F(9, 16) / 4 == sector(F(3, 4), F(1, 4)))
    check("fan", "four parts do not exclude the other two guesses", s4 < F(1, 4) < S4 and s4 < third < S4)

    show("red_ask", "n = 8")
    pieces = [(F(i, 8), F(i + 1, 8)) for i in range(8)]
    show("red_ask", "5/8", pieces[4][1] == pieces[5][0] == F(5, 8))
    red = sum(sector(b, F(1, 8)) - sector(a, F(1, 8)) for a, b in pieces)
    show("fold", "1/8", red == F(1, 8))
    show("fold", "204/512 - 140/512 = 64/512", (S8, s8) == (F(204, 512), F(140, 512)) and red == F(64, 512))
    show("fold", "64/512 = 1/8", F(64, 512) == F(1, 8))
    show("fold", "S - s = 1/n", all(outer(n) - inner(n) == F(1, n) for n in range(1, 41)))
    show("fold", "n = 16")
    show("fold", "1/16", outer(16) - inner(16) == F(1, 16))
    check("fold", "each piece starts where the one before it ended, from the centre to the circle",
          pieces[0][0] == 0 and pieces[-1][1] == 1 and all(p[1] == q[0] for p, q in zip(pieces, pieces[1:])))
    check("fold", "on the way back a piece crosses no other piece and no sector", all(pieces[j][1] <= pieces[i][0] for i in range(8) for j in range(i)))
    check("fold", "forward it would cross the inner sectors, so the pieces turn back", all(F(j, 8) > pieces[i][0] for i in range(8) for j in range(i + 1, 8)))

    show("quarter_out", f"s = 140/512 ≈ {dec(s8, 2)}", s8 == F(140, 512) and dec(s8, 2) == "0,27")
    show("quarter_out", f"S = 204/512 ≈ {dec(S8, 2)}", S8 == F(204, 512) and dec(S8, 2) == "0,40")
    show("quarter_out", "1/4 = 128/512", F(1, 4) == F(128, 512))
    show("quarter_out", "128/512 < 140/512", F(1, 4) < s8)
    for item, v in (("0,3", F(3, 10)), ("0,35", F(35, 100)), ("0,38", F(38, 100))):
        show("quarter_out", item, s8 < v < S8)
    check("quarter_out", "one third is still between the fans, one half is not", s8 < third < S8 < F(1, 2))

    show("match", "y = x²")
    show("match", "x = θ/(2π)")
    show("match", "r = x", all(isclose((2 * pi * k / 20) / (2 * pi), k / 20) for k in range(21)))
    show("match", "1/4 · 9/16 = 9/64", F(1, 4) * F(9, 16) == F(9, 64) == sector(F(3, 4), F(1, 4)))
    show("match", "n = 8")
    show("match", "1/8 · (i/8)² = i²/512", all(F(1, 8) * F(i, 8) ** 2 == F(i * i, 512) == sector(F(i, 8), F(1, 8)) for i in range(8)))
    show("match", "1/8 · 49/64 = 49/512", F(1, 8) * F(49, 64) == F(49, 512) == sector(F(7, 8), F(1, 8)))
    check("match", "both fans are the lower and the upper sum of x², 1 to 40 parts", all((inner(n), outer(n)) == column_sums(n) for n in range(1, 41)))
    check("match", "14/64 and 30/64 are the sums of ma_darboux", column_sums(4) == (F(14, 64), F(30, 64)))

    show("third", "s = 140/512", column_sums(8)[0] == inner(8) == F(140, 512))
    show("third", "S = 204/512", column_sums(8)[1] == outer(8) == F(204, 512))
    for n in (8, 64):
        show("third", f"n = {n}", inner(n) < third < outer(n))
    show("third", "s_n < P/π < S_n", all(inner(n) < third < outer(n) and outer(n) - inner(n) == F(1, n) for n in range(1, 65)))
    show("third", "s_n < ∫_0^1 x² dx < S_n", all(column_sums(n)[0] < third < column_sums(n)[1] for n in range(8, 65)))
    show("third", "∫_0^1 x² dx = 1/3", isclose(simpson(lambda x: x * x, 0, 1), 1 / 3))
    show("third", "P/π = 1/3")
    show("third", "P = π/3")
    show("third", "1/2", isclose(simpson(lambda x: x, 0, 1), 0.5))
    show("third", "1/3", isclose(simpson(lambda x: x * x, 0, 1), 1 / 3))
    show("third", "(1/2)² = 1/4", F(1, 2) ** 2 == F(1, 4))


def rule():
    friend, area = (lambda r: 2 * F(r)), (lambda r: F(r) ** 2)          # both as multiples of pi
    show("slip_ask", "P = ∫_0^{2π} r dθ")
    show("slip_ask", "r = 2")
    show("slip_ask", "2 · 2π = 4π", friend(2) == 4)
    show("slip_ask", "π · 2² = 4π", area(2) == 4)
    show("slip_ask", "r = ?")
    show("slip_ask", "r > 0", friend(0) == area(0) == 0)              # at 0 the two agree, so 0 is excluded
    show("slip_answer", "r = 1: 2π, π", (friend(1), area(1)) == (2, 1))
    show("slip_answer", "r = 3: 6π, 9π", (friend(3), area(3)) == (6, 9))
    show("slip_answer", "r = 2: 4π, 4π", (friend(2), area(2)) == (4, 4))
    show("slip_answer", "r: 2πr, πr²", all(isclose(simpson(lambda t: r, 0, 2 * pi), 2 * pi * r) for r in (0.5, 1, 2, 3)))
    show("slip_answer", "2πr = πr², r > 0: r = 2", [k for k in range(1, 401) if friend(F(k, 40)) == area(F(k, 40))] == [80])

    show("why_square", "× 2")
    show("why_square", "× 4", all(sector(2 * r, F(1, 9)) == 4 * sector(r, F(1, 9)) for r in (F(1, 3), 1, 5)))
    show("why_square", "2² = 4", 2**2 == 4)
    show("why_square", "πr² · Δθ/(2π) = ½r²Δθ", all(isclose(pi * r * r * d / (2 * pi), r * r * d / 2) for r in (0.75, 1, 3) for d in (0.2, pi / 3)))
    check("why_square", "the brief's sector, r = 3 and pi/3, is 3pi/2", isclose(9 * (pi / 3) / 2, 3 * pi / 2))

    a, b, n = pi / 6, 5 * pi / 6, 5
    r = lambda t: 0.75 + 0.15 * cos(4 * t)
    grid = [[r(a + (b - a) * (i + k / 200) / n) for k in range(201)] for i in range(n)]
    lo, up = (sum(f(g) ** 2 for g in grid) * (b - a) / n / 2 for f in (min, max))
    for item in ("r = r(θ)", "0 ≤ ρ ≤ r(θ)", "α ≤ θ ≤ β"):
        show("region", item)
    show("region", "r(θ) ≥ 0", min(map(min, grid)) >= 0)
    show("region", "β - α ≤ 2π", b - a <= 2 * pi)
    for item in ("m_i = min r on [θ_i, θ_{i+1}]", "M_i = max r on [θ_i, θ_{i+1}]"):
        show("formula", item)
    whole = simpson(lambda t: r(t) ** 2, a, b) / 2
    show("formula", "s = ½ Σ m_i² Δθ_i", 0.8 * whole < lo < whole)
    show("formula", "S = ½ Σ M_i² Δθ_i", whole < up < 1.3 * whole)
    show("formula", "s ≤ P ≤ S", lo <= whole <= up)
    show("formula", "s ≤ ½ ∫_α^β r(θ)² dθ ≤ S", all(isclose(min(f * f for f in g), min(g) ** 2) and isclose(max(f * f for f in g), max(g) ** 2) for g in grid))

    def gap(m):
        parts_ = [[r(a + (b - a) * (i + k / 60) / m) for k in range(61)] for i in range(m)]
        return sum(max(g) ** 2 - min(g) ** 2 for g in parts_) * (b - a) / m / 2
    show("formula", "S - s → 0, max Δθ_i → 0", gap(5) > gap(10) > gap(20) > gap(40) > gap(400) and gap(400) < 0.004)
    check("formula", "example curve: in the middle part the largest distance 0,9 is inside, at pi/2",
          isclose(max(grid[2]), 0.9) and max(grid[2]) > max(grid[2][0], grid[2][-1]) + 0.01 and isclose(r(pi / 2), 0.9))
    show("formula", "P = ½ ∫_α^β r(θ)² dθ", isclose(simpson(lambda t: (t / (2 * pi)) ** 2, 0, 2 * pi) / 2, pi / 3))


def lemniscate():
    turn = [k * pi / 360 for k in range(720)]                           # half degrees, one turn
    has = lambda t: cos(2 * t) >= -1e-12
    show("task_ask", "r² = cos 2θ")
    show("task_ask", "r ≥ 0")
    show("task_ask", "P = ?")
    for k, item in enumerate(("-π/4", "0", "π/4", "π/2", "3π/4", "π", "5π/4", "3π/2")):
        show("task_ask", item, isclose(eval(re.sub(r"(\d)π", r"\1*π", item).replace("π", "pi")), (k - 1) * pi / 4))
    show("task_ask", "-π/4 ≤ θ ≤ 7π/4", isclose(7 * pi / 4 - (-pi / 4), 2 * pi))
    near = lambda t, m: abs(sin((t - m) / 2)) <= sin(pi / 8) + 1e-12    # within pi/4 of the direction m
    show("draw", "-π/4 ≤ θ ≤ π/4", all(has(t) for t in turn if near(t, 0)))
    show("draw", "3π/4 ≤ θ ≤ 5π/4", all(has(t) for t in turn if near(t, pi)))
    show("draw", "cos 2θ ≥ 0", all(has(t) == (near(t, 0) or near(t, pi)) for t in turn))
    show("draw", "cos 2θ = 0: r = 0", all(isclose(cos(2 * q), 0, abs_tol=1e-12) for q in (-pi / 4, pi / 4, 3 * pi / 4, 5 * pi / 4)))
    show("draw", "cos 2θ < 0", sum(not has(t) for t in turn) == 358)
    show("draw", "cos θ ≥ 0", isclose(cos(pi / 2), 0, abs_tol=1e-12) and cos(2 * pi / 2) < 0)
    check("draw", "the curve stays in the unit disc and reaches it at 0 and pi", all(sqrt(max(0, cos(2 * t))) <= 1 for t in turn) and cos(0) == 1)

    half = lambda lo, hi: (sin(2 * hi) - sin(2 * lo)) / 4               # 1/2 of the integral of cos 2t
    show("area_ask", "P = ?")
    show("area_ask", "r(θ + π) = r(θ)", all(isclose(cos(2 * (q + pi)), cos(2 * q), abs_tol=1e-12) for q in turn))
    show("area_ask", "P_1 = ½ ∫_{-π/4}^{π/4} cos 2θ dθ")
    show("area_ask", "(½ sin 2θ)' = cos 2θ", all(isclose((sin(2 * t + 2e-6) - sin(2 * t - 2e-6)) / 4e-6, cos(2 * t), abs_tol=1e-6) for t in turn))
    show("area_answer", "P_1 = ¼(1 - (-1)) = 1/2",
         isclose(half(-pi / 4, pi / 4), 0.5) and isclose(simpson(lambda q: cos(2 * q), -pi / 4, pi / 4) / 2, 0.5) and F(1, 4) * 2 == F(1, 2))
    show("area_answer", "P = 2 · 1/2 = 1", isclose(half(3 * pi / 4, 5 * pi / 4), 0.5) and 2 * F(1, 2) == 1)
    show("area_answer", "P = 1", isclose(half(-pi / 4, pi / 4) + half(3 * pi / 4, 5 * pi / 4), 1))
    show("area_answer", "½ ∫_{-π/4}^{7π/4} cos 2θ dθ = 0", isclose(half(-pi / 4, 7 * pi / 4), 0, abs_tol=1e-12))
    check("area_answer", "the two humps below the axis are as large as the two above it",
          isclose(half(pi / 4, 3 * pi / 4) + half(5 * pi / 4, 7 * pi / 4), -1) and isclose(half(-pi / 4, pi / 4) + half(3 * pi / 4, 5 * pi / 4), 1))

    for item in ("P = ½ ∫_α^β r(θ)² dθ", "r(θ) ≥ 0", "β - α ≤ 2π", "× 2", "× 4"):
        show("takeaway", item)
    petals = lambda k: sum(cos(k * t) * cos(k * (t + pi / 360)) < 0 for t in [x + pi / 1000 for x in turn])
    flower = lambda k: simpson(lambda t: cos(k * t) ** 2, 0, 2 * pi) / 2
    show("closing", "r = abs(cos 2θ)", petals(2) == 4)
    show("closing", "r = abs(cos 3θ)", petals(3) == 6)
    check("closing", "the answer in BRIEF.md is right (not printed here)", isclose(flower(2), pi / 2) and isclose(flower(3), pi / 2))


# ---- the numbers in the voice; a multiple of pi is the pair ("π", fraction)
def times_pi(v):
    return "π", F(v)


SIXTYFOURTH = " վաթսունչորսերորդ"
WORDS = {"ինը" + SIXTYFOURTH: F(9, 64), "տասնչորս" + SIXTYFOURTH: F(14, 64), "երեսուն" + SIXTYFOURTH: F(30, 64),
         "երեսուներկու" + SIXTYFOURTH: F(32, 64), "ինը տասնվեցերորդ": F(9, 16), "երեք տասնվեցերորդ": F(3, 16), "երեք քառորդ": F(3, 4),
         "քսանյոթ հարյուրերորդ": F(27, 100), "մեկ ութերորդ": F(1, 8), "մեկ տասնվեցերորդ": F(1, 16), "մեկ քառորդ": F(1, 4), "մեկ երրորդ": F(1, 3), "մեկ երկրորդ": F(1, 2),
         "մինուս պի քառորդ": times_pi(F(-1, 4)), "պի քառորդ": times_pi(F(1, 4)), "պի երկրորդ": times_pi(F(1, 2)), "երկու պի": times_pi(2),
         "չորս պի": times_pi(4), "վեց պի": times_pi(6), "ինը պի": times_pi(9), "պի": times_pi(1), "քառորդ": F(1, 4), "կես": F(1, 2),
         "կրկնակի": F(2), "եռակի": F(3), "զրո": F(0), "մեկ": F(1), "երկու": F(2), "երեք": F(3), "չորս": F(4), "վեց": F(6), "ութ": F(8)}
ENDING = r"(?:սինը|սն|սը|ը|ն|ի|յի|ով|ից|ում)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|ինն|տաս|քսան|երեսուն|քառասուն|հիսուն|վաթսուն|"
                       r"յոթանասուն|հարյուր|հազար|կես|քառորդ|կրկնակի|եռակի|պի(?=\W|ի\W|ն\W))\w*")
NOT_A_NUMBER = {"մեկնաբանություններում"}                   # "in the comments"
NO_VALUE = ("պին կրճատվում", "ոչ մի պի")                    # "pi cancels", "there is no pi"


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    for phrase in NO_VALUE:
        t = t.replace(phrase, " ")
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    own = sector(F(3, 4), F(1, 4))
    want = {
        "hook": [1],                                        # one full turn
        "guess_ask": [F(1, 2), F(1, 3), F(1, 4), 3],        # three options, "all three"
        "share_ask": [1, 4, F(3, 4)],
        "share_answer": [own, F(3, 4), F(3, 4) ** 2, F(1, 4), F(3, 4) * F(1, 4)],
        "fan": [inner(4), outer(4), 2, F(1, 2), F(32, 64)],
        "red_ask": [2 * 4],
        "fold": [outer(8) - inner(8), 1, 8, 1, 1],          # one full sector, one of eight; one over n
        "quarter_out": [F(int(inner(8) * 100 + F(1, 2)), 100), F(1, 4), F(1, 3), 2],
        "match": [F(1, 4), F(3, 4) ** 2, own, 8],
        "third": [2, 2, F(1, 3), F(1, 3), F(1, 2), F(1, 2) ** 2],
        "slip_ask": [2, times_pi(2), times_pi(2 * 2), times_pi(2**2)],
        "slip_answer": [1, times_pi(2 * 1), times_pi(1**2), 2, 1],
        "why_square": [2, 2, 2, 2**2, times_pi(2), F(1, 2)],
        "region": [1],                                      # at most one turn
        "formula": [2, 2, F(1, 2), 0],                      # these two sums, the same two, half of the square, to zero
        "task_ask": [2, 1],
        "draw": [times_pi(F(-1, 4)), times_pi(F(1, 4)), 2, times_pi(F(1, 2)), 2],
        "area_ask": [F(1, 2), 2],                           # half a turn, two petals
        "area_answer": [1, F(1, 2), 2, 1, 0],
        "takeaway": [F(1, 2), 2, 4, 1],
        "closing": [2, 2, 3, 2],
    }
    say = lambda v: f"{v[1]}π" if isinstance(v, tuple) else str(v)
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        check(beat, f"voice: {', '.join(map(say, got)) or 'no number'}", got == want.get(beat))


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


# (stop, strings that would give its answer away, English or plan, then Armenian): none of them up to and including the beat of the stop
SECRET = [
    ("guess_ask", ["π/3", "x²", "square"], ["քառակուս", "պարաբոլ"]),
    ("share_ask", ["9/64", "9/16", "3/16", "Nine", "square of"], ["վաթսունչորս", "տասնվեց", "քառակուս"]),
    ("red_ask", ["1/8", "S - s", "full sector", "One eighth", "140/512", "204/512", "close the fan"], ["մեկ ութերորդ", "լրիվ սեկտոր", "փակենք"]),
    ("slip_ask", ["½", "Δθ/(2π)", "2πr", "length of the circle", "half of the square", "four times"], ["շրջանագծի երկարություն", "քառակուսու կես", "չորս անգամ"]),
    ("task_ask", ["emniscate", "∞", "infinity", "cos 2θ ≥", "≤ π/4", "opposite", "petal"], ["լեմնիսկատ", "անվերջության", "հակառակ", "պի քառորդ", "թերթիկ"]),
    ("area_ask", ["P = 1", "unit square", "= 1/2", "both together"], ["միավոր քառակուս", "միասին՝ մեկ"]),
]
CLOSING_SECRET = (["π/2", "equal area", "both cover", "the same area", "half of the disc", "six", "four"], ["պի երկրորդ", "հավասար", "շրջանի կես", "նույնքան", "չորս", "վեց"])


def plan_against_voice(text):
    rows = table("beats:ma_polar", 4)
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
        hold = [float(h.replace(",", ".")) for h in re.findall(r"\*\*hold ([\d,]+) s", screen)]
        check(key, f"hold in the table: {hold or 'none'}", hold == ([float(HOLD[key])] if key in HOLD else []))
        if key in PAUSE:
            check(key, "the ring starts after the voice and has the length of the pause", f"after the voice the ring, {PAUSE[key]} s" in screen)
    for stop, words, spoken_words in SECRET:
        until = rows[:keys.index(stop) + 1]
        early = [(k[0], w) for k in until for w in words if w in k[1] + k[2] + k[3]]
        early += [(k, w) for k in keys[:keys.index(stop) + 1] for w in spoken_words if w in text[k].lower()]
        check(stop, f"none of the {len(words) + len(spoken_words)} listed strings of the answer up to this beat{': ' + str(early) if early else ''}", not early)
    last = " ".join(rows[-1][1:])
    early = [w for w in CLOSING_SECRET[0] if w in last] + [w for w in CLOSING_SECRET[1] if w in text["closing"].lower()]
    check("closing", f"nothing of the listed answer is said or written{': ' + str(early) if early else ''}", not early)
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")


def seconds(s, rate=RATE):
    return len(s) / rate * 60


def stops_and_length(text):
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table("stops:ma_polar", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four", {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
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
    check("length", line, 510 <= t <= 530)
    check("length", "PLAN.md says the same", line in " ".join(PLAN.read_text(encoding="utf-8").split()))
    slow = t + size / SLOW * 60 - size / RATE * 60
    check("length", f"at {SLOW} characters a minute {int(slow // 60)}:{int(slow % 60):02d}, at most 9:00", slow <= 540)


# (beat, the move starts at this phrase, it must be over at the next cue (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "Ճառագայթը հավասարաչափ", "Կետի հետագիծը", 9.0),                  # the one turn that draws the spiral
    ("share_ask", "Վերջին մասում", "այս սեկտորն", 2.5),
    ("share_answer", "լրիվ շրջանը", "դրա քառորդը", 1.2),                     # the sector opens to the whole disc
    ("fan", "Ամեն մասում", "տասնչորս վաթսունչորսերորդն", 5.0),              # the ray leaves the inner fan
    ("fan", "Ամենամեծ հեռավորություններով", "երեսուն վաթսունչորսերորդ", 3.8),  # and the outer one
    ("red_ask", "Ամեն կտոր սկսվում է", "հետ պտտեք", 3.5),                   # seven arcs, one after another
    ("fold", "Երկրորդը կանգնում է", "երրորդը՝", 1.2),
    ("fold", "երրորդը՝", "մյուսները՝ միասին", 1.2),
    ("fold", "մյուսները՝ միասին", "մեկ լրիվ սեկտոր", 1.4),
    ("fold", "Էն հավասար մասի", None, 1.6 + 1.5),
    ("match", "Իքսը պտույտի", "կետի հեռավորությունն", 2.0),
    ("match", "պտտենք ճառագայթը", "Ձևերը տարբեր են", 4.4),                   # one turn over both pictures
    ("third", "Մասերը շատացնելիս", "մեկ երրորդի", 5.0),
    ("slip_ask", "որի շառավիղը երկու է", "Ամբողջ պտույտը", 1.2),
    ("slip_answer", "Ձեր շառավիղն էլ", "շրջանագծի երկարությունը", 3.6),       # the radius runs from 1 to 3
    ("slip_answer", "շրջանագծի երկարությունը", "երբ շառավիղը երկու է", 2.0),   # and back to 2
    ("why_square", "մեծացրած և՛ երկարությամբ", "չորս անգամ մեծ է", 1.4),
    ("region", "Պատկերը կենտրոնից", "ոչ ավելի, քան", 3.0),
    ("formula", "Մասերը մանրացնելիս", "ուրեմն մակերեսն", 4.0),
    ("draw", "Այնտեղ կրկնակի անկյան", "Մյուս անկյունների", 3.0),            # the right petal
    ("draw", "Մյուս անկյունների", "Եթե հասել եք", 1.2 + 3.0 + 1.2),          # gap, left petal, gap
    ("area_ask", "Կես պտույտից հետո", "Աջ թերթիկի ինտեգրալը", 2.4),
    ("closing", "Առաջինի դեպքում", "երկրորդի դեպքում", 2.6),
    ("closing", "երկրորդի դեպքում", "Համեմատեք", 2.2),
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
    spiral()
    rule()
    lemniscate()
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
