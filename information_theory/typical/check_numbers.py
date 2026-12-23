"""Every number the video on typical reports shows or says, checked with integers and fractions, beat by beat in the order
of PLAN.md. Numbers spoken in words are not read from the narration; they were compared with these by hand.

Run from anywhere (about 6 s, standard library only):
    python -I information_theory/typical/check_numbers.py            # also logs to logs/check_numbers_typical.log
    python -I information_theory/typical/check_numbers.py --no-log   # writes nothing to the disk
Prints one line per check, exits 1 if any check fails.

Probabilities are exact fractions with p = 1/10; logarithms to base 2 are taken of the exact integers at the end, so a
rounded value is compared only after all sums are done. Besides the numbers it checks the claims of the main picture (the
line touches the curve at one point, the curve lies above every dot, the exact gap from dot to line is the logarithm of the
probability of the whole kind), the scene's own formulas against the exact ones, and PLAN.md against the narration: the
same beats, every anchor found in both languages in the right order, every decimal number of the beats table among the
numbers computed here, and a sign ≈ in front of the rounded ones in its last column.
"""
import json
import logging
import re
import sys
import time
from fractions import Fraction as F
from math import comb, lgamma, log2
from math import log as ln
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "typical.hy.json"
THINKING = {"ask": 5, "task_ask": 6}                       # seconds of silence after these beats
RATE = 710     # characters a minute, all pauses and holds included: 717 and 706 in the two linear algebra videos
P, Q = F(1, 10), F(9, 10)
log = logging.getLogger("check_numbers")
fails, done = [], [0]
ROUNDED = set()                                            # every value that near() has compared, as it is shown
GIVEN = {"0,1", "0,2", "0,3", "0,4", "0,5", "0,9", "0,01", "1,5", "1,8"}        # data and tick marks, exact as they stand


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def near(beat, what, value, shown, digits):
    """`shown` is `value` rounded to that many decimals."""
    ROUNDED.add(shown.lstrip("-"))
    check(beat, f"{what}: {float(value):.6g} shown as {shown}", f"{float(value):.{digits}f}".replace(".", ",") == shown)


def lb(x):
    """log2 of a positive fraction or integer, exact arithmetic up to the last step (log2 takes integers of any size)."""
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)


def h(q):
    q = float(q)
    return sum(-x * log2(x) for x in (q, 1 - q) if x > 0) + 0.0


def s(q, p=P):
    """Bits of surprise per patient of one report with the share q of positives."""
    return float(q) * -lb(p) + (1 - float(q)) * -lb(1 - p)


def one(n, k, p=P):
    return p**k * (1 - p) ** (n - k)


def kind(n, k, p=P):
    return comb(n, k) * one(n, k, p)


H = h(P)


def typical(n, eps=F(1, 10), p=P):
    return [k for k in range(n + 1) if abs(s(F(k, n), p) - h(p)) <= float(eps) + 1e-12]


def names(n, count, p=P):
    """The probability that `count` numbers can cover when they go to the most likely reports first (p < 1/2: fewest
    positives first); also where they end and which part of the last kind gets one."""
    left, k, got = count, 0, F(0)
    while left > 0:
        take = min(left, comb(n, k))
        got += take * one(n, k, p)
        part, left, k = F(take, comb(n, k)), left - take, k + 1
    return got, k - 1, part


