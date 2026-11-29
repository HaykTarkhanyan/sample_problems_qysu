"""Monotone jumps, continuous composites and the three basic limits (Musoyan 3.1.4-3.1.6).

The one-sided bounds and theorem 1.3's missing-value contradiction; the logarithm and nonintegral power
examples; theorem 1.4 with the book's epsilon -> eta -> delta proof; sin(1/t) and x sin(1/x); the three
limits proved by the book's logarithm identity and substitutions, including its footnote. No countability
claim occurs on the supplied printed pages 71-75. The straight jump and the two polynomial maps in the
composition picture are schematic illustrations, not additional examples attributed to the book.

Steps (from animations/, after the owner has synthesized the narration):
    uv run python tools/tts_gemini.py beats narration/discontinuities.hy.json media/narration/discontinuities/
    uv run python tools/soften_breaths.py media/narration/discontinuities/
    uv run python tools/level_narration.py media/narration/discontinuities/
    uv run python tools/render_check.py scenes/discontinuities_narrated.py DiscontinuitiesNarrated
    uv run python tools/render_check.py scenes/discontinuities_narrated.py DiscontinuitiesNarrated --quality f --strict
Nineteen Armenian beats, approximately 7.4 minutes at 700 characters/minute; actual length follows the clips.
Source checks require neither a narration manifest nor rendering. All phrase anchors are direct literals.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, GrowFromCenter, Indicate, Line, MathTex, Rectangle, RoundedRectangle,
    SurroundingRectangle, Transform, ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from function_limit_narrated import FunctionLimitNarrated  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 3.1.4-3.1.6, էջեր 71-75"
PANEL_X = 5.1


def damped(x):
    """The book's h, with its continuous extension at zero; no division warning at zero."""
    x = np.asarray(x, dtype=float)
    inverse = np.divide(1.0, x, out=np.zeros_like(x), where=x != 0)
    return x * np.sin(inverse)


def phi_picture(t):
    """Schematic inner map, centred at t_0 = x_0 = 0 in local coordinates."""
    t = np.asarray(t)
    return 0.55 * t + 0.2 * t ** 3


def outer_picture(x):
    """Schematic outer map; eta=0.6 fits epsilon=0.65 in the picture."""
    x = np.asarray(x)
    return 0.6 * x + 0.2 * x ** 3


def limit_row(expression, result, size=38):
    """A blue function expression and an orange limiting value, kept as explicit TeX parts."""
    row = MathTex(expression, r"\longrightarrow", result, font_size=size, color=INK)
    row[0].set_color(BLUE)
    row[2].set_color(ORANGE)
    return fit(row, 12.4)


