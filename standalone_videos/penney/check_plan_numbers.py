"""Check every number in standalone_videos/penney/PLAN.md (video V20, Penney's game).

Exact fractions from a small Markov chain for every race and every waiting time (no simulation needed for those),
Conway's leading-number formula checked against the chain, the best reply to every 3-flip pattern found by brute
force, the simulations with seed 509 as the scene will run them. Once PLAN.md has its beats table it also reads the
plan itself: the narration length of every beat against the budget table, every quoted anchor phrase in the animation
column against the narration of its beat, and the longest stretch between two anchored steps.

Run from the repo root:  python standalone_videos/penney/check_plan_numbers.py   (about 2 s; exits 1 on any
mismatch). --facts prints the reference tables for the plan; --lengths prints the budget table rows.
"""
import logging
import random
import re
import sys
import time
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = Path(__file__).resolve().parent / "PLAN.md"
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "check_penney_plan.log", encoding="utf-8")])
log = logging.getLogger("check_penney_plan")
BAD = []
N_CHECKS = 0
WPM = 700                                   # characters of narration per minute (V1 plan, "Pacing estimate")
SEED = 509
HALF = Fraction(1, 2)


def check(name, got, want):
    global N_CHECKS
    N_CHECKS += 1
    if got == want:
        shown = got if len(repr(got)) <= 110 else repr(got)[:107] + "..."
        log.info(f"ok   {name}: {shown}")
    else:
        log.error(f"FAIL {name}: got {got}, plan says {want}")
        BAD.append(name)


# ---------- exact chain (the scene's helper file gets the same pure functions)

def solve(rows):
    """Gaussian elimination over Fractions. rows: list of (coefficients dict, constant); returns {unknown: value}."""
    names = sorted({k for coef, _ in rows for k in coef})
    idx = {n: i for i, n in enumerate(names)}
    m = [[Fraction(0)] * (len(names) + 1) for _ in rows]
    for r, (coef, const) in enumerate(rows):
        for k, v in coef.items():
            m[r][idx[k]] += v
        m[r][-1] = Fraction(const)
    for c in range(len(names)):
        p = next(r for r in range(c, len(m)) if m[r][c] != 0)
        m[c], m[p] = m[p], m[c]
        m[c] = [v / m[c][c] for v in m[c]]
        for r in range(len(m)):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return {n: m[idx[n]][-1] for n in names}


def reduce_state(s, pats):
    """Longest suffix of s that is a prefix of one of the patterns (the only memory the game needs)."""
    for k in range(len(s), -1, -1):
        tail = s[len(s) - k:]
        if any(p.startswith(tail) for p in pats):
            return tail
    return ""


def chain(pats):
    """Transient states and transitions: {state: {flip: next state or ('won', pattern)}}."""
    states, todo, trans = {""}, [""], {}
    while todo:
        s = todo.pop()
        trans[s] = {}
        for c in "HT":
            t = s + c
            done = [p for p in pats if t.endswith(p)]
            if done:
                trans[s][c] = ("won", done[0])
                continue
            n = reduce_state(t, pats)
            trans[s][c] = n
            if n not in states:
                states.add(n)
                todo.append(n)
    return trans


def race(a, b):
    """P(pattern a appears before pattern b), exact."""
    trans = chain([a, b])
    rows = []
    for s, nxt in trans.items():
        coef, const = {s: Fraction(1)}, Fraction(0)
        for c, n in nxt.items():
            if isinstance(n, tuple):
                const += HALF if n[1] == a else 0
            else:
                coef[n] = coef.get(n, 0) - HALF
        rows.append((coef, const))
    return solve(rows)[""]


def race_length(a, b):
    """Expected number of flips until a or b appears, exact."""
    trans = chain([a, b])
    rows = []
    for s, nxt in trans.items():
        coef = {s: Fraction(1)}
        for c, n in nxt.items():
            if not isinstance(n, tuple):
                coef[n] = coef.get(n, 0) - HALF
        rows.append((coef, Fraction(1)))
    return solve(rows)[""]


