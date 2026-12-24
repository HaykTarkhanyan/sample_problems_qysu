"""Exact check of every number the evidence video shows or says, beat by beat, and of the script itself (version 2).

Probabilities are fractions, taken from the story (six suspects, six cards, eight suspects), never typed in. Entropies are
floats; equalities between them are checked with an error below 1e-12, and everything shown is rounded here, not by hand.
Each check names its beat and the formulas it covers, written as in PLAN.md. At the end the script compares: every formula in
a beat's row of PLAN.md must be covered by a check of that beat and the other way round; then the anchor phrases (all in
their beat, in the order of the events, in both languages), the numbers spoken in words, and the length with rings, pauses
between the beats and holds.

It only reads PLAN.md and the narration and prints; it writes no file, also no __pycache__.
Run:  python -I -B information_theory/evidence/check_numbers.py            (about 1 s; exit code 1 if anything fails)
      python -I -B information_theory/evidence/check_numbers.py --lengths  (prints the length table for PLAN.md)
"""
import json
import re
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import log, log2, sqrt
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RATE, RING, PAD, LIMIT = 730, 6, 0.35, 660     # characters a minute (as recorded on 24 December); seconds: a thinking ring, the pause after a beat, the limit
HOLDS = {"hook": 0.8, "height": 0.6, "table": 0.8, "rises": 0.7, "average": 1.5, "extremes": 3, "columns": 0.8, "chain": 2.6, "split": 2,
         "why": 1.2, "takeaway": 1.8, "task_answer": 3, "question": 4}         # seconds held after the voice of a beat
here = Path(__file__).resolve().parent
beats = json.loads((here.parents[1] / "animations/narration/evidence.hy.json").read_text(encoding="utf-8"))
text = {x["key"]: x["text"] for x in beats}


def length():
    """The rows of the length table and the total in seconds."""
    size = sum(map(len, text.values()))
    rings = sum("Դադար տվեք" in x for x in text.values())
    parts = (size / RATE * 60, rings * RING, len(text) * PAD, sum(HOLDS.values()))
    rows = [f"| `{k}` | {len(x)} | {len(x) / RATE * 60:.0f} |" for k, x in text.items()]
    clock = lambda s: f"{int(s // 60)}:{s % 60:02.0f}"
    rows += [f"| clips | {size} | {parts[0]:.0f} |",
             f"| {rings} thinking rings, {len(text)} pauses of 0,35 s, holds | | {parts[1]:.0f} + {parts[2]:.1f} + {parts[3]:.0f} |",
             f"| together | | {sum(parts):.0f} = {clock(sum(parts))} |"]
    return rows, sum(parts), clock(sum(parts))


if "--lengths" in sys.argv:
    print("\n".join(length()[0]))
    sys.exit(0)

fails, covered, said = [], defaultdict(set), defaultdict(list)


def check(beat, what, ok, *formulas):
    covered[beat].update(formulas)
    print(f"{'ok  ' if ok else 'FAIL'} {beat:<11} {what}")
    if not ok:
        fails.append((beat, what))


def say(beat, value, words):
    """The number `value`, rounded to two decimals, is spoken as `words` in this beat."""
    said[beat].append((value, words))


def h(*p):
    """Entropy in bits, with 0 log 0 = 0."""
    assert sum(p) == 1 and min(p) >= 0
    return sum(-float(x) * log2(x) for x in p if x) + 0.0


def near(a, b):
    return abs(a - b) < 1e-12


def r(x):
    """As on the screen: two decimals, decimal comma."""
    return f"{x:.2f}".replace(".", ",")


def case(cards):
    """cards: [(value of X, value of Y)], all equally likely. Returns the joint table and its margins."""
    p = defaultdict(F)
    for c in cards:
        p[c] += F(1, len(cards))
    xs, ys = sorted({x for x, _ in p}), sorted({y for _, y in p})
    joint = {(x, y): p.get((x, y), F(0)) for x in xs for y in ys}
    px = {x: sum(joint[x, y] for y in ys) for x in xs}
    py = {y: sum(joint[x, y] for x in xs) for y in ys}
    return joint, px, py


