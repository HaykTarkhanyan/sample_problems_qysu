"""Exact check of every number the evidence video shows or says, beat by beat, and of the script itself.

Probabilities are fractions, taken from the story (six suspects, six cards, eight suspects), never typed in. Entropies are
compared exactly where they can be (products of powers of 2, 3 and 5), else as floats with an error below 1e-12.
Each check names its beat and the formulas it covers, written as in PLAN.md. At the end the script compares: every formula in
a beat's row of PLAN.md must be covered by a check of that beat and the other way round; then the anchor phrases (all in
their beat, in the order of the events), the numbers spoken in words, and the length.

Run:  python -I information_theory/evidence/check_numbers.py        (about 1 s; exit code 1 if anything fails)
"""
import json
import re
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import log2
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RATE, RING, HOLDS, LIMIT = 700, 6, 20, 660     # characters a minute; seconds: one thinking ring, all other holds, the limit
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
    """Entropy in bits."""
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
six = case([("guilty" if k == 1 else "not", "A" if k <= 3 else "B") for k in range(1, 7)])
joint, px, py = six
HX, HY, HXY, HX_Y, HY_X = measures(*six)
I = HX - HX_Y
A, B = joint["guilty", "A"] / py["A"], joint["guilty", "B"] / py["B"]

check("hook", "one of six equally likely", px["guilty"] == F(1, 6), "1/6")
check("measure", "the curve: 0 at 0 and 1, highest at 1/2 with one bit",
      h(F(0), F(1)) == 0 and h(F(1, 2), F(1, 2)) == 1 and all(h(F(k, 200), 1 - F(k, 200)) < 1 for k in range(201) if k != 100),
      "0", "1", "1/2", "1/6")
check("height", "surprise log2(1/p) of both answers", 1 / px["guilty"] == 6 and 1 / px["not"] == F(6, 5)
      and (r(log2(6)), r(log2(1.2))) == ("2,58", "0,26"), "log2 (1/p)", "log2 6 ≈ 2,58", "log2 (6/5) ≈ 0,26")
check("height", "the average surprise is h(1/6)", near(log2(6) / 6 + 5 * log2(1.2) / 6, HX) and r(HX) == "0,65",
      "1/6 · log2 6 + 5/6 · log2 (6/5) ≈ 0,65")
say("height", HX, "վաթսունհինգ հարյուրերորդ")
T15 = {("not", "A"): F(1, 3), ("guilty", "A"): F(1, 6), ("not", "B"): F(1, 2), ("guilty", "B"): F(0)}
check("table", "the cards give exactly the table of slide 15", joint == T15, "1/3", "1/6", "1/2", "0", "X", "Y", "A", "B",
      "X = 1", "X = 2", "Y = 1", "Y = 2")
check("table", "a joint distribution", min(joint.values()) >= 0 and sum(joint.values()) == 1, "1/3 + 1/6 + 1/2 + 0 = 1")
check("rises", "row A divided by its sum", py["A"] == F(1, 2) and joint["not", "A"] / py["A"] == F(2, 3) and A == F(1, 3),
      "1/3 : 1/2 = 2/3", "1/6 : 1/2 = 1/3")
check("rises", "from 0,65 to 0,92, and 1/3 is nearer to 1/2 than 1/6",
      h(A, 1 - A) > HX and r(h(A, 1 - A)) == "0,92" and r(HX) == "0,65" and abs(A - F(1, 2)) < abs(px["guilty"] - F(1, 2)),
      "0,65", "H(X|Y=A) ≈ 0,92", "1/6", "1/3")
say("rises", h(A, 1 - A), "իննսուներկու հարյուրերորդ")
check("who", "who is it: exactly one bit less after either clue", F(6, 3) == 2 and (r(log2(6)), r(log2(3))) == ("2,58", "1,58"),
      "log2 6 ≈ 2,58", "log2 3 ≈ 1,58", "log2 6 - log2 3 = 1")
check("falls", "row B divided by its sum", joint["not", "B"] / py["B"] == 1 and B == 0 and h(B, 1 - B) == 0,
      "1/2 : 1/2 = 1", "0 : 1/2 = 0", "H(X|Y=B) = 0")
check("average", "the balance", py["A"] * A + py["B"] * B == px["guilty"] == F(1, 6), "1/2", "1/2 · 1/3 + 1/2 · 0 = 1/6")
check("average", "the average uncertainty, also from the rounded number",
      r(HX_Y) == "0,46" and near(HX_Y, h(A, 1 - A) / 2) and r(0.92 / 2) == "0,46", "H(X|Y) = 1/2 · 0,92 + 1/2 · 0 ≈ 0,46")
