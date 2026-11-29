"""Narrated differential and higher-order derivatives (Musoyan, part 1, 4.2.1-4.2.2, 4.3.1-4.3.3; PDF pp. 103-108).

Differentiability (formula 2.1: linear principal part plus a faster-shrinking remainder) and equivalence with
having a finite derivative, with |x| at 0 failing for every candidate slope; the differential df(x_0) = f'(x_0)dx
and its geometric meaning on x^2 at x_0 = 1 (the tangent's ordinate increment df vs Delta f, and their difference
shrinking faster than dx); the four differential rules (proof of rule 3) and a remark connecting the chain rule
of 4.1.5 to first-differential form invariance; higher-order derivatives with the book's six examples and the
induction proof of (arctg x)^(n), linearity (3.1), Leibniz's formula (3.2) with its induction proof and a concrete
application on x^2 e^x, and higher-order differentials d^n y = f^(n)(x) dx^n with constant dx and dx^2 vs d(x^2).

Steps (from animations/, after narration review):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/differential.hy.json \
        media/narration/differential/
    uv run python tools/soften_breaths.py media/narration/differential/
    uv run python tools/level_narration.py media/narration/differential/
    uv run python tools/render_check.py scenes/differential_narrated.py DifferentialNarrated
    uv run python tools/render_check.py scenes/differential_narrated.py DifferentialNarrated --quality m --strict
Eighteen Armenian beats, about 7.2 minutes at 700 characters/minute; actual duration follows the future clips.
Authoring checks require neither synthesis nor rendering. Every phrase anchor is a direct string literal.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circumscribe, Create, DashedLine, Dot, DoubleArrow, FadeIn, FadeOut,
    GrowArrow, GrowFromCenter, Indicate, Line, MathTex, Rectangle, RoundedRectangle, SurroundingRectangle,
    Transform, ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import SequenceLimitNarrated, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 4.2.1-4.2.2, 4.3.1-4.3.3"
PANEL_X = 4.90
X0 = 1.0


def square(x):
    return np.asarray(x) ** 2


def quantise(value, step=0.05):
    """Bound the number of LaTeX strings compiled by animated readouts."""
    return round(value / step) * step


def clipped_line(ax, slope, x0, y0, xr, yr, color=ORANGE, width=4):
    """Clip a straight line in data coordinates so it stays inside the axes rectangle."""
    lo, hi = xr[0], xr[1]
    if abs(slope) > 1e-12:
        y_hits = sorted((x0 + (yr[0] - y0) / slope, x0 + (yr[1] - y0) / slope))
        lo, hi = max(lo, y_hits[0]), min(hi, y_hits[1])
    return Line(ax.c2p(lo, y0 + slope * (lo - x0)), ax.c2p(hi, y0 + slope * (hi - x0)),
                color=color, stroke_width=width)


def vert_segment(p0, p1, color, width=4.5):
    """Vertical measuring segment: a double arrow when tall enough, otherwise a capped bar so tips never flip."""
    dy = abs(p1[1] - p0[1])
    if dy >= 0.36:
        return DoubleArrow(p0, p1, buff=0, color=color, stroke_width=width,
                           max_tip_length_to_length_ratio=0.18)
    cap = 0.06
    bar = Line(p0, p1, color=color, stroke_width=max(width, 5.0))
    c0 = Line(p0 + LEFT * cap, p0 + RIGHT * cap, color=color, stroke_width=3.5)
    c1 = Line(p1 + LEFT * cap, p1 + RIGHT * cap, color=color, stroke_width=3.5)
    return VGroup(bar, c0, c1)


class DifferentialNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "differential"

    # Plot spans x=-5.50..1.70, y=-0.78..2.58; right panel sits at x=3.25..6.55; bottom equations y=-1.55..-3.35.
    def axes(self, xr, yr, xticks=(), yticks=(), x_name="x", tick_on_zero=False):
        ax = Axes(x_range=xr, y_range=yr, x_length=7.2, y_length=3.35, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.9, 0.9, 0])
        deco = VGroup(tex(x_name, 28, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.14))
        y_anchor = 0 if tick_on_zero else yr[0]
        for value, text in xticks:
            if text:
                deco.add(tex(text, 26, MUTED).next_to(ax.c2p(value, y_anchor), DOWN, buff=0.14))
        for value, text in yticks:
            if text:
                deco.add(tex(text, 26, MUTED).next_to(ax.c2p(xr[0], value), LEFT, buff=0.15))
        return ax, deco

    def panel(self, mob, y, width=3.3):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def bottom(self, mob, y=-1.9, width=12.4):
        return fit(mob, width).move_to([0, y, 0])

    def replace_view(self, *new):
        """Cross-fade out everything except title and reused mobjects in one play so no empty frame appears."""
        keep = set(new) | {self.head}
        old = [m for m in self.mobjects if m not in keep]
        added = [m for m in new if m not in self.mobjects]
        if old or added:
            self.play(*[FadeOut(m) for m in old], *[FadeIn(m) for m in added], run_time=0.75)

    def active(self, piece, gloss, frame=None, link=None, color=INK):
        """Show a formula clause, move the highlight frame onto it, put a gloss below, and light its plot link."""
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.17)
        box = SurroundingRectangle(piece, color=color, buff=0.10, stroke_width=3)
        anims = [FadeIn(piece), FadeIn(word), Create(box) if frame is None else Transform(frame, box)]
        if link is not None:
            anims.append(Circumscribe(link, color=color, buff=0.06, stroke_width=4))
        self.play(*anims, run_time=0.75)
        return box if frame is None else frame, word

    def halo(self, mob, color=RED):
        return mob.copy().set_stroke(color, width=20, opacity=0.30)

    def construct(self):
        self.head = title("Դիֆերենցիալը և բարձր կարգի ածանցյալները")
        self.add(self.head)
        steps = (
            self.hook,
            self.differentiable_def,
            self.equivalence,
            self.differential_def,
            self.geometric_meaning,
            self.diff_rules,
            self.invariance,
            self.higher_deriv_def,
            self.examples_power_exp_log,
            self.examples_trig,
            self.arctan_base_step,
            self.arctan_finish,
            self.leibniz_statement,
            self.leibniz_proof,
            self.leibniz_example,
            self.higher_diff_def,
            self.higher_diff_n,
            self.closing,
        )
        for index, step in enumerate(steps):
            step()
            if index == len(steps) - 1:
                self.wait(3)

    # ---- Beat 1: hook (x^2 at x0 = 1)
    def hook(self):
        self.beat("hook")
        xr, yr = (-0.2, 2.05, 0.5), (-0.35, 3.65, 1)
        ax, deco = self.axes(xr, yr, ((0, "0"), (1, "x_0=1"), (1.5, "1{,}5")),
                             ((1, "1"), (2, "2"), (3, "3")), tick_on_zero=True)
        recall = self.panel(VGroup(label("Աճի բանաձև (4.1.3)", 22, MUTED),
                                   tex(r"\Delta f=f'(x_0)\Delta x+\alpha\Delta x", 30, INK)).arrange(DOWN, buff=0.14), 2.15)
        self.play(Create(ax), FadeIn(deco), FadeIn(recall), run_time=0.9)

        curve = ax.plot(square, x_range=[xr[0], 1.90], color=BLUE, stroke_width=4)
        f_name = self.panel(tex(r"f(x)=x^2", 36, BLUE), 1.05)
        self.until_phrase("Վերցնենք իքս քառակուսին")
        self.play(Create(curve), FadeIn(f_name), run_time=1.0)

        m0 = Dot(ax.c2p(1, 1), radius=0.075, color=BLUE)
        m0_lab = tex("M_0", 28, BLUE).next_to(m0, UP + LEFT, buff=0.12)
        guide_x0 = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1), color=MUTED, stroke_width=1.5)
        self.until_phrase("իքս զրո հավասար մեկ կետը")
        self.play(FadeIn(m0), FadeIn(m0_lab), Create(guide_x0), run_time=0.6)

        h = 0.5
        x1 = 1 + h
        m1 = Dot(ax.c2p(x1, square(x1)), radius=0.075, color=BLUE)
        m1_lab = tex("M", 28, BLUE).next_to(m1, UP + LEFT, buff=0.12)
        base_h = DashedLine(ax.c2p(1, 1), ax.c2p(x1 + 0.16, 1), color=MUTED, stroke_width=1.5)
        guide_x1 = DashedLine(ax.c2p(x1, 0), ax.c2p(x1, square(x1)), color=MUTED, stroke_width=1.5)
        dx_arr = Arrow(ax.c2p(1, 1), ax.c2p(x1, 1), buff=0, color=BLUE, stroke_width=4,
                       max_tip_length_to_length_ratio=0.18)
        dx_lab = tex(r"\Delta x", 28, BLUE).next_to(dx_arr, DOWN, buff=0.12)
        df_seg = vert_segment(ax.c2p(x1 + 0.16, 1), ax.c2p(x1 + 0.16, square(x1)), BLUE)
        df_lab = tex(r"\Delta f", 28, BLUE).next_to(df_seg, RIGHT, buff=0.10)
        top_cap = DashedLine(ax.c2p(x1, square(x1)), ax.c2p(x1 + 0.16, square(x1)), color=MUTED, stroke_width=1.5)
        self.until_phrase("Աճը տրոհվում է")
        self.play(FadeIn(m1), FadeIn(m1_lab), Create(base_h), Create(guide_x1), Create(top_cap),
                  GrowArrow(dx_arr), FadeIn(dx_lab), FadeIn(df_seg), FadeIn(df_lab), run_time=0.9)

        tangent = clipped_line(ax, 2.0, 1.0, 1.0, xr, yr, ORANGE, 3.5)
        lin_seg = vert_segment(ax.c2p(x1, 1), ax.c2p(x1, 2.0), ORANGE)
        eq_parts = MathTex(r"\Delta f=", r"2\Delta x", r"+", r"(\Delta x)^2", font_size=40, color=INK)
        eq_parts[0].set_color(BLUE)
        eq_parts[1].set_color(ORANGE)
        eq_parts[3].set_color(RED)
        self.bottom(eq_parts, -1.85)
        self.until_phrase("գծային երկու դելտա իքս մասի")
        self.play(Create(tangent), FadeIn(lin_seg), FadeIn(eq_parts[:2]), run_time=0.9)

        rem_seg = vert_segment(ax.c2p(x1, 2.0), ax.c2p(x1, square(x1)), RED)
        self.until_phrase("դելտա իքս քառակուսու")
        self.play(FadeIn(rem_seg), FadeIn(eq_parts[2:]), run_time=0.7)
        self.play(Circumscribe(rem_seg, color=RED), Circumscribe(eq_parts[3], color=RED), run_time=0.9)

        self.until_phrase("Ի՞նչ է գծային մասը երկրաչափորեն")
        self.play(Wiggle(eq_parts[1], scale_value=1.12), Circumscribe(lin_seg, color=ORANGE), run_time=0.9)
        self.finish_beat()
        self.hook_plot = (ax, deco, curve, m0, m0_lab, guide_x0, m1, m1_lab, base_h, guide_x1,
                          top_cap, dx_arr, dx_lab, tangent, lin_seg, rem_seg, df_seg, df_lab)

    # ---- Beat 2: definition of differentiability (4.2.1, formula 2.1)
    def differentiable_def(self):
        self.beat("differentiable_def")
        (ax, deco, curve, m0, m0_lab, guide_x0, m1, m1_lab, base_h, guide_x1,
         top_cap, dx_arr, dx_lab, tangent, lin_seg, rem_seg, df_seg, df_lab) = self.hook_plot
        badge = self.panel(label("Սահմանում (4.2.1)", 26, ORANGE), 2.15)
        domain = self.panel(tex(r"f:X\to\mathbb R,\quad x_0\in X", 32, BLUE), 1.30)
        self.until_phrase("Չորս կետ երկու կետ մեկ")
        self.replace_view(*self.hook_plot, badge, domain)
        self.until_phrase("որոշված է իքս միջակայքում")
        self.play(Circumscribe(domain, color=BLUE), run_time=0.8)

        eq = MathTex(r"f(x_0+\Delta x)-f(x_0)", r"=", r"A\Delta x", r"+", r"\alpha\Delta x",
                     font_size=39, color=INK)
        eq[0].set_color(BLUE)
        eq[2].set_color(ORANGE)
        eq[4].set_color(RED)
        tag = tex("(2.1)", 32, MUTED)
        row = self.bottom(VGroup(eq, tag).arrange(RIGHT, buff=0.45), -1.75)

        self.until_phrase("եթե աճը գրվում է")
        frame, gloss = self.active(eq[0], "ֆունկցիայի աճ", link=df_seg, color=BLUE)
        self.until_phrase("ա անգամ դելտա իքս")
        self.play(FadeIn(eq[1]), FadeOut(gloss), run_time=0.35)
        frame, gloss = self.active(eq[2], "գծային մաս", frame, lin_seg, ORANGE)
        self.until_phrase("գումարած ալֆա անգամ դելտա իքս")
        self.play(FadeIn(eq[3]), FadeOut(gloss), run_time=0.35)
        frame, gloss = self.active(eq[4], "մնացորդ", frame, rem_seg, RED)
        self.play(FadeIn(tag), run_time=0.4)

        indep = self.panel(VGroup(tex("A", 32, ORANGE), label("անկախ է", 22, MUTED),
                                  tex(r"\Delta x", 28, BLUE), label("-ից", 22, MUTED)).arrange(RIGHT, buff=0.10), 0.35)
        self.until_phrase("Ա թիվը կախված չէ դելտա իքսից")
        self.play(FadeIn(indep), Wiggle(indep[0], scale_value=1.15), run_time=0.8)

        small = self.bottom(tex(r"\alpha\to 0\quad(\Delta x\to 0)", 34, RED), -3.15)
        self.until_phrase("ալֆան ձգտում է զրոյի")
        self.play(FadeIn(small), Circumscribe(small, color=RED), run_time=0.8)
        self.finish_beat()

    # ---- Beat 3: equivalence with finite derivative + |x| at 0 counterexample
    def equivalence(self):
        self.beat("equivalence")
        fwd = VGroup(label("Հայտնի է (4.1.3)՝", 24, MUTED),
                     tex(r"f'(x_0)\in\mathbb R\ \Longrightarrow\ \Delta f=f'(x_0)\Delta x+\alpha\Delta x\quad(A=f'(x_0))",
                         36, BLUE)).arrange(RIGHT, buff=0.25)
        fit(fwd, 12.6).move_to([0, 2.20, 0])
        self.until_phrase("Նախորդ աճի բանաձևով")
        self.replace_view(fwd)

        conv_head = label("Հակառակը՝ ենթադրենք (2.1)-ը տեղի ունի", 24, MUTED).move_to([0, 1.05, 0])
        div_eq = tex(r"\frac{\Delta f}{\Delta x}=A+\alpha,\qquad\Delta x\ne 0", 40, INK).move_to([0, 0.15, 0])
        self.until_phrase("Հակառակը՝ բաժանենք դելտա իքսի")
        self.play(FadeIn(conv_head), FadeIn(div_eq), run_time=0.75)

        lim_eq = tex(r"\Delta x\to 0\ \Longrightarrow\ \alpha\to 0\ \Longrightarrow\ f'(x_0)=A\in\mathbb R",
                     38, ORANGE).move_to([0, -1.05, 0])
        equiv_box = self.bottom(VGroup(label("Դիֆերենցելի է", 26, BLUE), tex(r"\Longleftrightarrow", 36, INK),
                                       tex(r"f'(x_0)=A\in\mathbb R", 38, ORANGE)).arrange(RIGHT, buff=0.3), -2.35)
        self.until_phrase("անցնենք սահմանի")
        self.play(FadeIn(lim_eq), FadeIn(equiv_box), run_time=0.85)
        self.play(Circumscribe(equiv_box, color=ORANGE), run_time=0.8)

        # Counterexample: f(x) = |x| at x0 = 0, candidate slope A fails for every A
        xr, yr = (-1.35, 1.35, 1), (-1.35, 1.35, 1)
        ax, deco = self.axes(xr, yr, ((-1, "-1"), (0, "0"), (1, "1")), ((-1, "-1"), (1, "1")), x_name=r"\Delta x")
        left_arm = Line(ax.c2p(-1.2, 1.2), ax.c2p(0, 0), color=BLUE, stroke_width=4.5)
        right_arm = Line(ax.c2p(0, 0), ax.c2p(1.2, 1.2), color=BLUE, stroke_width=4.5)
        ex_name = self.panel(tex(r"f(x)=|x|,\quad x_0=0", 34, BLUE), 2.15)
        self.until_phrase("Իսկ իքսի մոդուլը զրոյում")
        self.replace_view(ax, deco, left_arm, right_arm, ex_name)

        a_tr = ValueTracker(0.0)
        cand_line = always_redraw(lambda: clipped_line(ax, a_tr.get_value(), 0, 0, (-1.2, 1.2), yr, ORANGE, 3.5))
        cand_panel = always_redraw(lambda: self.panel(VGroup(
            tex(rf"A={dec(quantise(a_tr.get_value(), 0.25))}", 34, ORANGE),
            tex(rf"\alpha_+=1-A={dec(1 - quantise(a_tr.get_value(), 0.25))}", 30,
                ORANGE if abs(1 - quantise(a_tr.get_value(), 0.25)) < 1e-6 else RED),
            tex(rf"\alpha_-=-1-A={dec(-1 - quantise(a_tr.get_value(), 0.25))}", 30,
                ORANGE if abs(-1 - quantise(a_tr.get_value(), 0.25)) < 1e-6 else RED),
        ).arrange(DOWN, buff=0.22), 0.70))

        def build_failures():
            a = a_tr.get_value()
            g = VGroup()
            if abs(1 - a) > 0.05:
                g.add(self.halo(right_arm, RED), right_arm.copy().set_stroke(RED, width=8))
                g.add(vert_segment(ax.c2p(0.9, 0.9 * a), ax.c2p(0.9, 0.9), RED, 4))
            if abs(-1 - a) > 0.05:
                g.add(self.halo(left_arm, RED), left_arm.copy().set_stroke(RED, width=8))
                g.add(vert_segment(ax.c2p(-0.9, -0.9 * a), ax.c2p(-0.9, 0.9), RED, 4))
            return g

        failures = always_redraw(build_failures)
        ask = self.bottom(VGroup(label("Թեկնածու", 24, ORANGE), tex(r"A\Delta x", 34, ORANGE),
                                 label("որևէ", 24, MUTED), tex("A", 34, ORANGE),
                                 label("համար՝", 24, MUTED), tex(r"\alpha\to 0\ ?", 34, RED)).arrange(RIGHT, buff=0.2), -1.85)
        self.until_phrase("կա՞ որևէ ա թիվ")
        self.play(FadeIn(cand_line), FadeIn(cand_panel), FadeIn(failures), FadeIn(ask), run_time=0.8)

        self.until_phrase("մոտարկի երկու կողմում էլ")
        self.play(a_tr.animate.set_value(1.0), run_time=0.7)
        self.play(a_tr.animate.set_value(-1.0), run_time=0.75)
        self.play(a_tr.animate.set_value(0.0), run_time=0.6)

        verdict = self.bottom(VGroup(tex(r"\max(|1-A|,|-1-A|)\ge 1\quad\Rightarrow\quad", 32, RED),
                                     label("ածանցյալ գոյություն չունի", 26, RED)).arrange(RIGHT, buff=0.25), -2.95)
        self.until_phrase("Ոչ մի թեկնածու")
        self.play(FadeIn(verdict), run_time=0.7)
        self.play(Circumscribe(verdict, color=RED), run_time=0.8)
        self.finish_beat()

    # ---- Beat 4: principal part and definition of the differential
    def differential_def(self):
        self.beat("differential_def")
        eq = MathTex(r"\Delta f=", r"A\Delta x", r"+", r"\alpha\Delta x", font_size=44, color=INK).move_to([0, 2.30, 0])
        eq[0].set_color(BLUE)
        eq[1].set_color(ORANGE)
        eq[3].set_color(RED)
        p_label = VGroup(label("Աճի գլխավոր մաս՝", 26, ORANGE), tex(r"A\Delta x", 36, ORANGE)).arrange(RIGHT, buff=0.2)
        p_label.move_to([0, 1.35, 0])
        self.until_phrase("Ա անգամ դելտա իքսը կոչվում է աճի գլխավոր մաս")
        self.replace_view(eq, p_label)
        self.play(Circumscribe(eq[1], color=ORANGE), run_time=0.7)

        ratio = tex(r"A\ne 0:\quad\frac{\alpha\Delta x}{A\Delta x}=\frac{\alpha}{A}\longrightarrow 0\quad(\Delta x\to 0)",
                    36, RED).move_to([0, 0.35, 0])
        num_cmp = self.bottom(VGroup(
            tex(r"x^2,\ x_0=1:\quad\Delta x=0{,}5\to 0{,}1\quad\Longrightarrow\quad", 32, MUTED),
            tex(r"A\Delta x:\ 1{,}00\to 0{,}20", 33, ORANGE),
            tex(r"\quad|\quad", 32, MUTED),
            tex(r"\alpha\Delta x:\ 0{,}25\to 0{,}01", 33, RED),
        ).arrange(RIGHT, buff=0.14), -0.45)
        self.until_phrase("զրոյի է ձգտում ավելի դանդաղ")
        self.play(FadeIn(ratio), FadeIn(num_cmp), run_time=0.9)

        diff_def = self.bottom(VGroup(label("Դիֆերենցիալ՝", 26, ORANGE),
                                      tex(r"df(x_0)=dy(x_0)=A\Delta x=f'(x_0)\Delta x", 38, ORANGE)).arrange(RIGHT, buff=0.25), -1.45)
        self.until_phrase("կոչվում է դիֆերենցիալ իքս զրո կետում")
        self.play(FadeIn(diff_def), run_time=0.8)

        dx_def = tex(r"f(x)=x\ \Longrightarrow\ dx=1\cdot\Delta x=\Delta x", 36, BLUE).move_to([0, -2.35, 0])
        self.until_phrase("Իքս ֆունկցիայի համար դե իքսը հավասար է դելտա իքսի")
        self.play(FadeIn(dx_def), run_time=0.75)

        final = tex(r"df(x_0)=f'(x_0)\,dx", 46, ORANGE).move_to([0, -3.20, 0])
        self.until_phrase("դե էֆ-ը գրվում է էֆ շտրիխ անգամ դե իքս")
        self.play(FadeIn(final), run_time=0.7)
        self.play(Circumscribe(final, color=ORANGE), Wiggle(final, scale_value=1.08), run_time=0.9)
        self.finish_beat()

    # ---- Beat 5: geometric meaning (book diagram animated as dx shrinks)
    def geometric_meaning(self):
        self.beat("geometric_meaning")
        xr, yr = (-0.2, 2.05, 0.5), (-0.35, 3.65, 1)
        ax, deco = self.axes(xr, yr, ((0, "0"), (1, "x_0")), ((1, "y_0"), (2, "2"), (3, "3")), tick_on_zero=True)
        curve = ax.plot(square, x_range=[xr[0], 1.90], color=BLUE, stroke_width=4)
        m0 = Dot(ax.c2p(1, 1), radius=0.075, color=BLUE)
        m0_lab = tex("M_0(x_0,y_0)", 26, BLUE).next_to(m0, UP + LEFT, buff=0.14)
        gx0 = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1), color=MUTED, stroke_width=1.5)
        gy0 = DashedLine(ax.c2p(xr[0], 1), ax.c2p(1, 1), color=MUTED, stroke_width=1.5)
        self.until_phrase("Երկրաչափական իմաստը")
        self.replace_view(ax, deco, curve, m0, m0_lab, gx0, gy0)

        tangent = clipped_line(ax, 2.0, 1.0, 1.0, xr, yr, ORANGE, 4)
        tan_eq = self.panel(tex(r"y-y_0=f'(x_0)(x-x_0)", 32, ORANGE), 2.25)
        self.until_phrase("Գրաֆիկի էմ զրո կետում տանենք շոշափողը")
        self.play(Create(tangent), FadeIn(tan_eq), run_time=0.9)

        h = ValueTracker(0.65)
        dx_arrow = always_redraw(lambda: Arrow(ax.c2p(1, 1), ax.c2p(1 + h.get_value(), 1), buff=0, color=BLUE,
                                               stroke_width=4, max_tip_length_to_length_ratio=0.18))
        dx_lab = always_redraw(lambda: tex("dx", 26, BLUE).next_to(dx_arrow, DOWN, buff=0.10))
        x_tick = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(1 + h.get_value(), 0), ax.c2p(1 + h.get_value(), square(1 + h.get_value())),
                       color=MUTED, stroke_width=1.5),
            tex("x", 26, MUTED).next_to(ax.c2p(1 + h.get_value(), 0), DOWN, buff=0.14),
            Dot(ax.c2p(1 + h.get_value(), square(1 + h.get_value())), radius=0.07, color=BLUE),
        ))
        df_full = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(1 + h.get_value(), 1), ax.c2p(1 + h.get_value() + 0.16, 1),
                       color=MUTED, stroke_width=1.5),
            DashedLine(ax.c2p(1 + h.get_value(), square(1 + h.get_value())),
                       ax.c2p(1 + h.get_value() + 0.16, square(1 + h.get_value())), color=MUTED, stroke_width=1.5),
            vert_segment(ax.c2p(1 + h.get_value() + 0.16, 1),
                         ax.c2p(1 + h.get_value() + 0.16, square(1 + h.get_value())), BLUE),
            tex(r"\Delta f", 26, BLUE).next_to(ax.c2p(1 + h.get_value() + 0.16,
                                                      1 + 0.5 * (square(1 + h.get_value()) - 1)), RIGHT, buff=0.08),
        ))
        bottom_eq = MathTex(r"\Delta f", r"=", r"df(x_0)", r"+", r"\alpha\Delta x", font_size=40, color=INK)
        bottom_eq[0].set_color(BLUE)
        bottom_eq[2].set_color(ORANGE)
        bottom_eq[4].set_color(RED)
        self.bottom(bottom_eq, -1.85)
        self.until_phrase("կապույտ հատվածը ֆունկցիայի աճն է")
        self.play(FadeIn(dx_arrow), FadeIn(dx_lab), FadeIn(x_tick), FadeIn(df_full), FadeIn(bottom_eq[0]), run_time=0.9)

        tan_seg = always_redraw(lambda: VGroup(
            vert_segment(ax.c2p(1 + h.get_value(), 1), ax.c2p(1 + h.get_value(), 1 + 2 * h.get_value()), ORANGE),
            tex("df", 26, ORANGE).next_to(ax.c2p(1 + h.get_value(), 1 + h.get_value()), LEFT, buff=0.08)
            if h.get_value() >= 0.25 else VGroup(),
        ))
        self.until_phrase("նարնջագույնը՝ շոշափողի օրդինատի աճը")
        self.play(FadeIn(tan_seg), FadeIn(bottom_eq[1:3]), run_time=0.8)

        rem_seg = always_redraw(lambda: VGroup(
            vert_segment(ax.c2p(1 + h.get_value(), 1 + 2 * h.get_value()),
                         ax.c2p(1 + h.get_value(), square(1 + h.get_value())), RED),
            tex(r"\alpha\Delta x", 24, RED).next_to(
                ax.c2p(1 + h.get_value(), 1 + 2 * h.get_value() + 0.5 * h.get_value() ** 2), LEFT, buff=0.08)
            if h.get_value() >= 0.35 else VGroup(),
        ))

        def read_numbers():
            hq = quantise(h.get_value(), 0.05)
            df_v = (1 + hq) ** 2 - 1
            tan_v = 2 * hq
            err_v = df_v - tan_v
            ratio_v = err_v / hq if hq > 0 else 0.0
            return self.panel(VGroup(
                tex(rf"dx={dec(hq)}", 30, BLUE),
                tex(rf"\Delta f={dec(df_v)}", 30, BLUE),
                tex(rf"df={dec(tan_v)}", 30, ORANGE),
                tex(rf"\alpha\Delta x={dec(err_v)}", 30, RED),
                tex(rf"\frac{{\Delta f-df}}{{dx}}={dec(ratio_v)}", 30, RED),
            ).arrange(DOWN, buff=0.14, aligned_edge=LEFT), 0.35)

        readout = always_redraw(read_numbers)
        note = self.bottom(tex(r"\frac{\Delta f-df}{dx}=\alpha\longrightarrow 0", 36, RED), -2.95)
        self.play(FadeIn(rem_seg), FadeIn(bottom_eq[3:]), FadeIn(readout), FadeIn(note), run_time=0.7)

        self.until_phrase("Փոքրացնենք դե իքսը")
        self.play(h.animate.set_value(0.40), run_time=1.2)
        self.until_phrase("կարմիր տարբերությունը")
        self.play(h.animate.set_value(0.10), run_time=1.6)
        self.until_phrase("փոքրանում է դե իքսից էլ արագ")
        self.play(Circumscribe(note, color=RED), run_time=0.9)
        self.finish_beat()

    # ---- Beat 6: rules for differentials (4.2.2)
    def diff_rules(self):
        self.beat("diff_rules")
        given = VGroup(label("Եթե u-ն և v-ն դիֆերենցելի են՝", 25, MUTED),
                       tex(r"u'(x_0),\ v'(x_0)\in\mathbb R", 34, BLUE)).arrange(RIGHT, buff=0.25).move_to([0, 2.50, 0])
        self.until_phrase("Դիֆերենցման կանոնները")
        self.replace_view(given)

        r1 = tex(r"1^0.\ d(cu)=c\,du", 38, BLUE)
        r2 = tex(r"2^0.\ d(u\pm v)=du\pm dv", 38, BLUE)
        r3 = tex(r"3^0.\ d(uv)=v\,du+u\,dv", 38, ORANGE)
        r4 = tex(r"4^0.\ d\!\left(\frac{u}{v}\right)=\frac{v\,du-u\,dv}{v^2}\quad(v\ne 0)", 36, BLUE)
        rules = VGroup(r1, r2, r3, r4).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, 0.70, 0])

        self.until_phrase("ցե ու-ն")
        self.play(FadeIn(r1), run_time=0.6)
        self.until_phrase("ու գումարած կամ հանած վե-ն")
        self.play(FadeIn(r2), run_time=0.6)
        self.until_phrase("արտադրյալն ու քանորդը")
        self.play(FadeIn(r3), FadeIn(r4), run_time=0.8)

        proof_head = tex(r"(uv)'=v\,u'+u\,v'\qquad(4.1.4)", 36, BLUE).move_to([0, -1.35, 0])
        self.until_phrase("Երրորդի համար")
        self.play(Circumscribe(r3, color=ORANGE), FadeIn(proof_head), run_time=0.85)

        mult = MathTex(r"d(uv)=(uv)'\,dx=", r"v\,u'\,dx+u\,v'\,dx", font_size=38, color=INK).move_to([0, -2.25, 0])
        self.until_phrase("բազմապատկենք դե իքսով")
        self.play(FadeIn(mult), run_time=0.8)

        done = tex(r"=v\,du+u\,dv", 42, ORANGE).move_to([0, -3.15, 0])
        self.until_phrase("ստանանք վե դե ու գումարած ու դե վե")
        self.play(FadeIn(done), run_time=0.7)
        self.play(Wiggle(done, scale_value=1.10), run_time=0.8)
        self.finish_beat()

    # ---- Beat 7: invariance of the form of the first differential (remark linking 4.1.5)
    def invariance(self):
        self.beat("invariance")
        head_note = label("Դիտողություն՝ առաջին դիֆերենցիալի ձևի ինվարիանտությունը", 27, ORANGE).move_to([0, 2.50, 0])
        x_m, t_m, y_m = tex("x", 42, BLUE), tex(r"t=\varphi(x)", 42, BLUE), tex(r"y=f(t)", 42, ORANGE)
        a1, a2 = Arrow(LEFT, RIGHT, buff=0, color=BLUE, stroke_width=3.5), Arrow(LEFT, RIGHT, buff=0, color=ORANGE, stroke_width=3.5)
        chain_diag = fit(VGroup(x_m, a1, t_m, a2, y_m).arrange(RIGHT, buff=0.35), 11.0).move_to([0, 1.55, 0])
        self.until_phrase("Առաջին կարգի դիֆերենցիալի ձևի ինվարիանտությունը")
        self.replace_view(head_note, x_m)

        self.until_phrase("Եթե իգրեկն էֆ տե է")
        self.play(GrowArrow(a1), FadeIn(t_m), GrowArrow(a2), FadeIn(y_m), run_time=0.9)

        rule415 = tex(r"y'_x=f'(t)\varphi'(x)\qquad(4.1.5)", 40, BLUE).move_to([0, 0.35, 0])
        self.until_phrase("շղթայի կանոնով ածանցյալն արտադրյալն է")
        self.play(FadeIn(rule415), run_time=0.8)

        mult = MathTex(r"dy=y'_x\,dx=f'(t)\,", r"\varphi'(x)\,dx", font_size=42, color=INK).move_to([0, -0.75, 0])
        mult[1].set_color(ORANGE)
        self.until_phrase("Բազմապատկենք դե իքսով")
        self.play(FadeIn(mult), run_time=0.8)

        dt_eq = tex(r"dt=\varphi'(x)\,dx", 38, ORANGE).move_to([0, -1.75, 0])
        self.until_phrase("ֆի շտրիխ անգամ դե իքսը դե տե-ն է")
        self.play(FadeIn(dt_eq), Circumscribe(mult[1], color=ORANGE), run_time=0.85)

        same_form = VGroup(tex(r"dy=f'(t)\,dt", 46, ORANGE),
                           label("նույն տեսքն է", 24, MUTED)).arrange(RIGHT, buff=0.35).move_to([0, -2.85, 0])
        self.until_phrase("դե իգրեկը նորից էֆ շտրիխ տե անգամ դե տե է")
        self.play(FadeIn(same_form), run_time=0.75)
        self.play(Circumscribe(same_form[0], color=ORANGE), run_time=0.9)
        self.finish_beat()

    # ---- Beat 8: higher-order derivatives definition (4.3.1)
    def higher_deriv_def(self):
        self.beat("higher_deriv_def")
        sec = label("§3.1. Բարձր կարգի ածանցյալներ", 29, BLUE).move_to([0, 2.45, 0])
        first = tex(r"y=f(x),\quad\forall x\in X:\ f'(x)\in\mathbb R", 38, BLUE).move_to([0, 1.55, 0])
        self.until_phrase("բարձր կարգի ածանցյալներ")
        self.replace_view(sec, first)

        second_note = VGroup(label("Երկրորդ կարգ՝", 25, MUTED),
                             tex(r"(f')'(x_0)\ \longrightarrow\ y'',\ f''(x_0),\ \frac{d^2 f(x_0)}{dx^2},\ \frac{d^2 y}{dx^2}",
                                 38, ORANGE)).arrange(RIGHT, buff=0.25)
        fit(second_note, 12.6).move_to([0, 0.35, 0])
        self.until_phrase("էֆ շտրիխն իքս զրո կետում ունի ածանցյալ")
        self.play(FadeIn(second_note), run_time=0.9)
        self.play(Circumscribe(second_note[1], color=ORANGE), run_time=0.8)

        nbhd = self.bottom(VGroup(label("Շրջակայքում՝", 25, MUTED),
                                  tex(r"f^{(n-1)}(x)\in\mathbb R", 38, BLUE)).arrange(RIGHT, buff=0.25), -0.95)
        self.until_phrase("վերջավոր է կետի շրջակայքում")
        self.play(FadeIn(nbhd), run_time=0.8)

        nth = tex(r"f^{(n)}(x_0)=\bigl(f^{(n-1)}\bigr)'(x_0)", 46, BLUE).move_to([0, -2.35, 0])
        self.until_phrase("սահմանվում է էներորդ կարգի ածանցյալը")
        self.play(FadeIn(nth), run_time=0.8)
        self.play(Wiggle(nth, scale_value=1.08), run_time=0.8)
        self.finish_beat()

    # ---- Beat 9: examples 1^0, 2^0, 3^0 (power, exponential, logarithm)
    def examples_power_exp_log(self):
        self.beat("examples_power_exp_log")
        head_ex = label("Բարձր կարգի ածանցյալների օրինակներ (4.3.1)", 26, MUTED).move_to([0, 2.55, 0])
        self.until_phrase("Գրքի առաջին երեք օրինակները")
        self.replace_view(head_ex)

        ex1 = fit(tex(r"1^0.\ y=x^\alpha:\quad y'=\alpha x^{\alpha-1},\ y''=\alpha(\alpha-1)x^{\alpha-2},\ \dots,\ "
                      r"y^{(n)}=\alpha(\alpha-1)\cdots(\alpha-n+1)x^{\alpha-n}", 33, BLUE), 12.6).move_to([0, 1.35, 0])
        self.until_phrase("Աստիճանային ֆունկցիան")
        self.play(FadeIn(ex1), run_time=0.9)
        self.play(Circumscribe(ex1, color=BLUE), run_time=0.7)

        ex2 = fit(tex(r"2^0.\ y=a^x:\quad y'=a^x\ln a,\ y''=a^x\ln^2 a,\ \dots,\ "
                      r"y^{(n)}=a^x\ln^n a", 36, ORANGE), 12.6).move_to([0, -0.25, 0])
        self.until_phrase("Ա-ի իքս աստիճանը")
        self.play(FadeIn(ex2), run_time=0.9)
        self.play(Circumscribe(ex2, color=ORANGE), run_time=0.7)

        ex3 = fit(tex(r"3^0.\ y=\ln x:\quad y'=\frac{1}{x},\ y''=-\frac{1}{x^2},\ \dots,\ "
                      r"y^{(n)}=\frac{(-1)^{n-1}(n-1)!}{x^n}", 36, BLUE), 12.6).move_to([0, -2.05, 0])
        self.until_phrase("Բնական լոգարիթմից")
        self.play(FadeIn(ex3), run_time=0.9)
        self.play(Circumscribe(ex3, color=BLUE), run_time=0.8)
        self.finish_beat()

    # ---- Beat 10: examples 4^0, 5^0, 6^0 (sin, cos, arctan)
    def examples_trig(self):
        self.beat("examples_trig")
        xr, yr = (-0.2, 2 * math.pi + 0.2, math.pi / 2), (-1.35, 1.35, 1)
        ax, deco = self.axes(xr, yr, ((0, "0"), (math.pi, r"\pi"), (2 * math.pi, r"2\pi")),
                             ((-1, "-1"), (1, "1")), tick_on_zero=True)
        sin_c = ax.plot(np.sin, x_range=[0, 2 * math.pi], color=BLUE, stroke_width=4)
        cos_c = ax.plot(np.cos, x_range=[0, 2 * math.pi], color=ORANGE, stroke_width=4)
        shift_arr = Arrow(ax.c2p(math.pi / 2, 1.0), ax.c2p(0.0, 1.0), buff=0.05, color=ORANGE,
                          stroke_width=4, max_tip_length_to_length_ratio=0.16)
        shift_lab = tex(r"\frac{\pi}{2}", 26, ORANGE).next_to(shift_arr, UP, buff=0.08)
        ex4 = self.panel(tex(r"4^0.\ (\sin x)^{(n)}=\sin\!\left(x+n\frac{\pi}{2}\right)", 29, BLUE), 1.90)
        self.until_phrase("Սինուսն ածանցելիս")
        self.replace_view(ax, deco, sin_c)
        self.until_phrase("տեղաշարժվում է ձախ")
        self.play(Create(cos_c), GrowArrow(shift_arr), FadeIn(shift_lab), FadeIn(ex4), run_time=1.0)

        ex5 = self.panel(tex(r"5^0.\ (\cos x)^{(n)}=\cos\!\left(x+n\frac{\pi}{2}\right)", 29, BLUE), 0.45)
        self.until_phrase("Կոսինուսի համար")
        self.play(FadeIn(ex5), run_time=0.75)

        ex6 = self.bottom(tex(r"6^0.\ y=\operatorname{arctg}x\ \Longrightarrow\ "
                              r"y^{(n)}=(n-1)!\cos^n y\sin n\!\left(y+\frac{\pi}{2}\right)", 38, ORANGE), -2.25)
        self.until_phrase("Վեցերորդն արկտանգենսն է")
        self.play(FadeIn(ex6), run_time=0.9)
        self.play(Circumscribe(ex6, color=ORANGE), run_time=0.9)
        self.ex6_banner = ex6
        self.finish_beat()

    # ---- Beat 11: induction proof of 6^0 (base n=1 and differentiation step)
    def arctan_base_step(self):
        self.beat("arctan_base_step")
        target = tex(r"6^0.\ y^{(n)}=(n-1)!\cos^n y\sin n\!\left(y+\frac{\pi}{2}\right)", 36, ORANGE).move_to([0, 2.35, 0])
        self.until_phrase("Վեցերորդ բանաձևն ապացուցվում է ինդուկցիայով")
        self.replace_view(target)

        base1 = tex(r"n=1:\quad y'=\frac{1}{1+x^2}=\cos^2 y", 38, BLUE).move_to([0, 1.15, 0])
        self.until_phrase("Էն հավասար մեկում")
        self.play(FadeIn(base1), run_time=0.8)

        base2 = VGroup(tex(r"=\cos y\sin\!\left(y+\frac{\pi}{2}\right)", 38, ORANGE),
                       tex(r"\checkmark", 34, ORANGE)).arrange(RIGHT, buff=0.25).move_to([0, 0.20, 0])
        self.until_phrase("կոսինուս իգրեկ անգամ")
        self.play(FadeIn(base2), run_time=0.8)

        hyp = VGroup(label("Ենթադրենք n-ում՝", 23, MUTED),
                     tex(r"y^{(n)}=(n-1)!\cos^n y\sin n\!\left(y+\frac{\pi}{2}\right)", 34, BLUE)).arrange(RIGHT, buff=0.2)
        fit(hyp, 12.4).move_to([0, -0.95, 0])
        self.until_phrase("Ենթադրենք՝ ճիշտ է էն-ի համար")
        self.play(FadeIn(hyp), run_time=0.8)

        diff_step = MathTex(
            r"y^{(n+1)}=(n-1)!\Bigl[-n\cos^{n-1}y\sin y\sin n\!\left(y+\frac{\pi}{2}\right)"
            r"+\cos^n y\cdot n\cos n\!\left(y+\frac{\pi}{2}\right)\Bigr]",
            r"\,y'",
            font_size=33, color=INK,
        )
        diff_step[1].set_color(ORANGE)
        fit(diff_step, 12.6).move_to([0, -2.40, 0])
        self.until_phrase("ածանցենք ըստ իքսի")
        self.play(FadeIn(diff_step[0]), run_time=0.8)
        self.until_phrase("դուրս է գալիս իգրեկ շտրիխը")
        self.play(FadeIn(diff_step[1]), Wiggle(diff_step[1], scale_value=1.25), run_time=0.85)
        self.arctan_diff_step = diff_step
        self.finish_beat()

    # ---- Beat 12: finish induction proof of 6^0 + linearity (3.1)
    def arctan_finish(self):
        self.beat("arctan_finish")
        prev = self.arctan_diff_step.copy().scale(0.95).move_to([0, 2.25, 0])
        self.until_phrase("Տեղադրելով իգրեկ շտրիխը հավասար կոսինուս քառակուսի իգրեկ")
        self.replace_view(prev)

        factored = MathTex(
            r"=", r"n!\cos^{n+1}y",
            r"\Bigl[\cos y\cos n\!\left(y+\frac{\pi}{2}\right)-\sin y\sin n\!\left(y+\frac{\pi}{2}\right)\Bigr]",
            font_size=34, color=INK,
        )
        factored[1].set_color(ORANGE)
        fit(factored, 12.5).move_to([0, 0.90, 0])
        self.play(FadeIn(factored), Circumscribe(factored[1], color=ORANGE), run_time=0.9)

        cos_sum = tex(r"=n!\cos^{n+1}y\,\cos\!\left((n+1)y+n\frac{\pi}{2}\right)", 36, BLUE).move_to([0, -0.35, 0])
        self.until_phrase("գումարի կոսինուսը")
        self.play(FadeIn(cos_sum), run_time=0.8)

        final = VGroup(tex(r"=n!\cos^{n+1}y\sin(n+1)\!\left(y+\frac{\pi}{2}\right)", 38, ORANGE),
                       tex(r"\checkmark", 34, ORANGE)).arrange(RIGHT, buff=0.25).move_to([0, -1.55, 0])
        self.until_phrase("դառնում է սինուս")
        self.play(FadeIn(final), Circumscribe(final, color=ORANGE), run_time=0.9)

        lin31 = self.bottom(VGroup(
            tex(r"(cu)^{(n)}=c\,u^{(n)},\qquad (u\pm v)^{(n)}=u^{(n)}\pm v^{(n)}", 36, BLUE),
            tex("(3.1)", 32, MUTED),
        ).arrange(RIGHT, buff=0.4), -2.95)
        self.until_phrase("Երեք կետ մեկով գծային կանոնները")
        self.play(FadeIn(lin31), run_time=0.8)
        self.finish_beat()

    # ---- Beat 13: Leibniz formula (4.3.2, formula 3.2)
    def leibniz_statement(self):
        self.beat("leibniz_statement")
        sec = label("§3.2. Լայբնիցի բանաձևը", 29, ORANGE).move_to([0, 2.55, 0])
        d1 = tex(r"n=1:\quad (uv)'=u'v+uv'", 36, BLUE).move_to([0, 1.75, 0])
        self.until_phrase("Լայբնիցի բանաձևն է")
        self.replace_view(sec, d1)

        d2 = MathTex(r"n=2:\quad (uv)''=", r"1", r"u''v+", r"2", r"u'v'+", r"1", r"uv''", font_size=36, color=INK)
        for idx in (1, 3, 5):
            d2[idx].set_color(ORANGE)
        d2.move_to([0, 0.90, 0])
        self.until_phrase("Երկրորդ ածանցյալում")
        self.play(FadeIn(d2), run_time=0.8)

        d3 = MathTex(r"n=3:\quad (uv)'''=", r"1", r"u'''v+", r"3", r"u''v'+", r"3", r"u'v''+", r"1", r"uv'''",
                     font_size=35, color=INK)
        for idx in (1, 3, 5, 7):
            d3[idx].set_color(ORANGE)
        fit(d3, 12.2).move_to([0, 0.05, 0])
        self.until_phrase("երրորդում՝ մեկ, երեք, երեք, մեկ")
        self.play(FadeIn(d3), run_time=0.8)

        hyp = tex(r"u^{(n)},v^{(n)}\in\mathbb R", 34, BLUE)
        eq = MathTex(r"(uv)^{(n)}=", r"\sum_{k=0}^{n}", r"C_n^k", r"u^{(n-k)}v^{(k)}", font_size=40, color=INK)
        eq[2].set_color(ORANGE)
        eq[3].set_color(BLUE)
        tag = tex("(3.2)", 32, MUTED)
        rhs = VGroup(eq, tag).arrange(RIGHT, buff=0.3)
        self.bottom(VGroup(hyp, rhs).arrange(RIGHT, buff=0.75), -1.50)

        self.until_phrase("Եթե ու-ն և վե-ն ունեն էներորդ կարգի վերջավոր ածանցյալ")
        frame, gloss = self.active(hyp, "եթե", color=BLUE)
        self.until_phrase("տեղի ունի երեք կետ երկու բանաձևը")
        self.play(FadeOut(gloss), run_time=0.3)
        frame, gloss = self.active(eq, "ապա", frame, d3[1], ORANGE)
        self.play(FadeIn(tag), run_time=0.4)

        aux = self.bottom(tex(r"u^{(0)}=u,\quad v^{(0)}=v,\qquad C_n^k=\frac{n!}{k!(n-k)!}", 32, MUTED), -3.15)
        self.play(FadeIn(aux), run_time=0.7)
        self.leibniz_banner = VGroup(eq.copy(), tag.copy()).arrange(RIGHT, buff=0.35)
        self.finish_beat()

    # ---- Beat 14: induction proof of Leibniz's formula
    def leibniz_proof(self):
        self.beat("leibniz_proof")
        top_eq = self.leibniz_banner.move_to([0, 2.35, 0])
        self.until_phrase("Ապացուցենք ինդուկցիայով")
        self.replace_view(top_eq)

        base = VGroup(tex(r"n=1:\quad (uv)'=C_1^0 u'v+C_1^1 u v'", 35, BLUE),
                      tex(r"\checkmark", 32, ORANGE)).arrange(RIGHT, buff=0.25).move_to([0, 1.30, 0])
        self.until_phrase("Առաջին կարգում")
        self.play(FadeIn(base), run_time=0.75)

        diff_step = tex(r"(uv)^{(n+1)}=\sum_{k=0}^{n} C_n^k\bigl(u^{(n-k+1)}v^{(k)}+u^{(n-k)}v^{(k+1)}\bigr)",
                        35, INK).move_to([0, 0.20, 0])
        fit(diff_step, 12.4)
        self.until_phrase("Անցնելով էն գումարած մեկին")
        self.play(FadeIn(diff_step), run_time=0.85)

        shifted = MathTex(
            r"=u^{(n+1)}v+", r"\sum_{k=1}^{n} C_n^k u^{(n+1-k)}v^{(k)}", r"+",
            r"\sum_{k=1}^{n} C_n^{k-1} u^{(n+1-k)}v^{(k)}", r"+uv^{(n+1)}",
            font_size=33, color=INK,
        )
        shifted[1].set_color(BLUE)
        shifted[3].set_color(ORANGE)
        fit(shifted, 12.6).move_to([0, -1.15, 0])
        self.until_phrase("Երկրորդ գումարի ինդեքսը տեղաշարժում ենք մեկով")
        self.play(FadeIn(shifted), run_time=0.9)
        self.play(Circumscribe(shifted[1], color=BLUE), Circumscribe(shifted[3], color=ORANGE), run_time=0.9)

        pascal = self.bottom(VGroup(
            tex(r"C_n^k+C_n^{k-1}=C_{n+1}^k", 34, ORANGE),
            tex(r"\Longrightarrow\quad (uv)^{(n+1)}=\sum_{k=0}^{n+1} C_{n+1}^k u^{(n+1-k)}v^{(k)}", 36, BLUE),
        ).arrange(RIGHT, buff=0.35), -2.65)
        self.until_phrase("Պասկալի նույնությունը")
        self.play(FadeIn(pascal), run_time=0.85)
        self.play(Circumscribe(pascal[1], color=BLUE), run_time=0.8)
        self.finish_beat()

    # ---- Beat 15: concrete application of Leibniz's formula: (x^2 e^x)^(4)
    def leibniz_example(self):
        self.beat("leibniz_example")
        hdr = self.bottom(VGroup(label("Օրինակ՝", 26, ORANGE),
                                 tex(r"y=x^2 e^x,\quad n=4", 40, BLUE)).arrange(RIGHT, buff=0.3), 2.35)
        self.until_phrase("Օրինակ՝ հաշվենք")
        self.replace_view(hdr)

        u_col = tex(r"u=e^x\ \Longrightarrow\ u^{(4-k)}=e^x", 35, BLUE).move_to([-3.2, 1.15, 0])
        self.until_phrase("Է-ի իքս աստիճանի բոլոր ածանցյալները")
        self.play(FadeIn(u_col), run_time=0.8)

        v_col = VGroup(tex(r"v=x^2,\quad v'=2x,\quad v''=2", 34, ORANGE),
                       tex(r"v'''=v^{(4)}=0", 34, RED)).arrange(DOWN, buff=0.18).move_to([3.1, 1.05, 0])
        self.until_phrase("իքս քառակուսու երրորդ և չորրորդ ածանցյալները զրո են")
        self.play(FadeIn(v_col), Circumscribe(v_col[1], color=RED), run_time=0.85)

        exp_terms = tex(r"y^{(4)}=C_4^0 e^x x^2 + C_4^1 e^x(2x) + C_4^2 e^x(2)", 38, INK)
        fit(exp_terms, 12.4).move_to([0, -0.55, 0])
        coeffs = tex(r"=1\cdot e^x x^2 + 4\cdot e^x(2x) + 6\cdot e^x(2)", 38, BLUE).move_to([0, -1.65, 0])
        self.until_phrase("մնում է միայն երեք անդամ")
        self.play(FadeIn(exp_terms), FadeIn(coeffs), run_time=0.9)

        ans = tex(r"(x^2 e^x)^{(4)}=e^x(x^2+8x+12)", 44, ORANGE).move_to([0, -2.90, 0])
        self.until_phrase("է-ի իքս աստիճանը բազմապատկած իքս քառակուսու, ութ իքսի և տասներկուսի գումարով")
        self.play(FadeIn(ans), run_time=0.75)
        self.play(Wiggle(ans, scale_value=1.08), run_time=0.8)
        self.finish_beat()

    # ---- Beat 16: higher-order differentials (4.3.3, second order & notation dx^2 vs d(x^2))
    def higher_diff_def(self):
        self.beat("higher_diff_def")
        sec = label("§3.3. Բարձր կարգի դիֆերենցիալներ", 29, ORANGE).move_to([0, 2.55, 0])
        self.until_phrase("բարձր կարգի դիֆերենցիալներն են")
        self.replace_view(sec)

        const_dx = VGroup(tex("dx", 34, ORANGE), label("հաստատուն է", 25, ORANGE)).arrange(RIGHT, buff=0.16)
        box_dx = SurroundingRectangle(const_dx, color=ORANGE, buff=0.12, stroke_width=2.5)
        dy_line = tex(r"dy=f'(x)\,dx", 38, BLUE)
        top_row = VGroup(VGroup(box_dx, const_dx), dy_line).arrange(RIGHT, buff=0.8).move_to([0, 1.55, 0])
        self.until_phrase("դե իքսը համարում ենք հաստատուն")
        self.play(FadeIn(top_row), Circumscribe(box_dx, color=ORANGE), run_time=0.9)

        chain = fit(tex(r"d^2 y=d(dy)=d\bigl(f'(x)\,dx\bigr)=(df'(x))\cdot dx=(f''(x)\,dx)\,dx=f''(x)(dx)^2",
                        35, INK), 12.6).move_to([0, 0.30, 0])
        d2_pt = fit(MathTex(r"f''(x_0)\in\mathbb R:", r"\quad d^2 f(x_0)=f''(x_0)(dx)^2",
                            font_size=38, color=ORANGE), 12.4).move_to([0, -0.75, 0])
        self.until_phrase("Եթե էֆ շտրիխն ունի վերջավոր ածանցյալ")
        self.play(FadeIn(d2_pt[0]), run_time=0.6)
        self.until_phrase("երկրորդ կարգի դիֆերենցիալն է")
        self.play(FadeIn(chain), FadeIn(d2_pt[1]), run_time=0.9)
        self.play(Circumscribe(d2_pt, color=ORANGE), run_time=0.8)

        left_card = VGroup(tex(r"dx^2:=(dx)^2", 36, ORANGE),
                           tex(r"dx=0{,}1\ \Rightarrow\ dx^2=0{,}01", 30, MUTED)).arrange(DOWN, buff=0.16)
        right_card = VGroup(tex(r"d(x^2)=2x\,dx", 36, BLUE),
                            tex(r"x=1,\ dx=0{,}1\ \Rightarrow\ d(x^2)=0{,}20", 30, MUTED)).arrange(DOWN, buff=0.16)
        cards = VGroup(
            VGroup(SurroundingRectangle(left_card, color=ORANGE, buff=0.18, stroke_width=2), left_card),
            VGroup(SurroundingRectangle(right_card, color=BLUE, buff=0.18, stroke_width=2), right_card),
        ).arrange(RIGHT, buff=0.8).move_to([0, -2.45, 0])
        fit(cards, 12.2)
        self.until_phrase("Դե իքսի քառակուսին գրում ենք")
        self.play(FadeIn(cards[0]), run_time=0.75)
        self.until_phrase("իքս քառակուսու դիֆերենցիալը՝ փակագծով")
        self.play(FadeIn(cards[1]), run_time=0.75)
        self.play(Wiggle(cards, scale_value=1.04), run_time=0.8)
        self.finish_beat()

    # ---- Beat 17: n-th order differential and Leibniz formula for differentials
    def higher_diff_n(self):
        self.beat("higher_diff_n")
        rem = VGroup(tex("dx", 32, ORANGE), label("հաստատուն է", 24, MUTED)).arrange(RIGHT, buff=0.15).move_to([0, 2.40, 0])
        rec = tex(r"d^n y=d\bigl(d^{n-1}y\bigr)", 42, BLUE).move_to([0, 1.45, 0])
        self.until_phrase("էներորդ կարգի դիֆերենցիալը")
        self.replace_view(rem, rec)

        nth = fit(MathTex(r"f^{(n)}(x)\in\mathbb R:", r"\quad d^n y=f^{(n)}(x)\,dx^n",
                         font_size=44, color=ORANGE), 12.4).move_to([0, 0.35, 0])
        self.until_phrase("Վերջավոր էներորդ ածանցյալի դեպքում")
        self.play(FadeIn(nth[0]), run_time=0.6)
        self.until_phrase("ինդուկցիայով դե էն իգրեկն")
        self.play(FadeIn(nth[1]), Circumscribe(nth, color=ORANGE), run_time=0.9)

        mult = fit(tex(r"(uv)^{(n)}dx^n=\sum_{k=0}^{n} C_n^k \bigl(u^{(n-k)}dx^{n-k}\bigr)\bigl(v^{(k)}dx^k\bigr)",
                       36, INK), 12.5).move_to([0, -1.05, 0])
        self.until_phrase("Լայբնիցի բանաձևի երկու կողմը բազմապատկելով")
        self.play(FadeIn(mult), run_time=0.85)

        final = tex(r"d^n(uv)=\sum_{k=0}^{n} C_n^k\,d^{n-k}u\,d^k v,\qquad d^0 u=u", 40, BLUE).move_to([0, -2.50, 0])
        fit(final, 12.2)
        self.until_phrase("ստանում ենք արտադրյալի էներորդ դիֆերենցիալը")
        self.play(FadeIn(final), run_time=0.8)
        self.play(Wiggle(final, scale_value=1.07), run_time=0.8)
        self.finish_beat()

    # ---- Beat 18: closing takeaway card (stays on last frame)
    def closing(self):
        self.beat("closing")
        row1 = VGroup(label("Դիֆերենցելի", 25, BLUE), tex(r"\Longleftrightarrow", 34, INK),
                      tex(r"f'(x_0)\in\mathbb R,\ \Delta f=A\Delta x+\alpha\Delta x", 34, BLUE)).arrange(RIGHT, buff=0.22)
        row2 = VGroup(tex(r"df(x_0)=f'(x_0)\,dx", 36, ORANGE),
                      label("շոշափողի աճը,", 24, ORANGE),
                      tex(r"\Delta f-df=\alpha\Delta x\ (\alpha\to 0)", 32, RED)).arrange(RIGHT, buff=0.25)
        row3 = VGroup(label("Կանոններ և ինվարիանտություն՝", 24, MUTED),
                      tex(r"d(uv)=v\,du+u\,dv,\quad dy=f'(t)\,dt", 33, BLUE)).arrange(RIGHT, buff=0.22)
        row4 = VGroup(label("Լայբնից՝", 24, MUTED),
                      tex(r"(uv)^{(n)}=\sum_{k=0}^{n} C_n^k u^{(n-k)}v^{(k)}", 34, BLUE)).arrange(RIGHT, buff=0.25)
        row5 = VGroup(tex(r"d^n y=f^{(n)}(x)\,dx^n", 36, ORANGE),
                      label("(dx հաստատուն է)", 23, MUTED)).arrange(RIGHT, buff=0.25)
        src = label(SOURCE, 22, MUTED)

        body = VGroup(row1, row2, row3, row4, row5, src).arrange(DOWN, buff=0.30, aligned_edge=LEFT)
        fit(body, 12.0).move_to([0, -0.25, 0])
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.65, height=body.height + 0.50,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)

        self.until_phrase("Ամփոփենք")
        self.replace_view(frame, src)

        self.until_phrase("Դիֆերենցելիությունը համարժեք է վերջավոր ածանցյալին")
        self.play(FadeIn(row1), Circumscribe(row1, color=BLUE), run_time=0.85)

        self.until_phrase("Դիֆերենցիալը շոշափողի օրդինատի աճն է")
        self.play(FadeIn(row2), Wiggle(row2[0], scale_value=1.08), run_time=0.9)

        self.until_phrase("Կանոններն ու առաջին դիֆերենցիալի ձևի ինվարիանտությունը")
        self.play(FadeIn(row3), run_time=0.8)

        self.until_phrase("բարձր կարգում ունենք Լայբնիցի բանաձևն ու հաստատուն դե իքսով դե էն իգրեկը")
        self.play(FadeIn(row4), FadeIn(row5), run_time=0.85)
        self.play(Circumscribe(row4[1], color=BLUE), Circumscribe(row5[0], color=ORANGE), run_time=0.9)
        self.finish_beat()
