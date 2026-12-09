"""Narrated worked solution (LMU "Optimization in Machine Learning", WS 2024/25, exercise sheet 1, exercise 1): the
gradient of f(x) = x1^2 + 0.5 x2^2 + x1 x2. A gradient-descent path as the hook; smoothness with the gradient field;
two equal steps that gain differently; the directional derivative as a limit; the gradient (3, 2) at (1, 1) with its
components; the gradient's shadow on a turning unit vector v, whose length traces a cosine; why the cosine's 1 and -1
give steepest ascent and descent (with their conditions); the zero-change directions alpha (-2, 3); a point moving on
the level curve f = 2.5, its velocity as the limit of small steps, and the chain rule (velocity perpendicular to the
gradient); gradients perpendicular to all level curves; the tangent line and f = 2.5 + 2.5 s^2 along it. English
narration (Gemini TTS, voice Sadaltager), 17 beats; reviewed twice by Codex (2026-12-04). Owner's round 1
(2026-12-05): no spoken exercise numbers, more colour, more on screen. Round 2 (2026-12-09): the cosine's 1 and -1
said and shown, a close-up of the first quadrant for parts (b)-(d) and the tangent check, a highlighter that follows
the voice, a velocity beat, the exercise and part in the top right corner.

Steps (from animations/):
    uv run python tools/tts_gemini.py beats narration/optim_gradient.en.json media/narration/optim_gradient/
    uv run python tools/soften_breaths.py media/narration/optim_gradient/
    uv run python tools/level_narration.py media/narration/optim_gradient/
    uv run python tools/non_essential/check_anchors.py scenes/optim_gradient_narrated.py narration/optim_gradient.en.json
    uv run python tools/render_check.py scenes/optim_gradient_narrated.py OptimGradientNarrated
Before the voice exists: uv run python tools/non_essential/draft_narration.py narration/optim_gradient.en.json, then
render with NARRATION_DRAFT=1. Video length follows the narration (about 6 min). Render: about 4 min at -ql, about
10 min at 720p (estimate from the 5 min version, measured 2026-12-04: 3 and 8 min).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, PI, RIGHT, TAU, UR, UP, Angle, Arrow, Axes, Circumscribe, Create, DashedLine, DecimalNumber, Dot,
    FadeIn, FadeOut, GrowArrow, Indicate, LaggedStart, Line, MathTex, Polygon, Rectangle, ReplacementTransform,
    RightAngle, RoundedRectangle, ShowPassingFlash, Succession, SurroundingRectangle, Transform, ValueTracker, VGroup,
    always_redraw,
    linear,
)

from _optim import (BG, BLUE, GREEN, INK, MUTED, ORANGE, PURPLE, RED, TEAL, HouseScene, contour_lines,  # noqa: E402
                    fit, label, level_color, row, tex)
from narration import NarratedScene, soft_wiggle  # noqa: E402

A = np.array([[1.0, 0.5], [0.5, 0.5]])          # f(x) = x^T A x
P = np.array([1.0, 1.0])
G = 2 * A @ P                                   # gradient at (1, 1): (3, 2)
GN = float(np.linalg.norm(G))                   # sqrt(13)
GHAT = G / GN
TDIR = np.array([-2.0, 3.0])                    # the tangent / zero-change direction at (1, 1)
LEVEL = float(P @ A @ P)                        # 2.5
LEVELS = (0.4, 1.2, 2.5, 4.2, 6.5)
XR, YR = (-2.6, 2.6), (-3.9, 3.9)               # full map: the f = 2.5 ellipse reaches x2 = sqrt(10) ~ 3.16
UNIT = 0.9                                      # screen units per data unit (equal aspect: right angles look right)
# the close-up (owner, 2026-12-09: from part (b) on everything happens near (1, 1), small on the full map): twice
# the scale; x1 from -0.9 so labels left of the tangent-check points stay on screen, x2 to 3.3 for the tangent line
ZXR, ZYR, ZUNIT = (-0.9, 2.2), (-0.8, 3.3), 1.8
ARROW_SCALE = 1 / 3                             # the gradient arrow is drawn at one third of its length
DIR_LEN = 0.8                                   # rescaled direction arrows (velocity, gradient), data units
PL = -0.75                                      # left edge of the formula panel
GD_START, GD_STEP, GD_N = np.array([-1.7, 3.1]), 0.6, 9    # the hook's gradient-descent path
EX = "Exercise 1.1"                             # sheet 1, exercise 1: the corner tag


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


def full_tag_pts():
    """Level values where each curve crosses the ray u = (-0.6, -0.8) from the origin (r = sqrt(c / u^T A u)): off
    the axes, so they cannot be read as coordinates, and 0.31 apart vertically (Codex review 2)."""
    u = np.array([-0.6, -0.8])
    return [np.sqrt(c / float(u @ A @ u)) * u for c in LEVELS]


def zoom_tag_pts(a=-0.7, b=3.15):
    """Level values in the close-up, where each curve leaves it: on the column x1 = a for the low levels
    (0.5 x2^2 + a x2 + a^2 = c), on the row x2 = b for the high ones (x1^2 + b x1 + 0.5 b^2 = c). An arc round the
    upper left, away from (1, 1) where everything happens."""
    pts = []
    for c in LEVELS:
        x2 = -a + np.sqrt(2 * c - a * a)
        pts.append((a, x2) if x2 < b - 0.2 else ((-b + np.sqrt(4 * c - b * b)) / 2, b))
    return pts


class View:
    """One framing of the map on the left: axes with names and numbers, level curves with value tags, the origin."""

    def __init__(self, xr, yr, unit_len, left_buff, x_nums, y_nums, tag_pts):
        self.xr, self.yr, self.unit = xr, yr, unit_len
        ax = Axes(x_range=[*xr, 1], y_range=[*yr, 1], x_length=(xr[1] - xr[0]) * unit_len,
                  y_length=(yr[1] - yr[0]) * unit_len, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        ax.to_edge(LEFT, buff=left_buff)
        self.ax = ax
        self.names = VGroup(tex("x_1", 28, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.12),
                            tex("x_2", 28, MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.12))
        # x2 numbers right of the axis, so the level values never sit next to an axis number
        self.nums = VGroup(*[tex(str(k), 26, MUTED).next_to(ax.c2p(k, 0), DOWN, buff=0.1) for k in x_nums],
                           *[tex(str(k), 26, MUTED).next_to(ax.c2p(0, k), RIGHT, buff=0.1) for k in y_nums])
        # level curves coloured from teal (low f) to pink (high f), so "uphill" can be seen (owner, 2026-12-05)
        self.lines = contour_lines(ax, f, xr, yr, LEVELS, n=301, ramp=True, width=2.0)
        self.tags, self.tag_texts = VGroup(), {}
        for j, (c, q) in enumerate(zip(LEVELS, tag_pts)):
            t = label(f"{c:g}", 22, level_color(j / (len(LEVELS) - 1))).move_to(ax.c2p(*q))
            bg = Rectangle(width=t.width + 0.08, height=t.height + 0.08, stroke_width=0, fill_color=BG,
                           fill_opacity=1).move_to(t)
            self.tags.add(VGroup(bg, t))
            self.tag_texts[c] = t
        self.origin = Dot(ax.c2p(0, 0), radius=0.07, color=INK)

    def group(self, tags=True):
        return VGroup(self.ax, self.names, self.nums, *self.lines.values(), *([self.tags] if tags else []),
                      self.origin)

    def window(self, ax):
        """This view's data window drawn on the axes ax (a rectangle)."""
        (x0, x1), (y0, y1) = self.xr, self.yr
        return Polygon(*[ax.c2p(x, y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], color=INK,
                       stroke_width=3)

    def mark_level(self):
        """The level curve through (1, 1) in blue and thicker, its value tag blue."""
        self.lines[LEVEL].set_color(BLUE).set_stroke(width=4)
        self.tag_texts[LEVEL].set_color(BLUE)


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

    def block(self, *rows, top=2.3, buff=0.28):
        """Rows of the formula panel, left-aligned at the panel edge, from y = top down."""
        b = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=buff)
        fit(b, 7.4)
        b.align_to([PL, 0, 0], LEFT).align_to([0, top, 0], UP)
        return b

    def swap(self, run_time=0.6):
        """Fade out the current panel block, everything in self.trash and the highlighter."""
        gone = [m for m in [getattr(self, "cur", None), *self.trash, self.marker] if m is not None]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)
        self.cur, self.trash, self.marker = None, [], None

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

    def hl(self, mob, color=INK, buff=0.07):
        """Animation: the highlighter box moves to mob, the thing the voice is talking about now (owner,
        2026-12-09: "when you talk about something maybe highlight it")."""
        box = SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=2.5)
        box.set_fill(color, opacity=0.12).set_z_index(-1)
        old, self.marker = self.marker, box
        return ReplacementTransform(old, box) if old is not None else Create(box)

    def unhl(self):
        """Animations that fade the highlighter out (none when there is no highlighter)."""
        if self.marker is None:
            return []
        m, self.marker = self.marker, None
        return [FadeOut(m)]

    def part(self, text):
        """Animations that put `text` (exercise and part) into the top right corner (owner, 2026-12-09: "on the
        screen somewhere in the corner mention the exercise number and subnumber"; nothing is said aloud)."""
        new = label(text, 22, MUTED).to_corner(UR, buff=0.3)
        old, self.tag = self.tag, new
        if old is None:
            return [FadeIn(new)]
        return [FadeOut(old, shift=0.15 * UP), FadeIn(new, shift=0.15 * UP)]

    def switch_view(self, new, *keep, tags=True, run_time=1.5):
        """Zoom between the full map and the close-up: a frame marks the close-up's window, then grows to fill the
        map (zoom in) or shrinks back into it (zoom out) while the old curves cross-fade into the new ones.
        keep: animations that move the objects staying on the map to their new place."""
        old = self.view
        close = new if new.unit > old.unit else old
        frame, target = close.window(old.ax), close.window(new.ax)
        shown = new.group(tags)
        self.play(Create(frame), run_time=0.6)
        self.play(FadeOut(self.shown), FadeIn(shown), Transform(frame, target), *keep, run_time=run_time)
        self.play(FadeOut(frame), run_time=0.4)
        self.view, self.ax, self.shown = new, new.ax, shown

    # ---------- the video ----------
    def construct(self):
        self.trash, self.cur, self.marker, self.tag = [], None, None, None
        full = View(XR, YR, UNIT, 0.65, (-2, -1, 1, 2), (-3, -2, -1, 1, 2, 3), full_tag_pts())
        # close-up numbers: no x1 = 2 (it read as "2x1" beside the axis name), no x2 = 3 (the tangent check's label)
        zoom = View(ZXR, ZYR, ZUNIT, 0.36, (1,), (1, 2), zoom_tag_pts())
        self.view, self.ax = full, full.ax
        head = label("The gradient and level curves", 28).to_edge(UP, buff=0.35).align_to([PL, 0, 0], LEFT)
        for p in ("", " (a)", " (b)", " (c)", " (d)", " (e)", " (f)"):
            if label(f"{EX}{p}", 22).to_corner(UR, buff=0.3).get_left()[0] < head.get_right()[0] + 0.25:
                raise ValueError(f"the corner tag {EX}{p!r} would touch the title: shorten one of them")
        lines = full.lines

        # 1) hook: gradient descent zig-zags down the level curves
        self.beat("hook")
        gd = MathTex(r"\mathbf x^{[t+1]}=\mathbf x^{[t]}-\alpha\,", r"\nabla f\big(\mathbf x^{[t]}\big)",
                     font_size=38, color=INK)
        gd_note = label("gradient descent: a step against the gradient, again and again", 24, MUTED)
        hook = self.block(gd, gd_note, top=1.2)
        self.play(FadeIn(head), *self.part(EX), Create(full.ax), FadeIn(full.names), FadeIn(full.nums), run_time=1.2)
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

        # 2) the function, term by term as it is read, and its level curves
        self.beat("function")
        f_tex = MathTex(r"f(x_1,x_2)=", r"x_1^2", r"+\tfrac12\,x_2^2", r"+x_1x_2", font_size=38, color=INK)
        f_tex.next_to(head, DOWN, buff=0.3).align_to([PL, 0, 0], LEFT)
        self.play(FadeIn(f_tex[0], shift=0.1 * UP), run_time=0.6)
        self.until_phrase("x sub one squared")
        self.play(FadeIn(f_tex[1], shift=0.1 * UP), self.hl(f_tex[1]), run_time=0.6)
        self.until_phrase("plus one half")
        self.play(FadeIn(f_tex[2], shift=0.1 * UP), self.hl(f_tex[2]), run_time=0.6)
        self.until_phrase("plus x sub one times")
        self.play(FadeIn(f_tex[3], shift=0.1 * UP), self.hl(f_tex[3]), run_time=0.6)
        self.until_phrase("level curves")
        self.play(*self.unhl(), LaggedStart(*[Indicate(lines[c], color=lines[c][0].get_color(), scale_factor=1.03)
                                              for c in LEVELS], lag_ratio=0.2), run_time=1.6)
        self.until_phrase("each labelled")
        self.play(LaggedStart(*[FadeIn(t) for t in full.tags], lag_ratio=0.15), run_time=1.2)
        self.until_phrase("ellipses around the origin")
        # a bright stroke runs once round each ellipse
        self.play(*[ShowPassingFlash(lines[c].copy().set_stroke(INK, width=5), time_width=0.4) for c in LEVELS],
                  run_time=1.2)
        o_lab = self.bg_label(tex(r"f(0,0)=0", 28, INK).next_to(full.origin, UR, buff=0.1))
        self.play(FadeIn(full.origin, scale=0.5), FadeIn(o_lab), run_time=0.8)
        self.until_phrase("where f is smallest")
        self.play(Indicate(full.origin, color=INK, scale_factor=1.8), Indicate(full.tag_texts[0.4], color=TEAL),
                  run_time=1.0)
        self.shown = full.group()
        self.finish_beat()

        # 3) (a) smooth = C^1; the gradient field changes smoothly
        self.beat("smooth")
        self.play(FadeOut(o_lab), *self.part(f"{EX} (a)"), run_time=0.5)
        a_q = label("is f smooth?", 26, TEAL)
        a_tag = label("smooth = continuously differentiable", 26, TEAL)
        a_grad = MathTex(r"\nabla f(\mathbf x)", r"=\big(", r"2x_1+x_2", r",\ ", r"x_1+x_2", r"\big)^{\top}",
                         font_size=38, color=INK)
        a_grad[0].set_color(ORANGE)
        a_why = row(label("polynomials", 26), tex(r"\Rightarrow", 36), label("continuous", 26),
                    tex(r"\Rightarrow\ f\in\mathcal C^1", 38, TEAL))
        blk = self.block(a_tag, a_grad, a_why)
        self.cur = blk
        a_q.move_to(a_tag, aligned_edge=LEFT)
        self.play(FadeIn(a_q, shift=0.1 * UP), self.hl(a_q, TEAL), run_time=0.6)
        self.until_phrase("smooth means")
        self.play(ReplacementTransform(a_q, a_tag), self.hl(a_tag, TEAL), run_time=0.8)
        self.until_phrase("The partial derivatives")
        self.show(a_grad)
        self.until_phrase("two x sub one plus")
        self.play(self.hl(a_grad[2]), run_time=0.5)
        self.until_phrase("and x sub one plus")
        self.play(self.hl(a_grad[4]), run_time=0.5)
        self.until_phrase("are polynomials")
        self.play(FadeIn(a_why[:3], shift=0.1 * UP), self.hl(a_grad[2:5]), run_time=0.8)
        self.until_phrase("f is in C one")
        self.play(FadeIn(a_why[3], shift=0.1 * UP), self.hl(a_why[3], TEAL), run_time=0.6)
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
        self.play(*self.unhl(), LaggedStart(*[GrowArrow(a) for a in field], lag_ratio=0.03), FadeIn(field_note),
                  run_time=2.2)
        self.trash = [rest, field]
        self.finish_beat()

        # 4) (b) greatest increase at (1, 1): zoom in; two equal steps, different gains
        self.beat("compare")
        self.swap()
        self.play(*self.part(f"{EX} (b)"), run_time=0.5)
        self.switch_view(zoom)
        level_curve, tag_level = zoom.lines[LEVEL], zoom.tag_texts[LEVEL]
        b_tag = label("greatest increase at (1, 1)", 26, ORANGE)
        p_dot = Dot(self.pt(P), radius=0.075, color=INK).set_z_index(5)
        # the label in the widest free gap round (1, 1): the arrows there point at 0, 34, 90, 124, 214 and 304 deg
        p_lab = self.bg_label(tex(r"(1,1)", 28, INK).move_to(self.pt(P) + 0.6 * np.array([np.cos(2.94),
                                                                                            np.sin(2.94), 0])))
        st_r = self.arrow(P, (0.55, 0), TEAL, 4)
        st_u = self.arrow(P, (0, 0.55), TEAL, 4)
        gain_r = self.bg_label(tex("+0.31", 26, TEAL).next_to(st_r.get_end(), DOWN, buff=0.1))
        gain_u = self.bg_label(tex("+0.205", 26, TEAL).next_to(st_u.get_end(), RIGHT, buff=0.1))
        f11 = MathTex(r"f(1,\,1)=", r"2.5", font_size=36, color=INK)
        f11[1].set_color(BLUE)
        steps_note = label("two steps of length 0.1 (drawn enlarged)", 22, MUTED)
        t_r = MathTex(r"\text{right: }f(1.1,\,1)=2.81", r"\quad(+0.31)", font_size=36, color=INK)
        t_u = MathTex(r"\text{up: }f(1,\,1.1)=2.705", r"\quad(+0.205)", font_size=36, color=INK)
        t_r[1].set_color(TEAL)
        t_u[1].set_color(TEAL)
        blk = self.block(b_tag, f11, steps_note, t_r, t_u)
        self.cur = blk
        self.show(b_tag, run_time=0.5)
        self.until_phrase("at one comma one")
        self.play(FadeIn(p_dot, scale=0.5), FadeIn(p_lab), run_time=0.6)
        self.until_phrase("where f is two point five")
        self.play(level_curve.animate.set_color(BLUE).set_stroke(width=4), tag_level.animate.set_color(BLUE),
                  FadeIn(f11, shift=0.1 * UP), self.hl(f11, BLUE), run_time=1.0)
        self.until_phrase("Take two steps")
        self.play(FadeIn(steps_note, shift=0.1 * UP), self.hl(steps_note), run_time=0.6)
        self.until_phrase("To the right")
        self.play(GrowArrow(st_r), FadeIn(t_r, shift=0.1 * UP), FadeIn(gain_r), self.hl(t_r, TEAL), run_time=0.9)
        self.until_phrase("Upwards")
        self.play(GrowArrow(st_u), FadeIn(t_u, shift=0.1 * UP), FadeIn(gain_u), self.hl(t_u, TEAL), run_time=0.9)
        self.until_phrase("So direction matters")
        self.play(self.hl(VGroup(t_r[1], t_u[1]), TEAL), run_time=0.6)
        self.until_phrase("we compare directions of equal length")
        self.play(Indicate(st_r, color=TEAL), Indicate(st_u, color=TEAL), run_time=1.0)
        self.trash = [st_r, st_u, gain_r, gain_u]
        self.finish_beat()

        # 5) (b) the directional derivative as a limit
        self.beat("dirderiv")
        self.swap()
        d_def = MathTex(r"D_{\mathbf v}f(\mathbf x)=", r"\lim_{h\to0}", r"\frac{f(\mathbf x+h\mathbf v)-f(\mathbf x)}{h}",
                        font_size=38, color=INK)
        d_eq = MathTex(r"=", r"\nabla f(\mathbf x)^{\top}", r"\mathbf v", r"\quad(f\text{ differentiable})",
                       font_size=36, color=INK)
        d_eq[1].set_color(ORANGE)
        d_eq[2].set_color(GREEN)
        blk = self.block(label("directional derivative", 26, GREEN), d_def, d_eq)
        self.cur = blk
        self.show(blk[0], run_time=0.5)
        hv = self.arrow(P, (0.5, 0.4), GREEN, 4)
        hv_t = self.bg_label(tex(r"h\mathbf v", 28, GREEN).next_to(hv.get_end(), RIGHT, buff=0.08))
        self.until_phrase("the change in f")
        self.play(FadeIn(d_def[0]), FadeIn(d_def[2], shift=0.1 * UP), GrowArrow(hv), FadeIn(hv_t),
                  self.hl(d_def[2]), run_time=0.8)
        self.until_phrase("divided by h")
        self.play(Circumscribe(d_def[2], color=INK), run_time=0.9)
        self.until_phrase("as h goes to zero")
        hv_small = self.arrow(P, (0.18, 0.144), GREEN, 4)
        self.play(FadeIn(d_def[1], shift=0.1 * UP), self.hl(d_def[1]), hv.animate.become(hv_small),
                  hv_t.animate.next_to(hv_small.get_end(), RIGHT, buff=0.08), run_time=1.0)
        self.until_phrase("it equals the gradient")
        self.play(FadeIn(d_eq, shift=0.1 * UP), self.hl(d_eq[1:3], ORANGE), run_time=0.8)
        self.trash = [hv, hv_t]
        self.finish_beat()

        # 6) (b) the gradient at (1, 1), with its components, drawn at a third of its length
        self.beat("gradient")
        g_val = MathTex(r"\nabla f(1,1)=(3,\,2)^{\top}", font_size=36, color=ORANGE)
        g_len = MathTex(r"\|\nabla f(1,1)\|=\sqrt{3^2+2^2}=", r"\sqrt{13}", r"\approx3.61", font_size=36, color=INK)
        g_len[1].set_color(ORANGE)
        g_note = label("arrow drawn at 1/3 of its length", 22, MUTED)
        g_arrow = self.arrow(P, ARROW_SCALE * G, ORANGE, 6).set_z_index(3)
        g_lab = tex(r"\nabla f", 30, ORANGE).next_to(g_arrow.get_end(), RIGHT, buff=0.08)
        rest = self.block(g_val, g_len, g_note, top=self.cur.get_bottom()[1] - 0.3)
        corner = P + ARROW_SCALE * np.array([G[0], 0])
        comp_x = DashedLine(self.pt(P), self.pt(corner), color=ORANGE, stroke_width=2.5, dash_length=0.06)
        comp_y = DashedLine(self.pt(corner), self.pt(P + ARROW_SCALE * G), color=ORANGE, stroke_width=2.5,
                            dash_length=0.06)
        c3 = self.bg_label(tex("3", 26, ORANGE).next_to(comp_x, DOWN, buff=0.08))
        c2 = self.bg_label(tex("2", 26, ORANGE).next_to(comp_y, RIGHT, buff=0.08))
        self.play(*[FadeOut(m) for m in self.trash], run_time=0.4)
        self.trash = []                                 # the h v arrow of the last beat would crowd the triangle
        self.until_phrase("the gradient is the vector")
        self.play(GrowArrow(g_arrow), FadeIn(g_lab), FadeIn(g_val, shift=0.1 * UP), self.hl(g_val, ORANGE),
                  run_time=1.0)
        self.until_phrase("three to the right")
        self.play(Create(comp_x), FadeIn(c3), run_time=0.7)
        self.until_phrase("two up")
        self.play(Create(comp_y), FadeIn(c2), run_time=0.7)
        self.until_phrase("So its length")
        self.play(FadeIn(g_len, shift=0.1 * UP), self.hl(g_len, ORANGE), Indicate(g_arrow, color=ORANGE), run_time=1.0)
        self.until_phrase("drawn at one third")
        self.play(FadeIn(g_note), self.hl(g_note), run_time=0.6)
        self.trash.extend([rest, comp_x, comp_y, c3, c2])
        self.finish_beat()

        # 7) (b) cos form and the shadow of the gradient on a unit vector v; c_eq stays up to part (d)
        self.beat("cosine")
        self.swap()
        c_eq = MathTex(r"\nabla f^{\top}\mathbf v=", r"\|\nabla f\|", r"\,\|\mathbf v\|", r"\,\cos\theta",
                       font_size=40, color=INK)
        c_eq[1].set_color(ORANGE)
        c_eq[2].set_color(GREEN)
        c_unit = row(tex(r"\|\mathbf v\|=1:", 34, GREEN), label("signed length of the shadow of", 24),
                     tex(r"\nabla f", 34, ORANGE), label("on", 24), tex(r"\mathbf v", 34, GREEN))
        self.block(c_eq, c_unit, top=2.25)
        self.cur = c_unit
        theta = ValueTracker(PI / 3)
        sc = ARROW_SCALE                                           # the shadow is drawn at the arrow's scale

        def v_vec():
            return rot(GHAT, theta.get_value())

        def shadow_line():
            c = np.cos(theta.get_value())                          # orange while f grows along v, red while it falls
            return Line(self.pt(P), self.pt(P + sc * GN * c * v_vec()), color=ORANGE if c >= 0 else RED,
                        stroke_width=11, stroke_opacity=0.55).set_z_index(2)

        v_arrow = always_redraw(lambda: self.arrow(P, v_vec(), GREEN, 5).set_z_index(4))
        v_lab = always_redraw(lambda: tex(r"\mathbf v", 30, GREEN).move_to(self.pt(P + 1.2 * v_vec())))
        shadow = always_redraw(shadow_line)
        foot = always_redraw(lambda: DashedLine(
            self.pt(P + sc * G), self.pt(P + sc * GN * np.cos(theta.get_value()) * v_vec()),
            color=MUTED, stroke_width=2, dash_length=0.06))
        arc = Angle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + v_vec())), radius=0.5,
                    color=INK, stroke_width=2.5)
        mid = arc.point_from_proportion(0.5)
        arc_lab = tex(r"\theta", 28, INK).move_to(mid + 0.22 * (mid - self.pt(P)) / np.linalg.norm(mid - self.pt(P)))
        self.play(GrowArrow(v_arrow), FadeIn(v_lab), FadeIn(c_eq[0]), self.hl(c_eq[0]), run_time=0.8)
        self.add(v_arrow, v_lab)
        self.until_phrase("the length of the gradient")
        self.play(FadeIn(c_eq[1]), self.hl(c_eq[1], ORANGE), Indicate(g_arrow, color=ORANGE), run_time=0.7)
        self.until_phrase("times the length of v")
        self.play(FadeIn(c_eq[2]), self.hl(c_eq[2], GREEN), Indicate(v_arrow, color=GREEN), run_time=0.7)
        self.until_phrase("times the cosine")
        self.play(FadeIn(c_eq[3]), self.hl(c_eq[3]), Create(arc), FadeIn(arc_lab), run_time=0.8)
        self.until_phrase("For a unit vector v")
        self.play(FadeIn(c_unit, shift=0.1 * UP), self.hl(c_unit, GREEN), run_time=0.8)
        self.play(Create(foot), Create(shadow), run_time=1.0)
        self.play(soft_wiggle(c_unit[2]), run_time=1.0)
        self.finish_beat()

        # 8) (b) sweep: v turns once around, the shadow and the graph follow a cosine (orange above 0, red below)
        self.beat("sweep")
        gx = Axes(x_range=[0, 360, 90], y_range=[-4.2, 4.2, 2], x_length=5.6, y_length=2.4, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": False})
        gx.align_to([PL + 0.75, 0, 0], LEFT).align_to([0, -3.4, 0], DOWN)
        g_title = tex(r"D_{\mathbf v}f(1,1)\ \text{ for }\|\mathbf v\|=1", 30).next_to(gx, UP, buff=0.12)
        g_title.align_to(gx, LEFT)
        guides = VGroup(*[DashedLine(gx.c2p(0, s * GN), gx.c2p(360, s * GN), color=col, stroke_width=1.5,
                                     dash_length=0.07) for s, col in ((1, ORANGE), (-1, RED))])
        g_ylab = VGroup(tex(r"\sqrt{13}", 26, ORANGE).next_to(gx.c2p(0, GN), LEFT, buff=0.1),
                        tex(r"-\sqrt{13}", 26, RED).next_to(gx.c2p(0, -GN), LEFT, buff=0.1))
        vticks = VGroup(*[Line(gx.c2p(d, -0.25), gx.c2p(d, 0.25), color=MUTED, stroke_width=1.5)
                          for d in (90, 180, 270, 360)])
        g_xlab = VGroup(*[tex(rf"{d}^\circ", 24, MUTED).next_to(gx.c2p(d, -4.2), DOWN, buff=0.06)
                          for d in (0, 90, 180, 270, 360)])
        th_lab = tex(r"\theta", 28, MUTED).next_to(gx.x_axis.get_end(), RIGHT, buff=0.1)

        def cos_piece(a, b, col):
            return gx.plot(lambda d: GN * np.cos(np.radians(d)), x_range=[a, b], color=col, stroke_width=3)

        cos_curve = VGroup(cos_piece(0, 90, ORANGE), cos_piece(90, 270, RED), cos_piece(270, 360, ORANGE))
        g_dot = always_redraw(lambda: Dot(gx.c2p(np.degrees(theta.get_value()) % 360.0001,
                                                 GN * np.cos(theta.get_value())), radius=0.06, color=INK))
        graph = VGroup(gx, g_title, guides, g_ylab, vticks, g_xlab, th_lab)
        self.play(Indicate(v_arrow, color=GREEN), self.hl(c_unit[0], GREEN), run_time=1.0)
        self.until_phrase("with theta the rotation angle")
        self.play(Indicate(arc, color=INK), Indicate(arc_lab, color=INK, scale_factor=1.5), self.hl(c_eq[3]),
                  run_time=1.2)
        self.until_phrase("The shadow, and the graph")
        self.play(FadeOut(arc), FadeOut(arc_lab), theta.animate.set_value(0), *self.unhl(), run_time=0.8)
        self.play(FadeIn(graph), run_time=0.6)
        self.add(g_dot)
        # the full turn ends before "Pointing right", so each named direction is held while it is spoken
        self.play(theta.animate.set_value(TAU),
                  Succession(Create(cos_curve[0], run_time=1, rate_func=linear),
                             Create(cos_curve[1], run_time=2, rate_func=linear),
                             Create(cos_curve[2], run_time=1, rate_func=linear)),
                  run_time=max(2.5, self.secs_to("Pointing right")), rate_func=linear)
        self.until_phrase("Pointing right")
        right_th = TAU - np.arctan2(G[1], G[0])           # v = (1, 0): rotation -33.7 deg = 326.3 deg
        up_th = PI / 2 - np.arctan2(G[1], G[0])           # v = (0, 1): 56.3 deg
        self.play(theta.animate.set_value(right_th), run_time=1.0)
        m3 = VGroup(Dot(gx.c2p(np.degrees(right_th), 3), radius=0.06, color=TEAL),
                    tex("3", 26, TEAL).next_to(gx.c2p(np.degrees(right_th), 3), LEFT, buff=0.1))   # above: the guide
        self.play(FadeIn(m3), run_time=0.5)
        self.until_phrase("Pointing up")
        self.play(theta.animate.set_value(TAU + up_th), run_time=1.2)
        m2 = VGroup(Dot(gx.c2p(np.degrees(up_th), 2), radius=0.06, color=TEAL),
                    tex("2", 26, TEAL).next_to(gx.c2p(np.degrees(up_th), 2), RIGHT, buff=0.08))
        self.play(FadeIn(m2), run_time=0.5)
        self.until_phrase("just as our small steps suggested")
        # rate times step length is the gain of the steps of length 0.1 from part (b)'s start
        s_rec = MathTex(r"0.1\cdot3=0.3\approx", r"0.31", r",\qquad 0.1\cdot2=0.2\approx", r"0.205",
                        font_size=34, color=INK)
        s_rec[1].set_color(TEAL)
        s_rec[3].set_color(TEAL)
        recap = self.block(label("the small steps:", 22, MUTED), s_rec, top=c_unit.get_bottom()[1] - 0.35, buff=0.12)
        self.play(FadeIn(recap, shift=0.1 * UP), self.hl(s_rec, TEAL), Indicate(m3, color=TEAL),
                  Indicate(m2, color=TEAL), run_time=1.0)
        self.trash = [recap]
        self.finish_beat()

        # 9) (b) ascent: a cosine is at most 1, and 1 only at theta = 0
        self.beat("ascent")
        self.swap()
        a1 = MathTex(r"\cos\theta\le1", r",\quad\cos\theta=1\ \text{only at}\ \theta=0", font_size=36, color=INK)
        a2 = MathTex(r"\text{largest rate: }", r"\sqrt{13}", r"\cdot 1", r"=\sqrt{13}", font_size=36, color=INK)
        a2[1].set_color(ORANGE)
        a3 = MathTex(r"\text{direction }\nabla f(1,1)=(3,\,2)^{\top},\quad", r"\text{unit }\tfrac{1}{\sqrt{13}}(3,\,2)^{\top}",
                     font_size=34, color=INK)
        a3[1].set_color(GREEN)
        rows = self.block(a1, a2, a3, top=c_eq.get_bottom()[1] - 0.3, buff=0.22)
        self.cur = rows
        self.play(FadeIn(a1[0], shift=0.1 * UP), self.hl(c_eq[3]), run_time=0.7)
        self.play(Indicate(guides[0], color=ORANGE), Indicate(g_ylab[0], color=ORANGE), run_time=1.0)
        self.until_phrase("equals one only at theta equal to zero")
        mx = VGroup(Dot(gx.c2p(0, GN), radius=0.08, color=ORANGE), Dot(gx.c2p(360, GN), radius=0.08, color=ORANGE))
        self.play(FadeIn(a1[1], shift=0.1 * UP), self.hl(a1), theta.animate.set_value(TAU), run_time=1.2)
        self.play(FadeIn(mx, scale=0.5), run_time=0.5)
        self.until_phrase("where v points along the gradient")
        self.play(Indicate(shadow, color=ORANGE), soft_wiggle(g_arrow), run_time=1.0)
        self.until_phrase("So the largest rate")
        self.play(FadeIn(a2, shift=0.1 * UP), self.hl(a2, ORANGE), Indicate(mx, color=ORANGE, scale_factor=1.8),
                  run_time=1.0)
        self.until_phrase("The direction of greatest increase")
        self.play(FadeIn(a3[0], shift=0.1 * UP), self.hl(a3[0], ORANGE), soft_wiggle(g_arrow), run_time=1.0)
        self.until_phrase("its unit vector")
        # below the middle of v: at the tip it met the gradient's own label
        u_lab = self.bg_label(tex(r"\tfrac{\nabla f}{\sqrt{13}}", 30, GREEN).next_to(self.pt(P + 0.55 * GHAT),
                                                                                     DOWN + RIGHT, buff=0.12))
        self.play(FadeIn(a3[1], shift=0.1 * UP), FadeIn(u_lab), self.hl(a3[1], GREEN),
                  Indicate(v_arrow, color=GREEN), run_time=1.0)
        self.trash = [u_lab]
        self.finish_beat()

        # 10) (c) descent: a cosine is at least -1, and -1 only at 180 degrees; the conditions; the origin
        self.beat("descent")
        self.swap()
        self.play(*self.part(f"{EX} (c)"), run_time=0.5)
        e1 = MathTex(r"\cos\theta\ge-1", r",\quad\cos\theta=-1\ \text{only at}\ \theta=180^\circ", font_size=36,
                     color=INK)
        e2 = MathTex(r"\text{greatest decrease: }", r"{-}\nabla f(1,1)=(-3,\,-2)^{\top}", font_size=36, color=INK)
        e2[1].set_color(RED)
        e3 = row(label("needs:", 24, MUTED), tex(r"\|\mathbf v\|\ \text{fixed},", 34), tex(r"\nabla f(\mathbf x)\neq0", 34),
                 buff=0.25)
        rows = self.block(e1, e2, e3, top=c_eq.get_bottom()[1] - 0.3, buff=0.22)
        self.cur = rows
        self.play(FadeIn(e1[0], shift=0.1 * UP), self.hl(c_eq[3]), run_time=0.7)
        self.play(Indicate(guides[1], color=RED), Indicate(g_ylab[1], color=RED), run_time=1.0)
        self.until_phrase("equals minus one only at")
        mn = Dot(gx.c2p(180, -GN), radius=0.08, color=RED)
        self.play(FadeIn(e1[1], shift=0.1 * UP), self.hl(e1), theta.animate.set_value(TAU + PI), run_time=1.4)
        self.play(FadeIn(mn, scale=0.5), run_time=0.5)
        self.until_phrase("where v points against the gradient")
        self.play(Indicate(v_arrow, color=GREEN), Indicate(shadow, color=RED), run_time=1.0)
        self.until_phrase("minus the gradient, minus three")
        neg_arrow = self.arrow(P, -ARROW_SCALE * G, RED, 6).set_z_index(3)
        self.play(GrowArrow(neg_arrow), FadeIn(e2, shift=0.1 * UP), self.hl(e2, RED), run_time=1.0)
        self.until_phrase("the direction gradient descent")
        nxt = Dot(self.pt(P - 0.15 * G), radius=0.06, color=RED)
        # right of the dot: below it lies the -grad f arrow's shaft
        nxt_t = self.bg_label(label("next gradient-descent point", 20, RED).next_to(nxt, RIGHT, buff=0.12)
                              .shift(0.12 * DOWN))
        self.play(FadeIn(nxt, scale=0.5), FadeIn(nxt_t), run_time=0.7)
        self.until_phrase("This needs")
        self.play(FadeIn(e3, shift=0.1 * UP), self.hl(e3[1]), run_time=0.8)
        self.until_phrase("and a nonzero gradient")
        self.play(self.hl(e3[2], ORANGE), Indicate(g_arrow, color=ORANGE), run_time=0.8)
        self.until_phrase("At the origin")
        ring = VGroup(*[self.arrow((0, 0), 0.3 * np.array([np.cos(a), np.sin(a)]), MUTED, 3)
                        for a in np.linspace(0, TAU, 8, endpoint=False)])
        ring_t = self.bg_label(tex(r"\nabla f(0,0)=0", 26, MUTED).next_to(self.pt((0, 0)), DOWN, buff=0.7))
        self.play(*self.unhl(), FadeOut(nxt_t), LaggedStart(*[GrowArrow(a) for a in ring], lag_ratio=0.1),
                  FadeIn(ring_t), run_time=1.0)
        self.trash = [ring, ring_t, nxt]
        self.finish_beat()

        # 11) (d) zero change: v turns to 90 degrees from the gradient, the shadow vanishes; alpha (-2, 3)
        self.beat("zero")
        self.swap()
        self.play(*self.part(f"{EX} (d)"), run_time=0.5)
        d_eq = MathTex(r"D_{\mathbf v}f(1,1)=", r"3", r"v_1", r"+", r"2", r"v_2", r"=0", font_size=38, color=INK)
        for k in (1, 4):
            d_eq[k].set_color(ORANGE)                   # the gradient's components
        for k in (2, 5):
            d_eq[k].set_color(GREEN)
        d_sol = MathTex(r"\mathbf v\neq\mathbf 0:\quad", r"\mathbf v=\alpha\,(-2,\,3)^{\top}", r",\ \alpha\neq0",
                        font_size=38, color=INK)
        d_sol[1].set_color(PURPLE)
        d_cos = MathTex(r"\cos\theta=0\ \text{at}\ \theta=90^\circ,\ 270^\circ", font_size=36, color=PURPLE)
        # no title row: four rows under c_eq would reach the graph's title
        rows = self.block(d_eq, d_sol, d_cos, top=c_eq.get_bottom()[1] - 0.3, buff=0.22)
        self.cur = rows
        # v turns while the question is asked: the shadow shrinks to nothing
        self.play(self.hl(c_eq[3], PURPLE), theta.animate.set_value(TAU + PI + PI / 2),
                  run_time=max(1.5, self.secs_to("That means")))
        right = always_redraw(lambda: RightAngle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + v_vec())),
                                                 length=0.2, color=INK, stroke_width=2))
        self.until_phrase("That means")
        self.play(FadeIn(d_eq, shift=0.1 * UP), self.hl(d_eq[0]), run_time=0.8)
        self.until_phrase("three v sub one")
        self.play(self.hl(d_eq[1:6], ORANGE), Indicate(g_arrow, color=ORANGE), run_time=0.8)
        self.until_phrase("equals zero")
        self.play(FadeIn(right), self.hl(d_eq[6]), Indicate(g_dot, color=PURPLE, scale_factor=2.0), run_time=0.8)
        self.until_phrase("The nonzero solutions")
        t_dir = unit(TDIR)
        z_arrows = VGroup(self.arrow(P, t_dir, PURPLE, 5), self.arrow(P, -t_dir, PURPLE, 5))
        self.play(FadeOut(v_arrow), FadeOut(v_lab), FadeOut(shadow), FadeOut(foot), FadeOut(right), run_time=0.5)
        self.play(FadeIn(d_sol[:2], shift=0.1 * UP), self.hl(d_sol[1], PURPLE), GrowArrow(z_arrows[0]),
                  GrowArrow(z_arrows[1]), run_time=1.0)
        self.until_phrase("with alpha not zero")
        self.play(FadeIn(d_sol[2], shift=0.1 * UP), self.hl(d_sol[2]), run_time=0.6)
        self.until_phrase("the two zeros of the cosine")
        zs = VGroup(Dot(gx.c2p(90, 0), radius=0.08, color=PURPLE), Dot(gx.c2p(270, 0), radius=0.08, color=PURPLE))
        self.play(FadeIn(d_cos, shift=0.1 * UP), self.hl(c_eq[3], PURPLE), FadeIn(zs, scale=0.5), run_time=0.8)
        self.play(Indicate(zs, color=PURPLE, scale_factor=1.6), run_time=1.0)
        self.finish_beat()

        # 12) (e) a curve on the level set: zoom out, a point runs once round, f stays 2.5
        self.beat("curve")
        self.remove(g_dot)
        self.swap()
        self.play(FadeOut(graph), FadeOut(cos_curve), FadeOut(VGroup(mx, mn, zs, m2, m3)), FadeOut(neg_arrow),
                  FadeOut(z_arrows), FadeOut(g_arrow), FadeOut(g_lab), FadeOut(c_eq), FadeOut(p_lab),
                  *self.part(f"{EX} (e)"), run_time=0.8)
        full.mark_level()
        self.switch_view(full, p_dot.animate.move_to(full.ax.c2p(*P)))
        e_tag = label("a curve on the level set f = 2.5", 26, BLUE)
        e_1 = tex(r"f(\tilde{\mathbf x}(t))=2.5\quad\text{for all } t", 38)
        tt = ValueTracker(0.0)
        t_num = DecimalNumber(0, num_decimal_places=2, font_size=34, color=INK)
        t_num.add_updater(lambda m: m.set_value(tt.get_value()))
        f_num = DecimalNumber(LEVEL, num_decimal_places=2, font_size=34, color=BLUE)
        f_num.add_updater(lambda m: m.set_value(f(*curve_pt(tt.get_value()))))
        readout = row(tex("t=", 34), t_num, tex(r"f(\tilde{\mathbf x}(t))=", 34), f_num)
        readout[2].shift(0.5 * RIGHT)                   # a gap between the two readouts
        readout[3].shift(0.5 * RIGHT)
        e_2 = tex(r"\Rightarrow\ \frac{d}{dt}\,f(\tilde{\mathbf x}(t))=0", 38)
        blk = self.block(e_tag, e_1, readout, e_2)
        self.cur = blk
        mover = always_redraw(lambda: Dot(self.pt(curve_pt(tt.get_value())), radius=0.08, color=INK).set_z_index(6))
        m_lab = always_redraw(lambda: tex(r"\tilde{\mathbf x}(t)", 28, INK).next_to(
            self.pt(curve_pt(tt.get_value())), RIGHT, buff=0.12).add_background_rectangle(color=BG, opacity=1,
                                                                                         buff=0.03))
        self.play(FadeIn(e_tag, shift=0.1 * UP), FadeIn(e_1, shift=0.1 * UP), FadeIn(mover), FadeIn(m_lab),
                  self.hl(e_1, BLUE), run_time=0.8)
        self.until_phrase("Think of t as time")
        self.play(FadeIn(readout, shift=0.1 * UP), self.hl(readout[:2]), run_time=0.6)
        self.until_phrase("a point that moves")
        self.play(tt.animate.set_value(TAU), run_time=max(2.0, self.secs_to("never changes")), rate_func=linear)
        self.until_phrase("never changes")
        self.play(self.hl(readout[2:], BLUE), Indicate(f_num, color=BLUE), run_time=0.8)
        self.until_phrase("so its derivative in t is zero")
        t_num.clear_updaters()
        f_num.clear_updaters()
        tt.set_value(0.0)                              # the same point, (1, 1)
        self.play(FadeIn(e_2, shift=0.1 * UP), self.hl(e_2), run_time=0.8)
        self.finish_beat()

        # 13) (e) the velocity: the step to x(t + dt) over dt, as dt shrinks, turns into the tangent direction
        self.beat("velocity")
        v_def = MathTex(r"\tilde{\mathbf x}'(t)", r"=\lim_{\Delta t\to0}",
                        r"\frac{\tilde{\mathbf x}(t+\Delta t)-\tilde{\mathbf x}(t)}{\Delta t}", font_size=38, color=INK)
        v_def[0].set_color(PURPLE)
        v_def[2].set_color(TEAL)
        dt = ValueTracker(1.0)
        dt_num = DecimalNumber(1.0, num_decimal_places=2, font_size=32, color=TEAL)
        dt_num.add_updater(lambda m: m.set_value(dt.get_value()))
        dt_row = row(tex(r"\Delta t=", 32, TEAL), dt_num)
        rest = self.block(v_def, dt_row, top=blk.get_bottom()[1] - 0.35, buff=0.2)

        def b_pt():
            return curve_pt(dt.get_value())

        def secant():
            d = unit(b_pt() - P)
            far = max(2.2, float(np.linalg.norm(b_pt() - P)) + 0.6)
            return DashedLine(self.pt(P - 1.4 * d), self.pt(P + far * d), color=TEAL, stroke_width=2,
                              dash_length=0.08)

        b_dot = always_redraw(lambda: Dot(self.pt(b_pt()), radius=0.07, color=TEAL).set_z_index(6))
        chord = always_redraw(lambda: Arrow(self.pt(P), self.pt(b_pt()), buff=0, color=TEAL, stroke_width=4,
                                            tip_length=0.16, max_tip_length_to_length_ratio=0.3).set_z_index(5))
        sec = always_redraw(secant)
        b_lab = always_redraw(lambda: tex(r"\tilde{\mathbf x}(t+\Delta t)", 26, TEAL).next_to(
            self.pt(b_pt()), LEFT, buff=0.12).add_background_rectangle(color=BG, opacity=1, buff=0.03))
        vel = always_redraw(lambda: self.arrow(curve_pt(tt.get_value()), DIR_LEN * unit(curve_vel(tt.get_value())),
                                               PURPLE, 5).set_z_index(5))
        vel_lab = self.bg_label(tex(r"\tilde{\mathbf x}'(t)", 28, PURPLE).next_to(
            self.pt(P + DIR_LEN * unit(TDIR)), RIGHT, buff=0.1))
        self.play(FadeIn(v_def[0], shift=0.1 * UP), self.hl(v_def[0], PURPLE), Indicate(mover, color=INK,
                                                                                         scale_factor=1.8),
                  run_time=0.8)
        self.until_phrase("is the limit")
        self.play(FadeIn(v_def[1], shift=0.1 * UP), self.hl(v_def[1]), run_time=0.6)
        self.until_phrase("the step from")
        self.play(FadeIn(b_dot), FadeIn(b_lab), GrowArrow(chord), Create(sec), run_time=1.0)
        self.until_phrase("divided by delta t")
        self.play(FadeIn(v_def[2], shift=0.1 * UP), FadeIn(dt_row), self.hl(v_def[2], TEAL), run_time=0.8)
        self.until_phrase("as delta t goes to zero")
        self.play(self.hl(v_def[1]), run_time=0.5)
        # the step shrinks through "The shorter the step, ..." and the secant turns into the tangent
        self.play(dt.animate.set_value(0.04), run_time=max(2.0, self.secs_to("So the velocity is tangent")))
        self.until_phrase("So the velocity is tangent")
        sec.clear_updaters()                            # else the redraw turns it back to teal after the recolour
        self.play(FadeOut(chord), FadeOut(b_dot), FadeOut(b_lab), GrowArrow(vel), FadeIn(vel_lab),
                  sec.animate.set_color(PURPLE), self.hl(v_def[0], PURPLE), run_time=1.0)
        self.until_phrase("it points the way the point moves")
        self.play(FadeOut(vel_lab), FadeOut(sec), FadeOut(m_lab), tt.animate.set_value(0.5), run_time=1.6)
        dt_num.clear_updaters()
        self.trash = [rest]
        self.finish_beat()

        # 14) (e) chain rule: the directional derivative along the velocity is 0, so velocity is perpendicular
        self.beat("chain")
        self.swap()
        ch = MathTex(r"\frac{d}{dt}f(\tilde{\mathbf x}(t))=", r"\nabla f(\tilde{\mathbf x}(t))^{\top}",
                     r"\,\tilde{\mathbf x}'(t)", font_size=36, color=INK)
        ch[1].set_color(ORANGE)                         # each factor has the colour of its arrow
        ch[2].set_color(PURPLE)
        ch_d = MathTex(r"=D_{\tilde{\mathbf x}'(t)}f(\tilde{\mathbf x}(t))", r"=0", font_size=36, color=INK)
        ch_dl = label("the directional derivative along the velocity", 22, MUTED)
        ch_2 = tex(r"\tilde{\mathbf x}'(t)\neq\mathbf 0\ \Rightarrow\ \tilde{\mathbf x}'(t)\perp"
                   r"\nabla f(\tilde{\mathbf x}(t))", 36)
        ch_note = label("both arrows drawn at one length: directions only", 22, MUTED)
        blk = self.block(ch, ch_d, ch_dl, ch_2, ch_note)
        self.cur = blk
        gra = always_redraw(lambda: self.arrow(curve_pt(tt.get_value()),
                                               DIR_LEN * unit(grad(curve_pt(tt.get_value()))), ORANGE, 5)
                            .set_z_index(5))
        ra = always_redraw(lambda: RightAngle(
            Line(self.pt(curve_pt(tt.get_value())),
                 self.pt(curve_pt(tt.get_value()) + unit(curve_vel(tt.get_value())))),
            Line(self.pt(curve_pt(tt.get_value())),
                 self.pt(curve_pt(tt.get_value()) + unit(grad(curve_pt(tt.get_value()))))),
            length=0.17, color=INK, stroke_width=2))
        self.play(FadeIn(ch[0], shift=0.1 * UP), self.hl(ch[0]), run_time=0.7)
        self.until_phrase("the gradient at x tilde of t")
        self.play(FadeIn(ch[1], shift=0.1 * UP), self.hl(ch[1], ORANGE), FadeIn(gra), run_time=0.8)
        self.until_phrase("times the velocity")
        self.play(FadeIn(ch[2], shift=0.1 * UP), self.hl(ch[2], PURPLE), Indicate(vel, color=PURPLE), run_time=0.8)
        self.until_phrase("That is the directional derivative")
        self.play(FadeIn(ch_d[0], shift=0.1 * UP), FadeIn(ch_dl), self.hl(ch_d[0]), run_time=0.8)
        self.until_phrase("and it must be zero")
        self.play(FadeIn(ch_d[1], shift=0.1 * UP), self.hl(ch_d[1]), run_time=0.6)
        self.until_phrase("So the velocity is a zero-change direction")
        self.play(Indicate(vel, color=PURPLE), run_time=0.8)
        self.until_phrase("wherever it is not zero")
        self.play(FadeIn(ra), FadeIn(ch_2, shift=0.1 * UP), self.hl(ch_2), run_time=0.8)
        # most of a lap at constant speed back to (1, 1), the note on the way
        t1, t2 = self.secs_to("Both arrows are drawn"), 4.0
        span = TAU - 0.5
        self.play(tt.animate.set_value(0.5 + span * t1 / (t1 + t2)), run_time=t1, rate_func=linear)
        self.play(FadeIn(ch_note), self.hl(ch_note), tt.animate.set_value(TAU), run_time=t2, rate_func=linear)
        self.finish_beat()

        # 15) (f) the geometric picture: gradients perpendicular to every level curve; the tangent at (1, 1)
        self.beat("meaning")
        self.swap()
        self.remove(vel, gra, ra)
        self.play(*self.part(f"{EX} (f)"), run_time=0.5)
        f_tag = label("the geometric picture", 26, MUTED)
        f_1 = row(tex(r"\nabla f", 36, ORANGE), tex(r"\perp", 36), label("level curves", 26, BLUE))
        f_2 = row(label("tangent line at (1, 1):", 24), tex(r"(1,\,1)^{\top}+s\,(-2,\,3)^{\top},\ s\in\mathbb R",
                                                             36, PURPLE))
        f_3 = row(label("from (d):", 22, MUTED), tex(r"\mathbf v=\alpha\,(-2,\,3)^{\top}", 32, PURPLE))
        blk = self.block(f_tag, f_1, f_2, f_3)
        self.cur = blk
        ring_ts = np.linspace(0, TAU, 10, endpoint=False)[1:]
        normals = VGroup(*[self.arrow(curve_pt(t), 0.5 * unit(grad(curve_pt(t))), ORANGE, 4) for t in ring_ts])
        tangents = VGroup(*[Line(self.pt(curve_pt(t) - 0.28 * unit(curve_vel(t))),
                                 self.pt(curve_pt(t) + 0.28 * unit(curve_vel(t))), color=PURPLE, stroke_width=3)
                            for t in ring_ts])
        # normals on the next level curves too ("the level curves", plural): f = c is the f = 2.5 curve scaled
        others = VGroup()
        for c, ts in ((1.2, np.linspace(0, TAU, 6, endpoint=False) + 0.3),
                      (4.2, np.linspace(0, TAU, 10, endpoint=False) + 0.2)):
            for t in ts:
                q = np.sqrt(c / LEVEL) * curve_pt(t)
                if abs(q[0]) < XR[1] - 0.4 and abs(q[1]) < YR[1] - 0.4:
                    others.add(self.arrow(q, 0.4 * unit(grad(q)), ORANGE, 3))
        self.play(FadeIn(f_tag, shift=0.1 * UP), FadeIn(f_1, shift=0.1 * UP), self.hl(f_1), run_time=0.8)
        self.until_phrase("at every point")
        self.play(LaggedStart(*[GrowArrow(a) for a in normals], lag_ratio=0.12),
                  LaggedStart(*[Create(t) for t in tangents], lag_ratio=0.12), run_time=1.6)
        self.play(LaggedStart(*[GrowArrow(a) for a in others], lag_ratio=0.08), run_time=1.0)
        self.until_phrase("the direction minus two, three")
        tan_line = DashedLine(self.pt(P - 0.75 * TDIR), self.pt(P + 0.75 * TDIR), color=PURPLE, stroke_width=3,
                              dash_length=0.1)
        g_here = self.arrow(P, 0.6 * GHAT, ORANGE, 5)
        ra_here = RightAngle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + unit(TDIR))),
                             length=0.17, color=INK, stroke_width=2)
        self.play(FadeOut(others), Create(tan_line), GrowArrow(g_here), FadeIn(ra_here), FadeIn(f_2, shift=0.1 * UP),
                  self.hl(f_2, PURPLE), run_time=1.2)
        self.until_phrase("found a moment ago")
        self.play(FadeIn(f_3, shift=0.1 * UP), self.hl(f_3, PURPLE), run_time=0.7)
        self.until_phrase("is the tangent direction")
        self.play(Indicate(tan_line, color=PURPLE), Indicate(p_dot, color=INK, scale_factor=1.8), run_time=1.0)
        self.trash = [normals, tangents, g_here, ra_here]
        self.finish_beat()

        # 16) (f) the tangent check, zoomed in again: f = 2.5 + 2.5 s^2 along the line, in a small graph
        self.beat("tangent_check")
        self.play(*[FadeOut(m) for m in [*self.trash, mover, f_3]], *self.unhl(), run_time=0.5)
        blk.remove(f_3)                                 # else the panel's fade-out later brings it back for a moment
        self.trash = []
        # the close-up's window: s from -0.55 to 0.72 keeps the line inside x1 > -0.9, x2 < 3.3
        tan_zoom = DashedLine(zoom.ax.c2p(*(P - 0.55 * TDIR)), zoom.ax.c2p(*(P + 0.72 * TDIR)), color=PURPLE,
                              stroke_width=3, dash_length=0.1)
        self.switch_view(zoom, Transform(tan_line, tan_zoom), p_dot.animate.move_to(zoom.ax.c2p(*P)), tags=False)
        k_1 = MathTex(r"f\big((1,1)+s(-2,3)\big)=", r"2.5", r"+2.5\,s^2", font_size=36, color=INK)
        k_1[1].set_color(BLUE)
        k_2 = tex(r"s=0.2:\quad (0.6,\,1.6),\quad f=2.6", 36)
        rest = self.block(k_1, k_2, top=self.cur.get_bottom()[1] - 0.3)
        self.trash = [rest]
        ss = ValueTracker(0.0)
        line_dot = always_redraw(lambda: Dot(self.pt(P + ss.get_value() * TDIR), radius=0.08,
                                             color=INK).set_z_index(7))
        self.play(FadeIn(line_dot), run_time=0.4)
        # the inset graph: f along the tangent line (a parabola in s) against f along the curve (flat 2.5)
        hx = Axes(x_range=[0, 0.7, 0.2], y_range=[2.4, 3.8, 0.5], x_length=4.2, y_length=2.0, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": False})
        hx.align_to([PL + 0.9, 0, 0], LEFT).align_to([0, -3.35, 0], DOWN)
        h_par = hx.plot(lambda s: 2.5 + 2.5 * s * s, x_range=[0, 0.7], color=PURPLE, stroke_width=3)
        h_flat = Line(hx.c2p(0, 2.5), hx.c2p(0.7, 2.5), color=BLUE, stroke_width=4)
        h_lab = VGroup(tex("s", 26, MUTED).next_to(hx.c2p(0.7, 2.4), RIGHT, buff=0.08),
                       tex("f", 26, MUTED).next_to(hx.c2p(0, 3.8), LEFT, buff=0.08),
                       tex("2.5", 22, BLUE).next_to(hx.c2p(0, 2.5), LEFT, buff=0.08),
                       label("tangent line", 22, PURPLE).move_to(hx.c2p(0.16, 3.5)),       # empty upper left
                       label("level curve", 22, BLUE).next_to(hx.c2p(0.5, 2.5), UP, buff=0.1))
        h_dot = always_redraw(lambda: Dot(hx.c2p(ss.get_value(), 2.5 + 2.5 * ss.get_value() ** 2), radius=0.06,
                                          color=INK))
        self.until_phrase("Along the tangent line")
        self.play(FadeIn(k_1, shift=0.1 * UP), self.hl(k_1, PURPLE), Indicate(tan_line, color=PURPLE), run_time=0.9)
        self.until_phrase("a parabola in s")
        self.play(FadeIn(hx), Create(h_par), FadeIn(h_lab[:4]), FadeIn(h_dot), run_time=1.0)
        self.until_phrase("At s equal to zero point two")
        self.play(ss.animate.set_value(0.2), run_time=1.5)
        self.play(FadeIn(k_2, shift=0.1 * UP), self.hl(k_2), run_time=0.8)
        self.until_phrase("f is already two point six")
        self.play(Indicate(h_dot, color=PURPLE, scale_factor=2.0), Indicate(line_dot, color=PURPLE, scale_factor=1.8),
                  run_time=1.0)
        self.until_phrase("Only the curve")
        # the curve point with the same parameter: x(s) = (1, 1) + s (-2, 3) + O(s^2). At s = 0.2 the two dots are
        # only 0.03 apart (Codex review 2), so both run on to s = 0.6, 0.30 apart
        on_curve = always_redraw(lambda: Dot(self.pt(curve_pt(ss.get_value())), radius=0.08, color=BLUE)
                                 .set_z_index(7))
        h_dot2 = always_redraw(lambda: Dot(hx.c2p(ss.get_value(), 2.5), radius=0.06, color=BLUE))
        self.play(FadeIn(on_curve), FadeIn(h_dot2), Create(h_flat), FadeIn(h_lab[4]), *self.unhl(), run_time=0.6)
        self.play(ss.animate.set_value(0.6), run_time=1.6)
        s_end = 0.6
        lab_line = self.bg_label(tex(rf"f={2.5 + 2.5 * s_end ** 2:g}", 26, PURPLE).next_to(
            self.pt(P + s_end * TDIR), RIGHT, buff=0.15))
        lab_curve = self.bg_label(tex(r"f=2.5", 26, BLUE).next_to(self.pt(curve_pt(s_end)), LEFT, buff=0.15))
        self.play(FadeIn(lab_line), FadeIn(lab_curve), run_time=0.6)
        self.until_phrase("flat in the graph")
        self.play(Indicate(h_flat, color=BLUE), Indicate(lab_curve, color=BLUE), run_time=1.0)
        self.trash.extend([lab_line, lab_curve, hx, h_par, h_flat, h_lab, tan_line])
        self.finish_beat()

        # 17) takeaway card, each line with its picture
        self.beat("takeaway")
        self.remove(line_dot, on_curve, h_dot, h_dot2)
        self.swap()
        self.play(*self.part(EX), run_time=0.5)          # the summary covers all parts
        conds = row(label("f differentiable,", 24, MUTED), tex(r"\nabla f(\mathbf x)\neq0,", 32),
                    tex(r"\|\mathbf v\|=1", 32))
        k1 = row(tex(r"\nabla f", 36, ORANGE), label("steepest ascent", 26))
        k2 = row(tex(r"-\nabla f", 36, RED), label("steepest descent", 26))
        k3 = row(label("both", 26), tex(r"\perp", 36), label("the level curve", 26, BLUE))
        k4 = MathTex(r"D_{\mathbf v}f=", r"\nabla f^{\top}", r"\mathbf v", r"=", r"\|\nabla f\|", r"\,\|\mathbf v\|",
                     r"\cos\theta", font_size=36, color=INK)
        for k in (1, 4):
            k4[k].set_color(ORANGE)
        for k in (2, 5):
            k4[k].set_color(GREEN)
        card_rows = VGroup(conds, k1, k2, k3, k4).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        box = RoundedRectangle(corner_radius=0.15, width=card_rows.width + 0.6, height=card_rows.height + 0.5,
                               stroke_color=MUTED, stroke_width=2)
        card = VGroup(box, card_rows)
        card_rows.move_to(box)
        card.align_to([PL, 0, 0], LEFT).align_to([0, 2.3, 0], UP)
        g_end = self.arrow(P, ARROW_SCALE * G, ORANGE, 6)
        n_end = self.arrow(P, -ARROW_SCALE * G, RED, 6)
        ra_end = RightAngle(Line(self.pt(P), self.pt(P + GHAT)), Line(self.pt(P), self.pt(P + unit(TDIR))),
                            length=0.2, color=INK, stroke_width=2)
        self.play(Create(box), FadeIn(conds[0]), self.hl(conds[0]), run_time=0.9)
        self.until_phrase("at a point with a nonzero gradient")
        self.play(FadeIn(conds[1]), self.hl(conds[1], ORANGE), run_time=0.7)
        self.until_phrase("among directions of length one")
        self.play(FadeIn(conds[2]), self.hl(conds[2], GREEN), run_time=0.7)
        self.until_phrase("the gradient gives the steepest ascent")
        self.play(FadeIn(k1), GrowArrow(g_end), self.hl(k1, ORANGE), run_time=0.8)
        self.until_phrase("minus the gradient the steepest descent")
        self.play(FadeIn(k2), GrowArrow(n_end), self.hl(k2, RED), run_time=0.8)
        self.until_phrase("both are perpendicular")
        self.play(FadeIn(k3), FadeIn(ra_end), self.hl(k3, BLUE), Circumscribe(level_curve, color=BLUE, stroke_width=3),
                  run_time=1.2)
        self.play(FadeIn(k4), self.hl(k4), run_time=0.8)
        self.play(*self.unhl(), Circumscribe(card, color=MUTED), run_time=1.2)
        self.finish_beat()
        self.wait(1.5)