def measures(joint, px, py):
    """H(X), H(Y), H(X,Y), H(X|Y), H(Y|X), the last two as averages over rows and columns."""
    xy = sum(float(py[y]) * h(*[joint[x, y] / py[y] for x in px]) for y in py)
    yx = sum(float(px[x]) * h(*[joint[x, y] / px[x] for y in py]) for x in px)
    return h(*px.values()), h(*py.values()), h(*joint.values()), xy, yx


# ---------------------------------------------------------------- the six suspects (the table of slide 15)
people = [(k, "A" if k <= 3 else "B") for k in range(1, 7)]                    # each card: the culprit and what the witness says
six = case([("guilty" if k == 1 else "not", y) for k, y in people])
joint, px, py = six
HX, HY, HXY, HX_Y, HY_X = measures(*six)
I = HX - HX_Y
A, B = joint["guilty", "A"] / py["A"], joint["guilty", "B"] / py["B"]

check("hook", "one of six equally likely", px["guilty"] == F(1, 6), "1/6")
check("measure", "the curve: 0 at 0 and 1, highest at 1/2 with one bit",
      h(F(0), F(1)) == 0 and h(F(1, 2), F(1, 2)) == 1 and all(h(F(k, 200), 1 - F(k, 200)) < 1 for k in range(201) if k != 100),
      "0", "1", "1/2", "1/6", "h(p)")
check("height", "surprise log2(1/p), p > 0, of both answers", 1 / px["guilty"] == 6 and 1 / px["not"] == F(6, 5)
      and (r(log2(6)), r(log2(1.2))) == ("2,58", "0,26"), "log2 (1/p)", "p > 0", "log2 6 ≈ 2,58", "log2 (6/5) ≈ 0,26",
      "1/p", "1 : 1/6 = 6", "1 : 5/6 = 6/5")
check("height", "the average surprise is h(1/6); its weights", near(log2(6) / 6 + 5 * log2(1.2) / 6, HX) and r(HX) == "0,65"
      and px["not"] == F(5, 6), "1/6", "5/6", "1/6 · log2 6 + 5/6 · log2 (6/5) ≈ 0,65")
say("height", HX, "զրո ամբողջ վաթսունհինգ հարյուրերորդական")
T15 = {("not", "A"): F(1, 3), ("guilty", "A"): F(1, 6), ("not", "B"): F(1, 2), ("guilty", "B"): F(0)}
check("table", "the six cards carry culprit and testimony", [f"{k}{y}" for k, y in people] == ["1A", "2A", "3A", "4B", "5B", "6B"],
      "1A", "2A", "3A", "4B", "5B", "6B", "1/6")
check("table", "they give exactly the table of slide 15", joint == T15, "1/3", "1/2", "0", "X", "Y", "A", "B",
      "X = 1", "X = 2", "Y = 1", "Y = 2")
check("table", "t log2 t goes to 0 with t, so the empty cell counts as 0", abs(1e-9 * log2(1e-9)) < 1e-7, "0 · log2 0 = 0")
check("table", "a joint distribution", min(joint.values()) >= 0 and sum(joint.values()) == 1, "1/3 + 1/6 + 1/2 + 0 = 1")
FIVE = ("H(X)", "H(Y)", "H(X,Y)", "H(X|Y)", "H(Y|X)")
check("count", "five places, one of them known already", len(FIVE) == 5 and r(HX) == "0,65", *FIVE, "H(X) ≈ 0,65")
check("rises", "row A divided by its sum", py["A"] == F(1, 2) and joint["not", "A"] / py["A"] == F(2, 3) and A == F(1, 3),
      "1/3 : 1/2 = 2/3", "1/6 : 1/2 = 1/3")
check("rises", "from 0,65 to 0,92, and 1/3 is nearer to 1/2 than 1/6",
      h(A, 1 - A) > HX and r(h(A, 1 - A)) == "0,92" and r(HX) == "0,65" and abs(A - F(1, 2)) < abs(px["guilty"] - F(1, 2)),
      "H(X) ≈ 0,65", "H(X|Y=A) ≈ 0,92", "1/6", "1/3", "1/2")