class DiscontinuitiesNarrated(FunctionLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "discontinuities"

    def construct(self):
        head = title("Ուսումնասիրենք խզումները, բարդ ֆունկցիան և սահմանները")
        self.add(head)
        steps = (self.monotone_jumps, self.endpoint, self.criterion, self.elementary_examples,
                 self.composite, self.composition_proof, self.oscillation, self.damped_example,
                 self.three_limits, self.logarithm_proof, self.exponential_proof, self.power_proof,
                 self.special_cases, self.closing_card)
        for i, step in enumerate(steps):
            step(head)
            if i < len(steps) - 1:  # the final card remains; bound methods must not be compared with `is`
                self.fade_all(keep=[head])

    # Geometry budget: plot x=-5.0..2.6; end label ends before 3.2; panel x=3.6..6.6.
    # Plot y=-0.6..2.6; lower statements use y=-1.3..-3.45. Labels have 0.3 frame margin.
    def plot_axes(self, xr, yr, x_name="x", x_length=7.6, y_length=3.2, center=(-1.2, 1.0, 0)):
        ax = Axes(x_range=xr, y_range=yr, x_length=x_length, y_length=y_length, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to(center)
        name = tex(x_name, 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        return ax, name

    def panel(self, mob, y, width=3.0):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def lower(self, mob, y=-1.55):
        return fit(mob, 12.4).move_to([0, y, 0])

    def hole(self, point):
        return Circle(radius=0.075, color=BLUE, stroke_width=3).set_fill(BG, opacity=1).move_to(point)

    def active(self, piece, gloss, frame=None, link=None, color=INK):
        """Read a whole clause; move one frame and connect it to its geometric meaning."""
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.20)
        box = SurroundingRectangle(piece, color=color, buff=0.10, stroke_width=3)
        animations = [FadeIn(piece), FadeIn(word)]
        animations.append(Create(box) if frame is None else Transform(frame, box))
        if link is not None:
            animations.append(Circumscribe(link, color=color, buff=0.08, stroke_width=4))
        self.play(*animations, run_time=0.75)
        return box if frame is None else frame, word

    def eps_measure(self, ax, center, eps, x, name=r"\varepsilon"):
        arrows = VGroup(*[Arrow(ax.c2p(x, center), ax.c2p(x, center + s * eps), buff=0,
                               color=ORANGE, stroke_width=4, max_tip_length_to_length_ratio=0.22)
                         for s in (-1, 1)])
        names = VGroup(*[tex(name, 28, ORANGE).next_to(a, LEFT, buff=0.10) for a in arrows])
        return VGroup(arrows, names)

    def input_measure(self, ax, d, y, name=r"\delta"):
        arrows = VGroup(*[Arrow(ax.c2p(0, y), ax.c2p(s * d, y), buff=0, color=BLUE,
                               stroke_width=4, max_tip_length_to_length_ratio=0.22) for s in (-1, 1)])
        names = VGroup(*[tex(name, 28, BLUE).next_to(a, DOWN, buff=0.10) for a in arrows])
        return VGroup(arrows, names)

    def judged(self, ax, f, d, center, eps, red_width=9):
        """A blue curve inside the window; escaping pieces are thick red with a persistent halo.

        Phase-spaced samples resolve sin(1/x) near zero; the tiny omitted centre is covered by |h|<=|x|.
        There is no per-frame TeX compilation and no animation of always_redraw for emphasis.
        """
        positive = 1 / np.linspace(1 / d, 1 / 0.003, 900)
        xs = np.concatenate((-positive, positive[::-1]))
        ys = f(xs)
        inside = np.abs(ys - center) < eps
        pieces, start = VGroup(), 0
        for i in range(1, len(xs) + 1):
            split = i == len(xs) or inside[i] != inside[start] or xs[i - 1] < 0 < xs[i]
            if split:
                if i - start >= 2:
                    col = BLUE if inside[start] else RED
                    path = ax.plot_line_graph(xs[start:i], ys[start:i], add_vertex_dots=False,
                                              line_color=col, stroke_width=5 if inside[start] else red_width)["line_graph"]
                    if not inside[start]:
                        pieces.add(path.copy().set_stroke(RED, width=22, opacity=0.30))
                    pieces.add(path)
                start = i
        return pieces

    def oscillatory_graph(self, ax, weighted=False, upper=0.42):
        # Equal steps of phase, rather than equal x steps, avoid aliasing near the vertical axis.
        xs = 1 / np.linspace(1 / upper, 1 / 0.003, 1800)
        f = damped if weighted else lambda x: np.sin(1 / x)
        signs = (-1, 1) if weighted else (1,)
        return VGroup(*[ax.plot_line_graph(s * xs, f(s * xs), add_vertex_dots=False,
                                           line_color=BLUE, stroke_width=2.5)["line_graph"] for s in signs])

    def jump_picture(self):
        ax, name = self.plot_axes([-2, 2, 1], [-0.75, 1.75, 0.5])
        left = Line(ax.c2p(-2, -0.5), ax.c2p(0, 0), color=BLUE, stroke_width=5)
        right = Line(ax.c2p(0, 1), ax.c2p(2, 1.5), color=BLUE, stroke_width=5)
        holes = VGroup(self.hole(ax.c2p(0, 0)), self.hole(ax.c2p(0, 1)))
        value = Dot(ax.c2p(0, 0.5), radius=0.08, color=BLUE)
        xzero = tex("x_0", 30, BLUE).next_to(ax.c2p(0, 0), DOWN, buff=0.17)
        return ax, name, left, right, holes, value, xzero

    def height(self, ax, y, text, color=INK):
        # At the actual y, outside the left plot border, never on the curve.
        guide = DashedLine(ax.c2p(-2, y), ax.c2p(0, y), color=MUTED, stroke_width=1.5,
                           dash_length=0.07)
        name = fit(tex(text, 28, color), 1.45).next_to(ax.c2p(-2, y), LEFT, buff=0.15)
        return VGroup(guide, name)

    # Beats 1-2: the book's non-strict meaning of increasing and its finite one-sided bounds.
    def monotone_jumps(self, head):
        self.beat("monotone")
        ax, xn, left, right, holes, value, xzero = self.jump_picture()
        self.until_phrase("Նայեք աճող ֆունկցիայի գրաֆիկին")
        self.play(Create(ax), FadeIn(xn), Create(left), Create(right), FadeIn(holes), FadeIn(value), run_time=1.2)
        definition = self.lower(MathTex(r"x_1<x_2", r"\quad\Longrightarrow\quad", r"f(x_1)\le f(x_2)",
                                        font_size=40, color=BLUE))
        samples = VGroup(*[VGroup(Dot(ax.c2p(x, x / 4), radius=0.07, color=BLUE),
                                  tex(f"x_{i}", 28, BLUE).next_to(ax.c2p(x, x / 4), DOWN, buff=0.2))
                          for i, x in enumerate((-1.7, -0.3), start=1)])
        self.until_phrase("եթե իքս մեկը փոքր է իքս երկուսից")
        self.play(FadeIn(samples), run_time=0.5)
        frame, wif = self.active(definition[0], "եթե", link=samples, color=BLUE)
        self.until_phrase("ապա առաջին արժեքը չի գերազանցում երկրորդը")
        frame, wthen = self.active(definition[1:], "ապա", frame, left, BLUE)
        movement = Arrow(ax.c2p(-1.7, -0.6), ax.c2p(-0.3, -0.25), buff=0,
                         color=BLUE, stroke_width=4)
        self.play(GrowArrow(movement), Indicate(left, color=BLUE), run_time=1.0)
        jump = Line(ax.c2p(0, 0), ax.c2p(0, 1), color=RED, stroke_width=9)
        halo = jump.copy().set_stroke(RED, width=24, opacity=0.3)
        self.until_phrase("Գրաֆիկը կարող է թռիչք ունենալ")
        self.play(FadeIn(halo), Create(jump), run_time=0.6)
        self.play(Wiggle(jump, scale_value=1.12), run_time=0.9)
        self.finish_beat()

        self.beat("one_sided")
        self.until_phrase("Վերցնենք ներքին իքս զրո կետը")
        self.play(FadeOut(VGroup(definition, frame, wif, wthen, samples)), FadeOut(movement),
                  FadeOut(halo), FadeOut(jump), FadeIn(xzero), run_time=0.6)
        lheight = self.height(ax, 0, r"f(x_0-)")
        vheight = self.height(ax, 0.5, r"f(x_0)")
        rheight = self.height(ax, 1, r"f(x_0+)")
        bounds = MathTex(r"f(x_0-)\le", r"f(x_0)", r"\le f(x_0+)", font_size=42, color=INK)
        self.lower(bounds, -1.35)
        self.until_phrase("ձախ սահմանը վերջավոր է")
        self.play(FadeIn(lheight), FadeIn(vheight), FadeIn(bounds[0]), FadeIn(bounds[1]), run_time=0.8)
        self.play(Circumscribe(holes[0], Circle, color=BLUE, buff=0.09), run_time=0.8)
        self.until_phrase("Աջ սահմանն էլ վերջավոր է")
        self.play(FadeIn(rheight), FadeIn(bounds[2]), run_time=0.7)
        continuous = self.lower(tex(r"f(x_0\pm)=f(x_0)", 36, BLUE), -2.25)
        cword = label("աջից կամ ձախից անընդհատ", 24, BLUE).next_to(continuous, RIGHT, buff=0.3)
        fit(VGroup(continuous, cword), 12.4).set_x(0)
        self.until_phrase("Հավասարության դեպքում")
        self.play(FadeIn(continuous), FadeIn(cword), run_time=0.7)
        first = self.lower(label("Խիստ անհավասարություն՝ առաջին սեռի խզում", 28, RED), -3.12)
        self.until_phrase("խիստ անհավասարության դեպքում")
        self.play(FadeIn(first), Indicate(VGroup(holes, value), color=RED, scale_factor=1.5), run_time=0.8)
        self.finish_beat()

    # Beat 3: distinguish included points from the book's excluded-endpoint exception.
    def endpoint(self, head):
        self.beat("endpoint")
        rule = self.lower(label("Մոնոտոն՝ անընդհատ կամ առաջին սեռի խզում", 30, BLUE), 1.85)
        self.until_phrase("Մոնոտոն ֆունկցիան իր միջակայքի կետում")
        self.play(FadeIn(rule), run_time=0.7)
        side = self.lower(label("Ծայրակետ՝ համապատասխան միակողմանի սահման", 26, MUTED), 0.95)
        self.until_phrase("Ծայրակետում դիտարկում ենք միայն համապատասխան կողմը")
        self.play(FadeIn(side), run_time=0.6)
        exception = self.lower(label("Չպատկանող ծայրակետ՝ հնարավոր է երկրորդ սեռի խզում", 26, RED), -0.05)
        self.until_phrase("հնարավոր է երկրորդ սեռի խզում")
        self.play(FadeIn(exception), run_time=0.7)
        self.play(Wiggle(exception, scale_value=1.05), run_time=0.8)
        ax, xn = self.plot_axes([0, 3, 1], [0, 4, 1], y_length=2.5, center=(-1.2, -1.75, 0))
        curve = ax.plot(lambda x: 1 / x, x_range=[0.25, 3], color=BLUE, stroke_width=5)
        formula = self.panel(tex(r"f(x)=1/x", 36, BLUE), -1.0)
        excluded = self.hole(ax.c2p(0, 0))
        self.until_phrase("մեկ բաժանած իքսը")
        self.play(Create(ax), FadeIn(xn), Create(curve), FadeIn(formula), FadeIn(excluded), run_time=1.0)
        result = self.panel(tex(r"\lim_{x\to0+}\frac1x=+\infty", 34, RED), -2.15)
        up = Arrow(ax.c2p(0.4, 2.5), ax.c2p(0.27, 3.75), color=BLUE, buff=0, stroke_width=4)
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(GrowArrow(up), FadeIn(result), run_time=0.8)
        self.finish_beat()

    # Beats 4-5: theorem 1.3, followed by precisely its gap contradiction (not a countability proof).
    def criterion(self, head):
        self.beat("criterion")
        ax, xn, left, right, holes, value, xzero = self.jump_picture()
        continuous = Line(ax.c2p(-2, -0.5), ax.c2p(2, 1.5), color=BLUE, stroke_width=5)
        rail = Line([PANEL_X, ax.c2p(0, -0.5)[1], 0], [PANEL_X, ax.c2p(0, 1.5)[1], 0],
                    color=ORANGE, stroke_width=7)
        rname = tex("Y=f(X)", 32, ORANGE).next_to(rail, UP, buff=0.2)
        tname = self.lower(label("Թեորեմ 1.3", 28, MUTED), -0.95)
        p1 = VGroup(tex("f", 36, BLUE), label("մոնոտոն է", 28), tex("X", 36, BLUE), label("միջակայքում", 28))
        p1.arrange(RIGHT, buff=0.16)
        p2 = VGroup(tex("Y=f(X)", 36, ORANGE), label("միջակայք է", 28)).arrange(RIGHT, buff=0.2)
        p3 = VGroup(tex(r"\Longrightarrow", 40), tex("f", 36, BLUE), label("անընդհատ է", 28), tex("X", 36, BLUE))
        p3.arrange(RIGHT, buff=0.18)
        fit(VGroup(p1, p2).arrange(RIGHT, buff=0.7), 12.4).move_to([0, -1.65, 0])
        self.lower(p3, -2.85)
        self.until_phrase("Թեորեմ մեկ կետ երեք")
        self.play(Create(ax), FadeIn(xn), FadeIn(tname), run_time=0.7)
        self.until_phrase("Եթե ֆունկցիան մոնոտոն է իքս միջակայքում")
        self.play(Create(continuous), FadeIn(value), run_time=0.65)
        frame, w1 = self.active(p1, "եթե", link=continuous, color=BLUE)
        self.until_phrase("արժեքների իգրեկ բազմությունն էլ միջակայք է")
        self.play(Create(rail), FadeIn(rname), run_time=0.6)
        frame, w2 = self.active(p2, "և", frame, rail, ORANGE)
        self.until_phrase("ապա ֆունկցիան անընդհատ է")
        frame, w3 = self.active(p3, "ապա", frame, value, BLUE)
        self.until_phrase("բացառում է թռիչքը")
        self.play(Circumscribe(rail, color=ORANGE, buff=0.12), run_time=0.9)
        self.finish_beat()

        self.beat("gap_proof")
        self.until_phrase("Ենթադրենք՝ ձախ սահմանը փոքր է կետի արժեքից")
        self.play(FadeOut(VGroup(p1, p2, p3, w1, w2, w3, frame, tname, continuous)),
                  Create(left), Create(right), FadeIn(holes), FadeIn(xzero),
                  FadeIn(self.height(ax, 0, r"f(x_0-)")), FadeIn(self.height(ax, 0.5, r"f(x_0)")), run_time=0.7)
        x1, y1 = -1.2, -1.2 / 4
        sample = Dot(ax.c2p(x1, y1), radius=0.08, color=BLUE)
        x1name = tex("x_1", 30, BLUE).next_to(ax.c2p(x1, y1), DOWN, buff=0.2)
        inequality = self.lower(tex(r"f(x_1)\le f(x_0-)<f(x_0)", 42, BLUE), -1.35)
        self.until_phrase("Վերցնենք իքս մեկ")
        self.play(FadeIn(sample), FadeIn(x1name), FadeIn(inequality), run_time=0.7)
        gap = Line([PANEL_X, ax.c2p(0, 0)[1], 0], [PANEL_X, ax.c2p(0, 0.5)[1], 0],
                   color=RED, stroke_width=12)
        gap_halo = gap.copy().set_stroke(RED, width=28, opacity=0.3)
        missing = self.lower(tex(r"(f(x_0-),f(x_0))\cap Y=\varnothing", 40, RED), -2.35)
        self.until_phrase("Թռիչքի բաց միջակայքի ոչ մի արժեք ֆունկցիան չի ընդունում")
        self.play(FadeIn(gap_halo), Create(gap), FadeIn(missing), run_time=0.7)
        self.until_phrase("ձախ կողմում արժեքները չեն գերազանցում ձախ սահմանը")
        self.play(Indicate(left, color=BLUE, scale_factor=1.1), run_time=0.9)
        self.until_phrase("աջ կողմում փոքր չեն կետի արժեքից")
        self.play(Indicate(VGroup(value, right), color=BLUE, scale_factor=1.1), run_time=0.9)
        contradiction = self.lower(label("Միջակայքը չի կարող բաց թողնել այս արժեքները", 26, RED), -3.25)
        self.until_phrase("արժեքների միջակայքը պետք է պարունակեր այդ թվերը")
        self.play(FadeIn(contradiction), Circumscribe(gap, color=RED, buff=0.14), run_time=0.9)
        self.finish_beat()

    # Beats 6-7: the book's surjectivity witnesses for log_a x and x^alpha.
    def elementary_examples(self, head):
        self.beat("log_example")
        ax, xn = self.plot_axes([0, 3, 1], [-1.5, 1.5, 1])
        positive = ax.plot(np.log, x_range=[math.exp(-1.4), 3], color=BLUE, stroke_width=4)
        negative = ax.plot(lambda x: -np.log(x), x_range=[math.exp(-1.4), 3], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=\log_a x", 36, BLUE), 2.0)
        condition = self.panel(tex(r"a>0,\quad a\ne1", 32), 1.05)
        increasing = tex("a>1", 30, BLUE).move_to(ax.c2p(2.3, 1.3))
        decreasing = tex("0<a<1", 30, BLUE).move_to(ax.c2p(2.1, -1.3))
        domain = self.lower(tex(r"X=(0,+\infty)", 36, BLUE), -1.3)
        self.until_phrase("Կիրառենք հայտանիշը լոգարիթմին")
        self.play(Create(ax), FadeIn(xn), FadeIn(name), run_time=0.7)
        self.until_phrase("դրական և մեկից տարբեր")
        self.play(FadeIn(condition), run_time=0.6)
        self.until_phrase("Ֆունկցիան մոնոտոն է")
        self.play(Create(positive), Create(negative), FadeIn(increasing), FadeIn(decreasing), run_time=1.2)
        self.until_phrase("դրական կիսաառանցքի վրա")
        self.play(FadeIn(domain), run_time=0.5)
        ran = self.panel(tex(r"Y=\mathbb R", 36, ORANGE), 0.1)
        self.until_phrase("ամբողջ իրական առանցքն է")
        self.play(FadeIn(ran), run_time=0.6)
        witness = self.lower(tex(r"x_0=a^{y_0}>0,\qquad \log_a(a^{y_0})=y_0", 40, BLUE), -2.2)
        self.until_phrase("իքսը վերցնելով ա-ի իգրեկ զրո աստիճանը")
        self.play(FadeIn(witness), run_time=0.7)
        self.play(Wiggle(witness, scale_value=1.06), run_time=0.8)
        conclusion = self.lower(label("Մոնոտոնություն և արժեքների միջակայք՝ անընդհատություն", 27, BLUE), -3.2)
        self.until_phrase("Ուրեմն լոգարիթմն անընդհատ է")
        self.play(FadeIn(conclusion), Circumscribe(ran, color=ORANGE), run_time=0.8)
        self.finish_beat()

        self.beat("power_example")
        self.until_phrase("Հաջորդ օրինակն իքսի ալֆա աստիճանն է")
        self.fade_all(keep=[head], run_time=0.35)
        ax, xn = self.plot_axes([0, 3, 1], [0, 2.5, 1])
        name = self.panel(tex(r"f(x)=x^\alpha", 38, BLUE), 2.05)
        condition = self.panel(tex(r"\alpha\notin\mathbb Z", 34), 1.15)
        self.play(Create(ax), FadeIn(xn), FadeIn(name), run_time=0.7)
        self.until_phrase("ալֆան ամբողջ թիվ չէ")
        self.play(FadeIn(condition), run_time=0.5)
        inc = ax.plot(np.sqrt, x_range=[0.03, 3], color=BLUE, stroke_width=4)
        dec = ax.plot(lambda x: 1 / np.sqrt(x), x_range=[0.17, 3], color=BLUE, stroke_width=4)
        inc_name = tex(r"\alpha>0", 30, BLUE).move_to(ax.c2p(2.3, 2.15))
        dec_name = tex(r"\alpha<0", 30, BLUE).move_to(ax.c2p(2.2, 0.25))
        self.until_phrase("աճում է դրական ալֆայի դեպքում")
        self.play(Create(inc), FadeIn(inc_name), run_time=0.8)
        self.until_phrase("նվազում՝ բացասականի դեպքում")
        self.play(Create(dec), FadeIn(dec_name), run_time=0.8)
        witness = self.lower(tex(r"y_0>0:\quad x_0=y_0^{1/\alpha}>0,\quad x_0^\alpha=y_0", 40, BLUE), -1.45)
        self.until_phrase("նրա մեկ բաժանած ալֆա աստիճանում")
        self.play(FadeIn(witness), run_time=0.7)
        ran = self.lower(tex(r"X=Y=(0,+\infty)", 40, ORANGE), -2.35)
        self.until_phrase("Արժեքների բազմությունը դրական կիսաառանցքն է")
        self.play(FadeIn(ran), run_time=0.65)
        conclusion = self.lower(label("Թեորեմ 1.3՝ անընդհատություն", 28, BLUE), -3.25)
        self.until_phrase("ֆունկցիան անընդհատ է")
        self.play(FadeIn(conclusion), Circumscribe(ran, color=ORANGE), run_time=0.8)
        self.finish_beat()

    # Beat 8: definition of composition and theorem 1.4, read as complete clauses.
    def composite(self, head):
        self.beat("composite")
        intro = label("Բարդ ֆունկցիա", 32, BLUE).move_to([0, 2.15, 0])
        t = tex("t", 48, BLUE)
        a1 = tex(r"\xrightarrow{\ \varphi\ }", 44, BLUE)
        x = tex(r"\varphi(t)\in X", 44, BLUE)
        a2 = tex(r"\xrightarrow{\ f\ }", 44, BLUE)
        y = tex(r"g(t)=f(\varphi(t))", 44, BLUE)
        fit(VGroup(t, a1, x, a2, y).arrange(RIGHT, buff=0.3), 12.4).move_to([0, 1.15, 0])
        self.until_phrase("Բարդ ֆունկցիան կառուցենք երկու քայլով")
        self.play(FadeIn(intro), FadeIn(t), run_time=0.6)
        self.until_phrase("Նախ տե-ից ստանում ենք ֆի տե")
        self.play(FadeIn(a1), FadeIn(x), run_time=0.7)
        self.until_phrase("հետո՝ էֆ ֆի տե")
        self.play(FadeIn(a2), FadeIn(y), run_time=0.7)
        domains = self.lower(tex(r"\varphi:T\to X,\qquad f:X\to\mathbb R", 38), 0.15)
        self.until_phrase("Ֆի-ն տե միջակայքը տանում է իքս միջակայք")
        self.play(FadeIn(domains), run_time=0.6)
        thm = self.lower(label("Թեորեմ 1.4", 28, MUTED), -0.45).to_edge(LEFT, buff=0.5)
        p1 = VGroup(tex(r"\varphi", 36, BLUE), label("անընդհատ է", 27), tex(r"t_0\in T", 36, BLUE))
        p2 = VGroup(tex("f", 36, BLUE), label("անընդհատ է", 27), tex(r"x_0=\varphi(t_0)", 36, BLUE))
        p3 = VGroup(tex(r"g=f(\varphi)", 36, BLUE), label("անընդհատ է", 27), tex("t_0", 36, BLUE))
        for row in (p1, p2, p3):
            fit(row.arrange(RIGHT, buff=0.2), 12.4)
        VGroup(p1, p2, p3).arrange(DOWN, buff=0.4).move_to([0, -1.95, 0])
        self.until_phrase("Թեորեմ մեկ կետ չորս")
        self.play(FadeIn(thm), run_time=0.5)
        self.until_phrase("եթե ֆի-ն անընդհատ է տե զրոյում")
        frame, _ = self.active(p1, "եթե", link=VGroup(t, a1, x), color=BLUE)
        self.until_phrase("իսկ էֆ-ը՝ իքս զրո հավասար ֆի տե զրո կետում")
        frame, _ = self.active(p2, "և", frame, VGroup(x, a2, y), BLUE)
        self.until_phrase("ապա բարդ ֆունկցիան անընդհատ է տե զրոյում")
        self.active(p3, "ապա", frame, y, BLUE)
        self.finish_beat()

    # Beats 9-10: the epsilon/eta/delta proof, with both measuring arrows and geometric links.
    def composition_proof(self, head):
        self.beat("outer_budget")
        inner, it = self.plot_axes([-1.3, 1.3, 1], [-1.15, 1.15, 1], "t", 4.4, 2.5, (-3.25, 1.0, 0))
        outer, ox = self.plot_axes([-1.3, 1.3, 1], [-1.15, 1.15, 1], "x", 4.4, 2.5, (3.25, 1.0, 0))
        icurve = inner.plot(phi_picture, x_range=[-1.25, 1.25], color=BLUE, stroke_width=4)
        ocurve = outer.plot(outer_picture, x_range=[-1.2, 1.2], color=BLUE, stroke_width=4)
        names = VGroup(tex(r"\varphi(t)", 32, BLUE).next_to(inner, UP, buff=0.15),
                       tex("f(x)", 32, BLUE).next_to(outer, UP, buff=0.15))
        origins = VGroup(tex("t_0", 28, MUTED).next_to(inner.c2p(0, 0), DOWN + LEFT, buff=0.12),
                          tex("x_0", 28, MUTED).next_to(outer.c2p(0, 0), DOWN + LEFT, buff=0.12))
        schematic = self.lower(label("Սխեմատիկ պատկեր. տեղային կոորդինատներ", 22, MUTED), -0.75)
        self.until_phrase("Ապացուցենք")
        self.play(Create(inner), Create(outer), FadeIn(it), FadeIn(ox), Create(icurve), Create(ocurve),
                  FadeIn(names), FadeIn(origins), FadeIn(schematic), run_time=1.0)
        eps, eta, delta = 0.65, 0.6, 0.7
        oband = self.band(outer, 0, eps, -1.3, 1.3)
        omeas = self.eps_measure(outer, 0, eps, -1.05)
        owindow = self.window(outer, eta, -1.15, 1.15)
        imeas = self.input_measure(outer, eta, -0.88, r"\eta")
        q1 = MathTex(r"\forall", r"\varepsilon", r">0", font_size=36, color=INK)
        q1[1].set_color(ORANGE)
        q2 = tex(r"\exists\eta>0:", 36, BLUE)
        q3 = tex(r"x\in X,\ |x-x_0|<\eta", 36, BLUE)
        q4 = MathTex(r"\Longrightarrow\ |f(x)-f(x_0)|<", r"\varepsilon", font_size=36, color=INK)
        q4[1].set_color(ORANGE)
        fit(VGroup(q1, q2).arrange(RIGHT, buff=0.8), 12.4).move_to([0, -1.4, 0])
        fit(VGroup(q3, q4).arrange(RIGHT, buff=0.5), 12.4).move_to([0, -2.6, 0])
        self.until_phrase("Ցանկացած դրական էպսիլոնի համար")
        self.play(FadeIn(oband), FadeIn(omeas), run_time=0.6)
        frame, w1 = self.active(q1, "ամեն", link=oband, color=ORANGE)
        self.until_phrase("ընտրենք դրական էտա")
        frame, w2 = self.active(q2, "գոյություն ունի", frame, ocurve, BLUE)
        self.until_phrase("Եթե իքսն իքս զրոյից էտայից փոքր հեռավորության վրա է")
        self.play(FadeIn(owindow), FadeIn(imeas), run_time=0.6)
        frame, w3 = self.active(q3, "եթե", frame, owindow, BLUE)
        good_outer = outer.plot(outer_picture, x_range=[-eta, eta], color=BLUE, stroke_width=8)
        self.until_phrase("ապա էֆ-ի արժեքը կետի արժեքից տարբերվում է էպսիլոնից ավելի փոքր չափով")
        self.play(FadeIn(good_outer), run_time=0.5)
        frame, w4 = self.active(q4, "ապա", frame, good_outer, ORANGE)
        self.finish_beat()

        self.beat("inner_budget")
        old = VGroup(q1, q2, q3, q4, w1, w2, w3, w4, frame)
        p1 = tex(r"\exists\delta>0:", 36, BLUE)
        p2 = tex(r"t\in T,\ |t-t_0|<\delta", 36, BLUE)
        p3 = tex(r"\Longrightarrow\ |\varphi(t)-\varphi(t_0)|<\eta", 36, BLUE)
        self.lower(p1, -1.35)
        fit(VGroup(p2, p3).arrange(RIGHT, buff=0.4), 12.4).move_to([0, -2.45, 0])
        iband = self.band(inner, 0, eta, -1.3, 1.3)
        ioutput = self.eps_measure(inner, 0, eta, -1.05, r"\eta")
        iwindow = self.window(inner, delta, -1.15, 1.15)
        idistance = self.input_measure(inner, delta, -0.88)
        self.until_phrase("Ֆի-ի անընդհատությունից այդ էտայի համար")
        self.play(FadeOut(old), FadeIn(iband), FadeIn(ioutput), run_time=0.6)
        self.until_phrase("ընտրենք դրական դելտա")
        frame, v1 = self.active(p1, "գոյություն ունի", link=icurve, color=BLUE)
        self.until_phrase("Եթե տեն տե զրոյից դելտայից փոքր հեռավորության վրա է")
        self.play(FadeIn(iwindow), FadeIn(idistance), run_time=0.6)
        frame, v2 = self.active(p2, "եթե", frame, iwindow, BLUE)
        self.until_phrase("ապա ֆի տեն իքս զրոյից էտայից փոքր հեռավորության վրա է")
        frame, v3 = self.active(p3, "ապա", frame, iband, ORANGE)
        transfer = Arrow(inner.get_right() + RIGHT * 0.12, outer.get_left() + LEFT * 0.12,
                         color=BLUE, buff=0.05, stroke_width=5)
        self.until_phrase("Բարդ ֆունկցիայի արժեքը կետի արժեքից")
        self.play(GrowArrow(transfer), Circumscribe(good_outer, color=BLUE, buff=0.12), run_time=0.9)
        order = MathTex(r"\varepsilon", r"\longrightarrow\eta\longrightarrow", r"\delta",
                        font_size=38, color=INK)
        order[0].set_color(ORANGE)
        order[2].set_color(BLUE)
        self.lower(order, -3.35)
        self.until_phrase("Կարգն է՝ էպսիլոն, էտա, դելտա")
        self.play(FadeIn(order), FadeOut(VGroup(frame, v1, v2, v3)), run_time=0.6)
        self.play(Wiggle(order, scale_value=1.12), run_time=0.9)
        self.finish_beat()

    # Beat 11: recall the earlier sin(1/t) example; sweep every candidate band, not just one candidate.
    def oscillation(self, head):
        self.beat("oscillation")
        ax, tn = self.plot_axes([0, 0.42, 0.1], [-1.25, 1.5, 1], "t")
        graph = self.oscillatory_graph(ax)
        name = self.panel(tex(r"g(t)=\sin\frac1t", 38, BLUE), 2.05)
        self.until_phrase("Հիշենք մեկ բաժանած տեի սինուսը")
        self.play(Create(ax), FadeIn(tn), Create(graph), FadeIn(name), run_time=1.1)
        continuous = self.lower(tex(r"t\ne0", 38, BLUE), -1.3)
        self.until_phrase("զրոյից տարբեր կետերում")
        self.play(FadeIn(continuous), run_time=0.6)
        ask = self.panel(tex(r"A\ =\ ?", 38, ORANGE), 1.05)
        self.until_phrase("որևէ թեկնածու կարո՞ղ է սահման լինել")
        self.play(FadeIn(ask), run_time=0.6)
        zero_xs = [1 / (math.pi * k) for k in range(1, 7)]
        one_xs = [1 / (math.pi / 2 + 2 * math.pi * k) for k in range(1, 7)]
        levels = VGroup(*[DashedLine(ax.c2p(0, y), ax.c2p(0.42, y), color=MUTED,
                                     dash_length=0.07, stroke_width=2) for y in (0, 1)])
        values = VGroup(*[Dot(ax.c2p(x, 0), radius=0.06, color=BLUE) for x in zero_xs],
                        *[Dot(ax.c2p(x, 1), radius=0.06, color=BLUE) for x in one_xs])
        labels = VGroup(*[tex(str(y), 28, MUTED).next_to(ax.c2p(0, y), LEFT, buff=0.15) for y in (0, 1)])
        self.until_phrase("կրկնվում են և՛ զրո, և՛ մեկ արժեքները")
        self.play(FadeIn(levels), FadeIn(values), FadeIn(labels), run_time=0.8)
        candidate = ValueTracker(0.5)
        strip = always_redraw(lambda: self.band(ax, candidate.get_value(), 0.25, 0, 0.42))
        eps_read = self.panel(tex(r"\varepsilon=\tfrac14", 34, ORANGE), 0.1)
        eps_arrow = self.eps_measure(ax, 0.5, 0.25, 0.39)
        self.until_phrase("Էպսիլոնը մեկ չորրորդ վերցնելիս")
        self.play(FadeIn(strip), FadeIn(eps_read), FadeIn(eps_arrow), run_time=0.7)
        width = DoubleArrow(ax.c2p(0.435, 0.25), ax.c2p(0.435, 0.75), buff=0, color=ORANGE,
                            stroke_width=4, max_tip_length_to_length_ratio=0.18)
        width_name = tex(r"\tfrac12", 30, ORANGE).next_to(width, RIGHT, buff=0.1)
        distance = DoubleArrow(ax.c2p(0.48, 0), ax.c2p(0.48, 1), buff=0, color=INK,
                               stroke_width=4, max_tip_length_to_length_ratio=0.1)
        distance_name = tex("1", 30).next_to(distance, RIGHT, buff=0.1)
        self.until_phrase("շերտի լայնությունը մեկ երկրորդ է")
        self.play(FadeOut(eps_arrow), GrowFromCenter(width), FadeIn(width_name), run_time=0.65)
        self.until_phrase("արժեքների հեռավորությունը՝ մեկ")
        self.play(GrowFromCenter(distance), FadeIn(distance_name), run_time=0.65)
        self.play(Wiggle(VGroup(width_name, distance_name), scale_value=1.35), run_time=0.8)
        failure = always_redraw(lambda: VGroup(*[
            VGroup(Dot(ax.c2p(x, y), radius=0.13, color=RED, fill_opacity=0.25),
                   Dot(ax.c2p(x, y), radius=0.07, color=RED))
            for x, y in [(zero_xs[0], 0), (one_xs[0], 1)] if abs(y - candidate.get_value()) >= 0.25]))
        self.until_phrase("Շերտը շարժելն էլ չի օգնում")
        self.play(FadeIn(failure), candidate.animate.set_value(0), run_time=1.0)
        self.play(candidate.animate.set_value(1), run_time=1.4)
        self.play(candidate.animate.set_value(0.5), run_time=1.0)
        conclusion = self.lower(label("Զրո կետում սահման գոյություն չունի", 30, RED), -2.4)
        self.until_phrase("սահման գոյություն չունի")
        self.play(FadeIn(conclusion), Circumscribe(ask, color=RED), run_time=0.8)
        self.finish_beat()

    # Beats 12-13: the squeeze and a genuine failed-old-delta -> successful-new-delta search.
    def damped_example(self, head):
        self.beat("damped")
        ax, xn = self.plot_axes([-1.1, 1.1, 1], [-1.1, 1.1, 1])
        graph = self.oscillatory_graph(ax, weighted=True, upper=1.1)
        formula = self.panel(tex(r"h(x)=x\sin\frac1x", 36, BLUE), 2.05)
        at_zero = self.panel(tex(r"h(0)=0", 36, BLUE), 1.1)
        zero = Dot(ax.c2p(0, 0), radius=0.08, color=BLUE)
        self.until_phrase("Իքս անգամ մեկ բաժանած իքսի սինուսի համար")
        self.play(Create(ax), FadeIn(xn), Create(graph), FadeIn(formula), run_time=1.0)
        self.until_phrase("զրոյում սահմանենք արժեքը զրո")
        self.play(FadeIn(zero), FadeIn(at_zero), run_time=0.6)
        estimate = self.lower(tex(r"|h(x)|=|x\sin(1/x)|\le|x|", 42, BLUE), -1.35)
        self.until_phrase("Մոդուլը չի գերազանցում իքսի մոդուլը")
        self.play(FadeIn(estimate), run_time=0.7)
        envelopes = VGroup(*[Line(ax.c2p(-1.1, -s * 1.1), ax.c2p(1.1, s * 1.1),
                                  color=MUTED, stroke_width=2.5) for s in (-1, 1)])
        env_names = VGroup(tex("y=x", 28, MUTED).next_to(ax.c2p(1.0, 1.0), RIGHT, buff=0.15),
                           tex("y=-x", 28, MUTED).next_to(ax.c2p(1.0, -1.0), RIGHT, buff=0.15))
        result = self.lower(tex(r"\lim_{x\to0}h(x)=0=h(0)", 42, BLUE), -2.35)
        self.until_phrase("Երկու ուղիղների միջև սեղմված գրաֆիկի սահմանը զրո է")
        self.play(Create(envelopes), FadeIn(env_names), FadeIn(result), run_time=0.9)
        self.until_phrase("ֆունկցիան անընդհատ է նաև զրոյում")
        self.play(Circumscribe(zero, Circle, color=BLUE, buff=0.12), Wiggle(at_zero, scale_value=1.2), run_time=1.0)
        self.finish_beat()

        self.beat("damped_search")
        eps, delta = ValueTracker(0.5), ValueTracker(0.5)
        strip = always_redraw(lambda: self.band(ax, 0, eps.get_value(), -1.1, 1.1))
        window = always_redraw(lambda: self.window(ax, delta.get_value(), -1.1, 1.1))
        judged = always_redraw(lambda: self.judged(ax, damped, delta.get_value(), 0, eps.get_value()))
        emeas = always_redraw(lambda: self.eps_measure(ax, 0, eps.get_value(), -0.95))
        dmeas = always_redraw(lambda: self.input_measure(ax, delta.get_value(), -0.9))
        ehalf = self.panel(tex(r"\varepsilon=\tfrac12", 34, ORANGE), 0.15)
        dhalf = self.panel(tex(r"\delta=\tfrac12", 34, BLUE), -0.65)
        self.until_phrase("Էպսիլոնն ու դելտան սկզբում մեկ երկրորդ են")
        self.play(FadeOut(estimate), FadeOut(result), FadeOut(env_names), FadeOut(envelopes), FadeIn(strip),
                  FadeIn(window), FadeIn(judged), FadeIn(emeas), FadeIn(dmeas), FadeIn(ehalf), FadeIn(dhalf),
                  run_time=0.8)
        etenth = self.panel(tex(r"\varepsilon=\tfrac1{10}", 34, ORANGE), 0.15)
        bad_delta = self.panel(tex(r"\delta=\tfrac12", 34, RED), -0.65)
        self.until_phrase("Էպսիլոնը դարձնենք մեկ տասներորդ՝ դելտան պահելով")
        self.play(eps.animate.set_value(0.1), FadeOut(ehalf), FadeIn(etenth), FadeOut(dhalf), FadeIn(bad_delta),
                  run_time=1.4)
        # x=2/(3*pi) is inside the old window, yet |h(x)|=2/(3*pi)>1/10.
        witness_x = 2 / (3 * math.pi)
        witness = Dot(ax.c2p(witness_x, float(damped(witness_x))), radius=0.10, color=RED)
        self.until_phrase("կարմիր մասերը դուրս են գալիս նոր շերտից")
        self.play(FadeIn(witness), Circumscribe(bad_delta, color=RED, buff=0.12), run_time=0.8)
        self.play(Wiggle(witness, scale_value=1.7), run_time=0.8)
        search = self.panel(tex(r"\delta\downarrow", 34, BLUE), -0.65)
        new_delta = self.panel(tex(r"\delta=\tfrac1{10}", 34, BLUE), -0.65)
        self.until_phrase("Փոքրացնենք դելտան մինչև մեկ տասներորդ")
        self.play(FadeOut(bad_delta), FadeOut(witness), FadeIn(search), delta.animate.set_value(0.1), run_time=2.0)
        self.play(FadeOut(search), FadeIn(new_delta), run_time=0.5)
        bound = MathTex(r"|x|<", r"\delta", r"=", r"\varepsilon", r"\ \Longrightarrow\ |h(x)|<",
                        r"\varepsilon", font_size=40, color=INK)
        bound[1].set_color(BLUE)
        bound[3].set_color(ORANGE)
        bound[5].set_color(ORANGE)
        self.lower(bound, -2.25)
        self.until_phrase("Այժմ իքսի մոդուլը դելտայից փոքր է")
        self.play(FadeIn(bound), run_time=0.7)
        self.play(Circumscribe(new_delta, color=BLUE, buff=0.12), run_time=0.9)
        self.finish_beat()

    # Beat 14: the exact three statements on printed page 74, with their domains.
    def three_limits(self, head):
        self.beat("three_limits")
        heading = label("Երեք հիմնական սահմանները", 32, BLUE).move_to([0, 2.35, 0])
        approach = tex(r"x\to0,\quad x\ne0", 36, BLUE).move_to([0, 1.6, 0])
        rows = [limit_row(r"\frac{\log_a(1+x)}{x}", r"\log_a e"),
                limit_row(r"\frac{a^x-1}{x}", r"\ln a"),
                limit_row(r"\frac{(1+x)^\alpha-1}{x}", r"\alpha")]
        for row, y in zip(rows, (0.55, -0.65, -1.85)):
            row.move_to([0, y, 0])
        # Fractions are tall: keep the book's letter labels beside the rows, not under them.
        letters = [label(t, 24, MUTED).next_to(row, LEFT, buff=0.4)
                   for t, row in zip(("ա)", "բ)", "գ)"), rows)]
        conditions = self.lower(MathTex(r"a>0,\ a\ne1;", r"\qquad\alpha\in\mathbb R",
                                        font_size=34, color=MUTED), -3.1)
        self.until_phrase("Անցնենք գրքի երեք հիմնական սահմաններին")
        self.play(FadeIn(heading), run_time=0.6)
        self.until_phrase("իքսը ձգտում է զրոյի")
        self.play(FadeIn(approach), run_time=0.6)
        self.until_phrase("ա-ն դրական է և մեկից տարբեր")
        self.play(FadeIn(conditions[0]), run_time=0.5)
        self.until_phrase("ալֆան՝ իրական թիվ")
        self.play(FadeIn(conditions[1]), run_time=0.5)
        self.until_phrase("Առաջինը՝")
        frame = SurroundingRectangle(rows[0][0], color=BLUE, buff=0.1, stroke_width=3)
        self.play(FadeIn(rows[0][0]), FadeIn(letters[0]), Create(frame), run_time=0.7)
        self.until_phrase("ձգտում է է թվի՝ ա հիմքով լոգարիթմին")
        self.play(FadeIn(rows[0][1:]), Transform(frame, SurroundingRectangle(rows[0][2], color=ORANGE,
                                                                          buff=0.1)), run_time=0.7)
        self.until_phrase("Երկրորդը՝")
        self.play(FadeIn(rows[1][0]), FadeIn(letters[1]),
                  Transform(frame, SurroundingRectangle(rows[1][0], color=BLUE, buff=0.1)), run_time=0.7)
        self.until_phrase("ձգտում է ա-ի բնական լոգարիթմին")
        self.play(FadeIn(rows[1][1:]), Transform(frame, SurroundingRectangle(rows[1][2], color=ORANGE,
                                                                          buff=0.1)), run_time=0.7)
        self.until_phrase("Երրորդը՝")
        self.play(FadeIn(rows[2][0]), FadeIn(letters[2]),
                  Transform(frame, SurroundingRectangle(rows[2][0], color=BLUE, buff=0.1)), run_time=0.7)
        self.until_phrase("ձգտում է ալֆայի")
        self.play(FadeIn(rows[2][1:]), Transform(frame, SurroundingRectangle(rows[2][2], color=ORANGE,
                                                                          buff=0.1)), run_time=0.7)
        self.finish_beat()

    # Beat 15: logarithm of the extended e-expression, as in the book.
    def logarithm_proof(self, head):
        self.beat("logarithm_proof")
        identity = fit(MathTex(r"\frac{\log_a(1+x)}{x}", r"=", r"\log_a\left((1+x)^{1/x}\right)",
                               font_size=44, color=BLUE), 12.4).move_to([0, 1.9, 0])
        self.until_phrase("Առաջին հարաբերությունը գրենք")
        self.play(FadeIn(identity[0]), run_time=0.6)
        self.until_phrase("որպես մեկ գումարած իքսի՝ մեկ բաժանած իքս աստիճանի լոգարիթմ")
        self.play(FadeIn(identity[1:]), run_time=0.8)
        e_limit = limit_row(r"\varphi(x)=(1+x)^{1/x}", "e", 42).move_to([0, 0.55, 0])
        self.until_phrase("այդ աստիճանը ձգտում է է թվին")
        self.play(FadeIn(e_limit), run_time=0.7)
        extension = tex(r"\varphi(0)=e", 40, BLUE).move_to([0, -0.55, 0])
        self.until_phrase("զրոյում լրացնենք արժեքն է թվով")
        self.play(FadeIn(extension), run_time=0.6)
        result = limit_row(r"\log_a\varphi(x)", r"\log_a e", 44).move_to([0, -1.75, 0])
        self.until_phrase("Լոգարիթմի և բարդ ֆունկցիայի անընդհատությունը")
        self.play(FadeIn(result), Circumscribe(identity[2], color=BLUE, buff=0.12), run_time=0.9)
        conditions = self.lower(tex(r"a>0,\ a\ne1;\quad x>-1,\ x\ne0", 34, MUTED), -3.0)
        self.until_phrase("Հիմքը դրական է և մեկից տարբեր")
        self.play(FadeIn(conditions), run_time=0.6)
        self.finish_beat()

    # Beat 16: y=a^x-1 and reciprocal of the first limit; the reciprocal is legitimate for a!=1.
    def exponential_proof(self, head):
        self.beat("exponential_proof")
        substitution = tex(r"y=a^x-1", 46, BLUE).move_to([0, 2.05, 0])
        self.until_phrase("Ա-ի իքս աստիճան հանած մեկը նշանակենք իգրեկ")
        self.play(FadeIn(substitution), run_time=0.7)
        inverse = tex(r"x=\log_a(1+y)", 44, BLUE).move_to([0, 0.95, 0])
        self.until_phrase("Իքսը հավասար է")
        self.play(FadeIn(inverse), run_time=0.7)
        convergence = tex(r"x\to0\quad\Longrightarrow\quad y\to0", 38, BLUE).move_to([0, -0.05, 0])
        self.until_phrase("իգրեկը ձգտում է զրոյի")
        self.play(FadeIn(convergence), run_time=0.7)
        identity = fit(MathTex(r"\frac{a^x-1}{x}", r"=\frac{y}{\log_a(1+y)}",
                               r"=\frac{1}{\log_a(1+y)/y}", font_size=40, color=BLUE), 12.4)
        identity.move_to([0, -1.25, 0])
        result = fit(MathTex(r"\longrightarrow", r"\frac{1}{\log_a e}", r"=\ln a", font_size=44,
                             color=ORANGE), 12.4).move_to([0, -2.65, 0])
        self.until_phrase("Հարաբերությունն առաջին սահմանի հակադարձն է")
        self.play(FadeIn(identity), run_time=0.8)
        self.until_phrase("մեկ բաժանած է թվի՝ ա հիմքով լոգարիթմին")
        self.play(FadeIn(result[:2]), run_time=0.6)
        self.until_phrase("այսինքն՝ ա-ի բնական լոգարիթմը")
        self.play(FadeIn(result[2]), run_time=0.6)
        self.play(Wiggle(result[2], scale_value=1.18), run_time=0.8)
        self.finish_beat()

    # Beat 17: the book's product; handle alpha=0 separately rather than divide by y=0.
    def power_proof(self, head):
        self.beat("power_proof")
        sub = MathTex(r"y=(1+x)^\alpha-1", r"\longrightarrow0", font_size=42,
                      color=BLUE).move_to([0, 2.0, 0])
        self.until_phrase("Մեկ գումարած իքսի ալֆա աստիճան հանած մեկը նշանակենք իգրեկ")
        self.play(FadeIn(sub[0]), run_time=0.7)
        self.until_phrase("որը ձգտում է զրոյի")
        self.play(FadeIn(sub[1]), run_time=0.5)
        log_identity = tex(r"\alpha\ln(1+x)=\ln(1+y)", 42, BLUE).move_to([0, 0.9, 0])
        self.until_phrase("Լոգարիթմելով՝")
        self.play(FadeIn(log_identity), run_time=0.7)
        product = fit(MathTex(r"\frac{(1+x)^\alpha-1}{x}=", r"\frac{y}{\ln(1+y)}", r"\cdot",
                              r"\frac{\alpha\ln(1+x)}{x}", font_size=42, color=BLUE), 12.4)
        product.move_to([0, -0.45, 0])
        one = tex(r"\longrightarrow1", 34, ORANGE).next_to(product[1], DOWN, buff=0.35)
        alpha = tex(r"\longrightarrow\alpha", 34, ORANGE).next_to(product[3], DOWN, buff=0.35)
        nonzero = tex(r"\alpha\ne0", 30, MUTED).next_to(sub, RIGHT, buff=0.3)
        self.until_phrase("Ոչ զրո ալֆայի դեպքում հարաբերությունը գրենք երկու արտադրիչով")
        self.play(FadeIn(nonzero), FadeIn(product), run_time=0.8)
        self.until_phrase("մեկը ձգտում է մեկի")
        self.play(FadeIn(one), Circumscribe(product[1], color=ORANGE, buff=0.1), run_time=0.8)
        self.until_phrase("մյուսը՝ ալֆայի")
        self.play(FadeIn(alpha), Circumscribe(product[3], color=ORANGE, buff=0.1), run_time=0.8)
        zero_case = self.lower(tex(r"\alpha=0:\qquad \frac{(1+x)^0-1}{x}=0", 38, BLUE), -2.75)
        self.until_phrase("Ալֆան զրո լինելու դեպքում")
        self.play(FadeIn(zero_case), run_time=0.7)
        self.finish_beat()

    # Beat 18: the three consequences printed in the book's footnote.
    def special_cases(self, head):
        self.beat("special_cases")
        note = label("Գրքի ծանոթագրությունը", 30, MUTED).move_to([0, 2.15, 0])
        first = limit_row(r"\frac{\ln(1+x)}{x}", "1", 44).move_to([0, 0.9, 0])
        second = limit_row(r"\frac{e^x-1}{x}", "1", 44).move_to([0, -0.4, 0])
        approach = tex(r"x\to0", 32, MUTED).next_to(note, RIGHT, buff=0.4)
        self.until_phrase("Գրքի ծանոթագրությունից՝")
        self.play(FadeIn(note), FadeIn(approach), run_time=0.6)
        self.until_phrase("բնական լոգարիթմի դեպքում առաջին սահմանը մեկ է")
        self.play(FadeIn(first), run_time=0.7)
        self.until_phrase("Է հիմքի դեպքում երկրորդն էլ մեկ է")
        self.play(FadeIn(second), run_time=0.7)
        substitution = tex(r"x=1/n,\quad n\to\infty", 36, BLUE).move_to([0, -1.65, 0])
        result = limit_row(r"n(\sqrt[n]{a}-1)", r"\ln a", 44).move_to([0, -2.85, 0])
        self.until_phrase("Իքսի փոխարեն մեկ բաժանած էն վերցնելիս")
        self.play(FadeIn(substitution), run_time=0.7)
        self.until_phrase("ա-ի էներորդ արմատի և մեկի տարբերությունը")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result[2], scale_value=1.15), run_time=0.8)
        self.finish_beat()

    # Beat 19: takeaway card in the plot's colours, with each named component emphasised.
    def closing_card(self, head):
        self.beat("closing")
        mono = VGroup(label("Մոնոտոն", 27, BLUE), tex(r"Y", 34, ORANGE), label("միջակայք", 27, ORANGE),
                      tex(r"\Longrightarrow", 36), label("անընդհատ", 27, BLUE)).arrange(RIGHT, buff=0.2)
        comp = MathTex(r"\varepsilon", r"\longrightarrow\eta", r"\longrightarrow", r"\delta",
                       font_size=40, color=INK)
        comp[0].set_color(ORANGE)
        comp[3].set_color(BLUE)
        limits = VGroup(limit_row(r"\log_a(1+x)/x", r"\log_a e", 34),
                        limit_row(r"(a^x-1)/x", r"\ln a", 34),
                        limit_row(r"((1+x)^\alpha-1)/x", r"\alpha", 34)).arrange(DOWN, buff=0.25)
        conditions = tex(r"x\to0;\quad a>0,\ a\ne1;\quad\alpha\in\mathbb R", 28, MUTED)
        source = label(SOURCE, 22, MUTED)
        body = VGroup(mono, comp, limits, conditions, source).arrange(DOWN, buff=0.38)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.65, height=body.height + 0.55,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body), 12.8).move_to([0, -0.2, 0])
        self.until_phrase("Պահենք երեք կապը")
        self.play(FadeIn(frame), FadeIn(source), run_time=0.9)
        self.until_phrase("Մոնոտոն ֆունկցիայի")
        self.play(FadeIn(mono), run_time=0.7)
        self.until_phrase("արժեքների միջակայքը բացառում է թռիչքը")
        self.play(Circumscribe(mono, color=BLUE, buff=0.1), run_time=0.9)
        self.until_phrase("նախ ընտրում ենք էպսիլոն")
        self.play(FadeIn(comp[0]), run_time=0.35)
        self.play(Wiggle(comp[0], scale_value=1.6), run_time=0.45)
        self.until_phrase("հետո էտա")
        self.play(FadeIn(comp[1]), run_time=0.35)
        self.play(Indicate(comp[1], color=INK, scale_factor=1.2), run_time=0.45)
        self.until_phrase("հետո դելտա")
        self.play(FadeIn(comp[2:]), run_time=0.35)
        self.play(Wiggle(comp[3], scale_value=1.6), run_time=0.45)
        self.until_phrase("Երեք հիմնական սահմանները")
        self.play(FadeIn(limits), FadeIn(conditions), run_time=0.7)
        self.play(Circumscribe(limits, color=ORANGE, buff=0.1), run_time=1.1)
        self.finish_beat()
        self.wait(2.0)
