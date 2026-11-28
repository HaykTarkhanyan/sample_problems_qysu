"""Borel's lemma and its applications (Musoyan, part 1, 3.3.1-3.3.5, printed pp. 85-92).

The book's open-interval counterexample, theorem 3.1 and its halving proof, theorem 3.2 with closedness at
the common point, and the finite-cover proofs of Weierstrass's first and Cantor's theorems. Theorem 3.3
ends with the book's implication map and the three closing implications. Interval coordinates and the
straight-line function are schematic illustrations; the mathematical examples and proof order are the book's.
No sampled family is used as evidence that an arbitrary cover has a finite subcover.

Steps (from animations/, after the owner synthesizes the narration):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/borel.hy.json media/narration/borel/
    uv run python tools/soften_breaths.py media/narration/borel/
    uv run python tools/level_narration.py media/narration/borel/
    uv run python tools/render_check.py scenes/borel_narrated.py BorelNarrated
    uv run python tools/render_check.py scenes/borel_narrated.py BorelNarrated --quality m --strict
Twenty Armenian beats; approximately seven to eight minutes at 700 characters/minute, before the final hold.
The duration follows the future clips. Source, language and anchor checks require no synthesis or rendering.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, CurvedArrow, DashedLine, Dot,
    DoubleArrow, FadeIn, FadeOut, GrowArrow, Indicate, LaggedStart, Line, MathTex, NumberLine,
    Rectangle, RoundedRectangle, SurroundingRectangle, Transform, VGroup, Wiggle,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import SequenceLimitNarrated  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 3.3.1-3.3.5"
CENTER = 3 / 5
CENTRES = (1 / 20, 7 / 20, 13 / 20, 19 / 20)
RADII = (2 / 5, 9 / 25, 2 / 5, 9 / 25)
EPS = 4 / 5


def nested_intervals(count, c=CENTER):
    """A schematic branch of the conditional halving construction, not an algorithm deciding bad halves."""
    a, b, result = 0.0, 1.0, []
    for _ in range(count):
        mid = (a + b) / 2
        a, b = (a, mid) if c <= mid else (mid, b)
        result.append((a, b))
    return result


def interval(nl, a, b, y, closed=False, color=BLUE, width=5):
    """An interval with genuinely open or closed ends, projected onto the same number line."""
    p, q = nl.n2p(a), nl.n2p(b)
    p[1] = q[1] = y
    if closed:
        ends = VGroup(Dot(p, radius=0.055, color=color), Dot(q, radius=0.055, color=color))
    else:
        ends = VGroup(*[Circle(radius=0.065, color=color, stroke_width=2.5)
                       .set_fill(BG, opacity=1).move_to(v) for v in (p, q)])
    return VGroup(Line(p, q, color=color, stroke_width=width), ends)


def measure(p, q, text, color=BLUE, side=UP):
    """A distance arrow plus a label, never a floating axis tick."""
    arrow = DoubleArrow(p, q, buff=0, color=color, stroke_width=3,
                        max_tip_length_to_length_ratio=0.22)
    return VGroup(arrow, tex(text, 28, color).next_to(arrow, side, buff=0.1))


def uncovered(nl, right, y):
    """The uncovered set (0,right], including the smallest selected left endpoint itself."""
    result = interval(nl, 0, right, y, color=RED, width=9)
    endpoint = result[1][1].get_center()
    result[1].remove(result[1][1])
    result[1].add(Dot(endpoint, radius=0.065, color=RED))
    return result


def piece(formula, gloss, color=INK, width=6):
    """One whole logical clause; the Armenian gloss goes below the clause, never inside MathTex."""
    return VGroup(fit(tex(formula, 34, color), width), label(gloss, 22, MUTED)).arrange(DOWN, buff=0.12)


class BorelNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "borel"

    def construct(self):
        self.head = title("Բորելի լեմման և նրա կիրառությունները")
        self.add(self.head)
        # The previous picture survives until the first named object of the next beat is ready.
        self.cover()
        self.open_example()
        self.finite_failure()
        self.borel_statement()
        self.halving()
        self.nested()
        self.contradiction()
        self.open_closed()
        self.general()
        self.weierstrass_local()
        self.weierstrass_global()
        self.cantor_local()
        self.half_cover()
        self.common_delta()
        self.cantor_statement()
        self.equivalences()
        self.borel_to_bw()
        self.cauchy_to_nested()
        self.nested_to_dedekind()
        self.closing()

    def switch(self, *mobs):
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.head],
                  *[FadeIn(m) for m in mobs], run_time=0.7)

    def number_line(self, x_range=(-0.2, 1.2, 0.2), length=10.4, y=-1.5, x=0, names=("a", "b")):
        nl = NumberLine(x_range=x_range, length=length, include_ticks=False, include_tip=False, color=MUTED)
        nl.move_to([x, y, 0])
        ticks = VGroup(*[tex(s, 30, INK).next_to(nl.n2p(v), DOWN, buff=0.15)
                        for v, s in zip((0, 1), names)])
        return nl, ticks

    def focus(self, clause, previous=None, color=ORANGE):
        target = SurroundingRectangle(clause, color=color, buff=0.12, stroke_width=3)
        if previous is None:
            self.play(FadeIn(clause), Create(target), run_time=0.65)
            return target
        self.play(FadeIn(clause), Transform(previous, target), run_time=0.65)
        return previous

    def function_picture(self):
        # f(x)=1+x is only a drawing of local conditions; no numerical bound is attributed to the book.
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.2, 1], x_length=7.6, y_length=3.3,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False})
        ax.move_to([-2.0, 0.15, 0])
        curve = ax.plot(lambda x: 1 + x, x_range=[0, 1], color=BLUE, stroke_width=4)
        names = VGroup(tex("x", 28, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.14),
                       tex("f(x)", 30, BLUE).next_to(ax.y_axis.get_end(), UP, buff=0.15),
                       tex("a", 28, MUTED).next_to(ax.c2p(0, 0), DOWN, buff=0.12),
                       tex("b", 28, MUTED).next_to(ax.c2p(1, 0), DOWN, buff=0.12))
        return ax, curve, names

    def fwindow(self, ax, a, d):
        lo, hi = max(0, a - d), min(1, a + d)
        p, q = ax.c2p(lo, 0), ax.c2p(hi, 3.2)
        fill = Rectangle(width=q[0] - p[0], height=q[1] - p[1], stroke_width=0,
                         fill_color=BLUE, fill_opacity=0.12).move_to((p + q) / 2)
        sides = VGroup(*[DashedLine(ax.c2p(x, 0), ax.c2p(x, 3.2), color=BLUE, stroke_width=2)
                         for x in (lo, hi)])
        return VGroup(fill, sides)

    def fband(self, ax, a, e):
        p, q = ax.c2p(0, a - e), ax.c2p(1, a + e)
        return VGroup(Rectangle(width=q[0] - p[0], height=q[1] - p[1], stroke_width=0,
                                fill_color=ORANGE, fill_opacity=0.15).move_to((p + q) / 2),
                      *[DashedLine(ax.c2p(0, a + s * e), ax.c2p(1, a + s * e), color=ORANGE,
                                   stroke_width=2.5) for s in (-1, 1)])

    # 1: definition, shown on a segment before the question about finite choice.
    def cover(self):
        self.beat("cover")
        nl, ticks = self.number_line()
        seg = interval(nl, 0, 1, -1.5, closed=True, color=INK)
        bars = VGroup(interval(nl, -0.12, 0.38, 1.7), interval(nl, 0.25, 0.72, 0.9),
                      interval(nl, 0.58, 1.12, 0.1))
        self.until_phrase("Հատվածի ամեն կետ ծածկենք բաց միջակայքով")
        self.play(Create(nl), FadeIn(ticks), Create(seg),
                  LaggedStart(*[Create(b) for b in bars], lag_ratio=0.2), run_time=1.6)
        self.until_phrase("Կարո՞ղ ենք ընտրել վերջավոր քանակով")
        self.play(Wiggle(bars, scale_value=1.04), run_time=0.9)
        first = piece(r"\forall x\in X", "ամեն կետ", width=4.5)
        second = piece(r"\exists\alpha:\ x\in\Delta_\alpha", "առնվազն մեկ անդամում", BLUE, 5.5)
        VGroup(first, second).arrange(RIGHT, buff=1).next_to(nl, DOWN, buff=0.65)
        self.until_phrase("Ընտանիքը ծածկում է բազմությունը")
        self.play(Indicate(seg, color=INK, scale_factor=1.03), run_time=0.6)
        self.until_phrase("եթե նրա ամեն կետ")
        frame = self.focus(first)
        self.until_phrase("պատկանում է ընտանիքի առնվազն մեկ անդամի")
        self.focus(second, frame, BLUE)
        self.until_phrase("վերջավոր ենթածածկույթ է")
        self.play(Circumscribe(bars, color=BLUE, buff=0.15), run_time=1)
        self.finish_beat()

    # 2-3: (1/n,1), n>=2. An arbitrary finite selection still has a positive leftmost endpoint.
    def open_example(self):
        self.beat("open_example")
        nl, ticks = self.number_line(names=("0", "1"))
        target = interval(nl, 0, 1, -1.5, color=INK)
        self.until_phrase("Սկսենք գրքի օրինակից")
        self.switch(nl, ticks, target)
        formula = tex(r"\Delta_n=\left(\frac1n,1\right),\quad n=2,3,\ldots", 40, BLUE).move_to([0, 2.5, 0])
        bars = VGroup(*[interval(nl, 1 / n, 1, 1.45 - 0.65 * i) for i, n in enumerate((2, 3, 4, 6))])
        self.until_phrase("Վերցնենք մեկ բաժանած էն-ից մինչև մեկ միջակայքերը")
        self.play(FadeIn(formula), LaggedStart(*[Create(b) for b in bars], lag_ratio=0.3), run_time=1.7)
        all_cover = tex(r"(0,1)=\bigcup_{n=2}^{\infty}\Delta_n", 38).move_to([0, -2.75, 0])
        self.until_phrase("Դրանք ծածկում են ամբողջ բաց միջակայքը")
        self.play(FadeIn(all_cover), run_time=0.7)
        witness = tex(r"x>0\quad\Rightarrow\quad n>1/x\quad\Rightarrow\quad 1/n<x", 34).move_to(formula)
        self.until_phrase("ցանկացած դրական իքսի համար")
        self.play(FadeOut(formula), FadeIn(witness), run_time=0.65)
        self.finish_beat()
        self.example_nl, self.example_ticks, self.example_target = nl, ticks, target

    def finite_failure(self):
        self.beat("finite_failure")
        nl, ticks, target = self.example_nl, self.example_ticks, self.example_target
        general = tex(r"\Delta_{n_1},\ldots,\Delta_{n_m}", 40, BLUE).move_to([0, 2.4, 0])
        self.until_phrase("Իսկ որևէ վերջավոր ընտրությո՞ւնը կբավարարի")
        # Keep the counterexample's number line, removing only the old explanatory rows.
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (self.head, nl, ticks, target)],
                  FadeIn(general), run_time=0.7)
        smallest = tex(r"x_1=\min\{1/n_1,\ldots,1/n_m\}>0", 36).next_to(general, DOWN, buff=0.35)
        chosen = interval(nl, 1 / 6, 1, 0.35)
        x1 = tex("x_1", 30, RED).next_to(nl.n2p(1 / 6), UP, buff=0.2)
        self.until_phrase("Ձախ ծայրերից ամենափոքրը նշանակենք իքս մեկ")
        self.play(FadeIn(smallest), Create(chosen), FadeIn(x1), run_time=0.8)
        gap = uncovered(nl, 1 / 6, -1.5)
        halo = gap[0].copy().set_stroke(RED, width=20, opacity=0.25)
        read = label("չի ծածկում", 28, RED).move_to([0, -2.75, 0])
        self.until_phrase("Այն դրական է")
        self.play(Create(gap), FadeIn(halo), FadeIn(read), run_time=0.7)
        distance = measure(nl.n2p(0) + DOWN * 0.6, nl.n2p(1 / 6) + DOWN * 0.6, "x_1", RED, DOWN)
        self.play(FadeIn(distance), Wiggle(read, scale_value=1.12), run_time=0.9)
        self.until_phrase("Ավելացնենք ևս միջակայքեր")
        # A visible search: the uncovered red interval shrinks, never disappears. No claim about an infinite sweep.
        for n in (12, 24):
            new_gap = uncovered(nl, 1 / n, -1.5)
            self.play(Transform(chosen, interval(nl, 1 / n, 1, 0.35)), Transform(gap, new_gap),
                      Transform(halo, new_gap[0].copy().set_stroke(RED, width=20, opacity=0.25)),
                      x1.animate.next_to(nl.n2p(1 / n), UP, buff=0.2),
                      Transform(distance, measure(nl.n2p(0) + DOWN * 0.6, nl.n2p(1 / n) + DOWN * 0.6,
                                                  "x_1", RED, DOWN)), run_time=1.1)
        self.play(Circumscribe(smallest, color=RED), run_time=1)
        self.finish_beat()

    # 4: theorem 3.1, clauses and their plot objects light up together.
    def borel_statement(self):
        self.beat("borel_statement")
        heading = label("Թեորեմ 3.1. Բորելի լեմման", 30, ORANGE).move_to([0, 2.6, 0])
        nl, ticks = self.number_line(length=5.1, x=-3.6, y=-0.8)
        seg = interval(nl, 0, 1, -0.8, closed=True, color=INK)
        self.until_phrase("Բորելի լեմման՝ թեորեմ երեք կետ մեկ")
        self.switch(heading, nl, ticks, seg)
        rows = [piece(r"[a,b]\subset\bigcup_\alpha\Delta_\alpha", "ամեն ծածկույթ", width=5.8),
                piece(r"\Delta_\alpha=(\beta_\alpha,\gamma_\alpha)", "բաց միջակայքեր", BLUE, 5.8),
                piece(r"\exists\alpha_1,\ldots,\alpha_m", "գոյություն ունի վերջավոր ընտրություն", BLUE, 5.8),
                piece(r"[a,b]\subset\bigcup_{i=1}^{m}\Delta_{\alpha_i}", "ամբողջ հատվածը ծածկվում է", width=5.8)]
        VGroup(*rows).arrange(DOWN, buff=0.32).move_to([3.1, -0.1, 0])
        bars = VGroup(*[interval(nl, a, b, y) for a, b, y in ((-0.12, 0.4, 1.5), (0.25, 0.75, 0.8), (0.6, 1.12, 0.1))])
        self.until_phrase("Հատվածի ամեն ծածկույթից")
        frame = self.focus(rows[0])
        self.play(Indicate(seg, color=INK), run_time=0.6)
        self.until_phrase("կազմված բաց միջակայքերից")
        frame = self.focus(rows[1], frame, BLUE)
        self.play(LaggedStart(*[Create(b) for b in bars], lag_ratio=0.15), run_time=0.9)
        self.until_phrase("կարելի է անջատել վերջավոր ենթածածկույթ")
        frame = self.focus(rows[2], frame, BLUE)
        self.focus(rows[3], frame)
        self.play(Circumscribe(bars, color=BLUE), run_time=0.9)
        self.finish_beat()

    # 5-7: the book's contradiction proof, with no finite-sampling substitute for the hypothesis.
    def halving(self):
        self.beat("halving")
        premise = label("Ենթադրություն՝ վերջավոր ենթածածկույթ չունի", 28, RED).move_to([0, 2.6, 0])
        nl, ticks = self.number_line()
        original = interval(nl, 0, 1, 1.4, closed=True, color=INK)
        self.until_phrase("Ենթադրենք հակառակը")
        self.switch(premise, nl, ticks, original)
        halves = VGroup(interval(nl, 0, 0.5, 0.5, closed=True), interval(nl, 0.5, 1, 0.5, closed=True))
        middle = tex(r"\frac{a+b}{2}", 32).next_to(nl.n2p(0.5), DOWN, buff=0.15)
        self.until_phrase("Կիսենք հատվածը")
        self.play(Create(halves), FadeIn(middle), run_time=1)
        self.until_phrase("Կեսերից գոնե մեկը նույնպես")
        red_half = halves[1].copy().set_color(RED).set_stroke(width=8)
        self.play(FadeIn(red_half), Circumscribe(halves[1], color=RED), run_time=0.9)
        reason = fit(tex(r"|\mathcal F_1|,|\mathcal F_2|<\infty\quad\Rightarrow\quad"
                         r"|\mathcal F_1\cup\mathcal F_2|<\infty", 34), 11.5).move_to([0, -2.8, 0])
        self.until_phrase("այլապես երկու վերջավոր ընտրությունները կմիավորեինք")
        self.play(FadeIn(reason), run_time=0.7)
        self.until_phrase("Ընտրենք այդպիսի կեսը")
        self.play(halves[0].animate.set_opacity(0.2), Wiggle(red_half, scale_value=1.04), run_time=1)
        self.finish_beat()

    def nested(self):
        self.beat("nested")
        nl, ticks = self.number_line()
        premise = label("Ամեն ընտրված հատվածը՝ առանց վերջավոր ենթածածկույթի", 24, RED).move_to([0, 2.7, 0])
        pairs = nested_intervals(5)
        bars = VGroup(*[interval(nl, a, b, 1.7 - i * 0.62, closed=True) for i, (a, b) in enumerate(pairs)])
        names = VGroup(*[tex(s, 30, BLUE).next_to(b, RIGHT, buff=0.22)
                        for b, s in zip(bars, (r"[a_1,b_1]", r"[a_2,b_2]", r"[a_3,b_3]", r"\cdots", r"[a_n,b_n]"))])
        self.until_phrase("Առաջին ընտրված հատվածը նշանակենք ա մեկ, բե մեկ")
        self.switch(nl, ticks, premise, bars[0], names[0])
        self.until_phrase("երկրորդը՝ ա երկու, բե երկու")
        self.play(Create(bars[1]), FadeIn(names[1]), run_time=0.75)
        self.until_phrase("Երկարություններն ամեն քայլում կիսվում են")
        self.play(LaggedStart(*[Create(b) for b in bars[2:]], lag_ratio=0.2), FadeIn(VGroup(*names[2:])), run_time=1.4)
        length = tex(r"b_n-a_n=\frac{b-a}{2^n}\longrightarrow0", 36).move_to([0, -2.5, 0])
        self.play(FadeIn(length), run_time=0.6)
        limit = tex(r"a_n\to c,\quad b_n\to c,\quad c\in[a_n,b_n]", 36).move_to([0, -3.2, 0])
        c = Dot(nl.n2p(CENTER), color=ORANGE, radius=0.08)
        cname = tex("c", 30, ORANGE).next_to(c, UP, buff=0.17)
        left = Arrow(nl.n2p(CENTER - 0.2) + UP * 0.28, c.get_center() + UP * 0.28, color=BLUE, buff=0.08)
        right = Arrow(nl.n2p(CENTER + 0.2) + UP * 0.28, c.get_center() + UP * 0.28, color=BLUE, buff=0.08)
        self.until_phrase("ծայրերը ձգտում են նույն ցե կետին")
        self.play(FadeIn(c), FadeIn(cname), GrowArrow(left), GrowArrow(right), FadeIn(limit), run_time=1)
        self.play(Wiggle(limit, scale_value=1.05), run_time=0.9)
        self.finish_beat()

    def contradiction(self):
        self.beat("contradiction")
        nl = NumberLine(x_range=[0.4, 0.8, 0.1], length=9.6, include_ticks=False, color=MUTED).move_to([0, -0.8, 0])
        c = Dot(nl.n2p(CENTER), color=ORANGE, radius=0.08)
        cname = tex("c", 30, ORANGE).next_to(c, DOWN, buff=0.15)
        beta, gamma = CENTER - 0.09, CENTER + 0.09
        cover = interval(nl, beta, gamma, 1.5)
        ends = VGroup(tex(r"\beta", 30, BLUE).next_to(cover[1][0], UP, buff=0.15),
                      tex(r"\gamma", 30, BLUE).next_to(cover[1][1], UP, buff=0.15))
        self.until_phrase("Ցե կետը պատկանում է ծածկող մի բաց միջակայքի")
        self.switch(nl, c, cname, cover, ends)
        distances = VGroup(measure(nl.n2p(beta) + UP * 0.45, nl.n2p(CENTER) + UP * 0.45, r"c-\beta"),
                           measure(nl.n2p(CENTER) + UP * 0.45, nl.n2p(gamma) + UP * 0.45, r"\gamma-c"))
        self.until_phrase("Ցե-ն երկու ծայրերից էլ դրական հեռավորության վրա է")
        self.play(FadeIn(distances), run_time=0.8)
        a, b = nested_intervals(5)[-1]
        small = interval(nl, a, b, -0.8, closed=True, color=RED, width=8)
        bounds = tex(r"\beta<a_n\le c\le b_n<\gamma", 42).move_to([0, -2.0, 0])
        self.until_phrase("բավական մեծ համարով ամբողջ ընտրված հատվածն այդ միջակայքի ներսում է")
        self.play(Create(small), FadeIn(bounds), run_time=1)
        self.play(Circumscribe(small, color=BLUE, buff=0.2), run_time=0.8)
        conclusion = label("Մեկ միջակայք՝ վերջավոր ենթածածկույթ", 28, BLUE).move_to([0, -2.85, 0])
        self.until_phrase("Մեկ միջակայքն արդեն վերջավոր ենթածածկույթ է")
        self.play(small.animate.set_color(BLUE), FadeIn(conclusion), run_time=0.7)
        self.until_phrase("հակասություն")
        self.play(Wiggle(bounds, scale_value=1.08), Circumscribe(conclusion, color=RED), run_time=1)
        self.finish_beat()

    # 8-9: open and closed sets, general form; closedness is used at exactly the common-point step.
    def open_closed(self):
        self.beat("open_closed")
        nl, _ = self.number_line(y=-0.5)
        inside = interval(nl, 0.15, 0.85, -0.5, closed=True, color=INK)
        e = tex("E", 34).next_to(inside, RIGHT, buff=0.2)
        local = interval(nl, 0.4, 0.6, 0.5)
        point = Dot(nl.n2p(0.5), color=BLUE)
        definition = piece(r"\exists r>0:\ (x-r,x+r)\subset E", "ներքին կետ", BLUE, 11).move_to([0, 2.25, 0])
        self.until_phrase("Կետը բազմության ներքին կետ է")
        self.switch(nl, inside, e, point)
        self.until_phrase("եթե նրա մի շրջակայք ամբողջությամբ բազմության մեջ է")
        self.play(Create(local), run_time=0.6)
        frame = self.focus(definition, color=BLUE)
        open_rule = piece(r"\forall x\in E\quad\exists r>0:\ (x-r,x+r)\subset E", "բաց բազմություն", width=11)
        open_rule.move_to([0, -1.7, 0])
        self.until_phrase("Բազմությունը բաց է")
        frame = self.focus(open_rule, frame)
        self.until_phrase("Բազմությունը փակ է")
        closed_rule = piece(r"E^c=\mathbb R\setminus E", "լրացումը բաց է", width=11).move_to([0, -2.9, 0])
        self.focus(closed_rule, frame, BLUE)
        self.until_phrase("բոլոր վերջավոր կուտակման կետերը պատկանում են իրեն")
        equivalent = tex(r"z_n\in E,\ z_n\to c\quad\Rightarrow\quad c\in E", 36, BLUE).move_to(definition)
        self.play(FadeOut(definition), FadeIn(equivalent), run_time=0.7)
        self.play(Circumscribe(equivalent, color=BLUE), run_time=0.8)
        self.finish_beat()

    def general(self):
        self.beat("general")
        heading = label("Թեորեմ 3.2. Ընդհանուր ձևակերպումը", 30, ORANGE).move_to([0, 2.7, 0])
        hypothesis = piece(r"E\subset[a,b],\quad\overline E=E", "փակ և սահմանափակ", width=11).move_to([0, 1.65, 0])
        conclusion = piece(r"E\subset\bigcup_\alpha U_\alpha\quad\Rightarrow\quad "
                           r"E\subset\bigcup_{i=1}^{m}U_{\alpha_i}", "բաց ծածկույթից՝ վերջավոր ենթածածկույթ", BLUE, 11)
        conclusion.move_to([0, 0.25, 0])
        self.until_phrase("Թեորեմ երեք կետ երկու")
        self.switch(heading)
        self.until_phrase("Փակ և սահմանափակ բազմության")
        frame = self.focus(hypothesis)
        self.until_phrase("կարելի է ընտրել վերջավոր ենթածածկույթ")
        self.focus(conclusion, frame, BLUE)
        halves = fit(tex(r"[a_n,b_n]\cap E\ne\varnothing,\quad b_n-a_n\to0", 36), 11).move_to([0, -1.1, 0])
        self.until_phrase("Բազմությունն ընդգրկենք հատվածում և կիսենք")
        self.play(FadeIn(halves), run_time=0.7)
        closed_step = fit(tex(r"z_n\in E\cap[a_n,b_n],\quad |z_n-c|\le b_n-a_n\to0"
                             r"\quad\Rightarrow\quad c\in E", 34, BLUE), 12).move_to([0, -2.0, 0])
        self.until_phrase("Ընդհանուր կետը փակության շնորհիվ բազմության մեջ է")
        self.play(FadeIn(closed_step), run_time=0.8)
        self.play(Circumscribe(closed_step, color=BLUE), run_time=0.9)
        compact = label("Կոմպակտություն՝ ամեն բաց ծածկույթից վերջավոր ենթածածկույթ", 26, BLUE).move_to([0, -3.0, 0])
        fit(compact, 12)
        self.until_phrase("Այս հատկությունը կոմպակտությունն է")
        self.play(FadeIn(compact), Wiggle(conclusion, scale_value=1.03), run_time=1)
        self.finish_beat()

    # 10-11: |f(x)-f(alpha)|<1, finite max, then apply the same argument to -f.
    def weierstrass_local(self):
        self.beat("weierstrass_local")
        ax, graph, names = self.function_picture()
        heading = label("Վայերշտրասի առաջին թեորեմը", 28, ORANGE).move_to([0, 2.65, 0])
        self.until_phrase("Կիրառենք լեմման Վայերշտրասի առաջին թեորեմին")
        self.switch(heading, ax, graph, names)
        given = piece(r"f\in C([a,b])", "անընդհատ է", BLUE, 4.1).move_to([4.5, 1.5, 0])
        self.until_phrase("Ֆունկցիան անընդհատ է հատվածում")
        frame = self.focus(given, color=BLUE)
        alpha, delta = 0.5, 0.3
        win = self.fwindow(ax, alpha, delta)
        mark = tex(r"\alpha", 30, BLUE).next_to(ax.c2p(alpha, 0), DOWN, buff=0.12)
        delta_arrow = measure(ax.c2p(alpha, -0.7), ax.c2p(alpha + delta, -0.7), r"\delta_\alpha", BLUE, DOWN)
        self.until_phrase("Ամեն ալֆայի համար ընտրենք դելտա")
        self.play(FadeIn(win), FadeIn(mark), FadeIn(delta_arrow), run_time=0.8)
        strip = self.fband(ax, 1 + alpha, 1)
        one = measure(ax.c2p(0.9, 1 + alpha), ax.c2p(0.9, 2 + alpha), "1", ORANGE, RIGHT)
        local = fit(tex(r"|f(x)-f(\alpha)|<1", 34, ORANGE), 4.1).move_to([4.5, 0.3, 0])
        self.until_phrase("արժեքն ալֆայի արժեքից տարբերվի մեկից ավելի փոքր չափով")
        self.play(FadeIn(strip), FadeIn(one), FadeIn(local), run_time=0.8)
        upper = fit(tex(r"f(x)<f(\alpha)+1", 34), 4.1).move_to([4.5, -0.8, 0])
        self.until_phrase("Ուրեմն արժեքները փոքր են ալֆայի արժեքը գումարած մեկից")
        self.play(FadeIn(upper), Transform(frame, SurroundingRectangle(upper, color=ORANGE, buff=0.12)), run_time=0.7)
        self.play(Wiggle(upper, scale_value=1.08), run_time=0.8)
        self.finish_beat()

    def weierstrass_global(self):
        self.beat("weierstrass_global")
        ax, graph, names = self.function_picture()
        heading = label("Տեղային եզրերից՝ մեկ ընդհանուր եզր", 28, ORANGE).move_to([0, 2.65, 0])
        wins = VGroup(*[self.fwindow(ax, a, 0.3) for a in (0.1, 0.5, 0.9)])
        self.until_phrase("Այդ շրջակայքերը ծածկում են հատվածը")
        self.switch(heading, ax, graph, names, wins)
        chosen = fit(tex(r"\Delta_{\alpha_1},\ldots,\Delta_{\alpha_m}", 34, BLUE), 4.1).move_to([4.5, 1.5, 0])
        self.until_phrase("Բորելի լեմմայով ընտրենք վերջավոր ենթածածկույթ")
        self.play(FadeIn(chosen), Circumscribe(wins, color=BLUE, buff=0.1), run_time=0.9)
        maximum = fit(tex(r"M=\max\{f(\alpha_1)+1,\ldots,f(\alpha_m)+1\}", 38), 11.8).move_to([0, -2.65, 0])
        m = max(1 + a + 1 for a in (0.1, 0.5, 0.9))
        line = DashedLine(ax.c2p(0, m), ax.c2p(1, m), color=ORANGE, stroke_width=3)
        mlab = tex("M", 30, ORANGE).next_to(ax.c2p(0, m), LEFT, buff=0.18)
        self.until_phrase("Արժեքներին գումարենք մեկ և վերցնենք ամենամեծը")
        self.play(FadeIn(maximum), Create(line), FadeIn(mlab), run_time=0.9)
        bound = piece(r"\forall x\in[a,b]:\ f(x)\le M", "ամբողջ հատվածի համար", ORANGE, 4.1).move_to([4.5, -0.1, 0])
        self.until_phrase("Ամեն իքս ընկնում է ընտրված շրջակայքերից մեկի մեջ")
        self.focus(bound)
        self.play(Indicate(graph, color=BLUE, scale_factor=1.03), run_time=0.8)
        lower = fit(tex(r"-f(x)\le L\quad\Rightarrow\quad -L\le f(x)\le M", 36), 11.8).move_to([0, -3.35, 0])
        self.until_phrase("Նույնը կիրառելով ֆունկցիայի հակադիրին")
        self.play(FadeIn(lower), run_time=0.7)
        self.play(Circumscribe(lower, color=ORANGE), run_time=0.8)
        self.finish_beat()

    # 12-15: epsilon/2 locally, half-radius cover, a minimum, and the global quantifiers.
    def cantor_local(self):
        self.beat("cantor_local")
        ax, graph, names = self.function_picture()
        heading = label("Կանտորի թեորեմը", 30, ORANGE).move_to([0, 2.65, 0])
        self.until_phrase("Հիմա Կանտորի թեորեմը")
        self.switch(heading, ax, graph, names)
        er = tex(r"\varepsilon>0", 40, ORANGE).move_to([4.5, 1.7, 0])
        self.until_phrase("Վերցնենք դրական էպսիլոն")
        self.play(FadeIn(er), run_time=0.65)
        a, d = 0.5, 0.32
        win = self.fwindow(ax, a, d)
        delta_arrow = measure(ax.c2p(a, -0.7), ax.c2p(a + d, -0.7), r"\delta_\alpha", BLUE, DOWN)
        self.until_phrase("Ամեն ալֆայի համար կա դելտա")
        self.play(FadeIn(win), FadeIn(delta_arrow), run_time=0.8)
        self.local_delta_arrow = delta_arrow
        strip = self.fband(ax, 1 + a, EPS / 2)
        eps_arrow = measure(ax.c2p(0.9, 1 + a), ax.c2p(0.9, 1 + a + EPS / 2), r"\varepsilon/2", ORANGE, RIGHT)
        local = fit(tex(r"|f(x)-f(\alpha)|<\varepsilon/2", 32, ORANGE), 4.1).move_to([4.5, 0.4, 0])
        self.until_phrase("արժեքներն ալֆայի արժեքից տարբերվում են էպսիլոնի կեսից ավելի փոքր չափով")
        self.play(FadeIn(strip), FadeIn(eps_arrow), FadeIn(local), run_time=0.8)
        p, q = 0.4, 0.68
        pts = VGroup(Dot(ax.c2p(p, 1 + p), color=BLUE), Dot(ax.c2p(q, 1 + q), color=BLUE))
        triangle = fit(MathTex(r"|f(x')-f(x'')|\le", r"|f(x')-f(\alpha)|", r"+", r"|f(\alpha)-f(x'')|",
                               r"<\varepsilon/2+\varepsilon/2=\varepsilon", font_size=34, color=INK), 12)
        triangle[1].set_color(ORANGE)
        triangle[3].set_color(ORANGE)
        triangle[4].set_color(ORANGE)
        triangle.move_to([0, -3.0, 0])
        self.until_phrase("Այդ շրջակայքի երկու կետի արժեքները եռանկյան անհավասարությամբ")
        whole_eps = measure(ax.c2p(0.05, 1 + p), ax.c2p(0.05, 1 + p + EPS), r"\varepsilon", ORANGE, LEFT)
        self.play(FadeIn(pts), FadeIn(triangle), FadeIn(whole_eps), run_time=0.8)
        self.play(Circumscribe(triangle, color=ORANGE), run_time=0.9)
        self.finish_beat()

    def half_cover(self):
        self.beat("half_cover")
        self.until_phrase("Տարբեր ալֆաների դելտաները տարբեր են")
        self.play(Circumscribe(self.local_delta_arrow, color=BLUE, buff=0.12), run_time=0.8)
        nl, ticks = self.number_line(x_range=(-0.4, 1.4, 0.2), length=10, y=-1.4)
        full = VGroup(*[interval(nl, a - d, a + d, 1.9 - i * 0.72) for i, (a, d) in enumerate(zip(CENTRES, RADII))])
        narrow = VGroup(*[interval(nl, a - d / 2, a + d / 2, 1.9 - i * 0.72) for i, (a, d) in enumerate(zip(CENTRES, RADII))])
        formula = tex(r"\Delta_\alpha=(\alpha-\delta_\alpha/2,\alpha+\delta_\alpha/2)", 38, BLUE).move_to([0, 2.7, 0])
        self.until_phrase("Վերցնենք կիսով չափ նեղ միջակայքեր")
        self.switch(nl, ticks, full, formula)
        self.play(Transform(full, narrow), run_time=1.3)
        target = interval(nl, 0, 1, -1.4, closed=True, color=INK)
        self.until_phrase("Դրանք ծածկում են հատվածը")
        self.play(Create(target), run_time=0.7)
        finite = tex(r"[a,b]\subset\Delta_{\alpha_1}\cup\cdots\cup\Delta_{\alpha_m}", 38, BLUE).move_to([0, -2.4, 0])
        self.until_phrase("Բորելի լեմմայով ընտրենք վերջավոր քանակով")
        self.play(FadeIn(finite), Circumscribe(full, color=BLUE), run_time=0.9)
        reserve = label("Կես շառավիղը՝ երկրորդ կետի համար", 26, BLUE).move_to([0, -3.25, 0])
        self.until_phrase("Կես շառավղի պահուստով")
        self.play(FadeIn(reserve), Wiggle(formula, scale_value=1.04), run_time=0.9)
        self.finish_beat()

    def common_delta(self):
        self.beat("common_delta")
        minimum = tex(r"\delta=\min\{\delta_{\alpha_1}/2,\ldots,\delta_{\alpha_m}/2\}>0", 38, BLUE).move_to([0, 2.65, 0])
        nl = NumberLine(x_range=[-0.1, 0.9, 0.1], length=10, include_ticks=False, color=MUTED).move_to([0, -0.15, 0])
        a, d = CENTRES[1], RADII[1]
        xp, xpp, delta = 0.5, 0.65, min(v / 2 for v in RADII)
        outer = interval(nl, a - d, a + d, 1.65)
        inner = interval(nl, a - d / 2, a + d / 2, 0.8)
        self.until_phrase("Ընդհանուր դելտան վերցնենք ընտրված դելտաների կեսերից ամենափոքրը")
        self.switch(minimum, nl, outer, inner)
        pts = VGroup(*[Dot(nl.n2p(v), color=BLUE) for v in (a, xp, xpp)])
        names = VGroup(*[tex(s, 30, BLUE).next_to(nl.n2p(v), DOWN, buff=0.18)
                        for v, s in ((a, r"\alpha_i"), (xp, "x'"), (xpp, "x''"))])
        first = measure(nl.n2p(a) + UP * 0.25, nl.n2p(xp) + UP * 0.25, r"<\delta_{\alpha_i}/2")
        self.until_phrase("Իքս շտրիխը նեղ միջակայքերից մեկում է")
        self.play(FadeIn(VGroup(*pts[:2])), FadeIn(VGroup(*names[:2])), FadeIn(first), run_time=0.8)
        d_arrow = measure(nl.n2p(xp) + DOWN * 1.05, nl.n2p(xp + delta) + DOWN * 1.05, r"\delta", BLUE, DOWN)
        self.until_phrase("Եթե իքս երկու շտրիխը նրանից դելտայից փոքր հեռավորության վրա է")
        self.play(FadeIn(pts[2]), FadeIn(names[2]), FadeIn(d_arrow), run_time=0.8)
        chain = fit(tex(r"|x''-\alpha_i|\le|x''-x'|+|x'-\alpha_i|"
                        r"<\delta+\delta_{\alpha_i}/2\le\delta_{\alpha_i}", 36, BLUE), 12).move_to([0, -2.3, 0])
        self.until_phrase("ալֆայից նրա հեռավորությունը փոքր է համապատասխան դելտայի երկու կեսերի գումարից")
        self.play(FadeIn(chain), run_time=0.8)
        self.play(Circumscribe(outer, color=BLUE), run_time=0.8)
        result = tex(r"|f(x')-f(x'')|<\varepsilon", 40, ORANGE).move_to([0, -3.25, 0])
        self.until_phrase("արժեքները տարբերվում են էպսիլոնից ավելի փոքր չափով")
        self.play(FadeIn(result), Wiggle(result, scale_value=1.12), run_time=1)
        self.finish_beat()

    def cantor_statement(self):
        self.beat("cantor_statement")
        heading = label("Անընդհատ է հատվածում՝ ուրեմն հավասարաչափ անընդհատ է", 26, ORANGE).move_to([0, 2.7, 0])
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.2, 1], x_length=5, y_length=3,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.75, -0.15, 0])
        graph = ax.plot(lambda x: 1 + x, x_range=[0, 1], color=BLUE, stroke_width=4)
        self.until_phrase("Ստացանք հավասարաչափ անընդհատությունը")
        self.switch(heading, ax, graph)
        self.cantor_heading = heading
        rows = [piece(r"\forall\varepsilon>0", "ամեն", ORANGE), piece(r"\exists\delta>0", "գոյություն ունի", BLUE),
                piece(r"\forall x',x''\in[a,b]", "ցանկացած երկու կետ", BLUE),
                piece(r"|x'-x''|<\delta", "եթե", BLUE),
                piece(r"|f(x')-f(x'')|<\varepsilon", "ապա", ORANGE)]
        VGroup(*rows).arrange(DOWN, buff=0.2).move_to([3.15, -0.15, 0])
        band = self.fband(ax, 1.5, EPS)
        eps_arrow = measure(ax.c2p(0.1, 1.5), ax.c2p(0.1, 1.5 + EPS), r"\varepsilon", ORANGE, LEFT)
        self.until_phrase("Ամեն դրական էպսիլոնի համար")
        frame = self.focus(rows[0])
        self.play(FadeIn(band), FadeIn(eps_arrow), run_time=0.6)
        self.until_phrase("գոյություն ունի դրական դելտա")
        frame = self.focus(rows[1], frame, BLUE)
        win = self.fwindow(ax, 0.5, min(v / 2 for v in RADII))
        self.play(FadeIn(win), run_time=0.6)
        self.until_phrase("հատվածի ցանկացած երկու կետի համար")
        frame = self.focus(rows[2], frame, BLUE)
        pts = VGroup(Dot(ax.c2p(0.5, 1.5), color=BLUE), Dot(ax.c2p(0.65, 1.65), color=BLUE))
        self.play(FadeIn(pts), run_time=0.6)
        self.until_phrase("եթե հեռավորությունը փոքր է դելտայից")
        frame = self.focus(rows[3], frame, BLUE)
        self.play(Circumscribe(win, color=BLUE), run_time=0.7)
        self.until_phrase("ապա արժեքները տարբերվում են էպսիլոնից ավելի փոքր չափով")
        self.focus(rows[4], frame)
        self.play(Indicate(graph, color=BLUE, scale_factor=1.05), run_time=0.7)
        note = label("Մեկ դելտա՝ ամբողջ հատվածի համար", 26, BLUE).move_to([0, -3.25, 0])
        self.until_phrase("Դելտան ընտրվում է ամբողջ հատվածի համար")
        self.play(FadeIn(note), Wiggle(rows[1], scale_value=1.1), run_time=1)
        self.finish_beat()

    # 16-19: theorem 3.3, all and only the implications displayed in the book.
    def make_map(self):
        positions = ((0.8, 2.05), (3.25, 2.05), (5.7, 2.05), (3.25, 0.25),
                     (0.8, -1.45), (5.7, -1.45), (5.7, -3.05))
        nodes = VGroup(*[VGroup(Circle(radius=0.29, color=BLUE, stroke_width=2.5), tex(str(i), 30))
                         .move_to([x, y, 0]) for i, (x, y) in enumerate(positions, 1)])
        edges = {}
        for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (6, 7)):
            edges[a, b] = Arrow(nodes[a - 1].get_center(), nodes[b - 1].get_center(), buff=0.36,
                                color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.15)
        return nodes, edges

    def equivalences(self):
        self.beat("equivalences")
        heading = label("Թեորեմ 3.3. Իրական թվերի լրիվությունը", 28, ORANGE).move_to([0, 2.9, 0])
        self.until_phrase("Թեորեմ երեք կետ երեքը")
        self.play(FadeOut(self.cantor_heading), FadeIn(heading), run_time=0.65)
        terms = ("Դեդեկինդի թեորեմը", "Ճշգրիտ եզրերի գոյությունը", "Սահմանափակ մոնոտոն\n" "հաջորդականության սահմանը",
                 "Ներդրված հատվածների լեմման", "Բորելի լեմման", "Բոլցանո-Վայերշտրասի լեմման", "Կոշիի զուգամիտության սկզբունքը")
        items = VGroup(*[VGroup(tex(rf"{i}^\circ", 28, BLUE), fit(label(t, 24), 5.1))
                         .arrange(RIGHT, buff=0.2) for i, t in enumerate(terms, 1)])
        items.arrange(DOWN, buff=0.34, aligned_edge=LEFT).move_to([-3.65, -0.1, 0])
        nodes, edges = self.make_map()
        self.until_phrase("Դեդեկինդի թեորեմը")
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (self.head, heading)],
                  FadeIn(items[0]), FadeIn(nodes[0]), run_time=0.7)
        self.until_phrase("ճշգրիտ եզրերի գոյությունը")
        self.play(FadeIn(items[1]), FadeIn(nodes[1]), run_time=0.6)
        self.until_phrase("սահմանափակ մոնոտոն հաջորդականության սահմանի գոյությունը")
        self.play(FadeIn(items[2]), FadeIn(nodes[2]), run_time=0.6)
        self.until_phrase("ներդրված հատվածների լեմման")
        self.play(FadeIn(items[3]), FadeIn(nodes[3]), run_time=0.6)
        self.until_phrase("Բորելի լեմման")
        self.play(FadeIn(items[4]), FadeIn(nodes[4]), run_time=0.6)
        self.until_phrase("Բոլցանո-Վայերշտրասի լեմման")
        self.play(FadeIn(items[5]), FadeIn(nodes[5]), run_time=0.6)
        self.until_phrase("Կոշիի զուգամիտության սկզբունքը")
        self.play(FadeIn(items[6]), FadeIn(nodes[6]), run_time=0.6)
        self.until_phrase("Սլաքները ցույց են տալիս արդեն անցած ապացույցների կապերը")
        self.play(LaggedStart(*[GrowArrow(e) for e in edges.values()], lag_ratio=0.2), run_time=1.8)
        self.finish_beat()
        self.map_nodes, self.map_edges, self.map_items = nodes, edges, items

    def proof_side(self, heading):
        # Keep the implication map in place. Replace the seven-name legend with the current proof.
        retained = [self.head, *self.map_nodes, *self.map_edges.values()]
        self.play(*[FadeOut(m) for m in self.mobjects if m not in retained], FadeIn(heading), run_time=0.7)

    def map_arrow(self, a, b, curved=False):
        nodes = self.map_nodes
        if curved:
            arrow = CurvedArrow(nodes[a - 1].get_right() + RIGHT * 0.07,
                                nodes[b - 1].get_right() + RIGHT * 0.07, angle=np.pi / 2,
                                color=ORANGE, stroke_width=3, tip_length=0.12)
        else:
            arrow = Arrow(nodes[a - 1].get_center(), nodes[b - 1].get_center(), buff=0.37,
                          color=ORANGE, stroke_width=3, max_tip_length_to_length_ratio=0.15)
        self.map_edges[a, b] = arrow
        self.play(Create(arrow), Wiggle(nodes[a - 1], scale_value=1.15),
                  Wiggle(nodes[b - 1], scale_value=1.15), run_time=1)

    def borel_to_bw(self):
        self.beat("borel_to_bw")
        heading = label("Բորելից՝ Բոլցանո-Վայերշտրաս", 26, ORANGE).move_to([-3.55, 2.35, 0])
        self.until_phrase("Ավելացնենք երեք սլաք")
        self.proof_side(heading)
        self.until_phrase("Նախ՝ Բորելից Բոլցանո-Վայերշտրաս")
        self.map_arrow(5, 6)
        premise = VGroup(label("Ենթադրենք՝ մասնակի սահման", 24, RED), label("գոյություն չունի", 24, RED)).arrange(DOWN, buff=0.1)
        premise.move_to([-3.55, 1.15, 0])
        self.until_phrase("Եթե սահմանափակ հաջորդականության մասնակի սահման գոյություն չունենար")
        self.play(FadeIn(premise), run_time=0.7)
        local = fit(tex(r"\forall x\in[a,b]:\quad\#\{n:x_n\in\Delta_x\}<\infty", 34, BLUE), 5.8).move_to([-3.55, -0.05, 0])
        self.until_phrase("ամեն կետ կունենար վերջավոր թվով անդամ պարունակող շրջակայք")
        self.play(FadeIn(local), run_time=0.7)
        finite = VGroup(tex(r"\#\{n:x_n\in\bigcup_{i=1}^{p}\Delta_{x_i}\}", 32),
                        tex(r"\le k_1+\cdots+k_p<\infty", 32)).arrange(DOWN, buff=0.2)
        fit(finite, 5.8).move_to([-3.55, -1.4, 0])
        self.until_phrase("Վերջավոր ենթածածկույթը կպարունակեր վերջավոր թվով անդամ")
        self.play(FadeIn(finite), run_time=0.7)
        impossible = tex(r"\#\mathbb N=\infty", 40, RED).move_to([-3.55, -2.75, 0])
        self.until_phrase("մինչդեռ պարունակում է ամբողջ հաջորդականությունը")
        self.play(FadeIn(impossible), Circumscribe(finite, color=RED), run_time=0.9)
        self.play(Wiggle(impossible, scale_value=1.12), run_time=0.8)
        self.finish_beat()

    def cauchy_to_nested(self):
        self.beat("cauchy_to_nested")
        heading = label("Կոշիից՝ ներդրված հատվածներ", 26, ORANGE).move_to([-3.55, 2.35, 0])
        self.until_phrase("Երկրորդ սլաքը՝ Կոշիից ներդրված հատվածներ")
        self.proof_side(heading)
        self.map_arrow(7, 4, curved=True)
        bounds = VGroup(tex(r"a_{n+p},a_{n+q}\in[a_n,b_n]", 32, BLUE),
                        tex(r"|a_{n+p}-a_{n+q}|\le b_n-a_n\to0", 32, BLUE)).arrange(DOWN, buff=0.3)
        fit(bounds, 5.8).move_to([-3.55, 0.9, 0])
        self.until_phrase("Ձախ ծայրերի տարբերությունը սահմանափակվում է նախորդ հատվածի երկարությամբ")
        self.play(FadeIn(bounds), run_time=0.7)
        cauchy = label("Ֆունդամենտալ հաջորդականություն", 24, BLUE).move_to([-3.55, -0.4, 0])
        fit(cauchy, 5.8)
        self.until_phrase("ձախ ծայրերը ֆունդամենտալ հաջորդականություն են")
        self.play(FadeIn(cauchy), Circumscribe(bounds, color=BLUE), run_time=0.9)
        left = tex(r"a_n\longrightarrow c", 38, BLUE).move_to([-3.55, -1.4, 0])
        self.until_phrase("Կոշիի սկզբունքով դրանք զուգամիտում են")
        self.play(FadeIn(left), run_time=0.6)
        right = fit(tex(r"b_n=(b_n-a_n)+a_n\to c", 36), 5.8).move_to([-3.55, -2.4, 0])
        self.until_phrase("աջ ծայրերը նույն սահմանին են ձգտում")
        self.play(FadeIn(right), Wiggle(left, scale_value=1.1), run_time=0.9)
        self.finish_beat()

    def nested_to_dedekind(self):
        self.beat("nested_to_dedekind")
        heading = label("Ներդրված հատվածներից՝ Դեդեկինդ", 25, ORANGE).move_to([-3.55, 2.35, 0])
        self.until_phrase("Երրորդը՝ ներդրված հատվածներից Դեդեկինդ")
        self.proof_side(heading)
        self.map_arrow(4, 1)
        cut = tex(r"\alpha_n\in A,\quad\beta_n\in A'", 36, BLUE).move_to([-3.55, 1.45, 0])
        nl = NumberLine(x_range=[0, 1, 0.2], length=5, include_ticks=False, color=MUTED).move_to([-3.55, -0.5, 0])
        self.until_phrase("Հատույթի տարբեր դասերից վերցնենք ծայրակետերը")
        self.play(FadeIn(cut), Create(nl), run_time=0.7)
        intervals = VGroup(*[interval(nl, a, b, 0.6 - i * 0.48, closed=True)
                            for i, (a, b) in enumerate(nested_intervals(4))])
        self.until_phrase("կիսենք հատվածը՝ պահելով տարբեր դասերի պատկանող ծայրերը")
        self.play(LaggedStart(*[Create(b) for b in intervals], lag_ratio=0.2), run_time=1.4)
        shrinking = tex(r"\beta_n-\alpha_n\longrightarrow0", 36).move_to([-3.55, -1.6, 0])
        self.until_phrase("Երկարությունները ձգտում են զրոյի")
        self.play(FadeIn(shrinking), run_time=0.6)
        separation = VGroup(tex(r"\alpha<\gamma\Rightarrow\alpha\in A", 34, BLUE),
                            tex(r"\gamma<\beta\Rightarrow\beta\in A'", 34, BLUE)).arrange(DOWN, buff=0.25)
        separation.move_to([-3.55, -2.65, 0])
        self.until_phrase("Ընդհանուր սահմանը սահմանազատիչ թիվն է")
        self.play(FadeIn(separation), run_time=0.7)
        self.until_phrase("Բոլոր յոթ պնդումները կապվեցին երկու ուղղությամբ")
        self.play(Circumscribe(self.map_nodes, color=ORANGE, buff=0.12), run_time=1)
        self.finish_beat()

    # 20: the last frame is deliberately retained.
    def closing(self):
        self.beat("closing")
        rows = [label("Բաց ծածկույթից՝ վերջավոր ենթածածկույթ", 30, BLUE),
                VGroup(label("Վերջավոր ընտրությունից՝", 28), tex("M", 40, ORANGE),
                       label("կամ", 28), tex(r"\delta", 40, BLUE)).arrange(RIGHT, buff=0.2),
                label("Իրական թվերի լրիվությունը", 30, ORANGE),
                tex(r"1^\circ\Longleftrightarrow2^\circ\Longleftrightarrow3^\circ\Longleftrightarrow4^\circ"
                    r"\Longleftrightarrow5^\circ\Longleftrightarrow6^\circ\Longleftrightarrow7^\circ", 36, BLUE)]
        src = label(SOURCE, 22, MUTED)
        body = VGroup(*rows, src).arrange(DOWN, buff=0.5)
        frame = RoundedRectangle(width=body.width + 0.7, height=body.height + 0.7, corner_radius=0.15,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body), 12.5).move_to([0, -0.15, 0])
        self.until_phrase("Հիշենք գլխավոր գաղափարը")
        self.switch(frame, src)
        self.until_phrase("Բաց ծածկույթից՝ վերջավոր ենթածածկույթ")
        self.play(FadeIn(rows[0]), Circumscribe(rows[0], color=BLUE), run_time=1)
        self.until_phrase("Վերջավոր ընտրությունից՝ մեկ ընդհանուր եզր կամ մեկ ընդհանուր դելտա")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.play(Wiggle(rows[1][1], scale_value=1.3), Wiggle(rows[1][3], scale_value=1.3), run_time=0.9)
        self.until_phrase("իրական թվերի լրիվությունն է")
        self.play(FadeIn(rows[2]), run_time=0.7)
        self.until_phrase("յոթ համարժեք պնդումների")
        self.play(FadeIn(rows[3]), Circumscribe(rows[3], color=BLUE), run_time=1)
        self.finish_beat()
        self.wait(3)
