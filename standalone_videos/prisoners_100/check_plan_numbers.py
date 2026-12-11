"""Check every number in standalone_videos/prisoners_100/PLAN.md (video V1, 100 prisoners and 100 boxes).

Brute force where it is small (all permutations of 2, 4, 6 and 8 boxes), exact fractions for the formulas, the
simulation with seed 509 as the scene will run it, the final task's swap for every loop length from 51 to 100. It
also reads the plan itself: the narration length of every beat against the budget table, every quoted anchor phrase
in the animation column against the narration of its beat, and the longest stretch between two anchored steps.

Run from the repo root:  python standalone_videos/prisoners_100/check_plan_numbers.py   (about 5 s; exits 1 on any
mismatch). With --lengths it only prints the budget table rows for the plan.
"""
import logging
import random
import re
import sys
import time
from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from math import log as ln
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = Path(__file__).resolve().parent / "PLAN.md"
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "check_prisoners_plan.log", encoding="utf-8")])
log = logging.getLogger("check_prisoners_plan")
BAD = []
N_CHECKS = 0
WPM = 700                                   # characters of narration per minute (plan, "Pacing estimate")


def check(name, got, want):
    global N_CHECKS
    N_CHECKS += 1
    if got == want:
        shown = got if len(repr(got)) <= 110 else repr(got)[:107] + "..."
        log.info(f"ok   {name}: {shown}")
    else:
        log.error(f"FAIL {name}: got {got}, plan says {want}")
        BAD.append(name)


# ---------- the permutation helpers (the scene's `_prisoners.py` gets the same pure functions)

def cycles(perm):
    """Loops of a permutation given as {box: slip} (1-based) or a 0-based list; each loop in walking order."""
    p = perm if isinstance(perm, dict) else {i: s for i, s in enumerate(perm)}
    seen, out = set(), []
    for start in p:
        if start in seen:
            continue
        loop, j = [], start
        while j not in seen:
            seen.add(j)
            loop.append(j)
            j = p[j]
        out.append(loop)
    return out


def walk(perm, prisoner, tries):
    """Boxes a prisoner opens with the loop strategy, and the try on which the number is found (None if not)."""
    opened, box = [], prisoner
    for t in range(1, tries + 1):
        opened.append(box)
        if perm[box] == prisoner:
            return opened, t
        box = perm[box]
    return opened, None


def wins(perm, tries):
    return all(len(c) <= tries for c in cycles(perm))


def swap_slips(perm, a, b):
    q = dict(perm)
    q[a], q[b] = perm[b], perm[a]
    return q


