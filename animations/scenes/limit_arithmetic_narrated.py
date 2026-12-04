"""Narrated properties and arithmetic of sequence limits, with numbered examples and staged proofs.

Convergence implies boundedness; infinitesimals; arithmetic; geometric sums; indeterminate forms;
inequalities and squeezing. The opening sum is answered by normalising its two bounds line by line.
Symbolic theorem diagrams illustrate the assumptions; they are not additional worked examples.

Owner review of 2026-12-04: gentle emphasis, axis ticks, spoken formulas, intuition before calculations,
and the inequality proof from its assumptions. Unchanged narration beats reuse their existing clips.

Steps (from animations/, after regenerating only changed/new narration clips):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/limit_arithmetic.hy.json media/narration/limit_arithmetic/
    uv run python tools/soften_breaths.py media/narration/limit_arithmetic/
    uv run python tools/level_narration.py media/narration/limit_arithmetic/
    uv run python tools/render_check.py scenes/limit_arithmetic_narrated.py LimitArithmeticNarrated
Length follows the narration; this revision has not been voiced or rendered. Previous version: 6:00,
5.3 min to render at -ql on one core. No render-time estimate is claimed for this revision.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Brace, Circle, Circumscribe, Create, Cross, DashedLine, DashedVMobject,
    Dot, DoubleArrow, FadeIn, FadeOut, FadeTransform, GrowArrow, GrowFromCenter, Indicate, LaggedStart, Line,
    MathTex, RoundedRectangle, SurroundingRectangle, Transform, ValueTracker, VGroup, VMobject, always_redraw,
)

from _analysis import BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from narration import soft_wiggle  # noqa: E402
from sequence_limit_narrated import NMAX, SequenceLimitNarrated, ctex, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.1.2-2.1.7"
PANEL_X = 5.2


def hook_sum(n):
    return sum(1 / math.sqrt(n * n + k) for k in range(1, n + 1))


def hook_low(n):
    return n / math.sqrt(n * n + n)


def hook_high(n):
    return n / math.sqrt(n * n + 1)


class LimitArithmeticNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "limit_arithmetic"

    def construct(self):
        head = title("Հաջորդականության սահմանի հատկությունները")
        self.add(head)
        steps = (self.hook, self.bounded, self.infinitesimal, self.sum_small, self.bounded_small, self.large,
                 self.arithmetic, self.geometric, self.zero_zero, self.inf_inf, self.inequality, self.squeeze,
                 self.back_and_answer, self.closing_card)
        for i, step in enumerate(steps):
            step(head)
            if i < len(steps) - 1:
                self.fade_all(keep=[head])

    def seq_axes(self, head, y_range, y_labels=(), y_length=3.45, digits=None, on_axis=True):
        """Local layout: ticked x-axis, readable numbers, and a separate 3.1-unit panel.

        The base helper keeps its old default for other videos. This scene always uses on_axis=True.
        Band/limit labels go at true heights on the left, away from the panel and n.
        """
        if not on_axis:
            raise ValueError("this scene uses tick labels on the axis")
        ax = Axes(x_range=[0, NMAX + 1, 5], y_range=y_range, x_length=8.6, y_length=y_length, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.6).set_x(-1.55)
        deco = VGroup()
        axis_y = min(max(0, y_range[0]), y_range[1])
        for n in (1, 10, 20, 30, 40):
            p = ax.c2p(n, axis_y)
            deco.add(Line(p + DOWN * 0.06, p + UP * 0.06, color=MUTED, stroke_width=2),
                     tex(str(n), 28, MUTED).next_to(p, DOWN, buff=0.14))
        for v in y_labels:
            s = dec(v, digits) if digits is not None else (str(int(v)) if float(v).is_integer() else dec(v))
            deco.add(self.y_tick(ax, v, s))
        names = VGroup(tex("n", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15).shift(DOWN * 0.35),
                       tex("x_n", 30, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.12))
        return ax, deco, names

    def y_tick(self, ax, v, text, color=MUTED):
        p = ax.c2p(0, v)
        return VGroup(Line(p + LEFT * 0.07, p + RIGHT * 0.07, color=color, stroke_width=2),
                      tex(text, 28, color).next_to(p, LEFT, buff=0.15))

    def panel(self, mob, y):
        return fit(mob, 3.0).move_to([PANEL_X, y, 0])

    def footer(self, mob, y=-2.25):
        return fit(mob, 12.4).move_to([0, y, 0])

    def tag(self, number):
        return self.panel(label(f"Օրինակ {number}", 28, MUTED), 2.65)

    def focus(self, mob, frame=None, color=INK):
        """Move a single active-piece frame; callers keep their phrase anchors literal."""
        box = SurroundingRectangle(mob, color=color, buff=0.12, stroke_width=3)
        if frame is None:
            self.play(Create(box), run_time=0.65)
            return box
        self.play(Transform(frame, box), run_time=0.65)
        return frame

    def marker(self, ax, n, y0, y1, name="N"):
        m = self.n_marker(ax, n, y0, y1, label_n=False)
        m.add(tex(name, 28, BLUE).next_to(ax.c2p(n, y1), RIGHT, buff=0.08).shift(DOWN * 0.25))
        return m

    def eps_measure(self, ax, a, eps, name=r"\varepsilon"):
        arrows = VGroup(*[Arrow(ax.c2p(28, a), ax.c2p(28, a + s * eps), buff=0, color=ORANGE,
                                stroke_width=4, max_tip_length_to_length_ratio=0.2) for s in (-1, 1)])
        labs = VGroup(*[tex(name, 28, ORANGE).next_to(ar, RIGHT, buff=0.1) for ar in arrows])
        return VGroup(arrows, labs)

    def poly(self, ax, f, color=INK):
        path = VMobject(stroke_color=color, stroke_width=1.5, stroke_opacity=0.6)
        path.set_points_as_corners([ax.c2p(k, f(k)) for k in range(1, NMAX + 1)])
        return path

    def coloured_dots(self, ax, f, color, radius=0.05):
        return VGroup(*[Dot(ax.c2p(k, f(k)), radius=radius, color=color) for k in range(1, NMAX + 1)])

    def hook_formula(self, size=44):
        m = MathTex(r"z_n=", r"\frac{1}{\sqrt{n^2+1}}", r"+", r"\frac{1}{\sqrt{n^2+2}}",
                    r"+\dots+", r"\frac{1}{\sqrt{n^2+n}}", font_size=size, color=INK)
        for i in (1, 3, 5):
            m[i].set_color(BLUE)
        return fit(m, 11.8)

    def hook(self, head):
        self.beat("hook")
        z = self.hook_formula().move_to([0, 1.15, 0])
        brace = Brace(VGroup(*z[1:]), DOWN, buff=0.2, color=INK)
        count = VGroup(tex("n", 34), label("գումարելի", 28)).arrange(RIGHT, buff=0.15).next_to(brace, DOWN, buff=0.15)
        self.until_phrase("Օրինակ մեկ")
        self.play(FadeIn(z), FadeIn(self.tag(1)), GrowFromCenter(brace), FadeIn(count), run_time=0.9)
        self.until_phrase("Կոտորակների համարիչը մեկ է")
        frame = self.focus(z[1], color=BLUE)
        self.until_phrase("հաջորդներում մեկին փոխարինում են")
        self.focus(z[3], frame, BLUE)
        self.until_phrase("մինչև էն")
        self.focus(z[5], frame, BLUE)
        self.until_phrase("Գումարելին մոտավորապես մեկ բաժանած էն է")
        approx = VGroup(*[tex(r"\approx\frac1n", 32, ORANGE).next_to(z[i], UP, buff=0.25) for i in (1, 3, 5)])
        self.play(FadeOut(frame), LaggedStart(*[FadeIn(a) for a in approx], lag_ratio=0.25), run_time=1.1)
        self.until_phrase("դրանց թիվն աճում է")
        self.play(soft_wiggle(count), run_time=1.3)
        ask = tex(r"z_n\to\ ?", 46).move_to([0, -2.35, 0])
        self.until_phrase("Ինչի՞ է ձգտում գումարը")
        self.play(FadeIn(ask), run_time=0.7)
        self.play(soft_wiggle(ask), run_time=1.3)
        self.finish_beat()

    def bounded(self, head):
        self.beat("bounded")
        # A schematic convergent sequence; a and the finite prefix remain symbolic on screen.
        f = lambda k: 1 + 2.6 * (-1) ** k / k
        y0, y1 = -2.0, 2.7
        ax, deco, names = self.seq_axes(head, [y0, y1, 1], on_axis=True)
        pts = self.dots(ax, f)
        given = self.panel(tex(r"x_n\to a", 36, BLUE), 1.9)
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(given), FadeIn(pts), run_time=1.0)
        self.until_phrase("Զուգամետ հաջորդականությունը սահմանափակ է")
        self.play(Circumscribe(given, color=BLUE, buff=0.12), run_time=1.0)
        self.until_phrase("Էպսիլոնը մեկ է")
        band, measure = self.band(ax, 1, 1), self.eps_measure(ax, 1, 1)
        ticks = VGroup(self.y_tick(ax, 0, "a-1", ORANGE), self.y_tick(ax, 1, "a"), self.y_tick(ax, 2, "a+1", ORANGE))
        er = self.panel(tex(r"\varepsilon=1", 34, ORANGE), 1.0)
        self.play(FadeIn(band), FadeIn(measure), FadeIn(ticks), FadeIn(er), run_time=0.9)
        self.until_phrase("գոյություն ունի մեծ էն")
        mk, judged = self.marker(ax, 2, y0, y1), self.dots(ax, f, 1, 1, 2)
        self.play(FadeOut(measure), FadeIn(mk), FadeOut(pts), FadeIn(judged), run_time=0.9)
        self.until_phrase("Նախորդները վերջավոր քանակով են")
        rings = VGroup(*[Circle(radius=0.15, color=INK, stroke_width=3).move_to(ax.c2p(k, f(k))) for k in (1, 2)])
        self.play(Create(rings), run_time=0.7)
        self.play(soft_wiggle(rings), run_time=1.3)
        low = self.footer(tex(r"m=\min\{a-1,x_1,\ldots,x_N\}", 34), -1.85)
        high = self.footer(tex(r"M=\max\{a+1,x_1,\ldots,x_N\}", 34), -2.5)
        rule = self.footer(tex(r"m\le x_n\le M", 38, BLUE), -3.2)
        self.until_phrase("նվազագույնն")
        self.play(FadeIn(low), run_time=0.7)
        frame = self.focus(low)
        self.until_phrase("առավելագույնը")
        self.play(FadeIn(high), run_time=0.7)
        self.focus(high, frame)
        self.until_phrase("սահմանափակում են բոլորին")
        bounds = VGroup(*[Line(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=INK, stroke_width=3)
                          for v in (min(0, f(1), f(2)), max(2, f(1), f(2)))])
        self.play(Create(bounds), FadeIn(rule), FadeOut(frame), run_time=0.8)
        self.play(Circumscribe(rule, color=BLUE), run_time=1.0)
        self.finish_beat()

    def infinitesimal(self, head):
        self.beat("infinitesimal")
        a = 1.5
        f = lambda k: a + 0.9 * (-1) ** k / k
        ax, deco, names = self.seq_axes(head, [-1, 2.6, 0.5], on_axis=True)
        deco.add(self.y_tick(ax, 0, "0"), self.y_tick(ax, a, "a"))
        lab = self.panel(VGroup(label("անվերջ փոքր", 28, ORANGE), tex(r"\alpha_n\to0", 36, BLUE))
                         .arrange(DOWN, buff=0.2), 1.9)
        self.until_phrase("Զրոյին ձգտող հաջորդականությունն անվերջ փոքր է")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(lab), run_time=1.0)
        shift = ValueTracker(0)
        pts = always_redraw(lambda: self.coloured_dots(ax, lambda k: f(k) - shift.get_value(), BLUE))
        band = always_redraw(lambda: self.band(ax, a - shift.get_value(), 0.3))
        eq = self.footer(MathTex(r"x_n\to a", r"\iff", r"x_n-a\to0", font_size=40, color=INK))
        self.until_phrase("Իքս էն անդամը ձգտում է ա-ին")
        self.play(FadeIn(pts), FadeIn(band), FadeIn(eq[0]), run_time=0.8)
        self.until_phrase("իքս էն հանած ա-ն ձգտում է զրոյի")
        self.play(FadeIn(eq[1]), FadeIn(eq[2]), run_time=0.8)
        self.until_phrase("Պատկերում ա-ն դրական է")
        positive = self.panel(tex("a>0", 32, MUTED), 0.7)
        self.play(FadeIn(positive), run_time=0.6)
        self.until_phrase("ա-ով իջնելիս")
        arrow = Arrow(ax.c2p(24, a), ax.c2p(24, 0), buff=0, color=BLUE, stroke_width=4)
        self.play(GrowArrow(arrow), shift.animate.set_value(a), run_time=2.4)
        self.until_phrase("Ընդհանուր դեպքում ա-ն ցանկացած թիվ է")
        general = self.panel(tex(r"a\in\mathbb{R}", 32, INK), 0.7)
        self.play(FadeTransform(positive, general), Circumscribe(eq, color=ORANGE), run_time=1.0)
        self.finish_beat()

    def sum_small(self, head):
        self.beat("sum_small")
        al = lambda k: 0.9 * (-1) ** k / k
        be = lambda k: 0.6 / math.sqrt(k)
        y0, y1 = -0.95, 0.75
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.25], on_axis=True)
        deco.add(self.y_tick(ax, 0, "0"))
        pa, pb = self.coloured_dots(ax, al, BLUE), self.coloured_dots(ax, be, INK)
        legend = self.panel(MathTex(r"\alpha_n", r",\quad\beta_n", font_size=36, color=INK), 1.9)
        legend[0].set_color(BLUE)
        self.until_phrase("Երկու անվերջ փոքրերի գումարը")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(pa), FadeIn(pb), FadeIn(legend), run_time=1.0)
        half = self.band(ax, 0, 0.15)
        half_tick = self.y_tick(ax, 0.15, r"\varepsilon/2", ORANGE)
        measure = self.eps_measure(ax, 0, 0.15, r"\varepsilon/2")
        self.until_phrase("Վերցնենք էպսիլոն")
        er = self.panel(tex(r"\varepsilon>0", 34, ORANGE), 0.9)
        self.play(FadeIn(half), FadeIn(half_tick), FadeIn(er), FadeIn(measure), run_time=0.9)
        m1, m2 = self.marker(ax, 6, y0, y1, "N_1"), self.marker(ax, 16, y0, y1, "N_2")
        c1 = self.footer(tex(r"n>N_1:\quad |\alpha_n|<\varepsilon/2", 34), -1.9)
        c2 = self.footer(tex(r"n>N_2:\quad |\beta_n|<\varepsilon/2", 34), -2.55)
        self.until_phrase("Առաջինը որոշ համարից հետո մոդուլով փոքր է էպսիլոնի կեսից")
        self.play(FadeOut(measure), FadeIn(m1), FadeIn(c1), run_time=0.8)
        frame = self.focus(c1, color=BLUE)
        self.until_phrase("երկրորդը՝ մեկ այլ համարից հետո")
        self.play(FadeIn(m2), FadeIn(c2), run_time=0.8)
        self.focus(c2, frame, BLUE)
        self.until_phrase("Այդ երկու համարներից մեծից հետո")
        nm = self.panel(ctex(r"N=\max\{N_1,N_2\}", 32), -0.2)
        self.play(FadeIn(nm), Circumscribe(m2[1], color=BLUE), run_time=0.9)
        self.until_phrase("երկուսն էլ փոքր են էպսիլոնի կեսից")
        self.play(Indicate(VGroup(*pa[16:], *pb[16:]), color=ORANGE, scale_factor=1.1), run_time=1.1)
        self.until_phrase("ուրեմն գումարը՝ էպսիլոնից")
        total = self.dots(ax, lambda k: al(k) + be(k), 0, 0.3, 16)
        proof = self.footer(MathTex(r"|\alpha_n+\beta_n|\le|\alpha_n|+|\beta_n|",
                                    r"<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}", r"=\varepsilon",
                                    font_size=34, color=INK), -3.25)
        proof[1:].set_color(ORANGE)
        self.play(Transform(half, self.band(ax, 0, 0.3)), FadeOut(half_tick),
                  FadeIn(self.y_tick(ax, 0.3, r"\varepsilon", ORANGE)), FadeOut(pa), FadeOut(pb), FadeIn(total),
                  FadeOut(frame), FadeIn(proof[0]), run_time=0.8)
        self.play(FadeIn(proof[1]), run_time=0.7)
        self.play(FadeIn(proof[2]), run_time=0.6)
        self.play(Circumscribe(proof, color=ORANGE), run_time=1.0)
        self.finish_beat()

    def bounded_small(self, head):
        self.beat("bounded_small")
        ax, deco, names = self.seq_axes(head, [-1.25, 1.25, 0.5], (-1, 0, 1), on_axis=True)
        rule = self.footer(MathTex(r"|u_n|\le L,\quad\alpha_n\to0", r"\Rightarrow u_n\alpha_n\to0",
                                   font_size=36, color=INK), -1.85)
        self.until_phrase("Սահմանափակ հաջորդականության և անվերջ փոքրի")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(rule[0]), run_time=0.9)
        self.until_phrase("արտադրյալն անվերջ փոքր է")
        self.play(FadeIn(rule[1]), run_time=0.7)
        self.until_phrase("Օրինակ երկու")
        self.play(FadeIn(self.tag(2)), run_time=0.6)
        name = self.panel(tex(r"x_n=\frac{(-1)^n}{n}", 36, BLUE), 1.7)
        self.until_phrase("իքս էն անդամի համարիչը")
        self.play(FadeIn(name), run_time=0.7)
        pts = self.dots(ax, lambda k: (-1) ** k / k)
        firsts = self.footer(MathTex(r"x_1=-1", r",\quad x_2=\frac12", r",\quad x_3=-\frac13",
                                     font_size=34, color=BLUE), -2.5)
        self.until_phrase("Առաջին անդամները՝ մինուս մեկ")
        self.play(FadeIn(pts[0]), FadeIn(firsts[0]), run_time=0.7)
        self.until_phrase("մեկ երկրորդ")
        self.play(FadeIn(pts[1]), FadeIn(firsts[1]), run_time=0.7)
        self.until_phrase("մինուս մեկ երրորդ")
        self.play(FadeIn(pts[2]), FadeIn(firsts[2]), FadeIn(pts[3:]), run_time=0.8)
        self.until_phrase("ինչո՞ւ զրո")
        why = self.panel(tex(r"|x_n|=\frac1n", 34), 0.5)
        envs = VGroup(*[DashedVMobject(ax.plot(lambda x, s=s: s / x, x_range=[1, NMAX + 1],
                                              color=ORANGE, stroke_width=3), num_dashes=40) for s in (-1, 1)])
        self.play(Create(envs), FadeIn(why), run_time=1.1)
        self.until_phrase("Մեծ էն-ը՝")
        proof = self.footer(ctex(r"N=[1/\varepsilon]+1,\quad n>N\Rightarrow |x_n|=1/n<\varepsilon", 34), -3.25)
        self.play(FadeIn(proof), run_time=0.8)
        self.play(Circumscribe(proof, color=ORANGE), run_time=1.0)
        self.finish_beat()

    def large(self, head):
        self.beat("large")
        d1 = tex(r"|x_n|\to\infty", 40).move_to([0, 2.15, 0])
        self.until_phrase("Անվերջ մեծի մոդուլը ձգտում է անվերջության")
        self.play(FadeIn(d1), run_time=0.8)
        d2 = tex(r"|x_n|\to\infty\iff\frac1{x_n}\to0", 40).move_to(d1)
        self.until_phrase("հակադարձը՝ զրոյի, և հակառակը")
        self.play(FadeTransform(d1, d2), run_time=0.8)
        self.until_phrase("Հակադարձի համար դիտարկենք զրոյից տարբեր անդամները")
        condition = tex(r"n>N_0:\quad x_n\ne0", 30, MUTED).move_to([0, 1.3, 0])
        self.play(FadeIn(condition), run_time=0.7)
        self.until_phrase("Օրինակ երեք")
        self.play(FadeIn(self.tag(3)), run_time=0.5)
        axes, points = [], []
        for cx, f, top, yvals, nm in ((-3.4, lambda k: k * k, 105, (0, 50, 100), r"x_n=n^2"),
                                     (3.4, lambda k: 1 / (k * k), 1.05, (0, 0.5, 1), r"1/x_n=1/n^2")):
            ax = Axes(x_range=[0, 11, 1], y_range=[0, top, top / 2], x_length=5.1, y_length=2.45, tips=False,
                      axis_config={"color": MUTED, "include_ticks": False}).move_to([cx, -0.6, 0])
            deco = VGroup(*[self.y_tick(ax, v, str(v).replace(".", "{,}")) for v in yvals])
            for n in (1, 5, 10):
                p = ax.c2p(n, 0)
                deco.add(Line(p + DOWN * 0.06, p + UP * 0.06, color=MUTED),
                         tex(str(n), 28, MUTED).next_to(p, DOWN, buff=0.15))
            deco.add(tex("n", 28, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.12))
            name = tex(nm, 34, BLUE).next_to(ax, DOWN, buff=0.65)
            pts = VGroup(*[Dot(ax.c2p(k, f(k)), radius=0.06, color=BLUE) for k in range(1, 11)])
            axes.append(VGroup(ax, deco, name))
            points.append(pts)
        self.until_phrase("իքս էն անդամը էն քառակուսին է")
        self.play(FadeIn(axes[0]), run_time=0.9)
        self.until_phrase("հակադարձը՝ մեկ բաժանած էն քառակուսի")
        self.play(FadeIn(axes[1]), run_time=0.9)
        firsts = self.footer(tex(r"1,4,9,\ldots\qquad 1,\frac14,\frac19,\ldots", 32), -3.35)
        self.until_phrase("մեկ, չորս, ինը")
        self.play(LaggedStart(*[FadeIn(p) for p in points[0]], lag_ratio=0.16), run_time=1.5)
        self.until_phrase("մեկ, մեկ չորրորդ, մեկ իններորդ")
        self.play(LaggedStart(*[FadeIn(p) for p in points[1]], lag_ratio=0.16), FadeIn(firsts), run_time=1.5)
        self.until_phrase("Քառակուսիները գերազանցում են ցանկացած թիվ")
        self.play(Circumscribe(axes[0][2], color=BLUE), run_time=1.0)
        self.until_phrase("հակադարձները՝ ձգտում զրոյի")
        self.play(Circumscribe(axes[1][2], color=ORANGE), run_time=1.0)
        self.finish_beat()

    def arithmetic(self, head):
        self.beat("arithmetic")
        given = tex(r"x_n\to a,\quad y_n\to b", 40, BLUE)
        rows = [tex(r"x_n\pm y_n\to a\pm b", 40), tex(r"x_ny_n\to ab", 40),
                MathTex(r"\frac{x_n}{y_n}\to\frac ab", r",\quad y_n\ne0,\ b\ne0", font_size=40, color=INK)]
        rows[2][1].set_color(ORANGE)
        items = [label("Թեորեմ 1.3", 30, ORANGE), given, *rows]
        body = VGroup(*items).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        glosses = [label(s, 22, MUTED).next_to(m, LEFT, buff=0.4) for s, m in
                   (("եթե", given), ("ապա", rows[0]), ("ապա", rows[1]), ("ապա", rows[2]))]
        content = VGroup(body, *glosses)
        frame = RoundedRectangle(corner_radius=0.15, width=content.width + 0.8, height=content.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(content)
        fit(VGroup(frame, content)).next_to(head, DOWN, buff=0.6)
        self.until_phrase("Այս լեմմաներից հետևում է գլխավոր թեորեմը")
        self.play(FadeIn(frame), FadeIn(items[0]), run_time=0.7)
        self.until_phrase("Եթե երկու հաջորդականություն ունեն վերջավոր սահմաններ")
        self.play(FadeIn(given), FadeIn(glosses[0]), run_time=0.7)
        active = self.focus(given, color=BLUE)
        self.until_phrase("գումարի, տարբերության")
        self.play(FadeIn(rows[0]), FadeIn(glosses[1]), run_time=0.7)
        self.focus(rows[0], active)
        self.until_phrase("և արտադրյալի սահմանները")
        self.play(FadeIn(rows[1]), FadeIn(glosses[2]), run_time=0.7)
        self.focus(rows[1], active)
        self.until_phrase("Քանորդի համար նույնն է")
        self.play(FadeIn(rows[2][0]), FadeIn(glosses[3]), run_time=0.7)
        self.focus(rows[2][0], active)
        self.until_phrase("եթե հայտարարի սահմանը զրո չէ")
        self.play(FadeIn(rows[2][1]), run_time=0.7)
        self.focus(rows[2][1], active, ORANGE)
        self.play(soft_wiggle(rows[2][1]), run_time=1.3)
        self.finish_beat()

    def geometric(self, head):
        self.beat("geometric")
        s = lambda k: 2 * (1 - 0.5 ** k)
        ax, deco, names = self.seq_axes(head, [0.8, 2.2, 0.2], (1, 1.5, 2), on_axis=True)
        names[1].become(tex("S_n", 30, MUTED).move_to(names[1]))
        series = self.footer(tex(r"S_n=1+\frac12+\frac14+\cdots+\left(\frac12\right)^{n-1}", 36), -1.85)
        self.until_phrase("Օրինակ չորս")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(self.tag(4)), FadeIn(series), run_time=0.9)
        self.until_phrase("Ինչո՞ւ երկու")
        pts = self.dots(ax, s)
        why = self.why_lines([r"S_1=1", r"S_2=1{,}5"], top=1.7, size=30, dx=0)
        why.set_x(PANEL_X)
        self.play(FadeIn(why[0]), FadeIn(pts[0]), run_time=0.7)
        self.until_phrase("մեկուկես")
        self.play(FadeIn(why[1]), FadeIn(pts[1:]), run_time=0.8)
        self.until_phrase("հեռավորությունը երկուսից կիսվում է")
        gap = VGroup(*[Line(ax.c2p(k, s(k)), ax.c2p(k, 2), color=ORANGE, stroke_width=5) for k in (1, 2)])
        self.play(Create(gap), run_time=0.9)
        self.until_phrase("Գումարից հանենք կեսը")
        half_series = self.footer(tex(r"\frac12S_n=\frac12+\frac14+\cdots+\left(\frac12\right)^n", 36), -2.5)
        calc = self.footer(tex(r"S_n-\frac12S_n=1-\left(\frac12\right)^n", 36), -2.5)
        self.play(FadeIn(half_series), run_time=0.8)
        self.until_phrase("մնում է մեկ հանած մեկ երկրորդի էներորդ աստիճանը")
        self.play(FadeOut(series), FadeTransform(half_series, calc), run_time=0.8)
        self.play(Circumscribe(calc, color=ORANGE), run_time=1.0)
        result = self.footer(MathTex(r"S_n=2\left(1-\left(\frac12\right)^n\right)", r"\longrightarrow2",
                                     font_size=36, color=BLUE), -3.25)
        self.until_phrase("Գումարը դրա կրկնապատիկն է")
        self.play(FadeIn(result[0]), run_time=0.8)
        self.until_phrase("աստիճանը ձգտում է զրոյի")
        self.play(soft_wiggle(calc), run_time=1.3)
        self.until_phrase("գումարը՝ երկուսի")
        limit = Line(ax.c2p(0, 2), ax.c2p(NMAX + 1, 2), color=ORANGE, stroke_width=3)
        self.play(Create(limit), FadeIn(result[1]), run_time=0.8)
        self.finish_beat()

        self.beat("geometric_general")
        self.until_phrase("Ընդհանուր դեպքում ա առաջին անդամը ցանկացած թիվ է")
        self.fade_all(keep=[head], run_time=0.5)
        general = MathTex(r"a\in\mathbb R", r",\quad |q|<1", font_size=36, color=BLUE).move_to([0, 2, 0])
        self.play(FadeIn(general[0]), run_time=0.7)
        active = self.focus(general[0], color=BLUE)
        self.until_phrase("կու հարաբերության մոդուլը՝ մեկից փոքր")
        self.play(FadeIn(general[1]), run_time=0.7)
        self.focus(general[1], active, BLUE)
        here = tex(r"a=1,\quad q=\frac12", 36, MUTED).move_to([0, 0.9, 0])
        self.until_phrase("օրինակում ա-ն մեկ էր, կու-ն՝ մեկ երկրորդ")
        self.play(FadeIn(here), FadeOut(active), run_time=0.7)
        formula = MathTex(r"S_n=\frac{a(1-q^n)}{1-q}", r"\longrightarrow\frac a{1-q}",
                          font_size=44, color=INK).move_to([0, -0.5, 0])
        self.until_phrase("Գումարի համարիչը ա անգամ մեկ հանած կու-ի էներորդ աստիճանն է")
        self.play(FadeIn(formula[0]), run_time=0.8)
        why = tex(r"q^n\to0\quad (|q|<1)", 36, ORANGE).move_to([0, -1.8, 0])
        self.until_phrase("Այդ աստիճանը ձգտում է զրոյի")
        self.play(FadeIn(why), run_time=0.7)
        self.until_phrase("սահմանը՝ ա բաժանած մեկ հանած կու")
        self.play(FadeIn(formula[1]), run_time=0.7)
        self.play(Circumscribe(formula[1], color=BLUE), run_time=1.0)
        self.finish_beat()

    def zero_zero(self, head):
        self.beat("zero_zero")
        form = tex(r"\frac{x_n}{y_n},\quad x_n\to0,\quad y_n\to0", 42).move_to([0, 1.6, 0])
        self.until_phrase("Համարիչն ու հայտարարը զրոյի ձգտելիս")
        self.play(FadeIn(form), run_time=0.8)
        big = VGroup(tex(r"\frac00", 60, RED), label("անորոշություն", 30, RED)).arrange(RIGHT, buff=0.4)
        big.move_to([0, -0.1, 0])
        self.until_phrase("զրո բաժանած զրո տեսքի անորոշություն")
        self.play(FadeIn(big), run_time=0.8)
        self.play(soft_wiggle(big[0]), run_time=1.3)
        self.until_phrase("Պատասխանը կախված է հաջորդականություններից")
        self.play(Circumscribe(big, color=RED), run_time=1.0)
        self.finish_beat()
        self.fade_all(keep=[head])

        self.beat("zero_zero_three")
        fraction = tex(r"r_n=\frac{3/n}{1/n}", 46, BLUE).move_to([0, 1.7, 0])
        self.until_phrase("Օրինակ հինգ")
        self.play(FadeIn(self.tag(5)), FadeIn(fraction), run_time=0.8)
        limits = tex(r"3/n\to0,\quad1/n\to0", 38).move_to([0, 0.5, 0])
        self.until_phrase("երկուսն էլ ձգտում են զրոյի")
        self.play(FadeIn(limits), run_time=0.7)
        calc = MathTex(r"r_n=\frac{(3/n)n}{(1/n)n}", r"=\frac31", r"=3", font_size=42, color=INK)
        calc.move_to([0, -0.9, 0])
        self.until_phrase("Կրճատելով")
        self.play(FadeIn(calc[0]), run_time=0.8)
        self.play(FadeIn(calc[1]), run_time=0.7)
        self.until_phrase("ստանում ենք երեք")
        self.play(FadeIn(calc[2]), run_time=0.7)
        result = tex(r"r_n\to3", 44, BLUE).move_to([0, -2.3, 0])
        self.until_phrase("ուրեմն սահմանը երեք է")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Circumscribe(result, color=BLUE), run_time=1.0)
        self.finish_beat()
        self.fade_all(keep=[head])

        self.beat("zero_zero_infinity")
        fraction = tex(r"r_n=\frac{1/n}{1/n^2}", 46, BLUE).move_to([0, 1.7, 0])
        self.until_phrase("Օրինակ վեց")
        self.play(FadeIn(self.tag(6)), FadeIn(fraction), run_time=0.8)
        limits = tex(r"1/n\to0,\quad1/n^2\to0", 38).move_to([0, 0.5, 0])
        self.until_phrase("երկուսն էլ ձգտում են զրոյի")
        self.play(FadeIn(limits), run_time=0.7)
        calc = MathTex(r"r_n=\frac{(1/n)n^2}{(1/n^2)n^2}", r"=\frac n1", r"=n", font_size=42, color=INK)
        calc.move_to([0, -0.85, 0])
        self.until_phrase("Կրճատելով")
        self.play(FadeIn(calc[0]), run_time=0.8)
        self.play(FadeIn(calc[1]), run_time=0.7)
        self.until_phrase("ստանում ենք էն")
        self.play(FadeIn(calc[2]), run_time=0.6)
        values = tex(r"r_1=1,\quad r_2=2,\quad r_3=3,\quad\ldots", 36, BLUE).move_to([0, -2.0, 0])
        self.until_phrase("մեկ, երկու, երեք")
        self.play(FadeIn(values), run_time=0.7)
        result = tex(r"r_n\to+\infty", 40, BLUE).move_to([0, -3.1, 0])
        self.until_phrase("դեպի պլյուս անվերջություն")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Circumscribe(result, color=BLUE), run_time=1.0)
        self.finish_beat()
        self.fade_all(keep=[head])

        self.beat("zero_zero_none")
        f = lambda k: (-1) ** k
        ax, deco, names = self.seq_axes(head, [-1.8, 1.8, 1], (-1, 0, 1), on_axis=True)
        names[1].become(tex("r_n", 30, MUTED).move_to(names[1]))
        name = self.footer(tex(r"r_n=\frac{(-1)^n/n}{1/n}", 40, BLUE), -1.85)
        self.until_phrase("Օրինակ յոթ")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(self.tag(7)), FadeIn(name), run_time=0.9)
        limits = self.panel(tex(r"x_n,y_n\to0", 32), 1.7)
        self.until_phrase("Երկուսն էլ ձգտում են զրոյի")
        self.play(FadeIn(limits), run_time=0.7)
        ratio = self.panel(tex(r"r_n=(-1)^n", 34, BLUE), 0.9)
        self.until_phrase("հարաբերությունը՝ մինուս մեկ և մեկ")
        pts = self.dots(ax, f)
        firsts = self.footer(tex(r"r_1=-1,\quad r_2=1,\quad\ldots", 34, BLUE), -2.65)
        self.play(FadeIn(ratio), FadeIn(firsts), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.04), run_time=1.5)
        self.until_phrase("Գոյություն ունի՞ ա սահման")
        ask = self.panel(tex(r"a=\ ?", 34, ORANGE), 0)
        self.play(FadeIn(ask), run_time=0.7)
        self.until_phrase("էպսիլոնը մեկ երկրորդ է")
        center, nt = ValueTracker(1), ValueTracker(0)
        band = always_redraw(lambda: self.band(ax, center.get_value(), 0.5))
        view = always_redraw(lambda: self.dots(ax, f, center.get_value(), 0.5, int(round(nt.get_value()))))
        halo = always_redraw(lambda: self.glow(view))
        read = always_redraw(lambda: self.panel(tex(rf"a={dec(round(center.get_value(), 1) + 0.0, 1)}", 32, ORANGE), 0))
        er = self.panel(tex(r"\varepsilon=\frac12", 32, ORANGE), -0.8)
        self.play(FadeOut(pts), FadeOut(ask), FadeIn(band), FadeIn(view), FadeIn(halo), FadeIn(read), FadeIn(er), run_time=0.8)
        width, dist = self.width_measures(ax, 1, -1, 1)
        self.until_phrase("շերտի լայնությունը՝ մեկ")
        self.play(FadeIn(width), run_time=0.7)
        self.until_phrase("արժեքների հեռավորությունը՝ երկու")
        self.play(FadeIn(dist), run_time=0.7)
        self.until_phrase("Ցանկացած ա-ի")
        self.play(FadeOut(width), FadeOut(dist), run_time=0.4)
        for a in (0, -1, 0.4):
            self.play(center.animate.set_value(a), run_time=1.2)
        self.until_phrase("և մեծ էն-ի համար")
        nt.set_value(10)
        mk = always_redraw(lambda: self.marker(ax, nt.get_value(), -1.8, 1.8))
        self.play(FadeIn(mk), run_time=0.6)
        self.play(nt.animate.set_value(30), run_time=1.4)
        self.until_phrase("սահման գոյություն չունի")
        verdict = self.footer(label("սահման գոյություն չունի", 28, RED), -3.35)
        self.play(FadeIn(verdict), run_time=0.7)
        self.play(Circumscribe(verdict, color=RED), run_time=1.0)
        self.finish_beat()

    def width_measures(self, ax, center, low, high):
        w = DoubleArrow(ax.c2p(35, center - 0.5), ax.c2p(35, center + 0.5), color=ORANGE, buff=0, stroke_width=4,
                        max_tip_length_to_length_ratio=0.13)
        d = DoubleArrow(ax.c2p(26, low), ax.c2p(26, high), color=INK, buff=0, stroke_width=4,
                        max_tip_length_to_length_ratio=0.1)
        return (VGroup(w, tex("1", 30, ORANGE).next_to(w, RIGHT, buff=0.12)),
                VGroup(d, tex("2", 30, INK).next_to(d, LEFT, buff=0.12)))

    def inf_inf(self, head):
        self.beat("inf_inf")
        f = lambda k: 2 + (-1) ** k
        ax, deco, names = self.seq_axes(head, [-0.2, 4.1, 1], (0, 1, 2, 3), on_axis=True)
        names[1].become(tex("r_n", 30, MUTED).move_to(names[1]))
        form = self.panel(tex(r"\frac\infty\infty", 48, RED), 1.85)
        self.until_phrase("Անվերջ բաժանած անվերջ")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(form), run_time=1.0)
        name = self.footer(tex(r"r_n=\frac{(2+(-1)^n)n}{n}", 40, BLUE), -1.85)
        self.until_phrase("Օրինակ ութ")
        self.play(FadeIn(self.tag(8)), FadeIn(name), run_time=0.8)
        bound = self.footer(tex(r"x_n=(2+(-1)^n)n\ge n=y_n\to+\infty", 34), -2.65)
        self.until_phrase("Համարիչը մեծ է կամ հավասար էն-ից")
        self.play(FadeIn(bound), run_time=0.8)
        ratio = self.panel(tex(r"r_n=2+(-1)^n", 34, BLUE), 0.9)
        pts = self.dots(ax, f)
        self.until_phrase("քանորդը մեկ և երեք է")
        self.play(FadeIn(ratio), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.04), run_time=1.5)
        self.until_phrase("Գոյություն ունի՞ ա սահման")
        center, nt = ValueTracker(1), ValueTracker(0)
        band = always_redraw(lambda: self.band(ax, center.get_value(), 0.5))
        view = always_redraw(lambda: self.dots(ax, f, center.get_value(), 0.5, int(round(nt.get_value()))))
        halo = always_redraw(lambda: self.glow(view))
        read = always_redraw(lambda: self.panel(tex(rf"a={dec(round(center.get_value(), 1) + 0.0, 1)}", 32, ORANGE), 0))
        self.play(FadeIn(band), FadeOut(pts), FadeIn(view), FadeIn(halo), FadeIn(read), run_time=0.8)
        width, dist = self.width_measures(ax, 1, 1, 3)
        self.until_phrase("շերտի լայնությունը մեկ է")
        self.play(FadeIn(width), run_time=0.7)
        self.until_phrase("արժեքների հեռավորությունը՝ երկու")
        self.play(FadeIn(dist), run_time=0.7)
        self.until_phrase("ցանկացած ա-ի")
        self.play(FadeOut(width), FadeOut(dist), run_time=0.4)
        for a in (2, 3, 1.8):
            self.play(center.animate.set_value(a), run_time=1.2)
        self.until_phrase("և մեծ էն-ի համար")
        nt.set_value(10)
        mk = always_redraw(lambda: self.marker(ax, nt.get_value(), -0.2, 4.1))
        self.play(FadeIn(mk), run_time=0.6)
        self.play(nt.animate.set_value(30), run_time=1.4)
        self.until_phrase("սահման գոյություն չունի")
        verdict = self.footer(label("սահման գոյություն չունի", 28, RED), -3.35)
        self.play(FadeIn(verdict), run_time=0.7)
        self.play(Circumscribe(verdict, color=RED), run_time=1.0)
        self.finish_beat()

    def inequality(self, head):
        self.beat("inequality")
        ax, deco, names = self.seq_axes(head, [-0.1, 2.1, 0.5], on_axis=True)
        given = self.panel(tex(r"x_n\le y_n", 36, BLUE), 1.85)
        limits = self.panel(tex(r"x_n\to a,\ y_n\to b", 32), 1.0)
        result = self.footer(tex(r"a\le b", 40, BLUE), -1.85)
        self.play(Create(ax), FadeIn(deco), FadeIn(names), run_time=0.8)
        self.until_phrase("Եթե իքս էն անդամը ցանկացած համարի համար")
        self.play(FadeIn(given), run_time=0.7)
        if_gloss = label("եթե", 22, MUTED).next_to(given, UP, buff=0.15)
        self.play(FadeIn(if_gloss), run_time=0.5)
        active = self.focus(given, color=BLUE)
        self.until_phrase("ապա սահմանների համար")
        self.play(FadeIn(limits), run_time=0.7)
        self.focus(limits, active)
        self.until_phrase("ա-ն մեծ չէ բե-ից")
        then_gloss = label("ապա", 22, MUTED).next_to(result, LEFT, buff=0.25)
        self.play(FadeIn(result), FadeIn(then_gloss), run_time=0.7)
        self.focus(result, active, BLUE)
        # Contradiction: symbolic levels and hypothetical individual terms, no real sequence.
        self.until_phrase("Ենթադրենք հակառակը")
        assumed = self.footer(tex(r"a>b", 38, RED), -1.85)
        levels = VGroup(*[VGroup(DashedLine(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=INK, dash_length=0.1),
                                 self.y_tick(ax, v, s)) for v, s in ((0.5, "b"), (1.5, "a"))])
        self.play(FadeTransform(result, assumed), Create(levels), FadeOut(active), FadeOut(if_gloss), FadeOut(then_gloss), run_time=0.9)
        self.until_phrase("բե-ից մեծ, ա-ից փոքր ցե")
        c_line = VGroup(Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=3),
                        self.y_tick(ax, 1, "c", ORANGE))
        order = self.panel(tex(r"b<c<a", 34, RED), 0.1)
        self.play(Create(c_line), FadeIn(order), run_time=0.8)
        self.until_phrase("Քանի որ ա-ն սահման է")
        eps_x = self.eps_measure(ax, 1.5, 0.5, "a-c")
        self.play(FadeIn(eps_x), run_time=0.7)
        self.until_phrase("գոյություն ունի մեծ էն մեկ")
        m1 = self.marker(ax, 12, -0.1, 2.1, "N_1")
        c1 = self.footer(ctex(r"n>N_1\Rightarrow x_n>c", 34), -2.5)
        self.play(FadeOut(eps_x), FadeIn(m1), FadeIn(c1), run_time=0.8)
        self.until_phrase("բե-ի համար")
        eps_y = self.eps_measure(ax, 0.5, 0.5, "c-b")
        self.play(FadeIn(eps_y), run_time=0.7)
        self.until_phrase("գոյություն ունի մեծ էն երկու")
        m2 = self.marker(ax, 22, -0.1, 2.1, "N_2")
        c2 = self.footer(ctex(r"n>N_2\Rightarrow y_n<c", 34), -3.15)
        self.play(FadeOut(eps_y), FadeIn(m2), FadeIn(c2), run_time=0.8)
        self.until_phrase("Այդ համարներից մեծից հետո")
        maximum = self.panel(ctex(r"N=\max\{N_1,N_2\}", 32), -0.7)
        xdot, ydot = Dot(ax.c2p(31, 1.2), color=BLUE), Dot(ax.c2p(31, 0.8), color=INK)
        probes = VGroup(xdot, ydot, tex("x_n", 30, BLUE).next_to(xdot, RIGHT, buff=0.15),
                        tex("y_n", 30, INK).next_to(ydot, RIGHT, buff=0.15))
        self.play(FadeIn(maximum), FadeIn(probes), run_time=0.8)
        self.until_phrase("իքս էն անդամը մեծ կլիներ իգրեկ էն անդամից")
        impossible = self.footer(tex(r"y_n<c<x_n\quad\Rightarrow\quad x_n>y_n", 36, RED), -1.85)
        self.play(FadeTransform(assumed, impossible), run_time=0.8)
        self.until_phrase("հակառակ պայմանին")
        self.play(Create(Cross(impossible, stroke_color=RED, stroke_width=5)), Circumscribe(given, color=RED), run_time=1.0)
        self.until_phrase("հակառակ պայմանին")
        verdict = self.panel(tex(r"a\le b", 40, BLUE), -1.55)
        self.play(FadeIn(verdict), run_time=0.7)
        self.play(Circumscribe(verdict, color=BLUE), run_time=1.0)
        self.finish_beat()

    def squeeze(self, head):
        self.beat("squeeze")
        lo = lambda k: 1 - 1.2 / k
        hi = lambda k: 1 + 0.6 / k
        mid = lambda k: 1 + (0.9 * math.sin(k) - 0.3) / k
        y0, y1 = -0.3, 1.8
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.5], on_axis=True)
        deco.add(self.y_tick(ax, 1, "a", ORANGE))
        p_lo, p_hi = self.coloured_dots(ax, lo, INK), self.coloured_dots(ax, hi, INK)
        p_mid = self.coloured_dots(ax, mid, BLUE, 0.06)
        rule = self.panel(tex(r"x_n\le z_n\le y_n", 36), 1.9)
        self.play(Create(ax), FadeIn(deco), FadeIn(names), run_time=0.9)
        self.until_phrase("Եթե հաջորդականությունը գտնվում է երկու հաջորդականությունների միջև")
        self.play(FadeIn(p_lo), FadeIn(p_hi), Create(self.poly(ax, lo)), Create(self.poly(ax, hi)), FadeIn(p_mid),
                  FadeIn(rule), run_time=1.1)
        if_gloss = label("եթե", 22, MUTED).next_to(rule, UP, buff=0.15)
        self.play(FadeIn(if_gloss), run_time=0.5)
        active = self.focus(rule)
        both = self.panel(tex(r"x_n,y_n\to a", 34), 0.9)
        a_line = Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=3)
        self.until_phrase("և այդ երկուսն էլ ձգտում են նույն ա թվին")
        self.play(Create(a_line), FadeIn(both), run_time=0.8)
        self.focus(both, active)
        result = self.panel(tex(r"z_n\to a", 40, BLUE), -0.1)
        self.until_phrase("ապա միջինն էլ է ձգտում ա-ին")
        then_gloss = label("ապա", 22, MUTED).next_to(result, UP, buff=0.15)
        self.play(FadeIn(result), FadeIn(then_gloss), run_time=0.7)
        self.focus(result, active, BLUE)
        self.play(soft_wiggle(result), run_time=1.3)
        self.finish_beat()

        self.beat("squeeze_proof")
        eps, n1, n2 = 0.15, 8, 4  # exact thresholds: 1.2/0.15=8; 0.6/0.15=4
        band, measure = self.band(ax, 1, eps), self.eps_measure(ax, 1, eps)
        self.until_phrase("Վերցնենք էպսիլոն")
        er = self.panel(tex(r"\varepsilon>0", 34, ORANGE), -0.1)
        self.play(FadeOut(active), FadeOut(result), FadeOut(then_gloss), FadeIn(band), FadeIn(measure), FadeIn(er), run_time=0.8)
        c1 = self.footer(ctex(r"n>N_1\Rightarrow a-\varepsilon<x_n", 34), -1.85)
        c2 = self.footer(ctex(r"n>N_2\Rightarrow y_n<a+\varepsilon", 34), -2.5)
        self.until_phrase("Ներքևի հաջորդականությունը որոշ համարից հետո")
        m1 = self.marker(ax, n1, y0, y1, "N_1")
        self.play(FadeOut(measure), FadeIn(m1), FadeIn(c1), run_time=0.8)
        self.until_phrase("վերևինը մեկ այլ համարից հետո")
        m2 = self.marker(ax, n2, y0, y1, "N_2")
        self.play(FadeIn(m2), FadeIn(c2), run_time=0.8)
        self.until_phrase("Այդ համարներից մեծից հետո միջինը սեղմված է նրանց միջև")
        maximum = self.panel(ctex(r"N=\max\{N_1,N_2\}", 32), -0.8)
        judged = self.dots(ax, mid, 1, eps, max(n1, n2))
        chain = self.footer(ctex(r"a-\varepsilon<x_n\le z_n\le y_n<a+\varepsilon", 36), -3.2)
        self.play(FadeIn(maximum), FadeOut(p_mid), FadeIn(judged), FadeIn(chain), run_time=0.9)
        self.until_phrase("ուրեմն շերտի մեջ է")
        self.play(Circumscribe(chain, color=ORANGE), FadeIn(self.glow(judged, color=ORANGE)), run_time=1.0)
        self.finish_beat()

    def back_and_answer(self, head):
        self.beat("back")
        z = self.hook_formula(40).move_to([0, 1.6, 0])
        self.until_phrase("Վերադառնանք օրինակ մեկին")
        self.play(FadeIn(z), FadeIn(self.tag(1)), run_time=0.8)
        why = VGroup(*[tex(rf"z_{{{n}}}\approx{dec(hook_sum(n), d)}", 34) for n, d in ((10, 2), (100, 3))])
        why.arrange(RIGHT, buff=0.7).move_to([0, 0.1, 0])
        self.until_phrase("տասներորդ գումարը մոտ")
        self.play(FadeIn(why[0]), run_time=0.7)
        self.until_phrase("հարյուրերորդը՝ մոտ")
        self.play(FadeIn(why[1]), run_time=0.7)
        self.until_phrase("Սպասում ենք մեկի")
        self.play(Circumscribe(why, color=BLUE), run_time=1.0)
        self.until_phrase("Ցանկացած գումարելի")
        self.play(FadeOut(why), run_time=0.5)
        self.until_phrase("Ցանկացած գումարելի ամենափոքրից փոքր չէ")
        small = label("ամենափոքրը", 26, ORANGE).next_to(z[5], DOWN, buff=0.25)
        self.play(Circumscribe(z[5], color=ORANGE), FadeIn(small), run_time=1.0)
        self.until_phrase("ամենամեծից մեծ չէ")
        big = label("ամենամեծը", 26, ORANGE).next_to(z[1], DOWN, buff=0.25)
        self.play(Circumscribe(z[1], color=ORANGE), FadeIn(big), run_time=1.0)
        sq = MathTex(r"\frac{n}{\sqrt{n^2+n}}", r"\le", r"z_n", r"\le", r"\frac{n}{\sqrt{n^2+1}}",
                     font_size=44, color=INK).move_to([0, -1.5, 0])
        sq[2].set_color(BLUE)
        self.until_phrase("Ուրեմն գումարը էն անգամ ամենափոքր")
        self.play(FadeIn(sq), run_time=0.9)
        self.play(Circumscribe(sq, color=BLUE), run_time=1.0)
        self.finish_beat()

        self.beat("answer")
        self.until_phrase("Արմատներից էն-ը դուրս բերենք ու կրճատենք")
        self.play(FadeOut(z), FadeOut(small), FadeOut(big), FadeOut(sq), run_time=0.5)
        low = fit(MathTex(r"\frac{n}{\sqrt{n^2+n}}", r"=\frac{n}{n\sqrt{1+1/n}}", r"=\frac{1}{\sqrt{1+1/n}}",
                          r"\longrightarrow1", font_size=42, color=INK), 12.4).move_to([0, 1.3, 0])
        high = fit(MathTex(r"\frac{n}{\sqrt{n^2+1}}", r"=\frac{n}{n\sqrt{1+1/n^2}}", r"=\frac{1}{\sqrt{1+1/n^2}}",
                           r"\longrightarrow1", font_size=42, color=INK), 12.4).next_to(low, DOWN, buff=0.65)
        self.play(FadeIn(low[0]), FadeIn(high[0]), run_time=0.7)
        self.play(FadeIn(low[1]), FadeIn(high[1]), run_time=0.8)
        self.until_phrase("համարիչները մեկ են")
        self.play(FadeIn(low[2]), run_time=0.8)
        self.until_phrase("մեկ գումարած մեկ բաժանած էն քառակուսի")
        self.play(FadeIn(high[2]), run_time=0.8)
        self.until_phrase("Երկու եզրերն էլ ձգտում են մեկի")
        self.play(FadeIn(low[3]), run_time=0.7)
        self.play(FadeIn(high[3]), run_time=0.7)
        self.until_phrase("ուրեմն գումարն էլ է ձգտում մեկի")
        conclusion = tex(r"\frac{n}{\sqrt{n^2+n}}\le z_n\le\frac{n}{\sqrt{n^2+1}}\quad\Rightarrow\quad z_n\to1",
                         40, BLUE).move_to([0, -2.25, 0])
        fit(conclusion, 12.4)
        self.play(FadeIn(conclusion), run_time=0.9)
        self.play(soft_wiggle(conclusion), run_time=1.3)
        self.finish_beat()

    def closing_card(self, head):
        self.beat("closing")
        rows = [VGroup(label("զուգամետ", 30, BLUE), tex(r"\Rightarrow", 36), label("սահմանափակ", 30))
                .arrange(RIGHT, buff=0.2),
                tex(r"x_n\to a,\ y_n\to b:\quad x_n\pm y_n\to a\pm b,\quad x_ny_n\to ab", 34),
                MathTex(r"\frac{x_n}{y_n}\to\frac ab", r"\quad(y_n\ne0,\ b\ne0)", font_size=36, color=INK),
                VGroup(tex(r"\frac00,\quad\frac\infty\infty", 36, RED), label("անորոշություններ", 28, RED))
                .arrange(RIGHT, buff=0.3),
                tex(r"x_n\le z_n\le y_n,\quad x_n,y_n\to a\quad\Rightarrow\quad z_n\to a", 36, BLUE)]
        rows[2][1].set_color(ORANGE)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(*rows, src).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.6)
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        self.until_phrase("Զուգամետը սահմանափակ է")
        self.play(FadeIn(rows[0]), run_time=0.7)
        self.play(Circumscribe(rows[0], color=BLUE), run_time=1.0)
        self.until_phrase("Սահմանները գումարում և բազմապատկում ենք")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.until_phrase("բաժանում ենք")
        self.play(FadeIn(rows[2][0]), run_time=0.7)
        self.until_phrase("հայտարարի ոչ զրոյական սահմանի դեպքում")
        self.play(FadeIn(rows[2][1]), run_time=0.7)
        self.play(soft_wiggle(rows[2][1]), run_time=1.3)
        self.until_phrase("Անորոշությունները քննարկում ենք առանձին")
        self.play(FadeIn(rows[3]), run_time=0.7)
        self.play(Circumscribe(rows[3], color=RED), run_time=1.0)
        self.until_phrase("իսկ սեղմված հաջորդականությունը")
        self.play(FadeIn(rows[4]), run_time=0.7)
        self.play(Circumscribe(rows[4], color=BLUE), run_time=1.0)
        self.finish_beat()
        self.wait(3.0)