def wait(a):
    """Expected number of flips until pattern a first appears, exact."""
    trans = chain([a])
    rows = []
    for s, nxt in trans.items():
        coef = {s: Fraction(1)}
        for c, n in nxt.items():
            if not isinstance(n, tuple):
                coef[n] = coef.get(n, 0) - HALF
        rows.append((coef, Fraction(1)))
    return solve(rows)[""]


def lead(a, b):
    """Conway's leading number AB: bit 2^(k-1) is set when the last k letters of a are the first k letters of b."""
    return sum(2 ** (k - 1) for k in range(1, min(len(a), len(b)) + 1) if a[len(a) - k:] == b[:k])


def overlaps(a):
    """Lengths k (1..len) where the last k letters of a equal its first k letters."""
    return [k for k in range(1, len(a) + 1) if a[-k:] == a[:k]]


def reply(a):
    """Penney's reply to a 3-flip pattern: (not 2nd letter), then 1st and 2nd letters."""
    flip = {"H": "T", "T": "H"}
    return flip[a[1]] + a[0] + a[1]


def simulate(a, b, games, seed):
    """Play a race many times; returns the winners in order and the flip strings of every game."""
    rng = random.Random(seed)
    winners, flips = [], []
    for _ in range(games):
        s = ""
        while not (s.endswith(a) or s.endswith(b)):
            s += rng.choice("HT")
        winners.append(a if s.endswith(a) else b)
        flips.append(s)
    return winners, flips


def first_wait(a, seed, runs):
    rng = random.Random(seed)
    out = []
    for _ in range(runs):
        s = ""
        while not s.endswith(a):
            s += rng.choice("HT")
        out.append(len(s))
    return out


ALL2 = ["".join(p) for p in product("HT", repeat=2)]
ALL3 = ["".join(p) for p in product("HT", repeat=3)]
ALL4 = ["".join(p) for p in product("HT", repeat=4)]


# ---------- the numbers

