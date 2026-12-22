"""The numbers of the elimination video, checked exactly (sympy), beat by beat in the order of PLAN.md. Numbers spoken in
words are not read from the narration; they were compared with these by hand.

Run from anywhere (about 3 s; needs sympy, so the system Python, not the manim environment):
    python -I linear_algebra/elimination/check_numbers.py
Prints one line per check, logs to logs/check_numbers_elimination.log at the repo root, exits 1 if any check fails.

Besides the numbers it checks two promises of the picture: the point (or line) called common really stays on the turning
line or plane for every multiple c, and the scene's formulas for the four turns give exactly these rows at both ends.
And it compares PLAN.md with the narration: the same beats, and every anchor found in both languages in the right order.
"""
import json
import logging
import re
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
PLAN = Path(__file__).with_name("PLAN.md")
NARRATION = ROOT / "animations" / "narration" / "elimination.hy.json"
THINKING = 6 + 5 + 6                                     # seconds of silence in turn_ask, slip_ask, task_ask
R, V = sp.Rational, lambda *a: sp.Matrix(a)
c, x, y, z, a, s = sp.symbols("c x y z a s", real=True)
XYZ = (x, y, z)
log = logging.getLogger("check_numbers")
fails, done = [], [0]


def check(beat, what, ok):
    done[0] += 1
    if not ok:
        fails.append((beat, what))
    (log.info if ok else log.error)(f"{'ok  ' if ok else 'FAIL'} [{beat}] {what}")


def row(*q):
    """An equation as the row (coefficients ..., right side)."""
    return sp.Matrix([[sp.nsimplify(k) for k in q]])


def on(r, p):
    """Does the point p satisfy the row r (identically, if it holds a parameter)?"""
    return sp.simplify((r[0, :-1] * sp.Matrix(p))[0] - r[0, -1]) == 0


def same(r, q):
    return sp.simplify(r - q) == sp.zeros(*r.shape)


def text(r):
    """'2*x - y + z = 9' of a row, to compare with what a formula in the plan says."""
    lhs = sum(k * v for k, v in zip(r[0, :-1], XYZ))
    return sp.Eq(lhs, r[0, -1], evaluate=False)


def normal(r):
    return V(*r[0, :-1])


def common(r, q):
    """Direction of the line two planes share."""
    return normal(r).cross(normal(q))


def distance(r, q):
    """Distance between two parallel planes given with the same normal direction."""
    n = normal(r)
    k = sp.simplify(normal(q).dot(n) / n.dot(n))
    assert sp.simplify(normal(q) - k * n) == sp.zeros(3, 1), "planes are not parallel"
    return sp.simplify(sp.Abs(r[0, -1] - q[0, -1] / k) / sp.sqrt(n.dot(n)))


def comma(v, digits=2):
    return f"{float(v):.{digits}f}".replace(".", ",")


