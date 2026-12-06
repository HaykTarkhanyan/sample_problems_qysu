"""Brute-force check of every number in discrete/videos/PLAN.md (the three counting videos).

Each number is computed twice where possible: by the formula the video teaches and by direct enumeration.
Run from the repo root: python discrete/videos/check_plan_numbers.py   (about 1 s; exits 1 on any mismatch)
"""
import logging
import sys
import time
from itertools import combinations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "check_plan_numbers.log", encoding="utf-8")])
log = logging.getLogger("check_plan_numbers")
BAD = []


def check(name, got, want):
    if got == want:
        log.info(f"ok   {name}: {got}")
    else:
        log.error(f"FAIL {name}: got {got}, plan says {want}")
        BAD.append(name)


# ---------- video 1: lattice paths (P6 #8)

def paths(a, b):
    """All monotone paths (0,0)->(a,b) as R/U words."""
    return ["".join("R" if i in pos else "U" for i in range(a + b)) for pos in combinations(range(a + b), a)]


def visits(word, pt):
    x = y = 0
    if (x, y) == pt:
        return True
    for s in word:
        x, y = (x + 1, y) if s == "R" else (x, y + 1)
        if (x, y) == pt:
            return True
    return False


def video1():
    check("V1 paths to (2,2)", len(paths(2, 2)), 6)
    check("V1 words to (2,2)", sorted(paths(2, 2)), ["RRUU", "RURU", "RUUR", "URRU", "URUR", "UURR"])
    full = paths(7, 8)
    check("V1 all paths O->A = C(15,7)", len(full), comb(15, 7))
    check("V1 C(15,7)", comb(15, 7), 6435)
    check("V1 leg 1 = C(7,3)", len(paths(3, 4)), 35)
    check("V1 leg 2 = C(8,4)", len(paths(4, 4)), 70)
    through = sum(visits(w, (3, 4)) for w in full)
    check("V1 through (3,4), enumeration", through, 2450)
    check("V1 through (3,4), 35*70", 35 * 70, 2450)
    check("V1 wrong: 35+70", 35 + 70, 105)
    check("V1 share through (3,4), percent", round(100 * 2450 / 6435), 38)
    # Pascal fill: each node = left + below; (3,4) gets 35, (2,3) gets 10
    grid = {}
    for x in range(8):
        for y in range(9):
            grid[x, y] = 1 if x == 0 or y == 0 else grid[x - 1, y] + grid[x, y - 1]
    check("V1 Pascal fill at (3,4)", grid[3, 4], 35)
    check("V1 Pascal fill at (2,3) [pause prompt]", grid[2, 3], 10)
    check("V1 Pascal fill at (7,8)", grid[7, 8], 6435)
    # the example words drawn on the site's picture
    check("V1 site leg-1 word RURUURU ends at (3,4)", (sum(c == "R" for c in "RURUURU"), sum(c == "U" for c in "RURUURU")), (3, 4))
    # your-turn tasks
    check("V1 T1 bit strings 9 long, 4 ones = C(9,4) (sheet 6 #1)", sum(1 for s in product("01", repeat=9) if s.count("1") == 4), 126)
    check("V1 T2 avoid (3,4)", sum(not visits(w, (3, 4)) for w in full), 3985)
    check("V1 T3 through (2,2) and (5,5)", sum(visits(w, (2, 2)) and visits(w, (5, 5)) for w in full), 1200)
    check("V1 T3 as 6*20*10", comb(4, 2) * comb(6, 3) * comb(5, 2), 1200)
    check("V1 T4 through (3,4) or (5,2)", sum(visits(w, (3, 4)) or visits(w, (5, 2)) for w in full), 3038)
    check("V1 T4 through both (impossible)", sum(visits(w, (3, 4)) and visits(w, (5, 2)) for w in full), 0)
    check("V1 T4 through (5,2) = 21*28", comb(7, 2) * comb(8, 2), 588)


# ---------- video 2: stars and bars (P6 #9)

def sols(n, k, lo=0, hi=None):
    hi = n if hi is None else hi
    return [x for x in product(range(lo, hi + 1), repeat=k) if sum(x) == n]