say("average", HX_Y, "քառասունվեց հարյուրերորդ")
check("gap", "the mutual information, also from the rounded numbers", r(I) == "0,19" and r(0.65 - 0.46) == "0,19",
      "I(X;Y) = H(X) - H(X|Y)", "0,65 - 0,46 ≈ 0,19")
say("gap", I, "տասնինը հարյուրերորդ")


def split(a, b, p=F(1, 6)):
    """Average uncertainty when the probability p goes to a or b; the weight follows from the balance."""
    w = (p - b) / (a - b)
    assert 0 <= w <= 1 and w * a + (1 - w) * b == p
    return float(w) * h(a, 1 - a) + float(1 - w) * h(b, 1 - b)


tries = [(F(a, 60), F(b, 60)) for a in range(11, 61) for b in range(10)]
check("always", f"the average is below the old point for {len(tries)} pairs of ends (strictly, the ends differ)",
      all(split(a, b) < HX - 1e-6 for a, b in tries))
check("always", "ends at 0 and 1: nothing is left, the gap is all of H(X)", split(F(1), F(0)) == 0, "H(X|Y) = 0", "I(X;Y) ≈ 0,65", "0", "1")
check("always", "both ends at the old point: no gap", near(h(F(1, 6), F(5, 6)), HX), "I(X;Y) = 0", "1/6")

c1, c2 = {y: joint["not", y] / px["not"] for y in py}, {y: joint["guilty", y] / px["guilty"] for y in py}
check("column", "H(Y) is one bit", HY == 1 and list(py.values()) == [F(1, 2)] * 2, "H(Y) = 1")
check("column", "column 'not guilty' divided by its sum", px["not"] == F(5, 6) and (c1["A"], c1["B"]) == (F(2, 5), F(3, 5))
      and r(h(*c1.values())) == "0,97", "1/3 : 5/6 = 2/5", "1/2 : 5/6 = 3/5", "H(Y|X=1) ≈ 0,97")
check("column", "column 'guilty'", (c2["A"], c2["B"]) == (1, 0) and h(*c2.values()) == 0, "1/6 : 1/6 = 1", "H(Y|X=2) = 0")
check("column", "H(Y|X), also from the rounded number", r(HY_X) == "0,81" and r(5 / 6 * 0.97) == "0,81"
      and near(HY_X, 5 / 6 * h(F(2, 5), F(3, 5))), "H(Y|X) = 5/6 · 0,97 + 1/6 · 0 ≈ 0,81", "H(X) ≈ 0,65", "H(X|Y) ≈ 0,46")
say("column", h(*c1.values()), "իննսունյոթ հարյուրերորդ")
say("column", HY_X, "ութսունմեկ հարյուրերորդ")
check("pair", "the pair as one quantity with four values", sorted(joint.values()) == [0, F(1, 6), F(1, 3), F(1, 2)] and r(HXY) == "1,46",
      "1/3", "1/6", "1/2", "0", "H(X,Y) ≈ 1,46")
check("pair", "P(x,y) = P(y) P(x|y) in every cell, and the bars add up", near(HY + HX_Y, HXY)
      and all(joint[x, y] == py[y] * (joint[x, y] / py[y]) for x, y in joint) and r(1 + 0.46) == "1,46",
      "P(x,y) = P(y) · P(x|y)", "log2 (1/P(x,y)) = log2 (1/P(y)) + log2 (1/P(x|y))", "H(X,Y) = H(Y) + H(X|Y)", "1 + 0,46 = 1,46")
say("pair", HXY, "մեկ ամբողջ քառասունվեց հարյուրերորդ")
check("both", "the other way round", near(HX + HY_X, HXY) and r(0.65 + 0.81) == "1,46", "H(X,Y) = H(X) + H(Y|X)", "0,65 + 0,81 = 1,46")
check("both", "both differences are the same", near(HX - HX_Y, HY - HY_X) and r(1 - 0.81) == r(0.65 - 0.46) == r(I) == "0,19",
      "0,65 - 0,46 = 0,19", "1 - 0,81 = 0,19", "I(X;Y) = H(X) - H(X|Y) = H(Y) - H(Y|X)")
check("both", "in the bars H(X|Y) + H(Y) and H(X) + H(Y|X) the overlap of H(X) and H(Y) is I", near(HX - HX_Y, I) and near(HX + HY - HXY, I))
check("both", "five entropies of the pair, five different numbers",
      len({r(v) for v in (HX, HY, HXY, HX_Y, HY_X)}) == 5, "5", "H(X)", "H(Y)", "H(X,Y)", "H(X|Y)", "H(Y|X)")
