"""Narrated chain rule, secants and tangents, and the derivative of an inverse function.

Musoyan, part 1, 4.1.5-4.1.7, printed pp. 98-101 (PDF pp. 99-102). The chain rule uses the book's
increment formula, including zero inner increments. Secants approach the tangent from both sides on
the auxiliary graph x squared / 2; a cube-root graph illustrates the book's vertical-tangent case.
Theorem 1.1 follows the book's reciprocal-quotient proof, then its complementary-angle interpretation.
The book's two examples are arcsin and arctan, with their chosen branches and the positive square root.
Every new picture waits for its literal narration phrase; the final card remains on screen.

Steps (from animations/, only after narration review):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/derivative_geometry.hy.json \
        media/narration/derivative_geometry/
    uv run python tools/soften_breaths.py media/narration/derivative_geometry/
    uv run python tools/level_narration.py media/narration/derivative_geometry/
    uv run python tools/render_check.py scenes/derivative_geometry_narrated.py DerivativeGeometryNarrated
    uv run python tools/render_check.py scenes/derivative_geometry_narrated.py DerivativeGeometryNarrated --quality m --strict
Nineteen beats, approximately 7.4 minutes at 700 characters/minute. Actual duration follows the clips.
No synthesis or rendering was performed during authoring; a narration manifest is required to render.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arc, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot,
    DoubleArrow, FadeIn, FadeOut, GrowArrow, GrowFromCenter, Indicate, Line, MathTex,
    ParametricFunction, Rectangle, RoundedRectangle, SurroundingRectangle, Transform,
    ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, fit, label, tex  # noqa: E402
from sequence_limit_narrated import SequenceLimitNarrated, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 4.1.5-4.1.7, էջեր 98-101"


def model(x):
    """Auxiliary geometry picture, not an additional textbook example."""
    return np.asarray(x) ** 2 / 2


def model_slope(h):
    """Exact secant slope at x0=1, continuously extended to h=0 for stable geometry."""
    return 1 + h / 2


class DerivativeGeometryNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "derivative_geometry"

    def panel(self, mob, y, width=5.2):
        return fit(mob, width).move_to([3.65, y, 0])

    def bottom(self, mob, y=-2.25, width=12.3):
        return fit(mob, width).move_to([0, y, 0])

    def replace_view(self, *new):
        """Cross-fade without a title-only gap; preserve any reused plot objects."""
        old = [m for m in self.mobjects if m is not self.head and m not in new]
        added = [m for m in new if m not in self.mobjects]
        self.play(*[FadeOut(m) for m in old], *[FadeIn(m) for m in added], run_time=0.7)
        self.focus_box = self.focus_gloss = None

    def reading(self, piece, gloss, link=None, color=ORANGE):
        """Build a whole clause, move the active frame, and light its diagram counterpart."""
        box = SurroundingRectangle(piece, color=color, buff=0.12, stroke_width=3)
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.19)
        anims = [FadeIn(piece), FadeIn(word)]
        if self.focus_box is None:
            anims.append(Create(box))
        else:
            anims.extend([Transform(self.focus_box, box), FadeOut(self.focus_gloss)])
        if link is not None:
            anims.append(Circumscribe(link, color=color, buff=0.08, stroke_width=4))
        self.play(*anims, run_time=0.8)
        if self.focus_box is None:
            self.focus_box = box
        self.focus_gloss = word

    def stop_reading(self):
        if self.focus_box is not None:
            self.play(FadeOut(self.focus_box), FadeOut(self.focus_gloss), run_time=0.4)
        self.focus_box = self.focus_gloss = None

    def axes(self, xr, yr, unit=1.25, center=(-3.5, 0.65, 0), names=("x", "y")):
        """Identical coordinate units: angles really have tangent equal to the plotted slope."""
        ax = Axes(x_range=[*xr, 1], y_range=[*yr, 1],
                  x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to(center)
        deco = VGroup(tex(names[0], 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.16),
                      tex(names[1], 30, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.15))
        return ax, deco

    def clipped_line(self, ax, point, direction, xr, yr, color=MUTED, width=3):
        """Clip in data coordinates. A homogeneous direction also handles a vertical limit."""
        p, d = np.array(point, dtype=float), np.array(direction, dtype=float)
        lo, hi = -math.inf, math.inf
        for v, w, bounds in zip(p, d, (xr, yr)):
            if abs(w) < 1e-12:
                if not bounds[0] <= v <= bounds[1]:
                    raise ValueError("line outside the plotting rectangle")
                continue
            ends = sorted(((bounds[0] - v) / w, (bounds[1] - v) / w))
            lo, hi = max(lo, ends[0]), min(hi, ends[1])
        if not lo < hi:
            raise ValueError("empty clipped line")
        a, b = p + lo * d, p + hi * d
        return Line(ax.c2p(*a), ax.c2p(*b), color=color, stroke_width=width)

    def construct(self):
        # Two readable lines instead of shrinking a long Armenian title below the house size.
        self.head = VGroup(label("Բարդ և հակադարձ ֆունկցիաների", 30),
                           label("ածանցյալներն ու շոշափողը", 30)).arrange(DOWN, buff=0.05).to_edge(UP, buff=0.35)
        self.focus_box = self.focus_gloss = None
        self.add(self.head)
        steps = (self.chain_rule, self.geometry, self.vertical_tangent, self.inverse,
                 self.inverse_angles, self.arcsine, self.arctangent, self.closing_card)
        for index, step in enumerate(steps):
            step()
            if index == len(steps) - 1:
                self.wait(3)

    def chain_rule(self):
        self.beat("composition")
        first, middle, last = tex("x", 46, BLUE), tex(r"\varphi(x)", 46, BLUE), tex(r"F(x)=f(t)", 46, BLUE)
        a1 = Arrow(LEFT, RIGHT, color=BLUE, buff=0, stroke_width=4)
        a2 = a1.copy()
        self.flow = fit(VGroup(first, a1, middle, a2, last).arrange(RIGHT, buff=0.35), 11.5).move_to([0, 1.55, 0])
        composite = tex(r"F(x)=f(\varphi(x))", 48, BLUE).move_to([0, -0.55, 0])
        self.until_phrase("Բարդ ֆունկցիան ստանում ենք երկու քայլով")
        self.play(FadeIn(composite), FadeIn(first), run_time=0.7)
        self.until_phrase("Նախ իքսից անցնում ենք ֆի իքս արժեքին")
        self.play(GrowArrow(a1), FadeIn(middle), run_time=0.9)
        self.until_phrase("հետո դրա նկատմամբ կիրառում ենք էֆ ֆունկցիան")
        self.play(GrowArrow(a2), FadeIn(last), run_time=0.9)
        self.until_phrase("Արտաքին ֆունկցիայի արգումենտը նշանակենք տե")
        t_name = tex(r"t=\varphi(x)", 34, MUTED).next_to(middle, DOWN, buff=0.3)
        self.play(FadeIn(t_name), Circumscribe(middle, color=BLUE), run_time=0.9)
        self.until_phrase("Ինչպե՞ս է այս երկու փոփոխությունից")
        self.play(Wiggle(composite, scale_value=1.08), run_time=0.9)
        self.finish_beat()
        self.remove(*self.flow)
        self.add(self.flow)

        self.beat("chain_statement")
        self.replace_view(self.flow)
        inner = self.bottom(tex(r"\varphi'(x_0)\in\mathbb R", 40, BLUE), 0.15)
        outer = self.bottom(tex(r"t_0=\varphi(x_0),\qquad f'(t_0)\in\mathbb R", 40, BLUE), -1.05)
        chain = self.bottom(MathTex(r"F'(x_0)=", r"f'(\varphi(x_0))", r"\cdot\varphi'(x_0)",
                                     font_size=44, color=BLUE), -2.45)
        self.until_phrase("ներքին ֆունկցիան իքս զրո կետում ունի վերջավոր ածանցյալ")
        self.reading(inner, "եթե", link=middle, color=BLUE)
        self.until_phrase("իսկ արտաքին ֆունկցիան՝ համապատասխան տե զրո կետում")
        self.reading(outer, "և", link=last, color=BLUE)
        self.until_phrase("Այդ դեպքում բարդ ֆունկցիայի ածանցյալը")
        self.reading(chain[0], "ապա", link=first)
        self.until_phrase("արտաքինի ածանցյալին՝ ներքինի արժեքում")
        self.reading(chain[1], "արտաքինի ածանցյալը", link=last, color=BLUE)
        self.until_phrase("բազմապատկած ներքինի ածանցյալով")
        self.reading(chain[2], "ներքինի ածանցյալը", link=middle, color=BLUE)
        self.until_phrase("Սա շղթայի կանոնն է")
        self.play(Circumscribe(VGroup(*chain), color=BLUE, buff=0.17), run_time=1)
        self.finish_beat()

        self.beat("increments")
        self.replace_view(self.flow)
        dphi = self.bottom(tex(r"\Delta\varphi=\varphi(x_0+\Delta x)-\varphi(x_0)", 42, BLUE), 0.1)
        self.dF = self.bottom(tex(r"\Delta F=f(t_0+\Delta\varphi)-f(t_0)", 42, BLUE), -1.25)
        base = self.bottom(tex(r"t_0=\varphi(x_0)", 38, MUTED), -2.6)
        self.until_phrase("Իքսի դելտա իքս աճին համապատասխանում է")
        self.play(FadeIn(dphi), run_time=0.8)
        self.until_phrase("Բարդ ֆունկցիայի աճը գրենք")
        self.play(FadeIn(self.dF), run_time=0.8)
        self.until_phrase("Տե զրոյին այժմ ավելացել է հենց դելտա ֆի")
        self.play(FadeIn(base), Circumscribe(self.dF, color=BLUE), run_time=1)
        self.finish_beat()

        self.beat("increment_formula")
        self.replace_view(self.flow, self.dF)
        self.play(self.dF.animate.move_to([0, 0.2, 0]), run_time=0.6)
        expansion = self.bottom(MathTex(r"\Delta F=", r"f'(t_0)\Delta\varphi", r"+\alpha\Delta\varphi",
                                         font_size=44, color=INK), -1.1)
        expansion[1].set_color(BLUE)
        expansion[2].set_color(ORANGE)
        small = self.bottom(tex(r"\alpha(\Delta\varphi)\to0\quad(\Delta\varphi\to0)", 40, ORANGE), -2.25)
        at_zero = self.bottom(tex(r"\Delta\varphi=0:\quad\Delta F=0,\quad\alpha(0):=0", 36, MUTED), -3.2)
        self.until_phrase("աճը հավասար է ածանցյալ անգամ դելտա ֆի")
        self.play(FadeIn(expansion[0]), FadeIn(expansion[1]), run_time=0.8)
        self.until_phrase("գումարած ալֆա անգամ դելտա ֆի")
        self.play(FadeIn(expansion[2]), run_time=0.7)
        self.until_phrase("Ալֆան ձգտում է զրոյի")
        self.play(FadeIn(small), Circumscribe(expansion[2], color=ORANGE), run_time=0.9)
        self.until_phrase("Եթե դելտա ֆին զրո է")
        self.play(FadeIn(at_zero), run_time=0.8)
        self.play(Wiggle(at_zero, scale_value=1.04), run_time=0.8)
        self.finish_beat()

        self.beat("divide")
        self.quotient = self.bottom(MathTex(r"\frac{\Delta F}{\Delta x}=",
                                            r"f'(t_0)\frac{\Delta\varphi}{\Delta x}",
                                            r"+", r"\alpha\frac{\Delta\varphi}{\Delta x}",
                                            font_size=44, color=INK), -0.25)
        self.quotient[1].set_color(BLUE)
        self.quotient[3].set_color(ORANGE)
        nonzero = tex(r"\Delta x\ne0", 36, BLUE).move_to([0, 0.75, 0])
        self.until_phrase("Բաժանենք դելտա իքսի, որը զրո չէ")
        self.replace_view(self.flow, self.quotient, nonzero)
        self.until_phrase("յուրաքանչյուրում կա դելտա ֆի բաժանած դելտա իքս հարաբերությունը")
        self.play(Circumscribe(self.quotient[1], color=BLUE),
                  Circumscribe(self.quotient[3], color=ORANGE), run_time=1.1)
        note = self.bottom(label("Ներքին ֆունկցիայի աճը կարող է զրո լինել", 28, BLUE), -2.25)
        self.until_phrase("Դելտա ֆիի վրա չենք բաժանել")
        self.play(FadeIn(note), run_time=0.7)
        self.until_phrase("նաև իքսի ոչ զրո աճի դեպքում")
        self.play(Wiggle(nonzero, scale_value=1.2), run_time=0.8)
        self.finish_beat()

        self.beat("chain_limit")
        self.replace_view(self.flow, self.quotient)
        continuity = self.bottom(tex(r"\Delta x\to0\ \Longrightarrow\ \Delta\varphi\to0", 38, BLUE), 0.7)
        ratio = tex(r"\frac{\Delta\varphi}{\Delta x}\to\varphi'(x_0)", 38, BLUE).move_to([-3.15, -1.55, 0])
        remainder = tex(r"\alpha\frac{\Delta\varphi}{\Delta x}\to0", 38, ORANGE).move_to([3.15, -1.55, 0])
        result = self.bottom(tex(r"F'(x_0)=f'(\varphi(x_0))\varphi'(x_0)", 46, BLUE), -2.95)
        self.until_phrase("ներքին ֆունկցիայի անընդհատությունից")
        self.play(FadeIn(continuity), run_time=0.7)
        self.until_phrase("Աճերի հարաբերությունը ձգտում է ներքինի ածանցյալին")
        self.play(FadeIn(ratio), Circumscribe(self.quotient[1], color=BLUE), run_time=0.9)
        self.until_phrase("մնացորդային արտադրյալը ձգտում է զրոյի")
        self.play(FadeIn(remainder), Circumscribe(self.quotient[3], color=ORANGE), run_time=0.9)
        self.until_phrase("ստանում ենք պահանջված բանաձևը")
        self.play(FadeIn(result), run_time=0.7)
        self.play(Wiggle(result, scale_value=1.07), run_time=0.9)
        self.finish_beat()

    def geometry(self):
        self.beat("secant")
        xr, yr = (-0.6, 3.0), (-0.4, 2.4)
        ax, deco = self.axes(xr, yr)
        curve = ax.plot(model, x_range=[-0.6, math.sqrt(2 * yr[1])], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=\frac{x^2}{2}", 42, BLUE), 2.05)
        fixed = VGroup(Dot(ax.c2p(1, model(1)), radius=0.075, color=BLUE))
        fixed.add(tex("M_0", 30, BLUE).next_to(fixed[0], UP + LEFT, buff=0.18))
        coordinates = self.panel(tex(r"x_0=1,\quad f(x_0)=\frac12", 36, BLUE), 1)
        h = ValueTracker(0.8)
        moving = always_redraw(lambda: VGroup(
            Dot(ax.c2p(1 + h.get_value(), model(1 + h.get_value())), radius=0.075, color=BLUE),
            tex("M", 30, BLUE).next_to(ax.c2p(1 + h.get_value(), model(1 + h.get_value())), DOWN + RIGHT, buff=0.2)))
        sec = always_redraw(lambda: self.clipped_line(ax, (1, 0.5), (1, model_slope(h.get_value())), xr, yr))
        marks = VGroup(DashedLine(ax.c2p(1, 0), ax.c2p(1, 0.5), color=MUTED, stroke_width=1.5),
                       tex("x_0", 28, MUTED).next_to(ax.c2p(1, 0), DOWN, buff=0.15),
                       DashedLine(ax.c2p(xr[0], 0.5), ax.c2p(1, 0.5), color=MUTED, stroke_width=1.5),
                       tex(r"f(x_0)", 28, MUTED).next_to(ax.c2p(xr[0], 0.5), LEFT, buff=0.15))
        self.until_phrase("Ածանցյալը տեսնենք գրաֆիկի վրա")
        self.replace_view(ax, deco)
        self.until_phrase("Օժանդակ օրինակն իքս քառակուսի բաժանած երկուս ֆունկցիան է")
        self.play(Create(curve), FadeIn(name), run_time=1.3)
        self.until_phrase("Ֆիքսենք իքս զրո՝ մեկ աբսցիսով էմ զրո կետը")
        self.play(FadeIn(fixed), FadeIn(marks), FadeIn(coordinates), run_time=0.9)
        self.until_phrase("վերցնենք շարժվող էմ կետը")
        self.play(FadeIn(moving), run_time=0.7)
        self.until_phrase("Այդ երկու կետով անցկացնենք հատողը")
        self.play(Create(sec), run_time=1)
        self.play(Circumscribe(fixed, color=BLUE), run_time=0.9)
        self.finish_beat()

        self.beat("slope")
        dx = DoubleArrow(ax.c2p(1, 0.5), ax.c2p(1.8, 0.5), buff=0, color=BLUE,
                         stroke_width=4, max_tip_length_to_length_ratio=0.16)
        dx_lab = tex(r"\Delta x", 30, BLUE).next_to(dx, DOWN, buff=0.16)
        df = DoubleArrow(ax.c2p(1.8, 0.5), ax.c2p(1.8, model(1.8)), buff=0, color=BLUE,
                         stroke_width=4, max_tip_length_to_length_ratio=0.16)
        df_lab = tex(r"\Delta f", 30, BLUE).next_to(df, RIGHT, buff=0.16)
        slope = self.panel(tex(r"k(\Delta x)=\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}", 36, BLUE), 1)
        # Quantise h first, then compute the displayed k from it: the two readouts always agree.
        readout = always_redraw(lambda: self.panel(tex(
            rf"\Delta x={dec(round(h.get_value(), 1), 1)},\quad k={dec(model_slope(round(h.get_value(), 1)), 2)}",
            34, MUTED), -0.3))
        baseline = Line(ax.c2p(1, 0.5), ax.c2p(2.1, 0.5), color=MUTED, stroke_width=2)
        angle = Arc(radius=0.5, start_angle=0, angle=math.atan(model_slope(0.8)),
                    arc_center=ax.c2p(1, 0.5), color=ORANGE, stroke_width=4)
        angle_eq = self.panel(tex(r"k(\Delta x)=\operatorname{tg}\varphi(\Delta x)", 36, ORANGE), -1.1)
        exact = self.bottom(tex(r"k(\Delta x)=1+\frac{\Delta x}{2}", 42, BLUE), -2.5)
        self.until_phrase("Հորիզոնական ուղղությամբ չափենք դելտա իքսը")
        self.play(FadeOut(coordinates), GrowFromCenter(dx), FadeIn(dx_lab), run_time=0.8)
        self.until_phrase("ուղղաձիգով՝ ֆունկցիայի աճը")
        self.play(GrowFromCenter(df), FadeIn(df_lab), run_time=0.8)
        self.until_phrase("Նրանց հարաբերությունը հատողի անկյունային գործակիցն է")
        self.play(FadeIn(slope), FadeIn(readout), run_time=0.9)
        self.until_phrase("անկյան տանգենսն է")
        self.play(Create(baseline), Create(angle), FadeIn(angle_eq), run_time=0.9)
        self.until_phrase("մեկ գումարած դելտա իքսի կեսն է")
        self.play(FadeIn(exact), run_time=0.7)
        self.play(Wiggle(exact, scale_value=1.1), run_time=0.9)
        self.finish_beat()

        self.beat("tangent")
        self.play(FadeOut(dx), FadeOut(dx_lab), FadeOut(df), FadeOut(df_lab), FadeOut(angle),
                  FadeOut(baseline), FadeOut(angle_eq), FadeOut(exact), run_time=0.5)
        self.until_phrase("նախ աջից")
        self.play(h.animate.set_value(0.1), run_time=2.5)
        self.until_phrase("Հիմա մոտեցնենք ձախից")
        self.play(FadeOut(moving), FadeOut(sec), FadeOut(readout), run_time=0.3)
        h.set_value(-0.8)
        moving.update(0)
        sec.update(0)
        readout.update(0)
        self.play(FadeIn(moving), FadeIn(sec), FadeIn(readout), run_time=0.3)
        self.play(h.animate.set_value(-0.1), run_time=2.5)
        k_limit = self.panel(tex(r"k(\Delta x)\longrightarrow1", 40, BLUE), -1.15)
        self.until_phrase("երկու դեպքում էլ ձգտում է մեկի")
        self.play(FadeIn(k_limit), Circumscribe(readout, color=BLUE), run_time=0.9)
        condition = tex(r"\lim_{\Delta x\to0}k(\Delta x)=k_0", 36, BLUE)
        consequence = tex(r"\Longrightarrow\quad M_0\in\ell,\quad k_{\ell}=k_0", 36, ORANGE)
        clauses = self.bottom(VGroup(condition, consequence).arrange(RIGHT, buff=0.55), -2.6)
        tangent = self.clipped_line(ax, (1, 0.5), (1, 1), xr, yr, ORANGE, 5)
        self.until_phrase("եթե հատողների անկյունային գործակիցն ունի սահման")
        self.reading(condition, "եթե", link=sec, color=BLUE)
        self.until_phrase("ապա գրաֆիկն այդ կետում ունի շոշափող")
        self.reading(consequence, "ապա", link=fixed)
        self.play(Create(tangent), run_time=0.9)
        self.until_phrase("Այն անցնում է էմ զրոյով")
        self.play(Circumscribe(fixed, color=ORANGE), run_time=0.9)
        self.until_phrase("այդ սահմանին հավասար անկյունային գործակից")
        self.play(Wiggle(k_limit, scale_value=1.1), run_time=0.9)
        self.finish_beat()

        self.beat("tangent_equation")
        self.replace_view(ax, deco, curve, fixed, marks, tangent)
        derivative = self.panel(tex(r"k_0=f'(x_0)", 42, ORANGE), 2)
        general = self.panel(tex(r"y-y_0=k_0(x-x_0)", 40, INK), 0.8)
        values = self.panel(tex(r"y_0=f(x_0),\quad k_0=f'(x_0)", 36, ORANGE), -0.5)
        equation = self.bottom(MathTex(r"y=", r"f(x_0)", r"+f'(x_0)(x-x_0)",
                                        font_size=44, color=ORANGE), -2)
        example = self.bottom(tex(r"y=x-\frac12", 44, ORANGE), -3.15)
        self.until_phrase("շոշափողի անկյունային գործակիցն ածանցյալն է")
        self.play(FadeIn(derivative), Circumscribe(tangent, color=ORANGE), run_time=0.9)
        self.until_phrase("Կետով անցնող ուղղի հավասարման մեջ")
        self.play(FadeIn(general), run_time=0.7)
        self.until_phrase("տեղադրենք կետի օրդինատը և այդ գործակիցը")
        self.play(FadeIn(values), run_time=0.7)
        self.until_phrase("իգրեկը հավասար է ֆունկցիայի արժեքին")
        self.reading(VGroup(equation[0], equation[1]), "կետի օրդինատը", link=fixed)
        self.until_phrase("գումարած ածանցյալ անգամ իքսի և իքս զրոյի տարբերությունը")
        self.reading(equation[2], "անկյունային գործակիցը", link=tangent)
        self.until_phrase("Մեր օրինակում՝ իգրեկը հավասար է իքս հանած մեկ երկրորդ")
        self.stop_reading()
        self.play(FadeIn(example), run_time=0.7)
        self.play(Wiggle(example, scale_value=1.1), run_time=0.9)
        self.finish_beat()
        self.geom_view = (ax, deco, curve, fixed, marks, tangent)

    def vertical_tangent(self):
        self.beat("vertical")
        infinite = self.panel(tex(r"f'(x_0)=\pm\infty", 42, ORANGE), 2)
        self.until_phrase("Գիրքը դիտարկում է նաև անվերջ ածանցյալը")
        self.replace_view(*self.geom_view, infinite)
        xr, yr = (-1.15, 1.15), (-1.15, 1.15)
        ax, deco = self.axes(xr, yr, unit=1.5)
        cube = ParametricFunction(lambda t: ax.c2p(t ** 3, t), t_range=[-1, 1, 0.015],
                                 color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=\sqrt[3]{x}", 42, BLUE), 2)
        origin = Dot(ax.c2p(0, 0), radius=0.075, color=BLUE)
        t = ValueTracker(0.9)
        secant = always_redraw(lambda: self.clipped_line(ax, (0, 0), (t.get_value() ** 2, 1), xr, yr))
        probe = always_redraw(lambda: Dot(ax.c2p(t.get_value() ** 3, t.get_value()), radius=0.07, color=BLUE))
        self.until_phrase("Նկարում իքսի խորանարդ արմատն է")
        self.replace_view(ax, deco, cube, name, origin, secant, probe)
        self.until_phrase("Զրոյին մոտեցնելիս հատողները դառնում են ուղղաձիգ")
        self.play(t.animate.set_value(0.12), run_time=3)
        limit = self.panel(tex(r"k\longrightarrow+\infty", 40, ORANGE), 0.6)
        self.until_phrase("անկյունային գործակիցը ձգտում է պլյուս անվերջության")
        self.play(FadeIn(limit), run_time=0.7)
        vertical = self.clipped_line(ax, (0, 0), (0, 1), xr, yr, ORANGE, 5)
        equation = self.bottom(tex(r"x=x_0\qquad(x_0=0)", 44, ORANGE), -2)
        self.until_phrase("շոշափողի հավասարումն իքս հավասար իքս զրո է")
        self.play(FadeOut(secant), FadeOut(probe), Create(vertical), FadeIn(equation), run_time=0.9)
        self.until_phrase("Վերջավոր գործակցով նախորդ բանաձևն այստեղ չենք կիրառում")
        self.play(Circumscribe(equation, color=ORANGE), Wiggle(limit, scale_value=1.1), run_time=1)
        self.finish_beat()

    def inverse(self):
        self.beat("inverse_setup")
        ax, deco = self.axes((-0.2, 2.2), (-0.2, 2.2), unit=1.55, center=(-3.65, 0.65, 0))
        curve = ax.plot(lambda x: x ** 2, x_range=[0.08, math.sqrt(2.1)], color=BLUE, stroke_width=4)
        f_name = self.panel(tex(r"y=f(x)", 42, BLUE), 2.05)
        self.until_phrase("Անցնենք հակադարձ ֆունկցիային")
        self.replace_view(ax, deco, f_name)
        assumptions = self.panel(VGroup(label("խիստ մոնոտոն", 27, BLUE),
                                       label("անընդհատ", 27, BLUE)).arrange(DOWN, buff=0.22), 0.9)
        self.until_phrase("Դիցուք էֆ ֆունկցիան միջակայքում խիստ մոնոտոն է և անընդհատ")
        self.play(Create(curve), FadeIn(assumptions), run_time=1)
        inverse = self.bottom(tex(r"x=g(y),\qquad g\in C(Y),\quad Y=f(X)", 40, BLUE), -1.9)
        self.until_phrase("գոյություն ունի անընդհատ հակադարձ ֆունկցիա՝ ժե")
        self.play(FadeIn(inverse), run_time=0.8)
        reverse = self.bottom(tex(r"y\ \xrightarrow{\ g\ }\ x", 40, BLUE), -3)
        self.until_phrase("իգրեկից ժե-ով վերադառնում ենք իքսին")
        self.play(FadeIn(reverse), run_time=0.8)
        point = VGroup(Dot(ax.c2p(1, 1), radius=0.075, color=BLUE),
                       tex("M_0", 30, BLUE).next_to(ax.c2p(1, 1), UP + LEFT, buff=0.2))
        base = self.panel(tex(r"y_0=f(x_0),\quad g(y_0)=x_0", 36, BLUE), -0.45)
        self.until_phrase("իգրեկ զրոյին համապատասխանում է իքս զրոն")
        self.play(FadeIn(point), FadeIn(base), run_time=0.8)
        self.finish_beat()

        self.beat("inverse_statement")
        theorem = self.panel(label("Թեորեմ 1.1", 30, ORANGE), 1.15)
        self.until_phrase("Թեորեմ մեկ կետ մեկ")
        self.replace_view(ax, deco, curve, point, f_name, base, theorem)
        finite = tex(r"f'(x_0)\in\mathbb R", 38, BLUE)
        nonzero = tex(r"f'(x_0)\ne0", 38, BLUE)
        result = tex(r"\Longrightarrow\quad g'(y_0)=\frac1{f'(x_0)}", 40, BLUE)
        statement = self.bottom(VGroup(finite, nonzero, result).arrange(RIGHT, buff=0.5), -2.25)
        self.until_phrase("Եթե սկզբնական ֆունկցիան իքս զրո կետում ունի վերջավոր ածանցյալ")
        self.reading(finite, "եթե", link=point, color=BLUE)
        self.until_phrase("այդ ածանցյալը զրո չէ")
        self.reading(nonzero, "և", link=finite, color=BLUE)
        self.until_phrase("ապա հակադարձ ֆունկցիան իգրեկ զրո կետում ունի ածանցյալ")
        self.reading(result, "ապա", link=base, color=BLUE)
        self.until_phrase("մեկ բաժանած էֆ շտրիխ իքս զրո")
        self.play(Wiggle(result, scale_value=1.07), run_time=1)
        self.finish_beat()

        self.beat("inverse_proof")
        self.replace_view(ax, deco, curve, point, f_name, base)
        quotient = MathTex(r"\frac{g(y)-g(y_0)}{y-y_0}", r"=\frac{x-x_0}{f(x)-f(x_0)}",
                           font_size=40, color=BLUE)
        self.bottom(quotient, -1.6)
        reciprocal = self.bottom(tex(r"=\frac1{\displaystyle\frac{f(x)-f(x_0)}{x-x_0}}", 40, BLUE), -2.95)
        self.until_phrase("գրենք հակադարձի աճերի հարաբերությունը")
        self.play(FadeIn(quotient[0]), run_time=0.7)
        self.until_phrase("ժե-ի արժեքների տարբերությունն իքսերի տարբերությունն է")
        self.play(FadeIn(quotient[1]), run_time=0.8)
        self.until_phrase("Հարաբերությունը դառնում է սկզբնական հարաբերության հակադարձը")
        self.play(FadeIn(reciprocal), run_time=0.8)
        continuity = self.panel(tex(r"y\to y_0\ \Longrightarrow\ x=g(y)\to x_0", 34, BLUE), 0.7)
        self.until_phrase("ժե-ի անընդհատությունից իքսը ձգտում է իքս զրոյին")
        self.play(FadeIn(continuity), run_time=0.8)
        answer = self.panel(tex(r"g'(y_0)=\frac1{f'(x_0)},\quad f'(x_0)\ne0", 36, BLUE), -0.6)
        self.until_phrase("Հայտարարի սահմանը զրո չէ")
        self.play(FadeOut(base), FadeIn(answer), Circumscribe(reciprocal, color=BLUE), run_time=1)
        self.finish_beat()
        self.inv_ax, self.inv_deco, self.inv_curve, self.inv_point = ax, deco, curve, point

    def inverse_angles(self):
        self.beat("inverse_geometry")
        ax, deco, curve, point = self.inv_ax, self.inv_deco, self.inv_curve, self.inv_point
        self.replace_view(ax, deco, curve, point)
        xr = yr = (-0.2, 2.2)
        diagonal = DashedLine(ax.c2p(*(-0.1, -0.1)), ax.c2p(*(2.1, 2.1)), color=MUTED, stroke_width=2)
        mirror = self.panel(tex("y=x", 38, MUTED), 2.05)
        reflected = ParametricFunction(lambda t: ax.c2p(t ** 2, t), t_range=[0.08, math.sqrt(2.1), 0.015],
                                       color=BLUE, stroke_width=4)
        old_tangent = self.clipped_line(ax, (1, 1), (1, 2), xr, yr, MUTED, 3)
        new_tangent = self.clipped_line(ax, (1, 1), (2, 1), xr, yr, ORANGE, 5)
        self.until_phrase("փոխվում են առանցքների դերերը")
        self.play(Indicate(deco, color=BLUE, scale_factor=1.15), run_time=0.9)
        self.until_phrase("գրաֆիկն արտացոլենք իգրեկ հավասար իքս ուղղի նկատմամբ")
        self.play(Create(diagonal), FadeIn(mirror), run_time=0.8)
        reflection = curve.copy()
        self.play(curve.animate.set_color(MUTED).set_stroke(opacity=0.55),
                  Transform(reflection, reflected), run_time=1.6)
        self.remove(reflection)
        self.add(reflected)
        baseline = Line(ax.c2p(1, 1), ax.c2p(1.75, 1), color=MUTED, stroke_width=2)
        phi = Arc(radius=0.6, start_angle=0, angle=math.atan(2), arc_center=ax.c2p(1, 1),
                  color=MUTED, stroke_width=3)
        complement = Arc(radius=0.9, start_angle=0, angle=math.atan(0.5), arc_center=ax.c2p(1, 1),
                         color=ORANGE, stroke_width=4)
        angles = self.panel(tex(r"\varphi_0\quad\longleftrightarrow\quad\frac\pi2-\varphi_0", 38, ORANGE), 0.7)
        self.until_phrase("Շոշափողի ֆի զրո անկյանը համապատասխանում է")
        self.play(Create(old_tangent), Create(baseline), Create(phi), run_time=0.9)
        self.until_phrase("պի երկրորդ հանած ֆի զրո անկյունը")
        self.play(Create(new_tangent), Create(complement), FadeIn(angles), run_time=0.9)
        reciprocal = self.bottom(tex(r"g'(y_0)=\operatorname{tg}\!\left(\frac\pi2-\varphi_0\right)"
                                     r"=\frac1{\operatorname{tg}\varphi_0}=\frac1{f'(x_0)}", 40, BLUE), -2.35)
        self.until_phrase("Այդ անկյան տանգենսը նախորդի տանգենսի հակադարձն է")
        self.play(FadeIn(reciprocal), run_time=0.9)
        self.until_phrase("բանաձևի երկրաչափական իմաստը")
        self.play(Circumscribe(reciprocal, color=BLUE), Wiggle(angles, scale_value=1.06), run_time=1)
        self.finish_beat()

    def arcsine(self):
        self.beat("arcsin")
        ax, deco = self.axes((-1.3, 1.3), (-1.85, 1.85), unit=1, center=(-3.5, 0.65, 0))
        # Parameterisation has no singular numerical derivative at the branch endpoints.
        curve = ParametricFunction(lambda t: ax.c2p(math.sin(t), t),
                                   t_range=[-math.pi / 2 + 0.015, math.pi / 2 - 0.015, 0.015],
                                   color=BLUE, stroke_width=4)
        name = self.panel(tex(r"y=\arcsin x", 42, BLUE), 2.05)
        self.until_phrase("Գրքի առաջին օրինակն արկսինուսն է")
        self.replace_view(ax, deco, curve, name)
        inverse = self.panel(tex(r"x=\sin y", 42, BLUE), 0.9)
        self.until_phrase("կապը շրջենք՝ իքս հավասար սինուս իգրեկ")
        self.play(FadeIn(inverse), run_time=0.8)
        interval = self.panel(tex(r"-\frac\pi2<y<\frac\pi2", 38, BLUE), -0.25)
        endpoints = VGroup(*[Circle(radius=0.07, color=BLUE, stroke_width=3).set_fill(BG, opacity=1)
                              .move_to(ax.c2p(s, s * math.pi / 2)) for s in (-1, 1)])
        edges = VGroup(*[DashedLine(ax.c2p(-1.3, s * math.pi / 2), ax.c2p(s, s * math.pi / 2),
                                   color=MUTED, stroke_width=1.5) for s in (-1, 1)])
        edge_labels = VGroup(*[tex(prefix + r"\frac\pi2", 28, MUTED)
                                 .next_to(ax.c2p(-1.3, s * math.pi / 2), LEFT, buff=0.15)
                               for s, prefix in ((-1, "-"), (1, ""))])
        self.until_phrase("մինուս պի երկրորդից մինչև պի երկրորդ բաց միջակայքը")
        self.play(FadeIn(interval), FadeIn(endpoints), Create(edges), FadeIn(edge_labels), run_time=0.9)
        sine_derivative = self.bottom(tex(r"(\sin y)'=\cos y", 40, BLUE), -1.8)
        self.until_phrase("Սինուսի ածանցյալը կոսինուսն է")
        self.play(FadeIn(sine_derivative), run_time=0.7)
        first = self.bottom(tex(r"y'_x=\frac1{x'_y}=\frac1{\cos y}", 44, BLUE), -3)
        self.until_phrase("հակադարձի ածանցյալը մեկ բաժանած կոսինուս իգրեկ է")
        self.play(FadeIn(first), run_time=0.8)
        self.finish_beat()

        self.beat("arcsin_root")
        positive = self.panel(tex(r"\cos y>0", 40, ORANGE), 0.8)
        self.until_phrase("Ընտրված միջակայքում կոսինուսը դրական է")
        self.replace_view(ax, deco, curve, endpoints, edges, edge_labels, name, interval, positive)
        self.play(Circumscribe(interval, color=ORANGE), run_time=0.9)
        root = self.bottom(MathTex(r"\cos y=", r"+\sqrt{1-\sin^2 y}", font_size=44, color=BLUE), -1.65)
        root[1].set_color(ORANGE)
        self.until_phrase("կոսինուս իգրեկը փոխարինում ենք")
        self.play(FadeIn(root[0]), run_time=0.6)
        self.until_phrase("դրական քառակուսի արմատով")
        self.play(FadeIn(root[1]), run_time=0.7)
        self.play(Wiggle(root[1], scale_value=1.07), run_time=0.8)
        relation = self.panel(tex(r"\sin y=x", 36, BLUE), -0.5)
        self.until_phrase("Քանի որ սինուս իգրեկն իքսն է")
        self.play(FadeOut(interval), FadeIn(relation), run_time=0.7)
        answer = self.bottom(tex(r"(\arcsin x)'=\frac1{\sqrt{1-x^2}}", 44, BLUE), -2.75)
        self.until_phrase("ստանում ենք մեկ բաժանած մեկ հանած իքս քառակուսու արմատ")
        self.play(FadeIn(answer), run_time=0.8)
        domain = self.bottom(tex(r"-1<x<1", 36, BLUE), -3.55)
        self.until_phrase("մինուս մեկից մինչև մեկ բաց միջակայքում")
        self.play(FadeIn(domain), Circumscribe(answer, color=BLUE), run_time=0.9)
        self.finish_beat()

    def arctangent(self):
        self.beat("arctan")
        ax, deco = self.axes((-3, 3), (-1.7, 1.7), unit=0.9, center=(-3.6, 0.7, 0))
        curve = ax.plot(np.arctan, x_range=[-3, 3], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"y=\operatorname{arctg}x", 42, BLUE), 2.05)
        self.until_phrase("Երկրորդ օրինակն արկտանգենսն է")
        self.replace_view(ax, deco, curve, name)
        reverse = self.panel(tex(r"x=\operatorname{tg}y", 40, BLUE), 0.8)
        derivative = self.bottom(tex(r"y'_x=\frac1{x'_y}=\cos^2 y", 44, BLUE), -1.65)
        self.until_phrase("Իքս հավասար տանգենս իգրեկ կապից")
        self.play(FadeIn(reverse), run_time=0.7)
        self.until_phrase("ածանցյալը կոսինուս քառակուսի իգրեկ է")
        self.play(FadeIn(derivative), run_time=0.8)
        identity = self.bottom(tex(r"\cos^2 y=\frac1{1+\operatorname{tg}^2y}", 42, BLUE), -1.65)
        self.until_phrase("Դա մեկ բաժանած մեկ գումարած տանգենս քառակուսի իգրեկն է")
        self.play(FadeOut(derivative), FadeIn(identity), run_time=0.8)
        answer = self.panel(tex(r"(\operatorname{arctg}x)'=\frac1{1+x^2}", 40, BLUE), -0.6)
        self.until_phrase("այսինքն՝ մեկ բաժանած մեկ գումարած իքս քառակուսի")
        self.play(FadeIn(answer), run_time=0.8)
        self.play(Wiggle(answer, scale_value=1.07), run_time=0.9)
        branch = self.bottom(tex(r"x\in\mathbb R,\qquad-\frac\pi2<y<\frac\pi2", 36, BLUE), -3)
        self.until_phrase("Այստեղ իքսը ցանկացած իրական թիվ է")
        self.play(FadeIn(branch), run_time=0.7)
        self.until_phrase("իգրեկի ճյուղը նույն բաց միջակայքն է")
        self.play(Circumscribe(branch, color=BLUE), run_time=0.9)
        self.finish_beat()

    def closing_card(self):
        self.beat("closing")
        row1 = VGroup(label("Բարդ ֆունկցիան՝", 28, BLUE),
                      tex(r"F'=f'(\varphi)\varphi'", 42, BLUE)).arrange(RIGHT, buff=0.35)
        row2 = VGroup(label("Շոշափողը՝", 28, ORANGE),
                      tex(r"y=f(x_0)+f'(x_0)(x-x_0)", 40, ORANGE)).arrange(RIGHT, buff=0.35)
        row3 = VGroup(label("Հակադարձը՝", 28, BLUE),
                      tex(r"g'(y_0)=\frac1{f'(x_0)}", 42, BLUE)).arrange(RIGHT, buff=0.35)
        condition = tex(r"f'(x_0)\in\mathbb R\setminus\{0\}", 34, BLUE)
        source = label(SOURCE, 22, MUTED)
        body = fit(VGroup(row1, row2, row3, condition, source).arrange(DOWN, buff=0.48), 11.7).move_to([0, -0.3, 0])
        frame = RoundedRectangle(width=body.width + 0.65, height=body.height + 0.65,
                                 corner_radius=0.15, stroke_color=MUTED, stroke_width=2).move_to(body)
        self.until_phrase("Ամփոփենք")
        self.replace_view(frame, source)
        self.until_phrase("Բարդ ֆունկցիայի համար")
        self.play(FadeIn(row1), run_time=0.7)
        self.until_phrase("արտաքինի ածանցյալը բազմապատկում ենք ներքինի ածանցյալով")
        self.play(Wiggle(row1[1], scale_value=1.08), run_time=1)
        self.until_phrase("Շոշափողը հատողի սահմանային դիրքն է")
        self.play(FadeIn(row2), run_time=0.7)
        self.until_phrase("վերջավոր ածանցյալը՝ նրա անկյունային գործակիցը")
        self.play(Circumscribe(row2[1], color=ORANGE), run_time=1)
        self.until_phrase("Հակադարձ ֆունկցիայի ածանցյալը")
        self.play(FadeIn(row3), run_time=0.7)
        self.until_phrase("երբ վերջինս վերջավոր է և զրո չէ")
        self.play(FadeIn(condition), Circumscribe(row3[1], color=BLUE), run_time=1)
        self.finish_beat()
