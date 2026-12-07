"""Brute-force check of every number in discrete/videos/PLAN_4_5.md (videos 4 and 5 of the discrete series).

Video 4 (Practice 5, 2.10): all 2^15 colourings of the lines between six people, all 2^10 for five, the proof run as
an algorithm from every person of every colouring, the 32 ways to join a sixth person to the pentagon and star, the
final task (17 people, three topics). Video 5 (Practice 8, 6): binary strings by enumeration, the tree of good
strings, the recurrence, the second road (zeros into gaps), the final task (words of a, b, c). It also reads the plan
itself: the narration length of every beat against the budget tables, every quoted anchor phrase in the animation
column against the narration of its beat, and the longest stretch between two anchored steps of a beat. And it
repeats the measurement behind the length budget (finding F3: Armenian against English length on video 2).

Run from the repo root: python discrete/videos/check_plan_4_5_numbers.py   (2-5 s; exits 1 on any mismatch)
"""
import logging
import random
import re
import sys
import time
from collections import Counter
from itertools import combinations, permutations, product
from math import ceil, comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = Path(__file__).resolve().parent / "PLAN_4_5.md"
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "check_plan_4_5_numbers.log", encoding="utf-8")])
log = logging.getLogger("check_plan_4_5_numbers")
BAD = []
N_CHECKS = 0


def check(name, got, want):
    global N_CHECKS
    N_CHECKS += 1
    if got == want:
        shown = got if len(repr(got)) <= 110 else repr(got)[:107] + "..."
        log.info(f"ok   {name}: {shown}")
    else:
        log.error(f"FAIL {name}: got {got}, plan says {want}")
        BAD.append(name)


# ---------- video 4: six people, friends or strangers (P5 2.10)

NAMES = "ABCDEP"            # the site's widget: A..E on a pentagon, P in the centre
F, S = "f", "s"             # f = friends (ORANGE solid in the video), s = strangers (BLUE dashed)


def pairs(n):
    return list(combinations(range(n), 2))


def mono(n, col):
    """One-colour triangles of a colouring {(i, j): kind} (only triangles whose three lines are coloured)."""
    out = []
    for a, b, c in combinations(range(n), 3):
        x = col.get((a, b))
        if x is not None and x == col.get((a, c)) == col.get((b, c)):
            out.append(("".join(NAMES[v] for v in (a, b, c)), x))
    return out


def colourings(n, kinds=(F, S)):
    e = pairs(n)
    for c in product(kinds, repeat=len(e)):
        yield dict(zip(e, c))


def from_friends(n, friends):
    """A colouring given by its friend lines, written as letter pairs: 'AE AP BD'."""
    fr = {tuple(sorted(NAMES.index(ch) for ch in w)) for w in friends.split()}
    return {e: (F if e in fr else S) for e in pairs(n)}


def kind(col, u, v):
    return col[min(u, v), max(u, v)]


def pentagon():
    """Friends along the pentagon A-B-C-D-E-A, strangers along the star (the site's 'pentagon and pentagram')."""
    return {(i, j): (F if j - i in (1, 4) else S) for i, j in pairs(5)}


def with_p(choice):
    """The pentagon and star plus the sixth person P, whose lines to A..E are given as a string like 'fsffs'."""
    col = dict(pentagon())
    for v, k in enumerate(choice):
        if k in (F, S):
            col[v, 5] = k
    return col


def proof(col, p, n=6):
    """The proof of the video run as an algorithm from person p: the bigger group of p's lines, three of its ends,
    then a line of the same kind between them (triangle with p) or none (the three themselves)."""
    others = [v for v in range(n) if v != p]
    friends = [v for v in others if kind(col, v, p) == F]
    big = F if len(friends) >= 3 else S
    trio = [v for v in others if kind(col, v, p) == big][:3]
    hit = next(((x, y) for x, y in combinations(trio, 2) if kind(col, x, y) == big), None)
    tri = (hit[0], hit[1], p) if hit else tuple(trio)
    return big, trio, hit, tri


def is_mono(col, tri):
    return len({kind(col, a, b) for a, b in combinations(tri, 2)}) == 1


S1 = "AE AP BD BP CD CE EP"     # the picture of beat `model` (and `machine`)