def video2():
    check("V2 lecture example 4 = x1+x2", len(sols(4, 2)), 5)
    s6 = sols(6, 3)
    check("V2 x1+x2+x3=6", len(s6), 28)
    check("V2 rows by x1: 7,6,...,1", [sum(1 for x in s6 if x[0] == a) for a in range(7)], [7, 6, 5, 4, 3, 2, 1])
    check("V2 C(8,2)", comb(8, 2), 28)
    check("V2 wrong C(8,3)", comb(8, 3), 56)
    # every row of 6 stars + 2 bars <-> one solution
    rows = set()
    for bars in combinations(range(8), 2):
        row = "".join("|" if i in bars else "*" for i in range(8))
        rows.add(tuple(len(p) for p in row.split("|")))
    check("V2 rows of 6 stars, 2 bars map onto all solutions", sorted(rows), sorted(s6))
    check("V2 example row **|*|*** = (2,1,3)", tuple(len(p) for p in "**|*|***".split("|")), (2, 1, 3))
    check("V2 example row |******| = (0,6,0)", tuple(len(p) for p in "|******|".split("|")), (0, 6, 0))
    check("V2 positive summands", len(sols(6, 3, lo=1)), 10)
    check("V2 positive summands C(5,2)", comb(5, 2), 10)
    unordered_pos = {tuple(sorted(x)) for x in sols(6, 3, lo=1)}
    check("V2 unordered, positive (site table)", len(unordered_pos), 3)
    check("V2 6 different books to 3 students (site non-example)", 3 ** 6, 729)
    check("V2 20 into 5 summands = C(24,4)", len(sols(20, 5)), 10626)
    check("V2 rows = lattice paths to (6,2)", len(paths(6, 2)), 28)
    check("V2 4 = x1+x2 by the formula C(5,1)", comb(5, 1), 5)
    # your-turn tasks
    check("V2 T1 cakes: 7 cakes, 3 kinds (sheet 6 #10)", len(sols(7, 3)), 36)
    check("V2 T2 x1+..+x4 = 10", len(sols(10, 4)), 286)
    check("V2 T3 x1+..+x4 = 12, x_i >= 1", len(sols(12, 4, lo=1)), 165)
    check("V2 teaser x1+x2+x3 = 6, x_i <= 3", len(sols(6, 3, hi=3)), 10)


# ---------- video 3: bounded solutions (P7 #12)