say("rises", h(A, 1 - A), "զրո ամբողջ իննսուներկու հարյուրերորդական")
check("ask", "why no reasons on the card: 'fewer suspects' can go both ways (first five left: 1/5, it rises; only the first left: 1, it falls to 0)",
      h(F(1, 5), F(4, 5)) > HX and h(F(1), F(0)) == 0)
check("who", "who is it: exactly one bit less after either testimony", F(6, 3) == 2, "log2 6 - log2 3 = 1")
check("who", "and the question about number 1, beside it", (r(HX), r(h(A, 1 - A))) == ("0,65", "0,92"), "0,65 → 0,92")
check("falls", "row B divided by its sum", joint["not", "B"] / py["B"] == 1 and B == 0 and h(B, 1 - B) == 0,
      "1/2 : 1/2 = 1", "0 : 1/2 = 0", "H(X|Y=B) = 0")
check("average", "the balance", py["A"] == py["B"] == F(1, 2) and py["A"] * A + py["B"] * B == px["guilty"] == F(1, 6),
      "P(A) = P(B) = 1/2", "1/2 · 1/3 + 1/2 · 0 = 1/6")
check("average", "the average uncertainty, also from the rounded number",
      r(HX_Y) == "0,46" and near(HX_Y, h(A, 1 - A) / 2) and r(0.92 / 2) == "0,46", "1/2 · 0,92 + 1/2 · 0 ≈ 0,46",
      "H(X|Y) = P(A) · H(X|Y=A) + P(B) · H(X|Y=B)", "H(X|Y)")
say("average", HX_Y, "զրո ամբողջ քառասունվեց հարյուրերորդական")
check("gap", "the mutual information, also from the rounded numbers", r(I) == "0,19" and r(0.65 - 0.46) == "0,19",
      "I(X;Y) = H(X) - H(X|Y)", "0,65 - 0,46 ≈ 0,19")
say("gap", I, "զրո ամբողջ տասնինը հարյուրերորդական")


def split(a, b, p=F(1, 6)):
    """Average uncertainty when the probability p goes to a or b, a > p > b; the weight follows from the balance."""
    w = (p - b) / (a - b)
    assert 0 < w < 1 and w * a + (1 - w) * b == p
    return float(w) * h(a, 1 - a) + float(1 - w) * h(b, 1 - b)


tries = [(F(a, 60), F(b, 60)) for a in range(11, 61) for b in range(10)]
check("always", f"different ends and both weights positive: the average is strictly lower ({len(tries)} pairs of ends)",
      all(split(a, b) < HX - 1e-6 for a, b in tries), "0 < P(A) < 1", "pA ≠ pB", "1/6")
scene = (here.parents[1] / "animations/scenes/evidence_narrated.py").read_text(encoding="utf-8")
sweep = scene.split("def b_always")[1].split("def b_extremes")[0]
rests = [(F(a), F(b)) for a, b in re.findall(r"p\.go\(a=([\d.]+), b=([\d.]+)\)", sweep)]      # where the sweep comes to rest
check("always", f"the live panel fits together where the sweep rests: I(X;Y) is the difference of the two shown numbers ({len(rests)} places)",
      len(rests) == 2 and all(r(HX - split(a, b)) == r(round(HX, 2) - round(split(a, b), 2)) for a, b in rests))
check("extremes", "ends at 0 and 1: nothing is left, the gap is all of H(X)", split(F(1), F(0)) == 0, "H(X|Y) = 0", "I(X;Y) ≈ 0,65", "0", "1")
check("extremes", "both ends at the old point, whatever the weight: P(x|y) = P(x), no gap",
      all(near(float(w) * h(F(1, 6), F(5, 6)) + float(1 - w) * h(F(1, 6), F(5, 6)), HX) for w in (F(1, 5), F(1, 2))),
      "I(X;Y) = 0", "P(x|y) = P(x)", "P(y) > 0")

