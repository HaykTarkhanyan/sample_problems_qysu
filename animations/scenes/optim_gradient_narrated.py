"""Narrated worked solution, LMU "Optimization in Machine Learning" (WS 2024/25), sheet 1, exercise 1 (the gradient):
f(x) = x1^2 + 0.5 x2^2 + x1 x2. Smoothness (a); two equal steps that gain differently, the directional derivative
as a limit, the gradient (3, 2) at (1, 1) and the gradient's shadow on a turning unit vector v, whose length traces
a cosine (b, c); the zero-change directions alpha (-2, 3) (d); a point running round the level curve f = 2.5 with
velocity and gradient at a right angle (e); the tangent line, and f = 2.5 + 2.5 s^2 along it (f). English narration
(Gemini TTS, voice Sadaltager), 16 beats; plan reviewed by Codex on 2026-12-04 (hypotheses on the card, unit-length
directions, nonzero gradient, the tangent check).

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/optim_gradient.en.json \
        media/narration/optim_gradient/
    uv run python tools/soften_breaths.py media/narration/optim_gradient/
    uv run python tools/level_narration.py media/narration/optim_gradient/
    uv run python tools/non_essential/check_anchors.py scenes/optim_gradient_narrated.py narration/optim_gradient.en.json
    uv run python tools/render_check.py scenes/optim_gradient_narrated.py OptimGradientNarrated
    uv run python tools/render_check.py scenes/optim_gradient_narrated.py OptimGradientNarrated --quality f --strict
Video length follows the narration (about 5 min). Render time: a few minutes at -ql, roughly 3x the video length at
1080p30 on this laptop (guess, not measured yet).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, PI, RIGHT, TAU, UR, UP, Angle, Arrow, Axes, Circumscribe, Create, DashedLine, Dot, FadeIn,
    FadeOut, GrowArrow, Indicate, LaggedStart, Line, MathTex, Rectangle, RightAngle, RoundedRectangle, ValueTracker,
    VGroup, always_redraw, linear,
)

from _optim import (BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, contour_lines, fit, label,  # noqa: E402
                    row, tex)
from narration import NarratedScene, soft_wiggle  # noqa: E402

A = np.array([[1.0, 0.5], [0.5, 0.5]])          # f(x) = x^T A x
P = np.array([1.0, 1.0])
G = 2 * A @ P                                   # gradient at (1, 1): (3, 2)
GN = float(np.linalg.norm(G))                   # sqrt(13)
GHAT = G / GN
LEVEL = float(P @ A @ P)                        # 2.5
LEVELS = (0.4, 1.2, 2.5, 4.2, 6.5)
XR, YR = (-2.6, 2.6), (-3.9, 3.9)               # data window: the f = 2.5 ellipse reaches x2 = sqrt(10) ~ 3.16
UNIT = 0.9                                      # screen units per data unit (equal aspect: right angles look right)
ARROW_SCALE = 1 / 3                             # the gradient arrow is drawn at one third of its length
DIR_LEN = 0.6                                   # rescaled direction arrows (velocity, gradient) in part e, data
PL = -0.75                                      # left edge of the formula panel


def f(x1, x2):
    return x1 ** 2 + 0.5 * x2 ** 2 + x1 * x2


def grad(x):
    return 2 * A @ np.asarray(x, dtype=float)


def rot(v, ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def curve_pt(t):
    """A regular parametrisation of the level curve f = 2.5 through (1, 1) (x(0) = (1, 1), x'(0) = (-2, 3);
    suggested in the Codex review): f(cos t - 2 sin t, cos t + 3 sin t) = 2.5 cos^2 t + 2.5 sin^2 t."""
    return np.array([np.cos(t) - 2 * np.sin(t), np.cos(t) + 3 * np.sin(t)])


def curve_vel(t):
    return np.array([-np.sin(t) - 2 * np.cos(t), -np.sin(t) + 3 * np.cos(t)])


class OptimGradientNarrated(NarratedScene, HouseScene):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "optim_gradient"

    # ---------- helpers ----------
    def pt(self, x):
        return self.ax.c2p(*np.asarray(x, dtype=float))

    def arrow(self, start, vec, color, width=5):
        """Arrow from data point start along data vector vec."""
        a, b = self.pt(start), self.pt(np.asarray(start) + np.asarray(vec))
        return Arrow(a, b, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.22,
                     max_stroke_width_to_length_ratio=10, tip_length=0.2)

    def block(self, *rows, top=2.3):
        """Rows of the formula panel, left-aligned at the panel edge, from y = top down."""
        b = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        fit(b, 7.4)
        b.align_to([PL, 0, 0], LEFT).align_to([0, top, 0], UP)
        return b

    def swap(self, new_block=None, run_time=0.6):
        """Fade out the current panel block (and anything else in self.trash), fade in nothing: rows of the new
        block are revealed one by one by the beat."""
        gone = [m for m in [getattr(self, "cur", None), *self.trash] if m is not None]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)
        self.cur, self.trash = new_block, []

    def show(self, mob, run_time=0.8):
        self.play(FadeIn(mob, shift=0.1 * UP), run_time=run_time)

    def secs_to(self, phrase, lead=0.3):
        """Seconds from now until the voice reaches `phrase` in the current beat (for an animation that should
        run right up to it). Raises if the phrase is not in the beat's text."""
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        return max(0.5, self._t0 + i / len(text) * self._dur - lead - self.renderer.time)

    # ---------- the video ----------
    def construct(self):
        self.trash, self.cur = [], None
        head = label("Sheet 1, Exercise 1: the gradient", 32).to_edge(UP, buff=0.35).align_to([PL, 0, 0], LEFT)
        ax = Axes(x_range=[*XR, 1], y_range=[*YR, 1], x_length=(XR[1] - XR[0]) * UNIT,
                  y_length=(YR[1] - YR[0]) * UNIT, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        ax.to_edge(LEFT, buff=0.65)
        self.ax = ax
        names = VGroup(tex("x_1", 28, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.12),
                       tex("x_2", 28, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.12))
        # x2 tick numbers right of the axis, so the level values (lower left) never sit next to an axis number
        nums = VGroup(*[tex(str(k), 26, MUTED).next_to(ax.c2p(k, 0), DOWN, buff=0.1) for k in (-2, -1, 1, 2)],
                      *[tex(str(k), 26, MUTED).next_to(ax.c2p(0, k), RIGHT, buff=0.1) for k in (-3, -2, -1, 1, 2, 3)])
        lines = contour_lines(ax, f, XR, YR, LEVELS, n=301)
        level_curve = lines[LEVEL]
        tags, tag_texts = VGroup(), {}
        # level values where each curve crosses the ray u = (-0.6, -0.8) from the origin (r = sqrt(c / u^T A u)):
        # off the axes, so they cannot be read as coordinates, and 0.31 apart vertically, so they do not run together
        # (on the x1 axis they read "6.54.22.51.20.4", Codex review 2, 2026-12-04)
        u = np.array([-0.6, -0.8])
        for c in LEVELS:
            t = label(f"{c:g}", 22, MUTED).move_to(self.pt(np.sqrt(c / float(u @ A @ u)) * u))
            bg = Rectangle(width=t.width + 0.08, height=t.height + 0.08, stroke_width=0, fill_color=BG,
                           fill_opacity=1).move_to(t)
            tags.add(VGroup(bg, t))
            tag_texts[c] = t
        tag_level = tag_texts[LEVEL]

        # 1) hook: every first-order method is built on the gradient
        self.beat("hook")
        gd = MathTex(r"\mathbf x^{[t+1]}=\mathbf x^{[t]}-\alpha\,", r"\nabla f\big(\mathbf x^{[t]}\big)",
                     font_size=38, color=INK)
        gd_note = label("gradient descent, the simplest first-order method", 24, MUTED)
        hook = self.block(gd, gd_note, top=1.2)
        self.play(FadeIn(head), Create(ax), FadeIn(names), FadeIn(nums), run_time=1.4)
        self.show(hook)
        self.until_phrase("is built on the gradient")
        self.play(gd[1].animate.set_color(ORANGE), Circumscribe(gd[1], color=ORANGE), run_time=1.2)
        self.finish_beat()

        # 2) the function and its level curves
        self.beat("function")
        f_tex = tex(r"f(x_1,x_2)=x_1^2+\tfrac12\,x_2^2+x_1x_2", 38).next_to(head, DOWN, buff=0.3)
        f_tex.align_to([PL, 0, 0], LEFT)
        self.play(FadeOut(hook), FadeIn(f_tex, shift=0.1 * UP), run_time=0.9)
        self.until_phrase("level curves")
        self.play(LaggedStart(*[Create(lines[c]) for c in LEVELS], lag_ratio=0.25), run_time=2.4)
        self.until_phrase("each labelled")
        self.play(LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.15), run_time=1.2)
        self.until_phrase("ellipses around the origin")
        origin = Dot(self.pt((0, 0)), radius=0.07, color=INK)
        o_lab = tex(r"f(0,0)=0", 28, INK).next_to(origin, UR, buff=0.1).add_background_rectangle(
            color=BG, opacity=1, buff=0.04)
        self.play(FadeIn(origin, scale=0.5), FadeIn(o_lab), run_time=0.8)
        self.play(Indicate(origin, color=INK, scale_factor=1.8), run_time=1.0)
        self.finish_beat()

        # 3) part a: smooth = C^1
        self.beat("smooth")
        self.play(FadeOut(o_lab), run_time=0.4)
        a_tag = label("(a)  smooth = continuously differentiable", 26, MUTED)
        a_grad = tex(r"\nabla f(\mathbf x)=\big(2x_1+x_2,\ x_1+x_2\big)^{\top}", 38)
        a_why = row(label("polynomials", 26), tex(r"\Rightarrow", 36), label("continuous", 26),
                    tex(r"\Rightarrow\ f\in\mathcal C^1", 38))
        blk = self.block(a_tag, a_grad, a_why)
        self.cur = blk
        self.show(a_tag, 0.6)
        self.until_phrase("The partial derivatives")
        self.show(a_grad)
        self.until_phrase("are polynomials")
        self.show(a_why[:3])
        self.until_phrase("f is in C one")
        self.show(a_why[3], 0.6)
        self.play(Circumscribe(a_why[3], color=INK), run_time=1.0)
        self.finish_beat()

        # 4) part b: two equal steps, different gains
        self.beat("compare")
        self.swap()
        b_tag = label("(b)  greatest increase at (1, 1)", 26, MUTED)
        p_dot = Dot(self.pt(P), radius=0.075, color=INK).set_z_index(5)
        p_lab = tex(r"(1,1)", 28, INK).move_to(self.pt(P) + 0.45 * np.array([np.cos(1.36), np.sin(1.36), 0]))
        p_lab.add_background_rectangle(color=BG, opacity=1, buff=0.03)
        st_r = self.arrow(P, (0.55, 0), INK, 4)
        st_u = self.arrow(P, (0, 0.55), INK, 4)
        steps_note = label("steps of length 0.1, drawn enlarged", 22, MUTED)
        t_r = tex(r"f(1.1,\,1)=2.81\quad(+0.31)", 36)
        t_u = tex(r"f(1,\,1.1)=2.705\quad(+0.205)", 36)
        blk = self.block(b_tag, t_r, t_u, steps_note)
        self.cur = blk
        self.show(b_tag, 0.6)
        self.play(FadeIn(p_dot, scale=0.5), FadeIn(p_lab), level_curve.animate.set_color(BLUE).set_stroke(width=3.5),
                  tag_level.animate.set_color(BLUE), run_time=1.0)
        self.until_phrase("Take two steps")
        self.until_phrase("To the right")
        self.play(GrowArrow(st_r), FadeIn(t_r, shift=0.1 * UP), run_time=0.9)
        self.until_phrase("Upwards")
        self.play(GrowArrow(st_u), FadeIn(t_u, shift=0.1 * UP), FadeIn(steps_note), run_time=0.9)
        self.until_phrase("we compare directions of equal length")
        self.play(Indicate(st_r, color=INK), Indicate(st_u, color=INK), run_time=1.0)
        self.trash = [st_r, st_u]
        self.finish_beat()

        # 5) the directional derivative as a limit
        self.beat("dirderiv")
        self.swap()
        d_def = MathTex(r"D_{\mathbf v}f(\mathbf x)=", r"\lim_{h\to0}", r"\frac{f(\mathbf x+h\mathbf v)-f(\mathbf x)}{h}",
                        font_size=38, color=INK)
        d_eq = tex(r"=\nabla f(\mathbf x)^{\top}\mathbf v\quad(f\text{ differentiable})", 36)
        blk = self.block(label("directional derivative", 26, MUTED), d_def, d_eq)
        self.cur = blk
        self.show(blk[0], 0.5)
        self.until_phrase("the change in f")
        self.play(FadeIn(d_def[0]), FadeIn(d_def[2], shift=0.1 * UP), run_time=0.8)   # the difference quotient
        self.until_phrase("divided by h")
        self.play(Circumscribe(d_def[2], color=INK), run_time=0.9)
        self.until_phrase("as h goes to zero")
        self.play(FadeIn(d_def[1], shift=0.1 * UP), run_time=0.7)                     # then the limit
        self.until_phrase("it equals the gradient")
        self.show(d_eq)
        self.finish_beat()

        # 6) the gradient at (1, 1), drawn at a third of its length
        self.beat("gradient")
        g_val = tex(r"\nabla f(1,1)=(3,\,2)^{\top},\quad \|\nabla f(1,1)\|=\sqrt{13}\approx3.61", 36)
        g_note = label("arrow drawn at 1/3 of its length", 22, MUTED)
        g_arrow = self.arrow(P, ARROW_SCALE * G, ORANGE, 6).set_z_index(3)
        g_lab = tex(r"\nabla f", 30, ORANGE).next_to(g_arrow.get_end(), RIGHT, buff=0.08)
        rest = self.block(g_val, g_note, top=self.cur.get_bottom()[1] - 0.3)
        self.play(GrowArrow(g_arrow), FadeIn(g_lab), FadeIn(g_val, shift=0.1 * UP), run_time=1.2)
        self.until_phrase("drawn at one third")
        self.play(FadeIn(g_note), run_time=0.6)
        self.trash = [rest]
        self.finish_beat()

        # 7) cos form and the shadow of the gradient on a unit vector v
        self.beat("cosine")
        self.swap()
        c_eq = tex(r"\nabla f^{\top}\mathbf v=\|\nabla f\|\,\|\mathbf v\|\cos\theta", 40)
        c_unit = row(tex(r"\|\mathbf v\|=1:", 34), label("signed length of the shadow of", 24),
                     tex(r"\nabla f", 34, ORANGE), label("on", 24), tex(r"\mathbf v", 34))
        blk = self.block(c_eq, c_unit, top=2.25)
        self.cur = blk
        theta = ValueTracker(PI / 3)
        sc = ARROW_SCALE                                           # the shadow is drawn at the arrow's scale

        def v_vec():
            return rot(GHAT, theta.get_value())

        v_arrow = always_redraw(lambda: self.arrow(P, v_vec(), INK, 5).set_z_index(4))
        v_lab = always_redraw(lambda: tex(r"\mathbf v", 30, INK).move_to(self.pt(P + 1.22 * v_vec())))
        shadow = always_redraw(lambda: Line(self.pt(P), self.pt(P + sc * GN * np.cos(theta.get_value()) * v_vec()),
                                            color=ORANGE, stroke_width=11, stroke_opacity=0.55).set_z_index(2))
        foot = always_redraw(lambda: DashedLine(
            self.pt(P + sc * G), self.pt(P + sc * GN * np.cos(theta.get_value()) * v_vec()),
            color=MUTED, stroke_width=2, dash_length=0.06))
        arc = Angle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + v_vec())), radius=0.42,
                    color=INK, stroke_width=2.5)
        arc_lab = tex(r"\theta", 28, INK).move_to(arc.point_from_proportion(0.5) + 0.22 * (
            arc.point_from_proportion(0.5) - self.pt(P)) / np.linalg.norm(arc.point_from_proportion(0.5) - self.pt(P)))
        self.play(GrowArrow(v_arrow), FadeIn(v_lab), run_time=0.8)
        self.add(v_arrow, v_lab)
        self.show(c_eq)
        self.play(Create(arc), FadeIn(arc_lab), run_time=0.8)
        self.until_phrase("For a unit vector v")
        self.show(c_unit)
        self.play(Create(foot), Create(shadow), run_time=1.0)
        self.play(soft_wiggle(c_unit[2]), run_time=1.0)
        self.finish_beat()

        # 8) sweep: v turns once around, the shadow and the graph follow a cosine
        self.beat("sweep")
        gx = Axes(x_range=[0, 360, 90], y_range=[-4.2, 4.2, 2], x_length=5.6, y_length=2.4, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": False})
        gx.align_to([PL + 0.75, 0, 0], LEFT).align_to([0, -3.3, 0], DOWN)
        g_title = tex(r"D_{\mathbf v}f(1,1)\ \text{ for }\|\mathbf v\|=1", 30).next_to(gx, UP, buff=0.12)
        g_title.align_to(gx, LEFT)
        guides = VGroup(*[DashedLine(gx.c2p(0, s * GN), gx.c2p(360, s * GN), color=MUTED, stroke_width=1.5,
                                     dash_length=0.07) for s in (1, -1)])
        g_ylab = VGroup(tex(r"\sqrt{13}", 26, MUTED).next_to(gx.c2p(0, GN), LEFT, buff=0.1),
                        tex(r"-\sqrt{13}", 26, MUTED).next_to(gx.c2p(0, -GN), LEFT, buff=0.1))
        vticks = VGroup(*[Line(gx.c2p(d, -0.25), gx.c2p(d, 0.25), color=MUTED, stroke_width=1.5)
                          for d in (90, 180, 270, 360)])
        g_xlab = VGroup(*[tex(rf"{d}^\circ", 24, MUTED).next_to(gx.c2p(d, -4.2), DOWN, buff=0.06)
                          for d in (0, 90, 180, 270, 360)])
        th_lab = tex(r"\theta", 28, MUTED).next_to(gx.x_axis.get_end(), RIGHT, buff=0.1)
        cos_curve = gx.plot(lambda d: GN * np.cos(np.radians(d)), x_range=[0, 360], color=INK, stroke_width=3)
        g_dot = always_redraw(lambda: Dot(gx.c2p(np.degrees(theta.get_value()) % 360.0001,
                                                 GN * np.cos(theta.get_value())), radius=0.06, color=ORANGE))
        graph = VGroup(gx, g_title, guides, g_ylab, vticks, g_xlab, th_lab)
        self.play(FadeOut(arc), FadeOut(arc_lab), theta.animate.set_value(0), run_time=1.0)
        self.until_phrase("the graph on the right")
        self.play(FadeIn(graph), run_time=0.8)
        self.add(g_dot)
        # the full turn ends before "Pointing right", so each named direction is held while it is spoken (Codex
        # review 2: with a fixed 6 s turn, v pointed left-down while the voice said "pointing right")
        self.play(theta.animate.set_value(TAU), Create(cos_curve), run_time=max(2.5, self.secs_to("Pointing right")),
                  rate_func=linear)
        self.until_phrase("Pointing right")
        right_th = TAU - np.arctan2(G[1], G[0])           # v = (1, 0): rotation -33.7 deg = 326.3 deg
        up_th = PI / 2 - np.arctan2(G[1], G[0])           # v = (0, 1): 56.3 deg
        self.play(theta.animate.set_value(right_th), run_time=1.0)
        m3 = VGroup(Dot(gx.c2p(np.degrees(right_th), 3), radius=0.06, color=INK),
                    tex("3", 26).next_to(gx.c2p(np.degrees(right_th), 3), UP, buff=0.08))
        self.play(FadeIn(m3), run_time=0.5)
        self.until_phrase("Pointing up")
        self.play(theta.animate.set_value(TAU + up_th), run_time=1.2)
        m2 = VGroup(Dot(gx.c2p(np.degrees(up_th), 2), radius=0.06, color=INK),
                    tex("2", 26).next_to(gx.c2p(np.degrees(up_th), 2), RIGHT, buff=0.08))
        self.play(FadeIn(m2), run_time=0.5)
        self.finish_beat()

        # 9) ascent: the maximum at theta = 0
        self.beat("ascent")
        self.swap()
        e_tag = label("(b)  greatest increase", 26, MUTED)
        e_row = tex(r"\text{direction of }\nabla f(1,1)=(3,\,2)^{\top},\quad"
                    r"\text{unit vector }\tfrac{1}{\sqrt{13}}(3,\,2)^{\top}", 34)
        blk = self.block(e_tag, e_row)
        self.cur = blk
        self.play(theta.animate.set_value(TAU), run_time=1.0)
        mx = VGroup(Dot(gx.c2p(0, GN), radius=0.08, color=ORANGE), Dot(gx.c2p(360, GN), radius=0.08, color=ORANGE))
        self.play(FadeIn(mx, scale=0.5), FadeIn(e_tag), run_time=0.7)
        self.play(Indicate(mx, color=ORANGE, scale_factor=1.8), run_time=0.9)
        self.until_phrase("So the direction of greatest increase")
        self.show(e_row)
        self.play(soft_wiggle(g_arrow), run_time=1.0)
        self.finish_beat()

        # 10) descent: the minimum at 180 degrees; the conditions
        self.beat("descent")
        self.swap()
        c_tag = label("(c)  greatest decrease", 26, MUTED)
        c_row = tex(r"-\nabla f(1,1)=(-3,\,-2)^{\top}", 38, RED)
        c_gd = label("the direction gradient descent steps in", 24, MUTED)
        c_need = row(label("needs:", 24, MUTED), tex(r"\|\mathbf v\|\ \text{fixed},\quad \nabla f(\mathbf x)\neq0", 34))
        blk = self.block(c_tag, c_row, c_gd, c_need)
        self.cur = blk
        self.show(c_tag, 0.5)
        self.play(theta.animate.set_value(TAU + PI), run_time=1.2)
        mn = Dot(gx.c2p(180, -GN), radius=0.08, color=RED)
        self.play(FadeIn(mn, scale=0.5), run_time=0.5)
        self.until_phrase("minus the gradient, minus three")
        neg_arrow = self.arrow(P, -ARROW_SCALE * G, RED, 6).set_z_index(3)
        self.play(GrowArrow(neg_arrow), FadeIn(c_row, shift=0.1 * UP), run_time=1.0)
        self.until_phrase("the direction gradient descent")
        self.show(c_gd, 0.6)
        self.until_phrase("This needs")
        self.show(c_need)
        self.until_phrase("At the origin")
        self.play(Indicate(origin, color=INK, scale_factor=1.8), run_time=1.0)
        self.finish_beat()

        # 11) part d: zero change, alpha (-2, 3)
        self.beat("zero")
        self.swap()
        d_tag = label("(d)  no instant change", 26, MUTED)
        d_eq = tex(r"D_{\mathbf v}f(1,1)=3v_1+2v_2=0", 38)
        d_sol = tex(r"\mathbf v\neq\mathbf 0:\quad \mathbf v=\alpha\,(-2,\,3)^{\top},\ \alpha\neq0", 38)
        blk = self.block(d_tag, d_eq, d_sol)
        self.cur = blk
        self.show(d_tag, 0.5)
        self.show(d_eq)
        self.until_phrase("The nonzero solutions")
        t_dir = np.array([-2.0, 3.0]) / np.sqrt(13)
        z_arrows = VGroup(self.arrow(P, t_dir, INK, 5), self.arrow(P, -t_dir, INK, 5))
        self.play(FadeOut(v_arrow), FadeOut(v_lab), FadeOut(shadow), FadeOut(foot), run_time=0.5)
        self.play(FadeIn(d_sol, shift=0.1 * UP), GrowArrow(z_arrows[0]), GrowArrow(z_arrows[1]), run_time=1.0)
        self.until_phrase("the two zeros of the cosine")
        zs = VGroup(Dot(gx.c2p(90, 0), radius=0.08, color=INK), Dot(gx.c2p(270, 0), radius=0.08, color=INK))
        self.play(FadeIn(zs, scale=0.5), run_time=0.5)
        self.play(Indicate(zs, color=INK, scale_factor=1.6), run_time=1.0)
        self.finish_beat()

        # 12) part e: a curve on the level set
        self.beat("curve")
        self.remove(g_dot)
        self.swap()
        self.play(FadeOut(graph), FadeOut(cos_curve), FadeOut(VGroup(mx, mn, zs, m2, m3)), FadeOut(neg_arrow),
                  FadeOut(z_arrows), FadeOut(g_arrow), FadeOut(g_lab), run_time=0.8)
        e_tag = label("(e)  a curve on the level set f = 2.5", 26, MUTED)
        e_1 = tex(r"f(\tilde{\mathbf x}(t))=2.5\quad\text{for all } t", 38)
        e_2 = tex(r"\Rightarrow\ \frac{d}{dt}\,f(\tilde{\mathbf x}(t))=0", 38)
        blk = self.block(e_tag, e_1, e_2)
        self.cur = blk
        self.show(e_tag, 0.5)
        tt = ValueTracker(0.0)
        mover = always_redraw(lambda: Dot(self.pt(curve_pt(tt.get_value())), radius=0.08, color=INK).set_z_index(6))
        m_lab = always_redraw(lambda: tex(r"\tilde{\mathbf x}(t)", 28, INK).next_to(
            self.pt(curve_pt(tt.get_value())), RIGHT, buff=0.12).add_background_rectangle(color=BG, opacity=1,
                                                                                         buff=0.03))
        self.play(FadeOut(p_lab), FadeIn(mover), FadeIn(m_lab), run_time=0.6)
        self.play(tt.animate.set_value(0.7), FadeIn(e_1, shift=0.1 * UP), run_time=1.8)
        self.until_phrase("its derivative in t is zero")
        self.show(e_2)
        self.play(tt.animate.set_value(0.0), run_time=1.0)
        self.finish_beat()

        # 13) chain rule: velocity perpendicular to the gradient, all the way round
        self.beat("chain")
        ch = MathTex(r"\frac{d}{dt}f(\tilde{\mathbf x}(t))=", r"\nabla f(\tilde{\mathbf x}(t))^{\top}",
                     r"\,\tilde{\mathbf x}'(t)", r"=0", font_size=36, color=INK)
        ch[1].set_color(ORANGE)                         # the factor has the colour of its arrow
        ch_2 = row(tex(r"\tilde{\mathbf x}'(t)\neq\mathbf 0\ \Rightarrow\ \tilde{\mathbf x}'(t)\perp"
                       r"\nabla f(\tilde{\mathbf x}(t))", 36))
        ch_note = label("arrows rescaled to one length: directions only", 22, MUTED)
        rest = self.block(ch, ch_2, ch_note, top=self.cur.get_bottom()[1] - 0.3)
        self.trash = [rest]

        def unit(v):
            return np.asarray(v) / np.linalg.norm(v)

        vel = always_redraw(lambda: self.arrow(curve_pt(tt.get_value()), DIR_LEN * unit(curve_vel(tt.get_value())),
                                               INK, 5).set_z_index(5))
        gra = always_redraw(lambda: self.arrow(curve_pt(tt.get_value()),
                                               DIR_LEN * unit(grad(curve_pt(tt.get_value()))), ORANGE, 5)
                            .set_z_index(5))
        ra = always_redraw(lambda: RightAngle(
            Line(self.pt(curve_pt(tt.get_value())),
                 self.pt(curve_pt(tt.get_value()) + unit(curve_vel(tt.get_value())))),
            Line(self.pt(curve_pt(tt.get_value())),
                 self.pt(curve_pt(tt.get_value()) + unit(grad(curve_pt(tt.get_value()))))),
            length=0.17, color=INK, stroke_width=2))
        # each factor with its words and its arrow, the right angle at "perpendicular" (Codex review 2)
        self.play(FadeOut(m_lab), FadeIn(ch[0], shift=0.1 * UP), run_time=0.7)
        self.until_phrase("the gradient at x tilde of t")
        self.play(FadeIn(ch[1], shift=0.1 * UP), FadeIn(gra), run_time=0.8)
        self.until_phrase("times the velocity")
        self.play(FadeIn(ch[2], shift=0.1 * UP), FadeIn(vel), run_time=0.8)
        self.play(FadeIn(ch[3]), run_time=0.4)
        self.until_phrase("it is perpendicular")
        self.play(FadeIn(ra), FadeIn(ch_2, shift=0.1 * UP), run_time=0.8)
        t1, t2 = self.secs_to("The arrows are rescaled"), 4.0   # one lap at constant speed, the note on the way
        self.play(tt.animate.set_value(TAU * t1 / (t1 + t2)), run_time=t1, rate_func=linear)
        self.play(FadeIn(ch_note), tt.animate.set_value(TAU), run_time=t2, rate_func=linear)
        self.finish_beat()

        # 14) part f: perpendicular to the level curves; the tangent direction at (1, 1)
        self.beat("meaning")
        self.swap()
        f_tag = label("(f)  the geometric picture", 26, MUTED)
        f_1 = row(tex(r"\nabla f", 36, ORANGE), tex(r"\perp", 36), label("level curves", 26, BLUE))
        f_2 = row(label("tangent line at (1, 1):", 24), tex(r"(1,\,1)^{\top}+s\,(-2,\,3)^{\top},\ s\in\mathbb R", 36))
        blk = self.block(f_tag, f_1, f_2)
        self.cur = blk
        tan_line = DashedLine(self.pt(P - 0.75 * np.array([-2, 3])), self.pt(P + 0.75 * np.array([-2, 3])),
                              color=MUTED, stroke_width=2.5, dash_length=0.1)
        self.show(f_tag, 0.5)
        self.show(f_1)
        self.play(Circumscribe(level_curve, color=BLUE, stroke_width=3), run_time=1.4)
        self.until_phrase("the direction minus two, three")
        self.play(Create(tan_line), FadeIn(f_2, shift=0.1 * UP), run_time=1.2)
        self.finish_beat()

        # 15) the tangent check: f = 2.5 + 2.5 s^2 along the line
        self.beat("tangent_check")
        k_1 = tex(r"f\big((1,1)+s(-2,3)\big)=2.5+2.5\,s^2", 38)
        k_2 = tex(r"s=0.2:\quad (0.6,\,1.6),\quad f=2.6", 38)
        rest = self.block(k_1, k_2, top=self.cur.get_bottom()[1] - 0.3)
        self.trash = [rest]
        ss = ValueTracker(0.0)
        line_dot = always_redraw(lambda: Dot(self.pt(P + ss.get_value() * np.array([-2, 3])), radius=0.08,
                                             color=INK).set_z_index(7))
        self.remove(vel, gra, ra)
        self.play(FadeOut(mover), FadeIn(line_dot), run_time=0.5)
        self.until_phrase("Along the tangent line")
        self.show(k_1)
        self.until_phrase("At s equal to zero point two")
        self.play(ss.animate.set_value(0.2), run_time=1.5)
        self.show(k_2)
        self.until_phrase("Only the curve")
        # the curve point with the same parameter: x(s) = (1, 1) + s (-2, 3) + O(s^2). At s = 0.2 the two dots are
        # only 0.03 apart (about 3 px at 1080p, Codex review 2), so both run on to s = 0.6, 0.30 apart
        on_curve = always_redraw(lambda: Dot(self.pt(curve_pt(ss.get_value())), radius=0.08, color=BLUE)
                                 .set_z_index(7))
        self.play(FadeIn(on_curve), run_time=0.4)
        self.play(ss.animate.set_value(0.6), run_time=1.6)
        s_end = 0.6
        lab_line = tex(rf"f={2.5 + 2.5 * s_end ** 2:g}", 26, INK).next_to(
            self.pt(P + s_end * np.array([-2, 3])), RIGHT, buff=0.15).add_background_rectangle(color=BG, opacity=1,
                                                                                             buff=0.03)
        lab_curve = tex(r"f=2.5", 26, BLUE).next_to(self.pt(curve_pt(s_end)), LEFT, buff=0.15)
        lab_curve.add_background_rectangle(color=BG, opacity=1, buff=0.03)
        self.play(FadeIn(lab_line), FadeIn(lab_curve), run_time=0.6)
        self.trash.extend([lab_line, lab_curve])
        self.finish_beat()

        # 16) takeaway card
        self.beat("takeaway")
        self.swap()
        self.remove(line_dot, on_curve)
        conds = row(label("f differentiable,", 24, MUTED), tex(r"\nabla f(\mathbf x)\neq0,\ \|\mathbf v\|=1", 32))
        k1 = row(tex(r"\nabla f", 36, ORANGE), label("steepest ascent", 26))
        k2 = row(tex(r"-\nabla f", 36, RED), label("steepest descent", 26))
        k3 = row(label("both", 26), tex(r"\perp", 36), label("the level curve", 26, BLUE))
        k4 = tex(r"D_{\mathbf v}f=\nabla f^{\top}\mathbf v=\|\nabla f\|\,\|\mathbf v\|\cos\theta", 36)
        card_rows = VGroup(conds, k1, k2, k3, k4).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        box = RoundedRectangle(corner_radius=0.15, width=card_rows.width + 0.6, height=card_rows.height + 0.5,
                               stroke_color=MUTED, stroke_width=2)
        card = VGroup(box, card_rows)
        card_rows.move_to(box)
        card.align_to([PL, 0, 0], LEFT).align_to([0, 2.3, 0], UP)
        g_end = self.arrow(P, ARROW_SCALE * G, ORANGE, 6)
        n_end = self.arrow(P, -ARROW_SCALE * G, RED, 6)
        self.play(Create(box), FadeIn(conds), run_time=0.9)
        self.until_phrase("the gradient gives the steepest ascent")
        self.play(FadeIn(k1), GrowArrow(g_end), run_time=0.8)
        self.until_phrase("minus the gradient the steepest descent")
        self.play(FadeIn(k2), GrowArrow(n_end), run_time=0.8)
        self.until_phrase("both are perpendicular")
        self.play(FadeIn(k3), Circumscribe(level_curve, color=BLUE, stroke_width=3), run_time=1.2)
        self.play(FadeIn(k4), run_time=0.8)
        self.play(Circumscribe(card, color=MUTED), run_time=1.2)
        self.finish_beat()
        self.wait(1.5)
