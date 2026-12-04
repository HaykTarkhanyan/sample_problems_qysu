"""Narrated worked solution (LMU "Optimization in Machine Learning", WS 2024/25): the gradient of
f(x) = x1^2 + 0.5 x2^2 + x1 x2. A gradient-descent path as the hook; smoothness with the gradient field; two equal
steps that gain differently; the directional derivative as a limit; the gradient (3, 2) at (1, 1) with its
components; the gradient's shadow on a turning unit vector v, whose length traces a cosine (steepest ascent and
descent, with their conditions); the zero-change directions alpha (-2, 3); a point running round the level curve
f = 2.5 with velocity and gradient at a right angle; gradients perpendicular all round the curve; the tangent line and
f = 2.5 + 2.5 s^2 along it, in a small graph. English narration (Gemini TTS, voice Sadaltager), 16 beats; reviewed
twice by Codex (2026-12-04); owner's round 1 (2026-12-05): no exercise numbers, more colour, more on screen.

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/optim_gradient.en.json \
        media/narration/optim_gradient/
    uv run python tools/soften_breaths.py media/narration/optim_gradient/
    uv run python tools/level_narration.py media/narration/optim_gradient/
    uv run python tools/non_essential/check_anchors.py scenes/optim_gradient_narrated.py narration/optim_gradient.en.json
    uv run python tools/render_check.py scenes/optim_gradient_narrated.py OptimGradientNarrated
Before the voice exists: uv run python tools/non_essential/draft_narration.py narration/optim_gradient.en.json, then
render with NARRATION_DRAFT=1. Video length follows the narration (about 5 min). Render: about 3 min at -ql, about
8 min at 720p (measured 2026-12-04).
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

from _optim import (BG, BLUE, GREEN, INK, MUTED, ORANGE, PURPLE, RED, TEAL, HouseScene, contour_lines,  # noqa: E402
                    fit, label, level_color, row, tex)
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
DIR_LEN = 0.6                                   # rescaled direction arrows (velocity, gradient), data units
PL = -0.75                                      # left edge of the formula panel
GD_START, GD_STEP, GD_N = np.array([-1.7, 3.1]), 0.6, 9    # the hook's gradient-descent path


def f(x1, x2):
    return x1 ** 2 + 0.5 * x2 ** 2 + x1 * x2


def grad(x):
    return 2 * A @ np.asarray(x, dtype=float)


def rot(v, ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def unit(v):
    return np.asarray(v, dtype=float) / np.linalg.norm(v)


def curve_pt(t):
    """A regular parametrisation of the level curve f = 2.5 through (1, 1) (x(0) = (1, 1), x'(0) = (-2, 3);
    suggested in the Codex review): f(cos t - 2 sin t, cos t + 3 sin t) = 2.5 cos^2 t + 2.5 sin^2 t."""
    return np.array([np.cos(t) - 2 * np.sin(t), np.cos(t) + 3 * np.sin(t)])


def curve_vel(t):
    return np.array([-np.sin(t) - 2 * np.cos(t), -np.sin(t) + 3 * np.cos(t)])


def gd_path():
    xs = [GD_START]
    for _ in range(GD_N):
        xs.append(xs[-1] - GD_STEP * grad(xs[-1]))
    return xs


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

    def swap(self, run_time=0.6):
        """Fade out the current panel block and everything in self.trash."""
        gone = [m for m in [getattr(self, "cur", None), *self.trash] if m is not None]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)
        self.cur, self.trash = None, []

    def show(self, *mobs, run_time=0.8):
        self.play(*[FadeIn(m, shift=0.1 * UP) for m in mobs], run_time=run_time)

    def secs_to(self, phrase, lead=0.3):
        """Seconds from now until the voice reaches `phrase` in the current beat (for an animation that should
        run right up to it). Raises if the phrase is not in the beat's text."""
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        return max(0.5, self._t0 + i / len(text) * self._dur - lead - self.renderer.time)

    def bg_label(self, mob):
        return mob.add_background_rectangle(color=BG, opacity=1, buff=0.04)

    # ---------- the video ----------
    def construct(self):
        self.trash, self.cur = [], None
        head = label("The gradient and level curves", 32).to_edge(UP, buff=0.35).align_to([PL, 0, 0], LEFT)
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
        # level curves coloured from teal (low f) to pink (high f), so "uphill" can be seen (owner, 2026-12-05)
        lines = contour_lines(ax, f, XR, YR, LEVELS, n=301, ramp=True, width=2.0)
        level_curve = lines[LEVEL]
        tags, tag_texts = VGroup(), {}
        # level values where each curve crosses the ray u = (-0.6, -0.8) from the origin (r = sqrt(c / u^T A u)):
        # off the axes, so they cannot be read as coordinates, and 0.31 apart vertically (Codex review 2)
        u = np.array([-0.6, -0.8])
        for j, c in enumerate(LEVELS):
            t = label(f"{c:g}", 22, level_color(j / (len(LEVELS) - 1))).move_to(
                self.pt(np.sqrt(c / float(u @ A @ u)) * u))
            bg = Rectangle(width=t.width + 0.08, height=t.height + 0.08, stroke_width=0, fill_color=BG,
                           fill_opacity=1).move_to(t)
            tags.add(VGroup(bg, t))
            tag_texts[c] = t
        tag_level = tag_texts[LEVEL]

        # 1) hook: gradient descent zig-zags down the level curves
        self.beat("hook")
        gd = MathTex(r"\mathbf x^{[t+1]}=\mathbf x^{[t]}-\alpha\,", r"\nabla f\big(\mathbf x^{[t]}\big)",
                     font_size=38, color=INK)
        gd_note = label("gradient descent: a step against the gradient, again and again", 24, MUTED)
        hook = self.block(gd, gd_note, top=1.2)
        self.play(FadeIn(head), Create(ax), FadeIn(names), FadeIn(nums), run_time=1.2)
        self.play(LaggedStart(*[Create(lines[c]) for c in LEVELS], lag_ratio=0.2), FadeIn(hook[0]), run_time=1.6)
        self.until_phrase("is built on the gradient")
        self.play(gd[1].animate.set_color(ORANGE), Circumscribe(gd[1], color=ORANGE), run_time=1.0)
        self.until_phrase("steps against it")
        path = gd_path()
        start_dot = Dot(self.pt(path[0]), radius=0.07, color=RED).set_z_index(6)
        self.play(FadeIn(start_dot, scale=0.5), FadeIn(hook[1]), run_time=0.5)
        steps = VGroup()
        per = max(0.3, self.secs_to("until it reaches the bottom") / GD_N)
        for a, b in zip(path[:-1], path[1:]):
            seg = Arrow(self.pt(a), self.pt(b), buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.25,
                        tip_length=0.16)
            steps.add(seg)
            self.play(GrowArrow(seg), run_time=per)
        self.until_phrase("what makes this vector special")
        self.play(FadeOut(steps), FadeOut(start_dot), FadeOut(hook), run_time=0.8)
        self.finish_beat()

        # 2) the function and its level curves
        self.beat("function")
        f_tex = tex(r"f(x_1,x_2)=x_1^2+\tfrac12\,x_2^2+x_1x_2", 38).next_to(head, DOWN, buff=0.3)
        f_tex.align_to([PL, 0, 0], LEFT)
        self.play(FadeIn(f_tex, shift=0.1 * UP), run_time=0.8)
        self.until_phrase("level curves")
        self.play(LaggedStart(*[Indicate(lines[c], color=lines[c][0].get_color(), scale_factor=1.03)
                                for c in LEVELS], lag_ratio=0.2), run_time=1.6)
        self.until_phrase("each labelled")
        self.play(LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.15), run_time=1.2)
        self.until_phrase("ellipses around the origin")
        origin = Dot(self.pt((0, 0)), radius=0.07, color=INK)
        o_lab = self.bg_label(tex(r"f(0,0)=0", 28, INK).next_to(origin, UR, buff=0.1))
        self.play(FadeIn(origin, scale=0.5), FadeIn(o_lab), run_time=0.8)
        self.play(Indicate(origin, color=INK, scale_factor=1.8), run_time=1.0)
        self.finish_beat()

        # 3) smooth = C^1; the gradient field changes smoothly
        self.beat("smooth")
        self.play(FadeOut(o_lab), run_time=0.4)
        a_tag = label("smooth = continuously differentiable", 26, MUTED)
        a_grad = tex(r"\nabla f(\mathbf x)=\big(2x_1+x_2,\ x_1+x_2\big)^{\top}", 38)
        a_why = row(label("polynomials", 26), tex(r"\Rightarrow", 36), label("continuous", 26),
                    tex(r"\Rightarrow\ f\in\mathcal C^1", 38))
        blk = self.block(a_tag, a_grad, a_why)
        self.cur = blk
        self.show(a_tag, run_time=0.6)
        self.until_phrase("The partial derivatives")
        self.show(a_grad)
        self.until_phrase("are polynomials")
        self.show(a_why[:3])
        self.until_phrase("f is in C one")
        self.show(a_why[3], run_time=0.6)
        self.play(Circumscribe(a_why[3], color=INK), run_time=0.9)
        self.until_phrase("Here is the gradient at many points")
        field = VGroup()
        for x1 in (-2, -1, 0, 1, 2):
            for x2 in (-3, -2, -1, 0, 1, 2, 3):
                g = grad((x1, x2))
                n = float(np.linalg.norm(g))
                if n < 1e-9:
                    continue
                length = min(0.12 * n, 0.75)
                field.add(self.arrow((x1, x2), length * g / n, level_color(n / 9.0), 3))
        field_note = label("arrows: the gradient, coloured by its length", 22, MUTED)
        rest = self.block(field_note, top=blk.get_bottom()[1] - 0.3)
        self.play(LaggedStart(*[GrowArrow(a) for a in field], lag_ratio=0.03), FadeIn(field_note), run_time=2.2)
        self.trash = [rest, field]
        self.finish_beat()

        # 4) greatest increase at (1, 1): two equal steps, different gains
        self.beat("compare")
        self.swap()
        b_tag = label("greatest increase at (1, 1)", 26, MUTED)
        p_dot = Dot(self.pt(P), radius=0.075, color=INK).set_z_index(5)
        # the label in the widest free gap round (1, 1): the arrows there point at 0, 34, 90, 124, 214 and 304 deg
        p_lab = self.bg_label(tex(r"(1,1)", 28, INK).move_to(self.pt(P) + 0.55 * np.array([np.cos(2.94),
                                                                                             np.sin(2.94), 0])))
        st_r = self.arrow(P, (0.55, 0), TEAL, 4)
        st_u = self.arrow(P, (0, 0.55), TEAL, 4)
        gain_r = self.bg_label(tex("+0.31", 26, TEAL).next_to(st_r.get_end(), DOWN, buff=0.1))
        gain_u = self.bg_label(tex("+0.205", 26, TEAL).next_to(st_u.get_end(), RIGHT, buff=0.1))
        steps_note = label("steps of length 0.1, drawn enlarged", 22, MUTED)
        t_r = MathTex(r"f(1.1,\,1)=2.81", r"\quad(+0.31)", font_size=36, color=INK)
        t_u = MathTex(r"f(1,\,1.1)=2.705", r"\quad(+0.205)", font_size=36, color=INK)
        t_r[1].set_color(TEAL)
        t_u[1].set_color(TEAL)
        blk = self.block(b_tag, t_r, t_u, steps_note)
        self.cur = blk
        self.show(b_tag, run_time=0.6)
        self.play(FadeIn(p_dot, scale=0.5), FadeIn(p_lab), level_curve.animate.set_color(BLUE).set_stroke(width=4),
                  tag_level.animate.set_color(BLUE), run_time=1.0)
        self.until_phrase("Take two steps")
        self.until_phrase("To the right")
        self.play(GrowArrow(st_r), FadeIn(t_r, shift=0.1 * UP), FadeIn(gain_r), run_time=0.9)
        self.until_phrase("Upwards")
        self.play(GrowArrow(st_u), FadeIn(t_u, shift=0.1 * UP), FadeIn(gain_u), FadeIn(steps_note), run_time=0.9)
        self.until_phrase("we compare directions of equal length")
        self.play(Indicate(st_r, color=TEAL), Indicate(st_u, color=TEAL), run_time=1.0)
        self.trash = [st_r, st_u, gain_r, gain_u]
        self.finish_beat()

        # 5) the directional derivative as a limit
        self.beat("dirderiv")
        self.swap()
        d_def = MathTex(r"D_{\mathbf v}f(\mathbf x)=", r"\lim_{h\to0}", r"\frac{f(\mathbf x+h\mathbf v)-f(\mathbf x)}{h}",
                        font_size=38, color=INK)
        d_eq = tex(r"=\nabla f(\mathbf x)^{\top}\mathbf v\quad(f\text{ differentiable})", 36)
        blk = self.block(label("directional derivative", 26, MUTED), d_def, d_eq)
        self.cur = blk
        self.show(blk[0], run_time=0.5)
        hv = self.arrow(P, (0.5, 0.4), TEAL, 4)
        hv_t = self.bg_label(tex(r"h\mathbf v", 28, TEAL).next_to(hv.get_end(), RIGHT, buff=0.08))
        self.until_phrase("the change in f")
        self.play(FadeIn(d_def[0]), FadeIn(d_def[2], shift=0.1 * UP), GrowArrow(hv), FadeIn(hv_t), run_time=0.8)
        self.until_phrase("divided by h")
        self.play(Circumscribe(d_def[2], color=INK), run_time=0.9)
        self.until_phrase("as h goes to zero")
        hv_small = self.arrow(P, (0.18, 0.144), TEAL, 4)
        self.play(FadeIn(d_def[1], shift=0.1 * UP), hv.animate.become(hv_small), hv_t.animate.next_to(
            hv_small.get_end(), RIGHT, buff=0.08), run_time=1.0)
        self.until_phrase("it equals the gradient")
        self.show(d_eq)
        self.trash = [hv, hv_t]
        self.finish_beat()

        # 6) the gradient at (1, 1), with its components, drawn at a third of its length
        self.beat("gradient")
        g_val = tex(r"\nabla f(1,1)=(3,\,2)^{\top},\quad \|\nabla f(1,1)\|=\sqrt{3^2+2^2}=\sqrt{13}\approx3.61", 36)
        g_note = label("arrow drawn at 1/3 of its length", 22, MUTED)
        g_arrow = self.arrow(P, ARROW_SCALE * G, ORANGE, 6).set_z_index(3)
        g_lab = tex(r"\nabla f", 30, ORANGE).next_to(g_arrow.get_end(), RIGHT, buff=0.08)
        rest = self.block(g_val, g_note, top=self.cur.get_bottom()[1] - 0.3)
        corner = P + ARROW_SCALE * np.array([G[0], 0])
        comp_x = DashedLine(self.pt(P), self.pt(corner), color=ORANGE, stroke_width=2.5, dash_length=0.06)
        comp_y = DashedLine(self.pt(corner), self.pt(P + ARROW_SCALE * G), color=ORANGE, stroke_width=2.5,
                            dash_length=0.06)
        c3 = self.bg_label(tex("3", 26, ORANGE).next_to(comp_x, DOWN, buff=0.08))
        c2 = self.bg_label(tex("2", 26, ORANGE).next_to(comp_y, RIGHT, buff=0.08))
        self.play(GrowArrow(g_arrow), FadeIn(g_lab), *[FadeOut(m) for m in self.trash], run_time=1.0)
        self.trash = []                                 # the h v arrow of the last beat would crowd the triangle
        self.until_phrase("three to the right")
        self.play(Create(comp_x), FadeIn(c3), run_time=0.7)
        self.until_phrase("two up")
        self.play(Create(comp_y), FadeIn(c2), run_time=0.7)
        self.until_phrase("So its length")
        self.play(FadeIn(g_val, shift=0.1 * UP), Indicate(g_arrow, color=ORANGE), run_time=1.0)
        self.until_phrase("drawn at one third")
        self.play(FadeIn(g_note), run_time=0.6)
        self.trash.extend([rest, comp_x, comp_y, c3, c2])
        self.finish_beat()

        # 7) cos form and the shadow of the gradient on a unit vector v
        self.beat("cosine")
        self.swap()
        c_eq = MathTex(r"\nabla f^{\top}\mathbf v=", r"\|\nabla f\|", r"\,\|\mathbf v\|", r"\,\cos\theta",
                       font_size=40, color=INK)
        c_eq[1].set_color(ORANGE)
        c_eq[2].set_color(GREEN)
        c_unit = row(tex(r"\|\mathbf v\|=1:", 34, GREEN), label("signed length of the shadow of", 24),
                     tex(r"\nabla f", 34, ORANGE), label("on", 24), tex(r"\mathbf v", 34, GREEN))
        blk = self.block(c_eq, c_unit, top=2.25)
        self.cur = blk
        theta = ValueTracker(PI / 3)
        sc = ARROW_SCALE                                           # the shadow is drawn at the arrow's scale

        def v_vec():
            return rot(GHAT, theta.get_value())

        v_arrow = always_redraw(lambda: self.arrow(P, v_vec(), GREEN, 5).set_z_index(4))
        v_lab = always_redraw(lambda: tex(r"\mathbf v", 30, GREEN).move_to(self.pt(P + 1.22 * v_vec())))
        shadow = always_redraw(lambda: Line(self.pt(P), self.pt(P + sc * GN * np.cos(theta.get_value()) * v_vec()),
                                            color=ORANGE, stroke_width=11, stroke_opacity=0.55).set_z_index(2))
        foot = always_redraw(lambda: DashedLine(
            self.pt(P + sc * G), self.pt(P + sc * GN * np.cos(theta.get_value()) * v_vec()),
            color=MUTED, stroke_width=2, dash_length=0.06))
        arc = Angle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + v_vec())), radius=0.42,
                    color=INK, stroke_width=2.5)
        mid = arc.point_from_proportion(0.5)
        arc_lab = tex(r"\theta", 28, INK).move_to(mid + 0.22 * (mid - self.pt(P)) / np.linalg.norm(mid - self.pt(P)))
        self.play(GrowArrow(v_arrow), FadeIn(v_lab), FadeIn(c_eq[0]), run_time=0.8)
        self.add(v_arrow, v_lab)
        self.until_phrase("the length of the gradient")
        self.play(FadeIn(c_eq[1]), Indicate(g_arrow, color=ORANGE), run_time=0.7)
        self.until_phrase("times the length of v")
        self.play(FadeIn(c_eq[2]), run_time=0.6)
        self.until_phrase("times the cosine")
        self.play(FadeIn(c_eq[3]), Create(arc), FadeIn(arc_lab), run_time=0.8)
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
        # the full turn ends before "Pointing right", so each named direction is held while it is spoken
        self.play(theta.animate.set_value(TAU), Create(cos_curve), run_time=max(2.5, self.secs_to("Pointing right")),
                  rate_func=linear)
        self.until_phrase("Pointing right")
        right_th = TAU - np.arctan2(G[1], G[0])           # v = (1, 0): rotation -33.7 deg = 326.3 deg
        up_th = PI / 2 - np.arctan2(G[1], G[0])           # v = (0, 1): 56.3 deg
        self.play(theta.animate.set_value(right_th), run_time=1.0)
        m3 = VGroup(Dot(gx.c2p(np.degrees(right_th), 3), radius=0.06, color=TEAL),
                    tex("3", 26, TEAL).next_to(gx.c2p(np.degrees(right_th), 3), UP, buff=0.08))
        self.play(FadeIn(m3), run_time=0.5)
        self.until_phrase("Pointing up")
        self.play(theta.animate.set_value(TAU + up_th), run_time=1.2)
        m2 = VGroup(Dot(gx.c2p(np.degrees(up_th), 2), radius=0.06, color=TEAL),
                    tex("2", 26, TEAL).next_to(gx.c2p(np.degrees(up_th), 2), RIGHT, buff=0.08))
        self.play(FadeIn(m2), run_time=0.5)
        self.until_phrase("just as our small steps suggested")
        self.play(Indicate(m3, color=TEAL), Indicate(m2, color=TEAL), run_time=1.0)
        self.finish_beat()

        # 9) ascent: the maximum at theta = 0; the unit vector
        self.beat("ascent")
        self.swap()
        e_tag = label("greatest increase", 26, MUTED)
        e_row = MathTex(r"\text{direction of }\nabla f(1,1)=(3,\,2)^{\top},\quad", r"\tfrac{1}{\sqrt{13}}(3,\,2)^{\top}",
                        font_size=34, color=INK)
        e_row[1].set_color(GREEN)
        blk = self.block(e_tag, e_row)
        self.cur = blk
        self.play(theta.animate.set_value(TAU), run_time=1.0)
        mx = VGroup(Dot(gx.c2p(0, GN), radius=0.08, color=ORANGE), Dot(gx.c2p(360, GN), radius=0.08, color=ORANGE))
        self.play(FadeIn(mx, scale=0.5), FadeIn(e_tag), run_time=0.7)
        self.play(Indicate(mx, color=ORANGE, scale_factor=1.8), Indicate(shadow, color=ORANGE), run_time=0.9)
        self.until_phrase("So the direction of greatest increase")
        self.play(FadeIn(e_row[0], shift=0.1 * UP), soft_wiggle(g_arrow), run_time=1.0)
        self.until_phrase("Its unit vector")
        # below the middle of v: at the tip it met the gradient's own label
        u_lab = self.bg_label(tex(r"\tfrac{\nabla f}{\sqrt{13}}", 30, GREEN).next_to(self.pt(P + 0.55 * GHAT),
                                                                                     DOWN + RIGHT, buff=0.12))
        self.play(FadeIn(e_row[1], shift=0.1 * UP), FadeIn(u_lab), Indicate(v_arrow, color=GREEN), run_time=1.0)
        self.trash = [u_lab]
        self.finish_beat()

        # 10) descent: the minimum at 180 degrees; the conditions; no steepest direction at the origin
        self.beat("descent")
        self.swap()
        c_tag = label("greatest decrease", 26, MUTED)
        c_row = tex(r"-\nabla f(1,1)=(-3,\,-2)^{\top}", 38, RED)
        c_gd = label("the direction gradient descent steps in", 24, MUTED)
        c_need = row(label("needs:", 24, MUTED), tex(r"\|\mathbf v\|\ \text{fixed},\quad \nabla f(\mathbf x)\neq0", 34))
        blk = self.block(c_tag, c_row, c_gd, c_need)
        self.cur = blk
        self.show(c_tag, run_time=0.5)
        self.play(theta.animate.set_value(TAU + PI), run_time=1.2)
        mn = Dot(gx.c2p(180, -GN), radius=0.08, color=RED)
        self.play(FadeIn(mn, scale=0.5), run_time=0.5)
        self.until_phrase("minus the gradient, minus three")
        neg_arrow = self.arrow(P, -ARROW_SCALE * G, RED, 6).set_z_index(3)
        self.play(GrowArrow(neg_arrow), FadeIn(c_row, shift=0.1 * UP), run_time=1.0)
        self.until_phrase("the direction gradient descent")
        nxt = Dot(self.pt(P - 0.15 * G), radius=0.06, color=RED)
        self.play(FadeIn(c_gd, shift=0.1 * UP), FadeIn(nxt, scale=0.5), run_time=0.7)
        self.until_phrase("This needs")
        self.show(c_need)
        self.until_phrase("At the origin")
        ring = VGroup(*[self.arrow((0, 0), 0.4 * np.array([np.cos(a), np.sin(a)]), MUTED, 3)
                        for a in np.linspace(0, TAU, 8, endpoint=False)])
        # upper left of the origin: the level values sit along the lower-left diagonal
        ring_t = self.bg_label(tex(r"\nabla f(0,0)=0", 26, MUTED).next_to(self.pt((0, 0)), UP + LEFT, buff=0.45))
        self.play(LaggedStart(*[GrowArrow(a) for a in ring], lag_ratio=0.1), FadeIn(ring_t), run_time=1.0)
        self.trash = [ring, ring_t, nxt]
        self.finish_beat()

        # 11) zero change: v at 90 degrees, the shadow vanishes; alpha (-2, 3)
        self.beat("zero")
        self.swap()
        d_tag = label("no instant change", 26, MUTED)
        d_eq = tex(r"D_{\mathbf v}f(1,1)=3v_1+2v_2=0", 38)
        d_sol = MathTex(r"\mathbf v\neq\mathbf 0:\quad", r"\mathbf v=\alpha\,(-2,\,3)^{\top},\ \alpha\neq0",
                        font_size=38, color=INK)
        d_sol[1].set_color(PURPLE)
        blk = self.block(d_tag, d_eq, d_sol)
        self.cur = blk
        self.show(d_tag, run_time=0.5)
        self.play(theta.animate.set_value(TAU + PI + PI / 2), FadeIn(d_eq, shift=0.1 * UP), run_time=1.4)
        right = always_redraw(lambda: RightAngle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + v_vec())),
                                                 length=0.17, color=INK, stroke_width=2))
        self.play(FadeIn(right), Indicate(g_dot, color=ORANGE, scale_factor=2.0), run_time=0.8)
        self.until_phrase("The nonzero solutions")
        t_dir = np.array([-2.0, 3.0]) / np.sqrt(13)
        z_arrows = VGroup(self.arrow(P, t_dir, PURPLE, 5), self.arrow(P, -t_dir, PURPLE, 5))
        self.play(FadeOut(v_arrow), FadeOut(v_lab), FadeOut(shadow), FadeOut(foot), FadeOut(right), run_time=0.5)
        self.play(FadeIn(d_sol, shift=0.1 * UP), GrowArrow(z_arrows[0]), GrowArrow(z_arrows[1]), run_time=1.0)
        self.until_phrase("the two zeros of the cosine")
        zs = VGroup(Dot(gx.c2p(90, 0), radius=0.08, color=PURPLE), Dot(gx.c2p(270, 0), radius=0.08, color=PURPLE))
        self.play(FadeIn(zs, scale=0.5), run_time=0.5)
        self.play(Indicate(zs, color=PURPLE, scale_factor=1.6), run_time=1.0)
        self.finish_beat()

        # 12) a curve on the level set
        self.beat("curve")
        self.remove(g_dot)
        self.swap()
        self.play(FadeOut(graph), FadeOut(cos_curve), FadeOut(VGroup(mx, mn, zs, m2, m3)), FadeOut(neg_arrow),
                  FadeOut(z_arrows), FadeOut(g_arrow), FadeOut(g_lab), run_time=0.8)
        e_tag = label("a curve on the level set f = 2.5", 26, MUTED)
        e_1 = tex(r"f(\tilde{\mathbf x}(t))=2.5\quad\text{for all } t", 38)
        e_2 = tex(r"\Rightarrow\ \frac{d}{dt}\,f(\tilde{\mathbf x}(t))=0", 38)
        blk = self.block(e_tag, e_1, e_2)
        self.cur = blk
        self.show(e_tag, run_time=0.5)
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
        ch[1].set_color(ORANGE)                         # each factor has the colour of its arrow
        ch[2].set_color(PURPLE)
        ch_2 = row(tex(r"\tilde{\mathbf x}'(t)\neq\mathbf 0\ \Rightarrow\ \tilde{\mathbf x}'(t)\perp"
                       r"\nabla f(\tilde{\mathbf x}(t))", 36))
        ch_note = label("arrows rescaled to one length: directions only", 22, MUTED)
        rest = self.block(ch, ch_2, ch_note, top=self.cur.get_bottom()[1] - 0.3)
        self.trash = [rest]
        vel = always_redraw(lambda: self.arrow(curve_pt(tt.get_value()), DIR_LEN * unit(curve_vel(tt.get_value())),
                                               PURPLE, 5).set_z_index(5))
        gra = always_redraw(lambda: self.arrow(curve_pt(tt.get_value()),
                                               DIR_LEN * unit(grad(curve_pt(tt.get_value()))), ORANGE, 5)
                            .set_z_index(5))
        ra = always_redraw(lambda: RightAngle(
            Line(self.pt(curve_pt(tt.get_value())),
                 self.pt(curve_pt(tt.get_value()) + unit(curve_vel(tt.get_value())))),
            Line(self.pt(curve_pt(tt.get_value())),
                 self.pt(curve_pt(tt.get_value()) + unit(grad(curve_pt(tt.get_value()))))),
            length=0.17, color=INK, stroke_width=2))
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

        # 14) the geometric picture: gradients perpendicular all round; the tangent direction at (1, 1)
        self.beat("meaning")
        self.swap()
        self.remove(vel, gra, ra)
        f_tag = label("the geometric picture", 26, MUTED)
        f_1 = row(tex(r"\nabla f", 36, ORANGE), tex(r"\perp", 36), label("level curves", 26, BLUE))
        f_2 = row(label("tangent line at (1, 1):", 24), tex(r"(1,\,1)^{\top}+s\,(-2,\,3)^{\top},\ s\in\mathbb R",
                                                             36, PURPLE))
        blk = self.block(f_tag, f_1, f_2)
        self.cur = blk
        ring_pts = [curve_pt(t) for t in np.linspace(0, TAU, 10, endpoint=False)[1:]]
        normals = VGroup(*[self.arrow(q, 0.5 * unit(grad(q)), ORANGE, 4) for q in ring_pts])
        tangents = VGroup(*[Line(self.pt(q - 0.28 * unit(curve_vel(t))), self.pt(q + 0.28 * unit(curve_vel(t))),
                                 color=PURPLE, stroke_width=3)
                            for q, t in zip(ring_pts, np.linspace(0, TAU, 10, endpoint=False)[1:])])
        self.show(f_tag, run_time=0.5)
        self.show(f_1)
        self.until_phrase("at every point")
        self.play(LaggedStart(*[GrowArrow(a) for a in normals], lag_ratio=0.12),
                  LaggedStart(*[Create(t) for t in tangents], lag_ratio=0.12), run_time=1.8)
        self.until_phrase("the direction minus two, three")
        tan_line = DashedLine(self.pt(P - 0.75 * np.array([-2, 3])), self.pt(P + 0.75 * np.array([-2, 3])),
                              color=PURPLE, stroke_width=3, dash_length=0.1)
        g_here = self.arrow(P, 0.6 * GHAT, ORANGE, 5)
        ra_here = RightAngle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + unit((-2, 3)))),
                             length=0.17, color=INK, stroke_width=2)
        self.play(Create(tan_line), GrowArrow(g_here), FadeIn(ra_here), FadeIn(f_2, shift=0.1 * UP), run_time=1.2)
        self.trash = [normals, tangents, g_here, ra_here]
        self.finish_beat()

        # 15) the tangent check: f = 2.5 + 2.5 s^2 along the line, in a small graph beside the map
        self.beat("tangent_check")
        self.play(*[FadeOut(m) for m in self.trash], run_time=0.5)
        self.trash = []
        k_1 = tex(r"f\big((1,1)+s(-2,3)\big)=2.5+2.5\,s^2", 36)
        k_2 = tex(r"s=0.2:\quad (0.6,\,1.6),\quad f=2.6", 36)
        rest = self.block(k_1, k_2, top=self.cur.get_bottom()[1] - 0.3)
        self.trash = [rest]
        ss = ValueTracker(0.0)
        line_dot = always_redraw(lambda: Dot(self.pt(P + ss.get_value() * np.array([-2, 3])), radius=0.08,
                                             color=INK).set_z_index(7))
        self.play(FadeOut(mover), FadeIn(line_dot), run_time=0.5)
        # the inset graph: f along the tangent line (a parabola in s) against f along the curve (flat 2.5)
        hx = Axes(x_range=[0, 0.7, 0.2], y_range=[2.4, 3.8, 0.5], x_length=4.2, y_length=2.0, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": False})
        hx.align_to([PL + 0.9, 0, 0], LEFT).align_to([0, -3.35, 0], DOWN)
        h_par = hx.plot(lambda s: 2.5 + 2.5 * s * s, x_range=[0, 0.7], color=INK, stroke_width=3)
        h_flat = Line(hx.c2p(0, 2.5), hx.c2p(0.7, 2.5), color=BLUE, stroke_width=4)
        h_lab = VGroup(tex("s", 26, MUTED).next_to(hx.c2p(0.7, 2.4), RIGHT, buff=0.08),
                       tex("f", 26, MUTED).next_to(hx.c2p(0, 3.8), LEFT, buff=0.08),
                       tex("2.5", 22, MUTED).next_to(hx.c2p(0, 2.5), LEFT, buff=0.08),
                       label("tangent line", 22, INK).move_to(hx.c2p(0.16, 3.5)),       # empty upper left
                       label("level curve", 22, BLUE).next_to(hx.c2p(0.5, 2.5), UP, buff=0.1))
        h_dot = always_redraw(lambda: Dot(hx.c2p(ss.get_value(), 2.5 + 2.5 * ss.get_value() ** 2), radius=0.06,
                                          color=INK))
        self.until_phrase("Along the tangent line")
        self.show(k_1)
        self.until_phrase("a parabola in s")
        self.play(FadeIn(hx), Create(h_par), FadeIn(h_lab[:4]), FadeIn(h_dot), run_time=1.0)
        self.until_phrase("At s equal to zero point two")
        self.play(ss.animate.set_value(0.2), run_time=1.5)
        self.show(k_2)
        self.until_phrase("Only the curve")
        # the curve point with the same parameter: x(s) = (1, 1) + s (-2, 3) + O(s^2). At s = 0.2 the two dots are
        # only 0.03 apart (about 3 px at 1080p, Codex review 2), so both run on to s = 0.6, 0.30 apart
        on_curve = always_redraw(lambda: Dot(self.pt(curve_pt(ss.get_value())), radius=0.08, color=BLUE)
                                 .set_z_index(7))
        h_dot2 = always_redraw(lambda: Dot(hx.c2p(ss.get_value(), 2.5), radius=0.06, color=BLUE))
        self.play(FadeIn(on_curve), FadeIn(h_dot2), Create(h_flat), FadeIn(h_lab[4]), run_time=0.6)
        self.play(ss.animate.set_value(0.6), run_time=1.6)
        s_end = 0.6
        lab_line = self.bg_label(tex(rf"f={2.5 + 2.5 * s_end ** 2:g}", 26, INK).next_to(
            self.pt(P + s_end * np.array([-2, 3])), RIGHT, buff=0.15))
        lab_curve = self.bg_label(tex(r"f=2.5", 26, BLUE).next_to(self.pt(curve_pt(s_end)), LEFT, buff=0.15))
        self.play(FadeIn(lab_line), FadeIn(lab_curve), run_time=0.6)
        self.until_phrase("flat in the graph")
        self.play(Indicate(h_flat, color=BLUE), run_time=1.0)
        self.trash.extend([lab_line, lab_curve, hx, h_par, h_flat, h_lab])
        self.finish_beat()

        # 16) takeaway card, each line with its picture
        self.beat("takeaway")
        self.remove(line_dot, on_curve, h_dot, h_dot2)
        self.swap()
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
        ra_end = RightAngle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + unit((-2, 3)))),
                            length=0.17, color=INK, stroke_width=2)
        self.play(Create(box), FadeIn(conds), run_time=0.9)
        self.until_phrase("the gradient gives the steepest ascent")
        self.play(FadeIn(k1), GrowArrow(g_end), run_time=0.8)
        self.until_phrase("minus the gradient the steepest descent")
        self.play(FadeIn(k2), GrowArrow(n_end), run_time=0.8)
        self.until_phrase("both are perpendicular")
        self.play(FadeIn(k3), FadeIn(ra_end), Circumscribe(level_curve, color=BLUE, stroke_width=3), run_time=1.2)
        self.play(FadeIn(k4), run_time=0.8)
        self.play(Circumscribe(card, color=MUTED), run_time=1.2)
        self.finish_beat()
        self.wait(1.5)
