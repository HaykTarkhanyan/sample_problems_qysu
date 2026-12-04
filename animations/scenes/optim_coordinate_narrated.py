"""Narrated worked solution, LMU "Optimization in Machine Learning" (WS 2024/25), sheet 5, exercise 1, parts f-g:
coordinate-wise golden ratio search on the linear SVM objective (no intercept, lambda = 1). The official run
(probes of the first three searches shown on their lines, then searches 4-10 that change nothing), the orthogonal
zig-zag, why it froze (each search returns one of the few probes it visits), a repaired run (golden search with the
lecture's stopping rule) and the exact-line-search path in a zoomed inset, a caution about non-smooth functions (sheet 12,
exercise 2), and the minimiser's decision boundary on the data. Numbers from scenes/_optim.py, checked by
tools/non_essential/optim_check.py. English narration, 13 beats.

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/optim_coordinate.en.json \
        media/narration/optim_coordinate/
    uv run python tools/soften_breaths.py media/narration/optim_coordinate/
    uv run python tools/level_narration.py media/narration/optim_coordinate/
    uv run python tools/non_essential/check_anchors.py scenes/optim_coordinate_narrated.py \
        narration/optim_coordinate.en.json
    uv run python tools/render_check.py scenes/optim_coordinate_narrated.py OptimCoordinateNarrated
Video length follows the narration (about 3.5 min).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow, FadeIn, FadeOut,
    GrowFromCenter,
    Indicate, LaggedStart, Line, Rectangle, RightAngle, RoundedRectangle, VGroup, linear,
)

from _optim import (BG, BLUE, GREEN, INK, MUTED, ORANGE, PURPLE, RED, TEAL, X5, Y5, HouseScene,  # noqa: E402
                    contour_lines, coordinate_exact, coordinate_golden, fit, golden_ratio, golden_lecture, label, num,
                    polyline, row, svm_f, svm_f_grid, tex)
from contourpy import contour_generator  # noqa: E402
from narration import NarratedScene, soft_wiggle  # noqa: E402

OFFICIAL = coordinate_golden()                                         # (0,0) -> ... -> (-2.1246, 1.5836) x 7
REPAIRED = coordinate_golden(search=lambda g: golden_lecture(g)[0])    # lecture rule (Q9): f = 29.698 after 10
EXACT = coordinate_exact(30)
THETA_STAR = np.array(coordinate_exact(200)[-1][:2])                  # (-2.195049, 1.651670)
F_STAR = svm_f(THETA_STAR)
LEVELS = (30, 32, 35, 40, 50, 60, 75, 90, 110, 130)
PL = 0.7                                                               # left edge of the panel
INSET = ((-2.27, -2.08), (1.50, 1.69))                                 # zoom window around the minimum


def search_trace(i, point):
    """The golden probes of official search i (0-based) started from `point`: list of (lx, rx, c1, c2) per step,
    and whether it searches theta_1 (i even) or theta_2."""
    t1, t2 = point
    if i % 2 == 0:
        _, _, tr = golden_ratio(lambda t: svm_f([t, t2]))
    else:
        _, _, tr = golden_ratio(lambda t: svm_f([t1, t]))
    return tr, i % 2 == 0


class OptimCoordinateNarrated(NarratedScene, HouseScene):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "optim_coordinate"

    def panel(self, *rows, left=PL, top=2.55, buff=0.26):
        b = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=buff)
        fit(b, 6.8 - left)
        return b.align_to([left, 0, 0], LEFT).align_to([0, top, 0], UP)

    def show(self, *mobs, run_time=0.7):
        self.play(*[FadeIn(m, shift=0.08 * UP) for m in mobs], run_time=run_time)

    def p(self, t1, t2):
        return self.ax.c2p(t1, t2)

    def readout(self, k, fval, width=None):
        """f after search k; with `width`, also why the search stopped (Codex review 2: show the failure)."""
        t = tex(rf"\text{{search }}{k}:\quad f\approx" + num(fval, 2), 32)
        if width is not None:
            why = tex(r"\text{best unchanged}\Rightarrow\text{stop, bracket still }" + num(width, 2)
                      + r"\text{ wide}", 26, ORANGE)
            t = VGroup(t, why).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        return t.align_to([PL, 0, 0], LEFT).align_to([0, -2.55, 0], UP)

    def set_readout(self, new, run_time=0.4):
        anims = [FadeIn(new)]
        if self.ro is not None:
            anims.append(FadeOut(self.ro))
        self.play(*anims, run_time=run_time)
        self.ro = new

    def run_search(self, i, fast=False):
        """Official search i: its line, the probes closing in (bracket bar on the line), the move on the map, and
        beside the map the slice of f along the search line with the probes on the curve (owner, 2026-12-05: show
        more; Codex review 2: show what golden search compares)."""
        start = OFFICIAL[i][:2]
        end = OFFICIAL[i + 1][:2]
        tr, horiz = search_trace(i, start)
        g = (lambda t: svm_f([t, start[1]])) if horiz else (lambda t: svm_f([start[0], t]))

        def pt(s):
            return self.p(s, start[1]) if horiz else self.p(start[0], s)

        # the inset: f along the search line on [-3, 3]
        ts = np.linspace(-3, 3, 240)
        gs = np.array([g(t) for t in ts])
        ylo, yhi = float(gs.min()) - 2, float(gs.max()) + 2
        sx = Axes(x_range=[-3, 3, 1], y_range=[ylo, yhi, (yhi - ylo) / 4], x_length=5.0, y_length=2.4, tips=False,
                  x_axis_config={"color": MUTED, "stroke_width": 1.2, "include_ticks": False},
                  y_axis_config={"stroke_opacity": 0, "include_ticks": False})
        sx.align_to([PL + 0.6, 0, 0], LEFT).align_to([0, -2.15, 0], DOWN)
        s_curve = polyline(sx, np.column_stack([ts, gs]), TEAL, 3)
        var = r"\theta_1" if horiz else r"\theta_2"
        fixed = rf"\theta_2={num(start[1], 2)}" if horiz else rf"\theta_1={num(start[0], 2)}"
        s_name = tex(rf"f\ \text{{along the line}}\ {fixed}", 26, TEAL).next_to(sx, UP, buff=0.1).align_to(sx, LEFT)
        s_var = tex(var, 24, MUTED).next_to(sx.c2p(3, ylo), RIGHT, buff=0.08)
        s_bar_y = sx.c2p(0, ylo)[1] - 0.18

        def sbar(a, b):
            return Line([sx.c2p(a, 0)[0], s_bar_y, 0], [sx.c2p(b, 0)[0], s_bar_y, 0], color=ORANGE, stroke_width=6)

        line = DashedLine(pt(-3), pt(3), color=MUTED, stroke_width=2, dash_length=0.08)
        rt = 0.35 if fast else 0.6
        self.play(Create(line), FadeIn(sx), Create(s_curve), FadeIn(s_name), FadeIn(s_var), run_time=rt * 1.3)
        bar = Line(pt(-3), pt(3), color=ORANGE, stroke_width=7, stroke_opacity=0.6)
        ibar = sbar(-3, 3)
        self.play(FadeIn(bar), FadeIn(ibar), run_time=rt * 0.6)
        probes = VGroup()
        for s in tr:
            new = VGroup(Dot(pt(s["c1"]), radius=0.06, color=ORANGE), Dot(pt(s["c2"]), radius=0.06, color=ORANGE),
                         Dot(sx.c2p(s["c1"], g(s["c1"])), radius=0.06, color=ORANGE),
                         Dot(sx.c2p(s["c2"], g(s["c2"])), radius=0.06, color=ORANGE))
            self.play(FadeOut(probes), FadeIn(new), bar.animate.put_start_and_end_on(pt(s["new_lx"]),
                                                                                     pt(s["new_rx"])),
                      ibar.animate.become(sbar(s["new_lx"], s["new_rx"])), run_time=rt)
            probes = new
        seg = Line(self.p(*start), self.p(*end), color=ORANGE, stroke_width=5)
        dot = Dot(self.p(*end), radius=0.08, color=ORANGE).set_z_index(5)
        ret = end[0] if horiz else end[1]
        ret_dot = Dot(sx.c2p(ret, g(ret)), radius=0.09, color=ORANGE)
        self.play(FadeOut(probes), FadeOut(bar), Create(seg), FadeIn(dot), FadeIn(ret_dot, scale=0.5), run_time=rt * 1.4)
        self.play(FadeOut(line), run_time=0.3)
        self.inset = VGroup(sx, s_curve, s_name, s_var, ibar, ret_dot)
        return seg, dot, [s[c] for s in tr for c in ("c1", "c2")], horiz, tr[-1]["new_rx"] - tr[-1]["new_lx"]

    def construct(self):
        self.ro = None
        head = fit(label("Coordinate-wise search", 30), 13.4)
        head.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.55)
        ax = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=6.2, y_length=6.2, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        ax.align_to([-6.3, 0, 0], LEFT).align_to([0, -3.45, 0], DOWN)
        self.ax = ax
        nums = VGroup(*[tex(str(k), 22, MUTED).next_to(ax.c2p(k, 0), DOWN, buff=0.06) for k in (-2, -1, 1, 2)],
                      *[tex(str(k), 22, MUTED).next_to(ax.c2p(0, k), RIGHT, buff=0.06) for k in (-2, -1, 1, 2)],
                      tex(r"\theta_1", 26, MUTED).next_to(ax.c2p(3, 0), RIGHT, buff=0.1),
                      tex(r"\theta_2", 26, MUTED).next_to(ax.c2p(0, 3), UP, buff=0.08))
        # level curves coloured teal (low f) to pink (high f) (owner, 2026-12-05: more colour)
        cl = contour_lines(ax, svm_f_grid, (-3, 3), (-3, 3), LEVELS, n=181, width=1.8, ramp=True)
        conts = VGroup(*[cl[c] for c in LEVELS])

        # 1) intro: the data in a small plot, the objective, the contour map
        self.beat("intro")
        obj = tex(r"f(\boldsymbol\theta)=\|\boldsymbol\theta\|_2^2+\sum_{i=1}^{50}\max\big(0,\ "
                  r"1-y_i\boldsymbol\theta^{\top}\mathbf x_i\big)", 30)
        # the setup in one line, so the video stands on its own (Codex review 2)
        setup = row(label("50 labelled points, linear SVM, no intercept,", 22, MUTED), tex(r"\lambda=1", 28, MUTED))
        ob = self.panel(obj, setup, top=2.6, buff=0.16)
        tax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1, 0.5], x_length=2.6, y_length=2.6, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1.2, "include_ticks": False})
        tax.align_to([PL + 0.6, 0, 0], LEFT).align_to([0, -2.9, 0], DOWN)
        thumb = VGroup(tax)
        for x, y in zip(X5, Y5):
            c = tax.c2p(*x)
            if y > 0:
                thumb.add(Circle(radius=0.05, color=GREEN, stroke_width=2).move_to(c))
            else:
                d = 0.045
                thumb.add(VGroup(Line(c + [-d, -d, 0], c + [d, d, 0], color=PURPLE, stroke_width=2),
                                 Line(c + [-d, d, 0], c + [d, -d, 0], color=PURPLE, stroke_width=2)))
        thumb_leg = VGroup(tex("y=+1", 24, GREEN), tex("y=-1", 24, PURPLE)).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.15)
        thumb_leg.next_to(tax, RIGHT, buff=0.3).align_to(tax, UP)
        self.play(FadeIn(head), Create(ax), FadeIn(nums), run_time=1.0)
        self.until_phrase("The data are the fifty labelled points")
        self.play(FadeIn(setup, shift=0.08 * UP), FadeIn(thumb), FadeIn(thumb_leg), run_time=0.9)
        self.until_phrase("the linear SVM objective")
        self.play(FadeIn(obj, shift=0.08 * UP), LaggedStart(*[Create(c) for c in conts], lag_ratio=0.1),
                  run_time=2.0)
        self.until_phrase("Here is the contour map")
        self.play(LaggedStart(*[Indicate(c, color=c[0].get_color(), scale_factor=1.02) for c in conts],
                              lag_ratio=0.08), run_time=1.6)
        self.finish_beat()

        # 2) the plan
        self.beat("plan")
        r1 = row(label("start at", 24), tex(r"(0,\,0)", 32))
        r2 = row(tex(r"\theta_1\,|\,\theta_2\ \text{fixed},\ \text{then}\ \theta_2\,|\,\theta_1\ \text{fixed},\ "
                     r"\dots", 30))
        r3 = row(label("10 golden searches on", 24), tex(r"[-3,\,3]", 30), label("with", 24),
                 label("the sheet's stopping test", 24, ORANGE))
        r4 = row(label("slices of a convex f are convex: golden search valid", 24, MUTED))
        pb = self.panel(r1, r2, r3, r4, top=ob.get_bottom()[1] - 0.4)
        start = Dot(self.p(0, 0), radius=0.09, color=INK).set_z_index(5)
        # the two search directions at the start: first along theta_1, then along theta_2
        d1 = DoubleArrow(self.p(-1.2, 0), self.p(1.2, 0), buff=0, color=ORANGE, stroke_width=4, tip_length=0.18)
        d2 = DoubleArrow(self.p(0, -1.2), self.p(0, 1.2), buff=0, color=ORANGE, stroke_width=4, tip_length=0.18)
        self.play(FadeOut(thumb), FadeOut(thumb_leg), run_time=0.5)
        self.show(r1)
        self.play(FadeIn(start, scale=0.5), run_time=0.5)
        self.until_phrase("and alternate")
        self.play(FadeIn(r2, shift=0.08 * UP), GrowFromCenter(d1), run_time=0.7)
        self.until_phrase("then over theta sub two")
        self.play(GrowFromCenter(d2), d1.animate.set_opacity(0.35), run_time=0.7)
        self.play(d1.animate.set_opacity(1), d2.animate.set_opacity(0.35), run_time=0.5)
        self.play(d2.animate.set_opacity(1), run_time=0.4)
        self.until_phrase("ten searches in all")
        self.show(r3)
        self.until_phrase("Each slice of a convex function")
        self.show(r4)
        self.finish_beat()

        # 3-5) searches 1-3 with their probes
        probe_x, probe_y = [], []
        segs, dots = [], [start]

        self.inset = None

        def search(k):
            if self.inset is not None:                    # the previous search's slice makes room for this one
                self.play(FadeOut(self.inset), run_time=0.3)
            seg, dot, pr, horiz, width = self.run_search(k, fast=(k > 0))
            (probe_x if horiz else probe_y).extend(pr)
            segs.append(seg)
            dots.append(dot)
            self.set_readout(self.readout(k + 1, OFFICIAL[k + 1][2], width))

        self.beat("search1")
        self.play(FadeOut(pb), FadeOut(d1), FadeOut(d2), run_time=0.4)
        self.until_phrase("Its probes close in")
        search(0)
        self.finish_beat()
        self.beat("search2")
        search(1)
        self.finish_beat()
        self.beat("search3")
        search(2)
        self.finish_beat()

        # 6) searches 4-10 change nothing
        self.beat("stuck")
        per = max(0.25, (self._dur - 1.0) / 7)
        for i in range(3, 10):
            tr, horiz = search_trace(i, OFFICIAL[i][:2])
            (probe_x if horiz else probe_y).extend([s[c] for s in tr for c in ("c1", "c2")])
            t1, t2 = OFFICIAL[i][:2]
            line = DashedLine(self.p(-3, t2), self.p(3, t2)) if horiz else DashedLine(self.p(t1, -3), self.p(t1, 3))
            line.set_color(MUTED).set_stroke(width=2)
            self.play(FadeIn(line), Indicate(dots[-1], color=ORANGE, scale_factor=1.6), run_time=per * 0.7)
            self.set_readout(self.readout(i + 1, OFFICIAL[i + 1][2], tr[-1]["new_rx"] - tr[-1]["new_lx"]),
                             run_time=0.15)
            self.play(FadeOut(line), run_time=per * 0.3)
        # the sheet's printed result at its printed precision (Codex review 2)
        t1, t2, fv = OFFICIAL[-1]
        # the printed result on its own row: next to the readout it reached x = 7.79 (render check 2026-12-04)
        printed = tex(r"\boldsymbol\theta\approx(" + num(t1, 6) + r",\ " + num(t2, 6) + r"),\ f\approx" + num(fv, 6),
                      26, ORANGE)
        note = label("(the sheet's printed output)", 22, MUTED)
        final = VGroup(self.readout(10, fv), printed, note).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        self.set_readout(fit(final, 6.8 - PL).align_to([PL, 0, 0], LEFT).align_to([0, -2.4, 0], UP))
        self.finish_beat()

        # 7) the orthogonal zig-zag
        self.beat("zigzag")
        self.play(FadeOut(self.inset), run_time=0.4)
        path = VGroup(*segs)
        corners = VGroup(*[RightAngle(Line(self.p(*OFFICIAL[j][:2]), self.p(*OFFICIAL[j - 1][:2])),
                                      Line(self.p(*OFFICIAL[j][:2]), self.p(*OFFICIAL[j + 1][:2])),
                                      length=0.16, color=INK, stroke_width=2) for j in (1, 2)])
        g1 = label("orthogonal zig-zag:", 26, MUTED)
        g2 = label("every move parallel to an axis", 24)
        gb = self.panel(g1, g2, top=2.6)
        self.play(FadeOut(ob), FadeIn(g1), run_time=0.6)
        self.play(Indicate(path, color=ORANGE, scale_factor=1.05), run_time=1.0)
        self.until_phrase("every turn is a right angle")
        self.play(FadeIn(g2), Create(corners), run_time=0.8)
        self.finish_beat()

        # 8) why it froze: the few probes it visits; the true minimum
        self.beat("why_stuck")
        tick_x = VGroup(*[Line(self.p(x, -0.1), self.p(x, 0.1), color=ORANGE, stroke_width=4)
                          for x in sorted(set(np.round(probe_x, 6)))])
        tick_y = VGroup(*[Line(self.p(-0.1, y), self.p(0.1, y), color=ORANGE, stroke_width=4)
                          for y in sorted(set(np.round(probe_y, 6)))])
        w1 = label("each search returns one of the few probes it visits", 24)
        w2 = row(label("minimum:", 24), tex(r"\boldsymbol\theta^*\approx(" + num(THETA_STAR[0], 3) + r",\ "
                                            + num(THETA_STAR[1], 3) + r"),\ f^*\approx" + num(F_STAR, 3), 30, INK))
        wb = self.panel(w1, w2, top=gb.get_bottom()[1] - 0.35)
        self.until_phrase("marked on the axes")
        self.play(LaggedStart(*[Create(t) for t in [*tick_x, *tick_y]], lag_ratio=0.1), FadeIn(w1), run_time=1.2)
        self.until_phrase("The true minimum")
        star = VGroup(Line(self.p(*THETA_STAR) + [-0.1, -0.1, 0], self.p(*THETA_STAR) + [0.1, 0.1, 0], color=INK,
                           stroke_width=4),
                      Line(self.p(*THETA_STAR) + [-0.1, 0.1, 0], self.p(*THETA_STAR) + [0.1, -0.1, 0], color=INK,
                           stroke_width=4)).set_z_index(6)
        self.play(FadeIn(star, scale=0.5), FadeIn(w2), run_time=0.8)
        self.play(Circumscribe(star, color=INK, shape=Circle), run_time=1.0)
        self.finish_beat()

        # 9) repaired run: golden searches with the lecture's stopping rule
        self.beat("repair")
        rp1 = row(label("repaired: lecture's stop", 24), tex(r"|x_{\text{best}}-x_{\text{new}}|<0.01", 30, GREEN))
        rb = self.panel(rp1, top=wb.get_bottom()[1] - 0.35)
        self.play(FadeIn(rp1), path.animate.set_stroke(opacity=0.45), run_time=0.6)
        rsegs = VGroup(*[Line(self.p(*REPAIRED[j][:2]), self.p(*REPAIRED[j + 1][:2]), color=GREEN, stroke_width=4)
                         for j in range(10)])
        self.until_phrase("the zig zag goes on")
        self.play(LaggedStart(*[Create(s) for s in rsegs], lag_ratio=0.9), run_time=4.0, rate_func=linear)
        self.until_phrase("After the sheet's ten searches")
        rdot = Dot(self.p(*REPAIRED[-1][:2]), radius=0.07, color=GREEN).set_z_index(5)
        self.play(FadeIn(rdot), run_time=0.3)
        self.set_readout(tex(r"\text{repaired, search }10:\quad f\approx" + num(REPAIRED[-1][2], 2), 32, GREEN)
                         .align_to([PL, 0, 0], LEFT).set_y(-2.9))
        self.finish_beat()

        # 10) why so slow: tilted level curves; exact line searches in a zoomed inset
        self.beat("slow")
        (x0, x1), (y0, y1) = INSET
        frame_map = Rectangle(width=self.p(x1, 0)[0] - self.p(x0, 0)[0], height=self.p(0, y1)[1] - self.p(0, y0)[1],
                              color=INK, stroke_width=2).move_to(self.p((x0 + x1) / 2, (y0 + y1) / 2))
        iax = Axes(x_range=[x0, x1, 0.05], y_range=[y0, y1, 0.05], x_length=3.4, y_length=3.4, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1, "include_ticks": False})
        iax.align_to([3.2, 0, 0], LEFT).align_to([0, -3.4, 0], DOWN)
        ibox = Rectangle(width=3.4, height=3.4, color=INK, stroke_width=2).move_to(iax)
        icl = contour_lines(iax, svm_f_grid, (x0, x1), (y0, y1), (29.65, 29.66, 29.68, 29.7, 29.73, 29.77),
                            n=121, width=1.2, ramp=True)
        first = next(j for j, p in enumerate(EXACT) if x0 <= p[0] <= x1 and y0 <= p[1] <= y1)
        ipath = VGroup(*[Line(iax.c2p(*EXACT[j][:2]), iax.c2p(*EXACT[j + 1][:2]), color=PURPLE, stroke_width=3)
                         for j in range(first, len(EXACT) - 1)])
        # the valley: the long axis of the level curve f = 29.70 near the minimum (first principal direction)
        gx_, gy_ = np.meshgrid(np.linspace(x0, x1, 121), np.linspace(y0, y1, 121))
        vl = max(contour_generator(x=gx_, y=gy_, z=svm_f_grid(gx_, gy_), line_type="Separate").lines(29.70), key=len)
        vdir = np.linalg.svd(vl - vl.mean(axis=0))[2][0]
        # clipped to the inset window (90% of the way to its edge in each direction)
        reach = []
        for sgn in (1, -1):
            d = sgn * vdir
            lims = [((x1 if d[0] > 0 else x0) - THETA_STAR[0]) / d[0] if abs(d[0]) > 1e-9 else np.inf,
                    ((y1 if d[1] > 0 else y0) - THETA_STAR[1]) / d[1] if abs(d[1]) > 1e-9 else np.inf]
            reach.append(0.9 * min(lims))
        v_a, v_b = THETA_STAR - reach[1] * vdir, THETA_STAR + reach[0] * vdir
        valley = DashedLine(iax.c2p(*v_a), iax.c2p(*v_b), color=TEAL, stroke_width=3, dash_length=0.08)
        low_end = v_a if v_a[1] < v_b[1] else v_b
        valley_t = label("valley", 22, TEAL).next_to(iax.c2p(*low_end), RIGHT, buff=0.1)
        valley_t.add_background_rectangle(color=BG, opacity=0.9, buff=0.03)
        istar = Dot(iax.c2p(*THETA_STAR), radius=0.06, color=INK).set_z_index(6)
        link = DashedLine(frame_map.get_right(), ibox.get_left(), color=MUTED, stroke_width=1.5, dash_length=0.06)
        s1 = label("tilted level curves: the parameters are coupled", 24)
        sb = self.panel(s1, top=2.6)
        self.play(FadeOut(self.ro), FadeOut(gb), FadeOut(wb), FadeOut(rb), run_time=0.5)
        self.show(s1, run_time=0.5)
        self.ro = None
        self.until_phrase("moves parallel to the axes")
        self.play(Create(frame_map), Create(link), FadeIn(ibox), FadeIn(VGroup(*icl.values())), FadeIn(istar),
                  run_time=1.0)
        self.until_phrase("the diagonal valley")
        self.play(Create(valley), FadeIn(valley_t), run_time=0.8)
        self.until_phrase("Even with exact line searches")
        k27 = next(k for k, p in enumerate(EXACT) if np.hypot(*(np.array(p[:2]) - THETA_STAR)) < 0.001)
        cap = tex(rf"\text{{exact line searches }}{first + 1}\text{{-}}30:\ \ \|\boldsymbol\theta-"
                  rf"\boldsymbol\theta^*\|<0.001\text{{ from search }}{k27}", 24, INK).next_to(ibox, UP, buff=0.12)
        fit(cap, 6.6).align_to(ibox, RIGHT)
        self.play(FadeIn(cap), LaggedStart(*[Create(s) for s in ipath], lag_ratio=1.0),
                  run_time=max(2.0, self._t0 + self._dur - self.renderer.time - 0.6), rate_func=linear)
        self.finish_beat()

        # 11) caution: a non-smooth function where coordinate descent stalls (sheet 12, exercise 2)
        self.beat("caution")
        self.play(FadeOut(VGroup(iax, ibox, istar, ipath, cap, link, frame_map, valley, valley_t, *icl.values())), FadeOut(sb),
                  run_time=0.6)
        gax = Axes(x_range=[-2, 2, 1], y_range=[-2, 2, 1], x_length=3.3, y_length=3.3, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1, "include_ticks": False})
        gax.align_to([PL + 0.3, 0, 0], LEFT).align_to([0, -3.3, 0], DOWN)
        gfun = lambda a, b: np.abs(a - b) + 0.1 * (a + b)              # noqa: E731
        gcl = contour_lines(gax, gfun, (-2, 2), (-2, 2), (-0.2, 0.0, 0.2, 0.4, 0.6, 0.8), n=161, width=1.2)
        gp = np.array([0.6, 0.6])
        gdot = Dot(gax.c2p(*gp), radius=0.07, color=INK).set_z_index(5)
        bad = VGroup(*[Arrow(gax.c2p(*gp), gax.c2p(*(gp + d)), buff=0, color=RED, stroke_width=4,
                             max_tip_length_to_length_ratio=0.3) for d in ((0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6))])
        good = Arrow(gax.c2p(*gp), gax.c2p(*(gp - 0.7)), buff=0, color=GREEN, stroke_width=5,
                     max_tip_length_to_length_ratio=0.3)
        c1 = label("for this SVM objective, exact searches reach the minimum", 24)
        c2 = row(label("non-smooth:", 24), tex(r"g(x)=|x_1-x_2|+0.1(x_1+x_2)", 30))
        # the "for every h" claim as a formula, not only four arrows (Codex review 2)
        c3 = tex(r"g(s+h,s)-g(s,s)=|h|+0.1h\ge0\ \text{ for all } h\ \text{(same for } x_2)", 26, RED)
        c4 = tex(r"g(s-h,s-h)-g(s,s)=-0.2h<0\ \text{ for } h>0", 26, GREEN)
        cb = self.panel(c1, c2, c3, c4, top=2.6, buff=0.2)
        self.show(c1)
        self.until_phrase("On a non-smooth one")
        self.play(FadeIn(c2), FadeIn(VGroup(*gcl.values())), FadeIn(gdot), run_time=0.9)
        self.until_phrase("stall at a corner")
        self.play(*[Create(b) for b in bad], FadeIn(c3), run_time=0.8)
        self.until_phrase("only a diagonal step would help")
        self.play(Create(good), FadeIn(c4), run_time=0.8)
        self.until_phrase("from its diagonal")
        self.play(*[Indicate(b, color=RED) for b in bad], Indicate(gdot, color=INK, scale_factor=1.8), run_time=1.0)
        self.finish_beat()

        # 12) back to the data: the minimiser's decision boundary
        self.beat("boundary")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not head], run_time=0.7)
        dax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=5.6, y_length=5.6, tips=False,
                   axis_config={"color": MUTED, "stroke_width": 1.5, "include_ticks": True, "tick_size": 0.04})
        dax.align_to([-6.2, 0, 0], LEFT).align_to([0, -3.4, 0], DOWN)
        marg = Y5 * (X5 @ THETA_STAR)
        # two points lie exactly on the margin (the minimiser is where their margin lines cross); in floating point
        # one comes out as 0.9999999999999979, so classify with a tolerance (Codex review 2: 37 below, 2 on, 11 above)
        on = np.isclose(marg, 1.0, rtol=0, atol=1e-9)
        below = (marg < 1 - 1e-9)
        above = (marg > 1 + 1e-9)
        if (int(below.sum()), int(on.sum()), int(above.sum())) != (37, 2, 11):
            raise ValueError(f"margin counts changed: {below.sum()}, {on.sum()}, {above.sum()}")
        marks = VGroup()
        for x, y in zip(X5, Y5):                         # class colours; the margin groups are marked when named
            c = dax.c2p(*x)
            if y > 0:
                marks.add(Circle(radius=0.08, color=GREEN, stroke_width=2.5).move_to(c))
            else:
                d = 0.075
                marks.add(VGroup(Line(c + [-d, -d, 0], c + [d, d, 0], color=PURPLE, stroke_width=2.5),
                                 Line(c + [-d, d, 0], c + [d, -d, 0], color=PURPLE, stroke_width=2.5)))
        dlabels = VGroup(tex("x_1", 26, MUTED).next_to(dax.c2p(1, 0), RIGHT, buff=0.1),
                         tex("x_2", 26, MUTED).next_to(dax.c2p(0, 1), UP, buff=0.08))
        t1, t2 = THETA_STAR

        def bline(level, **kw):
            # theta^T x = level  ->  x2 = (level - t1 x1) / t2, clipped to the unit square
            xs = np.linspace(0, 1, 200)
            ys = (level - t1 * xs) / t2
            ok = (ys >= 0) & (ys <= 1)
            return Line(dax.c2p(xs[ok][0], ys[ok][0]), dax.c2p(xs[ok][-1], ys[ok][-1]), **kw)

        bnd = bline(0, color=INK, stroke_width=4)
        mlines = VGroup(DashedLine(bline(1).get_start(), bline(1).get_end(), color=MUTED, stroke_width=2),
                        DashedLine(bline(-1).get_start(), bline(-1).get_end(), color=MUTED, stroke_width=2))
        legend = row(Circle(radius=0.08, color=GREEN, stroke_width=2.5), tex("y=+1", 28, GREEN),
                     VGroup(Line([-0.075, -0.075, 0], [0.075, 0.075, 0], color=PURPLE, stroke_width=2.5),
                            Line([-0.075, 0.075, 0], [0.075, -0.075, 0], color=PURPLE, stroke_width=2.5)),
                     tex("y=-1", 28, PURPLE))
        b1 = row(tex(r"\boldsymbol\theta^{*\top}\mathbf x=0", 32), label("(margins at", 24),
                 tex(r"\pm1", 30), label("dashed)", 24))
        b2 = row(tex(str(int(below.sum())), 32, INK), label("of 50 points: margin below 1", 24))
        b2b = row(tex(str(int(on.sum())), 32, INK), label("exactly on the margin", 24))
        b3 = row(tex(str(int((marg < 0).sum())), 32, RED), label("misclassified", 24, RED))
        bb = self.panel(legend, b1, b2, b2b, b3, left=0.3, top=1.8)
        self.play(Create(dax), FadeIn(dlabels), FadeIn(marks), FadeIn(legend), run_time=1.0)
        self.until_phrase("gives this decision boundary")
        self.play(Create(bnd), Create(mlines), FadeIn(b1), run_time=1.0)
        self.until_phrase("thirty seven points")
        # the 11 points beyond the margin fade back, so the 37 + 2 that shape the boundary stand out
        self.play(*[mk.animate.set_stroke(opacity=0.25) for mk, a in zip(marks, above) if a], FadeIn(b2),
                  run_time=0.7)
        self.until_phrase("two lie exactly on it")
        self.play(*[Circumscribe(mk, color=INK, shape=Circle) for mk, o in zip(marks, on) if o], FadeIn(b2b),
                  run_time=1.0)
        self.until_phrase("seven are misclassified")
        self.play(*[mk.animate.set_color(RED) for mk, m in zip(marks, marg) if m < 0], FadeIn(b3), run_time=0.7)
        self.play(*[Indicate(mk, color=RED) for mk, m in zip(marks, marg) if m < 0], run_time=1.0)
        self.finish_beat()

        # 13) takeaway card
        self.beat("takeaway")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not head], run_time=0.6)
        k1 = row(label("Coordinate-wise search:", 26, ORANGE), label("one 2D problem → a chain of 1D problems", 24))
        k2 = row(label("trace: an orthogonal zig-zag", 24))
        k3 = row(label("only as good as its line searches", 24, RED), label("(early stop: froze far away)", 22,
                                                                             MUTED))
        k4 = row(label("slow when the parameters are coupled; can stall on non-smooth functions", 24))
        rows = VGroup(k1, k2, k3, k4).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        fit(rows, 12.4)
        box = RoundedRectangle(corner_radius=0.15, width=rows.width + 0.7, height=rows.height + 0.6,
                               stroke_color=MUTED, stroke_width=2)
        rows.move_to(box)
        card = VGroup(box, rows).move_to([0, -0.2, 0])
        self.play(Create(box), FadeIn(k1), run_time=0.8)
        self.until_phrase("tracing an orthogonal zig zag")
        self.show(k2)
        self.until_phrase("It is only as good as its line searches")
        self.show(k3)
        self.until_phrase("slow when the parameters are coupled")
        self.show(k4)
        self.play(Circumscribe(card, color=MUTED), run_time=1.2)
        self.finish_beat()
        self.wait(1.5)