def numbers():
    # waiting times: 2 flips and 3 flips, exact chain = 2 x Conway's AA = sum of 2^k over self-overlaps
    w2 = {p: wait(p) for p in ALL2}
    check("wait: HH 6, HT 4, TH 4, TT 6", w2, {"HH": 6, "HT": 4, "TH": 4, "TT": 6})
    w3 = {p: wait(p) for p in ALL3}
    check("wait: 3-flip patterns", w3, {"HHH": 14, "HHT": 8, "HTH": 10, "HTT": 8, "THH": 8, "THT": 10, "TTH": 8, "TTT": 14})
    check("wait = 2 x AA (Conway) for every 2-, 3- and 4-flip pattern",
          all(wait(p) == 2 * lead(p, p) for p in ALL2 + ALL3 + ALL4), True)
    check("wait = sum of 2^k over self-overlaps k (HH: 2 + 4; HTH: 2 + 8; HHH: 2 + 4 + 8)",
          all(wait(p) == sum(2 ** k for k in overlaps(p)) for p in ALL2 + ALL3 + ALL4), True)
    check("self-overlaps: HH [1, 2], HT [2], HTH [1, 3], HHT [3], HHH [1, 2, 3]",
          [overlaps(p) for p in ("HH", "HT", "HTH", "HHT", "HHH")], [[1, 2], [2], [1, 3], [3], [1, 2, 3]])
    # HT by hand: wait for the first H (2 on average), then for the first T after it (2 more)
    check("HT by hand: 2 flips to the first H, 2 more to the first T after it", Fraction(2) + Fraction(2), w2["HT"])
    # HH by equations: E0 = 1 + E0/2 + E1/2 (start), E1 = 1 + E0/2 (after an H); E0 = 6, E1 = 4
    e = solve([({"E0": Fraction(1, 2), "E1": -HALF}, 1), ({"E1": Fraction(1), "E0": -HALF}, 1)])
    check("HH by equations: from the start 6, after one H 4", (e["E0"], e["E1"]), (6, 4))
    e = solve([({"E0": HALF, "E1": -HALF}, 1), ({"E1": HALF}, 1)])
    check("HT by equations: from the start 4, after one H 2", (e["E0"], e["E1"]), (4, 2))

    # every pattern appears equally often on average: P(a given window shows it) = 1/2^k
    check("each 3-flip pattern in a given window of 3: 1/8", Fraction(1, 8), Fraction(1, 2 ** 3))
    rng = random.Random(SEED)
    s = "".join(rng.choice("HT") for _ in range(100_000))
    counts = {p: sum(1 for i in range(len(s) - 2) if s[i:i + 3] == p) for p in ("HHH", "HHT", "HTH")}
    log.info(f"info 100 000 flips (seed 509), windows showing HHH / HHT / HTH: {counts} (expected 12 499.75 each)")
    check("100 000 flips: every count within 2% of (n - 2)/8", all(abs(c - 99998 / 8) < 0.02 * 99998 / 8 for c in counts.values()), True)

    # the race HHT vs THH: 3/4 for THH; the short proof: HHT wins exactly when the first two flips are HH
    check("race THH vs HHT: THH first with probability 3/4", race("THH", "HHT"), Fraction(3, 4))
    first_two_hh = Fraction(1, 4)
    check("short proof: HHT wins exactly when flips 1-2 are HH (1/4)", race("HHT", "THH"), first_two_hh)
    # brute-force the short proof on every sequence of 12 flips where someone has won
    ok = True
    for seq in product("HT", repeat=12):
        t = "".join(seq)
        ia, ib = t.find("HHT"), t.find("THH")
        if ia < 0 and ib < 0:
            continue
        hht_first = ib < 0 or (0 <= ia < ib)
        if hht_first != t.startswith("HH"):
            ok = False
    check("short proof holds on all 4096 sequences of 12 flips (HHT first <=> starts HH)", ok, True)
    check("HHT and THH: same average wait (8 and 8) yet 1 : 3 in the race", (w3["HHT"], w3["THH"]), (8, 8))
    check("race HHT vs THH: expected length of the game", race_length("HHT", "THH"), Fraction(13, 2))

    # Conway's odds for every ordered pair of different 3- and 4-flip patterns
    ok = True
    for a, b in [(a, b) for pats in (ALL3, ALL4) for a in pats for b in pats if a != b]:
        if a in b or b in a:
            continue
        p_b = race(b, a)
        odds_b, odds_a = lead(a, a) - lead(a, b), lead(b, b) - lead(b, a)
        if p_b != Fraction(odds_b, odds_b + odds_a):
            ok = False
    check("Conway: P(B first) = (AA - AB) / ((AA - AB) + (BB - BA)) for all 3- and 4-flip pairs", ok, True)
    check("Conway on THH (B) vs HHT (A): AA 4, AB 1, BB 4, BA 3, odds 3 : 1",
          (lead("HHT", "HHT"), lead("HHT", "THH"), lead("THH", "THH"), lead("THH", "HHT")), (4, 1, 4, 3))

    # the best reply to every 3-flip pattern: brute force over the 7 others
    table = {}
    for a in ALL3:
        best = max((p for p in ALL3 if p != a), key=lambda p: race(p, a))
        table[a] = (best, race(best, a))
    check("best reply = (not 2nd letter) + 1st + 2nd letters, for all 8", {a: t[0] for a, t in table.items()}, {a: reply(a) for a in ALL3})
    check("best reply is unique for every pattern",
          all(sum(1 for p in ALL3 if p != a and race(p, a) == table[a][1]) == 1 for a in ALL3), True)
    check("win chance of the reply", {a: t[1] for a, t in table.items()},
          {"HHH": Fraction(7, 8), "HHT": Fraction(3, 4), "HTH": Fraction(2, 3), "HTT": Fraction(2, 3),
           "THH": Fraction(2, 3), "THT": Fraction(2, 3), "TTH": Fraction(3, 4), "TTT": Fraction(7, 8)})
    check("the reply always wins with at least 2/3, at most 7/8", (min(t[1] for t in table.values()), max(t[1] for t in table.values())), (Fraction(2, 3), Fraction(7, 8)))
    check("HHH vs THH: THH 7/8 (HHH only if the first 3 flips are HHH)", race("THH", "HHH"), Fraction(7, 8))
    check("the first player's best: one of HTH, HTT, THH, THT, still losing 2/3",
          sorted(a for a, t in table.items() if t[1] == Fraction(2, 3)), ["HTH", "HTT", "THH", "THT"])

    # no best pattern: the cycle THH > HHT > HTT > TTH > THH
    cyc = ["THH", "HHT", "HTT", "TTH"]
    check("cycle: THH beats HHT 3/4, HHT beats HTT 2/3, HTT beats TTH 3/4, TTH beats THH 2/3",
          [race(cyc[i], cyc[(i + 1) % 4]) for i in range(4)], [Fraction(3, 4), Fraction(2, 3), Fraction(3, 4), Fraction(2, 3)])
    check("every 3-flip pattern loses to some other (no best pattern)", all(table[a][1] > HALF for a in ALL3), True)

    # the fair casino: a gambler joins before every flip with 1 and bets everything on the pattern, letter by letter
    def payout(end, group):
        """What the gamblers betting on `group` hold when `end` has just appeared: 2^k for each k where the last k
        flips (the last k letters of `end`) are the first k letters of `group`."""
        return sum(2 ** k for k in range(1, len(group) + 1) if k <= len(end) and end[len(end) - k:] == group[:k])
    check("casino: payouts when HHT ends (HHT group 8, THH group 2) and when THH ends (HHT group 2 + 4, THH group 8)",
          (payout("HHT", "HHT"), payout("HHT", "THH"), payout("THH", "HHT"), payout("THH", "THH")), (8, 2, 6, 8))
    p = race("HHT", "THH")
    check("casino: 8p + 6(1 - p) = 2p + 8(1 - p) gives p = 1/4", 8 * p + 6 * (1 - p) == 2 * p + 8 * (1 - p), True)
    check("casino: the average race length = average payout = 8/4 + 6 * 3/4", 8 * p + 6 * (1 - p), race_length("HHT", "THH"))
    ok = all(race(a, b) * payout(a, a) + race(b, a) * payout(b, a) == race(a, b) * payout(a, b) + race(b, a) * payout(b, b)
             for pats in (ALL3, ALL4) for a in pats for b in pats if a != b)
    check("casino: both groups pay the same on average, for every 3- and 4-flip race", ok, True)
    check("casino: waiting time = payout of the pattern's own group (HH 6, HT 4, HTH 10, HHH 14)",
          [payout(a, a) for a in ("HH", "HT", "HTH", "HHH")], [wait(a) for a in ("HH", "HT", "HTH", "HHH")])

    # 3 flips: the shorter average wait never loses the race; 4 flips: it can
    slower3 = [(a, b) for a in ALL3 for b in ALL3 if a != b and w3[a] > w3[b] and race(a, b) > HALF]
    check("3 flips: no pattern with a longer wait beats one with a shorter wait", slower3, [])

    # 4 flips: a pattern with the longer wait can still win the race
    w4 = {p: wait(p) for p in ALL4}
    paradox = sorted((a, b, w4[a], w4[b], race(a, b)) for a in ALL4 for b in ALL4
                     if a != b and w4[a] > w4[b] and race(a, b) > HALF)
    log.info(f"info 4-flip pairs where the slower pattern wins the race: {len(paradox)}; e.g. {paradox[:4]}")
    check("THTH (wait 20) beats HTHH (wait 18) in the race, 9/14", (w4["THTH"], w4["HTHH"], race("THTH", "HTHH")), (20, 18, Fraction(9, 14)))
    best4 = {a: max(race(p, a) for p in ALL4 if p != a) for a in ALL4}
    log.info(f"info 4 flips: the best reply's chance against each first pick: { {a: str(v) for a, v in best4.items()} }")
    check("4 flips: every first pick loses to some reply (no unbeatable 4-flip pattern)", all(v > HALF for v in best4.values()), True)

    # 2-flip patterns: the second player has an edge only against HH and TT
    best2 = {a: max(race(p, a) for p in ALL2 if p != a) for a in ALL2}
    check("2 flips: best reply wins HH 3/4 (TH), HT 1/2, TH 1/2, TT 3/4 (HT)", best2,
          {"HH": Fraction(3, 4), "HT": HALF, "TH": HALF, "TT": Fraction(3, 4)})
    check("2 flips: HT vs HH, TH, TT", [race(p, "HT") for p in ("HH", "TH", "TT")], [HALF, HALF, Fraction(1, 4)])
    ok = True
    for seq in product("HT", repeat=12):
        t = "".join(seq)
        ia, ib = t.find("HHH"), t.find("THH")
        if ia < 0 and ib < 0:
            continue
        if (ib < 0 or (0 <= ia < ib)) != t.startswith("HHH"):
            ok = False
    check("HHH vs THH: HHH first <=> the first three flips are HHH (all 4096 sequences of 12)", ok, True)

    # simulations with seed 509, as the scene will run them
    win20, _ = simulate("THH", "HHT", 20, SEED)
    check("first 20 games THH vs HHT (seed 509): THH wins 16, HHT wins games 2, 5, 12, 20",
          (win20.count("THH"), [i + 1 for i, w in enumerate(win20) if w == "HHT"]), (16, [2, 5, 12, 20]))
    win, flips = simulate("THH", "HHT", 10_000, SEED)
    n_thh = [sum(1 for w in win[:n] if w == "THH") for n in (10, 100, 1000, 10_000)]
    log.info(f"info THH vs HHT, seed 509: THH wins after 10/100/1000/10000 games: {n_thh}; first 5 games: {flips[:5]}")
    check("simulation THH vs HHT (seed 509): 10 000 games within 1% of 7500", abs(n_thh[3] - 7500) < 100, True)
    waits = first_wait("HH", SEED, 10_000), first_wait("HT", SEED, 10_000)
    log.info(f"info average wait in 10 000 runs (seed 509): HH {sum(waits[0]) / 1e4:.3f}, HT {sum(waits[1]) / 1e4:.3f}")
    check("simulated waits within 2% of 6 and 4", (abs(sum(waits[0]) / 1e4 - 6) < 0.12, abs(sum(waits[1]) / 1e4 - 4) < 0.08), (True, True))


