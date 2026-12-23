"""The numbers of the uniform continuity video (ma_uniform), checked exactly (sympy), and the script against itself.

Run from anywhere (about 3 s; needs sympy, so the system Python, not the manim environment); prints, writes no file:
    python -I math_analysis/active_videos/uniform/check_numbers.py
Exits 1 if any check fails.

What it checks:
1. the mathematics: the largest delta at a point, no common delta on (0, 1], one delta on [1/10, 1], the root, x^2 on three sets;
2. every item in backticks in the last column of the beats table of PLAN.md (computed, nothing is taken from a list);
3. the numbers the voice says as results (SPOKEN: phrase, value, and the phrase must stand in the Armenian beat);
4. PLAN.md against the narration: the same beats, every anchor in both languages in the right order, no Latin letters or digits;
5. the stops: at least four, no gap above 150 s, the times in the table of the stops are the computed ones; the length.
"""
import json
import logging
import re
import sys
import time
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PLAN = HERE / "PLAN.md"
NARRATION = ROOT / "animations" / "narration" / "ma_uniform.hy.json"
SPEED = 710                                                      # Armenian characters a minute
CLOSING_HOLD = 3                                                 # seconds of silence after the last word
R = sp.Rational
EPS = R(1, 2)
n = sp.Symbol("n", positive=True, integer=True)
x, e, d, u, v = sp.symbols("x e d u v", positive=True)
log = logging.getLogger("check_numbers")
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def own_delta(p, eps=EPS):
    """F2: the largest delta that suits the point p for 1/x on (0, 1]."""
    return eps * p**2 / (1 + eps * p)


def edge(f, p, delta, lo, hi):
    """The largest difference between f(p) and the values at the two sides of the window within [lo, hi]; f is monotone."""
    return max(abs(f(q) - f(p)) for q in (max(lo, p - delta), min(hi, p + delta)))


def suits(f, p, delta, lo, hi, eps=EPS):
    """Does delta suit the point p? The window is open: at its sides a difference of exactly eps is allowed, at an end of the
    domain strictly inside the window it is not."""
    good = True
    for side, end in ((p - delta, lo), (p + delta, hi)):
        inside = side < end if end == lo else side > end
        g = abs(f(end if inside else side) - f(p))
        good &= bool(g < eps) if inside else bool(g <= eps)
    return good


def inv(p):
    return 1 / p