def two_lines():
    l1, l2, p = row(1, 1, 5), row(-1, 1, 1), (2, 3)
    check("two_lines", "2 + 3 = 5 and -2 + 3 = 1", 2 + 3 == 5 and -2 + 3 == 1 and on(l1, p) and on(l2, p))
    check("two_lines", "(2, 3) is the only common point", sp.Matrix([[1, 1], [-1, 1]]).det() != 0)

    new = l2 + c * l1
    check("turn_ask", "R2 + c R1 is (c - 1)x + (c + 1)y = 1 + 5c", same(new, row(c - 1, c + 1, 1 + 5 * c)))
    check("turn_ask", "option b: (0, 1) is the point of line 2 on the y axis", on(l2, (0, 1)))
    check("turn_answer", "(2, 3) satisfies R2 + c R1 for every c", on(new, p))
    check("turn_answer", "at (2, 3): 5c from R1 and 1 from R2, together 1 + 5c on both sides",
          sp.expand((new[0, :2] * V(*p))[0]) == 1 + 5 * c)
    check("turn_answer", "option b is wrong: (0, 1) is not on line 1 (0 + 1 = 1) and leaves line 2 for every c != 0",
          not on(l1, (0, 1)) and sp.solve(new[0, 1] * 1 - new[0, 2], c) == [0])
    check("turn_answer", "option a is wrong: R2 + c R1 is parallel to line 2 only at c = 0",
          sp.solve(sp.Matrix([list(new[0, :2]), list(l2[0, :2])]).det(), c) == [0])

    back = new - c * l1
    check("why_same", "subtracting the same multiple gives the old second row back", same(back, l2))

    r2 = new.subs(c, 1)
    check("zero", "c = 1: 2y = 6, no x left", same(r2, row(0, 2, 6)))
    r1 = l1 - R(1, 2) * r2
    check("zero", "only c = 1 makes the coefficient of x zero", sp.solve(new[0, 0], c) == [1])
    check("finish_2d", "R1 - R2/2: x = 2, no y left", same(r1, row(1, 0, 2)))
    check("finish_2d", "(2, 3) satisfies R1 - c R2 for every c", on(l1 - c * r2, p))
    check("two_lines", "the points (0,5), (1,4), (3,2), (4,1), (5,0) that pop up are on line 1", all(
        on(l1, q) for q in ((0, 5), (1, 4), (3, 2), (4, 1), (5, 0))))

    check("scale_swap", "2y = 6 divided by 2 is y = 3", same(r2 / 2, row(0, 1, 3)))
    check("turn_ask", "collected, (-x + y) + c(x + y) is (c - 1)x + (c + 1)y",
          sp.expand((-x + y) + c * (x + y) - ((c - 1) * x + (c + 1) * y)) == 0)
    check("turn_answer", "c = 0,3 does not show the horizontal end yet: the coefficient of x is -0,7", new.subs(c, R(3, 10))[0, 0] == R(-7, 10))
    check("zero", "on 2y = 6 alone x is free and y = 3", on(r2, (a, 3)))
    check("scale_swap", "times 0 leaves 0 = 0", same(0 * r2, row(0, 0, 0)))
    check("scale_swap", "x = 2 and y = 3 meet at (2, 3)", on(r1, p) and on(r2 / 2, p))


def three_planes():
    p = (3, -1, 2)
    e = [row(0, 1, 1, 1), row(2, -1, 1, 9), row(1, -1, -1, 2)]
    check("planes", "y + z = 1 has no x: parallel to the x axis", normal(e[0])[0] == 0)
    check("planes", "(3, -1, 2) is on all three planes and is the only such point",
          all(on(r, p) for r in e) and sp.Matrix.vstack(*[r[0, :-1] for r in e]).det() != 0)
    check("planes", "no two of the three planes are parallel", all(
        common(e[i], e[j]) != V(0, 0, 0) for i, j in ((0, 1), (0, 2), (1, 2))))

    def turn(beat, i, k, m, want):
        line = common(e[i], e[k])
        moving = e[i] + c * e[k]
        fixed = on(moving, sp.Matrix(p) + a * line)
        e[i] = e[i] + m * e[k]
        check(beat, f"R{i + 1} {'+' if m > 0 else '-'} {abs(m)} R{k + 1} gives {text(e[i]).lhs} = {text(e[i]).rhs}, and the "
                    f"line shared by {i + 1} and {k + 1} (direction {list(line)}) stays on it for every c",
              fixed and same(e[i], want))
        return line

    turn("turn1", 2, 0, 1, row(1, 0, 0, 3))
    check("turn1", "in R3 and R1 the coefficients of y and z are -1, -1 and 1, 1: both vanish at once", True
          if (row(1, -1, -1, 2) + row(0, 1, 1, 1))[0, 1:3] == sp.zeros(1, 2) else False)
    turn("turn2", 1, 2, -2, row(0, -1, 1, 3))
    d3 = turn("turn3", 1, 0, -1, row(0, -2, 0, 2))
    e[1] = e[1] / -2
    check("turn3", "divided by -2: y = -1", same(e[1], row(0, 1, 0, -1)))
    d4 = common(e[0], e[1])
    check("turn4", "planes 1 and 2 share the same line in turns 3 and 4 (y = -1, z = 2), parallel to the x axis",
          d3.cross(d4) == V(0, 0, 0) and d4.cross(V(1, 0, 0)) == V(0, 0, 0)
          and on(e[0], (a, -1, 2)) and on(e[1], (a, -1, 2)))
    turn("turn4", 0, 1, -1, row(0, 0, 1, 2))
    check("read_off", "x = 3, y = -1, z = 2",
          same(e[2], row(1, 0, 0, 3)) and same(e[1], row(0, 1, 0, -1)) and same(e[0], row(0, 0, 1, 2)))
    check("read_off", "in the old equations: -1 + 2 = 1, 6 + 1 + 2 = 9, 3 + 1 - 2 = 2",
          -1 + 2 == 1 and 2 * 3 - (-1) + 2 == 6 + 1 + 2 == 9 and 3 - (-1) - 2 == 3 + 1 - 2 == 2)

    # the scene turns evenly in the angle: its formulas for c must give these rows at both ends (elimination_hero.py)
    steep = sp.atan(sp.sqrt(2))
    c1 = 1 - sp.tan(steep * (1 - s)) / sp.sqrt(2)
    c2 = 2 - sp.sqrt(2) * sp.tan(steep * (1 - s))
    c3 = sp.tan(sp.pi / 4 * s)
    c4 = 1 - sp.tan(sp.pi / 4 * (1 - s))
    check("hook", "the multiples run 0 to 1, 0 to 2, 0 to 1, 0 to 1",
          [[sp.simplify(k.subs(s, e_)) for e_ in (0, 1)] for k in (c1, c2, c3, c4)] == [[0, 1], [0, 2], [0, 1], [0, 1]])