def simulate(n, games, seed):
    """Running number of wins after each game, and per game how many prisoners find their number with the loops."""
    rng = random.Random(seed)
    w, marks, found = 0, {}, []
    for g in range(1, games + 1):
        p = list(range(n))
        rng.shuffle(p)
        longest = max(len(c) for c in cycles(p))
        w += longest <= n // 2
        marks[g] = w
        found.append(n if longest <= n // 2 else n - longest)
    return marks, found


def guessing(n, games, seed):
    """Per game, how many of n prisoners find their number when each opens half the boxes at random."""
    rng = random.Random(seed)
    return [bin(rng.getrandbits(n)).count("1") for _ in range(games)]


def p_win(n2):
    """Exact chance for 2n prisoners opening n boxes each."""
    n = n2 // 2
    return 1 - sum(Fraction(1, k) for k in range(n + 1, n2 + 1))


# ---------- the numbers

S8 = {1: 5, 2: 7, 3: 8, 4: 4, 5: 3, 6: 1, 7: 2, 8: 6}


def numbers():
    x = 0.5 ** 100
    digits = f"{x:.40f}"[2:]
    check("random_answer: (1/2)^100", f"{x:.2e}", "7.89e-31")
    check("random_answer: zeros after the point, then the next four digits", (len(digits) - len(digits.lstrip("0")), digits.lstrip("0")[:4]), (30, "7888"))
    check("random_ask: c) less than one in a billion billion billion (10^-27)", x < 1e-27, True)
    check("random_ask: b) about one in a million billion is (1/2)^50 (exponent from the 50 boxes)", (f"{0.5 ** 50:.1e}", round(-__import__("math").log10(0.5 ** 50), 1)), ("8.9e-16", 15.1))

    # two prisoners, two boxes, one try each: random, own box, both box 1
    perms2 = list(permutations([1, 2]))
    own = sum(all(p[i - 1] == i for i in (1, 2)) for p in perms2) / 2
    box1 = sum((p[0] == 1) and (p[0] == 2) for p in perms2) / 2
    check("two: random 1/2 x 1/2, own box, both open box 1", (0.5 * 0.5, own, box1), (0.25, 0.5, 0.0))

    # S8
    check("S8: loops in walking order", cycles(S8), [[1, 5, 3, 8, 6], [2, 7], [4]])
    check("strategy: prisoner 2 opens boxes 2, 7 and finds it on try 2", walk(S8, 2, 4), ([2, 7], 2))
    check("strategy: prisoner 3 opens boxes 3, 8, 6, 1 (slips 8, 6, 1, 5), not found",
          (walk(S8, 3, 4), [S8[b] for b in walk(S8, 3, 4)[0]]), (([3, 8, 6, 1], None), [8, 6, 1, 5]))
    check("strategy: the fifth box would be box 5 with slip 3", (S8[1], S8[5]), (5, 3))
    check("groups: winners with 4 tries", sorted(i for i in S8 if walk(S8, i, 4)[1]), [2, 4, 7])
    check("groups: the long loop's prisoners all fail", sorted(i for i in S8 if not walk(S8, i, 4)[1]), [1, 3, 5, 6, 8])
    check("return_answer: box 3's arrow in comes from box 5", [b for b, s in S8.items() if s == 3], [5])
    check("return_answer: prisoner 3's chain 3 -> 8 -> 6 -> 1 -> 5, then back to 3", cycles(S8)[0][2:] + cycles(S8)[0][:2], [3, 8, 6, 1, 5])
    check("return_answer: the only box holding its own number (box 4) is entered only from itself", [b for b, s in S8.items() if s == 4], [4])
    check("layout: ROW8 arrows going right / left", (sorted(b for b, s in S8.items() if s > b), sorted(b for b, s in S8.items() if s < b)), ([1, 2, 3], [5, 6, 7, 8]))

    # ARR100, the room of the hook, `strategy` and `real`
    rng = random.Random(509)
    arr = list(range(100))
    rng.shuffle(arr)
    a = {i + 1: arr[i] + 1 for i in range(100)}
    check("hook: ARR100 slips in boxes 3, 27, 58, 91", [a[b] for b in (3, 27, 58, 91)], [1, 59, 49, 35])
    check("strategy: prisoner 27 walks boxes 27, 59, 38, 57, 33, 97 and finds 27 on try 6", walk(a, 27, 50), ([27, 59, 38, 57, 33, 97], 6))
    check("real: ARR100 loop lengths, longest at most 50", (sorted((len(c) for c in cycles(a)), reverse=True), max(len(c) for c in cycles(a)) <= 50), ([32, 30, 20, 6, 6, 3, 2, 1], True))

    # count
    check("count: loops through all 100 boxes = 100!/100 = 99!, chance 1/100", (factorial(100) // 100 == factorial(99), Fraction(factorial(99), factorial(100))), (True, Fraction(1, 100)))
    check("count: C(100,60) (60!/60) 40! = 100!/60", comb(100, 60) * (factorial(60) // 60) * factorial(40) * 60, factorial(100))
    for n in (5, 6, 7):
        rows = list(permutations(range(n)))
        loops = {min(tuple(r[i:] + r[:i]) for i in range(n)) for r in rows}
        check(f"count: {n} boxes, {n}! rows in loop order give {n}!/{n} different loops", len(loops), factorial(n) // n)
    for n in (6, 8):
        perms = list(permutations(range(n)))
        for L in range(n // 2 + 1, n + 1):
            k = sum(any(len(c) == L for c in cycles(list(p))) for p in perms)
            check(f"count: brute force, {n} boxes, a loop of length {L} with probability 1/{L}", Fraction(k, len(perms)), Fraction(1, L))
    perms8 = list(permutations(range(8)))
    check("count_sixty: 'above fifty' matters: on 8 boxes P(a 2-loop exists) = 151/384, not 1/2",
          Fraction(sum(any(len(c) == 2 for c in cycles(list(p))) for p in perms8), len(perms8)), Fraction(151, 384))
    by_len = {}
    for p in perms8:
        L = next(len(c) for c in cycles(list(p)) if 0 in c)
        by_len[L] = by_len.get(L, 0) + 1
    check("fair: 8 boxes, prisoner 1's loop has each length 1..8 equally often", sorted(set(by_len.values())), [factorial(8) // 8])
    w8 = sum(wins(list(p), 4) for p in perms8)
    check("forever: 8 prisoners, brute force wins = 40320 x 307/840 = 14736", (w8, Fraction(w8, 40320)), (14736, Fraction(307, 840)))

    # sum
    fail100 = 1 - p_win(100)
    check("sum: 1/51 + ... + 1/100", round(float(fail100), 3), 0.688)
    check("sum: P(win) for 100", round(float(p_win(100)), 3), 0.312)
    check("IDEAS / header: P(win) for 100 to four digits", round(float(p_win(100)), 4), 0.3118)
    check("sum: two loops longer than half need more than 100 boxes", 51 + 51 > 100, True)

    # four
    perms4 = list(permutations(range(4)))
    types = {}
    for p in perms4:
        t = tuple(sorted((len(c) for c in cycles(list(p))), reverse=True))
        types[t] = types.get(t, 0) + 1
    check("four: loop types (identity, one swap, two swaps, 3-loop, 4-loop)",
          [types[(1, 1, 1, 1)], types[(2, 1, 1)], types[(2, 2)], types[(3, 1)], types[(4,)]], [1, 6, 3, 8, 6])
    check("four: wins with 2 tries out of 24", sum(wins(list(p), 2) for p in perms4), 10)
    check("four: 1 - 1/3 - 1/4 = 5/12 = 10/24", (p_win(4), Fraction(10, 24)), (Fraction(5, 12), Fraction(5, 12)))
    check("four: the 1/3 term counts the 8 cells with a 3-loop, the 1/4 term the 6 with a 4-loop", (Fraction(8, 24), Fraction(6, 24)), (Fraction(1, 3), Fraction(1, 4)))

    # simulate
    t0 = time.time()
    marks, found = simulate(100, 10_000, 509)
    check("simulate: wins after 100, 400, 1000 and 10 000 games (seed 509)", [marks[g] for g in (100, 400, 1000, 10_000)], [26, 120, 300, 3150])
    check("simulate: share after 10 000 games", marks[10_000] / 10_000, 0.315)
    check("sum: 31% beats two prisoners guessing (1/4)", float(p_win(100)) > 0.25, True)
    log.info(f"simulation of 10 000 games took {time.time() - t0:.1f} s")

    # fair: how many prisoners find their number, per game
    check("fair: loops, games with all 100 / with 50-99 / with fewer than 50",
          (sum(f == 100 for f in found), sum(50 <= f <= 99 for f in found), sum(f < 50 for f in found)), (3150, 0, 6850))
    check("fair: loops, the 0-49 spread is 68.5% of games", sum(f < 50 for f in found) / 10_000, 0.685)
    guess = guessing(100, 10_000, 510)
    check("fair: guessing (seed 510), games with all 100, and the average", (sum(g == 100 for g in guess), round(sum(guess) / len(guess))), (0, 50))
    log.info(f"fair: guessing, share of games with 40-60 finders {sum(40 <= g <= 60 for g in guess) / len(guess):.3f}")
    check("fair_answer: a 60-loop with prisoner 1 on it: (1/60)(60/100) = 1/100", Fraction(1, 60) * Fraction(60, 100), Fraction(1, 100))
    check("fair_answer: summed over L = 51..100, prisoner 1 fails with 1/2", sum(Fraction(1, L) * Fraction(L, 100) for L in range(51, 101)), Fraction(1, 2))
    fails1 = Fraction(sum(next(len(c) for c in cycles(list(p)) if 0 in c) > 4 for p in perms8), len(perms8))
    check("fair_answer: brute force on 8 boxes, 4 tries: prisoner 1 fails with 1/2", fails1, Fraction(1, 2))

    # forever
    check("forever: ln 2 and 1 - ln 2", (round(ln(2), 3), round(1 - ln(2), 4)), (0.693, 0.3069))
    below = all(sum(1 / k for k in range(n + 1, 2 * n + 1)) < ln(2) for n in range(1, 1001))
    check("forever: 1/(n+1) + ... + 1/(2n) < ln 2 for every n up to 1000 (bars under 1/x)", below, True)
    check("forever: from n to 2n the area is ln 2n - ln n = ln 2 (n = 50 and 500 000)", [round(ln(2 * n) - ln(n), 12) for n in (50, 500_000)], [round(ln(2), 12)] * 2)
    gap = max(1 / (k - 1) - 1 / k for k in range(51, 101))
    check("layout risk: the largest gap between a bar and the curve, 1/50 - 1/51", round(gap, 4), 0.0004)
    million = 1 - sum(1 / k for k in range(500_001, 1_000_001))
    check("forever: P(win) for 8, 100, 1 000 000 prisoners (3 digits)", (round(float(p_win(8)), 3), round(float(p_win(100)), 3), round(million, 3)), (0.365, 0.312, 0.307))
    check("forever: the same, 4 digits", (round(float(p_win(8)), 4), round(float(p_win(100)), 4), round(million, 4)), (0.3655, 0.3118, 0.3069))

    # mistakes
    check("mistakes: 1/31 + ... + 1/100", round(sum(1 / k for k in range(31, 101)), 2), 1.19)
    check("mistakes: two loops of 40 fit into 100 boxes", 40 + 40 <= 100, True)
    n6 = list(permutations(range(6)))
    exp2 = Fraction(sum(sum(len(c) == 2 for c in cycles(list(p))) for p in n6), len(n6))
    check("find the slip table: below half, 1/L is the expected number of loops (6 boxes, L = 2)", exp2, Fraction(1, 2))

    # final task
    from itertools import combinations
    s8_loop = cycles(S8)[0]
    check("review F5: every one of the 10 swaps inside S8's 5-loop already wins (so S8 cannot show the rule)",
          sum(wins(swap_slips(S8, x, y), 4) for x, y in combinations(s8_loop, 2)), 10)
    T8 = {1: 5, 5: 3, 3: 8, 8: 6, 6: 2, 2: 7, 7: 4, 4: 1}
    check("T8: one loop of 8 in the order 1, 5, 3, 8, 6, 2, 7, 4", cycles(T8), [[1, 5, 3, 8, 6, 2, 7, 4]])
    check("T8: the swaps that win with 4 tries (of 28)", [(x, y) for x, y in combinations(range(1, 9), 2) if wins(swap_slips(T8, x, y), 4)], [(1, 6), (2, 5), (3, 7), (4, 8)])
    check("final_answer: swap 1 and 5 (neighbours): box 5 holds 5, a loop of 7 is left", (swap_slips(T8, 1, 5)[5], sorted(len(c) for c in cycles(swap_slips(T8, 1, 5)))), (5, [1, 7]))
    check("final_answer: swap 1 and 6 (four steps apart): loops 1-2-7-4 and 5-3-8-6", cycles(swap_slips(T8, 1, 6)), [[1, 2, 7, 4], [5, 3, 8, 6]])
    check("final_answer: box 6 is four steps after box 1 on T8; slips moved: 5 (box 1) and 2 (box 6)", (cycles(T8)[0][4], T8[1], T8[6]), (6, 5, 2))
    ok = True
    for L in range(51, 101):
        loop = list(range(L))
        perm = {i: i for i in range(100)}
        for i in range(L):
            perm[loop[i]] = loop[(i + 1) % L]
        lens = sorted(len(c) for c in cycles(swap_slips(perm, loop[0], loop[50])))
        ok &= (max(lens) <= 50 and (L - 50 in lens) and 50 in lens)
    check("final_answer: swapping a_0 and a_50 splits every loop of 51..100 into 50 and L - 50", ok, True)
    check("final_answer: a 70-loop splits into 50 and 20", (50, 70 - 50), (50, 20))

    # layout
    xs = [-5.25 + 1.5 * (i - 1) for i in range(1, 9)]
    check("layout: ROW8 centres from -5.25 to 5.25, width with 1.0 boxes", (xs[0], xs[-1], xs[-1] - xs[0] + 1.0), (-5.25, 5.25, 11.5))
    check("layout: ROOM spans (cell 0.58, centre (-3.4, -0.3))", (round(-3.4 - 2.9, 2), round(-3.4 + 2.9, 2), round(-0.3 - 2.9, 2), round(-0.3 + 2.9, 2)), (-6.3, -0.5, -3.2, 2.6))
    check("layout: TOKENS block (spacing 0.3, radius 0.11, centre (3.6, -0.3)) below the hook's lines at y 1.6+", (round(3.6 - 1.35 - 0.11, 2), round(3.6 + 1.35 + 0.11, 2), round(-0.3 + 1.35 + 0.11, 2)), (2.14, 5.06, 1.16))
    check("layout: `four` in three blocks of 5, 4 and 3 columns (cell 0.95, two gaps of 0.6)", round(12 * 0.95 + 2 * 0.6, 2), 12.6)
    check("layout: `strategy` step 3, four pops of 0.35 s and a 0.5 s check", round(4 * 0.35 + 0.5, 2), 1.9)
    check("layout: `real`, 32 boxes on a ring of radius 1.6 (circumference)", round(2 * 3.14159 * 1.6, 1), 10.1)


# ---------- the plan text

def table_after(text, marker):
    part = text.split(f"<!-- {marker} -->", 1)
    if len(part) != 2:
        raise ValueError(f"marker {marker!r} not found in {PLAN.name}")
    rows = []
    for ln in part[1].lstrip("\n").splitlines():
        if not ln.startswith("|"):
            if rows:
                break
            continue
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return rows[2:]


def plan_text(lo, hi):
    text = PLAN.read_text(encoding="utf-8")
    beats = table_after(text, "beats:prisoners")
    keys = [r[0].strip("`") for r in beats]
    lengths = {k: len(r[1]) for k, r in zip(keys, beats)}
    total = sum(lengths.values())
    if "--lengths" in sys.argv:
        for k, n in lengths.items():
            print(f"| `{k}` | {n} | {round(n * 60 / WPM)} |")
        print(f"| total | {total} | {round(total * 60 / WPM)} |")
        return
    budget = table_after(text, "budget:prisoners")
    check("plan: every beat row has four cells", [len(r) for r in beats], [4] * len(beats))
    said = {r[0].strip("`"): (int(r[1]), int(r[2])) for r in budget if r[0].startswith("`")}
    check("plan: the beats in order, as the budget table lists them", keys, list(said))
    check("plan: characters of narration per beat", lengths, {k: v[0] for k, v in said.items()})
    check("plan: seconds per beat at 700 characters a minute", {k: round(n * 60 / WPM) for k, n in lengths.items()}, {k: v[1] for k, v in said.items()})
    tot_row = next(r for r in budget if r[0].lower().startswith("total"))
    check("plan: total characters and seconds of voice", (total, round(total * 60 / WPM)), (int(tot_row[1]), int(tot_row[2])))
    check(f"plan: total inside the planned range {lo}-{hi}", lo <= total <= hi, True)
    asks = [k for k in keys if k.endswith("_ask")]
    check("plan: every _ask beat is followed by its _answer", [keys[keys.index(k) + 1] for k in asks], [k[:-4] + "_answer" for k in asks])
    check("plan: no Latin letter used as a name in the narration (single capitals other than the words A and I)",
          sorted({m for r in beats for m in re.findall(r"\b([B-HJ-Z])\b", r[1])}), [])
    missing, n_anchor, gap, worst = [], 0, 0.0, ""
    for k, r in zip(keys, beats):
        seconds = len(r[1]) * 60 / WPM
        times = [0.0, seconds]
        for phrase in re.findall(r'"([^"]+)"', r[2]):
            n_anchor += 1
            if phrase not in r[1]:
                missing.append((k, phrase))
            else:
                times.append(r[1].find(phrase) / len(r[1]) * seconds)
        times.sort()
        g = max(b - a for a, b in zip(times, times[1:]))
        if g > 6.0:
            a, b = max(zip(times, times[1:]), key=lambda ab: ab[1] - ab[0])
            i, j = int(a / seconds * len(r[1])), int(b / seconds * len(r[1]))
            log.info(f"plan: beat `{k}` has a stretch of {g:.1f} s between two anchored steps: ...{r[1][i:j]}...")
        if g > gap:
            gap, worst = g, k
    check("plan: anchor phrases not found in the narration of their beat", missing, [])
    log.info(f"plan: {n_anchor} anchored steps; longest stretch between two anchors {gap:.1f} s (beat `{worst}`)")
    check("plan: no stretch between two anchored steps longer than 8 s", gap <= 8.0, True)
    whole = total * 60 / WPM + 6 * len(asks) + 0.35 * len(keys) + 3          # rings, pads after beats, closing hold
    log.info(f"plan: {total} characters, {total / WPM:.1f} min of voice, {len(asks)} rings, about {whole / 60:.1f} min of video")


if __name__ == "__main__":
    t_start = time.time()
    if "--lengths" in sys.argv:
        plan_text(0, 0)
        sys.exit(0)
    numbers()
    plan_text(9500, 10300)
    log.info(f"{N_CHECKS} checks, {len(BAD)} failures, {time.time() - t_start:.1f} s")
    sys.exit(1 if BAD else 0)
