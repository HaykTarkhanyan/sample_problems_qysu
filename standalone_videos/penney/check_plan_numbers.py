"""Check the numbers of standalone_videos/penney/PLAN.md (video V20, Penney's game).

Exact fractions from a small Markov chain for every race and every waiting time (no simulation needed for those),
Conway's leading-number formula checked against the chain, the best reply to every 3-flip pattern found by brute
force, the simulations with seed 509 as the scene will run them. Each value is computed here and compared with the
value the plan uses; the key ones are also looked up in the plan's own text of their beat (`in_plan`, Codex F11), but
not every number in every animation step. It also reads the plan's structure: the narration length of every beat
against the budget table, every quoted anchor phrase against the narration of its beat and in voice order, and the
longest stretch between two anchored steps.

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
    script_numbers(win20, flips, n_thh, waits, s)


def plan_rows():
    """{beat key: the whole table row} of PLAN.md, or {} when there is no beats table yet."""
    if not PLAN.exists():
        return {}
    rows = table_after(PLAN.read_text(encoding="utf-8"), "beats:penney") or []
    return {r[0].strip("`"): " | ".join(r[1:]) for r in rows}


def in_plan(beat, *texts):
    """The plan's own text of `beat` must contain each of `texts` as written (Codex F11: comparing computed values
    with constants in this file does not catch a number mistyped in the plan)."""
    rows = plan_rows()
    if not rows:
        return
    row = rows.get(beat, "")
    check(f"in plan, beat `{beat}`: {', '.join(texts)}", [t for t in texts if t not in row], [])


def script_numbers(win20, flips, n_thh, waits, stream):
    """The numbers that PLAN.md (the script) puts on screen or in the voice; each computed here, and the key ones
    also looked up in the plan's text of their beat (in_plan)."""
    in_plan("hook", "I win sixteen of them, and you win only four", "one in eight", "16 for THH, 4 for HHT", "twelve hundred drams")
    in_plan("windows", "eight ways", "one eighth")
    in_plan("race_proof", "flips eight and nine", "flip 7 = T")
    in_plan("race_hh", "eleven in a row", "one quarter", "7447", "games 2, 5, 12, 20")
    in_plan("reply_answer", "two games out of three", "1/2 (HH), 1/4 (HTH), 1/4 (start again)", r"p=\tfrac14+\tfrac14p,\ p=\tfrac13")
    in_plan("try_answer", "seven games out of eight", "HTT against TTT: 7/8")
    in_plan("table", "seven games out of eight", "three out of four", "two out of three", "7/8, 3/4, 2/3, 2/3, 2/3, 2/3, 3/4, 7/8")
    in_plan("cycle", "THH beats HHT 3/4, HHT beats HTT 2/3, HTT beats TTH 3/4, TTH beats THH 2/3")
    in_plan("wait_answer", "six flips on average, against four", "one plus half of itself", "2 + 2 = 4")
    in_plan("wait_hh", "three flips on average", "three plus half of itself, six flips", "6,04 and 3,98")
    in_plan("clumps", "four heads in a row hold three", "3 clumps (1, 3, 1)")
    in_plan("casino_play", "0; then 0, 2; then 0, 4, 2")
    in_plan("casino_pay", "in 3, 2, 10; out 6, 6, 6", "1, 2, 0", "3-6=-3")
    in_plan("casino_fair", "60 427", "average number of flips is six")
    in_plan("casino_ht", "holds four", "HT 4 + 0 = 4; HH 4 + 2 = 6")
    in_plan("casino_rule", "eight plus two: ten", "eight plus four plus two, fourteen")
    in_plan("casino_all", "fourteen, ten and eight", "waits 14, 8, 10, 8, 8, 10, 8, 14")
    in_plan("teams", "0, 0, 0, 4, 2", "0, 0, 8, 0, 0")
    in_plan("teams_pay", "holds eight, and mine holds two", "four plus two: six")
    in_plan("teams_solve", "six drams ahead", "only two ahead", "p = 1/4")
    in_plan("teams_any", "at least four drams", "exactly eight", "at most four")
    in_plan("teams_front", "at least eight drams", "at most two", "at least six")
    in_plan("teams_table", "`14`, `6`, `8`, `8`, `8`, `8`, `6`, `14`", "`2`, `2`, `4`, `4`, `4`, `4`, `2`, `2`",
            "Fourteen against two: seven games out of eight", "six against two, three out of four", "eight against four, two out of three")
    in_plan("slip_claim", "bets 1, 2, 4, 8; in all -1, -3, -7, +1")
    in_plan("slip_why", "one thousand twenty-three drams", "ten bets", "one thousand twenty-four", "exactly zero")
    in_plan("slip_cond", "at most three drams", r"(\tfrac34)^m")
    in_plan("final_answer", "three games out of four", "TH beats HH 3/4; against HT: HH 1/2, TH 1/2, TT 1/4")
    in_plan("teaser", "16 + 0 + 4 + 0 = 20")
    rows = plan_rows()
    if rows:                                   # R1: the closing question must not be answered earlier in the video
        check("teaser: no other beat shows or says the wait 20 of HTHT / THTH",
              [k for k, r in rows.items() if k != "teaser" and any(t in r for t in ("16+4", "16 + 4", "twenty flips"))], [])
    _, games = simulate("THH", "HHT", 20, SEED)
    check("hook: the twenty games as listed in the plan's header", games,
          ["THH", "HHT", "TTTHTHTHH", "THTHH", "HHT", "TTTTHH", "THH", "HTTTTTTHH", "HTHTTHTHTHTHTHH", "THTTTTHTTHH",
           "TTTTHH", "HHHHHHHHHHHT", "HTTTHH", "THH", "TTTHTHH", "TTTTTHTTTTTTHH", "HTHH", "HTTHH", "TTHH", "HHHHHT"])
    check("hook: 100 drams a game, 4 wins and 16 losses: -1200", 100 * (4 - 16), -1200)
    check("hook: the slow game HTTHH ends with THH at flip 5, no HHT or THH before", ("HTTHH".find("THH") + 3, "HTTHH".find("HHT")), (5, -1))
    check("hook: the twenty games use 134 flips in all", sum(len(g) for g in games), 134)
    check("race_hh: exactly the games HHT wins start with HH (games 2, 5, 12, 20)",
          [i + 1 for i, g in enumerate(games) if g.startswith("HH")], [i + 1 for i, w in enumerate(win20) if w == "HHT"])
    check("race_hh: game 12 is eleven heads, then tails", games[11], "H" * 11 + "T")
    check("race_hh: 10 000 games, THH wins 7447", n_thh[3], 7447)
    g3 = games[2]
    check("race_proof: game 3's first HH at flips 8 and 9, flip 7 is T, THH complete at flip 9",
          (g3.find("HH") + 1, g3.find("HH") + 2, g3[6], g3.find("THH") + 3), (8, 9, "T", 9))
    g4 = games[3]
    check("rules: game 4 = THTHH, windows THT, HTH, THH; cut into threes: THT, HH (no pattern)",
          (g4, [g4[i:i + 3] for i in range(3)], g4[:3] in ("HHT", "THH")), ("THTHH", ["THT", "HTH", "THH"], False))
    check("promise: the replies to HTH, TTH, HHH", [reply(a) for a in ("HTH", "TTH", "HHH")], ["HHT", "HTT", "THH"])
    # reply_answer: the tree for HHT against HTH, starting after the first heads
    trans = chain(["HHT", "HTH"])
    check("reply_answer: after H, the flip H leads to state HH (HHT then certain), T to HT",
          (trans["H"]["H"], trans["H"]["T"], race("HHT", "HTH")), ("HH", "HT", Fraction(2, 3)))
    check("reply_answer: from HT, H completes HTH, T leads back to the start",
          (trans["HT"]["H"], trans["HT"]["T"]), (("won", "HTH"), ""))
    check("reply_answer: HH can only end in HHT (P = 1 from state HH)",
          all(n == ("won", "HHT") or n == "HH" for n in trans["HH"].values()), True)
    check("reply_answer: your chance p = 1/4 + p/4 gives 1/3", (Fraction(1, 4) + Fraction(1, 3) / 4, race("HTH", "HHT")), (Fraction(1, 3), Fraction(1, 3)))
    check("try_answer: the recipe's reply to TTT is HTT, 7/8", (reply("TTT"), race("HTT", "TTT")), ("HTT", Fraction(7, 8)))
    check("conway: the overlaps between two patterns are not enough (HHH, THH and HHT, HHH share them, 7/8 against 1/2)",
          ([(lead("HHH", "THH"), lead("THH", "HHH")), (lead("HHT", "HHH"), lead("HHH", "HHT"))], race("THH", "HHH"), race("HHH", "HHT")),
          ([(0, 3), (0, 3)], Fraction(7, 8), HALF))
    check("wait_answer, wait_hh: w = 1 + w/2 gives 2, w = 3 + w/2 gives 6", (1 + Fraction(2, 2), 3 + Fraction(6, 2)), (2, 6))
    check("reply_answer: 1/2 : 1/4 = 2 : 1, so 2/3", Fraction(1, 2) / (Fraction(1, 2) + Fraction(1, 4)), Fraction(2, 3))
    check("reply_opposite: THT against HTH 1/2", race("THT", "HTH"), HALF)
    check("recipe: no reply overlaps itself (only the whole pattern matches)",
          all(overlaps(reply(a)) == [3] for a in ALL3), True)
    check("wait_ask: the example runs HTTHH and TTHHT first show HH and HT at flip 5",
          ("HTTHH".find("HH") + 2, "TTHHT".find("HT") + 2), (5, 5))
    check("casino_fair: 10 000 HH runs (seed 509) use 60 427 flips", sum(waits[0]), 60427)
    # clumps: flips 6 to 29 of the 100 000
    strip = stream[5:29]
    check("clumps: flips 6 to 29 of the stream", strip, "TTTTHTHTHHTHTHHHHTTTTTHH")
    hh = [i + 2 for i in range(len(strip) - 1) if strip[i:i + 2] == "HH"]
    ht = [i + 2 for i in range(len(strip) - 1) if strip[i:i + 2] == "HT"]
    check("clumps: HH ends at strip flips 10, 15, 16, 17, 24 (clumps 9-10, 14-17, 23-24 of 1, 3, 1)", hh, [10, 15, 16, 17, 24])
    check("clumps: HT ends at strip flips 6, 8, 11, 13, 18", ht, [6, 8, 11, 13, 18])
    check("clumps: gaps between the clumps 11-13 and 18-22: 3 and 5 flips", (14 - 11, 23 - 18), (3, 5))
    # the casino: the first three HH runs of the seed, the gamblers' money
    runs, rng = [], random.Random(SEED)
    for _ in range(3):
        t = ""
        while not t.endswith("HH"):
            t += rng.choice("HT")
        runs.append(t)
    check("casino_play, casino_pay: the first three HH runs of the seed", runs, ["THH", "HH", "TTTTHTHTHH"])

    def money(flips_, pat, j):
        """History of the money of the gambler who walks in before flip j (1-based) and bets on `pat`."""
        m, hist = 1, [1]
        for k, c in enumerate(flips_[j - 1:]):
            if m == 0 or k >= len(pat):
                break
            m = 2 * m if c == pat[k] else 0
            hist.append(m)
        return hist

    check("casino_play: money at the end of THH: 0, 4, 2", [money("THH", "HH", j)[-1] for j in (1, 2, 3)], [0, 4, 2])
    g = runs[2]
    check("casino_pay: ten-flip game, money at the end", [money(g, "HH", j)[-1] for j in range(1, 11)], [0, 0, 0, 0, 0, 0, 0, 0, 4, 2])
    check("casino_pay: gambler 5 of the ten-flip game: 1, 2, 0", money(g, "HH", 5), [1, 2, 0])
    check("casino_pay: in 3, 2, 10; out 6 each", ([len(r) for r in runs], [sum(money(r, "HH", j)[-1] for j in range(1, len(r) + 1)) for r in runs]), ([3, 2, 10], [6, 6, 6]))
    check("casino_ht: per-gambler payouts HT 4 0, HTH 8 0 2, HHH 8 4 2",
          [[money(p, p, j)[-1] for j in range(1, len(p) + 1)] for p in ("HT", "HTH", "HHH")], [[4, 0], [8, 0, 2], [8, 4, 2]])
    check("back: HHT and THH pay 8 0 0 each", [[money(p, p, j)[-1] for j in (1, 2, 3)] for p in ("HHT", "THH")], [[8, 0, 0], [8, 0, 0]])
    check("teams: game 4, your team (HHT) 0 0 0 4 2, my team (THH) 0 0 8 0 0",
          ([money(g4, "HHT", j)[-1] for j in range(1, 6)], [money(g4, "THH", j)[-1] for j in range(1, 6)]), ([0, 0, 0, 4, 2], [0, 0, 8, 0, 0]))
    check("teams_pay: HHT ends: mine 0 0 2; THH ends: yours 0 4 2",
          ([money("HHT", "THH", j)[-1] for j in (1, 2, 3)], [money("THH", "HHT", j)[-1] for j in (1, 2, 3)]), ([0, 0, 2], [0, 4, 2]))
    check("teams_solve: 6p = 2(1 - p) at p = 1/4", 6 * Fraction(1, 4) == 2 * (1 - Fraction(1, 4)), True)
    # version 3 (review of 2026-12-22): the recipe beats every pick, proved by the teams' leads
    pay = lambda end, grp: sum(money(end, grp, j)[-1] for j in range(1, len(end) + 1))  # noqa: E731
    r = reply
    check("teams_any: when I win, your team holds 4 or 6 and mine exactly 8, for all eight picks",
          (sorted({pay(r(a), a) for a in ALL3}), sorted({pay(r(a), r(a)) for a in ALL3})), ([4, 6], [8]))
    check("teams_front: when you win, your team holds 8 or more and mine 0 or 2, for all eight picks",
          (min(pay(a, a) for a in ALL3), sorted({pay(a, r(a)) for a in ALL3})), (8, [0, 2]))
    yours, mine = [pay(a, a) - pay(a, r(a)) for a in ALL3], [pay(r(a), r(a)) - pay(r(a), a) for a in ALL3]
    check("teams_table: your leads and my leads", (yours, mine), ([14, 6, 8, 8, 8, 8, 6, 14], [2, 2, 4, 4, 4, 4, 2, 2]))
    check("teams_any, teams_front: my lead at most 4, yours at least 6", (max(mine), min(yours)), (4, 6))
    check("teams_table: odds yours : mine give the exact chances of the table",
          [Fraction(u, u + m) for u, m in zip(yours, mine)], [race(r(a), a) for a in ALL3])
    # the slip: double after every loss, stop at the first win
    total, bets, seen = 0, [], []
    for f, stake in zip("TTTH", (1, 2, 4, 8)):
        total += stake if f == "H" else -stake
        bets.append(stake)
        seen.append(total)
    check("slip_claim: bets 1, 2, 4, 8 on T T T H leave -1, -3, -7, +1", (bets, seen), ([1, 2, 4, 8], [-1, -3, -7, 1]))
    check("slip_claim: whenever the first win comes, the doubler is 1 ahead (first 60 flips)",
          {2 ** n - sum(2 ** k for k in range(n)) for n in range(60)}, {1})
    check("slip_why: ten bets cost 1023; one try in 1024 loses them all, the others win 1: mean 0",
          (sum(2 ** k for k in range(10)), HALF ** 10, HALF ** 10 * -1023 + (1 - HALF ** 10) * 1), (1023, Fraction(1, 1024), 0))

    def at_stake(flips_, pat):
        """The most money bet on one flip: every gambler still in bets all he has."""
        return max(sum(h[j - i] for i in range(1, j + 1) for h in [money(flips_[:j - 1] + "?", pat, i)] if len(h) > j - i)
                   for j in range(1, len(flips_) + 1))

    check("slip_cond: at most 2 + 1 = 3 drams are bet on one flip in every HH game (all 4094 games of up to 12 flips, played to HH)",
          max(at_stake(t[:t.find("HH") + 2], "HH") for n in range(2, 12) for q in product("HT", repeat=n) for t in ["".join(q)] if "HH" in t), 3)
    check("casino_rule: one matching flip 2, two 4, three 8 (HHH: 8 + 4 + 2)", [money("HHH", "HHH", j)[-1] for j in (3, 2, 1)], [2, 4, 8])
    check("slip_cond: P(no HH in m disjoint pairs) = (3/4)^m, so P(more than 2m flips) <= (3/4)^m",
          [Fraction(3, 4) ** m for m in (1, 2, 3)], [Fraction(3, 4), Fraction(9, 16), Fraction(27, 64)])
    check("teaser: HTHT pays 16 + 0 + 4 + 0 = 20 = its average wait", ([money("HTHT", "HTHT", j)[-1] for j in range(1, 5)], wait("HTHT")),
          ([16, 0, 4, 0], 20))
    check("promise: P(exactly 16 of 20) at chance 3/4 is about 0.19 (one sample, not luck alone)",
          round(float(Fraction(4845) * Fraction(3, 4) ** 16 * Fraction(1, 4) ** 4), 3), 0.19)
    check("wait_hh: HT simulation total 39 840 flips (mean 3,984)", sum(waits[1]), 39840)
    best4 = {a: max(race(p, a) for p in ALL4 if p != a) for a in ALL4}
    lo = min(best4.values())
    check("teaser: the best first picks with four flips are HTHH and THTT; the reply THTH / HTHT wins 9/14",
          (sorted(a for a, v in best4.items() if v == lo), lo, race("THTH", "HTHH"), race("HTHT", "THTT")),
          (["HTHH", "THTT"], Fraction(9, 14), Fraction(9, 14), Fraction(9, 14)))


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
    check("plan: every beat row has four cells", [len(r) for r in beats], [4] * len(beats))
    budget = table_after(text, "budget:penney")
    check("plan: the length budget table exists (<!-- budget:penney -->)", budget is not None, True)
    if budget is not None:
        said = {r[0].strip("`"): (int(r[1]), int(r[2])) for r in budget if r[0].startswith("`")}
        check("plan: the beats in order, as the budget table lists them", keys, list(said))
        check("plan: characters of narration per beat", lengths, {k: v[0] for k, v in said.items()})
        check("plan: seconds per beat at 700 characters a minute", {k: round(n * 60 / WPM) for k, n in lengths.items()}, {k: v[1] for k, v in said.items()})
        tot_row = next(r for r in budget if r[0].lower().startswith("total"))
        check("plan: total characters and seconds of voice", (total, round(total * 60 / WPM)), (int(tot_row[1]), int(tot_row[2])))
    check(f"plan: total inside the planned range {lo}-{hi}", lo <= total <= hi, True)
    check("plan: no beat over 560 characters", max(lengths.values()) <= 560, True)
    asks = [k for k in keys if k.endswith("_ask")]
    check("plan: every _ask beat is followed by its _answer", [keys[keys.index(k) + 1] for k in asks], [k[:-4] + "_answer" for k in asks])
    missing, n_anchor, gap, worst = [], 0, 0.0, ""
    disorder = []
    for k, r in zip(keys, beats):
        pos = [r[1].find(ph) for ph in re.findall(r'"([^"]+)"', r[2]) if ph in r[1]]
        if pos != sorted(pos):
            disorder.append(k)
    check("plan: anchors come in the order the voice says them, in every beat", disorder, [])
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
    whole = total * 60 / WPM + 6 * len(asks) - 2 + 5 + 0.35 * len(keys) + 3  # rings (try_ask's is 4 s), the slip's 5 s ring, pads, closing hold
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
    plan_text(7000, 12500)      # brief 7000-9500; versions 2 and 3 are longer after the reviews (owner: long is fine)
    log.info(f"{N_CHECKS} checks, {len(BAD)} failures, {time.time() - t_start:.1f} s")
    sys.exit(1 if BAD else 0)