say("both", I, "տասնինը հարյուրերորդ")

# ---------------------------------------------------------------- three suspects (six cards)
three = case([(1, "A"), (2, "A"), (3, "A"), (1, "B"), (1, "B"), (1, "B")])
j3, q, w3 = three
H3, _, _, H3_Y, _ = measures(*three)
post = {y: tuple(j3[x, y] / w3[y] for x in q) for y in w3}
check("triangle", "corner and middle", h(F(1), F(0), F(0)) == 0 and near(h(*[F(1, 3)] * 3), log2(3)), "p1 + p2 + p3 = 1", "(1, 0, 0)",
      "(1/3, 1/3, 1/3)")
check("dome", "over the side p3 = 0 the dome is the curve", all(h(F(k, 60), 1 - F(k, 60), F(0)) == h(F(k, 60), 1 - F(k, 60)) for k in range(61)),
      "p3 = 0")
grid = [(F(a, 24), F(b, 24), F(24 - a - b, 24)) for a in range(25) for b in range(25 - a)]
check("dome", "the top is over the middle", max(grid, key=lambda p: h(*p)) == (F(1, 3),) * 3 and r(log2(3)) == "1,58", "log2 3 ≈ 1,58")
say("dome", log2(3), "մեկ ամբողջ հիսունութ հարյուրերորդ")
check("split", "the start: four, one and one of six cards", tuple(q.values()) == (F(2, 3), F(1, 6), F(1, 6)) and r(H3) == "1,25",
      "(2/3, 1/6, 1/6)", "H(X) ≈ 1,25")
check("split", "after A and after B, each on three of six cards", post["A"] == (F(1, 3),) * 3 and post["B"] == (1, 0, 0)
      and list(w3.values()) == [F(1, 2)] * 2, "(1/3, 1/3, 1/3)", "(1, 0, 0)", "1/2")
check("split", "the balance, the average and the gap", all(sum(w3[y] * post[y][i] for y in w3) == list(q.values())[i] for i in range(3))
      and r(H3_Y) == "0,79" and r(H3 - H3_Y) == "0,46" and r(1.25 - 0.79) == "0,46" and near(H3_Y, log2(3) / 2),
      "H(X|Y) ≈ 0,79", "I(X;Y) ≈ 0,46")
f = lambda t: -float(t) * log2(t) if t else 0.0
ts = [F(k, 40) for k in range(41)]
check("why", "-t log2 t is concave: every chord below it, strictly between its ends",
      all(float(w) * f(a) + float(1 - w) * f(b) < f(w * a + (1 - w) * b) - 1e-9
          for a in ts for b in ts if a < b for w in (F(1, 5), F(1, 2), F(4, 5))),
      "-t · log2 t", "H(X) = -p1 · log2 p1 - ... - pn · log2 pn", "H(X|Y) ≤ H(X)")
check("why", "the old distribution is the average of the new ones (six and three suspects)",
      all(sum(wy[y] * (jj[x, y] / wy[y]) for y in wy) == pp[x] for jj, pp, wy in (six, three) for x in pp), "p = w1 · q1 + w2 · q2")
check("takeaway", "the formulas of `gap` and `why`", HX_Y <= HX and H3_Y <= H3, "H(X|Y) ≤ H(X)", "I(X;Y) = H(X) - H(X|Y)")

# ---------------------------------------------------------------- the final task (the table of slide 41, relabelled)
eight = case([("guilty" if k == 1 else "not", "A" if k <= 2 else "B") for k in range(1, 9)])
j8, p8, w8 = eight
G, _, _, G_Y, _ = measures(*eight)
check("task_ask", "eight suspects: 1/8 goes to 1/2 or 0; the numbers are those of slide 41",
      p8["guilty"] == F(1, 8) and j8["guilty", "A"] / w8["A"] == F(1, 2) and j8["guilty", "B"] == 0
      and sorted(j8.values()) == [0, F(1, 8), F(1, 8), F(3, 4)], "1/8", "1/2", "0")
check("task_answer", "the weight from the balance", F(1, 8) / F(1, 2) == w8["A"] == F(1, 4) == F(2, 8), "1/8 = w · 1/2 + (1 - w) · 0", "w = 1/4")
check("task_answer", "a quarter of the way from B to A, a quarter of a bit", G_Y == 0.25 and h(F(1, 2), F(1, 2)) == 1,
      "H(X|Y) = 1/4 · 1 + 3/4 · 0 = 0,25")