c1, c2 = {y: joint["not", y] / px["not"] for y in py}, {y: joint["guilty", y] / px["guilty"] for y in py}
check("column", "H(Y) is one bit", HY == 1 and list(py.values()) == [F(1, 2)] * 2, "H(Y) = 1")
check("column", "column 'not guilty' divided by its sum, then its entropy: almost one bit", px["not"] == F(5, 6)
      and (c1["A"], c1["B"]) == (F(2, 5), F(3, 5)) and r(h(*c1.values())) == "0,97",
      "1/3 : 5/6 = 2/5", "1/2 : 5/6 = 3/5", "H(Y|X=1) = h(2/5) ≈ 0,97", "X = 1")
check("columns", "column 'guilty'", (c2["A"], c2["B"]) == (1, 0) and h(*c2.values()) == 0, "1/6 : 1/6 = 1", "H(Y|X=2) = 0", "X = 2")
check("columns", "H(Y|X), also from the rounded number", r(HY_X) == "0,81" and r(5 / 6 * 0.97) == "0,81" and px["guilty"] == F(1, 6)
      and near(HY_X, 5 / 6 * h(F(2, 5), F(3, 5))), "5/6", "1/6", "H(Y|X) ≈ 5/6 · 0,97 + 1/6 · 0 ≈ 0,81")
check("pair", "the pair as one quantity with four values", sorted(joint.values()) == [0, F(1, 6), F(1, 3), F(1, 2)] and r(HXY) == "1,46",
      "1/3", "1/6", "1/2", "0", "H(X,Y) ≈ 1,46")
check("pair", "one bit and what is left on average", near(HY + HX_Y, HXY) and r(1 + 0.46) == "1,46", "1 + 0,46 ≈ 1,46")
say("pair", HXY, "մեկ ամբողջ քառասունվեց հարյուրերորդական")
able = [(x, y) for (x, y), p in joint.items() if p]                              # the cells with P(x,y) > 0
check("chain", "P(x,y) = P(y) P(x|y), and its logarithm in the three cells that can happen", len(able) == 3
      and all(joint[c] == py[c[1]] * (joint[c] / py[c[1]]) for c in joint)
      and all(near(log2(1 / joint[x, y]), log2(1 / py[y]) + log2(py[y] / joint[x, y])) for x, y in able),
      "P(x,y) = P(y) · P(x|y)", "log2 (1/P(x,y)) = log2 (1/P(y)) + log2 (1/P(x|y))", "P(x,y) > 0")
check("chain", "the example, and the widths of the three columns", joint["guilty", "A"] == py["A"] * A == F(1, 6)
      and sorted(joint[c] for c in able) == [F(1, 6), F(1, 3), F(1, 2)], "1/6 = 1/2 · 1/3", "1/6", "1/3", "1/2")
first = sum(float(joint[x, y]) * log2(1 / py[y]) for x, y in able)
second = sum(float(joint[x, y]) * log2(py[y] / joint[x, y]) for x, y in able)
check("chain", "averaged over these cells the first term is H(Y), the second H(X|Y)", near(first, HY) and near(second, HX_Y)
      and near(first, sum(float(p) * log2(1 / p) for p in py.values())), "Σ P(y) · log2 (1/P(y)) = H(Y)",
      "Σ P(y) · H(X|Y=y) = H(X|Y)", "H(X,Y) = H(Y) + H(X|Y)")
check("both", "the other way round", near(HX + HY_X, HXY) and r(0.65 + 0.81) == "1,46", "H(X,Y) = H(X) + H(Y|X)", "0,65 + 0,81 ≈ 1,46")
check("both", "both differences are the same", near(HX - HX_Y, HY - HY_X) and r(1 - 0.81) == r(0.65 - 0.46) == r(I) == "0,19",
      "0,65 - 0,46 ≈ 0,19", "1 - 0,81 ≈ 0,19", "I(X;Y) = H(X) - H(X|Y) = H(Y) - H(Y|X)")
check("both", "in the stacks H(Y), H(X|Y) and H(Y|X), H(X) the red piece runs from H(Y|X) to H(Y): the overlap of H(X) and H(Y)",
      near(HY - HY_X, HX + HY - HXY) and 0 < HY_X < HY < HXY, "I(X;Y)")