def mathematics():
    check("own_delta", "F2 solves 1/(x' - delta) = 1/x' + eps", sp.simplify(sp.solve(sp.Eq(1 / (x - d), 1 / x + e), d)[0]
                                                                         - own_delta(x, e)) == 0)
    check("own_delta", "both sides fit: delta/(x'(x' - delta)) is exactly eps for this delta",
          sp.simplify(own_delta(x, e) / (x * (x - own_delta(x, e))) - e) == 0)
    points = (R(1), R(1, 2), R(1, 10), R(1, 100))
    check("own_delta", "the own deltas at 1, 1/2, 1/10, 1/100 are 1/3, 1/10, 1/210, 1/20100",
          [own_delta(p) for p in points] == [R(1, 3), R(1, 10), R(1, 210), R(1, 20100)])
    check("own_delta", "the left side is the worse one: to the right by the same delta the value changes by less than eps",
          all(1 / p - 1 / (p + own_delta(p)) < EPS for p in points))
    check("one_answer", "F2 grows with x' and tends to 0 at 0, so no positive delta suits all points of (0, 1]",
          sp.simplify(sp.diff(own_delta(x, e), x) - e * x * (2 + e * x) / (1 + e * x) ** 2) == 0
          and sp.limit(own_delta(x, e), x, 0) == 0)
    check("hook", "delta = 0,1: the frame is blue for x' from 0,90 to 0,50 and red from 0,49 to 0,35",
          all(suits(inv, R(k, 100), R(1, 10), R(0), R(1)) == (k >= 50) for k in range(35, 91)))
    check("hook", "the narrower window 0,045 suits 0,35; in `game` 0,15 suits 0,7",
          suits(inv, R(35, 100), R(45, 1000), R(0), R(1)) and suits(inv, R(7, 10), R(15, 100), R(0), R(1)))
    check("hook", "at 0,35 the left edge of the window reaches the height 4", 1 / (R(35, 100) - R(1, 10)) == 4)
    check("hook", "the window stays inside (0, 1]", R(9, 10) + R(1, 10) <= 1 and R(35, 100) - R(1, 10) > 0)
    first = next(k for k in range(1, 99) if R(1, k * (k + 1)) < R(1, 100))
    check("pair_ask", "the first neighbours 1/n, 1/(n+1) closer than 1/100 have n = 10", first == 10)
    check("pair_answer", "for delta = 0,005 and 0,001 the first such n are 14 and 32", [next(
        k for k in range(1, 99) if R(1, k * (k + 1)) < t) for t in (R(5, 1000), R(1, 1000))] == [14, 32])
    check("pair_answer", "the distance 1/(n(n + 1)) tends to 0", sp.limit(1 / (n * (n + 1)), n, sp.oo) == 0)
    check("order_answer", "f(x) = x: delta fixed, eps = delta/2, the pair at 3 delta/4 is close enough but too far in value",
          sp.simplify(d - R(3, 4) * d).is_positive and sp.simplify(R(3, 4) * d - d / 2).is_positive)

    # [1/10, 1]: for a fixed gap g the difference g/(x(x + g)) is largest at the left end
    g = sp.Symbol("g", positive=True)
    gap = 1 / x - 1 / (x + g)
    check("segment", "for a fixed distance the difference of 1/x is largest at the left end",
          sp.simplify(sp.diff(gap, x) + g * (2 * x + g) / (x**2 * (x + g) ** 2)) == 0)
    worst = gap.subs({x: R(1, 10), g: R(1, 210)})
    check("segment", f"1/210 suits all pairs of [1/10, 1]: the largest difference is {worst} < 1/2", worst == R(5, 11) and worst < EPS)
    check("segment", "note for the build: on the segment alone 1/190 would do", gap.subs({x: R(1, 10), g: R(1, 190)}) == EPS)
    check("segment", "the window of 1/210 stays blue on the way from 1 to 1/10",
          all(suits(inv, R(k, 200), R(1, 210), R(1, 10), R(1)) for k in range(20, 201)))
    check("segment", "F9: on [1/10, 1] the product x' x'' is at least 1/100, so the difference is at most 100 times the distance",
          1 / (R(1, 10) * R(1, 10)) == 100)

    check("slip_answer", "F8: with x'' = u^2, x' = v^2, u >= v: (u^2 - v^2) - (u - v)^2 = 2v(u - v) >= 0",
          sp.expand((u**2 - v**2) - (u - v) ** 2 - 2 * v * (u - v)) == 0)
    root = [edge(sp.sqrt, R(k, 40), R(1, 4), R(0), R(1)) for k in range(41)]
    check("slip_answer", "delta = 1/4: the window stays blue on [0, 1]; the difference is 0,5 exactly at 0 and 1/4",
          all(suits(sp.sqrt, R(k, 40), R(1, 4), R(0), R(1)) for k in range(41)) and [k for k, q in enumerate(root) if q == EPS] == [0, 10])
    check("slip_ask", "the pair 0, 1/3: closer than 1/2 (not closer than 1/4), values more than 1/2 apart, so it rules out 1/2 only",
          R(1, 4) < R(1, 3) < R(1, 2) and sp.sqrt(R(1, 3)) > EPS and not suits(sp.sqrt, R(0), R(1, 2), R(0), R(1)))
    check("slip_answer", "the example of the review: delta = 1 at 1/4 fails although the difference at the end 1 is exactly 1/2",
          not suits(sp.sqrt, R(1, 4), R(1), R(0), R(1)))

    check("task_answer", "F9: on [0, 10] the sum of two points is at most 20, so delta = eps/20 suits", 10 + 10 == 20)
    check("task_answer", "x^2 on [0, 10], eps = 1/2, delta = 1/40: difference at most 1/2 everywhere",
          all(edge(lambda t: t**2, R(k, 40), R(1, 40), R(0), R(10)) <= EPS for k in range(401)))
    check("task_answer", "the bad pairs n, n + 1/n come together, their squares never closer than 2",
          sp.limit(1 / n, n, sp.oo) == 0 and all((k + R(1, k)) ** 2 - k * k > 2 for k in range(1, 200)))
    check("task_ask", "the wrong pairs n, n + 1 keep the distance 1", sp.simplify((n + 1) - n) == 1)
    a, b = 2 * sp.pi * n, 2 * sp.pi * n + sp.pi / 2
    check("closing", "sin(x^2), never shown: the points come together, the values are 0 and 1",
          sp.limit(sp.sqrt(b) - sp.sqrt(a), n, sp.oo) == 0 and sp.sin(a) == 0 and sp.simplify(sp.sin(b)) == 1)


