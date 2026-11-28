"""Narrated video: Stolz's theorem and nested segments (Musoyan, part 1, 2.2.4-2.2.5, theorems 2.2 and 2.3).
The arithmetic means of 1 + 1/n open the question. Local increments, the book's telescoping proof, Cauchy's
arithmetic-mean corollary (2.7), and the 0/0 remark precede the nested-segment lemma: bounded monotone endpoints,
equal limits, existence and uniqueness of the common point. An explicitly additional remark shows why (0, 1/n)
fails. The final card points ahead to Bolzano-Weierstrass. Literal phrase anchors accompany every new picture.

Steps for the owner's synthesis/render pass (from animations/):
    uv run python tools/tts_gemini.py beats narration/stolz_nested.hy.json media/narration/stolz_nested/
    uv run python tools/soften_breaths.py media/narration/stolz_nested/
    uv run python tools/level_narration.py media/narration/stolz_nested/
    uv run manim -qm --disable_caching scenes/stolz_nested_narrated.py StolzNestedNarrated
Expected narration length: about 7.3 minutes, 19 beats; render time has not been measured. No audio is generated
by this module. The manifest is required by NarratedScene, and the final takeaway remains on screen.
"""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, Indicate, LaggedStart, Line, MathTex, NumberLine, RoundedRectangle,
    SurroundingRectangle, Transform, VGroup, Wiggle,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import NMAX, PANEL_X, SequenceLimitNarrated, ctex  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.2.4-2.2.5"
EPS = Fraction(2, 5)


def term(n):
    """The hook's a_n; exact arithmetic also fixes strict boundary comparisons."""
    return 1 + Fraction(1, n)


def partial_sum(n):
    return sum((term(k) for k in range(1, n + 1)), Fraction(0))


def mean(n):
    return partial_sum(n) / n


def endpoints(n):
    """[0,2], [1/2,3/2], [3/4,5/4], ...; length 2^(2-n)."""
    radius = Fraction(1, 2 ** (n - 1))
    return 1 - radius, 1 + radius


class StolzNestedNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "stolz_nested"

    def construct(self):
        head = title("Շտոլցի թեորեմը և ներդրված հատվածների լեմման")
        self.add(head)
        # Each step retains the preceding picture until its first anchored replacement. No end-of-step fade:
        # in particular the final card survives, with no bound-method identity comparison.
        steps = (self.hook, self.increments, self.stolz_statement, self.stolz_proof, self.cauchy_means,
                 self.zero_case, self.nested_picture, self.nested_theorem, self.common_and_unique,
                 self.open_remark, self.closing_card)
        for step in steps:
            step(head)

    def panel(self, mob, y, width=2.6):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def formula(self, source, y, size=38, color=INK, width=12.3):
        return fit(ctex(source, size, color), width).move_to([0, y, 0])

    def focus(self, frame, target, color=ORANGE):
        """Move one visible frame over the currently spoken whole clause."""
        self.play(Transform(frame, SurroundingRectangle(target, color=color, buff=0.12, stroke_width=3)),
                  run_time=0.6)

    def plot_axes(self, head, y_range, y_ticks, name, height=3.0):
        # Plot ends at x=2.3. Even a long band label ends before the panel's left edge x=4.05.
        ax = Axes(x_range=[0, NMAX + 1, 10], y_range=y_range, x_length=8.2, y_length=height,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.5).set_x(-1.8)
        deco = VGroup(*[tex(str(k), 28, MUTED).next_to(ax.c2p(k, y_range[0]), DOWN, buff=0.14)
                        for k in (1, 10, 20, 30, 40)])
        for value, text in y_ticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(0, value), LEFT, buff=0.15))
        names = VGroup(tex("n", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.14),
                       tex(name, 30, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.14))
        return ax, deco, names

    def segment(self, nl, a, b, lift=0, closed=True, color=BLUE):
        p, q = nl.n2p(float(a)) + UP * lift, nl.n2p(float(b)) + UP * lift
        ends = (VGroup(Dot(p, radius=0.055, color=color), Dot(q, radius=0.055, color=color)) if closed else
                VGroup(*[Circle(radius=0.065, color=color, stroke_width=3).set_fill(BG, opacity=1).move_to(v)
                         for v in (p, q)]))
        return VGroup(Line(p, q, color=color, stroke_width=5), ends)

    def interval_board(self):
        nl = NumberLine(x_range=[-0.05, 2.05, 0.5], length=10.5, color=MUTED, include_ticks=False)
        nl.move_to([0, -2.35, 0])
        ticks = VGroup(*[tex(str(k), 28, MUTED).next_to(nl.n2p(k), DOWN, buff=0.15) for k in (0, 2)])
        bars = VGroup(*[self.segment(nl, *endpoints(k), lift=4.15 - 0.66 * (k - 1)) for k in range(1, 7)])
        names = VGroup(*[VGroup(tex(rf"x_{k}", 28, BLUE).next_to(bars[k - 1][1][0], UP, buff=0.12),
                                tex(rf"y_{k}", 28, BLUE).next_to(bars[k - 1][1][1], UP, buff=0.12))
                         for k in range(1, 4)])
        return nl, ticks, bars, names

    # 1: first terms, then the unknown arithmetic-mean limit.
    def hook(self, head):
        self.beat("hook")
        nl = NumberLine(x_range=[0, 2.2, 0.5], length=10.5, color=MUTED, include_ticks=False).move_to([0, 0.7, 0])
        ticks = VGroup(*[tex(str(k), 28, MUTED).next_to(nl.n2p(k), DOWN, buff=0.18) for k in (1, 2)])
        pts = VGroup(*[Dot(nl.n2p(float(term(k))), radius=0.045, color=BLUE) for k in range(1, NMAX + 1)])
        names = VGroup(*[tex(rf"a_{k}", 30, BLUE).next_to(pts[k - 1], UP, buff=0.18) for k in range(1, 4)])
        values = MathTex(r"a_1=2", r"\quad a_2=\frac32", r"\quad a_3=\frac43", font_size=40, color=BLUE)
        values.move_to([0, 2.2, 0])
        self.until_phrase("Վերցնենք հաջորդականություն")
        self.play(Create(nl), FadeIn(ticks), run_time=0.7)
        self.until_phrase("առաջին անդամը երկու է")
        self.play(FadeIn(pts[0]), FadeIn(names[0]), FadeIn(values[0]), run_time=0.6)
        self.until_phrase("երկրորդը՝ երեք երկրորդ")
        self.play(FadeIn(pts[1]), FadeIn(names[1]), FadeIn(values[1]), run_time=0.6)
        self.until_phrase("երրորդը՝ չորս երրորդ")
        self.play(FadeIn(pts[2]), FadeIn(names[2]), FadeIn(values[2]), run_time=0.6)
        general = self.formula(r"a_n=1+\frac1n", -0.6, color=BLUE)
        self.until_phrase("էներորդը՝ մեկ գումարած մեկ բաժանած էն")
        self.play(FadeIn(general), LaggedStart(*[FadeIn(p) for p in pts[3:]], lag_ratio=0.04), run_time=1.5)
        arrow = Arrow(nl.n2p(1.9) + UP * 0.85, nl.n2p(1.03) + UP * 0.85, buff=0, color=BLUE, stroke_width=4)
        one = Circle(radius=0.13, color=ORANGE, stroke_width=4).move_to(nl.n2p(1))
        self.until_phrase("Անդամները ձգտում են մեկի")
        self.play(GrowArrow(arrow), Create(one), run_time=0.9)
        ask = self.formula(r"M_n=\frac{a_1+a_2+\cdots+a_n}{n}\ \longrightarrow\ ?", -2.1, size=46)
        self.until_phrase("Իսկ ինչի՞ է ձգտում նրանց միջին թվաբանականը")
        self.play(FadeIn(ask), run_time=0.8)
        self.until_phrase("Սկզբնական մեծ անդամները")
        self.play(Wiggle(values[0], scale_value=1.25), Circumscribe(ask, color=ORANGE), run_time=1.2)
        self.finish_beat()

    # 2: total ratio versus one step's slope; the staircase uses exact partial sums.
    def increments(self, head):
        self.beat("increments")
        ratio = self.formula(r"M_n=\frac{x_n}{y_n}", 2.25, size=44)
        self.until_phrase("Միջինը գրենք հարաբերության տեսքով")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(ratio), run_time=0.6)
        defs = self.formula(r"x_n=a_1+\cdots+a_n,\qquad y_n=n", 1.05, size=36, color=BLUE)
        self.until_phrase("համարիչը մասնակի գումարն է")
        self.play(FadeIn(defs), run_time=0.7)
        r = fit(tex(r"r_n=\frac{x_n-x_{n-1}}{y_n-y_{n-1}}", 42, BLUE), 5.0).move_to([3.7, -0.55, 0])
        self.until_phrase("հաջորդական անդամների տարբերությունների հարաբերությունը")
        self.play(FadeIn(r), run_time=0.7)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 7.5, 1], x_length=5.4, y_length=2.8, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.4, -1.1, 0])
        names = VGroup(tex("y", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15),
                       tex("x", 30, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.15))
        pts = VGroup(*[Dot(ax.c2p(k, float(partial_sum(k))), radius=0.065, color=BLUE) for k in range(1, 5)])
        self.until_phrase("Պատկերում դա մեկ քայլի")
        self.play(Create(ax), FadeIn(names), FadeIn(pts), run_time=0.8)
        p = ax.c2p(3, float(partial_sum(3)))
        q = ax.c2p(4, float(partial_sum(4)))
        elbow = ax.c2p(4, float(partial_sum(3)))
        vertical = Arrow(elbow, q, buff=0, color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.2)
        horizontal = Arrow(p, elbow, buff=0, color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.2)
        vl = tex(r"x_n-x_{n-1}", 28, BLUE).next_to(vertical, RIGHT, buff=0.16)
        hl = tex(r"y_n-y_{n-1}", 28, BLUE).next_to(horizontal, DOWN, buff=0.2)
        self.until_phrase("ուղղաձիգ աճի")
        self.play(GrowArrow(vertical), FadeIn(vl), run_time=0.7)
        self.until_phrase("հորիզոնական աճի հարաբերությունն է")
        self.play(GrowArrow(horizontal), FadeIn(hl), Circumscribe(r, color=BLUE), run_time=1.0)
        self.finish_beat()

    # 3-4: theorem 2.2, with one moving frame and whole-clause glosses.
    def stolz_statement(self, head):
        self.beat("stolz_growth")
        heading = label("Թեորեմ 2.2. Շտոլցի թեորեմը", 30).move_to([0, 2.55, 0])
        self.until_phrase("Ձևակերպենք գրքի թեորեմ երկու կետ երկուսը")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(heading), run_time=0.6)
        nl = NumberLine(x_range=[0, 5, 1], length=5.0, color=MUTED, include_ticks=False).move_to([-3.6, 0.55, 0])
        pts = VGroup(*[Dot(nl.n2p(k), radius=0.07, color=BLUE) for k in range(1, 4)])
        ynames = VGroup(*[tex(rf"y_{k}", 30, BLUE).next_to(pts[k - 1], DOWN, buff=0.18) for k in range(1, 4)])
        growth = tex(r"y_1<y_2<\cdots<y_n<\cdots", 36, BLUE).move_to([3.2, 1.55, 0])
        gloss = label("եթե", 22, MUTED).next_to(growth, DOWN, buff=0.18)
        frame = SurroundingRectangle(growth, color=ORANGE, buff=0.12, stroke_width=3)
        self.until_phrase("հայտարարի հաջորդականությունը խիստ աճում է")
        self.play(FadeIn(growth), FadeIn(gloss), Create(frame), Create(nl),
                  LaggedStart(*[FadeIn(VGroup(p, t)) for p, t in zip(pts, ynames)], lag_ratio=0.3), run_time=1.4)
        divergent = tex(r"y_n\to+\infty", 38, BLUE).move_to([3.2, 0.25, 0])
        to_inf = Arrow(nl.n2p(3.2) + UP * 0.45, nl.n2p(4.8) + UP * 0.45, color=BLUE, buff=0, stroke_width=4)
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(FadeIn(divergent), GrowArrow(to_inf), run_time=0.7)
        self.focus(frame, divergent)
        positive = tex(r"y_n-y_{n-1}>0", 38, BLUE).move_to([0, -1.2, 0])
        self.until_phrase("հաջորդական տարբերությունները դրական են")
        self.play(FadeIn(positive), run_time=0.6)
        arbitrary = label("համարիչը՝ կամայական հաջորդականություն", 26).move_to([0, -2.4, 0])
        self.until_phrase("Համարիչից մոնոտոնություն չենք պահանջում")
        self.play(FadeIn(arbitrary), run_time=0.6)
        self.until_phrase("անհավասարության նշանը չի փոխվում")
        self.play(Wiggle(positive, scale_value=1.15), run_time=1.0)
        self.finish_beat()

        self.beat("stolz_limit")
        hypothesis = fit(tex(r"\frac{x_n-x_{n-1}}{y_n-y_{n-1}}\to a", 40, BLUE), 5.8).move_to([0, -0.85, 0])
        conclusion = tex(r"\frac{x_n}{y_n}\to a", 44, BLUE).move_to([0, -2.35, 0])
        if_word = label("եթե", 22, MUTED).next_to(hypothesis, LEFT, buff=0.4)
        then_word = label("ապա", 22, MUTED).next_to(conclusion, LEFT, buff=0.4)
        self.until_phrase("Եթե տարբերությունների հարաբերությունը ձգտում է ա-ին")
        self.play(FadeOut(positive), FadeOut(arbitrary), FadeIn(hypothesis), FadeIn(if_word), run_time=0.7)
        self.focus(frame, hypothesis)
        self.until_phrase("ապա սկզբնական հարաբերությունն էլ է ձգտում ա-ին")
        self.play(FadeIn(conclusion), FadeIn(then_word), run_time=0.6)
        self.focus(frame, conclusion, BLUE)
        self.play(Wiggle(conclusion, scale_value=1.15), run_time=0.8)
        cases = tex(r"a\in\mathbb{R}\cup\{-\infty,+\infty\}", 32).move_to([-3.5, 1.65, 0])
        self.until_phrase("Ա-ն կարող է լինել վերջավոր թիվ")
        self.play(FadeIn(cases), run_time=0.6)
        self.until_phrase("անվերջ բաժանած անվերջ անորոշության")
        self.play(Circumscribe(hypothesis, color=BLUE), run_time=1.0)
        finite = label("Ապացույց՝ վերջավոր սահմանի համար", 24, MUTED).move_to([0, -3.25, 0])
        self.until_phrase("Ապացուցենք վերջավոր դեպքը")
        self.play(FadeIn(finite), run_time=0.6)
        self.finish_beat()

    # 5-8: the finite-limit proof, equations (2.6) and its epsilon conclusion.
    def stolz_proof(self, head):
        self.beat("local_bound")
        ax, deco, names = self.plot_axes(head, [0.65, 2.15, 0.5], (), "r_n", height=2.65)
        pts = self.dots(ax, lambda k: float(term(k)))
        pts.remove(pts[0])  # r_n uses x_{n-1}; no x_0 or y_0 is assumed.
        r = self.panel(tex(r"r_n=\frac{x_n-x_{n-1}}{y_n-y_{n-1}}", 32, BLUE), 2.0)
        er = self.panel(ctex(r"\varepsilon>0", 36), 0.65)
        self.until_phrase("Վերցնենք ցանկացած դրական էպսիլոն")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(er), run_time=0.8)
        self.until_phrase("Տարբերությունների հարաբերությունը")
        self.play(FadeIn(pts), FadeIn(r), run_time=0.6)
        a_line = VGroup(DashedLine(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=2),
                       tex("a", 30, ORANGE).next_to(ax.c2p(0, 1), LEFT, buff=0.15))
        half = float(EPS / 2)
        b = self.band(ax, 1, half)
        measures = VGroup(*[DoubleArrow(ax.c2p(10, 1), ax.c2p(10, 1 + sign * half), buff=0,
                                       color=ORANGE, stroke_width=4, tip_length=0.08) for sign in (-1, 1)])
        measure_label = tex(r"\varepsilon/2", 30, ORANGE).next_to(measures, RIGHT, buff=0.18)
        self.until_phrase("ա-ից տարբերվում է էպսիլոնի կեսից ավելի փոքր չափով")
        self.play(FadeIn(b), Create(a_line), Create(measures), FadeIn(measure_label), run_time=0.9)
        self.until_phrase("Ցույց տանք շերտն ու կես էպսիլոնի չափը")
        self.play(Circumscribe(measures, color=ORANGE), run_time=0.9)
        n0 = next(k for k in range(2, NMAX) if term(k) - 1 < EPS / 2)
        marker = self.n_marker(ax, n0, 0.65, 2.15, label_n=False)
        nlab = tex("n_0", 30, BLUE).next_to(ax.c2p(n0, 2.15), RIGHT, buff=0.1).shift(DOWN * 0.2)
        judged = self.dots(ax, lambda k: float(term(k)), 1, half, n0)
        judged.remove(judged[0])
        local = self.formula(r"k\ge n_0\quad\Rightarrow\quad a-\varepsilon/2<r_k<a+\varepsilon/2", -1.2)
        self.until_phrase("Ընտրենք էն զրո համարը")
        self.play(FadeIn(marker), FadeIn(nlab), FadeOut(pts), FadeIn(judged), FadeIn(local), run_time=0.8)
        self.until_phrase("բոլոր հարաբերությունները շերտի մեջ են")
        halo = self.glow(judged, color=ORANGE)
        self.play(FadeIn(halo), run_time=0.5)
        self.play(FadeOut(halo), run_time=0.5)
        example = self.formula(r"r_k=a_k=1+1/k", -2.6, size=34, color=BLUE)
        self.until_phrase("Պատկերում մեր օրինակն է")
        self.play(FadeIn(example), run_time=0.6)
        self.finish_beat()

        self.beat("telescope")
        multiplied = self.formula(
            r"(a-\varepsilon/2)(y_k-y_{k-1})<x_k-x_{k-1}<(a+\varepsilon/2)(y_k-y_{k-1})", 2.0, size=34)
        self.until_phrase("Բազմապատկենք հայտարարի դրական տարբերությամբ")
        self.fade_all(keep=[head, local], run_time=0.4)
        self.play(FadeOut(local), FadeIn(multiplied), run_time=0.7)
        telescope = MathTex(r"x_{n_0+1}", r"-x_{n_0}", r"+x_{n_0+2}", r"-x_{n_0+1}", r"+\cdots+",
                            r"x_n", r"-x_{n-1}", font_size=38, color=BLUE)
        fit(telescope, 12.2).move_to([0, 0.45, 0])
        indices = self.formula(r"k=n_0+1,\ldots,n", 1.05, size=30, color=MUTED)
        self.until_phrase("Հետո գումարենք անհավասարությունները")
        self.play(FadeIn(indices), FadeIn(telescope), run_time=0.8)
        strikes = VGroup(*[Line(telescope[i].get_corner(DOWN + LEFT), telescope[i].get_corner(UP + RIGHT),
                                color=MUTED, stroke_width=4) for i in (0, 3)])
        self.until_phrase("Միջանկյալ անդամները կրճատվում են")
        self.play(Create(strikes), run_time=0.8)
        result = self.formula(r"=x_n-x_{n_0}", -0.6, size=42, color=BLUE)
        summed = self.formula(
            r"(a-\varepsilon/2)(y_n-y_{n_0})<x_n-x_{n_0}<(a+\varepsilon/2)(y_n-y_{n_0})", -2.05, size=34)
        self.until_phrase("մնում են միայն վերջին և սկզբնական անդամների տարբերությունները")
        self.play(FadeIn(result), FadeIn(summed), run_time=0.8)
        self.until_phrase("Այս տելեսկոպիկ գումարն է")
        self.play(Circumscribe(summed, color=ORANGE), run_time=1.0)
        self.finish_beat()

        self.beat("divide")
        positive = self.formula(r"y_n>0", 2.25, color=BLUE)
        gloss = label("բավական մեծ համարներից հետո", 24, MUTED).next_to(positive, DOWN, buff=0.18)
        left = ctex(r"(a-\varepsilon/2)\left(1-\frac{y_{n_0}}{y_n}\right)+\frac{x_{n_0}}{y_n}", 34)
        mid = tex(r"<\frac{x_n}{y_n}<", 38, BLUE)
        right = ctex(r"\frac{x_{n_0}}{y_n}+(a+\varepsilon/2)\left(1-\frac{y_{n_0}}{y_n}\right)", 34)
        division = fit(VGroup(left, mid, right).arrange(RIGHT, buff=0.15), 12.3).move_to([0, 0.35, 0])
        self.until_phrase("Բաժանենք իգրեկ էն-ի վրա")
        self.fade_all(keep=[head, summed], run_time=0.4)
        self.play(FadeOut(summed), FadeIn(positive), FadeIn(gloss), run_time=0.6)
        self.until_phrase("Մեր հարաբերությունը հայտնվում է երկու եզրի միջև")
        self.play(FadeIn(division), run_time=0.9)
        small = MathTex(r"\frac{x_{n_0}}{y_n}", r"\longrightarrow0", r"\qquad\frac{y_{n_0}}{y_n}",
                        r"\longrightarrow0", font_size=42, color=INK).move_to([0, -1.65, 0])
        self.until_phrase("այս երկու կոտորակները")
        self.play(FadeIn(small[0]), FadeIn(small[2]), run_time=0.7)
        self.until_phrase("Համարիչները ֆիքսված են")
        self.play(Wiggle(VGroup(small[0], small[2]), scale_value=1.12), run_time=0.8)
        self.until_phrase("երկուսն էլ ձգտում են զրոյի")
        self.play(FadeIn(small[1]), FadeIn(small[3]), run_time=0.6)
        self.finish_beat()

        self.beat("stolz_finish")
        lim_left = ctex(r"L_n\to a-\varepsilon/2", 40).move_to([-3.0, 0.35, 0])
        lim_right = ctex(r"U_n\to a+\varepsilon/2", 40).move_to([3.0, 0.35, 0])
        self.until_phrase("Ստորին եզրը ձգտում է ա հանած կես էպսիլոնի")
        self.play(FadeOut(division), FadeOut(small), FadeIn(lim_left), run_time=0.7)
        self.until_phrase("իսկ վերինը՝ ա գումարած կես էպսիլոնի")
        self.play(FadeIn(lim_right), run_time=0.6)
        ax, deco, names = self.plot_axes(head, [0.5, 2.1, 0.5], ((1, "a"),), "x_n/y_n", height=3.1)
        n1 = 1  # L_n = (1-eps/2) + [x_n0-(1-eps/2)y_n0]/n > 1-eps, for all n>0.
        correction = partial_sum(n0) - (1 + EPS / 2) * n0
        n2 = math.floor(correction / (EPS / 2)) + 1
        big_n = max(n1, n2, n0)
        view = self.dots(ax, lambda k: float(mean(k)), 1, float(EPS), big_n)
        band = self.band(ax, 1, float(EPS))
        measure = DoubleArrow(ax.c2p(23, 1), ax.c2p(23, 1 + float(EPS)), buff=0,
                              color=ORANGE, stroke_width=4, tip_length=0.1)
        ml = tex(r"\varepsilon", 30, ORANGE).next_to(measure, RIGHT, buff=0.15)
        result = self.formula(r"n>N\quad\Rightarrow\quad\left|\frac{x_n}{y_n}-a\right|<\varepsilon", -2.15)
        self.until_phrase("հարաբերությունն ա-ից տարբերվում է էպսիլոնից ավելի փոքր չափով")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(band), FadeIn(view),
                  Create(measure), FadeIn(ml), FadeIn(result), run_time=1.0)
        mk = self.n_marker(ax, big_n, 0.5, 2.1)
        choose = self.formula(r"N=\max\{N_1,N_2,n_0\}", -3.15, size=34)
        self.until_phrase("Մեծ էն-ն ընտրենք")
        self.play(FadeIn(mk), FadeIn(choose), run_time=0.7)
        self.until_phrase("Սա սահմանի սահմանումն է")
        self.play(Circumscribe(result, color=BLUE), run_time=1.0)
        self.finish_beat()

    # 9: the book's corollary, (2.7); then the hook's answer.
    def cauchy_means(self, head):
        self.beat("cauchy_means")
        heading = label("Հետևանք. Կոշիի թեորեմը", 30).move_to([0, 2.55, 0])
        given = tex(r"a_n\to a", 40, BLUE).move_to([-3.7, 1.3, 0])
        implication = tex(r"\Longrightarrow", 40).move_to([-1.5, 1.3, 0])
        average = tex(r"\frac{a_1+\cdots+a_n}{n}\to a", 42, BLUE).move_to([2.3, 1.3, 0])
        self.until_phrase("Գրքի հետևանքը Կոշիի թեորեմն է")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(heading), run_time=0.6)
        self.until_phrase("եթե անդամները ձգտում են ա-ին")
        self.play(FadeIn(given), run_time=0.6)
        frame = SurroundingRectangle(given, color=ORANGE, buff=0.12)
        self.play(Create(frame), run_time=0.5)
        self.until_phrase("նրանց միջին թվաբանականն էլ է ձգտում ա-ին")
        self.play(FadeIn(implication), FadeIn(average), run_time=0.6)
        self.focus(frame, average, BLUE)
        defs = self.formula(r"x_n=a_1+\cdots+a_n,\qquad y_n=n", -0.15, color=BLUE)
        self.until_phrase("Համարիչը նշանակենք անդամների գումարով")
        self.play(FadeIn(defs), run_time=0.7)
        difference = self.formula(r"\frac{x_n-x_{n-1}}{y_n-y_{n-1}}=\frac{a_n}{1}=a_n\to a", -1.5)
        self.until_phrase("Տարբերությունների հարաբերությունը հենց էներորդ անդամն է")
        self.play(FadeIn(difference), run_time=0.8)
        answer = self.formula(r"a_n=1+1/n\quad\Rightarrow\quad M_n\to1", -2.95, size=42, color=BLUE)
        self.until_phrase("Մեր օրինակում միջինը ձգտում է մեկի")
        self.play(FadeIn(answer), Wiggle(average, scale_value=1.1), run_time=1.0)
        self.finish_beat()

    # 10-11: the 0/0 exercise on printed p.47; non-strict inequalities after the m-limit are deliberate.
    def zero_case(self, head):
        self.beat("zero_version")
        heading = VGroup(label("Գրքի դիտողությունը՝", 28), tex(r"0/0", 42, BLUE)).arrange(RIGHT, buff=0.3)
        heading.move_to([0, 2.5, 0])
        self.until_phrase("Գիրքն առաջարկում է նաև զրո բաժանած զրո տարբերակը")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(heading), run_time=0.6)
        ax = Axes(x_range=[0, 13, 2], y_range=[-0.1, 1.1, 0.5], x_length=5.5, y_length=2.8, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.5, 0.2, 0])
        py = VGroup(*[Circle(radius=0.06, color=BLUE, stroke_width=3).set_fill(BG, opacity=1)
                     .move_to(ax.c2p(k, 1 / k)) for k in range(1, 13)])
        px = VGroup(*[Dot(ax.c2p(k, 0.5 / k ** 2), radius=0.045, color=BLUE) for k in range(1, 13)])
        zero = tex("0", 28, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        nname = tex("n", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        ycond = tex(r"y_1>y_2>\cdots>0,\quad y_n\to0", 34, BLUE).move_to([3.1, 1.2, 0])
        xcond = tex(r"x_n\to0", 36, BLUE).move_to([3.1, 0.1, 0])
        if_word = label("եթե", 22, MUTED).next_to(ycond, DOWN, buff=0.15)
        self.until_phrase("հայտարարը խիստ նվազում է դեպի զրո")
        self.play(Create(ax), FadeIn(zero), FadeIn(nname), FadeIn(py), FadeIn(ycond), FadeIn(if_word), run_time=0.8)
        frame = SurroundingRectangle(ycond, color=ORANGE, buff=0.12)
        self.play(Create(frame), run_time=0.5)
        self.until_phrase("համարիչը նույնպես ձգտում է զրոյի")
        self.play(FadeIn(px), FadeIn(xcond), run_time=0.6)
        self.focus(frame, xcond)
        r = fit(tex(r"\frac{x_n-x_{n+1}}{y_n-y_{n+1}}\to a", 38, BLUE), 5.2).move_to([3.1, -1.1, 0])
        self.until_phrase("ընթացիկ ու հաջորդ անդամների տարբերությունների հարաբերությունը ձգտում է ա-ին")
        self.play(FadeIn(r), run_time=0.7)
        self.focus(frame, r)
        conclusion = tex(r"\frac{x_n}{y_n}\to a", 42, BLUE).move_to([3.1, -2.5, 0])
        then_word = label("ապա", 22, MUTED).next_to(conclusion, LEFT, buff=0.35)
        self.until_phrase("ապա սկզբնական հարաբերությունն էլ է ձգտում ա-ին")
        self.play(FadeIn(conclusion), FadeIn(then_word), run_time=0.6)
        self.focus(frame, conclusion, BLUE)
        self.until_phrase("Համարիչի զրոյի ձգտելու պայմանն այստեղ անհրաժեշտ է")
        self.play(Wiggle(xcond, scale_value=1.2), run_time=1.0)
        self.finish_beat()

        self.beat("zero_proof")
        local = self.formula(r"a-\varepsilon/2<\frac{x_k-x_{k+1}}{y_k-y_{k+1}}<a+\varepsilon/2\qquad(k\ge n_0)", 2.05)
        self.until_phrase("Հարաբերությունը սեղմենք")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(local), run_time=0.7)
        summed = self.formula(
            r"(a-\varepsilon/2)(y_n-y_{n+m})<x_n-x_{n+m}<(a+\varepsilon/2)(y_n-y_{n+m})", 0.55, size=34)
        indices = self.formula(r"k=n,\ldots,n+m-1,\qquad n\ge n_0", 1.2, size=30, color=MUTED)
        self.until_phrase("Գումարենք ընթացիկ համարից սկսած")
        self.play(FadeIn(indices), FadeIn(summed), run_time=0.8)
        vanishing = self.formula(r"m\to\infty:\quad x_{n+m}\to0,\quad y_{n+m}\to0", -0.6, size=36, color=BLUE)
        self.until_phrase("Քայլերի թիվը ձգտեցնենք անվերջության")
        self.play(FadeIn(vanishing), run_time=0.7)
        bound = self.formula(r"(a-\varepsilon/2)y_n\le x_n\le(a+\varepsilon/2)y_n", -1.65)
        self.until_phrase("Ստացվում է ոչ խիստ անհավասարություն")
        self.play(FadeIn(bound), Circumscribe(bound, color=ORANGE), run_time=1.0)
        done = self.formula(r"\left|\frac{x_n}{y_n}-a\right|\le\varepsilon/2<\varepsilon", -2.95, size=42)
        self.until_phrase("կես էպսիլոնը փոքր է էպսիլոնից")
        self.play(FadeIn(done), run_time=0.7)
        self.play(Wiggle(done, scale_value=1.1), run_time=0.8)
        self.finish_beat()

    # 12: closed segments, in order, at their true endpoint positions.
    def nested_picture(self, head):
        self.beat("nested_picture")
        nl, ticks, bars, names = self.interval_board()
        self.until_phrase("Հիմա մեկ այլ պատկեր՝ ներդրված հատվածներ")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(Create(nl), FadeIn(ticks), run_time=0.7)
        self.until_phrase("Առաջին հատվածը զրոյից երկուսն է")
        self.play(FadeIn(bars[0]), FadeIn(names[0]), run_time=0.6)
        self.until_phrase("երկրորդը՝ մեկ երկրորդից երեք երկրորդը")
        self.play(FadeIn(bars[1]), FadeIn(names[1]), run_time=0.6)
        self.until_phrase("երրորդը՝ երեք չորրորդից հինգ չորրորդը")
        self.play(FadeIn(bars[2]), FadeIn(names[2]), run_time=0.6)
        self.until_phrase("Ամեն հաջորդ հատված պարունակվում է նախորդի մեջ")
        self.play(LaggedStart(*[FadeIn(b) for b in bars[3:]], lag_ratio=0.35), run_time=1.5)
        length = self.formula(r"y_n-x_n=2^{2-n}\to0", -3.25, size=36, color=ORANGE)
        self.until_phrase("երկարությունները ձգտում են զրոյի")
        self.play(FadeIn(length), run_time=0.7)
        self.until_phrase("հատվածները սեղմվում են մեկ ընդհանուր կետի շուրջ")
        self.play(Wiggle(bars[-1], scale_value=1.15), Circumscribe(length, color=ORANGE), run_time=1.0)
        self.finish_beat()

    # 13-15: theorem 2.3; bounded monotone endpoints, then equality of the two limits.
    def nested_theorem(self, head):
        self.beat("nested_statement")
        heading = label("Թեորեմ 2.3. Ներդրված հատվածների լեմման", 28).move_to([0, 2.65, 0])
        self.until_phrase("Թեորեմ երկու կետ երեքը")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(heading), run_time=0.6)
        ax = Axes(x_range=[0, 9, 2], y_range=[-0.15, 2.15, 0.5], x_length=5.8, y_length=3.1,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.15, 0.25, 0])
        px = VGroup(*[Dot(ax.c2p(k, float(endpoints(k)[0])), radius=0.065, color=BLUE) for k in range(1, 9)])
        py = VGroup(*[Circle(radius=0.07, color=BLUE, stroke_width=3).set_fill(BG, opacity=1)
                     .move_to(ax.c2p(k, float(endpoints(k)[1]))) for k in range(1, 9)])
        names = VGroup(tex("n", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.14),
                       tex("x_1", 28, BLUE).next_to(px[0], DOWN, buff=0.18),
                       tex("y_1", 28, BLUE).next_to(py[0], UP, buff=0.18))
        left_condition = tex(r"x_n\uparrow", 38, BLUE).move_to([1.6, 1.55, 0])
        right_condition = tex(r"y_n\downarrow", 38, BLUE).move_to([4.55, 1.55, 0])
        row = VGroup(left_condition, right_condition)
        gloss_if = label("եթե", 22, MUTED).move_to([3.1, 0.95, 0])
        self.until_phrase("ձախ ծայրակետերի հաջորդականությունն աճող է")
        self.play(Create(ax), FadeIn(names[:1]), FadeIn(px), FadeIn(names[1]), FadeIn(left_condition), FadeIn(gloss_if), run_time=0.8)
        frame = SurroundingRectangle(left_condition, color=ORANGE, buff=0.12, stroke_width=3)
        self.play(Create(frame), run_time=0.5)
        self.until_phrase("աջ ծայրակետերինը՝ նվազող")
        self.play(FadeIn(py), FadeIn(names[2]), FadeIn(right_condition), run_time=0.7)
        self.focus(frame, right_condition)
        order = tex(r"x_n<y_n", 38, BLUE).move_to([3.1, 0.25, 0])
        gap = DoubleArrow(ax.c2p(2, float(endpoints(2)[0])), ax.c2p(2, float(endpoints(2)[1])), buff=0,
                          color=ORANGE, stroke_width=4, tip_length=0.09)
        self.until_phrase("ձախ ծայրակետը միշտ փոքր է աջից")
        self.play(FadeIn(order), Create(gap), run_time=0.7)
        self.focus(frame, order)
        length = tex(r"y_n-x_n\to0", 38, ORANGE).move_to([3.1, -0.9, 0])
        self.until_phrase("նրանց տարբերությունը ձգտում է զրոյի")
        self.play(FadeIn(length), run_time=0.6)
        self.focus(frame, length)
        conclusion = tex(r"x_n\to c,\qquad y_n\to c", 38, BLUE).move_to([3.1, -2.15, 0])
        gloss_then = label("ապա", 22, MUTED).next_to(conclusion, DOWN, buff=0.18)
        self.until_phrase("ապա երկուսն էլ զուգամետ են և ունեն նույն սահմանը")
        self.play(FadeIn(conclusion), FadeIn(gloss_then), run_time=0.7)
        self.focus(frame, conclusion, BLUE)
        nonstrict = label("աճող և նվազող՝ ոչ պարտադիր խիստ", 24, MUTED).move_to([-3.5, -2.45, 0])
        self.until_phrase("Աճն ու նվազումը պարտադիր չէ, որ խիստ լինեն")
        self.play(FadeIn(nonstrict), run_time=0.6)
        self.finish_beat()

        self.beat("nested_bounded")
        bound_x = tex(r"x_n<y_n\le y_1", 38, BLUE).move_to([3.1, 1.5, 0])
        bound_y = tex(r"x_1\le x_n<y_n", 38, BLUE).move_to([3.1, 0.1, 0])
        upper = VGroup(DashedLine(ax.c2p(0, 2), ax.c2p(9, 2), color=MUTED, stroke_width=2),
                       tex("y_1", 28, MUTED).next_to(ax.c2p(9, 2), RIGHT, buff=0.14))
        lower = VGroup(DashedLine(ax.c2p(0, 0), ax.c2p(9, 0), color=MUTED, stroke_width=2),
                       tex("x_1", 28, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.14))
        self.until_phrase("Ձախ ծայրակետերն աճում են")
        self.play(FadeOut(heading), FadeOut(row), FadeOut(gloss_if), FadeOut(order), FadeOut(length),
                  FadeOut(conclusion), FadeOut(gloss_then), FadeOut(nonstrict), FadeOut(frame), FadeOut(gap),
                  FadeIn(bound_x), Create(upper), run_time=0.8)
        self.play(Indicate(px, color=BLUE, scale_factor=1.08), run_time=0.8)
        self.until_phrase("Աջ ծայրակետերը նվազում են")
        self.play(FadeIn(bound_y), Create(lower), Indicate(py, color=BLUE, scale_factor=1.08), run_time=0.8)
        monotone = label("Մոնոտոն և սահմանափակ", 28).move_to([3.1, -1.1, 0])
        self.until_phrase("Մոնոտոն հաջորդականությունների թեորեմով")
        self.play(FadeIn(monotone), run_time=0.6)
        separate = tex(r"x_n\to c,\qquad y_n\to c_1", 38, BLUE).move_to([3.1, -2.2, 0])
        self.until_phrase("Նրանց սահմանները նշանակենք ցե և ցե մեկ")
        self.play(FadeIn(separate), run_time=0.7)
        self.finish_beat()

        self.beat("nested_equal")
        eq = fit(MathTex(r"0=\lim_{n\to\infty}(y_n-x_n)", r"=c_1-c", font_size=38, color=INK), 6.4)
        eq.move_to([3.25, 1.5, 0])
        self.until_phrase("Օգտագործենք երկարության պայմանը")
        self.play(FadeOut(bound_x), FadeOut(bound_y), FadeOut(monotone), FadeOut(separate), FadeOut(upper),
                  FadeOut(lower), run_time=0.5)
        self.until_phrase("Ծայրակետերի տարբերության սահմանը զրո է")
        self.play(FadeIn(eq[0]), run_time=0.7)
        self.until_phrase("ցե մեկ հանած ցե")
        self.play(FadeIn(eq[1]), run_time=0.6)
        common = tex(r"c_1=c", 48, BLUE).move_to([3.1, 0, 0])
        self.until_phrase("Ուրեմն ցե մեկն ու ցե-ն հավասար են")
        self.play(FadeIn(common), run_time=0.7)
        self.play(Wiggle(common, scale_value=1.15), run_time=0.8)
        limit = VGroup(DashedLine(ax.c2p(0, 1), ax.c2p(9, 1), color=ORANGE, stroke_width=2.5),
                       tex("c", 30, ORANGE).next_to(ax.c2p(9, 1), RIGHT, buff=0.14))
        approaches = VGroup(Arrow(ax.c2p(3, float(endpoints(3)[0])), ax.c2p(6, 1), buff=0.05, color=BLUE),
                            Arrow(ax.c2p(3, float(endpoints(3)[1])), ax.c2p(6, 1), buff=0.05, color=BLUE))
        self.until_phrase("Ծայրակետերը մոտենում են իրար")
        self.play(Create(limit), GrowArrow(approaches[0]), GrowArrow(approaches[1]), run_time=0.9)
        shrinking = DoubleArrow(ax.c2p(2, float(endpoints(2)[0])), ax.c2p(2, float(endpoints(2)[1])),
                                buff=0, color=ORANGE, stroke_width=4, tip_length=0.09)
        self.until_phrase("նրանց միջև եղած բացը ձգտում է զրոյի")
        self.play(Create(shrinking), run_time=0.5)
        for k in (3, 4, 5, 6):
            new = DoubleArrow(ax.c2p(k, float(endpoints(k)[0])), ax.c2p(k, float(endpoints(k)[1])),
                              buff=0, color=ORANGE, stroke_width=4, tip_length=0.09)
            self.play(Transform(shrinking, new), run_time=0.5)
        self.until_phrase("Այս պայմանը նույնացնում է երկու սահմանները")
        self.play(Circumscribe(eq, color=ORANGE), run_time=1.0)
        self.finish_beat()

    # 16-17: membership in every closed segment, then uniqueness by a distance estimate.
    def common_and_unique(self, head):
        self.beat("common_point")
        nl, ticks, bars, names = self.interval_board()
        self.until_phrase("Երկրաչափորեն")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(Create(nl), FadeIn(ticks), FadeIn(bars), FadeIn(names), run_time=0.7)
        point = Dot(nl.n2p(1), radius=0.085, color=ORANGE)
        cname = tex("c", 32, ORANGE).next_to(point, DOWN, buff=0.18)
        guide = DashedLine(nl.n2p(1), nl.n2p(1) + UP * 4.15, color=ORANGE, stroke_width=2, dash_length=0.1)
        self.until_phrase("գոյություն ունի ընդհանուր կետ")
        self.play(FadeIn(point), FadeIn(cname), Create(guide), run_time=0.7)
        self.until_phrase("Ֆիքսենք որևէ հատված")
        self.play(Circumscribe(bars[2], color=ORANGE, buff=0.12), run_time=1.0)
        fixed = self.formula(r"m\ge n:\quad x_n\le x_m<y_m\le y_n", 2.7, size=36)
        self.until_phrase("Հաջորդ հատվածների ծայրակետերն այդ հատվածի մեջ են")
        self.play(FadeIn(fixed), Indicate(bars[3:], color=BLUE, scale_factor=1.02), run_time=0.8)
        membership = self.formula(r"x_n\le c\le y_n", 2.7, size=40, color=BLUE)
        self.until_phrase("Սահմանի անցնելով")
        self.play(FadeOut(fixed), FadeIn(membership), run_time=0.7)
        all_segments = self.formula(r"\forall n:\quad c\in[x_n,y_n]", -3.25, size=38, color=BLUE)
        self.until_phrase("ցե-ն պատկանում է բոլոր հատվածներին")
        self.play(FadeIn(all_segments), Wiggle(point, scale_value=1.5), run_time=1.0)
        self.finish_beat()

        self.beat("unique_point")
        question = tex(r"d\ne c\ ?", 36).move_to([-3.7, 2.7, 0])
        self.until_phrase("Կարո՞ղ է երկրորդ ընդհանուր կետ լինել")
        self.play(FadeOut(membership), FadeIn(question), run_time=0.6)
        candidate = Fraction(7, 5)
        dpoint = Dot(nl.n2p(float(candidate)), radius=0.085, color=BLUE)
        dname = tex("d", 32, BLUE).next_to(dpoint, DOWN, buff=0.18)
        dguide = DashedLine(dpoint.get_center(), dpoint.get_center() + UP * 4.15, color=BLUE, stroke_width=2)
        distance = DoubleArrow(nl.n2p(1) + UP * 5.05, nl.n2p(float(candidate)) + UP * 5.05,
                               color=ORANGE, buff=0, stroke_width=4, tip_length=0.12)
        dl = tex(r"|c-d|", 32, ORANGE).next_to(distance, RIGHT, buff=0.2)
        self.until_phrase("դե-ն նույնպես պատկանում է բոլոր հատվածներին")
        self.play(FadeIn(dpoint), FadeIn(dname), Create(dguide), run_time=0.7)
        inequality = self.formula(r"0\le|c-d|\le y_n-x_n\to0", -3.25, size=38)
        self.until_phrase("Ցե-ի և դե-ի հեռավորությունը")
        self.play(Create(distance), FadeIn(dl), FadeOut(all_segments), FadeIn(inequality), run_time=0.8)
        rejecting = next(k for k in range(1, 7) if endpoints(k)[1] - endpoints(k)[0] < abs(candidate - 1))
        halo = Circle(radius=0.18, color=RED, stroke_width=5).set_fill(RED, opacity=0.25).move_to(dpoint)
        self.until_phrase("երկարությունները ձգտում են զրոյի")
        self.play(dpoint.animate.set_color(RED), dname.animate.set_color(RED), dguide.animate.set_color(RED),
                  FadeIn(halo), Circumscribe(bars[rejecting - 1], color=ORANGE), run_time=1.0)
        self.until_phrase("դե-ն հավասար է ցե-ին")
        equal = tex(r"d=c", 42, BLUE).move_to(question)
        self.play(FadeOut(question), FadeOut(dpoint), FadeOut(dname), FadeOut(dguide), FadeOut(halo),
                  FadeOut(distance), FadeOut(dl), FadeIn(equal), run_time=0.8)
        self.until_phrase("ընդհանուր կետը ճիշտ մեկն է")
        self.play(Wiggle(equal, scale_value=1.15), Circumscribe(point, color=ORANGE), run_time=1.0)
        self.finish_beat()
        self._common_picture = (nl, ticks, bars, names, point, cname, guide)

    # 18: an additional remark, not attributed to the supplied textbook pages.
    def open_remark(self, head):
        self.beat("open_remark")
        heading = label("Լրացուցիչ դիտողություն. բաց միջակայքեր", 28).move_to([0, 2.65, 0])
        self.until_phrase("Լրացուցիչ դիտողություն")
        self.fade_all(keep=[head, *self._common_picture], run_time=0.3)
        self.play(FadeIn(heading), run_time=0.6)
        nl = NumberLine(x_range=[-0.2, 1.1, 0.5], length=10.4, color=MUTED, include_ticks=False)
        nl.move_to([0, -1.6, 0])
        ticks = VGroup(*[tex(str(k), 28, MUTED).next_to(nl.n2p(k), DOWN, buff=0.18) for k in (0, 1)])
        interval = self.segment(nl, 0, 1, lift=1.9, closed=False)
        formula = self.formula(r"I_n=(0,1/n)", 1.55, size=38, color=BLUE)
        nesting = self.formula(r"I_{n+1}\subset I_n,\qquad |I_n|=1/n\to0", 1.55, size=34)
        read = tex(r"I_1=(0,1)", 34, BLUE).move_to([0, -0.5, 0])
        self.until_phrase("Վերցնենք զրոյից մինչև մեկ բաժանած էն բաց միջակայքերը")
        self.fade_all(keep=[head, heading], run_time=0.4)
        self.play(Create(nl), FadeIn(ticks), FadeIn(interval), FadeIn(formula), FadeIn(read), run_time=0.8)
        measure = DoubleArrow(nl.n2p(0) + UP * 2.6, nl.n2p(1) + UP * 2.6, buff=0,
                              color=ORANGE, stroke_width=4, tip_length=0.1)
        measure_name = tex("1/n", 30, ORANGE).next_to(measure, RIGHT, buff=0.18)
        self.until_phrase("Դրանք ներդրված են, և երկարությունները ձգտում են զրոյի")
        self.play(FadeOut(formula), FadeIn(nesting), Create(measure), FadeIn(measure_name), run_time=0.8)
        question = label("Կա՞ ընդհանուր կետ", 28).move_to([0, -2.7, 0])
        self.until_phrase("Կա՞ որևէ ընդհանուր կետ")
        self.play(FadeIn(question), run_time=0.6)
        zero_halo = Circle(radius=0.18, color=RED, stroke_width=5).set_fill(RED, opacity=0.25).move_to(interval[1][0])
        nonpositive = self.formula(r"t\le0\quad\Rightarrow\quad t\notin I_1", -2.7, size=36, color=RED)
        self.until_phrase("Զրոն ու բացասական կետերը բացառված են")
        self.play(FadeOut(question), FadeIn(nonpositive), FadeIn(zero_halo), run_time=0.7)
        t = Fraction(3, 4)
        candidate = VGroup(Dot(nl.n2p(float(t)) + UP * 1.9, radius=0.085, color=BLUE))
        candidate.add(tex("t", 32, BLUE).next_to(candidate[0], UP, buff=0.18))
        criterion = self.formula(r"t>0:\quad n>1/t\quad\Rightarrow\quad 1/n<t", -2.7, size=36)
        self.until_phrase("Ցանկացած դրական կետի համար")
        self.play(FadeOut(nonpositive), FadeOut(zero_halo), FadeIn(candidate), FadeIn(criterion), run_time=0.7)
        self.until_phrase("ընտրենք էն-ը նրա հակադարձից մեծ")
        # The old interval contains the chosen t. Only then choose the narrower one that rejects it.
        # No per-frame MathTex: two exact, static cross-fades accompany the candidate sweep.
        for t in (Fraction(3, 4), Fraction(1, 5)):
            containing_n = max(1, math.ceil(1 / t) - 1)
            wide = self.segment(nl, 0, Fraction(1, containing_n), lift=1.9, closed=False)
            good_read = tex(rf"n={containing_n},\quad t\in I_n", 34, BLUE).move_to(read)
            new_candidate = VGroup(Dot(nl.n2p(float(t)) + UP * 1.9, radius=0.085, color=BLUE))
            new_candidate.add(tex("t", 32, BLUE).next_to(new_candidate[0], UP, buff=0.18))
            wide_measure = DoubleArrow(nl.n2p(0) + UP * 2.6, nl.n2p(1 / containing_n) + UP * 2.6,
                                       buff=0, color=ORANGE, stroke_width=4, tip_length=0.1)
            self.play(Transform(interval, wide), Transform(candidate, new_candidate), FadeOut(read),
                      FadeIn(good_read), Transform(measure, wide_measure),
                      measure_name.animate.next_to(wide_measure, RIGHT, buff=0.18), run_time=0.45)
            read = good_read
            rejecting_n = math.ceil(2 / t)
            narrow = self.segment(nl, 0, Fraction(1, rejecting_n), lift=1.9, closed=False)
            bad_read = tex(rf"n={rejecting_n},\quad t\notin I_n", 34, RED).move_to(read)
            halo = Circle(radius=0.18, color=RED, stroke_width=5).set_fill(RED, opacity=0.25).move_to(candidate[0])
            narrow_measure = DoubleArrow(nl.n2p(0) + UP * 2.6, nl.n2p(1 / rejecting_n) + UP * 2.6,
                                         buff=0, color=ORANGE, stroke_width=4, tip_length=0.1)
            self.play(Transform(interval, narrow), candidate.animate.set_color(RED), FadeOut(read),
                      FadeIn(bad_read), FadeIn(halo), Transform(measure, narrow_measure),
                      measure_name.animate.next_to(narrow_measure, RIGHT, buff=0.18), run_time=0.55)
            self.play(FadeOut(halo), run_time=0.25)
            read = bad_read
        self.until_phrase("այդ միջակայքն արդեն չի պարունակում կետը")
        self.play(Wiggle(read, scale_value=1.12), run_time=0.8)
        empty = self.formula(r"\bigcap_{n=1}^{\infty}(0,1/n)=\varnothing", -2.7, size=42, color=RED)
        self.until_phrase("Հատումը դատարկ է")
        self.play(FadeOut(criterion), FadeIn(empty), run_time=0.7)
        self.finish_beat()

    # 19: the two ideas in the plot's colours; the final frame is intentionally retained.
    def closing_card(self, head):
        self.beat("closing")
        rows = [VGroup(label("Շտոլցի թեորեմ", 28), tex(r"y_{n+1}>y_n,\quad y_n\to+\infty", 36, BLUE)).arrange(RIGHT, buff=0.5),
                tex(r"\frac{x_n-x_{n-1}}{y_n-y_{n-1}}\to a\quad\Longrightarrow\quad\frac{x_n}{y_n}\to a", 40, BLUE),
                tex(r"[x_{n+1},y_{n+1}]\subset[x_n,y_n],\quad y_n-x_n\to0", 36, BLUE),
                tex(r"\bigcap_{n=1}^{\infty}[x_n,y_n]=\{c\}", 40, ORANGE),
                label("Հաջորդ կիրառությունը՝ Բոլցանո-Վայերշտրասի լեմմա", 26, BLUE)]
        body = VGroup(*rows).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fit(body, 11.5).move_to([0, -0.05, 0])
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.65,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        src = fit(label(SOURCE, 22, MUTED), 12.0).move_to([0, -3.35, 0])
        self.until_phrase("Հիշենք երկու գաղափար")
        self.fade_all(keep=[head], run_time=0.4)
        self.play(FadeIn(frame), FadeIn(src), run_time=0.7)
        self.until_phrase("Շտոլցի թեորեմում ստուգում ենք հայտարարի պայմանը")
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.play(Circumscribe(rows[0][1], color=BLUE), run_time=0.8)
        self.until_phrase("հետո անցնում տարբերությունների հարաբերությանը")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.play(Wiggle(rows[1], scale_value=1.06), run_time=0.8)
        self.until_phrase("Ներդրված հատվածները, որոնց երկարությունները ձգտում են զրոյի")
        self.play(FadeIn(rows[2]), run_time=0.7)
        self.until_phrase("ունեն ճիշտ մեկ ընդհանուր կետ")
        self.play(FadeIn(rows[3]), run_time=0.7)
        self.play(Circumscribe(rows[3], color=ORANGE), run_time=0.9)
        self.until_phrase("Բոլցանո-Վայերշտրասի լեմմայի ապացույցում")
        self.play(FadeIn(rows[4]), run_time=0.7)
        self.play(Indicate(rows[4], color=BLUE, scale_factor=1.05), run_time=0.8)
        self.finish_beat()
        self.wait(3)