check("both", "five places, five different numbers", len({r(v) for v in (HX, HY, HXY, HX_Y, HY_X)}) == 5, *FIVE)

# ---------------------------------------------------------------- three suspects (six cards)
cards3 = [(1, "A"), (1, "B"), (1, "B"), (1, "B"), (2, "A"), (3, "A")]
three = case(cards3)
j3, q, w3 = three
H3, _, _, H3_Y, _ = measures(*three)
post = {y: tuple(j3[x, y] / w3[y] for x in q) for y in w3}
corner = [(1.0, 0.0), (0.0, 0.0), (0.5, sqrt(3) / 2)]                            # suspects 1, 2, 3 (as in evidence_stage.ground)


def distance(p, i):
    """Distance of the point of the distribution p from the side opposite corner i."""
    x, y = (sum(float(p[k]) * corner[k][c] for k in range(3)) for c in (0, 1))
    (x1, y1), (x2, y2) = (corner[k] for k in range(3) if k != i)
    return abs((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1))


grid = [(F(a, 24), F(b, 24), F(24 - a - b, 24)) for a in range(25) for b in range(25 - a)]
check("triangle", "corner and middle", h(F(1), F(0), F(0)) == 0 and near(h(*[F(1, 3)] * 3), log2(3)), "p1 + p2 + p3 = 1", "(1, 0, 0)",
      "(1/3, 1/3, 1/3)")
check("triangle", f"the guides: probability = distance from the opposite side : height of the triangle ({len(grid)} points)",
      all(near(distance(p, i) / (sqrt(3) / 2), float(p[i])) for p in grid for i in range(3)), "p1 = d1/d", "p2 = d2/d", "p3 = d3/d")
check("triangle", "at corner 1 the distance is the whole height", near(distance((1, 0, 0), 0), sqrt(3) / 2), "d1 = d")
check("dome", "over the side p3 = 0 the dome is the curve", all(h(F(k, 60), 1 - F(k, 60), F(0)) == h(F(k, 60), 1 - F(k, 60)) for k in range(61)),
      "p3 = 0")
check("dome", "the top is over the middle", max(grid, key=lambda p: h(*p)) == (F(1, 3),) * 3 and r(log2(3)) == "1,58", "log2 3 ≈ 1,58")
check("cards", "the six cards with both marks", [f"{k}{y}" for k, y in cards3] == ["1A", "1B", "1B", "1B", "2A", "3A"], "1A", "1B", "2A", "3A")
check("cards", "the start: four, one and one of six cards", tuple(q.values()) == (F(2, 3), F(1, 6), F(1, 6)) and r(H3) == "1,25",
      "(2/3, 1/6, 1/6)", "H(X) ≈ 1,25")
check("split", "after A and after B, each on three of six cards", post["A"] == (F(1, 3),) * 3 and post["B"] == (1, 0, 0)
      and list(w3.values()) == [F(1, 2)] * 2, "1A", "2A", "3A", "1B", "(1/3, 1/3, 1/3)", "(1, 0, 0)", "P(A) = P(B) = 1/2")
check("split", "the balance, the average and the gap", all(sum(w3[y] * post[y][i] for y in w3) == list(q.values())[i] for i in range(3))
      and r(H3_Y) == "0,79" and r(H3 - H3_Y) == "0,46" and r(1.25 - 0.79) == "0,46" and near(H3_Y, log2(3) / 2),
      "H(X|Y) ≈ 0,79", "I(X;Y) ≈ 0,46")
f = lambda t: -float(t) * log2(t) if t else 0.0
ts = [F(k, 40) for k in range(41)]
curved = [(f(t + F(1, 4000)) - 2 * f(t) + f(t - F(1, 4000))) * 4000**2 for t in ts[1:-1]]
check("why", "-t log2 t is strictly concave: second derivative -1/(t ln 2) < 0, every chord strictly below between its ends",
      all(abs(c + 1 / (float(t) * log(2))) < 1e-2 for c, t in zip(curved, ts[1:-1]))
      and all(float(w) * f(a) + float(1 - w) * f(b) < f(w * a + (1 - w) * b) - 1e-9
              for a in ts for b in ts if a < b for w in (F(1, 5), F(1, 2), F(4, 5))),
      "-t · log2 t", "H(X) = -p1 · log2 p1 - ... - pn · log2 pn")
