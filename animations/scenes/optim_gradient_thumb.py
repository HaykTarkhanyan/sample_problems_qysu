"""YouTube thumbnail (1280x720 still) for OptimGradientNarrated: the close-up of the video's map, large on the right
(level curves in the video's teal-to-pink ramp, the f = 2.5 curve blue, grad f orange, -grad f red, the tangent
direction purple with a right angle at (1, 1)), and four short lines on the left. Drawn in Manim rather than cut from
a frame (tools/non_essential/make_yt_thumbnail.py): that tool fills a wide strip, and this video's map is tall.

Render (from animations/, about 10 s):
    uv run manim -s -r 1280,720 --format png scenes/optim_gradient_thumb.py OptimGradientThumb
then save as JPEG for YouTube (under 2 MB) into media/youtube/thumb_optim_gradient.jpg.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Axes, DashedLine, Dot, Line, MathTex, Rectangle,  # noqa: E402
                   RightAngle, Scene, Text, VGroup)

from _optim import BG, BLUE, FONT, INK, ORANGE, PURPLE, RED, contour_lines, fit  # noqa: E402

A = np.array([[1.0, 0.5], [0.5, 0.5]])
P = np.array([1.0, 1.0])
G = 2 * A @ P                                   # (3, 2)
TDIR = np.array([-2.0, 3.0])
LEVELS = (0.4, 1.2, 2.5, 4.2, 6.5)              # the video's levels and colours
XR, YR, UNIT = (-5.6, 2.7), (-1.0, 3.2), 1.9    # right edge of the window at the frame's right edge


def f(x1, x2):
    return x1 ** 2 + 0.5 * x2 ** 2 + x1 * x2


class OptimGradientThumb(Scene):
    def construct(self):
        self.camera.background_color = BG
        ax = Axes(x_range=[*XR, 1], y_range=[*YR, 1], x_length=(XR[1] - XR[0]) * UNIT,
                  y_length=(YR[1] - YR[0]) * UNIT, tips=False, axis_config={"stroke_opacity": 0})
        ax.align_to([7.12, 0, 0], RIGHT)

        def pt(x):
            return ax.c2p(*np.asarray(x, dtype=float))

        lines = contour_lines(ax, f, XR, YR, LEVELS, n=401, ramp=True, width=5)
        lines[2.5].set_color(BLUE).set_stroke(width=9)
        self.add(*lines.values())

        # the text side: a near-opaque panel, then strips of falling opacity, so the curves fade in to the right
        edge, soft = -0.9, 2.6
        self.add(Rectangle(width=edge + 7.2, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=0.88)
                 .align_to([-7.2, 0, 0], LEFT))
        n = 14
        for k in range(n):
            self.add(Rectangle(width=soft / n + 0.01, height=8.2, stroke_width=0, fill_color=BG,
                               fill_opacity=0.88 * (1 - (k + 0.5) / n)).move_to([edge + (k + 0.5) * soft / n, 0, 0]))

        # short: further out it runs on top of the blue curve it touches
        tan = DashedLine(pt(P - 0.36 * TDIR), pt(P + 0.4 * TDIR), color=PURPLE, stroke_width=7, dash_length=0.18)
        grad = Arrow(pt(P), pt(P + G / 3), buff=0, color=ORANGE, stroke_width=14, tip_length=0.42,
                     max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=12)
        down = Arrow(pt(P), pt(P - G / 3), buff=0, color=RED, stroke_width=14, tip_length=0.42,
                     max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=12)
        ra = RightAngle(Line(pt(P), pt(P + G)), Line(pt(P), pt(P + TDIR)), length=0.42, color=INK, stroke_width=5)
        dot = Dot(pt(P), radius=0.13, color=INK)
        g_lab = MathTex(r"\nabla f", font_size=96, color=ORANGE).next_to(grad.get_end(), UP + LEFT, buff=0.05)
        d_lab = MathTex(r"-\!\nabla f", font_size=96, color=RED).next_to(down.get_end(), DOWN + RIGHT, buff=0.08)
        self.add(tan, grad, down, ra, dot, g_lab, d_lab)

        series = Text("OPTIMIZATION  ·  EXERCISE 1.1", font=FONT, font_size=30, color=ORANGE, weight=BOLD)
        title = Text("The gradient", font=FONT, font_size=120, color=INK, weight=BOLD)
        l3 = Text("steepest ascent", font=FONT, font_size=66, color=ORANGE, weight=BOLD)
        l4 = VGroup(MathTex(r"\perp", font_size=96, color=BLUE),
                    Text("level curves", font=FONT, font_size=66, color=BLUE, weight=BOLD)).arrange(RIGHT, buff=0.25)
        text = VGroup(series, title, l3, l4).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        title.shift(0.1 * UP)
        fit(text, 6.7)
        text.align_to([-6.6, 0, 0], LEFT).move_to([text.get_center()[0], 0.15, 0])
        self.add(text)