def video3():
    s = [x for x in product(range(4, 16), range(9, 19), range(5, 17)) if sum(x) == 40]
    check("V3 answer, enumeration", len(s), 55)
    tri = [(a, b, 22 - a - b) for a in range(23) for b in range(23 - a)]
    check("V3 triangle y1+y2+y3=22 = C(24,2)", len(tri), comb(24, 2))
    check("V3 C(24,2)", comb(24, 2), 276)
    c1 = {p for p in tri if p[0] >= 12}
    c2 = {p for p in tri if p[1] >= 10}
    c3 = {p for p in tri if p[2] >= 12}
    check("V3 corner y1>=12", len(c1), 66)
    check("V3 corner y2>=10", len(c2), 91)
    check("V3 corner y3>=12", len(c3), 66)
    check("V3 after subtracting once: 276-223", 276 - 66 - 91 - 66, 53)
    check("V3 overlap 1&2", sorted(c1 & c2), [(12, 10, 0)])
    check("V3 overlap 2&3", sorted(c2 & c3), [(0, 10, 12)])
    check("V3 overlap 1&3", len(c1 & c3), 0)
    check("V3 inclusion-exclusion", 276 - (66 + 91 + 66) + (1 + 1 + 0) - 0, 55)
    good = [p for p in tri if p not in c1 | c2 | c3]
    check("V3 survivors", len(good), 55)
    corners = sorted(p for p in good if (p[0] == 11) + (p[1] == 9) + (p[2] == 11) >= 2)
    check("V3 survivors form a triangle with corners", corners, [(2, 9, 11), (11, 0, 11), (11, 9, 2)])
    check("V3 survivor-triangle corners in x", sorted((a + 4, b + 9, c + 5) for a, b, c in corners),
          [(6, 18, 16), (15, 9, 16), (15, 18, 7)])
    check("V3 rows by x1 = 6..15", [sum(1 for x in s if x[0] == a) for a in range(4, 16)], [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    # second road: u_i = upper bound - x_i
    flip = [(15 - a, 18 - b, 16 - c) for a, b, c in s]
    check("V3 flip: u1+u2+u3 = 49-40", {sum(u) for u in flip}, {9})
    check("V3 flip: count = C(11,2)", comb(11, 2), 55)
    check("V3 flip: caps never bite (all u with sum 9 are allowed)", len(sols(9, 3)), 55)
    check("V3 example dot y=(6,6,10) -> x", (6 + 4, 6 + 9, 10 + 5), (10, 15, 15))
    # warm-up: the small triangle of video 2 with caps x_i <= 3
    small = sols(6, 3)
    corner_small = [x for x in small if x[0] >= 4]
    check("V3 warm-up corner x1>=4 = C(4,2)", len(corner_small), 6)
    check("V3 warm-up overlaps (x1>=4 and x2>=4)", sum(1 for x in small if x[0] >= 4 and x[1] >= 4), 0)
    check("V3 warm-up answer 28-18", 28 - 3 * 6, 10)
    # your-turn tasks
    dice = lambda t: sum(1 for d in product(range(1, 7), repeat=3) if sum(d) == t)
    check("V3 T1 three dice, sum 10", dice(10), 27)
    check("V3 T2 three dice, sum 9", dice(9), 25)
    check("V3 T3 x1+x2+x3+x4 = 20, 1 <= x_i <= 7", len(sols(20, 4, lo=1, hi=7)), 149)
    check("V3 T3 by inclusion-exclusion 969-880+60", comb(19, 3) - 4 * comb(12, 3) + 6 * comb(5, 3), 149)
    check("V3 T3 pieces", (comb(19, 3), 4 * comb(12, 3), 6 * comb(5, 3)), (969, 880, 60))
    check("V3 T3 flipped total 4*7-20 (larger than the cap 6)", 4 * 7 - 20, 8)
    unordered = lambda t: len({tuple(sorted(d)) for d in product(range(1, 7), repeat=3) if sum(d) == t})
    check("V3 T2 unordered splits of 9 and 10 into three dice", (unordered(9), unordered(10)), (6, 6))
    check("V3 warm-up survivors are the corner-free dots", len(sols(6, 3, hi=3)), 28 - 18)
    check("V3 big triangle side (dots)", 22 + 1, 23)
    check("V3 corner sizes from the remainders 10, 12, 10", (comb(12, 2), comb(14, 2), comb(12, 2)), (66, 91, 66))


def version2():
    """Numbers added after the Fable review (plan v2)."""
    full = paths(7, 8)
    # V1: options of the two predict cards, the fill check, the slips, the final task
    check("V1v2 steps from (3,4) to A", (7 - 3, 8 - 4), (4, 4))
    check("V1v2 C(15,7) = C(15,8)", comb(15, 7) == comb(15, 8), True)
    fill = {(x, y): 35 * comb((x - 3) + (y - 4), x - 3) for x in range(3, 8) for y in range(4, 9)}
    by_walk = {(x, y): sum(1 for w in paths(x, y) if visits(w, (3, 4))) for x in range(3, 8) for y in range(4, 9)}
    check("V1v2 fill beyond (3,4) is 35 x the small table", fill, by_walk)
    check("V1v2 fill at A", fill[7, 8], 2450)
    check("V1v2 checkpoint (0,8): 1 path; adding would give 2", (comb(8, 0) * comb(7, 7), comb(8, 0) + comb(7, 7)), (1, 2))
    check("V1v2 slip: leg 2 counted from O, 35 x 6435", 35 * comb(15, 7), 225225)
    check("V1v2 slip: two options per step, 2^15", 2 ** 15, 32768)
    check("V1v2 final: through (5,6)", sum(visits(w, (5, 6)) for w in full), 2772)
    check("V1v2 final: through (5,6) = C(11,5) * C(4,2)", comb(11, 5) * comb(4, 2), 2772)
    check("V1v2 final: through both = 35 * 6 * 6", sum(visits(w, (3, 4)) and visits(w, (5, 6)) for w in full), 35 * 6 * 6)
    check("V1v2 final: through (3,4) or (5,6)", sum(visits(w, (3, 4)) or visits(w, (5, 6)) for w in full), 3962)
    check("V1v2 final: 2450 + 2772 - 1260", 2450 + 2772 - 1260, 3962)
    # V2
    s6 = sols(6, 3)
    gaps = sum(1 for x in s6 if x[1] >= 1 and x[0] >= 1 and x[2] >= 1)
    check("V2v2 slip 'bars into the 7 gaps' = C(7,2)", comb(7, 2), 21)
    check("V2v2 the 21 misses len(s6) - 21 rows", len(s6) - comb(7, 2), 7)
    adjacent = sum(1 for b in combinations(range(8), 2) if b[1] == b[0] + 1)
    check("V2v2 rows with the two bars together (the missing ones)", adjacent, 7)
    check("V2v2 gaps with at most one bar each = positive solutions", gaps, comb(5, 2))
    check("V2v2 slip 'as many bars as summands': 9 places, C(9,3)", comb(9, 3), 84)
    check("V2v2 slip 'letters of the lecture formula swapped': C(8,3)", comb(8, 3), 56)
    check("V2v2 lecture form: C-bar_3^6 = C_8^6 = C(8,2)", comb(8, 6) == comb(8, 2) == 28, True)
    check("V2v2 lecture example 16: C-bar_2^4 = C_5^4", comb(5, 4), 5)
    terms = {(a, b, 6 - a - b) for a in range(7) for b in range(7 - a)}
    check("V2v2 final: terms of (x+y+z)^6", len(terms), 28)
    check("V2v2 final option: terms of (x+y)^6", len({(a, 6 - a) for a in range(7)}), 7)
    check("V2v2 final option: products before collecting, 3^6", 3 ** 6, 729)
    check("V1v2 final option: adding without subtracting", 2450 + 2772, 5222)
    check("V2v2 final: x^2 y z^3 <-> **|*|***", counts_to_row_local((2, 1, 3)), "**|*|***")
    unordered_groups = {}
    for x in sols(6, 3, lo=1):
        unordered_groups.setdefault(tuple(sorted(x, reverse=True)), []).append(x)
    check("V2v2 the 10 positive solutions by unordered type",
          sorted((k, len(v)) for k, v in unordered_groups.items()), [((2, 2, 2), 1), ((3, 2, 1), 6), ((4, 1, 1), 3)])
    # V3
    small = sols(6, 3)
    a1 = {x for x in small if x[0] >= 2}
    a2 = {x for x in small if x[1] >= 3}
    check("V3v2 warm-up corner x1 >= 2 = C(6,2)", len(a1), 15)
    check("V3v2 warm-up corner x2 >= 3 = C(5,2)", len(a2), 10)
    check("V3v2 warm-up overlap dots", sorted(a1 & a2), [(2, 3, 1), (2, 4, 0), (3, 3, 0)])
    check("V3v2 warm-up overlap = C(3,2)", comb(3, 2), 3)
    check("V3v2 warm-up 28 - 25 + 3", 28 - 15 - 10 + 3, 6)
    check("V3v2 warm-up direct count 2 x 3", len([x for x in small if x[0] <= 1 and x[1] <= 2]), 6)
    check("V3v2 rows 1+...+23, 1+...+11, 1+...+13", (sum(range(1, 24)), sum(range(1, 12)), sum(range(1, 14))), (276, 66, 91))
    check("V3v2 predict option: y2 >= 9 instead of >= 10 gives C(15,2)", comb(15, 2), 105)
    check("V3v2 slip: 40 not shifted, C(42,2)", comb(42, 2), 861)
    check("V3v2 row count of the good dots 1+...+10", sum(range(1, 11)), 55)
    check("V3v2 union of the corners", 223 - 2 + 0, 221)
    check("V3v2 276 - 221", 276 - 221, 55)
    dice = lambda t: sum(1 for d in product(range(1, 7), repeat=3) if sum(d) == t)
    check("V3v2 dice 10 by the method: 36 - 3*3", comb(9, 2) - 3 * comb(3, 2), dice(10))
    check("V3v2 dice 9 by the method: 28 - 3*1", comb(8, 2) - 3 * comb(2, 2), dice(9))
    lists = {t: sorted({tuple(sorted(d)) for d in product(range(1, 7), repeat=3) if sum(d) == t}) for t in (9, 10)}
    check("V3v2 dice 9 unordered list", lists[9], [(1, 2, 6), (1, 3, 5), (1, 4, 4), (2, 2, 5), (2, 3, 4), (3, 3, 3)])
    check("V3v2 dice 10 unordered list", lists[10], [(1, 3, 6), (1, 4, 5), (2, 2, 6), (2, 3, 5), (2, 4, 4), (3, 3, 4)])


def counts_to_row_local(counts):
    return "|".join("*" * c for c in counts)


if __name__ == "__main__":
    t0 = time.time()
    video1()
    video2()
    video3()
    version2()
    log.info(f"{len(BAD)} failures, {time.time() - t0:.1f} s")
    sys.exit(1 if BAD else 0)