check("why", "p = Σ w q and H(X) ≥ Σ w H(q) = H(X|Y), for six and for three suspects",
      all(sum(wy[y] * (jj[x, y] / wy[y]) for y in wy) == pp[x] for jj, pp, wy in (six, three) for x in pp) and HX_Y < HX and H3_Y < H3,
      "w_y = P(y) > 0", "p", "q_A", "q_B", "p = Σ w_y · q_y", "H(X) ≥ Σ w_y · H(q_y) = H(X|Y)")
check("takeaway", "the formulas of `gap` and `why`, and the closed gap", HX_Y <= HX and H3_Y <= H3, "H(X|Y) ≤ H(X)",
      "I(X;Y) = H(X) - H(X|Y)", "I(X;Y) = 0")

# ---------------------------------------------------------------- the final task (the table of slide 41, relabelled)
eight = case([("guilty" if k == 1 else "not", "A" if k <= 2 else "B") for k in range(1, 9)])
j8, p8, w8 = eight
G, _, _, G_Y, _ = measures(*eight)
check("task_ask", "1/8 goes to 1/2 or 0; the numbers are those of slide 41",
      p8["guilty"] == F(1, 8) and j8["guilty", "A"] / w8["A"] == F(1, 2) and j8["guilty", "B"] == 0
      and sorted(j8.values()) == [0, F(1, 8), F(1, 8), F(3, 4)], "1/8", "1/2", "0")
check("task_answer", "the weight from the balance, and the count of the eight suspects agrees",
      F(1, 8) / F(1, 2) == w8["A"] == F(1, 4) == F(2, 8), "1/8 = w · 1/2 + (1 - w) · 0", "P(A) = w = 1/4", "2/8 = 1/4")
check("task_answer", "a quarter of the way from B to A, a quarter of a bit", G_Y == 0.25 and h(F(1, 2), F(1, 2)) == 1,
      "H(X|Y) = 1/4 · 1 + 3/4 · 0 = 0,25")
check("task_answer", "what the testimony gives, also from the rounded numbers", (r(G), r(G - G_Y), r(0.54 - 0.25)) == ("0,54", "0,29", "0,29"),
      "H(X) ≈ 0,54", "I(X;Y) ≈ 0,29")
say("task_answer", G - G_Y, "զրո ամբողջ քսանինը հարյուրերորդական")
flat = [k for k in range(601) if near(h(F(k, 600), 1 - F(k, 600)), HX)]
check("question", "production note, never shown or said: 5/6 (weight 1/5) or 0; one outcome changes the probability and keeps the uncertainty",
      flat == [100, 500] and F(1, 5) * F(5, 6) + F(4, 5) * 0 == F(1, 6), "P(X=2) = 1/6")
says_a = {"guilty": F(1, 5) * F(5, 6) / F(1, 6), "not": F(1, 5) * F(1, 6) / F(5, 6)}
check("question", f"six suspects can do it only with a witness who may be wrong: says A with {says_a['guilty']} if 1 is guilty, with {says_a['not']} if not",
      says_a == {"guilty": 1, "not": F(1, 25)})
check("question", "a witness who only names a group of the six gives 1/k or 0: none of them keeps the uncertainty and changes 1/6",
      [k for k in range(1, 6) if near(h(F(1, k), 1 - F(1, k)), HX)] == [])

# ---------------------------------------------------------------- numbers of the test shot (evidence_hero.py)
check("test shot", "panel: 0,65 / 0,19 / 0,46, then 1,25 / 0,46 / 0,79", (r(HX), r(I), r(HX_Y), r(H3), r(H3 - H3_Y), r(H3_Y))
      == ("0,65", "0,19", "0,46", "1,25", "0,46", "0,79"))