def slip():
    l1, l2 = row(1, 1, 5), row(-1, 1, 1)
    check("slip_ask", "both additions from the old rows: 2y = 6 twice", same(l1 + l2, row(0, 2, 6)) and same(l2 + l1, row(0, 2, 6)))
    check("slip_why", "on the way there both lines turn about (2, 3)", on(l1 + c * l2, (2, 3)) and on(l2 + c * l1, (2, 3)))
    check("slip_why", "(0, 3) solves the new pair but not the old one (0 + 3 = 3, not 5)",
          on(row(0, 2, 6), (0, 3)) and not on(l1, (0, 3)))
    check("slip_why", "(2, 3) still solves both new rows: nothing is lost, solutions are added", on(l1 + l2, (2, 3)))
    check("slip_why", "both at once is the matrix (1 1; 1 1), determinant 0: it cannot be undone; R1 + 2 R2 with R1 + R2 "
          "has determinant -1 and can be", sp.Matrix([[1, 1], [1, 1]]).det() == 0 and sp.Matrix([[1, 2], [1, 1]]).det() == -1)
    first = l2 + l1
    second = l1 + first
    check("slip_why", "one after the other: 2y = 6, then R1 + new R2 is x + 3y = 11, a different line through (2, 3)",
          same(second, row(1, 3, 11)) and on(second, (2, 3)) and 2 + 3 * 3 == 11)


def two_systems():
    q1, q2 = row(1, -1, 2, 1), row(2, 1, 1, 2)
    left, right = row(3, 0, 3, 4), row(3, 0, 3, 3)
    f2 = q2 - 2 * q1
    l3, r3 = left - 3 * q1, right - 3 * q1
    check("parallel", "R2 - 2 R1 is 3y - 3z = 0", same(f2, row(0, 3, -3, 0)))
    check("parallel", "left R3 - 3 R1 is 3y - 3z = 1, right 3y - 3z = 0", same(l3, row(0, 3, -3, 1)) and same(r3, f2))
    check("parallel", "planes 2 and 3 are parallel now, so they share no line", common(f2, l3) == V(0, 0, 0))
    check("parallel", "before that, plane 1 meets plane 2 and plane 3 in lines, so both operations are turns",
          all(common(q1, q) != V(0, 0, 0) for q in (q2, left, right)))
    check("stays", "with y = z = a the first equation is x - a + 2a = 1, so x = 1 - a",
          sp.expand((q1[0, :3] * V(x, a, a))[0] - (x - a + 2 * a)) == 0 and sp.solve(x - a + 2 * a - 1, x) == [1 - a])
    far, stay = l3 - c * f2, r3 - c * f2
    check("run_away", "left R3 - c R2 is 3(1 - c)(y - z) = 1", sp.simplify(
        (far[0, :3] * V(x, y, z))[0] - 3 * (1 - c) * (y - z)) == 0 and far[0, 3] == 1)
    for k, want in ((0, "0,24"), (R(1, 2), "0,47"), (R(9, 10), "2,36"), (R(99, 100), "23,57")):
        d = distance(f2, far.subs(c, k))
        check("run_away", f"distance between planes 2 and 3 at c = {float(k):g} is {want}",
              comma(d) == want and sp.simplify(d - 1 / (3 * sp.sqrt(2) * (1 - k))) == 0)
    check("run_away", "at c = 1 the left row is 0 = 1", same(far.subs(c, 1), row(0, 0, 0, 1)))
    check("stays", "right R3 - c R2 is the same plane y = z for every c < 1 and 0 = 0 at c = 1", sp.simplify(
        (stay[0, :3] * V(x, y, z))[0] - 3 * (1 - c) * (y - z)) == 0 and stay[0, 3] == 0
          and same(stay.subs(c, 1), row(0, 0, 0, 0)))
    check("stays", "(1 - a, a, a) solves the three old right equations",
          all(on(r, (1 - a, a, a)) for r in (q1, q2, right)))
    sol = sp.solve([y - z, x - y + 2 * z - 1], [x, y], dict=True)
    check("stays", "and there are no other solutions: y = z, x = 1 - z", sol == [{x: 1 - z, y: z}])
    check("stays", "a = 0 gives (1, 0, 0), a = 1 gives (0, 1, 1)", all(
        on(r, pt) for r in (q1, q2, right) for pt in ((1, 0, 0), (0, 1, 1))))