def outside(n, eps):
    """Probability that a report is not typical, for n too large for fractions."""
    c = lgamma(n + 1)
    return 1 - sum(2 ** ((c - lgamma(k + 1) - lgamma(n - k + 1)) / ln(2) - n * s(k / n)) for k in range(n // 5) if abs(s(k / n) - H) <= eps)


def hook():
    near("hook", "all negative, ten patients", 100 * Q**10, "35", 0)
    near("hook", "all negative, ten patients, on the red column", Q**10, "0,35", 2)
    v = Q**1000
    check("hook", f"0,9^1000 = {float(v):.3g} is about 1,7 or 1,8 times 10^-46: 45 zeros after the comma",
          F(1, 10**46) < v < F(2, 10**46) and str(int(v * 10**60)).zfill(60).startswith("0" * 45 + "1"))
    near("hook", "0,9^1000 as a power of two", lb(v), "-152", 0)
    near("part", "0,9^1000 times 10^46", v * 10**46, "1,7", 1)
    check("hook", "one report a second since the start of the universe (4,4*10^17 s) still leaves a chance below 10^-28",
          v * 44 * 10**16 < F(1, 10**28))


def counting():
    rows = ((0, "0,3487", 1, "0,3487"), (1, "0,0387", 10, "0,3874"), (2, "0,0043", 45, "0,1937"), (3, "0,0005", 120, "0,0574"))
    for k, each, many, together in rows:
        near("ladder", f"n = 10, one report with {k} positives", one(10, k), each, 4)
        check("ladder", f"n = 10, {many} reports with {k} positives", comb(10, k) == many)
        near("ladder", f"n = 10, all reports with {k} positives together", kind(10, k), together, 4)
    near("ladder", "n = 10, the kinds with four and more positives together", 1 - sum(kind(10, k) for k in range(4)), "0,0128", 4)
    check("ladder", "one more positive makes a report 9 times less likely, at every n", all(
        one(n, k) / one(n, k + 1) == 9 for n in (10, 100, 1000) for k in range(0, n, 7)))
    check("ladder", "10 / 9 is more than 1, 45 / 81 less: the column of one positive is the highest",
          kind(10, 1) == kind(10, 0) * F(10, 9) and all(kind(10, 1) > kind(10, k) for k in range(11) if k != 1))
    near("ladder", "one positive, in percent", 100 * kind(10, 1), "39", 0)
    near("ladder", "one positive, on top of the column", kind(10, 1), "0,39", 2)


def bells():
    for n, many, comes in ((10, "0,246", "0,387"), (100, "0,080", "0,132"), (1000, "0,025", "0,042")):
        near("part", f"n = {n}, peak of 'how many'", max(F(comb(n, k), 2**n) for k in range(n + 1)), many, 3)
        near("part", f"n = {n}, peak of 'what we get'", max(kind(n, k) for k in range(n + 1)), comes, 3)
        top = max(range(n + 1), key=lambda k: kind(n, k))
        check("part", f"n = {n}: the peaks stand at n/10 and n/2", top == n // 10 and comb(n, n // 2) == max(
            comb(n, k) for k in range(n + 1)))
    near("part", "n = 100, all negative, times 10^5", Q**100 * 10**5, "2,7", 1)
    check("part", "the reports with 401 to 599 positives are more than 99,99 % of all 2^1000 reports (option c)",
          sum(comb(1000, k) for k in range(401, 600)) > F(9999, 10000) * 2**1000)
    near("part", "the reports with 401 to 599 positives: their probability times 10^138 (option c never comes)",
         sum(kind(1000, k) for k in range(401, 600)) * 10**138, "3,5", 1)
    near("part", "more than 99,99 % of all reports: 401 to 599 positives, percent, rounded down",
         F(int(10**4 * F(sum(comb(1000, k) for k in range(401, 600)), 2**1000)), 10**2), "99,99", 2)
    check("part", "between 60 and 140 positives: more than 99,99 % (option b)",
          sum(kind(1000, k) for k in range(60, 141)) > F(9999, 10000))
    # the test shot and the scene continue the factorials by the Gamma function; at whole n this must be the exact mass
    worst = 0.0
    for n in (10, 20, 100, 200, 1000):
        for k in range(0, n + 1, max(1, n // 50)):
            g = (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / ln(2)
            worst = max(worst, abs(g - log2(comb(n, k))))
    check("part", f"the scene's lgamma formula gives log2 C(n,k) at whole n (largest difference {worst:.1e} bits)", worst < 1e-9)


def surprise():
    near("surprise", "surprise of a positive", -lb(P), "3,32", 2)
    near("surprise", "surprise of a negative", -lb(Q), "0,15", 2)
    near("surprise", "surprise of a negative, three decimals", -lb(Q), "0,152", 3)
    check("surprise", "1/8 is three bits, 1/2 is one bit", lb(F(1, 8)) == -3 and lb(F(1, 2)) == -1)
    near("average", "the average: 0,1 * 3,32 + 0,9 * 0,152 = H", H, "0,469", 3)
    check("average", "H is the average surprise", abs(float(P) * -lb(P) + float(Q) * -lb(Q) - H) < 1e-15)
    check("average", "the surprise of a report is the sum over its patients", all(
        abs(-lb(one(10, k)) - (k * -lb(P) + (10 - k) * -lb(Q))) < 1e-12 for k in range(11)))
    near("average", "the sum with the rounded values on screen, 0,1 * 3,32 + 0,9 * 0,152", F(1, 10) * F(332, 100) + F(9, 10) * F(152, 1000),
         "0,469", 3)
    near("average", "all negative: surprise per patient", -lb(Q**1000) / 1000, "0,152", 3)


def picture():
    ns = (*range(1, 41), 100, 1000)
    check("roof", "C(n,k) q^k (1-q)^(n-k) with q = k/n is at most 1: the exact form of C(n,k) <= 2^(n h(k/n))", all(
        comb(n, k) * k**k * (n - k) ** (n - k) <= n**n for n in ns for k in range(n + 1)))
    near("roof", "dot at q = 0,1 for n = 10", log2(comb(10, 1)) / 10, "0,332", 3)
    near("roof", "dot at q = 0,1 for n = 100", log2(comb(100, 10)) / 100, "0,440", 3)
    near("roof", "dot at q = 0,1 for n = 1000", log2(comb(1000, 100)) / 1000, "0,464", 3)
    near("roof", "the one column shown alone, 500 of 1000: its part of all reports", F(comb(1000, 500), 2**1000), "0,025", 3)
    near("roof", "... and its height in bits per patient", log2(comb(1000, 500)) / 1000, "0,995", 3)
    check("roof", "the dots are 1 + (1/n) log2 of the ORANGE column: the same numbers on another scale", all(
        abs(1 + lb(F(comb(n, k), 2**n)) / n - log2(comb(n, k)) / n) < 1e-12 for n in (10, 100, 1000) for k in range(0, n + 1, n // 10)))
    check("roof", "for the other patients (q = k/n) one report has probability 2^(-n h(q))", all(
        abs(lb(one(100, k, F(k, 100))) + 100 * h(F(k, 100))) < 1e-9 for k in range(1, 100)))
    check("roof", "h(0,5) = 1 and h(0) = h(1) = 0", h(F(1, 2)) == 1 and h(0) == 0 == h(1))
    near("touch", "the slope of the line, log2 9", s(1) - s(0), "3,17", 2)
    check("touch", "h'(q) = log2((1-q)/q) is log2 9 at q = 0,1, the slope of the line", (1 - P) / P == 9)
    check("gap", "one more positive raises the line by (1/n) log2 9", all(
        abs(s(F(k + 1, n)) - s(F(k, n)) - log2(9) / n) < 1e-12 for n in (10, 100, 1000) for k in range(0, n, n // 10)))
    check("touch", "line and curve have the same height at q = 0,1", abs(s(P) - H) < 1e-15)
    # s - h = q log2(q/p) + (1-q) log2((1-q)/(1-p)); its derivative log2(q/(1-q)) - log2(p/(1-p)) grows in q and is 0 at p only
    slope = [lb(F(k, 1000 - k)) - lb(F(1, 9)) for k in range(1, 1000)]
    check("touch", "same slope at q = 0,1, and the gap falls before it and grows after it",
          all(v < 0 for v in slope[:99]) and slope[99] == 0 and all(v > 0 for v in slope[100:]))
    check("touch", "the line is above the curve at every k/1000 except 0,1",
          all(s(F(k, 1000)) > h(F(k, 1000)) for k in range(1001) if k != 100))
    for q, shown, digits in ((F(0), "0,152", 3), (F(1, 20), "0,024", 3), (F(13, 100), "0,007", 3), (F(1, 5), "0,064", 3),
                             (F(3, 10), "0,222", 3), (F(1, 2), "0,737", 3)):
        near("gap", f"gap between line and curve at q = {float(q):g}", s(q) - h(q), shown, digits)
    check("gap", "dot to line is exactly -(1/n) log2 of the probability of the whole kind", all(
        abs((s(F(k, n)) - log2(comb(n, k)) / n) + lb(kind(n, k)) / n) < 1e-12 for n in (10, 100, 1000) for k in range(0, n + 1, n // 10)))
    near("gap", "n = 1000, 200 positives: exact exponent of the whole kind", lb(kind(1000, 200)), "-69", 0)
    near("gap", "n = 1000, 200 positives: exponent of the bound", -1000 * (s(F(1, 5)) - h(F(1, 5))), "-64", 0)
    check("gap", "2^-64 is an upper bound for all reports with 200 positives together", kind(1000, 200) < F(1, 2**64)
          and 1000 * (s(F(1, 5)) - h(F(1, 5))) >= 64)
    near("gap", "dot at q = 0,2 for n = 1000", log2(comb(1000, 200)) / 1000, "0,717", 3)
    near("gap", "line at q = 0,2", s(F(1, 5)), "0,786", 3)
    near("gap", "curve at q = 0,2", h(F(1, 5)), "0,722", 3)
    near("gap", "1000 times the gap between line and curve at q = 0,2", 1000 * (s(F(1, 5)) - h(F(1, 5))), "64", 0)
    near("gap", "dot to line at q = 0,2 for n = 1000", s(F(1, 5)) - log2(comb(1000, 200)) / 1000, "0,069", 3)
    check("gap", "the line leaves the picture (1,8 bits) at a share of about 0,52", abs((1.8 - s(0)) / log2(9) - 0.52) < 5e-3)
    half = 0.1 / log2(9)
    near("band", "half of the band, 0,1 bits of surprise in shares", half, "0,0315", 4)
    left, right = (s(q) - h(q) for q in (0.1 - half, 0.1 + half))
    near("band", "gap between line and curve at the left edge of the band", left, "0,0089", 4)
    near("band", "... and at the right edge", right, "0,0073", 4)
    delta = min(left, right)
    check("band", "outside the band the gap is nowhere smaller than delta, the smaller of the two", all(
        s(k / 10000) - h(k / 10000) >= delta for k in range(10001) if abs(k / 10000 - 0.1) > half))
    bound = {n: (n + 1) * 2 ** (-n * delta) for n in (1000, 3000, 5000)}
    check("band", f"(n+1) 2^(-n delta) goes to 0, but only for long reports: {bound[1000]:.1f} at n = 1000, {bound[3000]:.1e} at 3000, "
          f"{bound[5000]:.1e} at 5000", 6 < bound[1000] < 6.5 and bound[3000] < 1e-3 and bound[5000] < 1e-6)
    for n, shown, digits in ((100, "24", 0), (300, "6,6", 1), (1000, "0,09", 2)):
        near("band", f"n = {n}: outside the band, percent", 100 * (1 - sum(kind(n, k) for k in typical(n))), shown, digits)
    near("band", "n = 100: inside the band, percent", 100 * sum(kind(100, k) for k in typical(100)), "76", 0)
    near("band", "n = 1000: inside the band, percent", 100 * sum(kind(1000, k) for k in typical(1000)), "99,9", 1)
    near("band", "exactly 100 of 1000, percent", 100 * kind(1000, 100), "4,2", 1)


def compression():
    n, ks = 1000, typical(1000)
    prob, many = sum(kind(n, k) for k in ks), sum(comb(n, k) for k in ks)
    near("typical", "H - 0,1 and", H - 0.1, "0,369", 3)
    near("typical", "H + 0,1", H + 0.1, "0,569", 3)
    check("typical", f"n = 1000: {ks[0]} to {ks[-1]} positives", (ks[0], ks[-1]) == (69, 131))
    near("typical", "their probability, percent", 100 * prob, "99,9", 1)
    near("typical", "left edge of the band in numbers of positives", 1000 * (0.1 - 0.1 / log2(9)), "68,45", 2)
    near("typical", "right edge", 1000 * (0.1 + 0.1 / log2(9)), "131,55", 2)
    near("typical", "all negative, outside", s(0), "0,152", 3)
    near("typical", "one report with 69 positives, exponent", lb(one(n, 69)), "-371", 0)
    near("typical", "one report with 131 positives, exponent", lb(one(n, 131)), "-567", 0)
    check("typical", "every typical report has a probability from 2^(-n(H+eps)) to 2^(-n(H-eps))", all(
        -n * (H + 0.1) - 1e-9 <= lb(one(n, k)) <= -n * (H - 0.1) + 1e-9 for k in ks))
    check("code", f"the general bound 2^(n(H+eps)) = 2^{n * (H + 0.1):.3f} is at most 2^569, and it holds", n * (H + 0.1) <= 569
          and log2(many) <= n * (H + 0.1))
    check("code", "counted directly, 2^555 < M < 2^556: 555 bits are too few, 556 are enough", 2**555 < many < 2**556)
    near("code", "their share of all reports, exponent", lb(F(many, 2**n)), "-444", 0)
    mean = prob * 557 + (1 - prob) * 1001
    near("code", "average length with the first bit, 557 or 1001 bits", mean, "557,4", 1)
    near("code", "bits per patient on average", mean / n, "0,557", 3)
    check("code", "the general bound: H + eps + 2/n + P(other) per patient", mean / n <= H + 0.1 + F(2, n) + (1 - prob))
    # the bound H + eps + 2/n + P(not typical): eps stays, n grows; then a smaller eps (floats, by lgamma)
    for e2, n2 in ((0.1, 3000), (0.01, 100000)):
        more = 2 / n2 + outside(n2, e2)
        check("code", f"eps = {e2:g}, n = {n2}: the last two terms are only {more:.4f}, the bound is {H + e2 + more:.4f}", more < 0.001)
    got, last, part = names(n, 2**400)
    check("not_fewer", f"2^400 numbers from the left: used up at {last} positives, {float(part):.0%} of that kind get one",
          last == 81 and F(32, 100) < part < F(33, 100))
    near("not_fewer", "they cover, percent", 100 * got, "1,9", 1)
    got2, _, _ = names(2000, 2**800)
    got3, _, _ = names(4000, 2**1600)
    check("not_fewer", f"the same 0,4 bits per patient at 2000 and 4000 patients: {float(got2):.1e}, {float(got3):.1e}, less and less",
          got > got2 > got3)
    near("not_fewer", "that part of the kind with 81 positives, percent", 100 * part, "32", 0)
    near("not_fewer", "room between R = 0,4 and H", H - 0.4, "0,069", 3)
    check("not_fewer", "with eps = 0,1 the exponent -n(H - eps - R) is positive, so that eps is no use here", H - 0.1 - 0.4 < 0)
    terms = {n2: (outside(n2, 0.03), 2 ** (-n2 * (H - 0.03 - 0.4))) for n2 in (1000, 4000, 16000)}
    check("not_fewer", "with eps = 0,03 both terms of the bound go to 0: " + ", ".join(
        f"n = {n2}: {a:.1e} + {b:.0e}" for n2, (a, b) in terms.items()), all(a < 1e-4 and b < 1e-4 for a, b in [terms[16000]])
          and terms[1000][0] > terms[4000][0] > terms[16000][0])
    near("not_fewer", "its first term at n = 1000", terms[1000][0], "0,316", 3)
    check("not_fewer", "the bound is above the exact cover at n = 1000", float(got) <= sum(terms[1000]))


def tasks():
    half = F(1, 2)
    check("task_answer", "p = 1/2: the line is flat at 1 bit, the entropy is 1", s(0, half) == 1 == s(1, half) and h(half) == 1)
    check("task_answer", "every report of 1000 has probability 2^-1000, 'all negative' too", one(1000, 0, half) == one(1000, 700, half) == F(1, 2**1000))
    check("task_answer", "all shares are typical there", len(typical(1000, p=half)) == 1001)
    check("task_answer", "2^999 numbers for 2^1000 reports: half of them get none", F(2**1000 - 2**999, 2**1000) == half)
    small = F(1, 100)
    check("closing", f"p = 0,01, eps = 0,1: 'all negative' is typical at every n (never shown or said): {s(0, small):.4f} against "
          f"H = {h(small):.4f}", abs(s(0, small) - h(small)) <= 0.1)
    near("closing", "surprise per patient of 'all negative' at p = 0,01", s(0, small), "0,0145", 4)
    near("closing", "the entropy there", h(small), "0,0808", 4)


# ---------------------------------------------------------------- PLAN.md and the narration

def plan_beats():
    """(key, English narration, on screen, numbers) of every row of the beats table in PLAN.md."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip() for q in re.split(r"(?<!\\)\|", line)]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan():
    if not (PLAN.exists() and NARRATION.exists()):
        log.warning("PLAN.md or the narration is missing, they were not compared")
        return
    spoken = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    beats = plan_beats()
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order",
          [b[0] for b in beats] == list(spoken))
    pairs = 0
    for beat, english, screen, _ in beats:
        at_en = at_hy = -1
        for en, hy in re.findall(r'"([^"]+)" \[([^\]]+)\]', screen):
            pairs += 1
            i, j = english.find(en, at_en + 1), spoken.get(beat, "").find(hy, at_hy + 1)
            if i < 0 or j < 0:
                check(beat, f'anchor "{en}" [{hy}]{" missing or out of order in the English" if i < 0 else ""}'
                            f'{" missing or out of order in the Armenian" if j < 0 else ""}', False)
            at_en, at_hy = max(at_en, i), max(at_hy, j)
    check("plan", f"{pairs} anchor pairs looked up in both texts, in the order of the plan", pairs > 80)
    decimal, seen, bare = r"(?<![\d,])\d+(?:\{,\}|,)\d+(?! ?s\b)", 0, []
    for beat, _, screen, numbers in beats:
        for text in (screen, numbers):
            for m in re.finditer(decimal, text):
                value = m.group(0).replace("{,}", ",")
                if text[m.end():].startswith(("...", "\\ldots")):                   # the written-out 0,000...017
                    continue
                seen += 1
                if value not in ROUNDED | GIVEN:
                    check(beat, f"PLAN.md shows {value}, which is not computed here", False)
                elif text is numbers and value not in GIVEN and not re.search(r"(≈|\\approx|more than) ?$", text[:m.start()]):
                    bare.append((beat, value))
    check("plan", f"{seen} decimal numbers of the table are all computed here", seen > 60)
    check("plan", f"the rounded ones carry ≈ in the last column {bare or ''}".rstrip(), not bare)
    check("plan", "no Latin letters and no digits in the voice text", not any(re.search(r"[A-Za-z0-9]", t) for t in spoken.values()))
    size = sum(map(len, spoken.values()))
    full = size / RATE * 60 + sum(THINKING.values())
    log.info(f"narration: {len(spoken)} beats, {size} characters, about {int(full // 60)}:{full % 60:02.0f} in all: {RATE} characters a minute with "
             f"every pause and hold, and {sum(THINKING.values())} s of thinking time")
    check("plan", "the length is between 9 and 11 minutes", 540 <= full <= 660)


def main():
    t0 = time.time()
    fmt = logging.Formatter("%(message)s")
    log.setLevel(logging.INFO)
    sys.stdout.reconfigure(encoding="utf-8")
    handlers = [logging.StreamHandler(sys.stdout)]
    if "--no-log" not in sys.argv[1:]:
        (ROOT / "logs").mkdir(exist_ok=True)
        handlers.append(logging.FileHandler(ROOT / "logs" / "check_numbers_typical.log", "w", encoding="utf-8"))
    for handler in handlers:
        handler.setFormatter(fmt)
        log.addHandler(handler)
    for part in (hook, counting, bells, surprise, picture, compression, tasks, plan):
        part()
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