# ---------------------------------------------------------------- the script
print("\n== PLAN.md against animations/narration/evidence.hy.json")
plan = (here / "PLAN.md").read_text(encoding="utf-8")
table = plan.split("<!-- beats:evidence -->")[1].split("<!-- /beats -->")[0]
rows = [re.split(r"(?<!\\)\|", x)[1:-1] for x in table.strip().splitlines()[2:]]          # \| is a bar inside a cell
rows = {x[0].strip(" `"): [cell.replace("\\|", "|").strip() for cell in x[1:]] for x in rows}
check("script", f"{len(beats)} beats, the same keys in the same order", list(rows) == list(text))
wrong = []
for key, cells in rows.items():
    at = -1
    for phrase in re.findall("«(.+?)»", cells[1]):
        pos = text.get(key, "").find(phrase)                      # the first place, as until_phrase() finds it
        if pos <= at:
            wrong.append((key, phrase, "missing" if pos < 0 else "out of order"))
        at = max(at, pos)
anchors = sum(len(re.findall("«(.+?)»", x[1])) for x in rows.values())
check("script", f"{anchors} anchor phrases, each in its own beat and in the order of the events {wrong or ''}", not wrong)
english = []                                                      # the anchors of the English text: "..." after the Armenian one
for key, cells in rows.items():
    at = -1
    for phrase in re.findall('» "(.+?)"', cells[1]):
        pos = cells[0].lower().find(phrase.lower())
        if pos <= at:
            english.append((key, phrase, "missing" if pos < 0 else "out of order"))
        at = max(at, pos)
twins = sum(len(re.findall('» "(.+?)"', x[1])) for x in rows.values())
check("script", f"{twins} English twins of them, in the English narration and in the same order {english or ''}", not english and twins == anchors)
spans = {key: set(re.findall("`(.+?)`", cells[1])) for key, cells in rows.items()}
loose = [(key, x) for key, found in spans.items() for x in found - covered[key]]
absent = [(key, x) for key in rows for x in covered[key] - spans[key]]
check("script", f"{sum(map(len, spans.values()))} formulas, each checked in its own beat {loose or ''}{absent or ''}", not loose and not absent)
rounded = [(key, x) for key, found in spans.items() for x in found
           if re.search(r"= \d,\d\d$", x) and x != "H(X|Y) = 1/4 · 1 + 3/4 · 0 = 0,25"]
check("script", f"a rounded entropy always has ≈ {rounded or ''}", not rounded)
lost = [(key, w) for key, pairs in said.items() for _, w in pairs if w not in text[key]]
check("script", f"{sum(map(len, said.values()))} decimals spoken in words are the checked ones {lost or ''}", not lost)
WORDS = {"քառասունվեց": 46, "վաթսունհինգ": 65, "իննսուներկու": 92, "տասնինը": 19, "քսանինը": 29}
off = [(key, w, v) for key, pairs in said.items() for v, w in pairs
       if WORDS[w.split()[-2]] + 100 * w.startswith("մեկ ամբողջ") != round(100 * v)]
check("script", f"and the words mean the right numbers {off or ''}", not off)
spoken = sum(len(re.findall("հարյուրերորդ", t)) for t in text.values())
check("script", f"no other decimal is spoken: «հարյուրերորդական» stands {spoken} times", spoken == sum(map(len, said.values())))
check("script", "no Latin letters or digits in the voice", not any(re.search("[A-Za-z0-9]", x) for x in text.values()))
old = [key for key, t in text.items() if "ապացույց" in t] + [x for x in re.findall(r"^\| W\d+.*$", plan, flags=re.M) if "ապացույց" in x]
check("script", f"evidence is «վկայություն» everywhere {old or ''}", not old)
table_rows, seconds, clock = length()
check("script", f"with rings, pauses and holds {seconds:.0f} s = {clock}, at most {LIMIT // 60} min", seconds <= LIMIT)
stale = [x for x in table_rows if x not in plan]
check("script", f"the length table of PLAN.md is up to date {stale or ''}", not stale)

print(f"\nfailures: {len(fails)}")
sys.exit(1 if fails else 0)
