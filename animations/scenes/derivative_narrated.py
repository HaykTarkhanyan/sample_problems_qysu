"""Narrated derivative: secants become a tangent (Musoyan, part 1, 4.1.1-4.1.4; PDF pages 94-99).

The difference quotient and its limit; one-sided and infinite derivatives; the six elementary formulas,
with the book's power, exponential, logarithm and sine calculations; the increment formula and continuity;
the book's modulus and sign counterexamples; linear, product and quotient rules, then tangent/cotangent.
The square is a geometric illustration. At zero, powers are explicitly restricted to the nonnegative half-line,
so the infinite power derivative is a right derivative. No chain rule (4.1.5) is included.

Steps (from animations/, after narration review):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/derivative.hy.json \
        media/narration/derivative/
    uv run python tools/soften_breaths.py media/narration/derivative/
    uv run python tools/level_narration.py media/narration/derivative/
    uv run python tools/render_check.py scenes/derivative_narrated.py DerivativeNarrated
    uv run python tools/render_check.py scenes/derivative_narrated.py DerivativeNarrated --quality m --strict
Twenty Armenian beats, about 7.4 minutes at 700 characters/minute; actual duration follows the future clips.
Authoring checks require neither rendering nor synthesis. Every phrase anchor is a direct string literal.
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
from sequence_limit_narrated import SequenceLimitNarrated, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 4.1.1-4.1.4"
PANEL_X = 4.95
X0 = 1.0
SECANT_STEPS = (0.8, 0.4, 0.1)
ROOT_STEPS = (1.0, 1 / 4, 1 / 16)


def square(x):
    return np.asarray(x) ** 2


def square_slope(h):
    """The extended expression is safe near zero; the actual quotient is used only for h != 0."""
    return 2 * X0 + h


def quantise(value, step=0.05):
    """Bound the number of LaTeX strings compiled by the moving readouts."""
    return round(value / step) * step


def clipped_secant(ax, slope, x0, y0, xr, yr, color=INK):
    """Clip a line in data coordinates, so steep secants never extend beyond the axes."""
    lo, hi = xr[0], xr[1]
    if slope != 0:
        y_hits = sorted((x0 + (yr[0] - y0) / slope, x0 + (yr[1] - y0) / slope))
        lo, hi = max(lo, y_hits[0]), min(hi, y_hits[1])
    return Line(ax.c2p(lo, y0 + slope * (lo - x0)), ax.c2p(hi, y0 + slope * (hi - x0)),
                color=color, stroke_width=4)


class DerivativeNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "derivative"

    # Plot box x=-5.55..2.15, y=-0.95..2.55; panel starts beyond x=3.3.
    # Bottom equations occupy y=-1.65..-3.25, leaving room for whole-clause glosses.
    def axes(self, xr, yr, xticks=(), yticks=(), x_name="x"):
        ax = Axes(x_range=xr, y_range=yr, x_length=7.7, y_length=3.5, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.7, 0.8, 0])
        deco = VGroup(tex(x_name, 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15))
        for value, text in xticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(value, yr[0]), DOWN, buff=0.15))
        for value, text in yticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(xr[0], value), LEFT, buff=0.16))
        return ax, deco

    def panel(self, mob, y, width=3.1):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def bottom(self, mob, y=-1.9, width=12.4):
        return fit(mob, width).move_to([0, y, 0])

    def replace_view(self, head, *new):
        """Keep the previous picture until the next beat names its first object."""
        old = [m for m in self.mobjects if m is not head]
        self.play(*[FadeOut(m) for m in old], *[FadeIn(m) for m in new], run_time=0.75)

    def active(self, piece, gloss, frame=None, link=None, color=INK):
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.18)
        box = SurroundingRectangle(piece, color=color, buff=0.10, stroke_width=3)
        moves = [FadeIn(piece), FadeIn(word), Create(box) if frame is None else Transform(frame, box)]
        if link is not None:
            moves.append(Circumscribe(link, color=color, buff=0.06, stroke_width=4))
        self.play(*moves, run_time=0.75)
        return box if frame is None else frame

    def halo(self, mob):
        return mob.copy().set_stroke(RED, width=22, opacity=0.30)

    def hole(self, point, color=BLUE):
        return Circle(radius=0.075, color=color, stroke_width=3).set_fill(BG, opacity=1).move_to(point)

    def construct(self):
        head = title("Սահմանում ենք ածանցյալը և կիրառում կանոնները")
        self.add(head)
        steps = (self.hook, self.secants, self.definition, self.one_sided, self.notation_constant,
                 self.power, self.power_zero, self.exponential, self.logarithm, self.sine, self.table,
                 self.increment, self.continuity, self.converse, self.infinite_warning, self.linear_rules,
                 self.product, self.quotient, self.tangent_cotangent, self.closing)
        for index, step in enumerate(steps):
            step(head)
            if index == len(steps) - 1:
                self.wait(3)  # Keep the completed takeaway card on the final frame.

    def hook(self, head):
        self.beat("hook")
        self.xr, self.yr = (-0.2, 2.25, 1), (-0.4, 5.2, 1)
        ax, deco = self.axes(self.xr, self.yr, ((0, "0"), (X0, "1")), ((1, "1"), (4, "4")))
        self.ax = ax
        curve = ax.plot(square, x_range=[self.xr[0], self.xr[1]], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=x^2", 38, BLUE), 2.15)
        p = Dot(ax.c2p(X0, square(X0)), radius=0.08, color=BLUE)
        self.p = p
        self.h = ValueTracker(SECANT_STEPS[0])
        q = always_redraw(lambda: Dot(ax.c2p(X0 + self.h.get_value(), square(X0 + self.h.get_value())),
                                     radius=0.08, color=BLUE))
        self.q = q
        self.until_phrase("Դիտարկենք քառակուսի ֆունկցիայի գրաֆիկը")
        self.play(Create(ax), FadeIn(deco), Create(curve), FadeIn(name), run_time=1.2)
        self.until_phrase("իքս հավասար մեկ կետը")
        self.play(FadeIn(p), run_time=0.5)
        self.until_phrase("Երկրորդ կետը վերցնենք աջ կողմում")
        self.play(FadeIn(q), run_time=0.6)
        self.secant = always_redraw(lambda: clipped_secant(ax, square_slope(self.h.get_value()), X0,
                                                          square(X0), self.xr, self.yr))
        self.until_phrase("միացնենք երկու կետը հատողով")
        self.play(Create(self.secant), run_time=0.8)
        h = self.h.get_value()
        dx = Arrow(ax.c2p(X0, square(X0)), ax.c2p(X0 + h, square(X0)), buff=0,
                   color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.18)
        dy = Arrow(ax.c2p(X0 + h, square(X0)), ax.c2p(X0 + h, square(X0 + h)), buff=0,
                   color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.18)
        dx_lab = tex(r"\Delta x", 30, BLUE).next_to(dx, DOWN, buff=0.14)
        dy_lab = tex(r"\Delta y", 30, BLUE).next_to(dy, RIGHT, buff=0.14)
        self.measures = VGroup(dx, dy, dx_lab, dy_lab)
        self.until_phrase("Հորիզոնական աճը դելտա իքսն է")
        self.play(GrowArrow(dx), FadeIn(dx_lab), run_time=0.7)
        self.until_phrase("ուղղաձիգը՝ դելտա իգրեկը")
        self.play(GrowArrow(dy), FadeIn(dy_lab), run_time=0.7)
        quotient = self.bottom(tex(r"\Delta y=f(x_0+\Delta x)-f(x_0)\qquad m=\frac{\Delta y}{\Delta x}", 38), -2.0)
        self.until_phrase("Նրանց հարաբերությունը հատողի անկյունային գործակիցն է")
        self.play(FadeIn(quotient), run_time=0.7)
        self.play(Circumscribe(quotient, color=BLUE), Circumscribe(self.secant, color=INK), run_time=1.0)
        self.quotient = quotient
        self.finish_beat()

    def secants(self, head):
        self.beat("secants")
        ax = self.ax
        self.until_phrase("Մոտեցնենք երկրորդ կետն առաջինին")
        self.play(FadeOut(self.measures), self.h.animate.set_value(SECANT_STEPS[1]), run_time=1.8)
        read = always_redraw(lambda: self.panel(VGroup(
            tex(rf"\Delta x={dec(quantise(self.h.get_value()))}", 34, BLUE),
            tex(rf"m={dec(square_slope(quantise(self.h.get_value())))}", 34, BLUE)
        ).arrange(DOWN, buff=0.25), 0.9))
        formula = self.bottom(tex(r"\frac{(1+\Delta x)^2-1}{\Delta x}=2+\Delta x\longrightarrow2", 42), -2.0)
        self.until_phrase("Աճերի հարաբերությունն այստեղ երկու գումարած դելտա իքս է")
        self.play(FadeOut(self.quotient), FadeIn(formula), FadeIn(read), run_time=0.7)
        self.until_phrase("մոտենում է երկուսի")
        self.play(self.h.animate.set_value(SECANT_STEPS[2]), run_time=2.0)
        self.until_phrase("Ձախից մոտեցնելիս էլ")
        self.h.set_value(-SECANT_STEPS[0])  # Jump between sides; never evaluate a quotient at zero.
        self.wait(0.4)
        self.play(self.h.animate.set_value(-SECANT_STEPS[2]), run_time=2.0)
        tangent = clipped_secant(ax, square_slope(0), X0, square(X0), self.xr, self.yr, ORANGE)
        result = self.panel(tex(r"f'(1)=2", 38, ORANGE), -0.2)
        self.until_phrase("Հատողը մոտենում է շոշափողին")
        self.play(Create(tangent), FadeIn(result), run_time=0.8)
        self.play(Circumscribe(result, color=ORANGE), run_time=0.9)
        self.tangent, self.slope_read, self.square_result = tangent, read, result
        self.quotient = formula
        self.finish_beat()

    def definition(self, head):
        self.beat("definition")
        point_name = self.panel(tex(r"x_0\in X,\quad x_0=1", 34, BLUE), 1.35)
        self.until_phrase("Ֆիքսենք որոշման միջակայքի իքս զրո կետը")
        self.play(FadeIn(point_name), FadeOut(self.quotient), FadeOut(self.slope_read),
                  FadeOut(self.square_result), run_time=0.7)
        pieces = MathTex(r"f'(x_0)=", r"\lim_{\Delta x\to0}",
                        r"\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}", font_size=43, color=INK)
        pieces[1].set_color(BLUE)
        self.bottom(pieces, -1.65)
        self.until_phrase("Երբ դելտա իքսը ձգտում է զրոյի")
        frame = self.active(pieces[1], "երբ", link=self.q, color=BLUE)
        self.play(self.h.animate.set_value(-0.05), run_time=1.0)
        self.until_phrase("աճերի հարաբերության սահմանը")
        frame = self.active(pieces[2], "աճերի հարաբերությունը", frame, self.secant, BLUE)
        self.until_phrase("կոչվում է ֆունկցիայի ածանցյալ այդ կետում")
        frame = self.active(pieces[0], "ածանցյալը", frame, self.tangent, ORANGE)
        condition = self.bottom(tex(r"\Delta x\ne0,\quad x_0+\Delta x\in X", 34, BLUE), -3.15)
        self.until_phrase("Աճը զրո չէ")
        self.play(FadeIn(condition), run_time=0.7)
        allowed = self.panel(VGroup(tex(r"f'(x_0)\in\mathbb R", 34), tex(r"f'(x_0)=\pm\infty", 34))
                             .arrange(DOWN, buff=0.2), 0.35)
        self.until_phrase("թե՛ վերջավոր, թե՛ անվերջ սահման")
        self.play(FadeIn(allowed), run_time=0.7)
        self.play(Circumscribe(allowed, color=INK), run_time=0.9)
        self.finish_beat()

    def one_sided(self, head):
        self.beat("one_sided")
        xr, yr = (0, 1.2, 1), (0, 1.3, 1)
        ax, deco = self.axes(xr, yr, ((0, "0"), (1, "1")), ((1, "1"),))
        endpoint = Dot(ax.c2p(0, 0), radius=0.08, color=BLUE)
        one = self.bottom(tex(r"f'_+(x_0)=\lim_{\Delta x\to0+}\frac{\Delta f}{\Delta x}", 40, BLUE), -1.85)
        self.until_phrase("Միջակայքի ծայրակետում")
        self.replace_view(head, ax, deco, endpoint)
        self.until_phrase("միայն ներսից")
        approach = Arrow(ax.c2p(0.75, 0.1), ax.c2p(0.05, 0.1), buff=0, color=BLUE, stroke_width=5)
        self.play(GrowArrow(approach), run_time=0.7)
        self.until_phrase("աջակողմյան կամ ձախակողմյան ածանցյալ")
        self.play(FadeIn(one), run_time=0.7)
        left = self.bottom(tex(r"f'_-(x_0)=\lim_{\Delta x\to0-}\frac{\Delta f}{\Delta x}", 36, MUTED), -2.95)
        self.play(FadeIn(left), run_time=0.6)
        curve = ax.plot(np.sqrt, x_range=[0, 1.2], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=\sqrt{x}", 38, BLUE), 2.05)
        self.until_phrase("իքսի քառակուսի արմատի համար")
        self.play(Create(curve), FadeIn(name), FadeOut(approach), run_time=0.8)
        h = ValueTracker(ROOT_STEPS[0])
        secant = always_redraw(lambda: clipped_secant(ax, 1 / math.sqrt(h.get_value()), 0, 0, xr, yr))
        moving = always_redraw(lambda: Dot(ax.c2p(h.get_value(), math.sqrt(h.get_value())), color=BLUE))
        q = self.panel(tex(r"\frac{\sqrt{\Delta x}}{\Delta x}=\frac1{\sqrt{\Delta x}}", 35, BLUE), 0.9)
        self.until_phrase("մեկ բաժանած աճի քառակուսի արմատն է")
        self.play(FadeIn(q), Create(secant), FadeIn(moving), run_time=0.8)
        self.play(h.animate.set_value(ROOT_STEPS[1]), run_time=1.0)
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(h.animate.set_value(ROOT_STEPS[2]), run_time=1.3)
        vertical = Line(ax.c2p(0, 0), ax.c2p(0, yr[1]), color=ORANGE, stroke_width=5)
        result = self.panel(tex(r"f'_+(0)=+\infty", 37, ORANGE), -0.2)
        self.play(Create(vertical), FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.12), run_time=0.8)
        self.finish_beat()

    def notation_constant(self, head):
        self.beat("notation_constant")
        statement = label("Ածանցյալ ֆունկցիա", 32, BLUE).move_to([0, 2.3, 0])
        finite = tex(r"\forall x\in X:\quad f'(x)\in\mathbb R", 40, BLUE).move_to([0, 1.35, 0])
        self.until_phrase("Եթե ամեն կետում վերջավոր ածանցյալ գոյություն ունի")
        self.replace_view(head, finite)
        self.until_phrase("ստանում ենք ածանցյալ ֆունկցիան՝ էֆ շտրիխ")
        self.play(FadeIn(statement), run_time=0.7)
        notation = tex(r"y',\qquad\frac{dy}{dx},\qquad y'_x", 46).move_to([0, 0.2, 0])
        self.until_phrase("դե իգրեկ բաժանած դե իքս նշանակումը")
        self.play(FadeIn(notation), run_time=0.7)
        constant = tex(r"f(x)=C\qquad\frac{\Delta f}{\Delta x}=\frac{C-C}{\Delta x}=0", 42).move_to([0, -1.25, 0])
        self.until_phrase("Հաստատունի համար")
        self.play(FadeIn(constant), run_time=0.8)
        result = tex(r"C'=0", 46, BLUE).move_to([0, -2.7, 0])
        self.until_phrase("ածանցյալը զրո են")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.2), run_time=0.8)
        self.finish_beat()

    def power(self, head):
        self.beat("power")
        name = tex(r"f(x)=x^\alpha,\quad x_0\ne0", 45, BLUE).move_to([0, 2.2, 0])
        domain = label("Որոշման տիրույթի ներքին կետում", 26, MUTED).next_to(name, DOWN, buff=0.22)
        self.until_phrase("Աստիճանային ֆունկցիայի համար վերցնենք ոչ զրո ներքին կետ")
        self.replace_view(head, name, domain)
        original = tex(r"\frac{\Delta f}{\Delta x}=\frac{(x_0+\Delta x)^\alpha-x_0^\alpha}{\Delta x}", 42)
        original.move_to([0, 0.8, 0])
        self.until_phrase("Աճերի հարաբերությունից")
        self.play(FadeIn(original), run_time=0.7)
        factored = MathTex(r"=x_0^{\alpha-1}", r"\frac{(1+\Delta x/x_0)^\alpha-1}{\Delta x/x_0}",
                           font_size=42, color=INK).move_to([0, -0.6, 0])
        factored[0].set_color(BLUE)
        self.until_phrase("դուրս բերենք իքս զրոյի՝ ալֆա հանած մեկ աստիճանը")
        self.play(FadeIn(factored), run_time=0.8)
        limit = tex(r"\lim_{t\to0}\frac{(1+t)^\alpha-1}{t}=\alpha", 36, ORANGE).move_to([0, -1.95, 0])
        self.until_phrase("երրորդ հիմնական սահմանից")
        self.play(FadeIn(limit), Circumscribe(factored[1], color=ORANGE), run_time=0.9)
        result = tex(r"(x^\alpha)'=\alpha x^{\alpha-1}", 44, BLUE).move_to([0, -3.0, 0])
        self.until_phrase("Ուրեմն ածանցյալն ալֆա անգամ")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.1), run_time=0.8)
        self.finish_beat()

    def power_zero(self, head):
        self.beat("power_zero")
        domain = tex(r"f(x)=x^\alpha,\quad x\ge0,\quad\alpha>0", 43, BLUE).move_to([0, 2.2, 0])
        self.until_phrase("Զրո կետը ստուգենք առանձին")
        self.replace_view(head, domain)
        q = tex(r"\frac{f(\Delta x)-f(0)}{\Delta x}=(\Delta x)^{\alpha-1},\quad\Delta x\to0+", 41)
        fit(q, 12.0).move_to([0, 0.85, 0])
        self.until_phrase("Աջակողմյան աճերի հարաբերությունն")
        self.play(FadeIn(q), run_time=0.8)
        rows = VGroup(tex(r"\alpha>1\quad\Rightarrow\quad f'_+(0)=0", 42, BLUE),
                      tex(r"\alpha=1\quad\Rightarrow\quad f'_+(0)=1", 42, BLUE),
                      tex(r"0<\alpha<1\quad\Rightarrow\quad f'_+(0)=+\infty", 42, ORANGE))
        rows.arrange(DOWN, buff=0.45).move_to([0, -1.5, 0])
        self.until_phrase("Մեկից մեծ ալֆայի դեպքում սահմանը զրո է")
        self.play(FadeIn(rows[0]), run_time=0.7)
        self.until_phrase("մեկի դեպքում՝ մեկ")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.until_phrase("զրոյից մեկ միջակայքի ալֆայի դեպքում")
        self.play(FadeIn(rows[2]), run_time=0.7)
        self.play(Circumscribe(rows[2], color=ORANGE), run_time=0.9)
        self.finish_beat()

    def exponential(self, head):
        self.beat("exponential")
        name = tex(r"f(x)=a^x,\quad a>0,\quad a\ne1", 44, BLUE).move_to([0, 2.2, 0])
        self.until_phrase("Ցուցչային ֆունկցիայի հիմքը դրական է")
        self.replace_view(head, name)
        q = MathTex(r"\frac{a^{x_0+\Delta x}-a^{x_0}}{\Delta x}=", r"a^{x_0}",
                    r"\frac{a^{\Delta x}-1}{\Delta x}", font_size=43, color=INK).move_to([0, 0.65, 0])
        q[1].set_color(BLUE)
        self.until_phrase("Աճերի հարաբերությունից դուրս բերենք կետի արժեքը")
        self.play(FadeIn(q), run_time=0.8)
        limit = tex(r"\lim_{t\to0}\frac{a^t-1}{t}=\ln a", 39, ORANGE).move_to([0, -0.95, 0])
        self.until_phrase("Երկրորդ հիմնական սահմանով")
        self.play(FadeIn(limit), Circumscribe(q[2], color=ORANGE), run_time=1.0)
        result = tex(r"(a^x)'=a^x\ln a", 48, BLUE).move_to([0, -2.55, 0])
        self.until_phrase("Ածանցյալը նույն ցուցչային ֆունկցիան է")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.15), run_time=0.8)
        self.finish_beat()

    def logarithm(self, head):
        self.beat("logarithm")
        name = tex(r"f(x)=\log_a x,\quad x>0,\quad a>0,\ a\ne1", 42, BLUE)
        fit(name, 12).move_to([0, 2.2, 0])
        self.until_phrase("Լոգարիթմի համար իքսը դրական է")
        self.replace_view(head, name)
        q = tex(r"\frac{\log_a(x_0+\Delta x)-\log_a x_0}{\Delta x}"
                r"=\frac1{x_0}\,\frac{\log_a(1+\Delta x/x_0)}{\Delta x/x_0}", 40)
        fit(q, 12.0).move_to([0, 0.5, 0])
        self.until_phrase("Լոգարիթմների տարբերությունը գրենք")
        self.play(FadeIn(q), run_time=0.8)
        limit = tex(r"\lim_{t\to0}\frac{\log_a(1+t)}t=\log_a e", 39, ORANGE).move_to([0, -1.15, 0])
        self.until_phrase("Առաջին հիմնական սահմանը")
        self.play(FadeIn(limit), run_time=0.8)
        self.play(Circumscribe(limit, color=ORANGE), run_time=0.8)
        result = tex(r"(\log_a x)'=\frac1x\log_a e", 46, BLUE).move_to([0, -2.75, 0])
        self.until_phrase("Մնում է այն բաժանել իքսի վրա")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.1), run_time=0.8)
        self.finish_beat()

    def sine(self, head):
        self.beat("sine")
        name = tex(r"f(x)=\sin x", 46, BLUE).move_to([0, 2.3, 0])
        q = tex(r"\frac{\sin(x_0+\Delta x)-\sin x_0}{\Delta x}", 42).move_to([0, 1.15, 0])
        self.until_phrase("Սինուսի արժեքների տարբերությունը բացենք գրքի բանաձևով")
        self.replace_view(head, name, q)
        expanded = MathTex(r"=\frac{\sin(\Delta x/2)}{\Delta x/2}",
                           r"\cos(x_0+\Delta x/2)", font_size=44, color=INK).move_to([0, -0.2, 0])
        self.until_phrase("Ստանում ենք աճի կեսի սինուսի")
        self.play(FadeIn(expanded[0]), run_time=0.8)
        self.until_phrase("բազմապատկած միջին արգումենտի կոսինուսով")
        self.play(FadeIn(expanded[1]), run_time=0.8)
        first = tex(r"\longrightarrow1", 38, ORANGE).next_to(expanded[0], DOWN, buff=0.35)
        second = tex(r"\longrightarrow\cos x_0", 38, BLUE).next_to(expanded[1], DOWN, buff=0.35)
        self.until_phrase("Առաջին արտադրիչը ձգտում է մեկի")
        self.play(FadeIn(first), Circumscribe(expanded[0], color=ORANGE), run_time=0.9)
        self.until_phrase("երկրորդը՝ իքս զրոյի կոսինուսին՝ անընդհատությամբ")
        self.play(FadeIn(second), Wiggle(expanded[1], scale_value=1.1), run_time=0.9)
        result = tex(r"(\sin x)'=\cos x", 48, BLUE).move_to([0, -2.65, 0])
        self.until_phrase("Ուրեմն սինուսի ածանցյալը կոսինուսն է")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Circumscribe(result, color=BLUE), run_time=0.8)
        self.finish_beat()

    def table(self, head):
        self.beat("table")
        heading = label("Տարրական ֆունկցիաների ածանցյալները", 30, BLUE).move_to([0, 2.5, 0])
        rows = VGroup(MathTex(r"C'=0", r"\qquad (x^\alpha)'=\alpha x^{\alpha-1}", font_size=42, color=BLUE),
                      tex(r"(a^x)'=a^x\ln a\qquad (\log_a x)'=\frac1x\log_a e", 42, BLUE),
                      MathTex(r"(\sin x)'=\cos x", r"\qquad(\cos x)'=-\sin x", font_size=42, color=BLUE))
        rows.arrange(DOWN, buff=0.6).move_to([0, 0.25, 0])
        fit(rows, 12.0)
        conditions = VGroup(label("Յուրաքանչյուր բանաձևը՝ իր որոշման տիրույթում", 25, MUTED),
                            tex(r"a>0,\ a\ne1;\quad \log_a x:\ x>0", 32, MUTED))
        conditions.arrange(DOWN, buff=0.18).move_to([0, -2.6, 0])
        self.until_phrase("Հավաքենք բանաձևերը")
        self.replace_view(head, heading, conditions)
        self.until_phrase("Հաստատունի ածանցյալը զրո է")
        self.play(FadeIn(rows[0][0]), run_time=0.7)
        self.until_phrase("աստիճանայինինը՝ ալֆա անգամ մեկով ցածր աստիճանը")
        self.play(FadeIn(rows[0][1]), run_time=0.7)
        self.until_phrase("Ցուցչային և լոգարիթմական բանաձևերն արդեն ստացանք")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.until_phrase("Սինուսի ածանցյալը կոսինուսն է")
        self.play(FadeIn(rows[2][0]), run_time=0.7)
        self.until_phrase("կոսինուսինը՝ մինուս սինուսը")
        self.play(FadeIn(rows[2][1]), run_time=0.7)
        self.play(Wiggle(rows[2][1], scale_value=1.12), run_time=0.8)
        self.finish_beat()

    def increment(self, head):
        self.beat("increment")
        condition = tex(r"f'(x_0)\in\mathbb R", 44, BLUE).move_to([0, 2.3, 0])
        self.until_phrase("Հիմա ենթադրենք, որ ածանցյալը վերջավոր է")
        self.replace_view(head, condition)
        alpha = MathTex(r"\alpha(\Delta x):=", r"\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}-f'(x_0)",
                        font_size=41, color=INK).move_to([0, 0.85, 0])
        alpha[0].set_color(ORANGE)
        self.until_phrase("տարբերությունը նշանակենք ալֆա")
        self.play(FadeIn(alpha), run_time=0.8)
        limit = tex(r"\alpha(\Delta x)\to0\quad(\Delta x\to0)", 37, ORANGE).move_to([0, -0.3, 0])
        self.until_phrase("այն ձգտում է զրոյի")
        self.play(FadeIn(limit), run_time=0.7)
        formula = MathTex(r"\Delta f=", r"f'(x_0)\Delta x", r"+", r"\alpha(\Delta x)\Delta x",
                          font_size=45, color=INK).move_to([0, -1.65, 0])
        formula[1].set_color(BLUE)
        formula[3].set_color(ORANGE)
        self.until_phrase("Բազմապատկելով դելտա իքսով")
        self.play(FadeIn(formula[0]), run_time=0.5)
        self.until_phrase("գծային մաս")
        frame = self.active(formula[1], "գծային մաս", color=BLUE)
        self.until_phrase("անվերջ փոքր գործակցով մնացորդ")
        self.play(FadeIn(formula[2]), run_time=0.3)
        self.active(formula[3], "մնացորդ", frame, color=ORANGE)
        zero = tex(r"\alpha(0)=0", 36, ORANGE).move_to([0, -3.15, 0])
        self.until_phrase("Զրո աճի համար դնենք ալֆան զրո")
        self.play(FadeIn(zero), run_time=0.7)
        self.finish_beat()

    def continuity(self, head):
        self.beat("continuity")
        xr, yr = (-0.2, 2.25, 1), (-0.4, 5.2, 1)
        ax, deco = self.axes(xr, yr, ((X0, "x_0"),), ((square(X0), "f(x_0)"),))
        curve = ax.plot(square, x_range=[xr[0], xr[1]], color=BLUE, stroke_width=4)
        p = Dot(ax.c2p(X0, square(X0)), color=BLUE)
        self.until_phrase("Աճի բանաձևից ստանում ենք հետևանք")
        self.replace_view(head, ax, deco, curve, p)
        clauses = VGroup(tex(r"f'(x_0)\in\mathbb R", 41, BLUE), tex(r"\Longrightarrow", 41),
                         tex(r"\lim_{x\to x_0}f(x)=f(x_0)", 41, BLUE)).arrange(RIGHT, buff=0.5)
        self.bottom(clauses, -1.7)
        self.until_phrase("Եթե կետում վերջավոր ածանցյալ գոյություն ունի")
        frame = self.active(clauses[0], "եթե", link=p, color=BLUE)
        self.until_phrase("ապա ֆունկցիան այդ կետում անընդհատ է")
        self.play(FadeIn(clauses[1]), run_time=0.4)
        self.active(clauses[2], "ապա", frame, curve, BLUE)
        terms = self.panel(VGroup(tex(r"f'(x_0)\Delta x\to0", 34, BLUE),
                                 tex(r"\alpha(\Delta x)\Delta x\to0", 34, ORANGE)).arrange(DOWN, buff=0.5), 1.4)
        self.until_phrase("ածանցյալով գծային մասը ձգտում է զրոյի")
        self.play(FadeIn(terms[0]), run_time=0.7)
        self.until_phrase("մնացորդը՝ նույնպես")
        self.play(FadeIn(terms[1]), run_time=0.7)
        h = ValueTracker(0.7)
        moving = always_redraw(lambda: VGroup(
            Dot(ax.c2p(X0 + h.get_value(), square(X0 + h.get_value())), color=BLUE),
            DoubleArrow(ax.c2p(1.95, square(X0)), ax.c2p(1.95, square(X0 + h.get_value())),
                        color=BLUE, buff=0, max_tip_length_to_length_ratio=0.15)))
        conclusion = self.bottom(tex(r"\Delta f=f(x_0+\Delta x)-f(x_0)\to0", 39, BLUE), -3.15)
        self.until_phrase("Ուրեմն ֆունկցիայի աճը ձգտում է զրոյի")
        self.play(FadeIn(moving), FadeIn(conclusion), run_time=0.7)
        self.play(h.animate.set_value(0.03), run_time=2.1)
        self.play(Circumscribe(clauses[2], color=BLUE), run_time=0.9)
        self.finish_beat()

    def converse(self, head):
        self.beat("converse")
        ax, deco = self.axes((-1.5, 1.5, 1), (-1.6, 1.6, 1), ((0, "0"),), ((-1, "-1"), (1, "1")))
        graph = VGroup(Line(ax.c2p(-1.5, 1.5), ax.c2p(0, 0), color=BLUE, stroke_width=5),
                       Line(ax.c2p(0, 0), ax.c2p(1.5, 1.5), color=BLUE, stroke_width=5))
        name = self.panel(tex(r"f(x)=|x|", 40, BLUE), 2.05)
        self.until_phrase("Հակադարձ պնդումը ճիշտ չէ")
        self.replace_view(head, ax, deco, graph, name)
        quotient = self.bottom(tex(r"q(\Delta x)=\frac{|\Delta x|-0}{\Delta x}=\operatorname{sgn}(\Delta x)", 40), -2.0)
        right = Line(ax.c2p(0.025, 1), ax.c2p(1.5, 1), color=BLUE, stroke_width=7)
        left = Line(ax.c2p(-1.5, -1), ax.c2p(-0.025, -1), color=BLUE, stroke_width=7)
        holes = VGroup(self.hole(ax.c2p(0, 1)), self.hole(ax.c2p(0, -1)))
        quotient_name = self.panel(VGroup(label("Աճերի", 24, BLUE), label("հարաբերությունը", 24, BLUE))
                                   .arrange(DOWN, buff=0.08), 2.1)
        dx_name = tex(r"\Delta x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        self.until_phrase("Աջից աճերի հարաբերությունը մեկ է")
        self.play(FadeOut(graph), FadeOut(name), FadeIn(quotient_name), FadeOut(deco[0]), FadeIn(dx_name),
                  FadeIn(quotient), Create(right), FadeIn(holes[0]), run_time=0.8)
        self.until_phrase("ձախից՝ մինուս մեկ")
        self.play(Create(left), FadeIn(holes[1]), run_time=0.7)
        a = ValueTracker(0.0)
        candidate = self.panel(tex(r"A=\ ?", 38, ORANGE), 1.05)
        self.until_phrase("Կա՞ որևէ թիվ")
        self.play(FadeIn(candidate), run_time=0.7)
        self.play(Wiggle(candidate, scale_value=1.2), run_time=0.8)
        band = always_redraw(lambda: self.candidate_band(ax, a.get_value()))
        width = DoubleArrow(ax.c2p(-1.2, -0.5), ax.c2p(-1.2, 0.5), buff=0, color=ORANGE,
                            stroke_width=4, max_tip_length_to_length_ratio=0.12)
        width_name = tex("1", 30, ORANGE).next_to(width, LEFT, buff=0.1)
        eps = self.panel(tex(r"\varepsilon=\tfrac12", 36, ORANGE), 0.2)
        radius = Arrow(ax.c2p(-0.6, 0), ax.c2p(-0.6, 0.5), buff=0, color=ORANGE,
                       stroke_width=4, max_tip_length_to_length_ratio=0.2)
        radius_name = tex(r"\varepsilon", 30, ORANGE).next_to(radius, RIGHT, buff=0.1)
        distance = DoubleArrow(ax.c2p(1.25, -1), ax.c2p(1.25, 1), buff=0, color=INK,
                               stroke_width=4, max_tip_length_to_length_ratio=0.10)
        distance_name = tex("2", 30).next_to(distance, RIGHT, buff=0.1)
        failures = always_redraw(lambda: VGroup(*[
            VGroup(self.halo(part), part.copy().set_stroke(RED, width=10))
            for part, level in ((left, -1), (right, 1)) if abs(level - a.get_value()) >= 0.5]))
        self.until_phrase("Կես շառավղով շերտի լայնությունը մեկ է")
        self.play(FadeIn(band), FadeIn(eps), GrowArrow(radius), FadeIn(radius_name), GrowFromCenter(width),
                  FadeIn(width_name), FadeIn(failures), run_time=0.9)
        self.until_phrase("մակարդակների հեռավորությունը՝ երկու")
        self.play(GrowFromCenter(distance), FadeIn(distance_name), run_time=0.8)
        self.play(Wiggle(VGroup(width_name, distance_name), scale_value=1.3), run_time=0.8)
        self.until_phrase("ոչ մի թեկնածու սահման չէ")
        self.play(FadeOut(width), FadeOut(width_name), FadeOut(radius), FadeOut(radius_name), run_time=0.3)
        self.play(a.animate.set_value(1), run_time=0.7)
        self.play(a.animate.set_value(-1), run_time=0.7)
        self.play(a.animate.set_value(0), run_time=0.7)
        verdict = self.bottom(label("Ածանցյալ գոյություն չունի", 28, RED), -3.1)
        self.until_phrase("ածանցյալ գոյություն չունի")
        self.play(FadeIn(verdict), run_time=0.6)
        self.play(Circumscribe(verdict, color=RED), run_time=0.8)
        self.finish_beat()

    def candidate_band(self, ax, center):
        lo, hi = ax.c2p(-1.5, center - 0.5), ax.c2p(1.5, center + 0.5)
        shade = Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0,
                          fill_color=ORANGE, fill_opacity=0.18).move_to((lo + hi) / 2)
        edges = VGroup(*[DashedLine(ax.c2p(-1.5, center + s * 0.5), ax.c2p(1.5, center + s * 0.5),
                                    color=ORANGE, stroke_width=2.5, dash_length=0.1) for s in (-1, 1)])
        return VGroup(shade, edges).set_z_index(-1)

    def infinite_warning(self, head):
        self.beat("infinite_warning")
        ax, deco = self.axes((-1.5, 1.5, 1), (-1.6, 1.6, 1), ((0, "0"),), ((-1, "-1"), (1, "1")))
        warning = self.bottom(label("Անընդհատության համար՝ վերջավոր ածանցյալ", 28, ORANGE), -3.15)
        self.until_phrase("Վերջավոր լինելու պայմանը կարևոր է")
        self.replace_view(head, warning)
        graph = VGroup(Line(ax.c2p(-1.5, -1), ax.c2p(0, -1), color=BLUE, stroke_width=5),
                       Line(ax.c2p(0, 1), ax.c2p(1.5, 1), color=BLUE, stroke_width=5),
                       self.hole(ax.c2p(0, -1)), self.hole(ax.c2p(0, 1)), Dot(ax.c2p(0, 0), color=BLUE))
        name = self.panel(tex(r"f(x)=\operatorname{sgn}x", 36, BLUE), 2.05)
        self.until_phrase("Գրքի նշանի ֆունկցիան զրոյում խզվում է")
        self.play(Create(ax), FadeIn(deco), FadeIn(graph), FadeIn(name), run_time=0.8)
        overall = self.panel(tex(r"f'(0)=+\infty", 38, ORANGE), 0.8)
        self.until_phrase("թե՛ աջից, թե՛ ձախից ձգտում է պլյուս անվերջության")
        self.play(FadeIn(overall), run_time=0.7)
        right = tex(r"\Delta x>0:\quad\frac{\Delta f}{\Delta x}=\frac1{\Delta x}\to+\infty", 38)
        left = tex(r"\Delta x<0:\quad\frac{\Delta f}{\Delta x}=\frac{-1}{\Delta x}\to+\infty", 38)
        self.bottom(right, -1.6)
        self.bottom(left, -2.5)
        self.until_phrase("Աջում այն մեկ բաժանած աճն է")
        self.play(FadeIn(right), run_time=0.7)
        self.until_phrase("ձախում՝ մինուս մեկ բաժանած աճը")
        self.play(FadeIn(left), run_time=0.7)
        self.until_phrase("անվերջ ածանցյալից անընդհատություն չի հետևում")
        self.play(Circumscribe(warning, color=ORANGE), Wiggle(overall, scale_value=1.12), run_time=1.0)
        self.finish_beat()

    def linear_rules(self, head):
        self.beat("linear_rules")
        given = tex(r"u'(x_0),\ v'(x_0)\in\mathbb R", 43, BLUE).move_to([0, 2.3, 0])
        gloss = label("Նույն միջակայքում, նույն կետում", 25, MUTED).next_to(given, DOWN, buff=0.18)
        self.until_phrase("Կանոններում երկու ֆունկցիան էլ նույն կետում ունեն վերջավոր ածանցյալ")
        self.replace_view(head, given, gloss)
        constant = MathTex(r"(cu)'=", r"cu'", font_size=46, color=BLUE).move_to([0, 0.7, 0])
        self.until_phrase("Հաստատուն արտադրիչը դուրս է գալիս ածանցյալի նշանից")
        frame = self.active(constant, "հաստատուն արտադրիչ", color=BLUE)
        identity = tex(r"\frac{\Delta(u\pm v)}{\Delta x}=\frac{\Delta u}{\Delta x}\pm\frac{\Delta v}{\Delta x}", 43)
        identity.move_to([0, -0.7, 0])
        self.until_phrase("Գումարի կամ տարբերության աճերի հարաբերությունը")
        self.play(FadeIn(identity), run_time=0.8)
        result = tex(r"(u\pm v)'=u'\pm v'", 46, BLUE).move_to([0, -2.4, 0])
        self.until_phrase("Սահմանում ստանում ենք առաջին երկու կանոնը")
        self.active(result, "գումար և տարբերություն", frame, identity, BLUE)
        self.play(Wiggle(result, scale_value=1.12), run_time=0.8)
        self.finish_beat()

    def product(self, head):
        self.beat("product")
        given = tex(r"u'(x_0),\ v'(x_0)\in\mathbb R\qquad F=uv", 40, BLUE).move_to([0, 2.35, 0])
        original = tex(r"\Delta(uv)=u(x_0+\Delta x)v(x_0+\Delta x)-u(x_0)v(x_0)", 36)
        fit(original, 12).move_to([0, 1.3, 0])
        self.until_phrase("Արտադրյալի համար")
        self.replace_view(head, given, original)
        mixed = tex(r"-u(x_0)v(x_0+\Delta x)+u(x_0)v(x_0+\Delta x)=0", 36, ORANGE)
        fit(mixed, 12).move_to([0, 0.25, 0])
        self.until_phrase("ավելացնենք ու հանենք խառը արտադրյալը")
        self.play(FadeIn(mixed), run_time=0.8)
        divided = MathTex(r"\frac{\Delta(uv)}{\Delta x}=", r"\frac{\Delta u}{\Delta x}v(x_0+\Delta x)",
                          r"+u(x_0)\frac{\Delta v}{\Delta x}", font_size=40, color=INK)
        self.bottom(divided, -1.05)
        self.until_phrase("Դելտա իքսի բաժանելիս ստանում ենք երկու գումարելի")
        self.play(FadeIn(divided[0]), run_time=0.5)
        self.until_phrase("առաջինի աճերի հարաբերությունն անգամ երկրորդի նոր արժեքը")
        self.play(FadeIn(divided[1]), run_time=0.7)
        self.until_phrase("առաջինի հին արժեքն անգամ երկրորդի հարաբերությունը")
        self.play(FadeIn(divided[2]), run_time=0.7)
        continuity = tex(r"v(x_0+\Delta x)\to v(x_0)", 34, ORANGE).move_to([0, -2.1, 0])
        self.until_phrase("Անընդհատությամբ նոր արժեքը ձգտում է հնին")
        self.play(FadeIn(continuity), Circumscribe(divided[1], color=ORANGE), run_time=0.9)
        result = tex(r"(uv)'=u'v+uv'", 46, BLUE).move_to([0, -3.1, 0])
        self.until_phrase("Ստանում ենք արտադրյալի կանոնը")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.12), run_time=0.8)
        self.finish_beat()

    def quotient(self, head):
        self.beat("quotient")
        given = tex(r"u'(x_0),\ v'(x_0)\in\mathbb R\qquad F=\frac uv", 40, BLUE).move_to([0, 2.35, 0])
        condition = tex(r"v(x_0)\ne0", 43, ORANGE).move_to([0, 1.25, 0])
        self.until_phrase("Քանորդի համար պահանջենք")
        self.replace_view(head, given)
        self.until_phrase("հայտարարի կետային արժեքը զրո չլինի")
        frame = self.active(condition, "եթե", color=ORANGE)
        near = tex(r"v(x_0+\Delta x)\ne0\quad(\Delta x\to0)", 35, ORANGE).move_to([0, 0.1, 0])
        self.until_phrase("Անընդհատությամբ այն մոտակա կետերում էլ զրո չէ")
        self.play(FadeIn(near), run_time=0.8)
        identity = MathTex(r"\frac{\Delta F}{\Delta x}=",
                          r"\frac{\dfrac{\Delta u}{\Delta x}v(x_0)-u(x_0)\dfrac{\Delta v}{\Delta x}}"
                          r"{v(x_0)v(x_0+\Delta x)}", font_size=40, color=INK)
        self.bottom(identity, -1.35)
        self.until_phrase("Ընդհանուր հայտարարի բերելով")
        self.play(FadeIn(identity), run_time=0.8)
        self.until_phrase("առաջինի աճն անգամ երկրորդի հին արժեքը")
        self.play(Circumscribe(identity[1], color=BLUE), run_time=0.8)
        self.until_phrase("հանած առաջինի հին արժեքն անգամ երկրորդի աճը")
        self.play(Wiggle(identity[1], scale_value=1.06), run_time=0.8)
        result = tex(r"\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}", 40, BLUE).move_to([0, -2.65, 0])
        self.until_phrase("Սահմանում հայտարարը դառնում է երկրորդի արժեքի քառակուսին")
        self.active(result, "ապա", frame, identity, BLUE)
        self.finish_beat()

    def tangent_cotangent(self, head):
        self.beat("tangent_cotangent")
        heading = label("Տանգենսի և կոտանգենսի ածանցյալները", 30, BLUE).move_to([0, 2.4, 0])
        self.until_phrase("Քանորդի կանոնով հաշվենք")
        self.replace_view(head, heading)
        tan = MathTex(r"(\operatorname{tg}x)'=\left(\frac{\sin x}{\cos x}\right)'=",
                      r"\frac{\cos^2x+\sin^2x}{\cos^2x}", font_size=39, color=INK)
        fit(tan, 12).move_to([0, 0.9, 0])
        self.until_phrase("Տանգենսը գրենք սինուս բաժանած կոսինուս")
        self.play(FadeIn(tan[0]), run_time=0.7)
        self.until_phrase("համարիչում քառակուսիների գումարը մեկ է")
        self.play(FadeIn(tan[1]), run_time=0.7)
        cot = tex(r"(\operatorname{ctg}x)'=\left(\frac{\cos x}{\sin x}\right)'="
                  r"\frac{-\sin^2x-\cos^2x}{\sin^2x}", 39)
        fit(cot, 12).move_to([0, -0.7, 0])
        self.until_phrase("Կոտանգենսի համար ստանում ենք գումարի հակադիրը")
        self.play(FadeIn(cot), run_time=0.8)
        results = VGroup(tex(r"(\operatorname{tg}x)'=\frac1{\cos^2x}", 42, BLUE),
                         tex(r"(\operatorname{ctg}x)'=-\frac1{\sin^2x}", 42, BLUE))
        results.arrange(RIGHT, buff=0.85).move_to([0, -2.2, 0])
        self.until_phrase("Ածանցյալները մեկ բաժանած կոսինուսի քառակուսին են")
        self.play(FadeIn(results[0]), run_time=0.7)
        self.until_phrase("մինուս մեկ բաժանած սինուսի քառակուսին")
        self.play(FadeIn(results[1]), run_time=0.7)
        conditions = tex(r"\cos x\ne0\qquad\qquad\sin x\ne0", 34, ORANGE).move_to([0, -3.25, 0])
        self.until_phrase("ոչ զրո հայտարարների դեպքում")
        self.play(FadeIn(conditions), run_time=0.6)
        self.play(Circumscribe(results, color=BLUE), run_time=0.8)
        self.finish_beat()

    def closing(self, head):
        self.beat("closing")
        row1 = tex(r"f'(x_0)=\lim_{\Delta x\to0}\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}", 39, BLUE)
        row2 = MathTex(r"f'(x_0)\in\mathbb R:\quad", r"\Delta f=f'(x_0)\Delta x+\alpha\Delta x,\quad\alpha\to0",
                       font_size=36, color=INK)
        row2[0].set_color(BLUE)
        row2[1].set_color(ORANGE)
        row3 = VGroup(label("Ածանցելի", 27, BLUE), tex(r"\Longrightarrow", 36, BLUE),
                      label("անընդհատ", 27, BLUE), tex(r"\qquad\not\Longleftarrow", 36, RED)).arrange(RIGHT, buff=0.2)
        row4 = tex(r"(u\pm v)'=u'\pm v'\qquad(uv)'=u'v+uv'", 36, BLUE)
        row5 = MathTex(r"\left(\frac uv\right)'=\frac{u'v-uv'}{v^2},\qquad", r"v(x_0)\ne0",
                       font_size=36, color=BLUE)
        row5[1].set_color(ORANGE)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(row1, row2, row3, row4, row5, src).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        fit(body, 11.8).move_to([0, -0.1, 0])
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.7, height=body.height + 0.55,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        self.until_phrase("Ամփոփենք")
        self.replace_view(head, frame, src)
        self.until_phrase("Ածանցյալն աճերի հարաբերության սահմանն է")
        self.play(FadeIn(row1), run_time=0.7)
        self.play(Circumscribe(row1, color=BLUE), run_time=0.8)
        self.until_phrase("Վերջավոր ածանցյալը տալիս է աճի բանաձևն ու անընդհատությունը")
        self.play(FadeIn(row2), FadeIn(VGroup(*row3[:3])), run_time=0.8)
        self.play(Wiggle(row2[1], scale_value=1.05), run_time=0.8)
        self.until_phrase("հակադարձը ճիշտ չէ")
        self.play(FadeIn(row3[3]), run_time=0.6)
        self.play(Wiggle(row3[3], scale_value=1.2), run_time=0.8)
        self.until_phrase("Տարրական բանաձևերն ու կանոնները հաշվելու գործիքներն են")
        self.play(FadeIn(row4), FadeIn(row5[0]), run_time=0.8)
        self.until_phrase("հիշենք ոչ զրո հայտարարի պայմանը")
        self.play(FadeIn(row5[1]), run_time=0.6)
        self.play(Circumscribe(row5[1], color=ORANGE), run_time=0.9)
        self.finish_beat()
