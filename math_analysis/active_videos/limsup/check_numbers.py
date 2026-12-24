"""The numbers, anchors, stops and length of the video on the upper and lower limit, checked exactly (fractions), beat by beat.

Run from anywhere (about 3 s, standard library only, writes no file):
    python -I math_analysis/active_videos/limsup/check_numbers.py
Prints one line per check and exits 1 if any check fails. Four parts:
  1. the mathematics: every number shown is computed here, `show()` registers the string a screen may carry;
  2. PLAN.md, last column: every item in backticks is one that `show()` registered for its beat, and the other way round;
  3. the Armenian narration: every number word is read by `spoken()` and compared with a computed list;
  4. PLAN.md against the narration: the same beats, all anchors in order in both languages, the stops and pauses, nothing that
     answers a stop before it, the big moves, the length at 710 characters a minute with every pause, hold and pad.

The exact bounds of the infinite tails are not taken from a finite window: each sequence is a list of groups (one residue class of n
each) that are monotone with a known limit, so the exact bound of a tail is the first term or the limit of a group.
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "ma_limsup.hy.json"
RATE = 710                                                  # characters a minute
PAUSE = {"up_ask": 6, "ceiling_ask": 8, "rise_ask": 7, "slip_ask": 7, "count_ask": 8, "task_ask": 10}
HOLD = {"curtain": 2, "largest": 2.5, "meet": 1.5, "task_answer": 1.5, "closing": 2}   # silence after the voice
PAD = 0.35                                                  # NarratedScene.PAD, after every beat
SHOWN = 24                                                  # terms on the plot
FAR = 200                                                   # window for the checks of monotony
fails, done, shown = [], [0], {}
sys.stdout.reconfigure(encoding="utf-8")                  # before the first check: the sequences are checked when they are defined


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    print(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def show(beat, item, ok=True):
    """The string may stand on the screen in this beat, and it is true."""
    shown.setdefault(beat, set()).add(item)
    check(beat, f"screen: {item}", bool(ok))


# ---- sequences as groups: (period, residues, limit); inside a group the terms are monotone
class Seq:
    def __init__(self, name, f, period, groups):
        self.name, self.f, self.period, self.groups = name, f, period, groups
        for residues, limit in groups:
            t = [f(n) for n in range(1, FAR) if n % period in residues]
            up, down = all(a <= b for a, b in zip(t, t[1:])), all(a >= b for a, b in zip(t, t[1:]))
            near = abs(t[-1] - limit) <= F(3, FAR)
            side = all(v <= limit for v in t) if up else all(v >= limit for v in t)
            check("sequences", f"{name}, n mod {period} in {residues}: monotone, on one side of its limit {limit} and close to it",
                  (up or down) and near and side)
        check("sequences", f"{name}: every number belongs to one group", sorted(r for g, _ in groups for r in g) == list(range(period)))

    def first(self, n, residues):
        return next(self.f(k) for k in range(n, n + self.period + 1) if k % self.period in residues)

    def sup(self, n):
        """Exact upper bound of x_n, x_{n+1}, ..."""
        return max(max(self.first(n, r), limit) for r, limit in self.groups)

    def inf(self, n):
        return min(min(self.first(n, r), limit) for r, limit in self.groups)

    def upper(self):
        return max(limit for _, limit in self.groups)

    def lower(self):
        return min(limit for _, limit in self.groups)


def sine(n):
    """sin(nπ/2)"""
    return (0, 1, 0, -1)[n % 4]


A = Seq("(-1)ⁿ(1 + 1/n)", lambda n: (-1) ** n * (1 + F(1, n)), 2, [((0,), 1), ((1,), -1)])
B = Seq("1 - 1/n", lambda n: 1 - F(1, n), 1, [((0,), 1)])
C = Seq("(-1)ⁿ/n", lambda n: F((-1) ** n, n), 2, [((0,), 0), ((1,), 0)])
D = Seq("sin(nπ/2)(1 - 1/n) + 1/n", lambda n: sine(n) * (1 - F(1, n)) + F(1, n), 4, [((1,), 1), ((0, 2), 0), ((3,), -1)])
ALL = (A, B, C, D)
x = A.f


def general():
    for s in ALL:
        ns = range(1, 120)
        check("general", f"{s.name}: the tail bounds agree with a window of {FAR} terms up to 3/{FAR}", all(
            0 <= s.sup(n) - max(s.f(k) for k in range(n, n + FAR)) <= F(3, FAR)
            and 0 <= min(s.f(k) for k in range(n, n + FAR)) - s.inf(n) <= F(3, FAR) for n in ns))
        check("general", f"{s.name}: the ceiling never rises, the floor never falls, the terms are between them", all(
            s.sup(n + 1) <= s.sup(n) and s.inf(n + 1) >= s.inf(n) and s.inf(n) <= s.f(n) <= s.sup(n) for n in ns))
        check("general", f"{s.name}: the ceiling tends to the largest partial limit from above, the floor to the smallest from below", all(
            0 <= s.sup(n) - s.upper() <= F(2, n) and 0 <= s.lower() - s.inf(n) <= F(2, n) for n in range(1, FAR)))


def first_part():
    show("hook", "lim x_n = ?")
    show("up_ask", "x_n = (-1)ⁿ(1 + 1/n)", all(abs(x(n)) == 1 + F(1, n) and (x(n) > 0) == (n % 2 == 0) for n in range(1, 99)))
    six = ["-2", "3/2", "-4/3", "5/4", "-6/5", "7/6"]
    for beat in ("up_ask", "ceiling_ask"):
        for n, item in enumerate(six, 1):
            show(beat, item, x(n) == F(item))
    show("up_ask", "1")
    check("up_ask", "option a is the largest term, option b the limit, and in option c all upper terms are above 1",
          A.sup(1) == F(3, 2) and A.upper() == 1 and all(x(n) > 1 for n in range(2, FAR, 2)))
    show("up_answer", "x_2 = 3/2", x(2) == F(3, 2))
    check("up_answer", "3/2 is reached only once", [n for n in range(1, FAR) if x(n) >= F(3, 2)] == [2])
    show("up_answer", "x_n - 1 = 1/n, n = 2, 4, 6, ...", all(x(n) - 1 == F(1, n) for n in range(2, FAR, 2)))
    show("up_answer", "1/n → 0")
    show("partial", "x_2, x_4, x_6, ...")
    show("partial", "n_1 < n_2 < n_3 < ...")
    show("partial", "x_{2k} → 1", A.groups[0][1] == 1)
    show("partial", "x_{2k-1} → -1", A.groups[1][1] == -1)
    show("partial", "lim sup x_n = 1", A.upper() == 1)
    show("partial", "lim inf x_n = -1", A.lower() == -1)

    show("ceiling", "y_5 = 7/6", A.sup(5) == F(7, 6) == x(6))
    show("ceiling", "y_n = sup{x_n, x_{n+1}, ...}")
    show("ceiling_ask", "y_5 = 7/6", A.sup(5) == F(7, 6))
    for n, item in enumerate(("3/2", "3/2", "5/4", "5/4"), 1):
        show("ceiling_answer", f"y_{n} = {item}", A.sup(n) == F(item))
    show("ceiling_answer", "-2", x(1) == -2)
    check("ceiling_answer", "the uncovered term nearest to the curtain is never the ceiling for n = 1 and n = 3", x(1) < A.sup(1) and x(3) < A.sup(3))

    show("curtain", "z_n = inf{x_n, x_{n+1}, ...}")
    n_end, tops, bottoms = 17, [], []
    for n in range(1, n_end + 1):
        tops += [A.sup(n)] if A.sup(n) not in tops else []
        bottoms += [A.inf(n)] if A.inf(n) not in bottoms else []
    for n, item in ((1, "3/2"), (2, "3/2"), (3, "5/4")):
        show("curtain", f"y_{n} = {item}", A.sup(n) == F(item))
    for n, item in ((1, "-2"), (2, "-4/3"), (3, "-4/3")):
        show("curtain", f"z_{n} = {item}", A.inf(n) == F(item))
    check("curtain", "at the end of the run the room is still open: y_17 = 19/18, z_17 = -18/17",
          (A.sup(n_end), A.inf(n_end)) == (F(19, 18), F(-18, 17)) == (tops[-1], bottoms[-1]))
    check("curtain", "covering an odd number raises only the floor, an even one lowers only the ceiling; 16 numbers, 8 and 8", all(
        (A.inf(n + 1) > A.inf(n), A.sup(n + 1) < A.sup(n)) == (n % 2 == 1, n % 2 == 0) for n in range(1, FAR))
        and len(tops) == len(bottoms) == 9)
    check("curtain", "both lines lie on a drawn term all the time", all(
        A.sup(n) in [x(k) for k in range(n, SHOWN + 1)] and A.inf(n) in [x(k) for k in range(n, SHOWN + 1)] for n in range(1, n_end + 1)))

    show("rise_ask", "x_n = 1 - 1/n")
    show("rise_ask", "y_n = sup{x_n, x_{n+1}, ...}")
    for n, item in enumerate(("0", "1/2", "2/3", "3/4"), 1):
        show("rise_ask", item, B.f(n) == F(item))
    for n in (1, 2):
        show("rise_answer", f"y_{n} = 1", B.sup(n) == 1)
    show("rise_answer", "x_n = 1 - 1/n < 1", all(B.f(n) < 1 for n in range(1, FAR)))
    show("rise_answer", "0,9", B.f(10) == F(9, 10))
    show("rise_answer", "x_11 = 10/11 > 0,9", B.f(11) == F(10, 11) > F(9, 10))
    show("rise_answer", "{x_{n+1}, x_{n+2}, ...} ⊂ {x_n, x_{n+1}, ...}")
    show("rise_answer", "y_{n+1} ≤ y_n", all(s.sup(n + 1) <= s.sup(n) for s in ALL for n in range(1, 99)))
    show("rise_answer", "z_{n+1} ≥ z_n", all(s.inf(n + 1) >= s.inf(n) for s in ALL for n in range(1, 99)))
    check("rise_answer", "the trial ceiling at 0,9 fails exactly from number 11 on", [B.f(n) > F(9, 10) for n in range(1, 25)] == [False] * 10 + [True] * 14)


def second_part():
    show("limit", "m ≤ x_n ≤ M", all(A.inf(1) <= x(n) <= A.sup(1) for n in range(1, FAR)))
    show("limit", "y_{n+1} ≤ y_n")
    show("limit", "y_n ≥ z_n ≥ z_1", all(s.sup(n) >= s.inf(n) >= s.inf(1) for s in ALL for n in range(1, FAR)))
    show("limit", "0 < y_n - 1 ≤ 1/n", all(0 < A.sup(n) - 1 <= F(1, n) for n in range(1, FAR)))
    show("limit", "0 < -1 - z_n ≤ 1/n", all(0 < -1 - A.inf(n) <= F(1, n) for n in range(1, FAR)))
    show("limit", "y_n → 1")
    show("limit", "z_n → -1")
    show("limit", "y_n = +∞")

    above = lambda level: [n for n in range(1, FAR) if x(n) > level]
    for item in ("x_n = (-1)ⁿ(1 + 1/n)", "1", "1,1"):
        show("slip_ask", item)
    check("slip_ask", "only the second student is right: above 1 there are terms after every number, above 1,1 none after number 8",
          len(above(F(1))) == len(range(2, FAR, 2)) and max(above(F(11, 10))) == 8)
    show("slip_answer", "x_{2k} = 1 + 1/(2k) > 1", all(x(2 * k) == 1 + F(1, 2 * k) > 1 for k in range(1, 199)))
    show("slip_answer", "3/2", A.sup(1) == F(3, 2) == x(2))
    show("slip_answer", "1", A.upper() == 1 < A.sup(1))
    show("slip_answer", "∀ε > 0 ∃N(ε) ∀n > N(ε): x_n < 1 + ε", all(x(n) < 1 + F(1, q) for q in range(1, 40) for n in range(q + 1, q + 60)))
    show("slip_answer", "n > N ≥ 1/ε", all(F(1, n) < F(1, q) for q in range(1, 40) for n in range(q + 1, q + 60)))
    for q in (4, 7):
        show("slip_answer", f"ε = 1/{q}, N = {q}", all(x(n) < 1 + F(1, q) for n in range(q + 1, FAR)))
    check("slip_answer", "for ε = 1/7 the old N = 4 fails at exactly one term, number 6", [n for n in above(1 + F(1, 7)) if n > 4] == [6])
    check("slip_answer", "for ε = 1/10 the number N = 10 is needed for the strict inequality with N ≥ 1/ε: x_10 is not less than 1,1", x(10) == F(11, 10))

    for item in ("x_n = (-1)ⁿ(1 + 1/n)", "ε = 1/10"):
        show("count_ask", item)
    show("count_ask", "1 + ε = 1,1", 1 + F(1, 10) == F(11, 10))
    show("count_answer", "1/n > 1/10, n < 10", [n for n in range(1, FAR) if F(1, n) > F(1, 10)] == list(range(1, 10)))
    show("count_answer", "n = 2, 4, 6, 8", above(F(11, 10)) == [2, 4, 6, 8])
    show("count_answer", "x_10 = 1,1", x(10) == F(11, 10))
    show("count_answer", "1 - ε = 0,9", 1 - F(1, 10) == F(9, 10))
    check("count_answer", "above 0,9 are exactly the even numbers", above(F(9, 10)) == list(range(2, FAR, 2)))
    check("count_answer", "the strip from 0,85 to 1,55 holds the even terms and no odd one",
          all(F(85, 100) < x(n) < F(155, 100) for n in range(2, 99, 2)) and all(x(n) < F(85, 100) for n in range(1, 99, 2)))

    show("largest", "y_n → c")
    eps_set = [F(1, q) for q in (2, 5, 10, 20)]
    show("largest", "x_n ≤ y_n < c + ε, n > N(ε)", all(
        s.f(n) <= s.sup(n) < s.upper() + e for s in ALL for e in eps_set for n in range(int(2 / e) + 1, FAR)))
    show("largest", "y_n ≥ c > c - ε", all(s.sup(n) >= s.upper() for s in ALL for n in range(1, FAR)))
    show("largest", "x_k > c - ε, k ≥ n", all(
        any(s.f(k) > s.upper() - e for k in range(n, n + 60)) for s in ALL for e in eps_set for n in range(1, FAR)))
    show("largest", "c - ε < x_n < c + ε", all(
        any(s.upper() - e < s.f(k) < s.upper() + e for k in range(n, n + 60)) for s in ALL for e in eps_set for n in range(1, FAR)))
    show("largest", "d > c")
    show("largest", "(c + d)/2", all(
        not [n for n in range(200, 400) if s.f(n) > s.upper() + F(1, q)] for s in ALL for q in (2, 5, 20)))
    show("largest", "inf{x_n, ...} = -sup{-x_n, ...}", all(
        min(s.f(k) for k in range(n, n + 60)) == -max(-s.f(k) for k in range(n, n + 60)) for s in ALL for n in range(1, 40)))

    show("meet", "x_n = (-1)ⁿ/n")
    show("meet", "z_n ≤ x_n ≤ y_n", all(C.inf(n) <= C.f(n) <= C.sup(n) for n in range(1, FAR)))
    check("meet", "ceiling and floor of (-1)ⁿ/n are within 1/n of 0",
          all(0 < C.sup(n) <= F(1, n) and 0 < -C.inf(n) <= F(1, n) for n in range(1, FAR)))
    show("meet", "y_n → a, z_n → a ⇒ x_n → a")
    show("meet", "x_n → a ⇒ x_{n_k} → a")
    show("meet", "lim x_n = a ⇔ lim sup x_n = lim inf x_n = a", [s.upper() == s.lower() for s in ALL] == [False, True, True, False])


def last_part():
    first = "1; 1/2; -1/3; 1/4; 1; 1/6; -5/7; 1/8"
    show("task_ask", first, [D.f(n) for n in range(1, 9)] == [F(v) for v in first.split("; ")])
    show("task_ask", "x_n = 1, n = 1, 5, 9, ...", all(D.f(n) == 1 for n in range(1, FAR, 4)))
    show("task_ask", "x_n = 1/n, n = 2, 4, 6, ...", all(D.f(n) == F(1, n) for n in range(2, FAR, 2)))
    show("task_ask", "x_n = -1 + 2/n, n = 3, 7, 11, ...", all(D.f(n) == -1 + F(2, n) for n in range(3, FAR, 4)))
    show("task_answer", "lim sup x_n = 1", D.upper() == 1)
    show("task_answer", "lim inf x_n = -1", D.lower() == -1)
    for item in ("1", "0", "-1"):
        show("task_answer", item, F(item) in [limit for _, limit in D.groups])
    check("task_answer", "ceiling 1 and floor -1 for every n", all((D.sup(n), D.inf(n)) == (1, -1) for n in range(1, FAR)))
    show("task_answer", "-1 + 2/n > -1", all(D.f(n) > -1 for n in range(1, FAR)))
    show("task_answer", "-1 + 2/n → -1")
    show("task_answer", "-5/7", min(D.f(n) for n in range(1, 9)) == F(-5, 7))
    show("task_answer", "x_11 = -9/11 < -5/7", D.f(11) == F(-9, 11) < F(-5, 7))

    for item in ("lim sup x_n = lim y_n", "lim inf x_n = lim z_n", "L = lim sup x_n", "x_n > L + ε", "x_n > L - ε", "ε > 0",
                 "lim x_n = a ⇔ lim sup x_n = lim inf x_n = a"):
        show("takeaway", item)
    for s in ALL:
        L, eps = s.upper(), F(1, 20)
        count = lambda level, a, b: sum(s.f(n) > level for n in range(a, b))
        check("takeaway", f"{s.name}: above L + 1/20 nothing after number 20, above L - 1/20 at least 20 terms in each further hundred",
              count(L + eps, 21, FAR) == 0 and all(count(L - eps, k, k + 100) >= 20 for k in (21, 121, 221)))

    u, v = (lambda n: (-1) ** n), (lambda n: -(-1) ** n)
    show("closing", "u_n = (-1)ⁿ")
    show("closing", "v_n = -(-1)ⁿ")
    show("closing", "lim sup u_n = 1", max(u(5), u(6)) == 1)
    show("closing", "lim sup v_n = 1", max(v(5), v(6)) == 1)
    show("closing", "lim sup (a_n + b_n) ? lim sup a_n + lim sup b_n")


# ---- the numbers in the voice
WORDS = {"երեք երկրորդ": F(3, 2), "չորս երրորդ": F(4, 3), "հինգ քառորդ": F(5, 4), "յոթ վեցերորդ": F(7, 6), "մեկ երկրորդ": F(1, 2),
         "երկու երրորդ": F(2, 3), "երեք քառորդ": F(3, 4), "մեկ տասներորդ": F(1, 10), "հինգ յոթերորդ": F(5, 7),
         "մեկ ամբողջ մեկ տասնորդական": F(11, 10), "զրո ամբողջ ինը տասնորդական": F(9, 10), "զրո": F(0), "մեկ": F(1), "երկու": F(2),
         "երեք": F(3), "չորս": F(4), "առաջին": F(1), "երկրորդ": F(2), "երրորդ": F(3), "չորրորդ": F(4), "հինգերորդ": F(5), "վեցերորդ": F(6),
         "ութերորդ": F(8), "իններորդ": F(9), "տասներորդ": F(10)}
ENDING = r"(?:սը|սն|սի|սից|ը|ն|ի|ին|ով|ից|յից|յին|յի|յում)?"
READ = re.compile(r"(?<!\w)(մինուս )?(" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")" + ENDING + r"(?!\w)")
NUMBERISH = re.compile(r"(?<!\w)(?:զրո|մեկ|երկու|երեք|երրորդ|չորս|չորրորդ|հինգ|վեց|յոթ|ութ|ինը|իննե|տաս|քսան|երեսուն|հարյուր|հազար|կես|"
                       r"քառորդ|կրկնակի|առաջին)\w*")
NOT_A_NUMBER = {"մեկնաբանություններում"}                    # "in the comments"


def spoken(text):
    """The numbers of a text in the order they are said, with their sign; a number word that is not read raises."""
    t = text.lower().replace("՞", "").replace("՛", "")
    left = [w for w in NUMBERISH.findall(READ.sub(" ", t)) if w not in NOT_A_NUMBER]
    if left:
        raise ValueError(f"number words not read: {left}")
    return [-WORDS[m.group(2)] if m.group(1) else WORDS[m.group(2)] for m in READ.finditer(t)]


def voice(text):
    four = [n for n in range(1, FAR) if x(n) > F(11, 10)]
    want = {
        "hook": [],
        "up_ask": [1, 1, 1, x(1), x(2), x(3), x(4), 1, A.sup(1), 2, A.upper(), 3, 1],   # 1 + 1/n; first terms; options one to three
        "up_answer": [A.upper(), 1, 1, 1, 0, x(2), 1],                                 # 1; > 1; from 1 by 1/n; to 0; 3/2 once
        "partial": [A.upper(), A.lower()],
        "ceiling": [1, 4, A.sup(5)],                                                  # the first four terms; 7/6
        "ceiling_ask": [1, 2, 3, 4],
        "ceiling_answer": [A.sup(1), A.sup(2), A.sup(3), A.sup(4)],
        "curtain": [],
        "rise_ask": [1, 1, B.f(1), B.f(2), B.f(3), B.f(4), 1],                          # 1 - 1/n; terms; the first term
        "rise_answer": [2, B.sup(1), B.f(1), B.f(2), 1, 1, 1],                          # both; at 1; 0, 1/2; the first; < 1; to 1
        "limit": [1, A.upper(), A.lower()],                                           # the first example
        "slip_ask": [2, 1, 1, 2, F(11, 10), 1, 2, 2, 1],                                # two; the first: 1; the second: 1,1; who, not one
        "slip_answer": [2, 1, A.sup(1), A.upper(), 1],
        "count_ask": [2, F(1, 10), F(11, 10)],
        "count_answer": [len(four), *four, 10, F(9, 10)],
        "largest": [2],                                                               # these two lines
        "meet": [-1, 0],
        "task_ask": [3, 1, 5, 9, D.f(1), 1, -1, 2],                                     # three groups; numbers 1, 5, 9; 1; 1/n; -1 + 2/n
        "task_answer": [1, 0, -1, D.upper(), D.lower(), D.inf(1), 3],                   # partial limits; upper, lower; floor; third group
        "takeaway": [2],
        "closing": [-1, 2, 1, 2],                                                     # (-1)^n; both; 1; two sequences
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
    rows = table("beats:ma_limsup", 4)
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
        last = set(re.findall(r"`([^`]+)`", numbers))
        for item in re.findall(r"`([^`]+)`", numbers):
            items += 1
            if item not in shown.get(key, ()):
                check(key, f"PLAN.md shows {item}, which is not computed here", False)
        unused = shown.get(key, set()) - last
        if unused:
            check(key, f"computed but not in PLAN.md: {sorted(unused)}", False)
    print(f"     {pairs} anchor pairs and {items} items of the last column compared")
    return {k: r for k, r in zip(keys, rows)}


def seconds(s):
    return len(s) / RATE * 60


def stops_and_length(text, plan):
    rows = {r[1].strip("`"): (int(r[2]), int(r[3])) for r in table("stops:ma_limsup", 7)}
    check("stops", f"the {len(rows)} stops of PLAN.md are the beats with a pause, at least four", {k: v[1] for k, v in rows.items()} == PAUSE and len(rows) >= 4)
    t = last = 0
    for key, s in text.items():
        gap = t + seconds(s) - last                         # the ring starts after the last syllable
        t += seconds(s) + PAD
        if key in PAUSE:
            check(key, f"stop {gap:.0f} s after the last one (PLAN.md: {rows.get(key, (0,))[0]}), at most 150",
                  gap <= 150 and abs(gap - rows.get(key, (0,))[0]) < 1)
            check(key, "the voice asks to pause in its last sentence", s.rstrip("։").split("։")[-1].strip().startswith("Դադար տվեք"))
            step = plan[key][2].split("<br>")[-1]
            check(key, f"the sign comes with the words, the ring after the voice, {PAUSE[key]} s", "[Դադար տվեք] the pause sign" in step
                  and re.search(rf"after the voice the ring, {PAUSE[key]} s", step))
            t += PAUSE[key]
            last = t
        elif "Դադար տվեք" in s:
            check(key, "asks to pause but has no pause", False)
        t += HOLD.get(key, 0)
    for key, s in HOLD.items():
        word = f"{s:g}".replace(".", ",")
        check(key, f"the hold of {word} s stands in PLAN.md", f"{word} s of silence" in plan[key][2])
    size, quiet = sum(map(len, text.values())), sum(PAUSE.values()) + sum(HOLD.values())
    line = (f"{len(text)} beats, {size} characters, {int(t // 60)}:{int(t % 60):02d} with {quiet:g} s of pauses and holds and "
            f"{PAD * len(text):.1f} s after the beats")
    check("length", line, 420 <= t <= 540)
    check("length", "PLAN.md says the same", line in " ".join(PLAN.read_text(encoding="utf-8").split()))


# (stop, words that would give its answer away in any earlier beat or in the question itself, except the options)
GIVEN_AWAY = [
    ("up_ask", ["ձգտում", "մասնակի", "վերին սահման"]),                       # tends to, partial, upper limit
    ("ceiling_ask", ["հինգ քառորդ և", "աստիճան"]),
    ("rise_ask", ["չի բարձրանում", "չի հպվում", "կարող է անդամ"]),
    ("slip_ask", ["էպսիլոն", "վերին եզր չլինել", "տասներորդը"]),
    ("count_ask", ["ութերորդ", "վերջավոր քանակ"]),
    ("task_ask", ["մինուս մեկից մեծ", "երեք մասնակի", "մասնակի սահմանները մեկ"]),
]


def nothing_given_away(text):
    keys = list(text)
    for stop, words in GIVEN_AWAY:
        before = " ".join(text[k].lower() for k in keys[:keys.index(stop) + 1])
        check(stop, "its answer is not said before the pause", not [w for w in words if w in before])
    tail = text["closing"]
    rest = " ".join(text[k] for k in keys[:-1])
    check("closing", "no other beat speaks of a sum of sequences, the closing beat gives no answer",
          "գումարի " not in rest and spoken(tail) == [-1, 2, 1, 2] and tail.count("՞") == 1 and tail.rstrip("։").split("։")[-1].count("՞") == 1)


# (beat, the move starts at this phrase, it must be over at this one (None: the end of the beat with its hold), seconds it needs)
MOVES = [
    ("hook", "Այս հաջորդականությունը", "Կարծես նրա", 6 * 0.9),               # six jumps
    ("up_answer", "Մեկին։", "ձգտում է զրոյի", 5.0),                          # 18 more dots
    ("ceiling", "Առաստաղն իջեցնենք", "Այն կանգ", 2.0),
    ("ceiling_answer", "Երեք երկրորդ, նորից", "Առաստաղը բոլոր", 4 * 1.0),
    ("curtain", "Ներքևից էլ", "Եվ վարագույրը", 3.0),                          # the floor comes up
    ("curtain", "Ծածկվում է կենտ", "Ծածկվում է զույգ", 2.4),                  # slowly: the term, then the floor
    ("curtain", "Ծածկվում է զույգ", "Անցյալը ջնջվում", 2.4),
    ("curtain", "Անցյալը ջնջվում", None, 5.0 + 1.5),                          # fourteen terms in one even run, then stillness
    ("rise_answer", "ավելի ցածր առաստաղից", "Այս առաստաղին", 3.0),             # down to 0,9 and back
    ("rise_answer", "Վարագույրը շարժելիս", "Ուրեմն ցանկացած", 3.0),
    ("slip_answer", "Որքան էլ հեռու", "Ուրեմն վերին սահմանը", 4.0),
    ("slip_answer", "ցանկացած դրական էպսիլոն", None, 6.5),                    # ε = 1/4 with N = 4, then ε = 1/7: 4 fails, 7 works
    ("count_answer", "Չորս անդամ", "Տասներորդը ճիշտ", 4 * 0.8),
    ("largest", "Ինչ-որ համարից հետո", "Իսկ ցե հանած", 5.0),
    ("largest", "Ուրեմն անվերջ թվով", "Այսինքն՝ ցե-ն", 3.0),
    ("meet", "Առաստաղն ու հատակը", "Եվ հակառակը", 5.0),
    ("task_answer", "Հատակը հենց սկզբից", "Ուրեմն հատակը", 5.0),
]


def moves(text):
    for beat, a, b, need in MOVES:
        s = text[beat]
        i, j = s.find(a), s.find(b) if b else len(s)
        have = seconds(s[i:j]) + (0 if b else HOLD.get(beat, 0) + PAD)
        check(beat, f"about {have:.1f} s for a move that needs {need:.1f} s", 0 <= i < j and have >= need)


def main():
    t0 = time.time()
    text = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    check("voice", "no Latin letter and no digit in the narration", not re.search(r"[A-Za-z0-9]", "".join(text.values())))
    general()
    first_part()
    second_part()
    last_part()
    voice(text)
    plan = plan_against_voice(text)
    stops_and_length(text, plan)
    nothing_given_away(text)
    moves(text)
    print(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    for beat, what in fails:
        print(f"  failed: [{beat}] {what}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
