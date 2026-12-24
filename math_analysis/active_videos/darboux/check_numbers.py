"""The numbers, anchors, stops and length of the Darboux video, checked exactly (fractions), beat by beat.

Run from anywhere (about 2 s, standard library only, writes no file):
    python -I math_analysis/active_videos/darboux/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here, `show()` registers the string a screen may carry;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages, the stops, the big moves, the
     length at 710 characters a minute with every pause, every hold and the short silence after each beat.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_darboux.hy.json"
RATE = 710                                                  # characters a minute
PAUSE = {"point_ask": 6, "gap_ask": 7, "parts_ask": 5, "dirichlet_ask": 7, "slip_ask": 7, "task_ask": 7}
HOLD = {"upper": 1.5, "slide": 3, "task_answer": 1.5, "closing": 2}  # silence after the voice, for the picture alone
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


# ---- the functions and their sums; all are monotone, so on a closed part the exact bounds are the values at its ends
def square(x):
    return x * x


def recip(x):
    return 1 / F(x)


def stairs(x):
    """1/[1/x], 0 at 0: increasing on [0, 1], a jump at 1/2, 1/3, 1/4, ..."""
    return F(1, int(1 / F(x))) if x else F(0)


def equal(n, a=0, b=1):
    return [F(a) + F(b - a) * i / n for i in range(n + 1)]


def bounds(f, p):
    return [(min(f(u), f(v)), max(f(u), f(v))) for u, v in zip(p, p[1:])]


def lower(f, p):
    return sum(m * (v - u) for (m, _), u, v in zip(bounds(f, p), p, p[1:]))


def upper(f, p):
    return sum(M * (v - u) for (_, M), u, v in zip(bounds(f, p), p, p[1:]))


def lam(p):
    return max(v - u for u, v in zip(p, p[1:]))


def ends_are_bounds(f, p):
    """On a fine grid inside each part no value leaves the interval between the values at the ends."""
    return all(m <= f(u + (v - u) * k / 24) <= M for (m, M), u, v in zip(bounds(f, p), p, p[1:]) for k in range(25))


def stacks(f, p):
    """Sorted by height, each rectangle starts where the one before it ended, from the lowest to the highest value."""
    b = sorted(bounds(f, p))
    return all(lo[1] == hi[0] for lo, hi in zip(b, b[1:])) and (b[0][0], b[-1][1]) == tuple(sorted((f(p[0]), f(p[-1]))))


def clear_way(f, p):
    """Sliding towards the low end of the graph, a rectangle meets no upper column: they all end at its lower edge or below."""
    b = bounds(f, p)
    return all(b[j][1] <= b[i][0] for i in range(len(b)) for j in range(len(b)) if b[j][0] < b[i][0])


def sums():
    p4, p8 = equal(4), equal(8)
    lo4, up4, lo8, up8 = lower(square, p4), upper(square, p4), lower(square, p8), upper(square, p8)
    show("hook", "f(x) = x²")
    check("lower", "the bounds of x² on every part are at its ends", ends_are_bounds(square, p4) and ends_are_bounds(square, p8))
    for k, item in enumerate(("0", "1/16", "4/16", "9/16")):
        show("lower", item, square(p4[k]) == F(item))
    show("lower", "(0 + 1/16 + 4/16 + 9/16) · 1/4 = 14/64", lo4 == F(0 + 1 + 4 + 9, 16) / 4 == F(14, 64))
    show("lower", f"14/64 ≈ {dec(lo4, 2)}", dec(lo4, 2) == "0,22")
    show("upper", "(1/16 + 4/16 + 9/16 + 16/16) · 1/4 = 30/64", up4 == F(1 + 4 + 9 + 16, 16) / 4 == F(30, 64))
    show("upper", f"30/64 ≈ {dec(up4, 2)}", dec(up4, 2) == "0,47")
    show("upper", "14/64 < A < 30/64", lo4 < F(1, 3) < up4)
    inset = lambda x: (x - F(2, 5)) ** 2 + F(1, 5) if x < 1 else F(3, 10)
    near = [inset(F(k, 1000)) for k in range(1001)] + [inset(1 - F(1, 10**k)) for k in range(1, 9)]
    check("upper", "inset: the lower bound 1/5 is reached at 2/5", min(near) == inset(F(2, 5)) == F(1, 5))
    check("upper", "inset: the upper bound 14/25 is approached and not reached",
          max(near) < F(14, 25) and F(14, 25) - max(near) < F(1, 10**6))
    show("upper", "m_i = inf f on I_i")
    show("upper", "M_i = sup f on I_i")
    show("upper", "s = Σ m_i Δx_i", lo4 == sum(min(square(F(i, 4)), square(F(i + 1, 4))) * F(1, 4) for i in range(4)))
    show("upper", "S = Σ M_i Δx_i", up4 == sum(max(square(F(i, 4)), square(F(i + 1, 4))) * F(1, 4) for i in range(4)))

    one = [F(0), F(1)]
    s, S = (lambda t: lower(square, [F(0), t, F(1)])), (lambda t: upper(square, [F(0), t, F(1)]))
    show("point_answer", "0", lower(square, one) == 0)
    show("point_answer", "1", upper(square, one) == 1)
    show("point_answer", "1/2 · 1/4 = 1/8", s(F(1, 2)) == F(1, 2) * F(1, 4) == F(1, 8))
    show("point_answer", "1/2 · 1/4 + 1/2 · 1 = 5/8", S(F(1, 2)) == F(1, 2) * F(1, 4) + F(1, 2) == F(5, 8))
    check("point_answer", "both changed heights are 1/4, the sums are 1/8 and 5/8", square(F(1, 2)) == F(1, 4))
    grid = [F(k, 40) for k in range(41)]
    parts = [([inset(x) for x in grid], [inset(x) for x in grid if x <= c], [inset(x) for x in grid if x >= c]) for c in grid[1:-1]]
    show("point_answer", "m' ≥ m_i, m'' ≥ m_i", all(min(a) >= min(w) and min(b) >= min(w) for w, a, b in parts))
    show("point_answer", "M' ≤ M_i, M'' ≤ M_i", all(max(a) <= max(w) and max(b) <= max(w) for w, a, b in parts))
    show("point_answer", "Δ' + Δ'' = Δx_i", all((c - grid[0]) + (grid[-1] - c) == grid[-1] - grid[0] for c in grid))
    check("point_answer", "wherever the point is, s does not fall below 0 and S does not grow above 1",
          all(s(F(k, 60)) >= 0 and S(F(k, 60)) <= 1 for k in range(1, 60)))
    check("point_answer", "options a and c are wrong for divisions into 1 to 8 parts and 15 places of the new point", all(
        lower(square, q) >= lower(square, equal(n)) and upper(square, q) <= upper(square, equal(n))
        for n in range(1, 9) for k in range(1, 60, 4) for q in [sorted({*equal(n), F(k, 60)})]))

    p3, both = equal(3), sorted({*equal(3), *p4})
    s1, sb, Sb, S2 = lower(square, p3), lower(square, both), upper(square, both), up4
    check("any_two", "three and four equal parts together: seven points, six parts", len(both) == 7)
    show("any_two", "s_1 ≤ s ≤ S ≤ S_2", s1 <= sb <= Sb <= S2)
    show("any_two", f"s_1 ≈ {dec(s1, 3)}", dec(s1, 3) == "0,185")
    show("any_two", f"s ≈ {dec(sb, 3)}", dec(sb, 3) == "0,243")
    show("any_two", "S = 0,4375", Sb == F(4375, 10000))
    show("any_two", f"S_2 ≈ {dec(S2, 3)}", dec(S2, 3) == "0,469")
    check("any_two", "every lower sum is at most every upper one, 1 to 12 parts each",
          all(lower(square, equal(i)) <= upper(square, equal(j)) for i in range(1, 13) for j in range(1, 13)))

    show("gap_ask", "30/64 - 14/64 = 16/64", up4 - lo4 == F(16, 64))
    show("gap_ask", "16/64 = 1/4", F(16, 64) == F(1, 4))
    for item in ("1/4", "1/8", "1/16"):
        show("gap_ask", item)
    check("gap_ask", "option b is right, a and c are not", up8 - lo8 == F(1, 8))
    for item, x in (("f(3/4) = 36/64", F(3, 4)), ("f(7/8) = 49/64", F(7, 8)), ("f(1) = 64/64", F(1))):
        show("gap_ask", item, square(x) == F(item.split("= ")[1]))
    show("slide", "13/64 + 15/64 = 28/64", (square(F(7, 8)) - square(F(3, 4)), square(F(1)) - square(F(7, 8)), square(F(1)) - square(F(3, 4)))
         == (F(13, 64), F(15, 64), F(28, 64)))

    show("slide", "204/512 - 140/512 = 64/512", (up8, lo8) == (F(204, 512), F(140, 512)))
    show("slide", "64/512 = 1/8", F(64, 512) == F(1, 8))
    check("slide", "each rectangle starts where the one before it ended, from 0 to 1", stacks(square, p8))
    check("slide", "on the way to the left no rectangle crosses an upper column", clear_way(square, p8))
    check("slide", "the first rectangle already stands in the column (it starts at 0, over the first part)", bounds(square, p8)[0][0] == 0)

    for n in (4, 8):
        show("column", f"1/{n} · 1 = 1/{n}", upper(square, equal(n)) - lower(square, equal(n)) == F(1, n) * (square(1) - square(0)))
    show("column", "4 · 1/64 = 1/16", 4 * (up8 - lo8) / 8 == F(1, 16))
    show("column", "8 · 1/64 = 1/8", (up8 - lo8) / 8 == F(1, 64))
    check("column", "on average a new rectangle is a quarter of an old one", (up4 - lo4) / 4 == 4 * (up8 - lo8) / 8)
    b4, b8 = bounds(square, p4), bounds(square, p8)
    check("column", "the heights of the two new rectangles add up to the old one: together exactly half of it", all(
        sum(M - m for m, M in b8[2 * i:2 * i + 2]) == b4[i][1] - b4[i][0] for i in range(4)))
    check("column", "only narrower, not lower: eight rectangles of the old heights keep 1/4",
          sum(2 * (M - m) * F(1, 8) for m, M in bounds(square, p4)) == F(1, 4))
    p10 = equal(10)
    show("column", "s = 0,285", lower(square, p10) == F(285, 1000))
    show("column", "S = 0,385", upper(square, p10) == F(385, 1000))
    show("column", "S - s = 1/10", upper(square, p10) - lower(square, p10) == F(1, 10))
    show("column", "S - s = 1/n", all(upper(square, equal(n)) - lower(square, equal(n)) == F(1, n) for n in range(1, 31)))


def parts_and_rule():
    show("parts_ask", "S - s = 1/n")
    show("parts_ask", "S - s < 1/100")
    show("parts_answer", "n = 101", min(n for n in range(1, 300) if F(1, n) < F(1, 100)) == 101)
    p = equal(100)
    show("parts_answer", "s = 0,32835", lower(square, p) == F(32835, 10**5))
    show("parts_answer", "S = 0,33835", upper(square, p) == F(33835, 10**5))
    show("parts_answer", "1/100 = 1/100", upper(square, p) - lower(square, p) == F(1, 100))
    show("parts_answer", "1/101 < 1/100", F(1, 101) < F(1, 100))
    check("parts_answer", "the wrong answer 11 comes from 1/n² < 1/100", min(n for n in range(1, 99) if F(1, n * n) < F(1, 100)) == 11)

    show("parts_answer", "λ = 1/101", lam(equal(101)) == F(1, 101))
    show("criterion", "λ = 1/101")
    show("criterion", "S - s = 1/101 < 1/100", upper(square, equal(101)) - lower(square, equal(101)) == F(1, 101) < F(1, 100))
    show("criterion", "S - s → 0, λ → 0")
    for item in ("s ≤ L ≤ U ≤ S", "L = sup s", "U = inf S"):
        show("criterion", item)
    p4 = equal(4)
    points = [[u + (v - u) * F(k, 7) for u, v in zip(p4, p4[1:])] for k in range(8)]
    check("criterion", "a Riemann sum with any points lies between s and S", all(lower(square, p4) <= sum(square(x) / 4 for x in q) <= upper(square, p4) for q in points))


def break_it():
    # every part holds a rational point (its end) and an irrational one (end + length/√2), so the bounds are 0 and 1
    for item in ("χ(x) = 1", "χ(x) = 0", "n = 1000"):
        show("dirichlet_ask", item)
    show("dirichlet_answer", "s = 0", sum(0 * F(1, 1000) for _ in range(1000)) == 0)
    show("dirichlet_answer", "S = 1", sum(1 * F(1, 1000) for _ in range(1000)) == 1)
    show("dirichlet_answer", "1000 · 1/1000 · 1 = 1", 1000 * F(1, 1000) * 1 == 1)
    show("dirichlet_answer", "2000 · 1/2000 · 1 = 1", 2000 * F(1, 2000) * 1 == 1)
    show("dirichlet_answer", "S - s = 1", 1 - 0 == 1)
    show("slip_ask", "f(1/2) = 1")
    show("slip_ask", "[x_i, x_{i+1}]")

    def spike_upper(n, c=F(1, 2)):
        p = equal(n)
        return sum(v - u for u, v in zip(p, p[1:]) if u <= c <= v), sum(u <= c <= v for u, v in zip(p, p[1:]))
    show("spike", "s = 0")
    check("spike", "with five parts the point is inside one part", spike_upper(5) == (F(1, 5), 1))
    check("spike", "the settled ORANGE mark at n = 100 is at 0,02, not at 0", dec(spike_upper(100)[0], 2) == "0,02")
    for n, item, columns in ((4, "S = 2/4", 2), (20, "S = 2/20", 2), (100, "S = 2/100", 2)):
        show("spike", item, spike_upper(n) == (F(item[4:]), columns))
    show("spike", "S - s ≤ 2λ", all(spike_upper(n)[0] <= 2 * F(1, n) and spike_upper(n)[1] <= 2 for n in range(1, 200)))

    p = [F(q, 100) for q in (0, 10, 22, 30, 45, 75, 100)]
    grid = [F(k, 420) for k in range(421)]
    check("jumps", "1/[1/x] increases on [0, 1]", all(stairs(u) <= stairs(v) for u, v in zip(grid, grid[1:])))
    check("jumps", "it jumps at 1/k: 1/k at the point, 1/(k - 1) right after it",
          all(stairs(F(1, k)) == F(1, k) and stairs(F(1, k) + F(1, 10**6)) == F(1, k - 1) for k in range(2, 60)))
    check("jumps", "steps as drawn: 1 on (1/2, 1], 1/2 on (1/3, 1/2], 1/3 on (1/4, 1/3]",
          [stairs(F(3, 4)), stairs(F(2, 5)), stairs(F(3, 10))] == [1, F(1, 2), F(1, 3)])
    show("jumps", "f(x) = 1/[1/x], 0 < x ≤ 1")
    show("jumps", "f(0) = 0", stairs(F(0)) == 0)
    check("jumps", "the bounds are at the ends of the parts, jumps included", ends_are_bounds(stairs, p))
    check("jumps", "the rectangles of unequal parts stack without gaps and have a free way", stacks(stairs, p) and clear_way(stairs, p))
    check("jumps", "five rectangles are visible, the first one is in place, so four glide",
          sum(M > m for m, M in bounds(stairs, p)) == 5 and bounds(stairs, p)[0][0] == 0)
    gap = upper(stairs, p) - lower(stairs, p)
    show("jumps", "λ = 0,3", lam(p) == F(3, 10))
    show("jumps", f"S - s ≈ {dec(gap, 2)}", dec(gap, 2) == "0,21")
    show("jumps", "0,21 < 0,3", gap < lam(p) * (stairs(1) - stairs(0)))
    show("jumps", "S - s ≤ λ(f(b) - f(a))", all(
        upper(f, q) - lower(f, q) <= lam(q) * abs(f(q[-1]) - f(q[0]))
        for f, a, b in ((square, 0, 1), (stairs, 0, 1), (recip, 1, 2)) for i in range(1, 60, 7) for j in range(i + 1, 60, 5)
        for q in [[F(a), a + F(i, 60), a + F(j, 60), F(b)]]))


def third():
    s_n = lambda n: F(sum(k * k for k in range(n)), n**3)
    show("third", "s_n = (0² + 1² + ... + (n-1)²)/n³ → 1/3", all(
        s_n(n) == lower(square, equal(n)) == F((n - 1) * (2 * n - 1), 6 * n * n) for n in range(1, 31))
        and all(0 < F(1, 3) - s_n(n) < F(1, 2 * n) for n in range(1, 200)))
    show("third", "S_n - s_n = 1/n", all(upper(square, equal(n)) - s_n(n) == F(1, n) for n in range(1, 31)))
    show("third", "1/3")


def tasks():
    gap = lambda n: upper(recip, equal(n, 1, 2)) - lower(recip, equal(n, 1, 2))
    show("task_ask", "f(x) = 1/x")
    show("task_ask", "f(1) = 1", recip(1) == 1)
    show("task_ask", "f(2) = 1/2", recip(2) == F(1, 2))
    show("task_ask", "S - s < 1/10")
    p6 = equal(6, 1, 2)
    check("task_answer", "six is the least number of parts", [gap(n) < F(1, 10) for n in range(1, 8)] == [False] * 5 + [True] * 2)
    check("task_answer", "bounds at the ends, a gapless column, a free way to the right, the lowest one over the last part",
          ends_are_bounds(recip, p6) and stacks(recip, p6) and clear_way(recip, p6) and bounds(recip, p6)[-1][0] == F(1, 2))
    show("task_answer", "1 - 1/2 = 1/2", recip(1) - recip(2) == F(1, 2))
    show("task_answer", "h = 1", 11 == min(n for n in range(1, 60) if F(1, n) * 1 < F(1, 10)))
    show("task_answer", "h = 1/2", 6 == min(n for n in range(1, 60) if F(1, n) * F(1, 2) < F(1, 10)))
    show("task_answer", "S - s = 1/(2n)", all(gap(n) == F(1, 2 * n) for n in range(1, 31)))
    show("task_answer", "1/11 < 1/10", min(n for n in range(1, 60) if F(1, n) < F(1, 10)) == 11)
    show("task_answer", "1/(2·5) = 1/10", gap(5) == F(1, 10))
    show("task_answer", "1/(2·6) = 1/12", gap(6) == F(1, 12))
    show("task_answer", "1/12 < 1/10", F(1, 12) < F(1, 10))
    show("task_answer", f"s ≈ {dec(lower(recip, p6), 3)}", dec(lower(recip, p6), 3) == "0,653")
    show("task_answer", f"S ≈ {dec(upper(recip, p6), 3)}", dec(upper(recip, p6), 3) == "0,737")
    show("takeaway", "S - s → 0, λ → 0")
    show("takeaway", "S - s ≤ λ·abs(f(b) - f(a))", all(
        upper(f, q) - lower(f, q) <= lam(q) * abs(f(q[-1]) - f(q[0]))
        for f, a in ((square, 0), (recip, 1)) for i in range(1, 60, 9) for q in [[F(a), a + F(i, 60), F(a + 1)]]))
    show("closing", "f(p/q) = 1/q")
    show("closing", "f(0) = f(1) = 1", F(1, F(0).denominator) == F(1, F(1).denominator) == 1)
    show("closing", "f(2/3) = 1/3", F(1, F(2, 3).denominator) == F(1, 3))
    show("closing", "f(1/2) = 1/2", F(1, F(1, 2).denominator) == F(1, 2))


# ---- the numbers in the voice
HUNDREDTHS = "զրո ամբողջ {} հարյուրերորդական"
WORDS = {HUNDREDTHS.format("քսաներկու"): F(22, 100), HUNDREDTHS.format("քառասունյոթ"): F(47, 100),
         "մեկ քառորդ": F(1, 4), "մեկ ութերորդ": F(1, 8), "հինգ ութերորդ": F(5, 8), "մեկ տասնվեցերորդ": F(1, 16),
         "մեկ հարյուրերորդ": F(1, 100), "մեկ տասներորդ": F(1, 10), "մեկ երկրորդ": F(1, 2), "մեկ երրորդ": F(1, 3),
         "երկու երրորդ": F(2, 3), "հարյուր մեկ": F(101), "զրո": F(0), "մեկ": F(1), "երկու": F(2), "չորս": F(4), "հինգ": F(5),
         "վեց": F(6), "ութ": F(8), "տասնմեկ": F(11), "հարյուր": F(100), "հազար": F(1000), "կրկնակի": F(2)}
ENDING = r"(?:սը|սն|սի|ը|ն|ի|ով|ից|յից|յի|յում)?"
READ = re.compile(r"(?<!\w)(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|չորս|հինգ|վեց|յոթ|ութ|ինը|տաս|քսան|երեսուն|քառասուն|հիսուն|վաթսուն|"
                       r"յոթանասուն|հարյուր|հազար|միլիոն|կես|քառորդ|կրկնակի)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում", "կեսում"}          # "in the comments", "in the half" (the point 1/2, shown)


def spoken(text):
    """The numbers of a text in the order they are said; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    rest = READ.sub(" ", t)
    left = [w for w in NUMBERISH.findall(rest) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [WORDS[m.group(1)] for m in READ.finditer(t)]


def voice(text):
    lo4, up4, s2, S2 = (g(square, equal(n)) for n in (4, 2) for g in (lower, upper))
    about = lambda v: F(int(v * 100 + F(1, 2)), 100)
    n01 = min(n for n in range(1, 300) if F(1, n) < F(1, 100))
    n1 = min(n for n in range(1, 60) if F(1, 2 * n) < F(1, 10))
    want = {
        "hook": [0, 1, 2, 2],                               # from 0 to 1; between two numbers; these two numbers
        "lower": [4, about(lo4)],
        "upper": [about(up4), 2],
        "point_ask": [1, 2, 2],                             # one more point; two sums; both
        "point_answer": [1, lower(square, equal(1)), upper(square, equal(1)), s2, S2],
        "any_two": [2],
        "gap_ask": [2, up4 - lo4, F(8, 4), up4 - lo4, F(1, 8), F(1, 16), 2],
        "slide": [upper(square, equal(8)) - lower(square, equal(8))],
        "column": [8, 1, 1, square(0), square(1), F(4, 64), 1],
        "parts_ask": [F(1, 100)],
        "parts_answer": [n01, n01 - 1, F(1, n01 - 1)],
        "criterion": [0, 0, 1, 2],                          # λ to 0; the difference to 0; exactly one number; these two
        "dirichlet_ask": [1, 0, 0, 1, 1000],
        "dirichlet_answer": [0, 1],
        "slip_ask": [1, 1, 0],                              # at one point 1, at the others 0
        "spike": [2, 0, 0, 1],                              # two parts; s = 0; to 0; one example
        "jumps": [F(1, 2), stairs(F(3, 4)), F(1, 3), stairs(F(2, 5)), 0, stairs(F(0))],  # after 1/2: 1, after 1/3: 1/2, at 0: 0
        "third": [2, F(1, 3)],
        "task_ask": [1, 1, 2, F(1, 10)],
        "task_answer": [n1, 1, recip(1), recip(2), 11, 1, n1 - 1, F(1, 2 * (n1 - 1)), n1],
        "takeaway": [2, 0, 1],
        "closing": [0, 1, F(2, 3), F(1, F(2, 3).denominator)],
    }
    for beat, t in text.items():
        try:
            got = spoken(t)
        except ValueError as e:
            check(beat, f"voice: {e}", False)
            continue
        check(beat, f"voice: {', '.join(map(str, got)) or 'no number'}", got == [F(v) for v in want.get(beat, [None])])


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
    rows = table("beats:ma_darboux", 4)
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
        unused = shown.get(key, set()) - set(re.findall(r"`([^`]+)`", numbers + screen))
        if unused:
            check(key, f"computed but not in PLAN.md: {sorted(unused)}", False)
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")


def seconds(s):
    return len(s) / RATE * 60


def stops_and_length(text):
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table("stops:ma_darboux", 7)}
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
    check("length", line, 420 <= t <= 540)
    check("length", "PLAN.md says the same", line in " ".join(PLAN.read_text(encoding="utf-8").split()))


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("lower", "կառուցենք այդ", "Սյուների մակերեսների", 3.0),                 # four columns
    ("upper", "ամեն մասում", None, 7.0),                                    # the closed part, two bounds, two sums
    ("point_answer", "Որտեղ էլ դնենք", "Նոր սյուները", 5.0),                # the general case, standing
    ("slide", "Երկրորդը կանգնում է", None, 1.6 + 1.6 + 5 * 0.85 + 1.0),    # seven slides and a look at the result
    ("column", "Մասերը կիսելիս", "Մեկ տասնվեցերորդ կլիներ", 3.0),
    ("parts_answer", "Հարյուր մասի դեպքում", "Պահենք ձեր", 6.0),
    ("criterion", "երբ ամենաերկար", "Այդ դեպքում", 6.0),
    ("dirichlet_answer", "Մասերը կիսելիս", "Ֆունկցիան սահմանափակ", 7.0),
    ("spike", "Մանրացնելիս դրանք", "Խզում կա", 5.0),
    ("jumps", "Սահեցնենք ձախ", "Մանրացնելիս այն", 4 * 1.2),
    ("third", "Մասերը շատացնելիս", None, 6.0),
    ("task_answer", "սահեցնում ենք աջ", "Սյան լայնությունը", 1.2),           # all five together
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
    sums()
    parts_and_rule()
    break_it()
    third()
    tasks()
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