def video4():
    # hook / model
    check("V4 pairs among six people = C(6,2)", (len(pairs(6)), comb(6, 2)), (15, 15))
    s1 = from_friends(6, S1)
    check("V4 model: S1 has 7 friend lines and 8 stranger lines", Counter(s1.values()), Counter({S: 8, F: 7}))
    check("V4 model: one-colour triangles of S1", mono(6, s1), [("ABC", S), ("AEP", F)])
    check("V4 model: triangle A-B-P of S1 has two friend sides and one stranger side",
          sorted(kind(s1, *e) for e in ((0, 1), (0, 5), (1, 5))), [F, F, S])
    check("V4 hook: the two sample lines agree with S1 (C-D friends, A-B strangers)",
          (kind(s1, 2, 3), kind(s1, 0, 1)), (F, S))

    # small: 3, 4 and 5 people can avoid
    k3 = {(0, 1): F, (1, 2): F, (0, 2): S}
    k4 = {(i, j): (F if j - i in (1, 3) else S) for i, j in pairs(4)}        # square = friends, diagonals = strangers
    check("V4 small: three people, two friend sides and one stranger side: no one-colour triangle", mono(3, k3), [])
    check("V4 small: four people, square friends and diagonals strangers: none", mono(4, k4), [])
    check("V4 small: square has 4 friend lines, 2 stranger lines", Counter(k4.values()), Counter({F: 4, S: 2}))
    pent = pentagon()
    check("V4 small: five people, pentagon friends and star strangers: none", mono(5, pent), [])
    check("V4 small: pentagon has 5 friend lines and 5 stranger lines", Counter(pent.values()), Counter({F: 5, S: 5}))
    both = all({kind(pent, a, b) for a, b in combinations(t, 2)} == {F, S} for t in combinations(range(5), 3))
    check("V4 small: any three of the five include two neighbours and two non-neighbours (all 10 triples)", both, True)
    check("V4 small: the two triples shown, (A,B,D) and (A,C,D)",
          [(kind(pent, 0, 1), kind(pent, 0, 3)), (kind(pent, 2, 3), kind(pent, 0, 2))], [(F, S), (F, S)])
    free = {n: sum(1 for c in colourings(n) if not mono(n, c)) for n in (3, 4, 5)}
    check("V4 small: colourings without a one-colour triangle for 3, 4, 5 people", free, {3: 6, 4: 18, 5: 12})
    check("V4 small: all colourings for 3, 4, 5 people", [2 ** len(pairs(n)) for n in (3, 4, 5)], [8, 64, 1024])

    # sixth: P joins the pentagon and star
    part = with_p("f?fss")                                  # P-A, P-C friends; P-D, P-E strangers; P-B open
    check("V4 sixth: 14 lines coloured", len(part), 14)
    check("V4 sixth: no one-colour triangle among the 14 lines", mono(6, part), [])
    check("V4 sixth: A-C strangers, D-E friends", (kind(pent, 0, 2), kind(pent, 3, 4)), (S, F))
    check("V4 sixth: P-B orange closes P-A-B (and P-B-C)", mono(6, with_p("fffss")), [("ABP", F), ("BCP", F)])
    check("V4 sixth: P-B blue closes P-B-D (and P-B-E)", mono(6, with_p("fsfss")), [("BDP", S), ("BEP", S)])

    # too_many: all colourings of six people
    counts = Counter()
    fails = through_p = runs = 0
    for col in colourings(6):
        counts[len(mono(6, col))] += 1
        for p in range(6):
            big, trio, hit, tri = proof(col, p)
            runs += 1
            fails += not is_mono(col, tri)
            through_p += hit is not None
    check("V4 too_many: 2^15 colourings", (sum(counts.values()), 2 ** 15), (32768, 32768))
    check("V4 claim: colourings of six people without a one-colour triangle", counts[0], 0)
    check("V4 note: the fewest one-colour triangles in a colouring of six people (the site's widget says 2)", min(counts), 2)
    check("V4 mirror: the proof run from every person of every colouring always ends in a one-colour triangle",
          (runs, fails), (6 * 32768, 0))
    check("V4 note: runs whose triangle contains the starting person (7 of every 8)", (through_p, through_p * 8 == runs * 7), (172032, True))

    # pigeon: five lines, two colours
    splits = [(a, 5 - a) for a in range(5, -1, -1)]
    check("V4 pigeon: the six splits of five lines", splits, [(5, 0), (4, 1), (3, 2), (2, 3), (1, 4), (0, 5)])
    check("V4 pigeon: the bigger group in each split", [max(s) for s in splits], [5, 4, 3, 3, 4, 5])
    check("V4 pigeon: 2 + 2 = 4 < 5 and ceil(5/2) = 3", (2 + 2, 2 + 2 < 5, ceil(5 / 2)), (4, True, 3))
    check("V4 pigeon option a fails: splits with fewer than three orange lines", sum(1 for a, b in splits if a < 3), 3)
    check("V4 pigeon option c fails: splits that are not 3 and 2", sum(1 for s in splits if sorted(s) != [2, 3]), 4)

    # cases: P joined to A, B, C by friend lines; the three lines inside
    with_tri = through = inside_only = abc_mono = 0
    for ab, bc, ca in product((F, S), repeat=3):
        col = {(0, 1): ab, (1, 2): bc, (0, 2): ca, (0, 3): F, (1, 3): F, (2, 3): F}       # 3 = P
        tris = [(a, b, c) for a, b, c in combinations(range(4), 3) if is_mono(col, (a, b, c))]
        with_tri += bool(tris)
        through += any(3 in t and kind(col, t[0], t[1]) == F for t in tris)
        inside_only += tris == [(0, 1, 2)] and ab == S
        abc_mono += (0, 1, 2) in tris
    check("V4 cases: colourings of the three inside lines", 2 ** 3, 8)
    check("V4 cases: of the 8, with a one-colour triangle among P, A, B, C", with_tri, 8)
    check("V4 cases: of the 8, with a friend triangle through P", through, 7)
    check("V4 cases: of the 8, only the stranger triangle A-B-C", inside_only, 1)
    check("V4 cases option '2': colourings where the triangle A-B-C itself is one-coloured", abc_mono, 2)

    # machine: the proof on S1 from P and from D
    big, trio, hit, tri = proof(s1, 5)
    check("V4 machine from P: bigger group and its three ends", (big, "".join(NAMES[v] for v in trio)), (F, "ABE"))
    check("V4 machine from P: the friend line inside is A-E, triangle P-A-E", ("".join(NAMES[v] for v in hit), sorted(NAMES[v] for v in tri)), ("AE", ["A", "E", "P"]))
    big, trio, hit, tri = proof(s1, 3)
    check("V4 machine from D: bigger group and its three ends", (big, "".join(NAMES[v] for v in trio)), (S, "AEP"))
    check("V4 machine from D: no stranger line inside; the triangle A-E-P does not contain D", (hit, sorted(NAMES[v] for v in tri)), (None, ["A", "E", "P"]))

    # sweep: the 32 choices of the sixth person
    gray = [i ^ (i >> 1) for i in range(32)]
    check("V4 sweep: the Gray code visits all 32 choices, one line changing per step",
          (len(set(gray)), all(bin(a ^ b).count("1") == 1 for a, b in zip(gray, gray[1:]))), (32, True))
    tally = Counter()
    fewest = 99
    for g in gray:
        choice = "".join(F if g >> v & 1 else S for v in range(5))
        col = with_p(choice)
        big, trio, hit, tri = proof(col, 5)
        ok = hit is not None and is_mono(col, tri) and 5 in tri
        # the reason said in the video: friend lines end at two neighbours, stranger lines at two non-neighbours
        ok = ok and kind(pent, *hit) == big
        tally[big if ok else "no triangle"] += 1
        fewest = min(fewest, len(mono(6, col)))
    check("V4 sweep: 2^5 choices; the proof finds a friend triangle 16 times, a stranger triangle 16 times", (2 ** 5, dict(tally)), (32, {F: 16, S: 16}))
    check("V4 sweep: the fewest one-colour triangles among the 32 pictures", fewest, 2)
    check("V4 sweep example: friend lines to A, C, D give the friend triangle P-C-D", ("CDP", F) in mono(6, with_p("fsffs")), True)
    check("V4 sweep example: stranger lines to A, B, D give the stranger triangle P-A-D", ("ADP", S) in mono(6, with_p("ssfsf")), True)
    check("V4 sweep example: C, D are neighbours and A, D are not", (kind(pent, 2, 3), kind(pent, 0, 3)), (F, S))

    # why_six
    check("V4 why_six: four lines can split 2 and 2 (smallest bigger group)", min(max(a, 4 - a) for a in range(5)), 2)
    check("V4 why_six: 5 > 2 + 2 and 4 = 2 + 2", (5 > 2 + 2, 4 == 2 + 2), (True, True))

    # mistakes
    k5 = [c for c in colourings(5)]
    free5 = [c for c in k5 if not mono(5, c)]
    check("V4 mistakes: colourings of five people with a one-colour triangle, of all", (len(k5) - len(free5), len(k5)), (1012, 1024))
    check("V4 mistakes: the ones without", len(free5), 12)
    deg2 = all(sum(1 for e, k in c.items() if k == F and v in e) == 2 for c in free5 for v in range(5))
    check("V4 mistakes: all 12 are a pentagon of friends with a star of strangers (every person: 2 friends, 2 strangers)", deg2, True)
    check("V4 mistakes: A-B friends, B-C friends, A-C strangers is not a one-colour triangle", mono(3, {(0, 1): F, (1, 2): F, (0, 2): S}), [])
    check("V4 mistakes: a star 1 + 4 has its bigger group among the strangers", max((1, F), (4, S))[1], S)

    # final task: 17 scientists, three topics
    three = [(a, b, 16 - a - b) for a in range(17) for b in range(17 - a)]
    check("V4 final: 16 letters on 3 topics: the smallest possible bigger group", min(max(t) for t in three), 6)
    check("V4 final: 6 + 5 + 5 = 16 is such a split", (6, 5, 5) in three, True)
    check("V4 final: 5 + 5 + 5 = 15 < 16", (5 + 5 + 5, 15 < 16), (15, True))
    check("V4 final options: 16 // 3 and 16 / 2", (16 // 3, 16 // 2), (5, 8))
    check("V4 final: 17 = 3 * 5 + 2 (one more than three fives, plus the chosen scientist)", 3 * 5 + 2, 17)
    rng = random.Random(509)
    e17 = pairs(17)
    found = 0
    trials = 300
    for _ in range(trials):
        col = {e: rng.randrange(3) for e in e17}
        p = rng.randrange(17)
        groups = {t: [v for v in range(17) if v != p and kind(col, v, p) == t] for t in range(3)}
        t, six = max(groups.items(), key=lambda kv: len(kv[1]))
        six = six[:6]
        hit = next(((x, y) for x, y in combinations(six, 2) if kind(col, x, y) == t), None)
        if hit:
            tri = (hit[0], hit[1], p)
        else:                                              # six people, two topics: the theorem of the video
            tri = next(tr for tr in combinations(six, 3) if is_mono(col, tr))
        found += len(six) == 6 and is_mono(col, tri)
    check("V4 final: the solution's steps find three with one topic in random pictures (seed 509)", (found, trials), (300, 300))
    # 16 is not enough (not said in the video): the colouring of K16 over GF(16), lines coloured by the class of u + v
    log_table = {}
    x = 1
    for i in range(15):
        log_table[x] = i
        x <<= 1
        if x & 16:
            x ^= 0b10011
    col16 = {(u, v): log_table[u ^ v] % 3 for u, v in pairs(16)}
    m16 = sum(1 for a, b, c in combinations(range(16), 3) if col16[a, b] == col16[a, c] == col16[b, c])
    check("V4 final note: 16 people with three topics can avoid (one-colour triangles in the GF(16) colouring)", m16, 0)


# ---------- video 5: binary strings with two zeros in a row (P8 6)

def strings(n, alphabet="01"):
    return ["".join(s) for s in product(alphabet, repeat=n)]


def n_pairs(s):
    return sum(1 for i in range(len(s) - 1) if s[i:i + 2] == "00")


def good(n):
    return [s for s in strings(n) if "00" not in s]


def tree_column(n):
    """Good strings of length n as the tree grows them, top to bottom: each string of the column before gets a 0
    (unless it ends in 0) and a 1."""
    col = ["0", "1"]
    for _ in range(n - 1):
        col = [s + x for s in col for x in "01" if not (s[-1] == "0" and x == "0")]
    return col


def abc_words(n):
    return [w for w in strings(n, "abc") if "ab" not in w and "ba" not in w]


def video5():
    all10 = strings(10)
    # hook
    check("V5 hook: all strings of length ten = 2^10", (len(all10), 2 ** 10), (1024, 1024))
    check("V5 hook: pairs of neighbouring zeros in the three examples",
          [n_pairs(s) for s in ("1011001110", "1001110010", "0101101011")], [1, 2, 0])
    check("V5 hook: where the frames go (1-based first symbol of each pair)",
          [[i + 1 for i in range(9) if s[i:i + 2] == "00"] for s in ("1011001110", "1001110010")], [[5], [2, 7]])
    # naive
    check("V5 naive: places for the pair, free places", (len(range(9)), 10 - 2), (9, 8))
    check("V5 naive: 2^8 and 9 * 2^8", (2 ** 8, 9 * 2 ** 8), (256, 2304))
    check("V5 naive: 2304 is the number of (string, pair position) couples", sum(n_pairs(s) for s in all10), 2304)
    check("V5 naive: 2304 > 1024", 2304 > 1024, True)
    check("V5 naive: the string of ten zeros is counted 9 times", n_pairs("0" * 10), 9)
    # complement
    s3 = strings(3)
    check("V5 complement: strings of length three in the order shown", s3, ["000", "001", "010", "011", "100", "101", "110", "111"])
    check("V5 complement: the good ones", good(3), ["010", "011", "101", "110", "111"])
    check("V5 complement: the ones with a pair", [s for s in s3 if "00" in s], ["000", "001", "100"])
    check("V5 complement: 000 holds two pairs (two frames)", n_pairs("000"), 2)
    check("V5 complement: 8 - 5 = 3", (len(s3) - len(good(3)), len([s for s in s3 if "00" in s])), (3, 3))
    # tree
    cols = {n: tree_column(n) for n in range(1, 6)}
    check("V5 tree: column 1", cols[1], ["0", "1"])
    check("V5 tree: column 2", cols[2], ["01", "10", "11"])
    check("V5 tree: column 3", cols[3], ["010", "011", "101", "110", "111"])
    check("V5 tree: column 4", cols[4], ["0101", "0110", "0111", "1010", "1011", "1101", "1110", "1111"])
    check("V5 tree: column 5 (the 13 leaf rows)", cols[5], ["01010", "01011", "01101", "01110", "01111", "10101", "10110",
                                                           "10111", "11010", "11011", "11101", "11110", "11111"])
    check("V5 tree: every column is the list of good strings, each exactly once, in the site's order", all(cols[n] == good(n) for n in cols), True)
    check("V5 tree: f(1), ..., f(5)", [len(cols[n]) for n in range(1, 6)], [2, 3, 5, 8, 13])
    stubs = [[s for s in cols[n] if s[-1] == "0"] for n in range(1, 5)]
    check("V5 tree: stubs (after the strings ending in 0) in columns 1-4", ([len(x) for x in stubs], sum(len(x) for x in stubs)), ([1, 1, 2, 3], 7))
    check("V5 tree: the stubs of columns 2 and 3 start from", stubs[1:3], [["10"], ["010", "110"]])
    check("V5 tree: BLUE and ORANGE branches into column 3", (sorted(s for s in cols[3] if s[-1] == "1"), sorted(s for s in cols[3] if s[-1] == "0")),
          (["011", "101", "111"], ["010", "110"]))
    check("V5 tree: BLUE and ORANGE branches into column 4", (sorted(s for s in cols[4] if s[-1] == "1"), sorted(s for s in cols[4] if s[-1] == "0")),
          (["0101", "0111", "1011", "1101", "1111"], ["0110", "1010", "1110"]))
    check("V5 tree: the traced path 1 -> 10 -> 101 stays inside the tree", all("101"[:k] in cols[k] for k in (1, 2, 3)), True)
    # pattern card
    check("V5 pattern: f(5) = 8 + 5", (len(good(5)), 8 + 5), (13, 13))
    check("V5 pattern: of the 8 strings of length four, ending in 1 and ending in 0", (sum(s[-1] == "1" for s in good(4)), sum(s[-1] == "0" for s in good(4))), (5, 3))
    check("V5 pattern: those ending in 1 are the five strings of length three with a 1 added", sorted(s for s in good(4) if s[-1] == "1"), sorted(s + "1" for s in good(3)))
    check("V5 pattern: length five: 8 end in 1, 5 end in 0", (sum(s[-1] == "1" for s in good(5)), sum(s[-1] == "0" for s in good(5))), (8, 5))
    check("V5 pattern option 16: doubling", 2 * 8, 16)
    check("V5 pattern option 12: differences 1, 2, 3 continued with 4", ([3 - 2, 5 - 3, 8 - 5], 8 + 4), ([1, 2, 3], 12))
    # rule card
    f = {n: len(good(n)) for n in range(1, 11)}
    ends0 = all(sorted(s for s in good(n) if s[-1] == "0") == sorted(t + "10" for t in good(n - 2)) for n in range(3, 11))
    ends1 = all(sorted(s for s in good(n) if s[-1] == "1") == sorted(t + "1" for t in good(n - 1)) for n in range(2, 11))
    check("V5 rule: good strings ending in 0 = good strings of length n-2 followed by 10 (n = 3..10)", ends0, True)
    check("V5 rule: good strings ending in 1 = good strings of length n-1 followed by 1 (n = 2..10)", ends1, True)
    check("V5 rule option 'half' fails at length four: 5 against 3", (5 != 3, f[4]), (True, 8))
    check("V5 rule: f(n) = f(n-1) + f(n-2) for n = 3..10", all(f[n] == f[n - 1] + f[n - 2] for n in range(3, 11)), True)
    # table
    check("V5 table: f(1), ..., f(10) by enumeration", [f[n] for n in range(1, 11)], [2, 3, 5, 8, 13, 21, 34, 55, 89, 144])
    check("V5 table: strings of length ten with two zeros in a row, enumeration", sum(1 for s in all10 if "00" in s), 880)
    check("V5 table: 1024 - 144", 1024 - 144, 880)
    check("V5 table: bar to scale, 10 units wide (hundredths of a unit)", (round(1000 * 144 / 1024), round(1000 * 880 / 1024)), (141, 859))
    # check by zeros into gaps
    g10 = good(10)
    by_zeros = Counter(s.count("0") for s in g10)
    check("V5 check: good strings of length ten by the number of zeros", [by_zeros[k] for k in range(7)], [1, 10, 36, 56, 35, 6, 0])
    check("V5 check: C(11-k, k) for k = 0..5", [comb(11 - k, k) for k in range(6)], [1, 10, 36, 56, 35, 6])
    check("V5 check: three zeros: seven ones, eight gaps, C(8,3)", (10 - 3, 7 + 1, comb(8, 3)), (7, 8, 56))
    ones = ["1"] * 7
    built = "".join(("0" if g in (0, 2, 5) else "") + (ones[g] if g < 7 else "") for g in range(8))
    check("V5 check: zeros into gaps 1, 3 and 6 of the eight", (built, built in g10), ("0110111011", True))
    check("V5 check: the sum", 1 + 10 + 36 + 56 + 35 + 6, 144)
    # mistakes
    fib = [1, 2]
    while len(fib) < 10:
        fib.append(fib[-1] + fib[-2])
    check("V5 mistakes: the table started from 1 and 2", fib, [1, 2, 3, 5, 8, 13, 21, 34, 55, 89])
    check("V5 mistakes: 89 is also f(9)", f[9], 89)
    check("V5 mistakes: 1024 - 89", 1024 - 89, 935)
    # final task: words of a, b, c with a and b never neighbours
    w = {n: abc_words(n) for n in range(1, 11)}
    g = {n: len(w[n]) for n in w}
    check("V5 final: words of length one", w[1], ["a", "b", "c"])
    check("V5 final: words of length two in the order shown", w[2], ["aa", "ac", "bb", "bc", "ca", "cb", "cc"])
    check("V5 final: 3^2 - 2 = 7", (3 ** 2 - 2, g[2]), (7, 7))
    kids = {p: [p + x for x in "abc" if p[-1] + x not in ("ab", "ba")] for p in w[2]}
    check("V5 final: children of the words ending in a or b", [kids[p] for p in ("aa", "bb", "ca", "cb")],
          [["aaa", "aac"], ["bbb", "bbc"], ["caa", "cac"], ["cbb", "cbc"]])
    check("V5 final: children of the words ending in c", [kids[p] for p in ("ac", "bc", "cc")],
          [["aca", "acb", "acc"], ["bca", "bcb", "bcc"], ["cca", "ccb", "ccc"]])
    check("V5 final: the children are exactly the words of length three", sorted(x for k in kids.values() for x in k), w[3])
    check("V5 final: 7 * 2 = 14, words ending in c = 3, 14 + 3 = 17", (7 * 2, sum(p[-1] == "c" for p in w[2]), g[3]), (14, 3, 17))
    check("V5 final: words of length two ending in c are the words of length one with c added", [p for p in w[2] if p[-1] == "c"], [x + "c" for x in w[1]])
    check("V5 final option 21: every letter after every word", 7 * 3, 21)
    bad3 = [x for x in strings(3, "abc") if "ab" in x or "ba" in x]
    check("V5 final option 15: 27 - 12, with 12 = 2 places * 2 pairs * 3 letters", (3 ** 3, 2 * 2 * 3, 27 - 12), (27, 12, 15))
    check("V5 final: really 10 bad words of length three", len(bad3), 10)
    check("V5 final: the words counted twice", [x for x in bad3 if sum(x[i:i + 2] in ("ab", "ba") for i in range(2)) == 2], ["aba", "bab"])
    check("V5 final: g(n) = 2 g(n-1) + g(n-2) for n = 3..10", all(g[n] == 2 * g[n - 1] + g[n - 2] for n in range(3, 11)), True)
    check("V5 final: g(1), ..., g(5)", [g[n] for n in range(1, 6)], [3, 7, 17, 41, 99])
    check("V5 final: brief's list up to length ten", [g[n] for n in range(1, 11)], [3, 7, 17, 41, 99, 239, 577, 1393, 3363, 8119])
    a = [0, 1]
    while len(a) < 12:
        a.append(2 * a[-1] + a[-2])
    check("V5 final note: the sheet's problem 5 sequence a_n; g(n) = a_n + a_(n+1)", all(g[n] == a[n] + a[n + 1] for n in range(1, 11)), True)
    perms = ["".join(p) for p in permutations("abc") if "ab" not in "".join(p) and "ba" not in "".join(p)]
    check("V5 final note: the other reading (each letter once)", perms, ["acb", "bca"])


# ---------- the plan itself: narration lengths and anchor phrases

def table_after(text, marker):
    """Rows (lists of cells) of the Markdown table that follows the HTML comment `marker`."""
    part = text.split(f"<!-- {marker} -->", 1)
    if len(part) != 2:
        raise ValueError(f"marker {marker!r} not found in {PLAN.name}")
    rows = []
    for ln in part[1].lstrip("\n").splitlines():
        if not ln.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    return rows[2:]                                         # drop the header and the |---| line


def layout():
    """Positions and sizes the plan quotes (frame 14.2 x 8)."""
    from math import cos, radians, sin
    cx, cy, r = -3.5, -0.45, 2.15
    pts = [(round(cx + r * cos(radians(a)), 2), round(cy + r * sin(radians(a)), 2)) for a in (90, 162, 234, 306, 18)]
    check("layout V4: A to E on the pentagon of radius 2.15 round P (-3.5, -0.45)", pts,
          [(-3.5, 1.7), (-5.54, 0.21), (-4.76, -2.19), (-2.24, -2.19), (-1.46, 0.21)])
    check("layout V4: the star's diagonals pass this far from P's disc (radius 0.28)", round(r * cos(radians(72)) - 0.28, 2), 0.38)
    check("layout V4: the picture stays inside the frame with 0.3 to spare", (min(x for x, _ in pts) - 0.28 > -7.11 + 0.3, max(y for _, y in pts) + 0.28 < 3.2), (True, True))
    check("layout V4: six stars 1.05 apart, spoke 0.38: width", round(5 * 1.05 + 2 * 0.38, 2), 6.01)
    check("layout V4: eight kites: 2 rows of 1.2, gap, tally", (round(1.1 - (-1.0) - 1.2, 1), round(2 * 1.2 + 0.9 + 0.5, 1)), (0.9, 3.8))
    check("layout V4: the sweep, 32 steps of 0.25 s", 32 * 0.25, 8.0)
    check("layout V5: 13 leaf rows 0.44 apart from y 2.45", (round(2.45 - 12 * 0.44, 2), round(-2.83 + 3.4, 2)), (-2.83, 0.57))
    check("layout V5: table of ten columns of 1.05 and a head column of 1.3", round(10 * 1.05 + 1.3, 1), 11.8)
    check("layout V5: seven ones 0.75 apart, from x -5.9", round(-5.9 + 6 * 0.75, 1), -1.4)
    check("layout V5: seven words 1.1 apart, from x -5.9", round(-5.9 + 6 * 1.1, 1), 0.7)
    check("layout V5: ledger of six rows 0.6 apart and the sum line", round(6 * 0.6 + 0.8, 1), 4.4)


# Finding F3 of the plan: nine beats of the built video 2 in English, as faithful to the Armenian narration
# (animations/narration/stars_bars.hy.json) as the new plan's English is meant to be to its future Armenian.
EN_STARS_BARS = {
    "hook": "Here is the problem. Write the number six as a sum of three summands. In how many ways can it be done? In the lecture the same question is asked for the number four and two summands. Picture it like this: six identical candies have to be shared among three children, and a child may get nothing. The number of candies of the first child is x one, of the second x two, of the third x three.",
    "convention": "What counts as different? The order of the summands matters: one plus two plus three and three plus two plus one are different ways, because the children are different. And zero is allowed. In the lecture's example four is written with two summands in five ways: four plus zero, three plus one, two plus two, one plus three and zero plus four.",
    "list": "First let us count by hand, sorting by x one. If x one is zero, what is left is x two plus x three equals six, which has seven solutions. If x one is one, five is left, and there are six solutions. Going on like this: five, four, three, two and finally one solution. Twenty-eight in all. Each solution is a dot on the screen, and the dots form a triangle.",
    "doesnt_scale": "For six that was easy. But if twenty has to be written with five summands, the list will have ten thousand six hundred and twenty-six lines. Nobody will write that many lines. We need a trick.",
    "count_rows_ask": "So it is enough to count the rows. How many rows can be made of six stars and two bars? The options are twenty-one, twenty-eight and fifty-six. Pause the video and try.",
    "count_rows_answer": "Twenty-eight. The row has eight places. We choose which two places hold the bars; the rest hold stars. Combinations of eight taken two at a time, that is eight times seven divided by two. Twenty-one would come out if we put the bars into seven spots, between the stars and at the two ends, at most one bar per spot. That loses the seven rows in which the two bars stand side by side. Fifty-six chooses three of the eight places, but there are two bars.",
    "positive": "Now a variant. Suppose every child must get at least one candy. First give each of them one candy. Three candies are left, which we share freely. Three stars, two bars, five places: combinations of five taken two at a time, that is ten.",
    "identical_matters": "One important condition: the stars must be identical. If we give six different books to three students, this is no longer a stars and bars problem. For each book we choose a student, three options, and by the product rule we get three to the sixth power, seven hundred and twenty-nine.",
    "takeaway": "Let us sum up. A solution is a row of stars and bars. The number of solutions is a combination: from the number of places, by the number of bars. And if every summand must be at least one, first give one to each.",
}


def length_ratio():
    """F3: Armenian against English length, measured on the narration of video 2 as it stood on 2026-12-07. A
    mismatch here means that narration was edited since: measure again or correct the plan."""
    import json
    hy = {b["key"]: b["text"] for b in json.loads((ROOT / "animations" / "narration" / "stars_bars.hy.json").read_text(encoding="utf-8"))}
    en = sum(len(t) for t in EN_STARS_BARS.values())
    am = sum(len(hy[k]) for k in EN_STARS_BARS)
    ratios = [len(hy[k]) / len(t) for k, t in EN_STARS_BARS.items()]
    check("F3: nine beats of video 2: Armenian and English characters", (am, en), (2610, 2632))
    check("F3: ratio overall, smallest and largest per beat", (round(am / en, 2), round(min(ratios), 2), round(max(ratios), 2)), (0.99, 0.86, 1.1))
    check("F3: share of video 2's narration that was measured, percent", round(100 * am / sum(len(t) for t in hy.values())), 41)
    check("F3: minutes of voice for 5200 and 5800 characters at 700 a minute", (round(5200 / 700, 1), round(5800 / 700, 1)), (7.4, 8.3))


def cut_sizes():
    """The cut orders of sections 4.8 and 5.8 quote the length of two sentences (with the space before them)."""
    text = PLAN.read_text(encoding="utf-8")
    v4 = {r[0].strip("`"): r[1] for r in table_after(text, "beats:v4")}
    v5 = {r[0].strip("`"): r[1] for r in table_after(text, "beats:v5")}
    third = v4["mistakes"][v4["mistakes"].index("Third:"):]
    half = re.search(r"Half is wrong:[^.]*\.", v5["rule_answer"]).group()
    check("cut sizes: `machine`, the third slip of video 4, the 'half' sentence of video 5", (len(v4["machine"]), len(third) + 1, len(half) + 1), (357, 77, 91))


def plan_text(video, lo, hi, minutes, anchors, longest_gap):
    text = PLAN.read_text(encoding="utf-8")
    beats = table_after(text, f"beats:{video}")
    budget = table_after(text, f"budget:{video}")
    check(f"{video} plan: every beat row has four cells", [len(r) for r in beats], [4] * len(beats))
    keys = [r[0].strip("`") for r in beats]
    lengths = {k: len(r[1]) for k, r in zip(keys, beats)}
    total = sum(lengths.values())
    said = {r[0].strip("`"): (int(r[1]), int(r[2])) for r in budget if r[0].startswith("`")}
    check(f"{video} plan: the beats in order, as the budget table lists them", keys, list(said))
    check(f"{video} plan: characters of narration per beat", lengths, {k: v[0] for k, v in said.items()})
    check(f"{video} plan: seconds per beat at 700 characters a minute", {k: round(n * 60 / 700) for k, n in lengths.items()},
          {k: v[1] for k, v in said.items()})
    tot_row = next(r for r in budget if r[0].lower().startswith("total"))
    check(f"{video} plan: total characters and seconds of voice", (total, round(total * 60 / 700)), (int(tot_row[1]), int(tot_row[2])))
    check(f"{video} plan: total inside the planned range {lo}-{hi}", lo <= total <= hi, True)
    asks = [k for k in keys if k.endswith("_ask")]
    check(f"{video} plan: every _ask beat is followed by its _answer", [keys[keys.index(k) + 1] for k in asks], [k[:-4] + "_answer" for k in asks])
    # three rings of 6 s, a pad of 0.35 s after every beat (NarratedScene.PAD), a closing hold of 3 s
    whole = total * 60 / 700 + 3 * 6 + 0.35 * len(keys) + 3
    check(f"{video} plan: minutes of voice, and of video with rings, pads and closing hold", (round(total / 700, 1), round(whole / 60, 1)), minutes)
    missing = []
    n_anchor = 0
    gap = 0.0
    for k, r in zip(keys, beats):
        seconds = len(r[1]) * 60 / 700
        times = [0.0, seconds]
        for phrase in re.findall(r'"([^"]+)"', r[2]):
            n_anchor += 1
            if phrase not in r[1]:
                missing.append((k, phrase))
            else:                                          # when the voice reaches the phrase, as until_phrase estimates it
                times.append(r[1].find(phrase) / len(r[1]) * seconds)
        times.sort()
        gap = max(gap, max(b - a for a, b in zip(times, times[1:])))
    check(f"{video} plan: anchor phrases not found in the narration of their beat", missing, [])
    check(f"{video} plan: number of anchored steps", n_anchor, anchors)
    check(f"{video} plan: the longest stretch between two anchored steps of a beat, seconds", round(gap, 1), longest_gap)
    return total


def revisions():
    """Numbers of the revisions after the Codex review and the owner's answers (section at the end of the plan)."""
    from itertools import combinations, product
    from math import comb
    # video 4, the replaced final task: 10 people, 3 mutual friends or 4 mutual strangers (steps of the proof)
    check("rev v4: P has 9 relations; at most 3 friends leaves at least this many strangers", 9 - 3, 6)
    check("rev v4: pairs among 4 friends of P", comb(4, 2), 6)
    check("rev v4: predict options 4, 5, 6: only 6 = 9 - 3 is the guarantee asked for", [x for x in (4, 5, 6) if x == 9 - 3], [6])
    # video 4, Codex #11: the 32 choices of the sixth person on the pentagon/star picture
    col = {}
    for i in range(5):
        col[frozenset((i, (i + 1) % 5))] = 0
        col[frozenset((i, (i + 2) % 5))] = 1
    kinds = {"o": 0, "b": 0, "both": 0, "none": 0}
    majority = [0, 0]
    for bits in product((0, 1), repeat=5):
        c = dict(col)
        for i, x in enumerate(bits):
            c[frozenset((i, 5))] = x
        found = {c[frozenset((t[0], t[1]))] for t in combinations(range(6), 3)
                 if c[frozenset((t[0], t[1]))] == c[frozenset((t[0], t[2]))] == c[frozenset((t[1], t[2]))]}
        kinds["both" if found == {0, 1} else "o" if found == {0} else "b" if found == {1} else "none"] += 1
        majority[1 if sum(bits) >= 3 else 0] += 1
    check("rev v4: sixth person, by majority colour (orange, blue)", majority, [16, 16])
    check("rev v4: sixth person, triangle colours (orange only, blue only, both, none)",
          [kinds[k] for k in ("o", "b", "both", "none")], [11, 11, 10, 0])
    # video 5, Codex #4: zeros into the gaps of the ones
    terms = [comb(11 - k, k) for k in range(0, 7)]
    check("rev v5: C(11-k, k) for k = 0..6", terms, [1, 10, 36, 56, 35, 6, 0])
    check("rev v5: their sum", sum(terms), 144)
    check("rev v5: six separated zeros need at least 6 + 5 positions", 6 + 5, 11)
    # video 5, Codex #10: length-3 words of a, b, c with a, b never adjacent
    words = ["".join(w) for w in product("abc", repeat=3)]
    occ = sum(w[i:i + 2] in ("ab", "ba") for w in words for i in range(2))
    twice = [w for w in words if all(w[i:i + 2] in ("ab", "ba") for i in range(2))]
    check("rev v5: forbidden-pair occurrences, 2 positions x 2 pairs x 3 letters", occ, 2 * 2 * 3)
    check("rev v5: words counted twice", sorted(twice), ["aba", "bab"])
    check("rev v5: 27 - (12 - 2)", 27 - (occ - len(twice)), 17)
    # video 5, the sheet's wording: the answer is the number of good strings
    check("rev v5: sheet's question (no two neighbouring zeros), length 10", sum("00" not in s for s in strings(10)), 144)


if __name__ == "__main__":
    t0 = time.time()
    video4()
    video5()
    revisions()
    layout()
    length_ratio()
    plan_text("v4", 5800, 6200, minutes=(8.8, 9.2), anchors=135, longest_gap=6.4)
    plan_text("v5", 5400, 5800, minutes=(8.1, 8.5), anchors=128, longest_gap=6.4)
    cut_sizes()
    said = int(re.search(r"(\d+) checks, 0 failures", PLAN.read_text(encoding="utf-8")).group(1))
    check("the plan's status line: number of checks (this one included)", N_CHECKS + 1, said)
    log.info(f"{N_CHECKS} checks, {len(BAD)} failures, {time.time() - t0:.1f} s")
    sys.exit(1 if BAD else 0)