def facts():
    """Print the reference tables the plan quotes (no checks)."""
    print("waits:", {p: str(wait(p)) for p in ALL2 + ALL3})
    print("best replies:", {a: (reply(a), str(race(reply(a), a))) for a in ALL3})
    print("all 3-flip races, P(row before column):")
    print("      " + " ".join(f"{b:>5}" for b in ALL3))
    for a in ALL3:
        print(f"{a:>5} " + " ".join(f"{'-' if a == b else str(race(a, b)):>5}" for b in ALL3))
    win, flips = simulate("THH", "HHT", 20, SEED)
    print("first 20 games THH vs HHT (seed 509):")
    for w, f in zip(win, flips):
        print(f"  {w}  {f}")


# ---------- the plan text (runs once PLAN.md has the beats table)

def table_after(text, marker):
    part = text.split(f"<!-- {marker} -->", 1)
    if len(part) != 2:
        return None
    rows = []
    for ln in part[1].lstrip("\n").splitlines():
        if not ln.startswith("|"):
            if rows:
                break
            continue
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return rows[2:]


def plan_text(lo, hi):
    if not PLAN.exists():
        log.info("plan: PLAN.md does not exist yet, plan checks skipped")
        return
    text = PLAN.read_text(encoding="utf-8")
    beats = table_after(text, "beats:penney")
    if beats is None:
        log.info("plan: no beats table yet, plan checks skipped")
        return
    keys = [r[0].strip("`") for r in beats]
    lengths = {k: len(r[1]) for k, r in zip(keys, beats)}
    total = sum(lengths.values())
    if "--lengths" in sys.argv:
        for k, n in lengths.items():
            print(f"| `{k}` | {n} | {round(n * 60 / WPM)} |")
        print(f"| total | {total} | {round(total * 60 / WPM)} |")
        return
    budget = table_after(text, "budget:penney")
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
    if "--facts" in sys.argv:
        facts()
        sys.exit(0)
    if "--lengths" in sys.argv:
        plan_text(0, 0)
        sys.exit(0)
    numbers()
    plan_text(6000, 9800)
    log.info(f"{N_CHECKS} checks, {len(BAD)} failures, {time.time() - t_start:.1f} s")
    sys.exit(1 if BAD else 0)