def tasks():
    b1, b2 = row(1, -1, 1), row(2, 1, 8)
    new = b2 + c * b1
    check("task_ask", "x - y = 1, 2x + y = 8: the x coefficient vanishes only at c = -2", sp.solve(new[0, 0], c) == [-2])
    check("task_answer", "minus two times: 3y = 6, y = 2", same(new.subs(c, -2), row(0, 3, 6)) and R(6, 3) == 2)
    check("task_answer", "the likely wrong answers: -1 leaves x + 2y = 7, 1 makes the line vertical, 3x = 9",
          same(new.subs(c, -1), row(1, 2, 7)) and same(new.subs(c, 1), row(3, 0, 9)))
    check("task_answer", "R1 + y: x = 3; check 3 - 2 = 1 and 6 + 2 = 8",
          same(b1 + new.subs(c, -2) / 3, row(1, 0, 3)) and on(b1, (3, 2)) and on(b2, (3, 2)) and 2 * 3 + 2 == 8)
    k = sp.solve((row(1, 0, 1, 1) + c * row(1, 1, 1, 2))[0, 3], c)
    check("closing", "exactly one multiple sends the plane through the origin (never shown or said)", len(k) == 1)


# the equations each beat may show; every one of them is the subject of a check above (plain sums are computed below)
SHOWN = {
    "hook": "y+z=1 2x-y+z=9 x-y-z=2 x=3 y=-1 z=2 0=1 0=0",
    "two_lines": "x+y=5 -x+y=1",
    "turn_ask": "(-x+y)+c(x+y)=1+5c",
    "turn_answer": "c(2+3)=5c 1+5c=1+5c",
    "zero": "(c-1)x+(c+1)y=1+5c c-1=0 2y=6",
    "finish_2d": "x=2",
    "scale_swap": "y=3 0=0 x=2",
    "planes": "y+z=1 x-y-z=2 2x-y+z=9",
    "turn1": "y+z=1 x-y-z=2 x=3",
    "turn2": "-y+z=3",
    "turn3": "-2y=2 y=-1",
    "turn4": "z=2",
    "slip_ask": "x+y=5 -x+y=1 2y=6",
    "slip_why": "2y=6 x+3y=11",
    "parallel": "x-y+2z=1 2x+y+z=2 3x+3z=4 3x+3z=3 3y-3z=0 3y-3z=1",
    "run_away": "3(1-c)(y-z)=1 0=1",
    "stays": "3(1-c)(y-z)=0 0=0 y=z y=z=a x-a+2a=1 x=1-a",
    "takeaway": "0=1 0=0",
    "task_ask": "x-y=1 2x+y=8",
    "task_answer": "3y=6 y=2 x=3",
    "closing": "x+y+z=2 x+z=1",
}