check("task_answer", "what the evidence gives, also from the rounded numbers", (r(G), r(G - G_Y), r(0.54 - 0.25)) == ("0,54", "0,29", "0,29"),
      "0,54 - 0,25 = 0,29")
say("task_answer", G, "հիսունչորս հարյուրերորդ")
say("task_answer", G - G_Y, "քսանինը հարյուրերորդ")
check("question", "production note, never shown or said: 5/6 (weight 1/5) or 0; the first outcome keeps the uncertainty",
      near(h(F(5, 6), F(1, 6)), HX) and F(1, 5) * F(5, 6) + F(4, 5) * 0 == F(1, 6), "1/6")
check("question", "why it asks for ONE of the two outcomes: only 1/6 and 5/6 have this height, and 1/6 lies between the outcomes",
      [k for k in range(601) if near(h(F(k, 600), 1 - F(k, 600)), HX)] == [100, 500])

# ---------------------------------------------------------------- numbers of the test shot (evidence_hero.py)
check("test shot", "panel: 0,65 / 0,19 / 0,46, then 1,25 / 0,46 / 0,79", (r(HX), r(I), r(HX_Y), r(H3), r(H3 - H3_Y), r(H3_Y))
      == ("0,65", "0,19", "0,46", "1,25", "0,46", "0,79"))

# ---------------------------------------------------------------- the script
print("\n== PLAN.md against animations/narration/evidence.hy.json")
here = Path(__file__).resolve().parent
beats = json.loads((here.parents[1] / "animations/narration/evidence.hy.json").read_text(encoding="utf-8"))
plan = (here / "PLAN.md").read_text(encoding="utf-8")
table = plan.split("<!-- beats:evidence -->")[1].split("<!-- /beats -->")[0]
rows = [re.split(r"(?<!\\)\|", x)[1:-1] for x in table.strip().splitlines()[2:]]          # \| is a bar inside a cell
rows = {x[0].strip(" `"): [cell.replace("\\|", "|") for cell in x[1:]] for x in rows}
text = {x["key"]: x["text"] for x in beats}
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
spans = {key: set(re.findall("`(.+?)`", cells[1] + cells[2])) for key, cells in rows.items()}
loose = [(key, x) for key, found in spans.items() for x in found - covered[key]]
absent = [(key, x) for key in rows for x in covered[key] - spans[key]]
check("script", f"{sum(map(len, spans.values()))} formulas, each checked in its own beat {loose or ''}{absent or ''}", not loose and not absent)
lost = [(key, w) for key, pairs in said.items() for _, w in pairs if w not in text[key]]
spoken = sum(len(re.findall("հարյուրերորդ", x)) for x in text.values())
check("script", f"{sum(map(len, said.values()))} decimals spoken in words are the checked ones {lost or ''}; "
      f"«հարյուրերորդ» stands {spoken} times", not lost)
WORDS = {"քառասունվեց": 46, "վաթսունհինգ": 65, "իննսուներկու": 92, "տասնինը": 19, "իննսունյոթ": 97, "ութսունմեկ": 81,
         "հիսունութ": 58, "հիսունչորս": 54, "քսանինը": 29}
off = []
for key, pairs in said.items():
    for v, w in pairs:
        n = WORDS[w.split()[-2]] + (100 if "մեկ ամբողջ" in w else 0)
        if n != round(100 * v):
            off.append((key, w, v))
check("script", f"and the words mean the right numbers {off or ''}", not off)
known = {w.split()[-2] for pairs in said.values() for _, w in pairs}
strange = {x for t in text.values() for x in re.findall(r"(\S+) հարյուրերորդ", t)} - known
check("script", f"no other decimal is spoken {strange or ''}", not strange)
check("script", "no Latin letters or digits in the voice", not any(re.search("[A-Za-z0-9]", x) for x in text.values()))
size = sum(map(len, text.values()))
rings = sum("Դադար տվեք" in x for x in text.values())
seconds = size / RATE * 60 + rings * RING + HOLDS
check("script", f"{size} characters, {rings} thinking rings, {HOLDS} s of other holds: {seconds:.0f} s = "
      f"{int(seconds // 60)}:{seconds % 60:02.0f}, at most {LIMIT // 60} min", seconds <= LIMIT)
listed = dict(re.findall(r"^\| `(\w+)` \| (\d+) \|", plan, flags=re.M))
check("script", "the length table of PLAN.md is up to date", listed == {key: str(len(x)) for key, x in text.items()})

print(f"\nfailures: {len(fails)}")
sys.exit(1 if fails else 0)
