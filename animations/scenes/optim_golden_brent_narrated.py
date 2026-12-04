"""Narrated worked solution, LMU "Optimization in Machine Learning" (WS 2024/25), sheet 5, exercise 1, parts a-e:
golden ratio search and Brent's method on a linear SVM (no intercept, lambda = 1) with theta_2 = 2 fixed. The data
and the score / margin / hinge loss; the switch to parameter space; convexity of f and of its slices (a); slack
elimination (b); golden ratio search with the lecture's derivation of phi, the official run step by step, why its
stopping test certifies nothing, and a repaired run side by side (c); the parabola through three points (d); the
sheet's simplified Brent step by step, the model-versus-actual gap at the corners, and R's optimize() side by side
(e). All numbers come from scenes/_optim.py (the official R code ported line by line, checked against the sheet by
tools/non_essential/optim_check.py; data from R set.seed(123)). English narration, 22 beats; plan reviewed by Codex
on 2026-12-04.

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/optim_golden_brent.en.json \
        media/narration/optim_golden_brent/
    uv run python tools/soften_breaths.py media/narration/optim_golden_brent/
    uv run python tools/level_narration.py media/narration/optim_golden_brent/
    uv run python tools/non_essential/check_anchors.py scenes/optim_golden_brent_narrated.py \
        narration/optim_golden_brent.en.json
    uv run python tools/render_check.py scenes/optim_golden_brent_narrated.py OptimGoldenBrentNarrated
Video length follows the narration (about 7 min).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow, FadeIn, FadeOut,
    GrowArrow, GrowFromCenter, GrowFromEdge, Indicate, LaggedStart, Line, MathTex, NumberLine, Polygon, Rectangle, RoundedRectangle,
    VGroup,
    ValueTracker, always_redraw, linear,
)

from _optim import (BG, BLUE, GREEN, INK, MUTED, ORANGE, PURPLE, RED, TEAL, X5, Y5, HouseScene, brent,  # noqa: E402
                    contour_lines, fit, golden_ratio, golden_lecture, label, line_min, num, optimize_trace, polyline,
                    row, svm_f, svm_f_grid, tex)
from narration import NarratedScene, soft_wiggle  # noqa: E402

G1 = lambda t: svm_f([t, 2.0])                                          # noqa: E731  the slice g(theta_1)
GOLD_X, GOLD_F, GOLD = golden_ratio(G1)                                 # official: -2.45898, 5 steps
REP_X, REP_F, REP, REP_EVALS = golden_lecture(G1)                       # lecture rule (Q9): 11 steps, 13 evaluations
BRENT_X, BRENT_F, BRENT = brent(G1)                                     # official simplified Brent: -2.409456
T_STAR, F_STAR = line_min([0.0, 2.0], 0, -3.0, 3.0)                     # true slice minimiser -2.435357
OPT = optimize_trace()                                                  # R optimize(): 14 calls, 13 distinct
OPT_X = float(OPT[np.argmin(OPT[:, 1]), 0])
LEVELS = (30, 32, 35, 40, 50, 60, 75, 90, 110, 130)
PL = 2.0                                                                # left edge of the right-hand panel
VIEWS = {  # slice-plot windows: x range, y range, x tick step, y ticks
    "full": ((-3.0, 3.0), (25.0, 130.0), 1.0, (40, 70, 100, 130)),
    "zoom": ((-3.0, -1.5), (29.4, 36.0), 0.5, (30, 32, 34, 36)),
}


def micro_view():
    """The window for the last Brent step: around the vertex -2.4568, the incumbent -2.4095 and the corner -2.4354,
    tall enough for the model value 29.878."""
    xr = (-2.52, -2.36)
    ys = [G1(xr[0]), G1(xr[1]), 29.878, F_STAR]
    return xr, (min(ys) - 0.01, max(ys) + 0.01), 0.04, ()


class OptimGoldenBrentNarrated(NarratedScene, HouseScene):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "optim_golden_brent"

    # ---------- generic helpers ----------
    def secs_to(self, phrase, lead=0.3):
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        return max(0.4, self._t0 + i / len(text) * self._dur - lead - self.renderer.time)

    def panel(self, *rows, left=PL, top=2.55, width=None, buff=0.26):
        b = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=buff)
        fit(b, width or (6.8 - left))
        return b.align_to([left, 0, 0], LEFT).align_to([0, top, 0], UP)

    def show(self, *mobs, run_time=0.7):
        self.play(*[FadeIn(m, shift=0.08 * UP) for m in mobs], run_time=run_time)

    def mini(self, xr, yr, left, bottom, width, height):
        """A small plot without tick numbers, for the pictures under the formula panel."""
        ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1], x_length=width, y_length=height, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.2, "include_ticks": False})
        return ax.align_to([left, 0, 0], LEFT).align_to([0, bottom, 0], DOWN)

    def clear_all(self, keep=(), run_time=0.7):
        gone = [m for m in self.mobjects if m not in keep and m is not self.head]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    # ---------- slice plot ----------
    def slice_view(self, name):
        xr, yr, xs, yt = micro_view() if name == "micro" else VIEWS[name]
        ax = Axes(x_range=[xr[0], xr[1], xs], y_range=[yr[0], yr[1], (yr[1] - yr[0]) / 4], x_length=7.6,
                  y_length=4.9, tips=False,
                  x_axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.05},
                  y_axis_config={"stroke_opacity": 0, "include_ticks": False})
        ax.align_to([-5.85, 0, 0], LEFT).align_to([0, -2.45, 0], DOWN)
        left = Line(ax.c2p(xr[0], yr[0]), ax.c2p(xr[0], yr[1]), color=MUTED, stroke_width=1.5)
        digits = 2 if name == "micro" else (1 if name == "zoom" else 0)
        xt = np.arange(xr[0], xr[1] + 1e-9, xs)
        xl = VGroup(*[tex(num(x, digits), 24, MUTED).next_to(ax.c2p(x, yr[0]), DOWN, buff=0.1) for x in xt])
        yl = VGroup(*[tex(f"{y:g}", 24, MUTED).next_to(ax.c2p(xr[0], y), LEFT, buff=0.1) for y in yt])
        if name == "micro":
            yl = VGroup(*[tex(num(y, 2), 24, MUTED).next_to(ax.c2p(xr[0], y), LEFT, buff=0.1)
                          for y in np.linspace(yr[0] + 0.01, yr[1] - 0.01, 3)])
        xs_ = np.linspace(*xr, 900)
        ys_ = np.array([G1(x) for x in xs_])
        curve = VGroup()
        inside = (ys_ >= yr[0]) & (ys_ <= yr[1])
        start = None
        for i, ok in enumerate(list(inside) + [False]):
            if ok and start is None:
                start = i
            if not ok and start is not None:
                if i - start > 1:
                    curve.add(polyline(ax, np.column_stack([xs_[start:i], ys_[start:i]]), BLUE, 4))
                start = None
        name_lab = tex(r"g(\theta_1)=f(\theta_1,\,2)", 30, BLUE).next_to(ax.c2p(xr[0], yr[1]), RIGHT, buff=0.25)
        name_lab.shift(0.1 * DOWN)
        th = tex(r"\theta_1", 28, MUTED).next_to(ax.c2p(xr[1], yr[0]), UP + RIGHT, buff=0.05)
        frame = VGroup(ax, left, xl, yl, th)
        return {"ax": ax, "frame": frame, "curve": curve, "name": name_lab, "xr": xr, "yr": yr,
                "group": VGroup(frame, curve, name_lab)}

    def lane_y(self, v):
        return v["ax"].c2p(v["xr"][0], v["yr"][0])[1] - 0.72

    def bracket(self, v, lo, hi, color=ORANGE):
        """The current bracket as a thick bar in the lane under the slice plot (clipped to the window)."""
        a, b = max(lo, v["xr"][0]), min(hi, v["xr"][1])
        y = self.lane_y(v)
        p, q = v["ax"].c2p(a, 0)[0], v["ax"].c2p(b, 0)[0]
        bar = Line([p, y, 0], [q, y, 0], color=color, stroke_width=9)
        ends = VGroup(*[Line([x, y - 0.13, 0], [x, y + 0.13, 0], color=color, stroke_width=3)
                        for x, inside in ((p, lo >= v["xr"][0]), (q, hi <= v["xr"][1])) if inside])
        return VGroup(bar, ends)

    def probe(self, v, x, color=ORANGE, value=True, side=UP):
        """A probe: dashed line from the axis to the curve, a dot on the curve, the value of g next to it."""
        ax = v["ax"]
        fx = G1(x)
        top = min(fx, v["yr"][1])
        line = DashedLine(ax.c2p(x, v["yr"][0]), ax.c2p(x, top), color=MUTED, stroke_width=1.5, dash_length=0.06)
        dot = Dot(ax.c2p(x, fx), radius=0.07, color=color).set_z_index(4)
        g = VGroup(line, dot)
        if value:
            g.add(tex(num(fx, 2 if v["yr"][1] - v["yr"][0] > 1 else 3), 24, color).next_to(dot, side, buff=0.1))
        return g

    # ---------- number-line lanes for the side-by-side runs ----------
    def lanes(self, lo, hi, names, colors, ys, step, digits=1, length=8.6):
        out = []
        for name, color, y in zip(names, colors, ys):
            nl = NumberLine(x_range=[lo, hi, step], length=length, color=MUTED, stroke_width=1.5, include_tip=False,
                            tick_size=0.05)
            nl.align_to([-3.4, 0, 0], LEFT).set_y(y)
            nums = VGroup(*[tex(num(t, digits), 22, MUTED).next_to(nl.n2p(t), DOWN, buff=0.1)
                            for t in np.arange(lo, hi + 1e-9, step)])
            lab = label(name, 24, color).next_to(nl, LEFT, buff=0.35)
            out.append({"nl": nl, "group": VGroup(nl, nums, lab), "y": y, "lo": lo, "hi": hi})
        return out

    def lane_bar(self, lane, a, b, color):
        a, b = max(a, lane["lo"]), min(b, lane["hi"])
        p, q = lane["nl"].n2p(a), lane["nl"].n2p(b)
        y = lane["y"] + 0.22
        return VGroup(Line([p[0], y, 0], [q[0], y, 0], color=color, stroke_width=9),
                      *[Line([x, y - 0.12, 0], [x, y + 0.12, 0], color=color, stroke_width=3) for x in (p[0], q[0])])

    def lane_dot(self, lane, x, color, r=0.06):
        p = lane["nl"].n2p(min(max(x, lane["lo"]), lane["hi"]))
        return Dot([p[0], lane["y"] + 0.22, 0], radius=r, color=color).set_z_index(4)

    def true_line(self, lane_list, x):
        top = lane_list[0]["y"] + 0.55
        bot = lane_list[-1]["y"] - 0.1
        p = lane_list[0]["nl"].n2p(x)[0]
        line = DashedLine([p, bot, 0], [p, top, 0], color=INK, stroke_width=2, dash_length=0.07)
        lab = tex(r"\theta_1^*\approx" + num(x, 3), 26, INK).next_to(line, UP, buff=0.06)
        return VGroup(line, lab)

    # ---------- the video ----------
    def construct(self):
        self.head = fit(label("Golden ratio search and Brent's method", 30), 13.4)
        self.head.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.55)
        self.part_data()
        self.part_parameters()
        self.part_golden()
        self.part_parabola()
        self.part_brent()
        self.part_compare()

    def part_data(self):
        # 1) the data
        self.beat("intro")
        dax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=5.0, y_length=5.0, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        dax.align_to([-6.2, 0, 0], LEFT).align_to([0, -3.2, 0], DOWN)
        dnums = VGroup(*[tex(num(t, 1), 22, MUTED).next_to(dax.c2p(t, 0), DOWN, buff=0.08) for t in (0.5, 1.0)],
                       *[tex(num(t, 1), 22, MUTED).next_to(dax.c2p(0, t), LEFT, buff=0.08) for t in (0.5, 1.0)],
                       tex("x_1", 26, MUTED).next_to(dax.c2p(1, 0), RIGHT, buff=0.12),
                       tex("x_2", 26, MUTED).next_to(dax.c2p(0, 1), UP, buff=0.1))
        # classes by shape and colour: +1 green circles, -1 purple crosses (owner, 2026-12-05: more colour)
        circles = VGroup(*[Circle(radius=0.075, color=GREEN, stroke_width=2.5).move_to(dax.c2p(*x))
                           for x, y in zip(X5, Y5) if y > 0])
        crosses = VGroup()
        for x, y in zip(X5, Y5):
            if y < 0:
                c = dax.c2p(*x)
                d = 0.07
                crosses.add(VGroup(Line(c + [-d, -d, 0], c + [d, d, 0], color=PURPLE, stroke_width=2.5),
                                   Line(c + [-d, d, 0], c + [d, -d, 0], color=PURPLE, stroke_width=2.5)))
        plain = VGroup(*[Dot(dax.c2p(*x), radius=0.045, color=MUTED) for x in X5])
        legend = self.panel(row(Circle(radius=0.075, color=GREEN, stroke_width=2.5), tex("y=+1", 30, GREEN)),
                            row(VGroup(Line([-0.07, -0.07, 0], [0.07, 0.07, 0], color=PURPLE, stroke_width=2.5),
                                       Line([-0.07, 0.07, 0], [0.07, -0.07, 0], color=PURPLE, stroke_width=2.5)),
                                tex("y=-1", 30, PURPLE)), top=2.4, left=-0.5)
        self.play(FadeIn(self.head), Create(dax), FadeIn(dnums), run_time=1.2)
        self.until_phrase("The data are fifty points")
        self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in plain], lag_ratio=0.02), run_time=1.2)
        pos = VGroup(*[p for p, y in zip(plain, Y5) if y > 0])
        neg = VGroup(*[p for p, y in zip(plain, Y5) if y < 0])
        self.until_phrase("shown as green circles")
        self.play(FadeOut(pos), LaggedStart(*[FadeIn(c, scale=0.5) for c in circles], lag_ratio=0.03),
                  FadeIn(legend[0]), run_time=1.2)
        self.until_phrase("shown as purple crosses")
        self.play(FadeOut(neg), LaggedStart(*[FadeIn(c, scale=0.5) for c in crosses], lag_ratio=0.03),
                  FadeIn(legend[1]), run_time=1.2)
        self.finish_beat()

        # 2) score, its two sides, the signed margin
        self.beat("score")
        s1 = tex(r"\text{score: }\ \boldsymbol\theta^{\top}\mathbf x", 36)
        s3 = row(label("boundary", 24, MUTED), tex(r"\boldsymbol\theta^{\top}\mathbf x=0,\ \ \text{e.g. }"
                                                   r"\boldsymbol\theta=(-1,\,1)^{\top}", 32))
        s2 = tex(r"\text{signed margin: }\ y_i\,\boldsymbol\theta^{\top}\mathbf x_i", 36)
        blk = self.panel(s1, s3, s2, top=legend.get_bottom()[1] - 0.45, left=-0.5)
        # theta = (-1, 1): the boundary x2 = x1, theta its normal; the score is positive above (green tint) and
        # negative below (purple tint)
        bnd = DashedLine(dax.c2p(0, 0), dax.c2p(1, 1), color=INK, stroke_width=3, dash_length=0.1)
        th_arrow = Arrow(dax.c2p(0.55, 0.55), dax.c2p(0.38, 0.72), buff=0, color=INK, stroke_width=5,
                         max_tip_length_to_length_ratio=0.3)
        th_lab = tex(r"\boldsymbol\theta", 30, INK).next_to(th_arrow.get_end(), UP + LEFT, buff=0.04)
        up_side = Polygon(dax.c2p(0, 0), dax.c2p(0, 1), dax.c2p(1, 1), stroke_width=0, fill_color=GREEN,
                          fill_opacity=0.12)
        down_side = Polygon(dax.c2p(0, 0), dax.c2p(1, 0), dax.c2p(1, 1), stroke_width=0, fill_color=PURPLE,
                            fill_opacity=0.12)
        sign_p = tex(r"\boldsymbol\theta^{\top}\mathbf x>0", 26, GREEN).move_to(dax.c2p(0.22, 0.93))
        sign_n = tex(r"\boldsymbol\theta^{\top}\mathbf x<0", 26, PURPLE).move_to(dax.c2p(0.8, 0.07))
        for m in (sign_p, sign_n):
            m.add_background_rectangle(color=BG, opacity=0.85, buff=0.04)
        self.until_phrase("scores a point by theta")
        self.play(FadeIn(s1, shift=0.08 * UP), GrowArrow(th_arrow), FadeIn(th_lab), run_time=0.9)
        self.until_phrase("positive on one side of the boundary")
        self.play(Create(bnd), FadeIn(s3), FadeIn(up_side), FadeIn(sign_p), run_time=1.0)
        self.until_phrase("negative on the other")
        self.play(FadeIn(down_side), FadeIn(sign_n), run_time=0.8)
        self.until_phrase("The score times the label")
        self.show(s2)
        self.until_phrase("positive on the correct side")
        self.play(Indicate(circles, color=GREEN, scale_factor=1.15), Indicate(crosses, color=PURPLE,
                                                                             scale_factor=1.15), run_time=1.2)
        self.finish_beat()
        self.score_bits = VGroup(up_side, down_side, sign_p, sign_n, th_arrow, th_lab)

        # 3) the hinge loss with three example margins
        self.beat("margin")
        hax = Axes(x_range=[-1, 2.2, 0.5], y_range=[0, 2.2, 0.5], x_length=4.2, y_length=2.3, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        hax.align_to([0.4, 0, 0], LEFT).align_to([0, -3.35, 0], DOWN)
        hinge_t = tex(r"\max\big(0,\ 1-y_i\boldsymbol\theta^{\top}\mathbf x_i\big)", 32, INK)
        hinge_t.next_to(hax, UP, buff=0.15).align_to(hax, LEFT)
        hnums = VGroup(*[tex(num(t, 1) if t % 1 else f"{t:g}", 22, MUTED).next_to(hax.c2p(t, 0), DOWN, buff=0.08)
                         for t in (-0.5, 0.5, 1, 1.5)],
                       tex(r"\text{margin}", 24, MUTED).next_to(hax.c2p(2.2, 0), DOWN, buff=0.1))
        hinge = polyline(hax, [(-1, 2), (1, 0), (2.2, 0)], INK, 4)   # blue is reserved for the slice g
        self.play(FadeOut(blk[1]), FadeOut(self.score_bits), Create(hax), FadeIn(hnums), FadeIn(hinge_t),
                  run_time=0.9)
        self.play(Create(hinge), run_time=1.0)
        ex = []
        for phrase, m in (("A margin of one point five", 1.5), ("A margin of zero point five", 0.5),
                          ("minus zero point five costs", -0.5)):
            self.until_phrase(phrase)
            loss = max(0.0, 1 - m)
            d = Dot(hax.c2p(m, loss), radius=0.07, color=TEAL)
            t = tex(f"{num(loss, 1)}", 24, TEAL).next_to(d, UP + RIGHT, buff=0.05)
            ex.append(VGroup(d, t))
            self.play(FadeIn(d, scale=0.5), FadeIn(t), run_time=0.5)
        self.finish_beat()

        # 4) the objective
        self.beat("objective")
        obj = MathTex(r"f(\boldsymbol\theta)=", r"\|\boldsymbol\theta\|_2^2", r"+\sum_{i=1}^{50}\max\big(0,\ "
                      r"1-y_i\boldsymbol\theta^{\top}\mathbf x_i\big)", font_size=36, color=INK)
        lam = tex(r"(\lambda=1)", 30, MUTED)
        ob = self.panel(obj, lam, top=0.55, left=-0.5)
        self.play(FadeOut(blk[0]), FadeOut(blk[2]), FadeOut(hax), FadeOut(hnums), FadeOut(hinge_t), FadeOut(hinge),
                  *[FadeOut(e) for e in ex], run_time=0.6)
        # built in spoken order: the hinge sum first, then the squared length (Codex review 2)
        self.until_phrase("adds the fifty hinge losses")
        self.play(FadeIn(obj[0]), FadeIn(obj[2], shift=0.1 * UP), run_time=0.8)
        self.until_phrase("the squared length of theta")
        self.play(FadeIn(obj[1], shift=0.1 * UP), run_time=0.6)
        self.until_phrase("with lambda equal to one")
        self.show(lam, run_time=0.5)
        self.finish_beat()
        self.data_bits = VGroup(dax, dnums, circles, crosses, legend, bnd)
        self.obj = VGroup(obj, lam)

    def part_parameters(self):
        # 5) parameter space: the contour map and the line theta_2 = 2
        self.beat("space")
        cax = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=5.7, y_length=5.7, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        cax.align_to([-6.0, 0, 0], LEFT).align_to([0, -3.3, 0], DOWN)
        cnums = VGroup(*[tex(str(k), 22, MUTED).next_to(cax.c2p(k, 0), DOWN, buff=0.06) for k in (-2, 2)],
                       *[tex(str(k), 22, MUTED).next_to(cax.c2p(0, k), LEFT, buff=0.06) for k in (-2, 2)],
                       tex(r"\theta_1", 26, MUTED).next_to(cax.c2p(3, 0), RIGHT, buff=0.1),
                       tex(r"\theta_2", 26, MUTED).next_to(cax.c2p(0, 3), UP, buff=0.08))
        # level curves coloured teal (low f, near the minimum) to pink (high f); each value in its curve's colour
        cl = contour_lines(cax, svm_f_grid, (-3, 3), (-3, 3), LEVELS, n=181, width=1.8, ramp=True)
        conts = VGroup(*[cl[c] for c in LEVELS])
        ctags = VGroup()
        for c in (30, 40, 60, 90, 130):
            pts = [p for line in cl[c] for p in line.get_anchors()]
            if pts:
                tgt = cax.c2p(3, -3)
                p = min(pts, key=lambda q: np.linalg.norm(q - tgt))
                ctags.add(label(str(c), 22, cl[c][0].get_color()).move_to(p).add_background_rectangle(
                    color=BG, opacity=1, buff=0.03))
        self.play(FadeOut(self.data_bits), self.obj.animate.scale(0.85).align_to([0.9, 0, 0], LEFT)
                  .align_to([0, 2.55, 0], UP), run_time=0.9)
        self.play(Create(cax), FadeIn(cnums), run_time=0.8)
        self.until_phrase("the contours show f")
        self.play(LaggedStart(*[Create(c) for c in conts], lag_ratio=0.12), run_time=2.0)
        self.play(FadeIn(ctags), run_time=0.5)
        self.until_phrase("we fix theta sub two at two")
        hline = Line(cax.c2p(-3, 2), cax.c2p(3, 2), color=BLUE, stroke_width=4)
        hl_lab = tex(r"\theta_2=2", 28, BLUE).next_to(cax.c2p(3, 2), RIGHT, buff=0.1)
        sp = self.panel(row(label("search", 24), tex(r"\theta_1\in[-3,\,3]", 34), label("with", 24),
                            tex(r"\theta_2=2", 34, BLUE)), top=1.1, left=0.9)
        self.play(Create(hline), FadeIn(hl_lab), run_time=1.0)
        self.until_phrase("along this line")
        self.show(sp)
        self.play(soft_wiggle(hline), run_time=1.0)
        self.finish_beat()

        # 6) f is convex, with a small picture of "sum of convex is convex"
        self.beat("convex_f")
        cv = [tex(r"\|\boldsymbol\theta\|_2^2\ \text{convex}", 32, TEAL),
              tex(r"\max\big(0,\ 1-y_i\boldsymbol\theta^{\top}\mathbf x_i\big)\ \text{max of two affine}"
                  r"\Rightarrow\text{convex}", 30, PURPLE),
              tex(r"\text{sum of convex}\Rightarrow f\ \text{convex}", 32, BLUE)]
        cvb = self.panel(label("single valley needed: convex is enough", 24, MUTED), *cv, top=self.obj.get_bottom()[1] - 0.25, left=0.9,
                         buff=0.18)
        mx = self.mini((-1.5, 2.5), (0, 4.0), left=1.2, bottom=-3.4, width=4.6, height=1.9)
        xs = np.linspace(-1.5, 2.5, 200)
        q = polyline(mx, np.column_stack([xs, 0.5 * xs ** 2]), TEAL, 3)
        h = polyline(mx, [(-1.5, 2.5), (1, 0), (2.5, 0)], PURPLE, 3)
        s = polyline(mx, np.column_stack([xs, 0.5 * xs ** 2 + np.maximum(0, 1 - xs)]), BLUE, 4)
        m_leg = row(label("x²/2", 22, TEAL), label("+", 22, MUTED), label("hinge", 22, PURPLE), label("=", 22, MUTED),
                    label("sum", 22, BLUE)).next_to(mx, UP, buff=0.12).align_to(mx, LEFT)
        self.play(FadeOut(sp), FadeIn(cvb[0]), run_time=0.6)
        self.until_phrase("the squared length is convex")
        self.play(FadeIn(cv[0]), FadeIn(mx), Create(q), FadeIn(m_leg[0]), run_time=0.8)
        self.until_phrase("each hinge loss")
        self.play(FadeIn(cv[1]), Create(h), FadeIn(m_leg[1:3]), run_time=0.8)
        self.until_phrase("sums keep convexity")
        self.play(FadeIn(cv[2]), Create(s), FadeIn(m_leg[3:]), run_time=0.9)
        self.play(Indicate(s, color=BLUE, scale_factor=1.03), run_time=0.8)
        self.finish_beat()

        # 7) slices of a convex function are convex: the chord above the slice
        self.beat("convex_a")
        self.play(FadeOut(cvb), FadeOut(VGroup(mx, q, h, s, m_leg)), run_time=0.5)
        a0 = tex(r"f\ \text{convex},\ c,x,y\in\mathbb R,\ t\in[0,1],\ g_c(s)=f(s,c)", 30)
        a1 = tex(r"g_c\big((1-t)x+ty\big)=f\big((1-t)(x,c)+t(y,c)\big)", 30)
        a2 = tex(r"\le(1-t)\,f(x,c)+t\,f(y,c)", 30)
        a3 = tex(r"=(1-t)\,g_c(x)+t\,g_c(y)", 30)
        ab = self.panel(a0, a1, a2, a3, top=self.obj.get_bottom()[1] - 0.25, left=0.9, buff=0.2)
        a2.shift(1.1 * RIGHT)
        a3.shift(1.1 * RIGHT)
        self.show(a0)
        self.until_phrase("The weighted average of the points")
        px, py = -2.4, 1.6
        tw = ValueTracker(0.35)

        def xt():
            return px + tw.get_value() * (py - px)

        pa, pb = Dot(cax.c2p(px, 2), radius=0.08, color=INK), Dot(cax.c2p(py, 2), radius=0.08, color=INK)
        seg = Line(cax.c2p(px, 2), cax.c2p(py, 2), color=INK, stroke_width=6)
        mid = always_redraw(lambda: Dot(cax.c2p(xt(), 2), radius=0.08, color=ORANGE).set_z_index(5))
        for m in (pa, pb, seg):
            m.set_z_index(4)
        labs = VGroup(tex("(x,c)", 24, INK).next_to(pa, DOWN, buff=0.1), tex("(y,c)", 24, INK).next_to(pb, DOWN,
                                                                                                     buff=0.1))
        for t in labs:
            t.add_background_rectangle(color=BG, opacity=1, buff=0.04)
        # the slice g_c (c = 2) on [-3, 2] with the chord from x to y: the chord lies above the curve
        ytop = max(G1(py), G1(2.0)) + 6
        cx_ = self.mini((-3, 2), (25, ytop), left=1.2, bottom=-3.4, width=4.6, height=1.75)
        gx_ = np.linspace(-3, 2, 300)
        g_curve = polyline(cx_, np.column_stack([gx_, [G1(v) for v in gx_]]), BLUE, 3)
        chord = DashedLine(cx_.c2p(px, G1(px)), cx_.c2p(py, G1(py)), color=INK, stroke_width=2.5, dash_length=0.07)
        on_chord = always_redraw(lambda: Dot(cx_.c2p(xt(), (1 - tw.get_value()) * G1(px) + tw.get_value() * G1(py)),
                                             radius=0.06, color=ORANGE))
        on_curve = always_redraw(lambda: Dot(cx_.c2p(xt(), G1(xt())), radius=0.06, color=BLUE))
        gap = always_redraw(lambda: Line(cx_.c2p(xt(), G1(xt())),
                                         cx_.c2p(xt(), (1 - tw.get_value()) * G1(px) + tw.get_value() * G1(py)),
                                         color=ORANGE, stroke_width=3))
        c_leg = row(tex(r"g_c", 26, BLUE), label("and its chord", 22, INK)).next_to(cx_, UP, buff=0.1).align_to(
            cx_, LEFT)
        self.play(FadeIn(pa), FadeIn(pb), FadeIn(labs), Create(seg), FadeIn(cx_), Create(g_curve), FadeIn(c_leg),
                  run_time=0.9)
        self.play(FadeIn(mid), FadeIn(a1), Create(chord), FadeIn(on_chord), FadeIn(on_curve), FadeIn(gap),
                  run_time=0.8)
        self.until_phrase("So convexity of f there")
        self.show(a2, run_time=0.6)
        self.show(a3, run_time=0.6)
        self.until_phrase("the chord lies above the curve")
        self.play(tw.animate.set_value(0.85), run_time=1.6)
        self.play(tw.animate.set_value(0.2), Circumscribe(VGroup(a1, a3), color=BLUE), run_time=1.6)
        self.finish_beat()
        self.remove(mid, on_chord, on_curve, gap)
        chord_bits = VGroup(pa, pb, seg, labs, cx_, g_curve, chord, c_leg)

        # 8) slack elimination: the feasible slacks, whose lowest edge is the hinge
        self.beat("form")
        self.play(FadeOut(ab), FadeOut(chord_bits), run_time=0.5)
        b1 = row(label("geometric form, scaled:", 24, MUTED))
        b2 = tex(r"\min_{\boldsymbol\theta,\boldsymbol\zeta}\ \|\boldsymbol\theta\|_2^2+\sum_i\zeta_i", 32)
        b3 = tex(r"\text{s.t. }\ \zeta_i\ge1-y_i\boldsymbol\theta^{\top}\mathbf x_i,\ \ \zeta_i\ge0", 32)
        b4 = tex(r"\text{smallest }\zeta_i=\max\big(0,\ 1-y_i\boldsymbol\theta^{\top}\mathbf x_i\big)", 32, ORANGE)
        b5 = tex(r"\Rightarrow\ f(\boldsymbol\theta),\ \text{no constraints}", 32)
        bb = self.panel(b1, b2, b3, b4, b5, top=self.obj.get_bottom()[1] - 0.25, left=0.9, buff=0.18)
        sx = self.mini((-1, 2.5), (0, 2.4), left=1.2, bottom=-3.4, width=4.4, height=1.35)
        feas = Polygon(sx.c2p(-1, 2.0), sx.c2p(-1, 2.4), sx.c2p(2.5, 2.4), sx.c2p(2.5, 0), sx.c2p(1, 0),
                       stroke_width=0, fill_color=GREEN, fill_opacity=0.18)
        l1 = DashedLine(sx.c2p(-1, 2.0), sx.c2p(1.0, 0.0), color=MUTED, stroke_width=2.5, dash_length=0.06)
        l0 = Line(sx.c2p(-1, 0), sx.c2p(2.5, 0), color=MUTED, stroke_width=3)
        low = polyline(sx, [(-1, 2.0), (1, 0), (2.5, 0)], ORANGE, 5)
        s_lab = VGroup(tex(r"\text{margin }m", 22, MUTED).next_to(sx.c2p(2.5, 0), DOWN, buff=0.08),
                       tex(r"\zeta", 26, MUTED).next_to(sx.c2p(-1, 2.4), LEFT, buff=0.08),
                       label("allowed slacks", 22, GREEN).move_to(sx.c2p(1.6, 1.7)))
        self.show(b1)
        self.until_phrase("gives each point a slack")
        self.play(FadeIn(b2), FadeIn(sx), FadeIn(s_lab[:2]), run_time=0.8)
        self.until_phrase("at least one minus the margin")
        self.play(FadeIn(b3), Create(l1), run_time=0.7)
        self.until_phrase("and at least zero")
        self.play(Create(l0), FadeIn(feas), FadeIn(s_lab[2]), run_time=0.8)
        self.until_phrase("the smallest allowed slack")
        self.play(FadeIn(b4), Create(low), run_time=0.9)
        self.until_phrase("Substituting it removes")
        self.show(b5)
        self.until_phrase("What is left is unconstrained")
        self.play(soft_wiggle(hline), run_time=1.0)
        self.finish_beat()
        self.slack_bits = VGroup(sx, feas, l1, l0, low, s_lab)

    def part_golden(self):
        # 9) golden ratio search: bracket, two inner points, cut beyond the worse
        self.beat("golden_idea")
        self.clear_all(run_time=0.6)
        v = self.slice_view("full")
        self.v = v
        self.play(FadeIn(v["frame"]), Create(v["curve"]), FadeIn(v["name"]), run_time=1.4)
        st = GOLD[0]
        self.until_phrase("keeps a bracket")
        br = self.bracket(v, st["lx"], st["rx"])
        lr = VGroup(tex("l", 28, ORANGE).next_to(br[0].get_start(), LEFT, buff=0.12),
                    tex("r", 28, ORANGE).next_to(br[0].get_end(), RIGHT, buff=0.12))
        self.play(Create(br), FadeIn(lr), run_time=0.8)
        self.until_phrase("compares two inner points")
        p1, p2 = self.probe(v, st["c1"], value=True, side=LEFT), self.probe(v, st["c2"], value=True, side=LEFT)
        self.play(FadeIn(p1), FadeIn(p2), run_time=0.8)
        self.until_phrase("The minimum cannot lie beyond")
        cut = self.bracket(v, st["c2"], st["rx"], MUTED)
        self.play(FadeIn(cut), p2.animate.set_opacity(0.35), run_time=0.8)
        self.finish_beat()

        # 10) why phi: equal reduction and reuse
        self.beat("golden_why")
        w0 = tex(r"\text{on }[0,1]:\ \text{inner points }1-\varphi,\ \varphi", 30)
        w1 = tex(r"\text{keep }[0,\varphi]:\ \text{old }1-\varphi\ \text{must be the new }\varphi\cdot\varphi", 30)
        w2 = tex(r"\Rightarrow\ \varphi^2=1-\varphi\ \Rightarrow\ \varphi^2+\varphi-1=0", 32)
        w3 = tex(r"\varphi=\tfrac{\sqrt5-1}{2}\approx0.618", 34, ORANGE)
        w4 = tex(r"l+(1-\varphi)(r-l),\quad r-(1-\varphi)(r-l)", 30)
        wb = self.panel(label("where the inner points go", 24, MUTED), w0, w1, w2, w3, w4, top=2.45)
        # the picture of the derivation (Codex review 2): [0, 1] with its probes, then the kept [0, phi] at the
        # same scale, where the old probe 1 - phi lands exactly on the new probe phi * phi
        phi = (np.sqrt(5) - 1) / 2
        unit_len, x0 = 4.2, PL + 0.25
        y1 = wb.get_bottom()[1] - 0.6
        y2 = y1 - 0.95

        def at(t, y):
            return np.array([x0 + unit_len * t, y, 0])

        line1 = VGroup(Line(at(0, y1), at(1, y1), color=MUTED, stroke_width=3),
                       *[Line(at(t, y1 - 0.08), at(t, y1 + 0.08), color=MUTED, stroke_width=2) for t in (0, 1)],
                       tex("0", 24, MUTED).next_to(at(0, y1), DOWN, buff=0.1),
                       tex("1", 24, MUTED).next_to(at(1, y1), DOWN, buff=0.1))
        dots1 = VGroup(*[Dot(at(t, y1), radius=0.07, color=ORANGE) for t in (1 - phi, phi)])
        labs1 = VGroup(tex(r"1-\varphi", 24, ORANGE).next_to(dots1[0], UP, buff=0.08),
                       tex(r"\varphi", 24, ORANGE).next_to(dots1[1], UP, buff=0.08))
        line2 = VGroup(Line(at(0, y2), at(phi, y2), color=ORANGE, stroke_width=3),
                       *[Line(at(t, y2 - 0.08), at(t, y2 + 0.08), color=ORANGE, stroke_width=2) for t in (0, phi)],
                       tex("0", 24, MUTED).next_to(at(0, y2), DOWN, buff=0.1),
                       tex(r"\varphi", 24, ORANGE).next_to(at(phi, y2), DOWN, buff=0.1))
        new_pt = Circle(radius=0.07, color=ORANGE, stroke_width=2.5).move_to(at(phi * (1 - phi), y2))
        reused = Dot(at(phi * phi, y2), radius=0.07, color=ORANGE)
        reused_t = tex(r"\varphi\cdot\varphi", 24, ORANGE).next_to(reused, RIGHT, buff=0.1).shift(0.18 * UP)
        link = DashedLine(at(1 - phi, y1), at(phi * phi, y2), color=INK, stroke_width=2, dash_length=0.06)
        self.play(FadeOut(cut), p2.animate.set_opacity(1), FadeIn(wb[0]), run_time=0.6)
        self.until_phrase("Shrink by the same factor phi")
        self.show(w0)
        self.play(FadeIn(line1), FadeIn(dots1), FadeIn(labs1), run_time=0.7)
        self.until_phrase("reuse the kept point")
        self.show(w1)
        self.play(FadeIn(line2), FadeIn(new_pt), FadeIn(reused), FadeIn(reused_t), Create(link), run_time=0.9)
        self.until_phrase("That gives phi squared")
        self.show(w2)
        self.play(Indicate(link, color=INK), Indicate(reused, color=ORANGE, scale_factor=1.6), run_time=0.9)
        self.diagram = VGroup(line1, dots1, labs1, line2, new_pt, reused, reused_t, link)
        self.until_phrase("so phi is about")
        self.show(w3, w4)
        self.play(Circumscribe(w3, color=ORANGE), run_time=1.0)
        self.finish_beat()

        # 11) the official run, step by step (full view for steps 1-3, zoom for 4-5)
        self.beat("golden_run")
        self.play(FadeOut(wb), FadeOut(lr), FadeOut(self.diagram), run_time=0.5)
        hdr = tex(r"\text{step}\quad\text{kept bracket}\quad\text{best}", 28, MUTED)
        rows = [tex(rf"{k + 1}\quad[{num(s['new_lx'])},\ {num(s['new_rx'])}]\quad{num(s['xbest'])}", 28)
                for k, s in enumerate(GOLD)]
        tb = self.panel(hdr, *rows, top=2.45, buff=0.18)
        self.show(hdr, run_time=0.4)

        def step(k, view, probes, bar, fast):
            s = GOLD[k]
            new_p = VGroup(*[self.probe(view, x, side=LEFT) for x in (s["c1"], s["c2"])])
            rt = 0.45 if fast else 0.8
            self.play(*[FadeOut(p) for p in probes], FadeIn(new_p), run_time=rt)
            worse = 1 if s["keep"] == "left" else 0
            cut_bar = self.bracket(view, s["c2"], s["rx"], MUTED) if s["keep"] == "left" else \
                self.bracket(view, s["lx"], s["c1"], MUTED)
            self.play(FadeIn(cut_bar), new_p[worse].animate.set_opacity(0.3), run_time=rt)
            new_bar = self.bracket(view, s["new_lx"], s["new_rx"])
            self.play(FadeOut(cut_bar), bar.animate.become(new_bar), FadeIn(rows[k]), run_time=rt)
            return new_p

        self.until_phrase("Step one compares")
        probes = step(0, v, [p1, p2], br, fast=False)
        self.until_phrase("Steps two, three and four")
        probes = step(1, v, probes, br, fast=True)
        probes = step(2, v, probes, br, fast=True)
        z = self.slice_view("zoom")
        zbar = self.bracket(z, GOLD[2]["new_lx"], GOLD[2]["new_rx"])
        self.play(FadeOut(v["group"]), FadeOut(probes), FadeOut(br), FadeIn(z["group"]), FadeIn(zbar), run_time=0.9)
        self.v = z
        probes = step(3, z, [], zbar, fast=True)
        self.until_phrase("In step five")
        probes = step(4, z, probes, zbar, fast=False)
        self.finish_beat()

        # 12) the official stop: the best point did not move
        self.beat("golden_stop")
        best = probes[1]                                  # step 5 kept the right probe, -2.459
        # the sheet's printed output at its printed precision (Codex review 2)
        stop = VGroup(tex(r"|\Delta\,\text{best}|=0<0.01\ \Rightarrow\ \text{stop}", 30),
                      tex(r"\theta_1\approx" + num(GOLD_X, 5) + r",\quad g\approx" + num(GOLD_F, 5), 32, ORANGE),
                      label("(the sheet's printed output)", 22, MUTED))
        sb = self.panel(*stop, top=tb.get_bottom()[1] - 0.35)
        won = tex(r"\text{won in steps 4 and 5}", 24, ORANGE).next_to(best[1], UP, buff=0.9)   # clear of the values
        won.add_background_rectangle(color=BG, opacity=1, buff=0.04)
        self.until_phrase("won twice")
        self.play(Indicate(rows[3], color=ORANGE), Indicate(rows[4], color=ORANGE), FadeIn(won, shift=0.1 * UP),
                  Indicate(best[1], color=ORANGE, scale_factor=1.8), run_time=1.0)
        self.until_phrase("the solution's test stops")
        self.show(stop[0])
        self.until_phrase("Theta sub one is about")
        self.show(stop[1], stop[2])
        self.play(Circumscribe(best[1], color=ORANGE, shape=Circle), run_time=1.0)
        self.finish_beat()

        # 13) caveat: the bracket is still 0.54 wide; the true minimiser
        self.beat("golden_caveat")
        y = self.lane_y(z)
        a, b = z["ax"].c2p(GOLD[-1]["new_lx"], 0)[0], z["ax"].c2p(GOLD[-1]["new_rx"], 0)[0]
        meas = DoubleArrow([a, y - 0.32, 0], [b, y - 0.32, 0], buff=0, color=INK, stroke_width=2.5,
                           tip_length=0.15)
        meas_t = tex(r"\text{width}\approx" + num(GOLD[-1]["new_rx"] - GOLD[-1]["new_lx"], 2), 26).next_to(
            meas, RIGHT, buff=0.15)
        star = DashedLine(z["ax"].c2p(T_STAR, z["yr"][0]), z["ax"].c2p(T_STAR, z["yr"][1]), color=INK,
                          stroke_width=2.5, dash_length=0.08)
        star_t = tex(r"\theta_1^*\approx" + num(T_STAR, 3), 28, INK).next_to(z["ax"].c2p(T_STAR, z["yr"][1]),
                                                                            RIGHT, buff=0.12).shift(0.3 * DOWN)
        err = tex(r"\text{error}\approx" + num(abs(GOLD_X - T_STAR), 3) + r">0.01", 32, RED)
        eb = self.panel(err, top=sb.get_bottom()[1] - 0.3)
        # the bracket shaded on the plot: "the minimum is somewhere in here", which is all the run knows
        lo_b, hi_b = GOLD[-1]["new_lx"], GOLD[-1]["new_rx"]
        shade = Rectangle(width=z["ax"].c2p(hi_b, 0)[0] - z["ax"].c2p(lo_b, 0)[0],
                          height=z["ax"].c2p(0, z["yr"][1])[1] - z["ax"].c2p(0, z["yr"][0])[1], stroke_width=0,
                          fill_color=ORANGE, fill_opacity=0.12)
        shade.move_to(z["ax"].c2p((lo_b + hi_b) / 2, (z["yr"][0] + z["yr"][1]) / 2))
        # between the true-minimiser label (top) and the error arrow (g = 33)
        shade_t = label("the minimum is somewhere in here", 22, ORANGE).move_to(z["ax"].c2p((lo_b + hi_b) / 2, 34.6))
        shade_t.add_background_rectangle(color=BG, opacity=0.9, buff=0.04)
        # the returned point as a red line beside the true minimiser (an arrow 0.024 wide is 0.12 units: invisible)
        e_arr = DashedLine(z["ax"].c2p(GOLD_X, z["yr"][0]), z["ax"].c2p(GOLD_X, 33.2), color=RED, stroke_width=2.5,
                           dash_length=0.07)
        e_lab = tex(r"\text{returned}", 22, RED).next_to(z["ax"].c2p(GOLD_X, 33.2), UP + LEFT, buff=0.05)
        e_lab.add_background_rectangle(color=BG, opacity=0.9, buff=0.03)
        self.until_phrase("The bracket is still")
        self.play(Create(meas), FadeIn(meas_t), FadeIn(shade), FadeIn(shade_t), run_time=0.8)
        self.until_phrase("the true minimizer is about")
        self.play(Create(star), FadeIn(star_t), run_time=0.8)
        self.until_phrase("That is an error")
        self.play(FadeIn(err, shift=0.08 * UP), Create(e_arr), FadeIn(e_lab), run_time=0.8)
        self.finish_beat()

        # 14) repaired run, side by side with the official one, on number lines
        self.beat("golden_repair")
        self.clear_all(run_time=0.6)
        L = self.lanes(-3, 3, ["solution's stop", "lecture's rule"], [ORANGE, GREEN], [1.3, -0.6], 1.0, 0)
        rules = VGroup(row(label("solution:", 24, ORANGE), tex(r"\text{best unchanged}\Rightarrow\text{stop}", 30)),
                       row(label("lecture:", 24, GREEN), tex(r"|x_{\text{best}}-x_{\text{new}}|<0.01\Rightarrow"
                                                          r"\text{stop}", 30)))
        rules.arrange(RIGHT, buff=0.8).to_edge(UP, buff=1.05).align_to([-6.5, 0, 0], LEFT)
        self.play(*[FadeIn(l["group"]) for l in L], FadeIn(rules[0]), run_time=0.8)
        bars = [self.lane_bar(L[0], -3, 3, ORANGE), self.lane_bar(L[1], -3, 3, GREEN)]
        self.play(FadeIn(bars[0]), FadeIn(bars[1]), run_time=0.5)
        self.until_phrase("stop when the two inner points are closer")
        self.show(rules[1])
        self.until_phrase("reuses the kept value")
        n_off, n_rep = len(GOLD), len(REP)
        per = max(0.25, self.secs_to("It takes eleven steps") / n_rep)
        counter, pdots = None, None
        for k in range(n_rep):
            s = REP[k]
            anims = [bars[1].animate.become(self.lane_bar(L[1], s["new_lx"], s["new_rx"], GREEN))]
            if k < n_off:
                anims.append(bars[0].animate.become(self.lane_bar(L[0], GOLD[k]["new_lx"], GOLD[k]["new_rx"],
                                                                  ORANGE)))
            # the two inner points the rule compares, and their distance (Codex review 2: show what is tested)
            new_dots = VGroup(*[self.lane_dot(L[1], x, GREEN) for x in (s["new_c1"], s["new_c2"])])
            new_cnt = VGroup(tex(rf"\text{{step }}{k + 1}", 28),
                             tex(rf"\text{{evaluations: }}{k + 3}", 28),     # 2 to start, then 1 per step
                             tex(r"|x_{\text{best}}-x_{\text{new}}|=" + num(s["gap"], 4), 28))
            new_cnt.arrange(DOWN, aligned_edge=LEFT, buff=0.15).align_to([-3.4, 0, 0], LEFT).set_y(-2.65)
            anims += [FadeIn(new_cnt), FadeIn(new_dots)]  # cross-fade: Transform garbles changing digits
            if counter is not None:
                anims += [FadeOut(counter), FadeOut(pdots)]
            self.play(*anims, run_time=per)
            counter, pdots = new_cnt, new_dots
            if k == n_off - 1:
                stop_t = label("stopped: width 0.54", 24, ORANGE).next_to(L[0]["nl"], DOWN, buff=0.45)
                self.play(FadeIn(stop_t), run_time=0.4)
        self.until_phrase("lands within")
        L2 = self.lanes(-2.7, -2.1, ["solution's stop", "lecture's rule"], [ORANGE, GREEN], [1.3, -0.6], 0.1, 1)
        nb = [self.lane_bar(L2[0], GOLD[-1]["new_lx"], GOLD[-1]["new_rx"], ORANGE),
              self.lane_bar(L2[1], REP[-1]["new_lx"], REP[-1]["new_rx"], GREEN)]
        tl = self.true_line(L2, T_STAR)
        res = VGroup(tex(num(GOLD_X, 3) + r",\ \text{error }" + num(abs(GOLD_X - T_STAR), 4), 26, ORANGE)
                     .next_to(L2[0]["nl"], DOWN, buff=0.45),
                     tex(r"\text{returned }" + num(REP_X, 4) + r",\ \text{error }" + num(abs(REP_X - T_STAR), 4),
                         26, GREEN).next_to(L2[1]["nl"], DOWN, buff=0.45))
        if REP_EVALS != len(REP) + 2:
            raise ValueError(f"evaluation count {REP_EVALS} does not match {len(REP)} steps")
        ret = self.lane_dot(L2[1], REP_X, GREEN, r=0.09)
        gap_t = tex(r"|x_{\text{best}}-x_{\text{new}}|\approx" + num(REP[-1]["gap"], 4) + r"<0.01\Rightarrow"
                    r"\text{stop}", 28).next_to(rules, DOWN, buff=0.25).align_to(rules, LEFT)
        self.play(FadeOut(VGroup(*[l["group"] for l in L])), FadeOut(stop_t), FadeOut(bars[0]), FadeOut(bars[1]),
                  FadeOut(pdots), FadeIn(VGroup(*[l["group"] for l in L2])), FadeIn(nb[0]), FadeIn(nb[1]),
                  FadeIn(gap_t), run_time=0.9)
        self.play(Create(tl), FadeIn(ret, scale=0.5), FadeIn(res), run_time=0.9)
        self.finish_beat()

    def part_parabola(self):
        # 15) part d: the parabola through three points
        self.beat("parabola")
        self.clear_all(run_time=0.6)
        v = self.slice_view("full")
        self.v = v
        s = BRENT[1]                                      # the first parabola: through -3, 0.708 and -0.708
        xs3 = [s["lx"], s["cx"], s["rx"]]
        a, b, c = s["abc"]
        par = self.parabola(v, a, b, c)
        pts = VGroup(*[Dot(v["ax"].c2p(x, G1(x)), radius=0.08, color=INK).set_z_index(4) for x in xs3])
        # the first label up and to the right: straight up it met the "40" of the y axis (Codex review 2)
        p_lab = VGroup(*[tex(rf"(x_{i + 1},y_{i + 1})", 24, INK).next_to(p, UP + RIGHT if i == 0 else UP, buff=0.12)
                         for i, p in enumerate(pts)])
        m0 = tex(r"p(x)=a x^2+b x+c", 32, RED)
        m1 = tex(r"a x_j^2+b x_j+c=y_j,\quad j=1,2,3", 30)
        m2 = tex(r"\underbrace{\begin{pmatrix}x_1^2&x_1&1\\x_2^2&x_2&1\\x_3^2&x_3&1\end{pmatrix}}_{\Lambda}"
                 r"\begin{pmatrix}a\\b\\c\end{pmatrix}=\begin{pmatrix}y_1\\y_2\\y_3\end{pmatrix}", 30)
        m3 = tex(r"x_j\ \text{distinct}\ \Rightarrow\ \begin{pmatrix}a\\b\\c\end{pmatrix}="
                 r"\Lambda^{-1}\begin{pmatrix}y_1\\y_2\\y_3\end{pmatrix}", 30)
        mb = self.panel(label("a parabola through three points", 24, MUTED), m0, m1, m2, m3, top=2.45, buff=0.22)
        self.play(FadeIn(v["frame"]), Create(v["curve"]), FadeIn(v["name"]), FadeIn(mb[0]), run_time=1.0)
        # the red parabola appears when it is named, so the blue g is never taken for it (Codex review 2)
        self.until_phrase("a parabola")
        self.play(Create(par), FadeIn(m0), run_time=1.0)
        self.until_phrase("through three points")
        self.play(FadeIn(pts), FadeIn(p_lab), run_time=0.6)
        self.until_phrase("gives three linear equations")
        self.show(m1)
        self.until_phrase("The matrix rows are")
        self.show(m2)
        self.until_phrase("distinct x values make it invertible")
        self.show(m3)
        self.finish_beat()
        self.par, self.pts, self.p_lab, self.mb = par, pts, p_lab, mb

        # 16) the vertex; smooth versus corners
        self.beat("vertex")
        vx = s["vertex"]
        vy = a * vx * vx + b * vx + c
        vmark = Circle(radius=0.09, color=RED, stroke_width=3).move_to(v["ax"].c2p(vx, vy)).set_z_index(5)
        vline = DashedLine(v["ax"].c2p(vx, v["yr"][0]), v["ax"].c2p(vx, vy), color=RED, stroke_width=2,
                           dash_length=0.06)
        q1 = tex(r"a>0:\quad x_{\text{new}}=-\frac{b}{2a}\approx" + num(vx, 2), 32, RED)
        q2 = label("smooth minimum: good fit; corners: approximation", 22, MUTED)
        qb = self.panel(q1, q2, top=mb.get_bottom()[1] - 0.3)
        self.until_phrase("If a is positive")
        self.play(FadeIn(vmark), Create(vline), FadeIn(q1), run_time=0.9)
        self.until_phrase("Our slice has corners")
        self.show(q2)
        self.finish_beat()
        self.vmark, self.vline, self.qb = vmark, vline, qb

    def parabola(self, v, a, b, c):
        xs = np.linspace(*v["xr"], 500)
        ys = a * xs ** 2 + b * xs + c
        ok = (ys >= v["yr"][0]) & (ys <= v["yr"][1])
        pts = np.column_stack([xs[ok], ys[ok]])
        line = polyline(v["ax"], pts, RED, 3)
        return DashedVMobjectOf(line)

    def part_brent(self):
        v = self.v
        # 17) the sheet's simplified Brent: golden step, first parabola, shrink
        self.beat("brent_start")
        self.play(FadeOut(self.mb), FadeOut(self.qb), FadeOut(self.p_lab), run_time=0.5)
        hdr = tex(r"\text{step}\quad\text{proposal}\quad\text{kept bracket}", 28, MUTED)
        rows = []
        for k, s in enumerate(BRENT):
            prop = "golden" if s["kind"] == "golden" else num(s["vertex"], 3)
            rows.append(tex(rf"{k + 1}\quad\text{{{prop}}}\quad[{num(s['new_lx'])},\ {num(s['new_rx'])}]", 28)
                        if s["kind"] == "golden" else
                        tex(rf"{k + 1}\quad{prop}\quad[{num(s['new_lx'])},\ {num(s['new_rx'])}]", 28))
        tb = self.panel(label("the sheet's simplified Brent", 24, MUTED), hdr, *rows, top=2.45, buff=0.18)
        br = self.bracket(v, -3, 3)
        self.show(tb[0], hdr, run_time=0.5)
        self.play(Create(br), run_time=0.5)
        self.play(br.animate.become(self.bracket(v, BRENT[0]["new_lx"], BRENT[0]["new_rx"])), FadeIn(rows[0]),
                  run_time=0.8)
        self.until_phrase("a parabola through the bracket ends")
        self.play(Indicate(self.pts, color=INK), soft_wiggle(self.par), run_time=1.0)
        self.until_phrase("proposes about minus two point seven")
        self.play(Indicate(self.vmark, color=RED), run_time=0.8)
        self.until_phrase("It beats the inner point")
        s = BRENT[1]
        act = self.probe(v, s["vertex"], BLUE, side=RIGHT)
        self.play(FadeIn(act), run_time=0.6)
        self.play(br.animate.become(self.bracket(v, s["new_lx"], s["new_rx"])), FadeIn(rows[1]), run_time=0.8)
        self.finish_beat()

        # 18) the next two parabolas in the zoomed view: model versus actual
        self.beat("brent_more")
        z = self.slice_view("zoom")
        zbr = self.bracket(z, BRENT[1]["new_lx"], BRENT[1]["new_rx"])
        self.play(FadeOut(v["group"]), FadeOut(self.par), FadeOut(self.pts), FadeOut(self.vmark), FadeOut(self.vline),
                  FadeOut(act), FadeOut(br), FadeIn(z["group"]), FadeIn(zbr), run_time=0.9)
        gaps = []
        olds = VGroup()
        for k, phrase in ((2, "The next vertices are"), (3, "and minus two point four one")):
            self.until_phrase(phrase)
            s = BRENT[k]
            a, b, c = s["abc"]
            par = self.parabola(z, a, b, c)
            vx = s["vertex"]
            vy = a * vx * vx + b * vx + c
            vm = Circle(radius=0.09, color=RED, stroke_width=3).move_to(z["ax"].c2p(vx, vy)).set_z_index(5)
            act = self.probe(z, vx, BLUE, side=RIGHT, value=False)
            gap = DashedLine(z["ax"].c2p(vx, vy), z["ax"].c2p(vx, G1(vx)), color=RED, stroke_width=3,
                             dash_length=0.05)
            self.play(*([FadeOut(olds)] if len(olds) else []), Create(par), FadeIn(vm), run_time=0.9)
            self.play(FadeIn(act), Create(gap), zbr.animate.become(self.bracket(z, s["new_lx"], s["new_rx"])),
                      FadeIn(rows[k]), run_time=0.8)
            gaps.append(gap)
            olds = VGroup(par, vm)
        self.until_phrase("See how far the parabola's prediction")
        self.play(*[Indicate(g, color=RED, scale_factor=1.3) for g in gaps], run_time=1.2)
        self.finish_beat()

        # 19) the fourth parabola in a micro view: model 29.878, actual 29.911, best 29.903
        self.beat("brent_stop")
        m = self.slice_view("micro")
        s = BRENT[4]
        a, b, c = s["abc"]
        vx = s["vertex"]
        vy = a * vx * vx + b * vx + c
        self.clear_all(keep=[tb, *tb], run_time=0.6)
        par = self.parabola(m, a, b, c)
        self.play(FadeIn(m["group"]), run_time=0.8)
        self.until_phrase("The fourth vertex")
        vm = Circle(radius=0.1, color=RED, stroke_width=3).move_to(m["ax"].c2p(vx, vy)).set_z_index(5)
        self.play(Create(par), FadeIn(vm), run_time=0.9)
        # the three values in a callout list under the table, not next to the dots (there "best" crossed the curve,
        # Codex review 2); the marker in front of each value is the marker on the plot
        act = Dot(m["ax"].c2p(vx, G1(vx)), radius=0.08, color=BLUE).set_z_index(5)
        inc = Dot(m["ax"].c2p(BRENT_X, BRENT_F), radius=0.08, color=ORANGE).set_z_index(5)
        vm_t = row(Circle(radius=0.08, color=RED, stroke_width=3), tex(r"\text{model at the vertex: }" + num(vy, 3),
                                                                       26, RED))
        act_t = row(Dot(radius=0.08, color=BLUE), tex(r"\text{actual } g\text{ there: }" + num(G1(vx), 3), 26, BLUE))
        inc_t = row(Dot(radius=0.08, color=ORANGE), tex(r"\text{best so far: }" + num(BRENT_F, 3), 26, ORANGE))
        callouts = self.panel(vm_t, act_t, inc_t, top=tb.get_bottom()[1] - 0.3, buff=0.16)
        self.until_phrase("is predicted at")
        self.play(FadeIn(vm_t), Indicate(vm, color=RED), run_time=0.6)
        self.until_phrase("but really scores")
        self.play(FadeIn(act), FadeIn(act_t), run_time=0.6)
        self.until_phrase("worse than the best")
        self.play(FadeIn(inc), FadeIn(inc_t), FadeIn(rows[4]), run_time=0.6)
        self.until_phrase("The best point stays")
        self.play(Indicate(inc, color=ORANGE, scale_factor=1.8), run_time=0.9)
        self.until_phrase("is off by")
        star = DashedLine(m["ax"].c2p(T_STAR, m["yr"][0]), m["ax"].c2p(T_STAR, m["yr"][1]), color=INK,
                          stroke_width=2.5, dash_length=0.08)
        star_t = tex(r"\theta_1^*", 28, INK).next_to(m["ax"].c2p(T_STAR, m["yr"][1]), LEFT, buff=0.1).shift(
            0.25 * DOWN)
        y = self.lane_y(m) + 0.3
        meas = DoubleArrow([m["ax"].c2p(T_STAR, 0)[0], y, 0], [m["ax"].c2p(BRENT_X, 0)[0], y, 0], buff=0,
                           color=INK, stroke_width=2.5, tip_length=0.12)
        # two rows: on one line it was 5.7 units wide and left the frame at 720p (render check 2026-12-04)
        printed = VGroup(tex(r"\theta_1\approx" + num(BRENT_X, 6) + r",\ g\approx" + num(BRENT_F, 6), 26, ORANGE),
                         label("(the sheet's printed output)", 22, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        err = tex(r"\text{error}\approx" + num(abs(BRENT_X - T_STAR), 4) + r">0.01", 30, RED)
        # the result takes the callouts' place (below them it would leave the frame)
        res_rows = VGroup(printed, err).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        fit(res_rows, 6.8 - PL).align_to(callouts, UP).align_to(callouts, LEFT)
        self.play(FadeOut(callouts), Create(star), FadeIn(star_t), Create(meas), FadeIn(printed), FadeIn(err),
                  run_time=0.9)
        self.finish_beat()

        # 20) R's optimize(): the safeguarded Brent, side by side with the sheet's version
        self.beat("brent_repair")
        self.clear_all(run_time=0.6)
        r1 = label("full Brent (lecture): parabola step only if inside the bracket", 22, MUTED)
        r2 = label("and shorter than half the step before last; else a golden step;", 22, MUTED)
        r3 = label("stop on the bracket width", 22, MUTED)
        rb = self.panel(r1, r2, r3, left=-6.5, top=2.6, buff=0.12)
        sheet_pts = [BRENT[0]["c1"], BRENT[0]["c2"]] + [s["vertex"] for s in BRENT[1:]]
        opt_pts = list(dict.fromkeys(OPT[:, 0]))                     # 13 distinct points (14 calls), in order
        L = self.lanes(-3, 3, ["sheet's Brent", "R optimize()"], [ORANGE, TEAL], [0.6, -1.2], 1.0, 0)
        # the lanes are on screen from the first words (Codex review 2: not a prose slide)
        self.play(*[FadeIn(l["group"]) for l in L], FadeIn(r1), run_time=0.7)
        self.until_phrase("accepts a parabola step only")
        self.show(r2, run_time=0.5)
        self.until_phrase("Otherwise it takes a golden step")
        self.show(r3, run_time=0.5)
        self.until_phrase("It evaluates thirteen distinct points")
        per = max(0.2, (self._t0 + self._dur - self.renderer.time - 3.2) / len(opt_pts))
        cnt, dots = None, VGroup()
        for k in range(len(opt_pts)):
            new = [self.lane_dot(L[1], opt_pts[k], TEAL)]
            if k < len(sheet_pts):
                new.append(self.lane_dot(L[0], sheet_pts[k], ORANGE))
            dots.add(*new)
            new_cnt = tex(rf"\text{{distinct points: }}{k + 1}", 26).next_to(L[1]["nl"], DOWN, buff=0.5).align_to(
                L[1]["nl"], LEFT)
            anims = [FadeIn(d, scale=0.5) for d in new] + [FadeIn(new_cnt)]
            if cnt is not None:
                anims.append(FadeOut(cnt))
            self.play(*anims, run_time=per)
            cnt = new_cnt
        # zoom both lanes so the last, close evaluations separate (on [-3, 3] they collapse into one dot)
        L2 = self.lanes(-2.8, -2.3, ["sheet's Brent", "R optimize()"], [ORANGE, TEAL], [0.6, -1.2], 0.1, 1)
        dots2 = VGroup(*[self.lane_dot(L2[1], x, TEAL) for x in opt_pts if -2.8 <= x <= -2.3],
                       *[self.lane_dot(L2[0], x, ORANGE) for x in sheet_pts if -2.8 <= x <= -2.3])
        tl = self.true_line(L2, T_STAR)
        # under each lane, right-aligned: above the top lane it ran into the true-minimiser label
        res = VGroup(tex(num(BRENT_X, 4) + r",\ \text{error }" + num(abs(BRENT_X - T_STAR), 4), 26, ORANGE)
                     .next_to(L2[0]["nl"], DOWN, buff=0.5).align_to(L2[0]["nl"], RIGHT),
                     tex(num(OPT_X, 4) + r",\ \text{error }" + num(abs(OPT_X - T_STAR), 4), 26, TEAL)
                     .next_to(L2[1]["nl"], DOWN, buff=0.5).align_to(L2[1]["nl"], RIGHT))
        self.play(FadeOut(VGroup(*[l["group"] for l in L])), FadeOut(dots),
                  FadeIn(VGroup(*[l["group"] for l in L2])), FadeIn(dots2), run_time=0.9)
        self.play(Create(tl), FadeIn(res), run_time=0.7)
        self.finish_beat()

    def part_compare(self):
        # 21) all four answers on one number line, with the +-0.01 band around the true minimiser
        self.beat("compare")
        self.clear_all(run_time=0.6)
        lo, hi = -2.48, -2.39
        names = ["golden, sheet", "Brent, sheet", "golden, lecture", "R optimize()"]
        xs = [GOLD_X, BRENT_X, REP_X, OPT_X]
        cols = [ORANGE, ORANGE, GREEN, TEAL]
        errs = [abs(x - T_STAR) for x in xs]
        L = self.lanes(lo, hi, names, cols, [1.5, 0.5, -0.5, -1.5], 0.03, 2, length=4.2)
        band_l, band_r = L[0]["nl"].n2p(T_STAR - 0.01)[0], L[0]["nl"].n2p(T_STAR + 0.01)[0]
        band = Rectangle(width=band_r - band_l, height=3.6, stroke_width=0, fill_color=MUTED, fill_opacity=0.18)
        band.move_to([(band_l + band_r) / 2, 0.15, 0])
        tl = self.true_line(L, T_STAR)
        band_t = tex(r"\pm0.01", 24, MUTED).next_to(tl[1], LEFT, buff=0.3)    # under the band it met tick labels
        dots = [self.lane_dot(l, x, col, r=0.08) for l, x, col in zip(L, xs, cols)]
        # the errors as a bar chart (labels on the bars), the requested accuracy as a dashed line
        bx = Axes(x_range=[0, 4, 1], y_range=[0, 0.03, 0.01], x_length=4.4, y_length=3.2, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": False})
        bx.align_to([2.1, 0, 0], LEFT).align_to([0, -1.75, 0], DOWN)
        bars = [Rectangle(width=0.7, height=bx.c2p(0, e)[1] - bx.c2p(0, 0)[1], stroke_width=0, fill_color=col,
                          fill_opacity=0.85).move_to(bx.c2p(k + 0.5, e / 2)) for k, (e, col) in enumerate(zip(errs, cols))]
        vals = [tex(num(e, 4), 24, col).next_to(b, UP, buff=0.08) for e, col, b in zip(errs, cols, bars)]
        short = ["golden\nsheet", "Brent\nsheet", "golden\nlecture", "optimize"]
        bnames = [label(s, 20, col).next_to(bx.c2p(k + 0.5, 0), DOWN, buff=0.1) for k, (s, col) in
                  enumerate(zip(short, cols))]
        req = DashedLine(bx.c2p(0, 0.01), bx.c2p(4, 0.01), color=RED, stroke_width=2.5, dash_length=0.08)
        req_t = tex(r"\text{requested }0.01", 24, RED).next_to(bx.c2p(4, 0.01), UP, buff=0.08).align_to(bx, RIGHT)
        b_title = label("error of the returned point", 22, MUTED).next_to(bx, UP, buff=0.25).align_to(bx, LEFT)
        self.play(*[FadeIn(l["group"]) for l in L], FadeIn(band), FadeIn(band_t), Create(tl), FadeIn(bx),
                  FadeIn(b_title), Create(req), FadeIn(req_t), run_time=1.0)
        self.play(*[FadeIn(d, scale=0.5) for d in dots[:2]],
                  *[GrowFromEdge(b, DOWN) for b in bars[:2]], *[FadeIn(m) for m in vals[:2] + bnames[:2]],
                  run_time=0.9)
        self.until_phrase("The repaired runs")
        self.play(*[FadeIn(d, scale=0.5) for d in dots[2:]],
                  *[GrowFromEdge(b, DOWN) for b in bars[2:]], *[FadeIn(m) for m in vals[2:] + bnames[2:]],
                  run_time=0.9)
        self.play(Indicate(req, color=RED), run_time=0.8)
        self.until_phrase("On a smooth function")
        lec = row(label("smooth function (lecture):", 22, MUTED), tex(r"\approx45\ \text{golden vs.}\ \approx15\ "
                                                                     r"\text{Brent steps}", 28))
        lec.to_edge(DOWN, buff=0.45).align_to([-6.5, 0, 0], LEFT)
        self.show(lec)
        self.finish_beat()

        # 22) takeaway card
        self.beat("takeaway")
        self.clear_all(run_time=0.6)
        k1 = row(label("Golden ratio search", 26, ORANGE), label("single valley; bracket × 0.618 per step;", 24),
                 label("one new evaluation", 24))
        k2 = row(label("Stop when the inner points are close,", 24), label("not on an unchanged best point", 24, RED))
        k3 = row(label("Brent", 26, RED), label("vertex of a parabola through 3 points", 24),
                 tex(r"(x_j\ \text{distinct},\ a>0)", 28))
        k4 = row(label("needs golden steps as a safeguard; fastest near a smooth minimum", 24))
        rows = VGroup(k1, k2, k3, k4).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        fit(rows, 12.4)
        box = RoundedRectangle(corner_radius=0.15, width=rows.width + 0.7, height=rows.height + 0.6,
                               stroke_color=MUTED, stroke_width=2)
        rows.move_to(box)
        card = VGroup(box, rows).move_to([0, -0.2, 0])
        self.play(Create(box), run_time=0.6)
        self.until_phrase("Golden ratio search shrinks")
        self.show(k1)
        self.until_phrase("should stop when its two inner points are close")
        self.show(k2)
        self.until_phrase("Brent jumps to a parabola's vertex")
        self.show(k3)
        self.until_phrase("needs golden steps as a safeguard")
        self.show(k4)
        self.play(Circumscribe(card, color=MUTED), run_time=1.2)
        self.finish_beat()
        self.wait(1.5)


def DashedVMobjectOf(line):
    from manim import DashedVMobject
    return DashedVMobject(line, num_dashes=60, dashed_ratio=0.55)
