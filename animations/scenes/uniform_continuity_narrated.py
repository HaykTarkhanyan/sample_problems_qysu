"""Narrated uniform continuity and Cantor's theorem (Musoyan, part 1, 3.2.4, printed pp. 81-85).

One delta for every pair: sqrt(x), a visibly failed old delta after epsilon shrinks, the definition and
theorem 2.5, both book counterexamples (1/x and sin(1/x)), the full negation, theorem 2.6 and the book's
subsequence proof. The oscillation corollary (2.6) closes the explanation. Twenty Armenian narration beats;
every new mathematical object waits for a literal phrase anchor. Proof diagrams are explicitly schematic:
they show hypothetical input pairs, never an alleged counterexample graph of a continuous function on [a,b].

Run after the owner has synthesized narration (from animations/):
    uv run python tools/tts_gemini.py beats narration/uniform_continuity.hy.json media/narration/uniform_continuity/
    uv run python tools/soften_breaths.py media/narration/uniform_continuity/
    uv run python tools/level_narration.py media/narration/uniform_continuity/
    uv run python tools/render_check.py scenes/uniform_continuity_narrated.py UniformContinuityNarrated
    uv run python tools/render_check.py scenes/uniform_continuity_narrated.py UniformContinuityNarrated --quality m --strict
Target length: 7-8 minutes at about 700 Armenian characters per minute; actual length follows the clips.
No narration synthesis or rendering was performed while authoring this scene.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, GrowFromCenter, Indicate, Line, MathTex, NumberLine, Rectangle,
    RoundedRectangle, SurroundingRectangle, Transform, ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import SequenceLimitNarrated, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետ 3.2.4"
PANEL_X = 4.85
EPS_WIDE, EPS_SMALL = 0.3, 0.15
DELTA_WIDE, DELTA_SMALL = 0.08, 0.02
INV_DELTA, INV_SMALL = 0.1, 0.025
SINE_PAIRS = tuple((1 / (2 * math.pi * k + 3 * math.pi / 2),
                    1 / (2 * math.pi * k + math.pi / 2)) for k in (1, 2, 3))


def quantized(value, quantum=0.005):
    """Keep moving LaTeX readouts to a finite set of strings."""
    return round(value / quantum) * quantum


def root(x):
    return np.sqrt(np.maximum(x, 0))


def inverse(x):
    return 1 / np.asarray(x)


def local_error(f, center, delta, lo=0, hi=1):
    """Supremum for either monotone example; endpoints bound the open window too."""
    left, right = max(lo, center - delta), min(hi, center + delta)
    return max(abs(float(f(left)) - float(f(center))), abs(float(f(right)) - float(f(center))))


class UniformContinuityNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "uniform_continuity"

    def construct(self):
        head = title("Հավասարաչափ անընդհատություն և Կանտորի թեորեմը")
        self.add(head)
        stages = (self.sqrt_game_and_definition, self.pointwise, self.reciprocal, self.negation,
                  self.sine_example, self.cantor_section, self.endpoints,
                  self.oscillation_and_partition, self.closing_card)
        for index, stage in enumerate(stages):
            stage(head)
            if index < len(stages) - 1:
                self.fade_all(keep=[head], run_time=0.4)

    # The plot ends at x = 2; the right panel begins beyond x = 3.35.
    # Two formula rows fit below it, with their glosses above the bottom margin.
    def panel(self, mob, y, width=2.95):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def plot_axes(self, yrange=(-0.35, 1.35, 1), yticks=(0, 1), xmax=1.18):
        ax = Axes(x_range=[0, xmax, 1], y_range=list(yrange), x_length=7.5, y_length=3.35,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False})
        ax.move_to([-1.75, 0.65, 0])
        nums = VGroup(tex("0", 28, MUTED).next_to(ax.c2p(0, 0), DOWN + LEFT, buff=0.12),
                      tex("1", 28, MUTED).next_to(ax.c2p(1, 0), DOWN, buff=0.16),
                      tex("x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15))
        for y in yticks:
            if y:
                nums.add(tex(str(y), 28, MUTED).next_to(ax.c2p(0, y), LEFT, buff=0.16))
        return ax, nums

    def band_at(self, ax, center_y, eps, ylo, yhi, xmax=1.1):
        """Orange band, clipped to the displayed y range, with edges at their true heights."""
        bottom, top = max(ylo, center_y - eps), min(yhi, center_y + eps)
        lo, hi = ax.c2p(0, bottom), ax.c2p(xmax, top)
        fill = Rectangle(width=hi[0] - lo[0], height=max(hi[1] - lo[1], 0.001),
                         stroke_width=0, fill_color=ORANGE, fill_opacity=0.14).move_to((lo + hi) / 2)
        edges = VGroup(*[DashedLine(ax.c2p(0, y), ax.c2p(xmax, y), color=ORANGE,
                                    stroke_width=2, dash_length=0.1)
                         for y in (center_y - eps, center_y + eps) if ylo <= y <= yhi])
        return VGroup(fill, edges).set_z_index(-2)

    def window_at(self, ax, center, delta, ylo, yhi, lo=0, hi=1):
        a, b = ax.c2p(max(lo, center - delta), ylo), ax.c2p(min(hi, center + delta), yhi)
        fill = Rectangle(width=max(b[0] - a[0], 0.001), height=b[1] - a[1],
                         stroke_width=0, fill_color=BLUE, fill_opacity=0.14).move_to((a + b) / 2)
        return VGroup(fill, DashedLine([a[0], a[1], 0], [a[0], b[1], 0], color=BLUE),
                      DashedLine([b[0], a[1], 0], [b[0], b[1], 0], color=BLUE)).set_z_index(-1)

    def judged(self, ax, f, center, delta, eps, lo=0, hi=1):
        """Blue passing curve; thick red failures with a wide translucent halo."""
        a, b = max(lo, center - delta), min(hi, center + delta)
        xs = np.linspace(a + 1e-7, b - 1e-7, 181)
        ys = f(xs)
        bad = np.abs(ys - f(center)) >= eps
        pieces, start = VGroup(), 0
        for stop in range(1, len(xs) + 1):
            if stop == len(xs) or bad[stop] != bad[start]:
                end = min(stop + 1, len(xs))
                if end - start >= 2:
                    part = ax.plot_line_graph(xs[start:end], ys[start:end], add_vertex_dots=False,
                                              line_color=RED if bad[start] else BLUE,
                                              stroke_width=9 if bad[start] else 5)["line_graph"]
                    if bad[start]:
                        pieces.add(part.copy().set_stroke(RED, width=23, opacity=0.25))
                    pieces.add(part)
                start = stop
        return pieces

    def measures(self, ax, f, center, delta, eps, ylo, yhi):
        """Length epsilon at the current f(x'), length delta beside the x axis."""
        y = float(f(center))
        direction = 1 if y + eps <= yhi else -1
        ea = DoubleArrow(ax.c2p(1.1, y), ax.c2p(1.1, y + direction * eps), color=ORANGE,
                         buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        side = 1 if center + delta <= 1 else -1
        da = DoubleArrow(ax.c2p(center, ylo + (yhi - ylo) * 0.06),
                         ax.c2p(center + side * delta, ylo + (yhi - ylo) * 0.06), color=BLUE,
                         buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        return VGroup(ea, tex(r"\varepsilon", 28, ORANGE).next_to(ea, RIGHT, buff=0.1),
                      da, tex(r"\delta", 28, BLUE).next_to(da, DOWN, buff=0.09))

    def piece(self, mob, word, frame=None, color=INK):
        """Reveal one whole logical piece, with a gloss and a moving active frame."""
        gloss = label(word, 24, MUTED).next_to(mob, DOWN, buff=0.18)
        box = SurroundingRectangle(mob, color=color, buff=0.09, stroke_width=3)
        if frame is None:
            self.play(FadeIn(mob), FadeIn(gloss), Create(box), run_time=0.65)
            return box
        self.play(FadeIn(mob), FadeIn(gloss), Transform(frame, box), run_time=0.65)
        return frame

    def sqrt_game_and_definition(self, head):
        ax, nums = self.plot_axes()
        graph = ax.plot(root, x_range=[0, 1, 0.003], color=BLUE, stroke_width=4, use_smoothing=False)
        name = self.panel(tex(r"f(x)=\sqrt{x}", 36, BLUE), 2.1)
        domain = self.panel(tex(r"X=[0,1]", 34, BLUE), 1.45)
        self.beat("hook")
        self.until_phrase("Վերցնենք իքսի քառակուսի արմատը")
        self.play(Create(ax), FadeIn(nums), Create(graph), FadeIn(name), FadeIn(domain), run_time=1.2)
        c = ValueTracker(0.5)
        probe = always_redraw(lambda: Dot(ax.c2p(c.get_value(), root(c.get_value())), radius=0.075, color=BLUE))
        self.until_phrase("յուրաքանչյուր կետի մոտ")
        self.play(FadeIn(probe), run_time=0.4)
        self.play(c.animate.set_value(0.2), run_time=1.2)
        question = label("Մե՞կ դելտա՝ ամբողջ հատվածում", 28, BLUE).move_to([0, -2.1, 0])
        self.until_phrase("Կարո՞ղ ենք միևնույն դելտան")
        self.play(FadeIn(question), run_time=0.6)
        term = label("հավասարաչափ անընդհատություն", 30, BLUE).next_to(question, DOWN, buff=0.4)
        self.until_phrase("հավասարաչափ անընդհատություն")
        self.play(FadeIn(term), run_time=0.7)
        self.play(Wiggle(term, scale_value=1.1), run_time=0.8)
        self.finish_beat()

        self.beat("one_delta")
        self.play(FadeOut(question), FadeOut(term), run_time=0.4)
        c.set_value(0.5)
        e, d = ValueTracker(EPS_WIDE), ValueTracker(DELTA_WIDE)
        er = always_redraw(lambda: self.panel(tex(rf"\varepsilon={dec(quantized(e.get_value()))}", 34, ORANGE), 0.55))
        dr = always_redraw(lambda: self.panel(tex(rf"\delta={dec(quantized(d.get_value()))}", 34,
                         RED if local_error(root, c.get_value(), d.get_value()) >= e.get_value() else BLUE), -0.1))
        eb = always_redraw(lambda: self.band_at(ax, root(c.get_value()), e.get_value(), -0.35, 1.35))
        win = always_redraw(lambda: self.window_at(ax, c.get_value(), d.get_value(), -0.35, 1.35))
        judge = always_redraw(lambda: self.judged(ax, root, c.get_value(), d.get_value(), e.get_value()))
        rulers = always_redraw(lambda: self.measures(ax, root, c.get_value(), d.get_value(), e.get_value(), -0.35, 1.35))
        self.until_phrase("Ընտրենք էպսիլոնը")
        self.play(FadeIn(er), run_time=0.5)
        self.until_phrase("էպսիլոնից ավելի փոքր չափով")
        # The first epsilon distance is visible exactly with this phrase.
        epsilon_only = VGroup(*rulers.copy()[:2])
        self.play(FadeIn(eb), FadeIn(epsilon_only), run_time=0.7)
        self.until_phrase("Կապույտ պատուհանի դելտան")
        self.play(FadeOut(epsilon_only), FadeIn(win), FadeIn(rulers), FadeIn(dr), FadeIn(judge), run_time=0.7)
        self.until_phrase("Տեղաշարժենք կենտրոնը")
        self.play(c.animate.set_value(0), run_time=1.5)
        self.play(c.animate.set_value(1), run_time=2)
        self.until_phrase("նույնիսկ զրոյի մոտ")
        self.play(c.animate.set_value(0), run_time=1.2)
        self.play(Circumscribe(dr.copy(), color=BLUE, buff=0.1), run_time=0.7)
        self.finish_beat()

        self.beat("shrink")
        self.until_phrase("Փոքրացնենք էպսիլոնը")
        self.play(e.animate.set_value(EPS_SMALL), run_time=1.4)
        self.until_phrase("Հին դելտան բավարար չէ")
        self.play(Circumscribe(dr.copy(), color=RED, buff=0.1), run_time=0.8)
        bad_dot = Dot(ax.c2p(DELTA_WIDE / 2, root(DELTA_WIDE / 2)), radius=0.09, color=RED)
        halo = Circle(radius=0.18, color=RED, stroke_width=5).set_fill(RED, opacity=0.2).move_to(bad_dot)
        self.until_phrase("գրաֆիկը շերտից դուրս է գալիս")
        self.play(FadeIn(bad_dot), FadeIn(halo), run_time=0.5)
        self.play(Wiggle(halo, scale_value=1.35), run_time=0.8)
        self.until_phrase("Դելտան փոքրացնենք")
        self.play(d.animate.set_value(DELTA_SMALL), FadeOut(halo), FadeOut(bad_dot), run_time=2)
        inequality = tex(r"|\sqrt{x''}-\sqrt{x'}|\le\sqrt{|x''-x'|}", 36)
        rule = MathTex(r"\delta=", r"\varepsilon", r"{}^2", font_size=36, color=BLUE)
        rule[1].set_color(ORANGE)
        bound = fit(VGroup(inequality, rule).arrange(RIGHT, buff=0.7)).move_to([0, -2.15, 0])
        self.until_phrase("էպսիլոնի քառակուսին")
        self.play(FadeIn(bound[1]), run_time=0.7)
        self.until_phrase("արմատների տարբերության այս անհավասարությամբ")
        self.play(FadeIn(bound[0]), run_time=0.7)
        self.play(Circumscribe(bound, color=BLUE, buff=0.12), run_time=0.9)
        self.finish_beat()

        self.beat("definition")
        self.play(FadeOut(bound), run_time=0.35)
        p0 = MathTex(r"\forall", r"\varepsilon", ">0", font_size=36, color=INK)
        p0[1].set_color(ORANGE)
        p1 = MathTex(r"\exists", r"\delta", ">0", font_size=36, color=INK)
        p1[1].set_color(BLUE)
        p2 = tex(r"\forall x',x''\in X", 36, BLUE)
        fit(VGroup(p0, p1, p2).arrange(RIGHT, buff=1.0), 12.3).move_to([0, -1.85, 0])
        p3 = MathTex(r"|x''-x'|<", r"\delta", font_size=36, color=INK)
        p3[1].set_color(BLUE)
        arrow = tex(r"\Longrightarrow", 36)
        p4 = MathTex(r"|f(x'')-f(x')|<", r"\varepsilon", font_size=36, color=INK)
        p4[1].set_color(ORANGE)
        fit(VGroup(p3, arrow, p4).arrange(RIGHT, buff=0.55), 12.3).move_to([0, -2.95, 0])
        self.until_phrase("Ամեն դրական էպսիլոնի")
        frame = self.piece(p0, "ամեն", color=ORANGE)
        self.play(Circumscribe(eb.copy(), color=ORANGE, buff=0.03), run_time=0.65)
        self.until_phrase("գոյություն ունի դրական դելտա")
        frame = self.piece(p1, "գոյություն ունի", frame, BLUE)
        self.play(Circumscribe(win.copy(), color=BLUE, buff=0.03), run_time=0.65)
        self.until_phrase("բազմության ցանկացած երկու կետի համար")
        frame = self.piece(p2, "բոլոր զույգերը", frame, BLUE)
        self.play(c.animate.set_value(0.5), run_time=1.3)
        self.until_phrase("եթե դրանք իրարից դելտայից փոքր հեռավորության վրա են")
        frame = self.piece(p3, "եթե", frame, BLUE)
        self.play(Circumscribe(rulers.copy()[2:], color=BLUE, buff=0.06), run_time=0.7)
        self.until_phrase("ապա ֆունկցիայի արժեքներն")
        self.play(FadeIn(arrow), run_time=0.25)
        frame = self.piece(p4, "ապա", frame, ORANGE)
        self.play(Indicate(judge.copy().clear_updaters(), color=BLUE, scale_factor=1.1), run_time=0.7)
        self.until_phrase("Դելտան ընտրում ենք մինչև կետերի ընտրությունը")
        self.play(Wiggle(p1, scale_value=1.15), Wiggle(p2, scale_value=1.1), FadeOut(frame), run_time=1)
        self.finish_beat()

    def pointwise(self, head):
        self.beat("pointwise")
        number = label("Թեորեմ 2.5", 30, ORANGE).move_to([0, 2.6, 0])
        premise = label("հավասարաչափ անընդհատ", 30, BLUE)
        result = VGroup(tex(r"\Longrightarrow", 38), label("անընդհատ", 30)).arrange(RIGHT, buff=0.3)
        fit(VGroup(premise, result).arrange(RIGHT, buff=0.5)).move_to([0, 1.65, 0])
        ax = Axes(x_range=[0, 1.1, 1], y_range=[0, 1.4, 1], x_length=5.1, y_length=2.1,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.5, -0.55, 0])
        graph = ax.plot(root, x_range=[0, 1, 0.004], color=BLUE, stroke_width=4, use_smoothing=False)
        # Revisit the preceding picture, now fixing its centre instead of sweeping it.
        band = self.band_at(ax, root(0.4), EPS_SMALL, 0, 1.4, xmax=1.1)
        window = self.window_at(ax, 0.4, DELTA_SMALL, 0, 1.4)
        self.until_phrase("Թեորեմ երկու կետ հինգը")
        self.play(FadeIn(number), Create(ax), Create(graph), run_time=0.8)
        self.until_phrase("հավասարաչափ անընդհատ ֆունկցիան")
        frame = self.piece(premise, "եթե", color=BLUE)
        self.until_phrase("անընդհատ է նույն բազմության վրա")
        frame = self.piece(result, "ապա", frame)
        fixed = tex(r"x'=x_0\in X,\quad x''=x", 36, BLUE).move_to([2.8, 0.05, 0])
        point = Dot(ax.c2p(0.4, root(0.4)), radius=0.08, color=BLUE)
        x0 = tex(r"x_0", 30, BLUE).next_to(ax.c2p(0.4, 0), DOWN, buff=0.15)
        self.until_phrase("Առաջին կետը ֆիքսենք՝ իքս զրո")
        self.play(FadeIn(fixed), FadeIn(point), FadeIn(x0), FadeOut(frame), run_time=0.7)
        self.play(Wiggle(point, scale_value=1.6), run_time=0.7)
        condition = MathTex(r"|x-x_0|<", r"\delta", r"\ \Longrightarrow\ |f(x)-f(x_0)|<",
                            r"\varepsilon", font_size=34, color=INK)
        condition[1].set_color(BLUE)
        condition[3].set_color(ORANGE)
        fit(condition, 6.2).move_to([2.8, -1.05, 0])
        self.until_phrase("Ստանում ենք անընդհատության պայմանն այդ կետում")
        self.play(FadeIn(condition), FadeIn(band), FadeIn(window), run_time=0.8)
        local_rule = MathTex(r"\delta=\delta(", r"\varepsilon", r",x_0)", font_size=36, color=BLUE)
        uniform_rule = MathTex(r"\delta=\delta(", r"\varepsilon", ")", font_size=36, color=BLUE)
        local_rule[1].set_color(ORANGE)
        uniform_rule[1].set_color(ORANGE)
        local = VGroup(label("կետում՝", 28), local_rule).arrange(RIGHT, buff=0.3)
        uniform = VGroup(label("բազմության վրա՝", 28), uniform_rule).arrange(RIGHT, buff=0.3)
        fit(VGroup(local, uniform).arrange(DOWN, buff=0.3)).move_to([0, -2.65, 0])
        self.until_phrase("Սովորական անընդհատության դեպքում")
        self.play(FadeIn(local), FadeIn(uniform), run_time=0.7)
        self.play(Circumscribe(local[1], color=BLUE), run_time=0.8)
        self.finish_beat()

    def reciprocal(self, head):
        self.beat("reciprocal")
        ax, nums = self.plot_axes((0, 12, 4), (4, 8, 12))
        name = self.panel(tex(r"f(x)=\frac1x", 38, BLUE), 2.1)
        domain = self.panel(tex(r"X=(0,1)", 34, BLUE), 1.4)
        graph = ax.plot(inverse, x_range=[1 / 12, 1, 0.002], color=BLUE, stroke_width=4)
        # Keep a substantial first picture while the opening sentence states the failed converse.
        self.until_phrase("Հակադարձ պնդումը ճիշտ չէ")
        self.play(Create(ax), FadeIn(nums), run_time=0.7)
        self.until_phrase("մեկ բաժանած իքսն անընդհատ է")
        self.play(Create(graph), FadeIn(name), FadeIn(domain), run_time=0.9)
        c, d = ValueTracker(0.5), ValueTracker(INV_DELTA)
        er = self.panel(tex(r"\varepsilon_0=1", 34, ORANGE), 0.5)
        dr = always_redraw(lambda: self.panel(tex(rf"\delta={dec(quantized(d.get_value()), 3)}", 34,
                         RED if local_error(inverse, c.get_value(), d.get_value(), 1 / 12) >= 1 else BLUE), -0.15))
        cr = always_redraw(lambda: self.panel(tex(rf"x'={dec(quantized(c.get_value()), 3)}", 34, BLUE), -0.8))
        probe = always_redraw(lambda: Dot(ax.c2p(c.get_value(), inverse(c.get_value())), radius=0.08, color=BLUE))
        band = always_redraw(lambda: self.band_at(ax, inverse(c.get_value()), 1, 0, 12))
        win = always_redraw(lambda: self.window_at(ax, c.get_value(), d.get_value(), 0, 12, 1 / 12))
        judge = always_redraw(lambda: self.judged(ax, inverse, c.get_value(), d.get_value(), 1, 1 / 12))
        rulers = always_redraw(lambda: self.measures(ax, inverse, c.get_value(), d.get_value(), 1, 0, 12))
        self.until_phrase("Էպսիլոնը վերցնենք մեկ")
        self.play(FadeIn(er), FadeIn(band), FadeIn(probe), FadeIn(cr), run_time=0.6)
        self.until_phrase("դելտան՝ մեկ տասնորդական")
        self.play(FadeIn(win), FadeIn(dr), FadeIn(judge), FadeIn(rulers), run_time=0.6)
        self.until_phrase("Կենտրոնը կեսից տեղափոխենք մեկ քառորդ")
        self.play(c.animate.set_value(0.25), run_time=2.4)
        self.until_phrase("հին դելտան բավարար չէ")
        self.play(Circumscribe(dr.copy(), color=RED), run_time=0.9)
        self.play(Circumscribe(judge.copy(), color=RED, buff=0.07), run_time=0.9)
        self.until_phrase("Նոր դելտան փոքրացնենք")
        self.play(d.animate.set_value(INV_SMALL), run_time=2)
        self.finish_beat()

        self.beat("no_delta")
        ask = self.panel(tex(r"\exists\delta>0\ ?", 34, BLUE), -1.6)
        self.until_phrase("Կա՞ որևէ դրական դելտա")
        self.play(FadeIn(ask), run_time=0.5)
        # Search candidates before the symbolic argument covers EVERY positive delta.
        self.play(c.animate.set_value(0.125), run_time=1.2)
        self.play(Circumscribe(dr.copy(), color=RED), run_time=0.6)
        self.play(d.animate.set_value(INV_SMALL / 5), run_time=1)
        self.play(c.animate.set_value(0.1), run_time=1)
        h = MathTex(r"h=\min\left\{\frac{\delta}{2},\frac14\right\}", font_size=38, color=BLUE)
        h.move_to([-2.2, -1.9, 0])
        self.until_phrase("Հաշը վերցնենք դելտայի կեսից և մեկ քառորդից փոքրագույնը")
        self.play(FadeIn(h), FadeOut(ask), run_time=0.8)
        choice = tex(r"x'=2h,\quad x''=h", 36, BLUE).move_to([3.6, -1.9, 0])
        self.until_phrase("ընտրենք երկու հաշ և հաշ կետերը")
        self.play(FadeIn(choice), run_time=0.6)
        distance = MathTex(r"|x''-x'|=h<", r"\delta", font_size=36, color=INK)
        distance[1].set_color(BLUE)
        distance.move_to([-3.1, -2.95, 0])
        self.until_phrase("Հեռավորությունը հաշ է՝ դելտայից փոքր")
        self.play(FadeIn(distance), run_time=0.65)
        gap = MathTex(r"|f(x'')-f(x')|=\frac1{2h}\ge2>", r"\varepsilon_0=1", font_size=36, color=RED)
        gap[1].set_color(ORANGE)
        fit(gap, 6.8).move_to([3, -2.95, 0])
        self.until_phrase("բայց արժեքների տարբերությունը")
        self.play(FadeIn(gap), run_time=0.8)
        self.until_phrase("Էպսիլոն մեկի պահանջը խախտվում է")
        self.play(Circumscribe(gap, color=RED, buff=0.12), Wiggle(choice, scale_value=1.1), run_time=1)
        self.finish_beat()

    def negation(self, head):
        self.beat("negation")
        heading = label("Սահմանման ժխտումը", 32, RED).move_to([0, 2.5, 0])
        self.until_phrase("Սահմանման ժխտումը")
        self.play(FadeIn(heading), run_time=0.5)
        p0 = tex(r"\exists\varepsilon_0>0", 38, ORANGE)
        p1 = tex(r"\forall\delta>0", 38, BLUE)
        p2 = tex(r"\exists x',x''\in X", 38, BLUE)
        fit(VGroup(p0, p1, p2).arrange(RIGHT, buff=0.9)).move_to([0, 1.1, 0])
        p3 = tex(r"|x''-x'|<\delta", 38, BLUE)
        p4 = MathTex(r"|f(x'')-f(x')|\ge", r"\varepsilon_0", font_size=38, color=RED)
        p4[1].set_color(ORANGE)
        fit(VGroup(p3, p4).arrange(RIGHT, buff=1)).move_to([0, -0.55, 0])
        # A schematic input/output pair links the logical negation to measured distances.
        base = Line([-5.5, -2.5, 0], [-1.0, -2.5, 0], color=MUTED)
        inputs = VGroup(Dot([-4.2, -2.5, 0], color=BLUE), Dot([-2.9, -2.5, 0], color=BLUE),
                        tex(r"x'", 28, BLUE).move_to([-4.2, -2.95, 0]),
                        tex(r"x''", 28, BLUE).move_to([-2.9, -2.95, 0]))
        delta_arrow = DoubleArrow([-4.2, -1.65, 0], [-2.2, -1.65, 0], color=BLUE, buff=0, stroke_width=4)
        delta_name = tex(r"\delta", 30, BLUE).next_to(delta_arrow, UP, buff=0.08)
        small_gap = DoubleArrow([-4.2, -2.15, 0], [-2.9, -2.15, 0], color=BLUE, buff=0, stroke_width=4)
        outputs = VGroup(Dot([2.5, -1.65, 0], color=BLUE), Dot([2.5, -2.95, 0], color=BLUE),
                         tex(r"f(x'')", 28, BLUE).next_to([2.5, -1.65, 0], LEFT, buff=0.2),
                         tex(r"f(x')", 28, BLUE).next_to([2.5, -2.95, 0], LEFT, buff=0.2))
        large_gap = DoubleArrow([3.0, -2.95, 0], [3.0, -1.65, 0], color=RED, buff=0, stroke_width=5)
        epsilon_arrow = DoubleArrow([4.8, -2.95, 0], [4.8, -2.3, 0], color=ORANGE, buff=0, stroke_width=4)
        epsilon_name = tex(r"\varepsilon_0", 30, ORANGE).next_to(epsilon_arrow, RIGHT, buff=0.12)
        self.until_phrase("Գոյություն ունի ֆիքսված դրական էպսիլոն զրո")
        frame = self.piece(p0, "գոյություն ունի", color=ORANGE)
        self.play(GrowFromCenter(epsilon_arrow), FadeIn(epsilon_name), run_time=0.5)
        self.until_phrase("ամեն դրական դելտայի դեպքում")
        frame = self.piece(p1, "ամեն", frame, BLUE)
        self.play(Create(base), GrowFromCenter(delta_arrow), FadeIn(delta_name), run_time=0.5)
        self.until_phrase("կգտնվեն երկու կետ")
        frame = self.piece(p2, "գոյություն ունեն", frame, BLUE)
        self.play(FadeIn(inputs), run_time=0.4)
        self.until_phrase("իրարից դելտայից փոքր հեռավորության վրա")
        frame = self.piece(p3, "մոտ կետեր", frame, BLUE)
        self.play(GrowFromCenter(small_gap), run_time=0.5)
        self.until_phrase("բայց արժեքների տարբերությունը")
        frame = self.piece(p4, "հեռու արժեքներ", frame, RED)
        self.play(FadeIn(outputs), GrowFromCenter(large_gap), run_time=0.6)
        order = label("Էպսիլոն զրոն ֆիքսված է", 28, ORANGE).move_to([0, -3.5, 0])
        self.until_phrase("Կետերը փոխվում են")
        self.play(Wiggle(p2, scale_value=1.15), run_time=0.8)
        self.until_phrase("էպսիլոն զրոն՝ մնում նույնը")
        self.play(FadeIn(order), Circumscribe(p0, color=ORANGE), FadeOut(frame), run_time=0.9)
        self.finish_beat()

    def sine_example(self, head):
        self.beat("sine")
        ax, nums = self.plot_axes((-1.35, 1.35, 1), (-1, 1), xmax=0.18)
        # This detail near zero belongs to (0,1); no graph is drawn at zero.
        nums.remove(nums[1])
        graph = ax.plot(lambda x: math.sin(1 / x), x_range=[0.012, 0.18, 0.00004], color=BLUE,
                        stroke_width=3, use_smoothing=False)
        name = self.panel(tex(r"f(x)=\sin\frac1x", 36, BLUE), 2.1)
        domain = self.panel(tex(r"X=(0,1)", 34, BLUE), 1.4)
        self.until_phrase("Երկրորդ հակաօրինակը")
        self.play(Create(ax), FadeIn(nums), run_time=0.7)
        self.until_phrase("մեկ բաժանած իքսի սինուսն է")
        self.play(Create(graph), FadeIn(name), FadeIn(domain), run_time=1.1)
        bounds = VGroup(*[DashedLine(ax.c2p(0, v), ax.c2p(0.18, v), color=MUTED, dash_length=0.1)
                         for v in (-1, 1)])
        self.until_phrase("սահմանափակ՝ մինուս մեկի ու մեկի միջև")
        self.play(Create(bounds), run_time=0.7)
        self.until_phrase("Զրոյին մոտ տատանումներն ավելի հաճախ են")
        self.play(Circumscribe(graph, color=BLUE, buff=0.05), run_time=1)
        xp, xpp = SINE_PAIRS[0]
        points = VGroup(Dot(ax.c2p(xp, -1), color=BLUE, radius=0.08), Dot(ax.c2p(xpp, 1), color=BLUE, radius=0.08))
        self.until_phrase("Ընտրենք մինուս մեկ և մեկ արժեքներով կետեր")
        self.play(FadeIn(points), run_time=0.6)
        vertical = DoubleArrow(ax.c2p(0.169, -1), ax.c2p(0.169, 1), color=RED, buff=0, stroke_width=5)
        two = tex("2", 32, RED).next_to(vertical, LEFT, buff=0.15)
        self.until_phrase("նրանց ուղղաձիգ հեռավորությունը երկու է")
        self.play(GrowFromCenter(vertical), FadeIn(two), run_time=0.8)
        self.finish_beat()

        self.beat("sine_pairs")
        guides = VGroup(*[DashedLine(ax.c2p(x, 0), ax.c2p(x, y), color=BLUE, dash_length=0.08)
                         for x, y in ((xp, -1), (xpp, 1))])
        first = VGroup(tex(r"x'_1", 28, BLUE).next_to(ax.c2p(xp, -1), DOWN, buff=0.16),
                       tex(r"x''_1", 28, BLUE).next_to(ax.c2p(xpp, 1), UP, buff=0.16))
        self.until_phrase("Առաջին զույգը՝ իքս մեկ շտրիխ և իքս մեկ երկու շտրիխ")
        self.play(FadeIn(first), Create(guides), run_time=0.7)
        # Separate labels at true heights, replaced rather than piled up near zero.
        second = self.sine_pair_marks(ax, 2)
        third = self.sine_pair_marks(ax, 3)
        self.until_phrase("հետո՝ երկրորդ և երրորդ զույգերը")
        self.play(FadeOut(first), FadeOut(guides), FadeOut(points), FadeIn(second), run_time=0.9)
        self.play(FadeOut(second), FadeIn(third), run_time=0.9)
        formulas = VGroup(tex(r"x'_k=\frac1{2\pi k+3\pi/2}", 34, BLUE),
                          tex(r"x''_k=\frac1{2\pi k+\pi/2}", 34, BLUE)).arrange(RIGHT, buff=0.85)
        fit(formulas).move_to([0, -1.85, 0])
        self.until_phrase("ընտրենք այս բանաձևերով")
        self.play(FadeIn(formulas), run_time=0.8)
        gap = tex(r"|x''_k-x'_k|\to0", 36, BLUE).move_to([-3, -2.9, 0])
        self.until_phrase("Հեռավորությունները ձգտում են զրոյի")
        ruler = DoubleArrow(ax.c2p(SINE_PAIRS[0][0], 0), ax.c2p(SINE_PAIRS[0][1], 0),
                            buff=0, color=BLUE, stroke_width=5)
        self.play(FadeIn(gap), GrowFromCenter(ruler), run_time=0.7)
        for pair in SINE_PAIRS[1:]:
            target = DoubleArrow(ax.c2p(pair[0], 0), ax.c2p(pair[1], 0), buff=0, color=BLUE, stroke_width=5)
            self.play(Transform(ruler, target), run_time=0.8)
        height = MathTex(r"|f(x''_k)-f(x'_k)|=2", r"\ge\varepsilon_0=1", font_size=34, color=RED)
        height[1].set_color(ORANGE)
        fit(height, 6.4).move_to([3, -2.9, 0])
        self.until_phrase("արժեքների տարբերությունը մնում է երկու")
        self.play(FadeIn(height[0]), Wiggle(two, scale_value=1.35), run_time=0.8)
        self.until_phrase("Կբավարարի՞ որևէ դելտա")
        candidate = self.panel(tex(r"\exists\delta>0\ ?", 34, BLUE), 0.3)
        self.play(FadeIn(candidate), run_time=0.5)
        self.until_phrase("էպսիլոն զրոն մեկ վերցնելիս")
        self.play(FadeIn(height[1]), run_time=0.5)
        self.until_phrase("Ոչ մի դրական դելտա չի բավարարում սահմանմանը")
        self.play(Circumscribe(height, color=RED, buff=0.1), run_time=0.9)
        self.finish_beat()

    def sine_pair_marks(self, ax, k):
        xp, xpp = SINE_PAIRS[k - 1]
        return VGroup(Dot(ax.c2p(xp, -1), color=BLUE, radius=0.08),
                      Dot(ax.c2p(xpp, 1), color=BLUE, radius=0.08),
                      tex(rf"x'_{k}", 28, BLUE).next_to(ax.c2p(xp, -1), DOWN, buff=0.16),
                      tex(rf"x''_{k}", 28, BLUE).next_to(ax.c2p(xpp, 1), UP, buff=0.16))

    def segment(self, y=-0.4):
        nl = NumberLine(x_range=[0, 1, 1], length=10.4, include_ticks=False, color=MUTED).move_to([0, y, 0])
        segment = Line(nl.n2p(0), nl.n2p(1), color=BLUE, stroke_width=6)
        ends = VGroup(*[Dot(nl.n2p(x), radius=0.08, color=BLUE) for x in (0, 1)],
                      tex("a", 32, BLUE).next_to(nl.n2p(0), DOWN, buff=0.2),
                      tex("b", 32, BLUE).next_to(nl.n2p(1), DOWN, buff=0.2))
        return nl, VGroup(nl, segment, ends)

    def cantor_statement(self, head):
        self.beat("cantor")
        number = label("Կանտորի թեորեմը. թեորեմ 2.6", 30, ORANGE).move_to([0, 2.4, 0])
        nl, seg = self.segment(-0.4)
        self.until_phrase("Ա բե հատվածի համար")
        self.play(Create(seg), run_time=0.7)
        self.until_phrase("Կանտորի թեորեմը")
        self.play(FadeIn(number), run_time=0.5)
        given = VGroup(tex(r"f", 38, BLUE), label("անընդհատ է", 30), tex(r"[a,b]", 38, BLUE)).arrange(RIGHT, buff=0.2)
        given.move_to([0, 1.3, 0])
        result = label("հավասարաչափ անընդհատ է", 32, BLUE).move_to([0, -1.5, 0])
        self.until_phrase("Եթե ֆունկցիան անընդհատ է ա բե հատվածում")
        frame = self.piece(given, "եթե", color=INK)
        self.play(Indicate(seg[1], color=BLUE, scale_factor=1.03), run_time=0.7)
        self.until_phrase("ապա հավասարաչափ անընդհատ է այդ հատվածում")
        frame = self.piece(result, "ապա", frame, BLUE)
        self.play(Wiggle(result, scale_value=1.08), run_time=0.8)
        common = MathTex(r"\delta=\delta(", r"\varepsilon", r")\quad\forall x',x''\in[a,b]", font_size=36, color=BLUE)
        common[1].set_color(ORANGE)
        common.move_to([0, -2.9, 0])
        self.until_phrase("Մեկ դելտան բավարար է բոլոր զույգերի համար")
        self.play(FadeIn(common), FadeOut(frame), run_time=0.8)
        self.finish_beat()

    def cantor_section(self, head):
        self.cantor_statement(head)
        self.cantor_proof(head)

    def cantor_proof(self, head):
        self.beat("assume")
        heading = label("Ապացույցը՝ հակառակ ենթադրությամբ", 30, RED).move_to([0, 2.5, 0])
        self.until_phrase("Ապացուցենք հակառակ ենթադրությամբ")
        # Keep the theorem picture until its hypothesis is named in the proof.
        assumption = VGroup(label("անընդհատ է", 30), label("հավասարաչափ անընդհատ չէ", 30, RED)).arrange(DOWN, buff=0.3)
        assumption.move_to([0, 1.1, 0])
        self.until_phrase("Ֆունկցիան հատվածում անընդհատ է")
        self.fade_all(keep=[head], run_time=0.35)
        self.play(FadeIn(heading), FadeIn(assumption[0]), run_time=0.5)
        self.until_phrase("բայց հավասարաչափ անընդհատ չէ")
        self.play(FadeIn(assumption[1]), run_time=0.5)
        e0 = tex(r"\varepsilon_0>0", 38, ORANGE).move_to([0, -0.25, 0])
        self.until_phrase("Կա ֆիքսված դրական էպսիլոն զրո")
        self.play(FadeIn(e0), run_time=0.6)
        bad = MathTex(r"\forall\delta>0\ \exists x',x''\in[a,b]:\quad |x''-x'|<\delta", font_size=36, color=BLUE)
        fit(bad).move_to([0, -1.5, 0])
        far = MathTex(r"|f(x'')-f(x')|\ge", r"\varepsilon_0", font_size=38, color=RED)
        far[1].set_color(ORANGE)
        far.move_to([0, -2.6, 0])
        self.until_phrase("Ամեն դրական դելտայի համար")
        self.play(FadeIn(bad), run_time=0.8)
        self.until_phrase("արժեքների տարբերությունը մոդուլով առնվազն")
        self.play(FadeIn(far), run_time=0.7)
        self.finish_beat()

        self.beat("pairs")
        self.play(FadeOut(assumption), FadeOut(e0), FadeOut(bad), FadeOut(far), run_time=0.4)
        deltas = tex(r"\delta=1,\ \frac12,\ \frac13,\ldots,\frac1n,\ldots", 36, BLUE).move_to([0, 1.6, 0])
        self.until_phrase("Դելտան հերթով վերցնենք մեկ, մեկ երկրորդ, մեկ երրորդ")
        self.play(FadeIn(deltas), run_time=0.7)
        # Six schematic input pairs, not samples of any alleged counterexample function.
        nl, seg = self.segment(-0.25)
        rows = VGroup()
        for n in range(1, 7):
            base = (0.52 - 0.3 / (n + 1)) if n % 2 else (0.8 - 0.2 / (n + 1))
            separation = 0.12 / (n + 1)
            y = -0.25 - (n - 1) * 0.36
            left = np.array([nl.n2p(base)[0], y, 0])
            right = np.array([nl.n2p(base + separation)[0], y, 0])
            rows.add(VGroup(Line(left, right, color=BLUE, stroke_width=3),
                            Dot(left, color=BLUE, radius=0.065),
                            Circle(radius=0.075, color=BLUE, stroke_width=3).set_fill(BG, opacity=1).move_to(right)))
        # Pair labels occupy a separate column, so close dots never produce colliding labels.
        pair_names = VGroup(*[tex(rf"(x'_{n},x''_{n})", 28, BLUE).move_to([-3.8, -0.25 - (n - 1) * 0.36, 0])
                             for n in range(1, 4)])
        self.until_phrase("Ստանում ենք առաջին զույգը")
        self.play(Create(seg), FadeIn(rows[0]), FadeIn(pair_names[0]), run_time=0.7)
        self.until_phrase("երկրորդ զույգը")
        self.play(FadeIn(rows[1]), FadeIn(pair_names[1]), run_time=0.6)
        self.until_phrase("երրորդ զույգը")
        self.play(FadeIn(rows[2]), FadeIn(pair_names[2]), FadeIn(VGroup(*rows[3:])), run_time=0.7)
        near = MathTex(r"|x''_n-x'_n|<\frac1n", font_size=36, color=BLUE).move_to([-3.1, -2.85, 0])
        far_n = MathTex(r"|f(x''_n)-f(x'_n)|\ge", r"\varepsilon_0", r"\qquad(2.5)", font_size=34, color=RED)
        far_n[1].set_color(ORANGE)
        far_n[2].set_color(MUTED)
        fit(far_n, 6.4).move_to([3.1, -2.85, 0])
        self.until_phrase("Էներորդ զույգի հեռավորությունը")
        self.play(FadeIn(near), run_time=0.7)
        self.until_phrase("բայց արժեքների տարբերությունը")
        self.play(FadeIn(far_n), run_time=0.7)
        scheme = label("կետերի ընտրության սխեմա", 24, MUTED).move_to([0, -3.55, 0])
        self.until_phrase("Պատկերը կետերի ընտրության սխեման է")
        self.play(FadeIn(scheme), run_time=0.5)
        self.finish_beat()

        self.beat("subsequence")
        self.until_phrase("Առաջին կետերի հաջորդականությունը սահմանափակ է")
        self.play(Circumscribe(seg[1], color=BLUE), run_time=0.8)
        chosen = VGroup(rows[0], rows[2], rows[4])
        self.until_phrase("Բոլցանո-Վայերշտրասի լեմմայով ընտրենք")
        self.play(FadeOut(rows[1]), FadeOut(rows[3]), FadeOut(rows[5]), FadeOut(pair_names), run_time=0.8)
        nk = tex(r"n_1<n_2<n_3<\cdots", 36, BLUE).move_to([-3.1, 0.8, 0])
        self.until_phrase("էն մեկ, էն երկու, էն երեք աճող համարներով")
        self.play(FadeIn(nk), run_time=0.7)
        selected_names = VGroup(*[tex(rf"x'_{{n_{k}}}", 28, BLUE).move_to([-3.8, rows[2 * (k - 1)].get_y(), 0])
                                 for k in (1, 2, 3)])
        self.play(FadeIn(selected_names), run_time=0.6)
        x0 = nl.n2p(0.52)[0]
        limit_line = DashedLine([x0, 0.05, 0], [x0, -2.1, 0], color=BLUE, stroke_width=3, dash_length=0.08)
        limit_label = tex(r"x_0", 32, BLUE).move_to([x0 + 0.55, -2.0, 0])
        conv = tex(r"x'_{n_k}\longrightarrow x_0\in[a,b]", 38, BLUE).move_to([0, 1.6, 0])
        arrows = VGroup(*[Arrow(row[1].get_center() + UP * 0.12, [x0, row[1].get_y() + 0.12, 0],
                               color=BLUE, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.2) for row in chosen])
        self.until_phrase("Սահմանը նշանակենք իքս զրո")
        self.play(FadeOut(deltas), FadeIn(conv), Create(limit_line), FadeIn(limit_label),
                  *[GrowArrow(a) for a in arrows], run_time=1)
        self.until_phrase("սահմանը նույնպես հատվածում է")
        self.play(Circumscribe(conv, color=BLUE, buff=0.12), run_time=0.8)
        self.finish_beat()

        self.beat("same_point")
        self.until_phrase("Նույն համարներով վերցնենք երկրորդ կետերը")
        rings = VGroup(*[Circle(radius=0.14, color=BLUE, stroke_width=4).move_to(row[2]) for row in chosen])
        self.play(Create(rings), run_time=0.7)
        self.play(FadeOut(rings), FadeOut(near), FadeOut(far_n), FadeOut(scheme), run_time=0.4)
        identity = MathTex(r"x''_{n_k}-x_0=", r"(x'_{n_k}-x_0)", r"+", r"(x''_{n_k}-x'_{n_k})",
                           font_size=38, color=INK)
        identity[1].set_color(BLUE)
        identity[3].set_color(BLUE)
        fit(identity).move_to([0, -2.7, 0])
        self.until_phrase("Իքս զրոյից շեղումը գրենք երկու գումարելիով")
        self.play(FadeIn(identity[0]), FadeIn(identity[2]), run_time=0.6)
        self.until_phrase("առաջին կետի շեղումը")
        self.play(FadeIn(identity[1]), run_time=0.5)
        self.until_phrase("զույգի կետերի տարբերությունը")
        self.play(FadeIn(identity[3]), run_time=0.5)
        self.until_phrase("Առաջինը ձգտում է զրոյի")
        self.play(Circumscribe(identity[1], color=BLUE), run_time=0.8)
        bound = tex(r"|x''_{n_k}-x'_{n_k}|<\frac1{n_k}\to0", 34, BLUE).move_to([2.9, 0.8, 0])
        self.until_phrase("երկրորդը մոդուլով փոքր է մեկ բաժանած էն կա-ից")
        self.play(FadeIn(bound), Circumscribe(identity[3], color=BLUE), run_time=0.8)
        both = tex(r"x''_{n_k}\longrightarrow x_0", 36, BLUE).move_to([2.8, -0.9, 0])
        self.until_phrase("Երկրորդ ենթահաջորդականությունն էլ ձգտում է իքս զրոյին")
        self.play(FadeIn(both), run_time=0.7)
        self.play(Wiggle(both, scale_value=1.1), run_time=0.8)
        self.finish_beat()

        self.beat("contradiction")
        self.until_phrase("Իքս զրոն հատվածի կետ է")
        self.play(Circumscribe(conv, color=BLUE), run_time=0.8)
        # Replace the input schematic with algebra; drawing such an output graph would be impossible.
        self.fade_all(keep=[head, heading], run_time=0.45)
        cont = VGroup(tex(r"x_0\in[a,b]", 38, BLUE), label("այստեղ անընդհատ է", 28)).arrange(RIGHT, buff=0.35)
        cont.move_to([0, 1.5, 0])
        self.until_phrase("այնտեղ ֆունկցիան անընդհատ է")
        self.play(FadeIn(cont), run_time=0.7)
        limits = VGroup(tex(r"f(x'_{n_k})\to f(x_0)", 38, BLUE), tex(r"f(x''_{n_k})\to f(x_0)", 38, BLUE)).arrange(DOWN, buff=0.35)
        limits.move_to([0, 0.1, 0])
        self.until_phrase("Երկու ենթահաջորդականությունների արժեքներն էլ ձգտում են")
        self.play(FadeIn(limits), run_time=0.9)
        zero = tex(r"f(x''_{n_k})-f(x'_{n_k})\to0", 40, BLUE).move_to([0, -1.3, 0])
        self.until_phrase("նրանց տարբերությունը ձգտում է զրոյի")
        self.play(FadeIn(zero), run_time=0.8)
        conflict = MathTex(r"|f(x''_{n_k})-f(x'_{n_k})|\ge", r"\varepsilon_0>0", font_size=38, color=RED)
        conflict[1].set_color(ORANGE)
        fit(conflict).move_to([0, -2.4, 0])
        self.until_phrase("բայց դրա մոդուլը միշտ առնվազն")
        self.play(FadeIn(conflict), run_time=0.7)
        answer = label("հակասություն. թեորեմն ապացուցված է", 28, BLUE).move_to([0, -3.4, 0])
        self.until_phrase("Ստացանք հակասություն")
        self.play(Circumscribe(zero, color=BLUE), Circumscribe(conflict, color=RED), FadeIn(answer), run_time=1)
        self.finish_beat()

    def endpoints(self, head):
        self.beat("endpoints")
        nl, seg = self.segment(1)
        self.until_phrase("Ինչո՞ւ էր կարևոր հատվածը")
        self.play(Create(seg), run_time=0.8)
        belongs = tex(r"x_0\in[a,b]", 40, BLUE).move_to([0, 2.2, 0])
        self.until_phrase("Սահմանային կետը մնաց որոշման տիրույթում")
        self.play(FadeIn(belongs), Wiggle(seg[2], scale_value=1.1), run_time=0.9)
        open_line = Line([-5.2, -0.8, 0], [5.2, -0.8, 0], color=BLUE, stroke_width=5)
        holes = VGroup(*[Circle(radius=0.1, color=BLUE, stroke_width=4).set_fill(BG, opacity=1).move_to([x, -0.8, 0])
                         for x in (-5.2, 5.2)])
        labs = VGroup(tex("0", 32, MUTED).next_to(holes[0], DOWN, buff=0.2),
                      tex("1", 32, MUTED).next_to(holes[1], DOWN, buff=0.2))
        examples = tex(r"\frac1x,\quad\sin\frac1x", 38, BLUE).move_to([0, -0.1, 0])
        self.until_phrase("Հակաօրինակներում զույգերը մոտենում էին զրոյին")
        self.play(Create(open_line), FadeIn(holes), FadeIn(labs), FadeIn(examples), run_time=0.8)
        arrow = Arrow([-2.3, -0.5, 0], [-5, -0.5, 0], buff=0, color=BLUE, stroke_width=5)
        excluded = tex(r"0\notin(0,1)", 40, RED).move_to([0, -2.2, 0])
        self.until_phrase("իսկ զրոն բաց միջակայքին չի պատկանում")
        self.play(GrowArrow(arrow), FadeIn(excluded), run_time=0.8)
        self.play(Circumscribe(holes[0], Circle, color=RED), run_time=0.8)
        self.finish_beat()

    def oscillation_and_partition(self, head):
        self.beat("oscillation")
        ax, nums = self.plot_axes()
        graph = ax.plot(root, x_range=[0, 1, 0.003], color=BLUE, stroke_width=4, use_smoothing=False)
        name = self.panel(tex(r"f(x)=\sqrt{x}", 36, BLUE), 2.1)
        self.until_phrase("Հիշենք տատանումը")
        self.play(Create(ax), FadeIn(nums), Create(graph), FadeIn(name), run_time=1.1)
        omega = tex(r"\omega=M-m=\max f-\min f", 38, ORANGE).move_to([0, -1.85, 0])
        self.until_phrase("Դա մեծագույն և փոքրագույն արժեքների տարբերությունն է")
        self.play(FadeIn(omega), run_time=0.8)
        ruler = DoubleArrow(ax.c2p(1.1, 0), ax.c2p(1.1, 1), buff=0, color=ORANGE, stroke_width=4)
        one = self.panel(tex(r"\omega=1-0=1", 34, ORANGE), 0.7)
        self.until_phrase("ամբողջ հատվածում այն մեկ է")
        self.play(GrowFromCenter(ruler), FadeIn(one), run_time=0.8)
        small = VGroup(Line(ax.c2p(0.25, root(0.25)), ax.c2p(0.25, 0), color=BLUE),
                       Line(ax.c2p(0.64, root(0.64)), ax.c2p(0.64, 0), color=BLUE),
                       ax.plot(root, x_range=[0.25, 0.64, 0.003], color=BLUE, stroke_width=9))
        local_band = self.band_at(ax, (root(0.25) + root(0.64)) / 2, (root(0.64) - root(0.25)) / 2, -0.35, 1.35)
        local = tex(r"\omega_i(f)=\max_{[x_i,x_{i+1}]}f-\min_{[x_i,x_{i+1}]}f", 36, ORANGE)
        fit(local).move_to([0, -2.95, 0])
        self.until_phrase("Փոքր ենթահատվածում տատանումը")
        self.play(FadeOut(ruler), FadeOut(one), FadeIn(small), FadeIn(local_band), FadeIn(local), run_time=0.8)
        self.finish_beat()

        self.beat("partition")
        partition = (0, 0.25, 0.64, 1)
        ticks = VGroup(*[Line(ax.c2p(x, 0) + UP * 0.1, ax.c2p(x, 0) + DOWN * 0.1, color=BLUE, stroke_width=3)
                         for x in partition])
        tick_names = VGroup(*[tex(rf"x_{i}", 28, BLUE).next_to(ax.c2p(x, 0), DOWN, buff=0.4)
                              for i, x in enumerate(partition)])
        mesh = tex(r"\lambda=\max_{0\le i<n}(x_{i+1}-x_i)", 36, BLUE).move_to([0, -1.85, 0])
        self.until_phrase("Տրոհման տրամագիծը")
        self.play(FadeOut(omega), FadeOut(local), FadeOut(nums[0]), FadeOut(nums[1]),
                  FadeIn(ticks), FadeIn(tick_names), FadeIn(mesh), run_time=0.8)
        self.until_phrase("ենթահատվածների երկարություններից ամենամեծն է")
        longest = Line(ax.c2p(partition[1], 0), ax.c2p(partition[2], 0), color=BLUE, stroke_width=10)
        self.play(Indicate(longest, color=BLUE, scale_factor=1.1), run_time=0.8)
        every = MathTex(r"\forall", r"\varepsilon", ">0", font_size=34, color=INK)
        exists = MathTex(r"\exists", r"\delta", ">0", font_size=34, color=INK)
        every[1].set_color(ORANGE)
        exists[1].set_color(BLUE)
        quantifier = VGroup(every, exists).arrange(DOWN, buff=0.2)
        self.panel(quantifier, 0.65)
        self.until_phrase("Ամեն դրական էպսիլոնի համար ընտրենք ընդհանուր դելտա")
        self.play(FadeIn(quantifier), run_time=0.7)
        # For sqrt, choose eps=.3 and delta=eps^2. The symbolic conclusion remains general.
        # The numerical mesh is only used to construct a genuine fine partition in the picture.
        eps, delta = EPS_WIDE, EPS_WIDE ** 2
        count = math.floor(1 / delta) + 1
        fine = np.linspace(0, 1, count + 1)
        fine_ticks = VGroup(*[Line(ax.c2p(x, 0) + UP * 0.1, ax.c2p(x, 0) + DOWN * 0.1,
                                  color=BLUE, stroke_width=2) for x in fine])
        condition = tex(r"\lambda<\delta", 36, BLUE).move_to([-3.7, -2.95, 0])
        self.until_phrase("Եթե տրամագիծը դելտայից փոքր է")
        self.play(FadeOut(ticks), FadeOut(tick_names), FadeOut(small), FadeOut(local_band), FadeOut(longest),
                  FadeIn(fine_ticks), FadeIn(condition), run_time=0.9)
        # All extrema exist by Weierstrass, as on the supplied page. Highlight one subinterval.
        j = count // 2
        a, b = fine[j], fine[j + 1]
        dots = VGroup(Dot(ax.c2p(a, root(a)), color=BLUE, radius=0.07), Dot(ax.c2p(b, root(b)), color=BLUE, radius=0.07))
        distance = DoubleArrow(ax.c2p(a, -0.25), ax.c2p(b, -0.25), buff=0, color=BLUE, stroke_width=4)
        self.until_phrase("մեծագույն ու փոքրագույն արժեքների կետերի հեռավորությունն էլ դելտայից փոքր է")
        self.play(FadeIn(dots), GrowFromCenter(distance), run_time=0.7)
        result = MathTex(r"\Longrightarrow\ \omega_i(f)<", r"\varepsilon", r",\quad i=0,\ldots,n-1\qquad(2.6)",
                         font_size=36, color=INK)
        result[1].set_color(ORANGE)
        fit(result, 8.1).move_to([1.75, -2.95, 0])
        self.until_phrase("Ուրեմն ամեն ենթահատվածում տատանումն էպսիլոնից փոքր է")
        self.play(FadeIn(result), run_time=0.8)
        self.play(Circumscribe(result, color=ORANGE, buff=0.1), run_time=0.8)
        self.finish_beat()

    def closing_card(self, head):
        self.beat("closing")
        rows = [VGroup(label("նախ՝", 28), tex(r"\varepsilon>0", 38, ORANGE),
                       label("հետո՝", 28), tex(r"\delta>0", 38, BLUE), label("բոլոր զույգերի համար", 28, BLUE)).arrange(RIGHT, buff=0.25),
                VGroup(tex(r"(0,1):\quad\frac1x,\ \sin\frac1x", 36, BLUE), label("հակաօրինակներ", 28, RED)).arrange(RIGHT, buff=0.35),
                VGroup(tex(r"[a,b]", 38, BLUE), label("անընդհատ", 28), tex(r"\Longrightarrow", 38),
                       label("հավասարաչափ անընդհատ", 28, BLUE)).arrange(RIGHT, buff=0.25),
                MathTex(r"\lambda<\delta\ \Longrightarrow\ \omega_i(f)<", r"\varepsilon", font_size=38, color=BLUE)]
        rows[3][1].set_color(ORANGE)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(*rows, src).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.7, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body), 12.7).next_to(head, DOWN, buff=0.65)
        self.until_phrase("Հիշենք հիմնականը")
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        self.until_phrase("նախ ընտրում ենք էպսիլոնը")
        self.play(FadeIn(VGroup(*rows[0][:2])), run_time=0.6)
        self.play(Wiggle(rows[0][1], scale_value=1.2), run_time=0.7)
        self.until_phrase("հետո մեկ դելտա՝ բոլոր զույգերի համար")
        self.play(FadeIn(VGroup(*rows[0][2:])), run_time=0.6)
        self.play(Wiggle(rows[0][3], scale_value=1.2), run_time=0.7)
        self.until_phrase("Բաց միջակայքում անընդհատությունը կարող է բավարար չլինել")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.play(Circumscribe(rows[1][1], color=RED), run_time=0.8)
        self.until_phrase("Հատվածում անընդհատությունը տալիս է հավասարաչափ անընդհատություն")
        self.play(FadeIn(rows[2]), run_time=0.7)
        self.play(Circumscribe(rows[2], color=BLUE), run_time=0.9)
        self.until_phrase("Փոքր տրամագծով տրոհման ամեն ենթահատվածում տատանումը փոքր է")
        self.play(FadeIn(rows[3]), run_time=0.7)
        self.play(Circumscribe(rows[3], color=ORANGE), run_time=0.9)
        self.finish_beat()
        self.wait(3)