def plan_rows():
    """Every equation in the 'numbers shown' column of PLAN.md is one of its own beat; plain sums are computed."""
    if not PLAN.exists():
        log.warning("PLAN.md not found, its table was not compared")
        return
    seen = 0
    for beat, _, _, numbers in plan_beats():
        for item in re.findall(r"`([^`]+)`", numbers):
            if "=" not in item:
                continue
            seen += 1
            e = re.sub(r"\s", "", item)
            if re.fullmatch(r"[-+·\d]+=[-\d]+", e) and e not in ("0=1", "0=0"):
                left, right = e.replace("·", "*").split("=")
                check(beat, f"PLAN.md shows {item}: computed", sp.sympify(left) == sp.sympify(right))
            else:
                check(beat, f"PLAN.md shows {item}", e in SHOWN.get(beat, "").split())
    log.info(f"compared {seen} equations of PLAN.md")


# (beat, from the start of this phrase, to the end of this one, least seconds the picture needs there)
MOVES = [
    ("hook", "Հերթով պտտենք դրանք", "Կարդանք պատասխանը", 8.8),                    # four turns of 2,2 s
    ("turn1", "Երրորդին գումարում ենք առաջինը", "միանգամից անհետանում են", 2.8),
    ("turn2", "Երկրորդից հանում ենք", "երկու իքսն անհետանում է", 2.8),
    ("turn3", "Երկրորդից հանում ենք", "զետն անհետանում է", 2.8),
    ("turn4", "Դրանից հանում ենք երկրորդը", "իգրեկն անհետանում է", 2.5),
    ("parallel", "առաջինի կրկնապատիկը", "ապա երրորդից", 2.0),
    ("parallel", "առաջինի եռապատիկը", "դառնում են նույնը", 2.0),
    ("why_same", "հանենք առաջինի նույն բազմապատիկը", "կստանանք հին երկրորդը", 2.0),
]


def plan_timing():
    """The big moves have enough words over them, estimated from the place in the text at 700 characters a minute (the
    voiced clip settles the final timing)."""
    spoken = {b["key"]: b["text"] for b in json.loads(NARRATION.read_text(encoding="utf-8"))}
    for beat, first, last, need in MOVES:
        t = spoken[beat]
        i, j = t.find(first), t.find(last)
        have = (j + len(last) - i) / 700 * 60 if 0 <= i <= j else -1
        check(beat, f"about {have:.1f} s for a move that needs {need} s", have >= need)


def plan_beats():
    """(key, English narration, on screen, numbers) of every row of the beats table in PLAN.md."""
    out = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        cells = [q.strip() for q in line.split("|")]
        if len(cells) == 6 and re.fullmatch(r"`\w+`", cells[1]):
            out.append((cells[1].strip("`"), *cells[2:5]))
    return out


def plan_anchors():
    """PLAN.md and the Armenian narration have the same beats, and every anchor, "English" [Armenian], stands in the two
    texts in the order of the plan."""
    if not PLAN.exists():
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
                check(beat, f'anchor "{en}" [{hy}] {"missing or out of order in the English" if i < 0 else ""}'
                            f'{" missing or out of order in the Armenian" if j < 0 else ""}', False)
            at_en, at_hy = max(at_en, i), max(at_hy, j)
    check("plan", f"{pairs} anchor pairs looked up in both texts", pairs > 80)
    size = sum(map(len, spoken.values()))
    full = size / 700 * 60 + THINKING
    log.info(f"narration: {len(spoken)} beats, {size} characters, {size / 700:.1f} min of voice at 700 characters a minute, "
             f"{int(full // 60)}:{full % 60:02.0f} with {THINKING} s of thinking time")
    check("plan", "the length stays under 11 minutes, thinking time included", full <= 660)


def main():
    t0 = time.time()
    (ROOT / "logs").mkdir(exist_ok=True)
    fmt = logging.Formatter("%(message)s")
    log.setLevel(logging.INFO)
    sys.stdout.reconfigure(encoding="utf-8")
    for h in (logging.StreamHandler(sys.stdout),
              logging.FileHandler(ROOT / "logs" / "check_numbers_elimination.log", "w", encoding="utf-8")):
        h.setFormatter(fmt)
        log.addHandler(h)
    for part in (two_lines, three_planes, slip, two_systems, tasks, plan_rows, plan_anchors, plan_timing):
        part()
    log.info(f"{done[0]} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
