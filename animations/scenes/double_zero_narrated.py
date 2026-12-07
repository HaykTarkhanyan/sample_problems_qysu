"""Narrated video 5 of the discrete counting series (plan: discrete/videos/PLAN_4_5.md by a Fable agent, Codex
review, revisions at its end): binary strings of length 10 with no two neighbouring zeros (Practice 8 problem 6 in the
sheet's wording, owner Q9: 144). Good strings, f(n), length 3 by hand; the tree of good strings grown left to right
with the forbidden second zero as a red stub; f(5) = 13 grown from length 4 (predict card); the strings that end in
0 (predict card): f(n) = f(n-1) + f(n-2) for n >= 3; the table to 144; a second road (zeros into the gaps of the
ones, C(11-k, k)); the opposite question (9 x 2^8 = 2304 overcounts, 1024 - 144 = 880); find-the-slip; the final
task: words of a, b, c with a and b never adjacent (17; g(n) = 2g(n-1) + g(n-2)).

Steps (from animations/). No voice yet: a silent draft.
    uv run python tools/non_essential/draft_narration.py narration/double_zero.hy.json
    uv run python tools/non_essential/check_anchors.py scenes/double_zero_narrated.py narration/double_zero.hy.json
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/double_zero_narrated.py DoubleZeroNarrated
Length follows the narration, about 9 min with the rings.
"""
import sys
from itertools import product
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Brace, Circumscribe, Create, Cross, FadeIn, FadeOut, FadeTransform, Indicate,
    LaggedStart, Line, Rectangle, RoundedRectangle, SurroundingRectangle, VGroup,
)

from _analysis import line  # noqa: E402
from _discrete import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, fit, label, predict_card, right_mark, takeaway_card, tex, title,
)
from narration import soft_wiggle  # noqa: E402

XS = [-6.1, -5.05, -3.75, -2.2, -0.35]                  # tree columns for lengths 1..5
LEAF_TOP, LEAF_STEP = 2.45, 0.44


def good(n):
    return ["".join(s) for s in product("01", repeat=n) if "00" not in "".join(s)]


def f(n):
    return len(good(n))


def abc_good(n):
    return ["".join(w) for w in product("abc", repeat=n) if "ab" not in "".join(w) and "ba" not in "".join(w)]


F = [None] + [f(n) for n in range(1, 11)]
assert F[1:] == [2, 3, 5, 8, 13, 21, 34, 55, 89, 144] and 2 ** 10 - F[10] == 880
assert all(F[n] == F[n - 1] + F[n - 2] for n in range(3, 11))
assert [comb(11 - k, k) for k in range(6)] == [1, 10, 36, 56, 35, 6] and comb(11 - 6, 6) == 0
assert 9 * 2 ** 8 == 2304 and [len(abc_good(n)) for n in range(1, 6)] == [3, 7, 17, 41, 99]
assert sum(1 for s in good(4) if s.endswith("1")) == 5 and sum(1 for s in good(4) if s.endswith("0")) == 3


def bits(s, size=30, spacing=0.21, colour_last=True, color=INK):
    """A string as one MathTex per symbol at equal spacing; the last symbol BLUE (1) or ORANGE (0)."""
    g = VGroup(*[tex(c, size, color) for c in s])
    for i, m in enumerate(g):
        m.move_to(RIGHT * i * spacing)
    if colour_last and s:
        g[-1].set_color(BLUE if s[-1] == "1" else ORANGE)
    return g


def cells(s, w=0.55):
    """Framed cells with symbols; returns (boxes, symbols)."""
    boxes = VGroup(*[RoundedRectangle(corner_radius=0.06, width=w, height=w + 0.1, stroke_color=MUTED, stroke_width=2)
                     for _ in s]).arrange(RIGHT, buff=0.06)
    syms = VGroup(*[tex(c, 34).move_to(b) for c, b in zip(s, boxes)])
    return VGroup(boxes, syms)


def pair_frame(a, b, color=ORANGE):
    return SurroundingRectangle(VGroup(a, b), color=color, buff=0.06, corner_radius=0.06, stroke_width=3)


def pairs_at(s):
    return [i for i in range(len(s) - 1) if s[i:i + 2] == "00"]


class StringTree:
    """The left-to-right tree of good strings up to length 5: fixed leaf rows for length 5, parents at the mean height
    of their children, so nothing moves when a column is added."""

    def __init__(self):
        self.y = {}
        for i, s in enumerate(good(5)):
            self.y[s] = LEAF_TOP - i * LEAF_STEP
        for n in range(4, 0, -1):
            for s in good(n):
                kids = [s + c for c in "01" if "00" not in s + c]
                self.y[s] = float(np.mean([self.y[k] for k in kids]))
        self.start = np.array([-6.7, float(np.mean([self.y["0"], self.y["1"]])), 0])
        self.nodes = {s: bits(s, 28, 0.2).move_to([XS[len(s) - 1], self.y[s], 0]) for s in self.y}

    def branch(self, s):
        """The line into node s from its parent (or the start dot), BLUE if s ends in 1, ORANGE if in 0."""
        a = self.start if len(s) == 1 else self.nodes[s[:-1]].get_right() + RIGHT * 0.06
        b = self.nodes[s].get_left() + LEFT * 0.06
        return Line(a, b, color=BLUE if s[-1] == "1" else ORANGE, stroke_width=2.5)

    def stub(self, s):
        """The forbidden second zero after node s (which ends in 0): a short RED line ending in a cross."""
        a = self.nodes[s].get_right() + RIGHT * 0.06
        b = a + np.array([0.3, -0.16, 0])
        ln = Line(a, b, color=RED, stroke_width=2.5)
        x = Cross(stroke_color=RED, stroke_width=2.5).scale(0.07).move_to(b)
        return VGroup(ln, x)

    def column(self, n):
        return VGroup(*[self.nodes[s] for s in good(n)])


class DoubleZeroNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "double_zero"

    def right(self, mob, y, x=3.6, left_edge=0.6):
        fit(mob, 6.85 - left_edge)
        mob.move_to([x, y, 0])
        if mob.get_right()[0] > 6.85:
            mob.shift(LEFT * (mob.get_right()[0] - 6.85))
        if mob.get_left()[0] < left_edge:
            mob.shift(RIGHT * (left_edge - mob.get_left()[0]))
        return mob

    def construct(self):
        self.head = title("Տողեր առանց երկու հարևան զրոյի")
        self.add(self.head)
        self.hook()
        self.fade_all(keep=[self.head])
        self.define()
        self.fade_all(keep=[self.head])
        self.tree()
        self.pattern()
        self.rule()
        self.fade_all(keep=[self.head])
        self.table()
        self.fade_all(keep=[self.head])
        self.check()
        self.fade_all(keep=[self.head])
        self.opposite()
        self.fade_all(keep=[self.head])
        self.mistakes()
        self.fade_all(keep=[self.head])
        self.takeaway()
        self.fade_all(keep=[self.head])
        self.final_task()

    # beat hook: the sheet's sentence; three example strings; 2^10 = 1024
    def hook(self):
        self.beat("hook")
        st = VGroup(label("Քանի՞ 10 երկարության երկուական տող կա,", 24),
                    label("որոնց մեջ չկան երկու հարևան 0-եր", 24)).arrange(DOWN, buff=0.1).move_to([0, 2.55, 0])
        self.play(FadeIn(st), run_time=0.8)
        self.until_phrase("Երկուական տողը զրոներից և մեկերից")
        r1 = cells("1011001110").move_to([-1.5, 1.2, 0])
        self.play(FadeIn(r1[0]), LaggedStart(*[FadeIn(m) for m in r1[1]], lag_ratio=0.12), run_time=1.2)
        self.until_phrase("տասը երկարության")
        nums = VGroup(*[tex(str(i + 1), 24, MUTED).next_to(b, DOWN, buff=0.08) for i, b in enumerate(r1[0])])
        self.play(FadeIn(nums), run_time=0.6)
        self.until_phrase("Այս տողում հարևան զրոներ կան")
        fr = pair_frame(r1[1][4], r1[1][5])
        self.play(Create(fr), run_time=0.6)
        self.until_phrase("այս մեկում՝ երկու զույգ")
        r2 = cells("1001110010").move_to([-1.5, 0.0, 0])
        frs = VGroup(*[pair_frame(r2[1][i], r2[1][i + 1]) for i in pairs_at("1001110010")])
        self.play(FadeIn(r2), run_time=0.6)
        self.play(Create(frs), run_time=0.6)
        self.until_phrase("իսկ այս մեկում չկան")
        r3 = cells("0101101011").move_to([-1.5, -1.1, 0])
        ok = tex(r"\checkmark", 40, BLUE).next_to(r3, RIGHT, buff=0.3)
        self.play(FadeIn(r3), FadeIn(ok), run_time=0.7)
        self.until_phrase("երկուսի տասներորդ աստիճան")
        f1 = tex(r"2^{10}", 46).move_to([4.6, 0.6, 0])
        self.play(FadeIn(f1), run_time=0.5)
        self.until_phrase("հազար քսանչորս")
        f2 = tex("=1024", 46).next_to(f1, RIGHT, buff=0.12)
        self.play(FadeIn(f2), run_time=0.5)
        self.until_phrase("տասը դիրքից յուրաքանչյուրում")
        twos = VGroup(*[tex("2", 24, ORANGE).move_to(n) for n in nums])
        self.play(LaggedStart(*[FadeTransform(n, t) for n, t in zip(nums, twos)], lag_ratio=0.1), run_time=1.4)
        self.finish_beat()

    # beat define: good strings, f(n); length 3 by hand: 5 of 8
    def define(self):
        self.beat("define")
        d1 = label("լավ տող՝ երկու հարևան զրո չկա", 26, BLUE).move_to([0, 2.4, 0])
        self.until_phrase("Այդպիսի տողն անվանենք լավ")
        self.play(FadeIn(d1), run_time=0.7)
        self.until_phrase("նշանակենք էֆ էն")
        d2 = line("$f(n)$", "՝", "$n$", "երկարության լավ տողերի քանակը", text_size=26, tex_size=36).next_to(d1, DOWN, buff=0.3)
        self.play(FadeIn(d2), run_time=0.7)
        self.until_phrase("Ստուգենք երեք երկարության վրա")
        alls = ["".join(s) for s in product("01", repeat=3)]
        row = VGroup(*[bits(s, 38, 0.27, colour_last=False) for s in alls]).arrange(RIGHT, buff=0.75).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(r) for r in row], lag_ratio=0.15), run_time=1.4)
        self.until_phrase("Ութ տողից հինգը լավն են")
        goods = [i for i, s in enumerate(alls) if "00" not in s]
        self.play(*[row[i].animate.set_color(BLUE) for i in goods], run_time=0.8)
        self.until_phrase("զրո զրո զրո")
        frs = VGroup()
        for i, s in enumerate(alls):
            for j in pairs_at(s):
                frs.add(pair_frame(row[i][j], row[i][j + 1]))
        self.play(LaggedStart(*[Create(x) for x in frs], lag_ratio=0.4), run_time=1.6)
        self.until_phrase("Ուրեմն էֆ երեքը հինգ է")
        r = tex("f(3)=5", 44, BLUE).move_to([0, -1.4, 0])
        self.play(FadeIn(r), run_time=0.6)
        self.until_phrase("Մեզ պետք է էֆ տասը")
        g = tex("f(10)=\\ ?", 46, ORANGE).next_to(r, DOWN, buff=0.4)
        self.play(FadeIn(g), run_time=0.6)
        self.finish_beat()

    # beat tree: the good strings grown one symbol at a time; the forbidden second zero
    def tree(self):
        T = self.T = StringTree()
        self.beat("tree")
        self.until_phrase("նշան առ նշան")
        from manim import Dot
        start = Dot(T.start, radius=0.06, color=INK)
        lens = VGroup(*[tex(str(n), 26, MUTED).move_to([XS[n - 1], 2.95, 0]) for n in range(1, 6)])
        self.play(FadeIn(start), FadeIn(lens), run_time=0.7)
        self.counts = {}
        self.until_phrase("Մեկ երկարության՝ զրո և մեկ")
        self.play(*[Create(T.branch(s)) for s in good(1)], *[FadeIn(T.nodes[s]) for s in good(1)], run_time=0.9)
        self.show_count(1)
        self.until_phrase("Մեկից հետո կարող ենք գրել")
        self.grow(["10", "11"], run_time=0.9)
        self.until_phrase("Զրոյից հետո՝ միայն մեկ")
        self.grow(["01"], run_time=0.7)
        self.until_phrase("երկրորդ զրոն կստեղծեր")
        stub = T.stub("0")
        bad = tex("00", 22, RED).next_to(stub, DOWN, buff=0.02)
        self.play(Create(stub), FadeIn(bad), run_time=0.7)
        self.stubs = VGroup(stub, bad)
        self.until_phrase("երկու երկարության լավ տողերը երեքն են")
        self.show_count(2)
        self.play(Indicate(T.column(2), color=BLUE), run_time=0.8)
        self.until_phrase("իսկ երեք երկարությանը՝ հինգը")
        self.grow([s for s in good(3) if s.endswith("1")], run_time=0.9)
        self.grow([s for s in good(3) if s.endswith("0")], run_time=0.7)
        st = T.stub("10")
        self.play(Create(st), run_time=0.4)
        self.stubs.add(st)
        self.show_count(3)
        self.until_phrase("Յուրաքանչյուր լավ տող այս ծառում")
        allnodes = VGroup(*[T.nodes[s] for n in (1, 2, 3) for s in good(n)])
        self.play(Indicate(allnodes, color=BLUE, scale_factor=1.1), run_time=1.0)
        self.until_phrase("նրա նշաններն են ասում")
        path = VGroup(*[T.branch(s).copy().set_stroke(INK, width=6) for s in ("1", "10", "101")])
        box = SurroundingRectangle(T.nodes["101"], color=INK, buff=0.06, corner_radius=0.05)
        self.play(LaggedStart(*[Create(p) for p in path], lag_ratio=0.6), run_time=1.5)
        self.play(Create(box), run_time=0.4)
        self.finish_beat()
        self.play(FadeOut(path), FadeOut(box), run_time=0.4)
        self.start, self.lens = start, lens

    def grow(self, strings, run_time=0.8):
        T = self.T
        self.play(*[Create(T.branch(s)) for s in strings], *[FadeIn(T.nodes[s]) for s in strings], run_time=run_time)

    def show_count(self, n):
        c = tex(str(F[n]), 32, BLUE).move_to([XS[n - 1], -3.35, 0])
        self.counts[n] = c
        self.play(FadeIn(c), run_time=0.4)

    # beats pattern_ask / pattern_answer: f(4) = 8; f(5) = 8 + 5 = 13
    def pattern(self):
        T = self.T
        self.beat("pattern_ask")
        self.until_phrase("Մեկ քայլ ևս")
        self.grow([s for s in good(4) if s.endswith("1")], run_time=0.9)
        self.grow([s for s in good(4) if s.endswith("0")], run_time=0.7)
        sts = VGroup(*[T.stub(s) for s in good(3) if s.endswith("0")])
        self.play(Create(sts), run_time=0.5)
        self.stubs.add(sts)
        self.show_count(4)
        self.until_phrase("Երկու, երեք, հինգ, ութ")
        for n in range(1, 5):
            self.play(Indicate(self.counts[n], color=BLUE, scale_factor=1.4), run_time=0.4)
        qm = tex("?", 32, ORANGE).move_to([XS[4], -3.35, 0])
        self.play(FadeIn(qm), run_time=0.3)
        q = label("Քանի՞ լավ տող՝ 5 երկարության", 24)
        card, rows = predict_card(q, [tex("12", 36), tex("13", 36), tex("16", 36)], compact=True)
        self.right(card, 0.2, x=3.8, left_edge=0.8)
        self.until_phrase("Քանի՞ լավ տող կա հինգ երկարության")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.until_phrase("Կանգնեցրեք տեսանյութը և փորձեք")
        self.play(Indicate(card[1][0], color=ORANGE), run_time=0.8)
        self.finish_beat()
        self.ring(card)

        self.beat("pattern_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("յուրաքանչյուրի վերջում կարելի է մեկ գրել")
        self.play(FadeOut(card), FadeOut(mark), FadeOut(qm), run_time=0.4)
        self.grow([s + "1" for s in good(4)], run_time=2.0)
        self.until_phrase("ութ նոր տող")
        e8 = tex("8", 44, BLUE).move_to([4.2, 1.8, 0])
        self.play(FadeIn(e8), run_time=0.4)
        self.until_phrase("Զրո կարելի է ավելացնել միայն մեկից հետո")
        sts4 = VGroup(*[T.stub(s) for s in good(4) if s.endswith("0")])
        self.play(Create(sts4), run_time=0.6)
        self.stubs.add(sts4)
        self.until_phrase("Իսկ ութից քանի՞սն են վերջանում մեկով")
        ones4 = [s for s in good(4) if s.endswith("1")]
        fr4 = VGroup(*[SurroundingRectangle(T.nodes[s], color=BLUE, buff=0.04, corner_radius=0.04, stroke_width=2) for s in ones4])
        self.play(Create(fr4), run_time=0.7)
        self.until_phrase("Ճիշտ երեք երկարության հինգ տողը")
        fr3 = VGroup(*[SurroundingRectangle(T.nodes[s], color=BLUE, buff=0.04, corner_radius=0.04, stroke_width=2) for s in good(3)])
        e5 = tex("5=f(3)", 40, BLUE).next_to(e8, DOWN, buff=0.35)
        self.play(Create(fr3), FadeIn(e5), run_time=0.8)
        self.until_phrase("Ուրեմն ևս հինգ")
        self.play(FadeOut(fr3), run_time=0.3)
        self.grow([s + "0" for s in ones4], run_time=1.4)
        self.play(FadeOut(fr4), run_time=0.3)
        self.until_phrase("ութ գումարած հինգ, տասներեք")
        e13 = VGroup(tex("f(5)=8+5=13", 40, BLUE), tex("f(5)=f(4)+f(3)", 36)).arrange(DOWN, buff=0.2).next_to(e5, DOWN, buff=0.4)
        self.right(e13, e13.get_center()[1], x=4.3, left_edge=1.3)
        self.play(FadeIn(e13), run_time=0.7)
        self.show_count(5)
        self.until_phrase("Տասնվեցը զրո է ավելացնում")
        w16 = tex(r"2\cdot 8=16", 36, RED).next_to(e13, DOWN, buff=0.35)
        self.play(FadeIn(w16), soft_wiggle(sts4, 1.3), run_time=0.9)
        self.until_phrase("Տասներկուսը շարունակում է")
        w12 = tex(r"2,\ 3,\ 5,\ 8:\ +1,+2,+3\ \to\ +4=12", 32, RED).next_to(w16, DOWN, buff=0.3)
        self.right(w12, w12.get_center()[1], x=4.2, left_edge=1.0)
        self.play(FadeIn(w12), run_time=0.7)
        self.finish_beat()
        self.play(FadeOut(VGroup(e8, e5, e13, w16, w12)), run_time=0.5)

    # beats rule_ask / rule_answer: the good strings of length n >= 3 that end in 0: f(n-2); the recurrence
    def rule(self):
        T = self.T
        tree_all = VGroup(self.start, self.lens, *T.nodes.values(), self.stubs, *self.counts.values(),
                          *[m for m in self.mobjects if isinstance(m, Line)])
        self.beat("rule_ask")
        self.play(tree_all.animate.set_opacity(0.3), run_time=0.6)
        self.until_phrase("Վերցնենք էն երկարության այն լավ տողերը")
        frame = RoundedRectangle(corner_radius=0.08, width=4.0, height=0.6, stroke_color=MUTED, stroke_width=2.5)
        last = tex("0", 34, ORANGE).move_to(frame.get_right() + LEFT * 0.3)
        ns = line("$n$", "նշան,", "$n\\geq 3$", text_size=22, tex_size=30, color=MUTED).next_to(frame, UP, buff=0.12)
        top = VGroup(frame, last, ns)
        self.right(top, 2.0, x=3.6, left_edge=1.2)
        self.play(FadeIn(top), run_time=0.7)
        q = label("Քանի՞սն են վերջանում 0-ով", 24)
        card, rows = predict_card(q, [tex("f(n-1)", 34), tex("f(n-2)", 34), tex(r"f(n)/2", 34)], compact=True)
        self.right(card, -0.7, x=3.9, left_edge=1.2)
        for r in rows:
            r.set_opacity(0)
        self.until_phrase("Քանի՞սն են դրանք")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.6)
        self.until_phrase("այնքան, որքան էն հանած մեկ")
        self.play(rows[0].animate.set_opacity(1), run_time=0.4)
        self.until_phrase("այնքան, որքան էն հանած երկու")
        self.play(rows[1].animate.set_opacity(1), run_time=0.4)
        self.until_phrase("թե՞ էն երկարության բոլոր լավ տողերի կեսը")
        self.play(rows[2].animate.set_opacity(1), run_time=0.4)
        self.until_phrase("Կանգնեցրեք տեսանյութը և փորձեք")
        self.play(Indicate(card[1][0], color=ORANGE), run_time=0.8)
        self.finish_beat()
        self.ring(card)

        self.beat("rule_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Վերջին զրոյից առաջ պետք է մեկ լինի")
        self.play(FadeOut(VGroup(card, mark, top, tree_all)), run_time=0.6)
        zero = tex("0", 40, ORANGE).move_to([1.8, -0.2, 0])
        one = tex("1", 40, BLUE).next_to(zero, LEFT, buff=0.35)
        ghost = tex("0", 40, RED).move_to(one).shift(UP * 0.8)
        self.play(FadeIn(zero), run_time=0.4)
        self.play(ghost.animate.move_to(one.get_center() + UP * 0.25), run_time=0.4)
        self.play(ghost.animate.shift(UP * 0.7).set_opacity(0), FadeIn(one, shift=DOWN * 0.3), run_time=0.6)
        self.until_phrase("ուրեմն տողը վերջանում է մեկ, զրոյով")
        end2 = SurroundingRectangle(VGroup(one, zero), color=ORANGE, buff=0.1, corner_radius=0.06)
        self.play(Create(end2), run_time=0.5)
        self.until_phrase("էն հանած երկու երկարության ցանկացած լավ տող")
        blk_b = VGroup(RoundedRectangle(corner_radius=0.08, width=3.4, height=0.6, stroke_color=BLUE, stroke_width=3),
                       line("լավ տող,", "$n-2$", text_size=22, tex_size=30))
        blk_b[1].move_to(blk_b[0])
        blk_b.next_to(one, LEFT, buff=0.3)
        fb = tex("f(n-2)", 38).next_to(zero, RIGHT, buff=0.6)
        self.play(FadeIn(blk_b), FadeIn(fb), run_time=0.8)
        self.until_phrase("Առաջին տարբերակը մոռանում է")
        self.play(soft_wiggle(one, 1.5), run_time=0.9)
        self.until_phrase("Կեսն էլ սխալ է")
        half = VGroup(line("$f(4)=8$", ":", "$5$", "-ը", "$1$", "-ով,", "$3$", "-ը", "$0$", "-ով", text_size=24, tex_size=32))
        self.right(half, 2.4, x=3.6, left_edge=0.6)
        self.play(FadeIn(half), run_time=0.7)
        self.until_phrase("Իսկ մեկով վերջացող տողից առաջ")
        one_a = tex("1", 40, BLUE).move_to([1.8, 1.0, 0])
        blk_a = VGroup(RoundedRectangle(corner_radius=0.08, width=4.2, height=0.6, stroke_color=BLUE, stroke_width=3),
                       line("լավ տող,", "$n-1$", text_size=22, tex_size=30))
        blk_a[1].move_to(blk_a[0])
        blk_a.next_to(one_a, LEFT, buff=0.3)
        fa = tex("f(n-1)", 38).next_to(one_a, RIGHT, buff=0.6)
        self.play(FadeOut(half), FadeIn(one_a), FadeIn(blk_a), FadeIn(fa), run_time=0.8)
        self.until_phrase("Յուրաքանչյուր լավ տող ճիշտ մեկ տեսակի է")
        br = Brace(VGroup(blk_a, blk_b), LEFT, color=MUTED)
        bl = line("$n$", "երկարության", text_size=22, tex_size=30, color=MUTED).next_to(br, LEFT, buff=0.1)
        fit(VGroup(br, bl))
        self.play(FadeIn(br), FadeIn(bl), run_time=0.7)
        self.until_phrase("ուստի էֆ էն-ը հավասար է")
        rule = tex(r"f(n)=f(n-1)+f(n-2),\quad n\geq 3", 42).move_to([0, -1.9, 0])
        rbox = SurroundingRectangle(rule, color=ORANGE, buff=0.15, corner_radius=0.08, stroke_width=3)
        self.play(FadeIn(rule), Create(rbox), run_time=0.9)
        self.finish_beat()
        self.rule_mob = VGroup(rule, rbox)

    # beat table: 2, 3 by hand, then addition up to 144: the answer
    def table(self):
        self.beat("table")
        rule = self.rule_mob.copy().scale(0.8).move_to([0, 2.45, 0])
        self.add(rule)
        w = 1.05
        heads = VGroup(tex("n", 32, MUTED), tex("f(n)", 32, MUTED)).arrange(DOWN, buff=0.45)
        heads.move_to([-6.2, 0.75, 0])
        top = VGroup(*[tex(str(n), 30, MUTED).move_to([-5.25 + (n - 1) * w, 1.05, 0]) for n in range(1, 11)])
        vals = VGroup(*[tex(str(F[n]), 32, BLUE if n <= 2 else INK).move_to([-5.25 + (n - 1) * w, 0.35, 0]) for n in range(1, 11)])
        self.play(FadeIn(heads), FadeIn(top), run_time=0.6)
        self.until_phrase("Առաջին երկու արժեքը հաշվեցինք ձեռքով")
        hand = label("ձեռքով", 22, BLUE).next_to(VGroup(vals[0], vals[1]), DOWN, buff=0.15)
        self.play(FadeIn(vals[0]), FadeIn(vals[1]), FadeIn(hand), run_time=0.6)

        def add(n):
            a = vals[n - 3].get_top() + UP * 0.05
            b = vals[n - 2].get_top() + UP * 0.05
            c = vals[n - 1].get_top() + UP * 0.05
            arcs = VGroup(Arrow(a, c, buff=0.05, color=MUTED, stroke_width=2, path_arc=-1.2, max_tip_length_to_length_ratio=0.15),
                          Arrow(b, c, buff=0.05, color=MUTED, stroke_width=2, path_arc=-1.2, max_tip_length_to_length_ratio=0.2))
            self.play(Create(arcs), FadeIn(vals[n - 1]), run_time=0.35)
            self.play(FadeOut(arcs), run_time=0.2)
        self.until_phrase("Մնացածը գումարում է")
        self.until_phrase("հինգ, ութ, տասներեք")
        for n in (3, 4, 5):
            add(n)
        self.until_phrase("քսանմեկ, երեսունչորս")
        for n in (6, 7):
            add(n)
        self.until_phrase("հիսունհինգ, ութսունինը")
        for n in (8, 9):
            add(n)
        self.until_phrase("ութսունինը, հարյուր քառասունչորս")
        add(10)
        self.until_phrase("Սրանք Ֆիբոնաչիի թվերն են")
        fib = label("Ֆիբոնաչիի թվեր", 24, MUTED).move_to([0, -0.5, 0])
        self.play(FadeIn(fib), run_time=0.6)
        self.until_phrase("Ուրեմն էֆ տասը")
        b144 = SurroundingRectangle(vals[9], color=BLUE, buff=0.1, corner_radius=0.06, stroke_width=3)
        self.play(Create(b144), run_time=0.5)
        self.until_phrase("և սա է պատասխանը")
        ans = line("Պատասխան՝", "$f(10)=144$", text_size=30, tex_size=46, color=BLUE).move_to([0, -1.7, 0])
        abox = SurroundingRectangle(ans, color=BLUE, buff=0.2, corner_radius=0.1, stroke_width=3)
        self.play(FadeIn(ans), Create(abox), run_time=0.8)
        self.finish_beat()

    # beat check: zeros into the gaps of the ones: C(11-k, k) summed = 144
    def check(self):
        self.beat("check")
        goal = tex(r"f(10)=144", 34).move_to([4.6, 2.5, 0])
        self.play(FadeIn(goal), run_time=0.5)
        self.until_phrase("ճիշտ երեք զրո ունեցող")
        h = line("$3$", "զրո,", "$7$", "մեկ", text_size=26, tex_size=36).move_to([-3.6, 2.6, 0])
        self.play(FadeIn(h), run_time=0.6)
        self.until_phrase("Գրենք յոթ մեկերը շարքով")
        ones = VGroup(*[tex("1", 44, BLUE).move_to([-5.9 + 0.75 * i, 1.0, 0]) for i in range(7)])
        self.play(LaggedStart(*[FadeIn(o) for o in ones], lag_ratio=0.15), run_time=1.0)
        self.until_phrase("նրանց շուրջ կա ութ տեղ")
        gx = [ones[0].get_x() - 0.375] + [(ones[i].get_x() + ones[i + 1].get_x()) / 2 for i in range(6)] + [ones[6].get_x() + 0.375]
        ticks = VGroup(*[Line([x, 0.55, 0], [x, 0.75, 0], color=ORANGE, stroke_width=5) for x in gx])
        tn = VGroup(*[tex(str(i + 1), 22, ORANGE).move_to([x, 0.35, 0]) for i, x in enumerate(gx)])
        self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.1), FadeIn(tn), run_time=1.2)
        self.until_phrase("Յուրաքանչյուր զրոյին պետք է իր տեղը")
        zs = VGroup(*[tex("0", 44, ORANGE).move_to([gx[g], 1.0, 0]).shift(UP * 0.9) for g in (0, 2, 5)])
        self.play(FadeIn(zs), run_time=0.4)                # first appear above, then drop (together they cancelled the drop)
        self.play(LaggedStart(*[z.animate.shift(DOWN * 0.9) for z in zs], lag_ratio=0.3), run_time=1.0)
        ghost = tex("0", 44, RED).move_to([gx[2], 1.0, 0]).shift(UP * 0.9 + RIGHT * 0.1)
        self.play(ghost.animate.shift(DOWN * 0.55), run_time=0.35)
        self.play(ghost.animate.shift(UP * 0.8).set_opacity(0), run_time=0.4)
        s = "0110111011"
        assert s.count("0") == 3 and "00" not in s
        strg = bits(s, 36, 0.3, colour_last=False).move_to([-3.6, -0.4, 0])
        self.play(FadeIn(strg), run_time=0.6)
        self.until_phrase("Ութ տեղից երեքը")
        c3 = tex(r"\binom{8}{3}=56", 44).move_to([-3.6, -1.6, 0])
        self.play(FadeIn(c3), run_time=0.7)
        self.until_phrase("Ընդհանրապես՝ քանի զրո")
        gen = tex(r"k:\ \ 10-k\ \ \to\ \ 11-k:\ \ \binom{11-k}{k}", 34).move_to([3.9, 1.6, 0])
        self.right(gen, 1.6, x=3.9, left_edge=0.6)
        self.play(FadeIn(gen), run_time=0.8)
        self.until_phrase("Վեց զրոյի համար արդեն")
        six = tex(r"k=6:\ 6+5=11>10", 32, RED).next_to(gen, DOWN, buff=0.3)
        self.play(FadeIn(six), run_time=0.6)
        self.until_phrase("Զրոյից հինգ զրոյի համար ստանում ենք")
        ledger = VGroup(*[tex(rf"\binom{{{11 - k}}}{{{k}}}={comb(11 - k, k)}", 32) for k in range(6)])
        ledger.arrange_in_grid(rows=2, cols=3, buff=(0.45, 0.25))   # one row of six was shrunk under MathTex 28
        ledger.next_to(six, DOWN, buff=0.35)
        self.right(ledger, ledger.get_center()[1], x=3.7, left_edge=0.6)
        self.play(LaggedStart(*[FadeIn(x) for x in ledger], lag_ratio=0.4), run_time=2.4)
        self.play(Circumscribe(ledger[3], color=ORANGE, buff=0.06, stroke_width=3), run_time=0.8)
        self.until_phrase("Գումարը նորից")
        tot = tex(r"1+10+36+56+35+6=144\ \checkmark", 36, BLUE).next_to(ledger, DOWN, buff=0.4)
        self.right(tot, tot.get_center()[1], x=3.7, left_edge=0.6)
        self.play(FadeIn(tot), Indicate(goal, color=BLUE), run_time=0.9)
        self.finish_beat()

    # beat opposite: the strings that contain a pair: 9 x 2^8 overcounts; 1024 - 144 = 880
    def opposite(self):
        self.beat("opposite")
        q = label("Հակառակ հարցը՝ քանի՞ տող ունի հարևան զրոներ", 26, ORANGE).move_to([0, 2.45, 0])
        self.play(FadeIn(q), run_time=0.7)
        self.until_phrase("ընտրենք զույգի տեղը")
        row = cells("??????????").move_to([-1.0, 1.3, 0])
        for m in row[1]:
            m.set_color(MUTED)
        blk = VGroup(tex("0", 34, ORANGE).move_to(row[0][0]), tex("0", 34, ORANGE).move_to(row[0][1]))
        bfr = pair_frame(row[0][0], row[0][1])
        self.play(FadeIn(row[0]), FadeIn(VGroup(*row[1][2:])), FadeIn(blk), Create(bfr), run_time=0.8)
        self.until_phrase("ինը դիրքից մեկում")
        cnt = tex("1", 30, MUTED).next_to(bfr, UP, buff=0.1)
        self.play(FadeIn(cnt), run_time=0.2)
        for i in range(1, 9):
            new_c = tex(str(i + 1), 30, MUTED).next_to(row[0][i:i + 2], UP, buff=0.1)
            self.play(blk[0].animate.move_to(row[0][i]), blk[1].animate.move_to(row[0][i + 1]),
                      bfr.animate.move_to(VGroup(row[0][i], row[0][i + 1])), FadeTransform(cnt, new_c), run_time=0.22)
            cnt = new_c
        self.until_phrase("մյուս ութ դիրքերն ազատ են")
        f8 = tex(r"2^8", 38).next_to(row, RIGHT, buff=0.4)
        self.play(FadeIn(f8), run_time=0.4)
        self.until_phrase("երկու հարյուր հիսունվեց")
        f8b = tex("=256", 38).next_to(f8, RIGHT, buff=0.1)
        self.play(FadeIn(f8b), run_time=0.4)
        self.until_phrase("Ինն անգամ սա")
        big = tex(r"9\cdot 256=2304>1024", 44).move_to([0, 0.0, 0])
        self.play(FadeIn(big), run_time=0.6)
        self.play(big.animate.set_color(RED), soft_wiggle(big, 1.2), run_time=0.9)
        self.until_phrase("Մի քանի զույգ ունեցող տողը")
        tz = cells("0000000000").move_to([-1.0, -1.2, 0])
        fr = pair_frame(tz[1][0], tz[1][1])
        tally = tex("1", 32, RED).next_to(tz, RIGHT, buff=0.4)
        self.play(FadeIn(tz), Create(fr), FadeIn(tally), run_time=0.6)
        self.until_phrase("տասը զրոյից տողը՝ ինը անգամ")
        for i in range(1, 9):
            nt = tex(str(i + 1), 32, RED).move_to(tally)
            self.play(fr.animate.move_to(VGroup(tz[1][i], tz[1][i + 1])), FadeTransform(tally, nt), run_time=0.22)
            tally = nt
        lab = label("հաշվվել է 9 անգամ", 22, RED).next_to(tally, DOWN, buff=0.15)
        self.play(FadeIn(lab), run_time=0.4)
        self.until_phrase("Ճիշտ ճանապարհը՝ բոլորից հանել լավերը")
        bar = VGroup(Rectangle(width=1.41, height=0.5, stroke_width=0, fill_color=BLUE, fill_opacity=0.6),
                     Rectangle(width=8.59, height=0.5, stroke_width=0, fill_color=ORANGE, fill_opacity=0.5)).arrange(RIGHT, buff=0)
        bar.move_to([0, -2.35, 0])
        bl = VGroup(tex("144", 28, INK).move_to(bar[0]), tex("880", 28, INK).move_to(bar[1]))
        self.play(FadeOut(VGroup(tz, fr, tally, lab)), FadeIn(bar), FadeIn(bl), run_time=0.8)
        self.until_phrase("ութ հարյուր ութսուն")
        res = tex(r"1024-144=880", 44, ORANGE).move_to([0, -3.2, 0])
        self.play(FadeIn(res), run_time=0.6)
        self.finish_beat()

    # beat mistakes: 880 (the opposite question); 89 (one step early, or 1, 2 as start); 1024 - 2304
    def mistakes(self):
        self.beat("mistakes")
        headm = label("Գտեք սխալը", 32, ORANGE).move_to([-4.6, 2.4, 0])
        self.play(FadeIn(headm), run_time=0.5)
        wrong = [tex("880", 40), tex("89", 40), tex(r"1024-2304<0", 40)]
        reasons = [label("հակառակ հարցի պատասխանն է", 24, RED),
                   label("աղյուսակը՝ մեկ քայլ շուտ կամ 1, 2-ից, ոչ թե ձեռքով հաշված 2, 3-ից", 24, RED),
                   label("մի քանի զույգով տողերը հաշվվել են մի քանի անգամ", 24, RED)]
        VGroup(*wrong).arrange(DOWN, buff=0.8, aligned_edge=LEFT).next_to(headm, DOWN, buff=0.6).align_to(headm, LEFT)
        for w_, r in zip(wrong, reasons):
            r.next_to(w_, RIGHT, buff=0.5)
            fit(r, 6.85 - r.get_left()[0])
            r.next_to(w_, RIGHT, buff=0.5)
        self.until_phrase("Առաջին պատասխանը՝ ութ հարյուր ութսուն")
        self.play(FadeIn(wrong[0]), run_time=0.5)
        self.until_phrase("Ի՞նչ է մոռացված")
        qm = tex("?", 40, ORANGE).next_to(wrong[0], RIGHT, buff=0.3)
        self.play(FadeIn(qm), Indicate(qm, color=ORANGE), run_time=1.0)
        self.until_phrase("Դա հակառակ հարցի պատասխանն է")
        self.play(FadeOut(qm), FadeIn(reasons[0]), wrong[0].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երկրորդը՝ ութսունինը")
        self.play(FadeIn(wrong[1]), run_time=0.5)
        self.until_phrase("Աղյուսակը կանգ է առել")
        early = tex(r"\dots,\ 55,\ 89\ \ |\ \ 144", 30, MUTED).next_to(wrong[1], DOWN, buff=0.15).align_to(wrong[1], LEFT).shift(RIGHT * 0.6)
        self.play(FadeIn(early), run_time=0.5)
        self.until_phrase("կամ սկսվել է մեկից և երկուսից")
        start = tex(r"1,\ 2,\ 3,\ 5,\ \dots,\ 89", 30, MUTED).next_to(early, RIGHT, buff=0.6)
        self.play(FadeIn(start), FadeIn(reasons[1]), wrong[1].animate.set_color(RED), run_time=0.8)
        self.until_phrase("Երրորդը՝ հազար քսանչորս հանած")
        self.play(FadeIn(wrong[2]), run_time=0.5)
        self.until_phrase("Մի քանի զույգ ունեցող տողերը")
        self.play(FadeIn(reasons[2]), wrong[2].animate.set_color(RED), run_time=0.7)
        self.finish_beat()

    # beat takeaway
    def takeaway(self):
        self.beat("takeaway")
        e1 = VGroup(tex("1", 32, BLUE), tex("0", 32, ORANGE)).arrange(RIGHT, buff=0.1)
        rows = [VGroup(e1, label("խուսափել կտորից՝ նայել տողի վերջին", 26)).arrange(RIGHT, buff=0.3),
                tex(r"f(n)=f(n-1)+f(n-2)", 40),
                line("$f(1)=2,\\ f(2)=3$", "՝ ձեռքով", text_size=26, tex_size=36),
                line("պարունակում է գոնե մեկ անգամ =", "$2^n-f(n)$", text_size=26, tex_size=36)]
        card = takeaway_card(rows).move_to([0, -0.2, 0])
        self.play(FadeIn(card[0]), run_time=0.5)
        self.until_phrase("Արգելված կտորից խուսափող տողերը")
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.until_phrase("դա տալիս է ռեկուրենտ առնչություն")
        self.play(FadeIn(rows[1]), run_time=0.6)
        self.until_phrase("Առաջին արժեքները միշտ հաշվում ենք ձեռքով")
        self.play(FadeIn(rows[2]), run_time=0.6)
        self.until_phrase("Իսկ արգելված կտորը գոնե մեկ անգամ")
        self.play(FadeIn(rows[3]), run_time=0.6)
        self.finish_beat()
        self.wait(1.5)

    # beats final_ask / final_answer: words of a, b, c with a and b never adjacent: 17; g(n) = 2g(n-1) + g(n-2)
    def final_task(self):
        self.beat("final_ask")
        self.until_phrase("Բառերը գրվում են երեք տառով")
        st = line("բառեր", "$a, b, c$", "տառերից,", "$a$", "և", "$b$", "երբեք հարևան չեն", text_size=24, tex_size=34)
        st.move_to([-1.2, 2.55, 0])
        self.play(FadeIn(st), run_time=0.8)
        self.until_phrase("երբեք չպետք է հարևան լինեն")
        crossed = VGroup(*[VGroup(tex(w, 34), ) for w in ("ab", "ba")]).arrange(RIGHT, buff=0.4).next_to(st, RIGHT, buff=0.5)
        xs = VGroup(*[Cross(c, stroke_color=RED, stroke_width=3) for c in crossed])
        self.play(FadeIn(crossed), Create(xs), run_time=0.7)
        self.until_phrase("Մեկ երկարության այդպիսի բառերը երեքն են")
        r1 = VGroup(*[tex(w, 38) for w in abc_good(1)]).arrange(RIGHT, buff=1.0).move_to([-3.8, 1.6, 0])
        c1 = tex("3", 36, BLUE).next_to(r1, RIGHT, buff=0.8)
        self.play(FadeIn(r1), FadeIn(c1), run_time=0.6)
        self.until_phrase("իսկ երկու երկարության՝ յոթը")
        words2 = abc_good(2)                                  # aa, ac, bb, bc, ca, cb, cc
        r2 = VGroup(*[tex(w, 34) for w in words2])
        for i, m in enumerate(r2):
            m.move_to([-5.9 + 1.1 * i, 0.75, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in r2], lag_ratio=0.15), run_time=1.2)
        self.until_phrase("բացի ա բե և բե ա բառերից")
        c2 = tex("9-2=7", 36, BLUE).next_to(r2, RIGHT, buff=0.5)
        self.play(FadeIn(c2), Indicate(crossed, color=RED), run_time=0.8)
        q = label("Քանի՞ բառ՝ 3 երկարության", 24)
        card, rows = predict_card(q, [tex("15", 36), tex("17", 36), tex("21", 36)], compact=True)
        self.right(card, -1.5, x=4.4, left_edge=2.2)
        self.until_phrase("տասնհինգ, տասնյոթ, թե՞ քսանմեկ")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.until_phrase("Եվ ո՞րն է կանոնը")
        rl = label("և կանոնը ցանկացած երկարության համար", 22, ORANGE).next_to(card, DOWN, buff=0.15)
        self.right(rl, rl.get_center()[1], x=4.4, left_edge=1.5)
        self.play(FadeIn(rl), run_time=0.5)
        self.until_phrase("Կանգնեցրեք տեսանյութը և փորձեք")
        self.play(Indicate(card[1][0], color=ORANGE), run_time=0.8)
        self.finish_beat()
        self.ring(card)

        self.beat("final_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Ա-ից կամ բե-ից հետո կա երկու ընտրություն")
        self.play(FadeOut(card), FadeOut(mark), FadeOut(rl), run_time=0.4)
        kids = {}
        for w, m in zip(words2, r2):
            allowed = [c for c in "abc" if (w[-1] + c) not in ("ab", "ba")]
            col = VGroup(*[tex(w + c, 26, ORANGE if (c == "c" and w[-1] == "c") else INK) for c in allowed])
            col.arrange(DOWN, buff=0.12).next_to(m, DOWN, buff=0.25)
            kids[w] = col
        two = [w for w in words2 if w[-1] in "ab"]
        self.play(*[FadeIn(kids[w]) for w in two], run_time=1.0)
        self.until_phrase("Ցե-ից հետո թույլատրելի են բոլոր երեքը")
        three = [w for w in words2 if w[-1] == "c"]
        self.play(*[FadeIn(kids[w]) for w in three], run_time=1.0)
        self.until_phrase("յոթ բառից յուրաքանչյուրը տալիս է երկու նոր բառ")
        f14 = tex(r"7\cdot 2=14", 36).move_to([-4.4, -1.55, 0])
        self.play(FadeIn(f14), run_time=0.5)
        self.until_phrase("իսկ ցե-ով վերջացող յուրաքանչյուր բառ՝ ևս մեկը")
        extra = VGroup(*[kids[w][-1] for w in three])
        p3 = tex("+3", 36, ORANGE).next_to(f14, RIGHT, buff=0.2)
        self.play(soft_wiggle(extra, 1.4), FadeIn(p3), run_time=1.0)
        self.until_phrase("Դրանք մեկ երկարության երեք բառն են")
        arrs = VGroup(*[Arrow(a.get_bottom(), r2[words2.index(w)].get_top(), buff=0.08, color=MUTED, stroke_width=2,
                              max_tip_length_to_length_ratio=0.12) for a, w in zip(r1, three)])
        self.play(LaggedStart(*[Create(a) for a in arrs], lag_ratio=0.3), run_time=1.0)
        self.until_phrase("Տասնչորս գումարած երեք՝ տասնյոթ")
        g3 = tex(r"g(3)=2\cdot 7+3=17", 38, BLUE).next_to(VGroup(f14, p3), DOWN, buff=0.3).align_to(f14, LEFT)
        self.play(FadeIn(g3), run_time=0.6)
        self.until_phrase("Քսանմեկը թույլ է տալիս ամեն տառ ամենուր")
        w21 = tex(r"7\cdot 3=21", 32, RED).move_to([4.6, 0.9, 0])
        self.play(FadeIn(w21), run_time=0.5)
        self.until_phrase("Տասնհինգը քսանյոթից հանում է տասներկու")
        w15 = tex(r"27-2\cdot 2\cdot 3=15", 32, RED).next_to(w21, DOWN, buff=0.25)
        self.play(FadeIn(w15), run_time=0.5)
        self.until_phrase("բայց ա բե ա և բե ա բե բառերը")
        tw = VGroup(tex("aba,\\ bab", 30, ORANGE), label("երկու անգամ", 22, ORANGE)).arrange(RIGHT, buff=0.2).next_to(w15, DOWN, buff=0.2)
        fix = tex(r"27-(12-2)=17", 32, BLUE).next_to(tw, DOWN, buff=0.2)
        self.play(FadeIn(tw), run_time=0.5)
        self.play(FadeIn(fix), run_time=0.5)
        self.until_phrase("Ընդհանուր դեպքում նշանակենք գե էն-ը")
        gd = line("$g(n)$", "՝", "$n$", "երկարության լավ բառերի քանակը", text_size=22, tex_size=30)
        gd.move_to([2.4, -1.55, 0])
        self.right(gd, -1.55, x=3.4, left_edge=0.4)
        self.play(FadeIn(gd), run_time=0.6)
        self.until_phrase("Ցե-ով վերջացող բառերը էն հանած երկու երկարության")
        ec = line("$c$", "-ով վերջացողներ =", "$g(n-2)$", text_size=22, tex_size=30).next_to(gd, DOWN, buff=0.15)
        self.right(ec, ec.get_center()[1], x=3.4, left_edge=0.4)
        self.play(FadeIn(ec), run_time=0.6)
        self.until_phrase("Ուրեմն գե էն-ը հավասար է")
        rule = tex(r"g(n)=2g(n-1)+g(n-2):\ \ 3,\ 7,\ 17,\ 41,\ 99", 34).move_to([0, -2.9, 0])
        rb = SurroundingRectangle(rule, color=ORANGE, buff=0.12, corner_radius=0.08, stroke_width=3)
        self.play(FadeIn(rule), Create(rb), run_time=0.9)
        self.until_phrase("Նման կանոնը բանաձևի վերածելը")
        nxt = label("Հաջորդը՝ ռեկուրենտ առնչությունից բանաձև", 22, MUTED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(nxt), run_time=0.6)
        self.finish_beat()
        self.wait(3.0)