def number(s):
    """'1/(2/3)', '0,14', '1/(n(n+1))', 'sqrt(1/4)' as an exact sympy expression."""
    s = re.sub(r"(\d+),(\d+)", r"Rational('\1.\2')", s.replace("^", "**").strip())
    s = re.sub(r"(?<![A-Za-z'.\d])(\d+)(?![\d.'])", r"Integer(\1)", s)
    s = re.sub(r"\bn\(", "n*(", s)
    return sp.sympify(s, locals={"n": n})


def relation(item):
    """Is 'a = b', 'a < b', 'a > b' or 'a ≈ b' true? With n in it: for all n (= exactly, < and > for n = 1 ... 199)."""
    left, sign, right = re.fullmatch(r"(.+?) (=|<|>|≈) (.+)", item).groups()
    a, b = number(left), number(right)
    if sign == "=":
        return sp.simplify(a - b) == 0
    if sign == "≈":
        digits = len(right.split(",")[1])
        return bool(abs(a - b) <= R(1, 2) / 10**digits)
    values = [(a.subs(n, k), b.subs(n, k)) for k in (range(1, 200) if n in (a - b).free_symbols else (1,))]
    return all(p < q if sign == "<" else p > q for p, q in values)


def plan_beats():
    """(key, English narration, on screen, numbers) of every row of the beats table."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip() for q in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def shown(beats):
    count = 0
    for beat, _, _, numbers in beats:
        items = re.findall(r"`([^`]+)`", numbers)
        if not items and numbers != "none new":
            check(beat, "the last column holds formulas or 'none new'", False)
        for item in items:
            count += 1
            check(beat, f"shown: {item}", relation(item))
    log.info(f"computed {count} relations of the last column")


# (beat, words, what they mean, the same number computed)
SPOKEN = [
    ("game", "մեկ երկրորդ", R(1, 2), EPS),
    ("at_one", "Արժեքը մեկ է", 1, inv(R(1))),
    ("at_one", "երեք երկրորդ", R(3, 2), inv(R(1)) + EPS),
    ("at_one", "երկու երրորդ", R(2, 3), 1 / (inv(R(1)) + EPS)),
    ("at_one", "մեկ երրորդն", R(1, 3), own_delta(R(1))),
    ("own_delta", "զրո ամբողջ մեկ տասնորդական", R(1, 10), own_delta(R(1, 2))),
    ("own_delta", "մոտ հինգ հազարերորդական", R(5, 1000), sp.Rational(round(own_delta(R(1, 10)) * 1000), 1000)),
    ("one_answer", "մոտ մեկ քսանհազարերորդ", R(1, 20000), sp.Rational(1, round(1 / own_delta(R(1, 100)), -3))),
    ("pair_ask", "զրո ամբողջ մեկ հարյուրերորդական", R(1, 100), R(1, 100)),
    ("pair_answer", "տասը և տասնմեկ", (10, 11), (inv(R(1, 10)), inv(R(1, 11)))),
    ("pair_answer", "մեկ հարյուր տասներորդ", R(1, 110), R(1, 10) - R(1, 11)),
    ("pair_answer", "կտարբերվեն մեկով", 1, sp.simplify(inv(1 / (n + 1)) - inv(1 / n))),
    ("slip_answer", "Իսկ մեկ քառորդը հարմար է բոլոր զույգերին", R(1, 4), EPS**2),
    ("task_answer", "երկուսից ավելի մեծ չափով", 2, sp.limit((n + 1 / n) ** 2 - n**2, n, sp.oo)),
]

# (beat, from the start of this phrase, to the end of this one, least seconds the picture needs there)
MOVES = [
    ("hook", "Պատուհանը սահում է", "պատուհանը կարմրում է", 8.0),
    ("own_delta", "Իսկ մեկ տասներորդ կետում", "հինգ հազարերորդական", 5.0),
    ("one_answer", "Բայց այստեղ կետերն", "ձգտում է զրոյի", 6.0),
    ("pair_answer", "Որքան էլ փոքր", "տարբերվեն մեկով", 5.5),
    ("order_answer", "կտորը տեղափոխում ենք", "էպսիլոնից հետո", 3.0),
    ("segment", "Պատուհանը սահում է", "կանգ է առնում ծայրում", 3.5),
    ("gather", "ընտրում ենք ենթահաջորդականություն", "մի ցե կետի", 3.0),
    ("slip_answer", "Իսկ մեկ քառորդը", "բոլոր զույգերին", 3.2),
]


def voice(spoken):
    for beat, words, meaning, computed in SPOKEN:
        check(beat, f"said: «{words}» = {meaning}", words in spoken[beat] and meaning == computed)
    for beat, first, last, need in MOVES:
        t = spoken[beat]
        i = t.find(first)
        j = t.find(last, i)
        have = (j + len(last) - i) / SPEED * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s for a move that needs {need} s", have >= need)
    check("voice", "no Latin letters and no digits in the narration", not re.search(r"[A-Za-z0-9]", "".join(spoken.values())))


def anchors(beats, spoken):
    check("plan", f"the {len(beats)} beats of PLAN.md are the beats of the narration, in the same order",
          [b[0] for b in beats] == list(spoken))
    check("plan", "16 to 22 beats", 16 <= len(beats) <= 22)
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
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 100)


def clock(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def stops(beats, spoken):
    """Times of the stops from the texts and the thinking times named in the beats; compared with the table of the stops."""
    pause = {k: int(m.group(1)) for k, _, screen, _ in beats if (m := re.search(r"then (\d+) s of thinking time", screen))}
    table = {m[0]: m[1:] for m in re.findall(r"^\| \d \| `(\w+)` \| (\d+:\d\d) \| (\d+) s \|.*\| (\d+) s \|$",
                                             PLAN.read_text(encoding="utf-8"), re.M)}
    check("stops", f"{len(pause)} stops (at least four), the same ones in the table", len(pause) >= 4 and list(pause) == list(table))
    check("stops", "the pause prompt stands at the end of exactly these beats",
          [k for k, t in spoken.items() if re.search(r"Դադար տվեք և \w+։$", t)] == list(pause))
    now = last = 0.0
    for key, t in spoken.items():
        now += len(t) / SPEED * 60
        if key in pause:
            check("stops", f"{key} at {clock(now)}, {now - last:.0f} s after the stop before, {pause[key]} s to think",
                  now - last <= 150 and 5 <= pause[key] <= 8 and table[key] == (clock(now), f"{now - last:.0f}", str(pause[key])))
            now += pause[key]
            last = now
    now += CLOSING_HOLD
    size = sum(map(len, spoken.values()))
    log.info(f"narration: {len(spoken)} beats, {size} characters, {clock(size / SPEED * 60)} of voice at {SPEED} characters a "
             f"minute, {clock(now)} with {sum(pause.values())} s of thinking time and {CLOSING_HOLD} s of closing hold")
    check("length", "between 7 and 9 minutes with all pauses", 420 <= now <= 540)
    text = PLAN.read_text(encoding="utf-8")
    check("length", "PLAN.md names this length", f"{size} Armenian characters: {clock(size / SPEED * 60)} of voice" in text
          and f"**{clock(now)} with {sum(pause.values())} s of thinking time and {CLOSING_HOLD} s of closing hold**" in text)


def main():
    t0 = time.time()
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
    beats = plan_beats()
    spoken = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    mathematics()
    shown(beats)
    voice(spoken)
    anchors(beats, spoken)
    stops(beats, spoken)
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
