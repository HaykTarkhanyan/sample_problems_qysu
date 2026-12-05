"""Narrated long video: the limit of a sequence (Musoyan, part 1, 2.1.1-2.1.2). The terms of 1/n on a number line and
as dots (n, x_n); the eps-N game (an N that fails, the search for one that works, eps shrinking first so the old N
fails); the definition built piece by piece and linked to the plot; the neighbourhood form (only finitely many terms
outside, counted); four examples with their N (example 3 = n/(n+1) -> 1, a nonzero limit); (-1)^n with no limit (no a works); sqrt(n) -> +inf;
convergent and divergent; uniqueness; why 1/n > 0 but the limit is 0. Built with the owner's feedback on
FunctionLimitNarrated from the start (DECISIONS #32, #33): every picture appears when the voice names it.

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/sequence_limit.hy.json \
        media/narration/sequence_limit/
    uv run python tools/soften_breaths.py media/narration/sequence_limit/
    uv run python tools/level_narration.py media/narration/sequence_limit/
    uv run python tools/render_check.py scenes/sequence_limit_narrated.py SequenceLimitNarrated
    uv run python tools/render_check.py scenes/sequence_limit_narrated.py SequenceLimitNarrated --quality f --strict
Video length follows the narration (9:37 since 2026-12-04). Render time on one core: 11.4 min at -ql (7:23 version),
19.8 min at 1080p30 (8:16 version, 21 MB, measured 2026-12-04); tools/split_render.py renders it in parallel chunks.
Owner's review of 2026-12-04 applied (DECISIONS #35 for the split tool). --strict also lists "ValueTracker ... outside the frame": an animated tracker is an invisible
point at x = its value, not content; and manim's "Some options were not used" notice (sound track muxed).
"""
import math
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, Cross, DashedLine, DashedVMobject, Dot,
    DoubleArrow, FadeIn, FadeOut, GrowArrow, GrowFromCenter, Indicate, LaggedStart, Line, MathTex, NumberLine,
    Rectangle, RoundedRectangle, SurroundingRectangle, Transform, ValueTracker, VGroup, VMobject, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from _template import HouseScene  # noqa: E402
from narration import NarratedScene, soft_wiggle  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.1.1-2.1.2"
NMAX = 40                                  # terms shown
PANEL_X = 5.35                             # x of the readouts on the right


def dec(v, digits=2):
    """A number with the course's decimal comma, for MathTex."""
    return f"{v:.{digits}f}".replace(".", "{,}")


def ctex(s, size=36, color=INK):
    """MathTex with every \\varepsilon orange and every N blue. The string is split into parts by hand: in manim
    0.22.1 `substrings_to_isolate` left such a formula as one white piece (checked 2026-11-28). Keep eps and N
    outside braces (`[1/\\varepsilon]`, not `\\frac1\\varepsilon`); do not use with \\mathbb{N}."""
    parts = [p for p in re.split(r"(\\varepsilon|(?<![\\A-Za-z])N(?![A-Za-z]))", s) if p]
    m = MathTex(*parts, font_size=size, color=color)
    for sub, p in zip(m, parts):
        if p == r"\varepsilon":
            sub.set_color(ORANGE)
        elif p == "N":
            sub.set_color(BLUE)
    return m


def recip(n):
    return 1 / n


def fails(f, a, eps, n, n_max=NMAX):
    """True if some term after index n is not within eps of a."""
    return any(abs(f(k) - a) >= eps for k in range(int(n) + 1, n_max + 1))


def smallest_n(f, a, eps, n_max=NMAX):
    """The smallest N that works on the terms shown."""
    for n in range(0, n_max + 1):
        if not fails(f, a, eps, n, n_max):
            return n
    raise ValueError("no N works on the terms shown")


class SequenceLimitNarrated(NarratedScene, HouseScene):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "sequence_limit"

    # ---- building blocks

    def fade_all(self, keep=(), run_time=0.7):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def seq_axes(self, head, y_range, y_labels, y_length=4.3, digits=None, on_axis=False):
        """Axes for dots (n, x_n): n = 1..NMAX across, tick labels at the bottom, y labels left of the y-axis.
        With on_axis, the n labels sit under the x-axis itself (y = 0) with tick marks: owner, 2026-12-04, the labels
        at the bottom of the plot floated away from the axis line. Off by default, so the videos that subclass this
        one keep their look until they are re-reviewed."""
        ax = Axes(x_range=[0, NMAX + 1, 5], y_range=y_range, x_length=9.6, y_length=y_length, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.45).set_x(-1.0)
        deco = VGroup()
        y_axis_at = min(max(0, y_range[0]), y_range[1])     # where manim draws the x-axis: y = 0, or the nearest end
        for n in (1, 10, 20, 30, 40):
            if on_axis:
                deco.add(VGroup(tex(str(n), 24, MUTED).next_to(ax.c2p(n, y_axis_at), DOWN, buff=0.14),
                                Line(ax.c2p(n, y_axis_at) + DOWN * 0.07, ax.c2p(n, y_axis_at) + UP * 0.07,
                                     color=MUTED, stroke_width=2)))
            else:
                deco.add(tex(str(n), 24, MUTED).next_to(ax.c2p(n, y_range[0]), DOWN, buff=0.12))
        for v in y_labels:
            txt = dec(v, digits) if digits is not None else (str(int(v)) if float(v).is_integer() else dec(v))
            deco.add(tex(txt, 24, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.15),
                     Line(ax.c2p(0, v) + LEFT * 0.08, ax.c2p(0, v) + RIGHT * 0.08, color=MUTED, stroke_width=2))
        names = VGroup(tex("n", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.12),
                       tex("x_n", 30, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.12))
        return ax, deco, names

    def dots(self, ax, f, a=None, eps=None, n=None, base=BLUE, above=None):
        """The terms as dots: blue before any N; with an N, grey up to N, orange within eps of a after it and thick
        red outside. With `above`, the test after N is x_n > above (for x_n -> +inf)."""
        g = VGroup()
        for k in range(1, NMAX + 1):
            y = f(k)
            if n is None:
                col, r = base, 0.055
            elif k <= n:
                col, r = MUTED, 0.05
            else:
                ok = (y > above) if above is not None else (abs(y - a) < eps)
                col, r = (ORANGE, 0.06) if ok else (RED, 0.08)
            g.add(Dot(ax.c2p(k, y), radius=r, color=col))
        return g

    def band(self, ax, a, eps, color=ORANGE, opacity=0.2):
        """The strip |y - a| < eps across the plot, with dashed edges."""
        lo, hi = ax.c2p(0, a - eps), ax.c2p(NMAX + 1, a + eps)
        fill = Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0, fill_color=color,
                         fill_opacity=opacity).move_to((lo + hi) / 2)
        edges = VGroup(*[DashedLine(ax.c2p(0, a + s * eps), ax.c2p(NMAX + 1, a + s * eps), color=color,
                                    stroke_width=2.5, dash_length=0.12) for s in (1, -1)])
        return VGroup(fill, edges)

    def band_labels(self, ax, a, eps, names=(r"\varepsilon", r"-\varepsilon")):
        """Labels of the band's edges at the right end of the plot (one label once the band is too thin)."""
        if ax.c2p(0, a + eps)[1] - ax.c2p(0, a - eps)[1] < 0.55:
            return VGroup()
        return VGroup(*[tex(t, 28, ORANGE).next_to(ax.c2p(NMAX + 1, a + s * eps), RIGHT, buff=0.1)
                        for t, s in zip(names, (1, -1))])

    def n_marker(self, ax, n, y0, y1, label_n=True):
        """N: a dashed blue line at n = N, the shaded region n > N and its label."""
        lo, hi = ax.c2p(n, y0), ax.c2p(NMAX + 1, y1)
        shade = Rectangle(width=max(hi[0] - lo[0], 1e-3), height=hi[1] - lo[1], stroke_width=0, fill_color=BLUE,
                          fill_opacity=0.10).move_to((lo + hi) / 2)
        line = DashedLine(ax.c2p(n, y0), ax.c2p(n, y1), color=BLUE, stroke_width=3, dash_length=0.1)
        g = VGroup(shade, line)
        if label_n:
            g.add(tex("N", 30, BLUE).next_to(ax.c2p(n, y1), RIGHT, buff=0.08).shift(DOWN * 0.2))
        return g

    def n_read(self, f, a, eps, n, y=0.25, above=None):
        bad = (any(f(k) <= above for k in range(int(n) + 1, NMAX + 1)) if above is not None
               else fails(f, a, eps, n))
        return tex(f"N={int(n)}", 34, RED if bad else BLUE).move_to([PANEL_X, y, 0])

    def glow(self, dots_group, color=RED, width=0):
        """Static halos around the dots of one colour in a dots() group (for emphasis)."""
        return VGroup(*[Circle(radius=0.17, color=color, stroke_width=4).set_fill(color, opacity=0.25).move_to(d)
                        for d in dots_group if d.get_color().to_hex().lower() == color.lower()])

    def zigzag(self, ax, f, color=MUTED):
        path = VMobject(stroke_color=color, stroke_width=1.5, stroke_opacity=0.7)
        path.set_points_as_corners([ax.c2p(k, f(k)) for k in range(1, NMAX + 1)])
        return path

    # ---- the video

    def construct(self):
        head = title("Հաջորդականության սահմանը՝ էպսիլոն և N լեզվով")
        self.add(head)
        self.intro(head)
        ax, deco, names, pts, name = self.sequence(head)
        eps, nt, view = self.game(head, ax, deco, names, pts, name)
        self.definition(ax, eps, nt, view)
        self.fade_all(keep=[head])
        self.interval_form(head)
        self.fade_all(keep=[head])
        self.finite_outside(head)
        self.fade_all(keep=[head])
        self.example_1(head)
        self.fade_all(keep=[head])
        self.example_2(head)
        self.fade_all(keep=[head])
        self.example_3(head)
        self.fade_all(keep=[head])
        self.example_4(head)
        self.fade_all(keep=[head])
        self.no_limit(head)
        self.fade_all(keep=[head])
        self.infinite(head)
        self.fade_all(keep=[head])
        self.convergent(head)
        self.fade_all(keep=[head])
        self.unique(head)
        self.fade_all(keep=[head])
        self.strict(head)
        self.fade_all(keep=[head])
        self.closing(head)

    # beat 1: the terms of 1/n on a number line; they approach 0, none is 0
    def intro(self, head):
        self.beat("hook")
        self.nl = NumberLine(x_range=[-0.35, 1.1, 0.25], length=11.5, color=MUTED, include_ticks=False).move_to([0, 0.7, 0])
        # 0, 1 and the ticks 1/2 .. 1/5 under the line (owner, 2026-12-04); past 1/5 the ticks are under 0.3 apart
        self.nl_labels = VGroup(tex("0", 28, MUTED).next_to(self.nl.n2p(0), DOWN, buff=0.15),
                                tex("1", 28, MUTED).next_to(self.nl.n2p(1), DOWN, buff=0.15))
        for v in (0, 1):                                  # ticks at 0 and 1 too (owner, 2026-12-04)
            p = self.nl.n2p(v)
            self.nl_labels.add(Line(p + DOWN * 0.08, p + UP * 0.08, color=MUTED, stroke_width=2))
        for k in range(2, 6):
            p = self.nl.n2p(1 / k)
            self.nl_labels.add(Line(p + DOWN * 0.08, p + UP * 0.08, color=MUTED, stroke_width=2),
                               tex(rf"\tfrac1{k}", 28, MUTED).next_to(p, DOWN, buff=0.15))
        self.nl_pts = VGroup(*[Dot(self.nl.n2p(1 / k), radius=0.06, color=BLUE) for k in range(1, NMAX + 1)])
        self.nl_names = VGroup(*[tex(f"x_{k}", 28, BLUE).next_to(self.nl.n2p(1 / k), UP, buff=0.15)
                                 for k in range(1, 5)])
        # the sequence is named and its terms start to appear with the first words (owner, 2026-12-04: the line stood
        # empty while the voice said "the terms of 1/n")
        self.seq_name = tex(r"x_n=\frac1n", 36, BLUE).move_to([PANEL_X, 2.1, 0])
        self.play(Create(self.nl), FadeIn(self.nl_labels), FadeIn(self.seq_name), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(p) for p in self.nl_pts], lag_ratio=0.12), FadeIn(self.nl_names),
                  run_time=4.0)
        self.until_phrase("Անդամները գնալով ավելի են մոտենում զրոյին")
        to0 = Arrow(self.nl.n2p(0.75) + DOWN * 0.75, self.nl.n2p(0.04) + DOWN * 0.75, buff=0, color=INK,
                    stroke_width=4, max_tip_length_to_length_ratio=0.06)
        self.play(GrowArrow(to0), run_time=1.0)
        self.until_phrase("ոչ մեկը զրո չէ")
        ring = Circle(radius=0.13, color=RED, stroke_width=4).move_to(self.nl.n2p(0))
        not0 = tex(r"x_n\neq0", 32, RED).next_to(self.nl.n2p(0), UP, buff=0.5)
        self.play(Create(ring), FadeIn(not0), run_time=0.8)
        self.play(soft_wiggle(not0, scale_value=1.4), run_time=1.0)
        self.until_phrase("Ի՞նչ է ճշգրիտ նշանակում")
        q = tex(r"\lim_{n\to\infty}x_n=0\ \ ?", 44, INK).move_to([0, -1.9, 0])
        self.play(FadeIn(q), run_time=0.8)
        self.finish_beat()
        self.play(FadeOut(to0), FadeOut(ring), FadeOut(not0), FadeOut(q), run_time=0.5)

    # beat 2: a sequence is a function of n; x_1, x_2, x_3 named; then the dots (n, x_n)
    def sequence(self, head):
        self.beat("sequence")
        maps = MathTex(r"1\mapsto1", r"\quad 2\mapsto\tfrac12", r"\quad 3\mapsto\tfrac13", r"\quad\dots\quad",
                       r"n\mapsto\tfrac1n", font_size=40, color=INK).move_to([0, -1.4, 0])
        self.until_phrase("յուրաքանչյուր համարի համապատասխանում է")
        self.play(FadeIn(maps[0]), run_time=0.6)
        for i, phrase in ((0, "Առաջին անդամը մեկն է"), (1, "երկրորդը՝ մեկ երկրորդը"), (2, "երրորդը՝ մեկ երրորդը")):
            self.until_phrase(phrase)
            anims = [soft_wiggle(self.nl_names[i], scale_value=1.6)]
            if i > 0:
                anims.append(FadeIn(maps[i]))
            self.play(*anims, run_time=0.9)
        self.until_phrase("ընդհանուր անդամը՝ մեկ բաժանած էն")
        self.play(FadeIn(maps[3]), FadeIn(maps[4]), run_time=0.7)
        self.play(soft_wiggle(maps[4], scale_value=1.4), run_time=0.9)
        self.until_phrase("Ավելի պարզ է անդամները կետերով պատկերել")
        ax, deco, names = self.seq_axes(head, [-0.4, 1.05, 0.25], (0.25, 0.5, 0.75, 1.0), on_axis=True)
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        pts = self.dots(ax, recip)
        name = self.seq_name                       # on screen since the hook
        self.play(FadeOut(maps), FadeOut(self.nl_labels), FadeOut(self.nl_names), Create(ax), run_time=0.9)
        self.play(LaggedStart(*[Transform(a, b) for a, b in zip(self.nl_pts, pts)], lag_ratio=0.04),
                  FadeOut(self.nl), run_time=2.4)
        self.remove(self.nl_pts)
        self.add(pts)
        self.until_phrase("հորիզոնականով համարը")
        self.play(FadeIn(deco[:5]), FadeIn(names[0]), run_time=0.6)
        self.play(soft_wiggle(names[0], scale_value=1.8), run_time=0.8)
        self.until_phrase("ուղղաձիգով՝ արժեքը")
        self.play(FadeIn(deco[5:]), FadeIn(zero), FadeIn(names[1]), run_time=0.6)
        self.play(soft_wiggle(names[1], scale_value=1.8), run_time=0.8)
        deco.add(zero)
        self.finish_beat()
        return ax, deco, names, pts, name

    # beats 3-6: the game: eps and its band, N = 1 fails, the search, eps shrinking first
    def game(self, head, ax, deco, names, pts, name):
        y0, y1 = -0.4, 1.05
        self.beat("eps_band")
        eps, nt = ValueTracker(0.3), ValueTracker(1)
        eps_pick = tex(r"\varepsilon>0", 34, ORANGE).move_to([PANEL_X, 0.9, 0])
        self.until_phrase("Դուք ընտրում եք ցանկացած դրական էպսիլոն")
        self.play(FadeIn(eps_pick), run_time=0.6)
        self.play(soft_wiggle(eps_pick, scale_value=1.5), run_time=0.9)
        self.until_phrase("անդամները զրոյից պետք է տարբերվեն")
        e_arrows = VGroup(*[Arrow(ax.c2p(2.5, 0), ax.c2p(2.5, s * 0.3), buff=0, color=ORANGE, stroke_width=5,
                                  max_tip_length_to_length_ratio=0.25) for s in (1, -1)])
        e_labs = VGroup(*[tex(r"\varepsilon", 32, ORANGE).next_to(a, RIGHT, buff=0.08) for a in e_arrows])
        self.play(GrowArrow(e_arrows[0]), GrowArrow(e_arrows[1]), FadeIn(e_labs), run_time=0.9)
        self.play(soft_wiggle(e_labs, scale_value=1.6), run_time=0.9)
        eb = always_redraw(lambda: self.band(ax, 0, eps.get_value()))
        eb_labs = always_redraw(lambda: self.band_labels(ax, 0, eps.get_value()))
        self.until_phrase("Դա նարնջագույն շերտն է")
        self.play(FadeIn(eb), run_time=0.8)
        self.until_phrase("մինուս էպսիլոնից մինչև էպսիլոն")
        flash = VGroup(*[Line(ax.c2p(0, s * 0.3), ax.c2p(NMAX + 1, s * 0.3), color=ORANGE, stroke_width=9)
                         for s in (-1, 1)])
        self.play(FadeIn(eb_labs), Create(flash), run_time=1.0)
        self.play(FadeOut(flash), run_time=0.6)
        eps_read = always_redraw(lambda: tex(rf"\varepsilon={dec(eps.get_value())}", 34, ORANGE)
                                 .move_to([PANEL_X, 0.9, 0]))
        self.until_phrase("Սկսենք զրո ամբողջ")
        self.play(FadeOut(eps_pick), FadeIn(eps_read), run_time=0.6)
        self.play(Circumscribe(eps_read, color=ORANGE, buff=0.12, stroke_width=4), run_time=1.0)
        self.finish_beat()

        # beat 4: we look for N; N = 1 fails: x_2 and x_3 are outside
        self.beat("n_fail")
        n_pick = MathTex(r"N\in\mathbb{N}", font_size=34, color=BLUE).move_to([PANEL_X, 0.25, 0])
        self.play(FadeOut(e_arrows), FadeOut(e_labs), run_time=0.4)
        self.until_phrase("գտնել մի համար")
        self.play(FadeIn(n_pick), run_time=0.6)
        self.play(soft_wiggle(n_pick, scale_value=1.5), run_time=0.9)
        marker = always_redraw(lambda: self.n_marker(ax, nt.get_value(), y0, y1))
        region = always_redraw(lambda: tex("n>N", 30, BLUE).move_to(
            ax.c2p((nt.get_value() + NMAX + 1) / 2, 0.82)))
        self.until_phrase("Պետք է, որ մեծ էն-ից մեծ բոլոր համարներով")
        self.play(FadeIn(marker), FadeIn(region), run_time=0.9)
        view = always_redraw(lambda: self.dots(ax, recip, 0, eps.get_value(), int(round(nt.get_value()))))
        n_read = always_redraw(lambda: self.n_read(recip, 0, eps.get_value(), round(nt.get_value())))
        self.until_phrase("Վերցնենք մեծ էն-ը հավասար մեկի")
        self.play(FadeOut(pts), FadeIn(view), FadeOut(n_pick), FadeIn(n_read), run_time=0.8)
        self.until_phrase("Չի ստացվում")
        halo = self.glow(view)
        self.play(FadeIn(halo), Circumscribe(n_read, color=RED, buff=0.12, stroke_width=4), run_time=1.0)
        self.play(soft_wiggle(halo, scale_value=1.3), run_time=1.0)
        self.finish_beat()

        # beat 5: N moves right until every term after it is inside; the ones before N are finitely many
        self.beat("n_ok")
        self.play(FadeOut(halo), nt.animate.set_value(smallest_n(recip, 0, 0.3)), run_time=2.6)
        self.until_phrase("Ահա, հիմա ստացվեց")
        self.play(Circumscribe(n_read, color=BLUE, buff=0.12, stroke_width=4), run_time=1.0)
        self.until_phrase("Մեծ էն-ից ձախ մնացած անդամները")
        greys = VGroup(*[Circle(radius=0.15, color=MUTED, stroke_width=3).move_to(ax.c2p(k, 1 / k))
                         for k in range(1, smallest_n(recip, 0, 0.3) + 1)])
        fin = label("վերջավոր քանակով", 26, MUTED).move_to(ax.c2p(9, 0.78))
        self.play(Create(greys), FadeIn(fin), run_time=0.9)
        self.play(soft_wiggle(greys, scale_value=1.3), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(greys), FadeOut(fin), run_time=0.4)

        # beat 6: eps shrinks first and the old N fails; then the search for a bigger N; twice
        self.beat("shrink")
        for i, target in enumerate((0.1, 0.05)):
            self.play(eps.animate.set_value(target), run_time=1.5)
            if i == 0:
                self.until_phrase("Հին մեծ էն-ն այլևս չի բավականացնում")
                halo = self.glow(view)
                self.play(FadeIn(halo), run_time=0.5)
                self.play(soft_wiggle(halo, scale_value=1.25), run_time=0.9)
                self.until_phrase("Փնտրում ենք նոր")
                self.play(FadeOut(halo), nt.animate.set_value(smallest_n(recip, 0, target)), run_time=2.4)
            else:
                self.wait(0.8)
                self.play(nt.animate.set_value(smallest_n(recip, 0, target)), run_time=2.4)
        self.until_phrase("Եթե ցանկացած էպսիլոնի համար")
        self.play(Circumscribe(eps_read, color=ORANGE, buff=0.12), Circumscribe(n_read, color=BLUE, buff=0.12),
                  run_time=1.2)
        self.finish_beat()
        self.eps_read, self.n_read_m, self.region, self.marker, self.eb = eps_read, n_read, region, marker, eb
        return eps, nt, view

    # beat 7: the definition, built piece by piece; each piece lights up its part of the plot
    def definition(self, ax, eps, nt, view):
        self.beat("definition")
        here = tex("a=0", 30, MUTED).move_to([PANEL_X, -0.45, 0])
        self.play(FadeIn(here), run_time=0.5)
        # owner, 2026-12-04 (second round): keep N = N(eps) in the formula and say why it is written so, with the
        # game's numbers (eps = 0,3 -> N = 3, eps = 0,05 -> N = 20)
        parts = [r"\forall", r"\varepsilon", r">0", r"\ \ \exists", r"N", r"=N(", r"\varepsilon",
                 r")\in\mathbb{N}:", r"\quad n>", r"N", r"\ \Rightarrow\ ", r"|x_n-a|<", r"\varepsilon"]
        defn = MathTex(*parts, font_size=42, color=INK)
        for i in (1, 6, 12):
            defn[i].set_color(ORANGE)
        for i in (4, 5, 9):
            defn[i].set_color(BLUE)
        fit(defn.next_to(ax, DOWN, buff=0.55).set_x(0))
        segs = [VGroup(*defn[0:3]), VGroup(*defn[3:8]), VGroup(*defn[8:10]), VGroup(*defn[10:13])]
        gy = defn.get_bottom()[1] - 0.34
        # "ցանկացած" / "գոյություն ունի" (style guide A84) are too long to centre under their pieces without touching:
        # the first ends at the right edge of "for all eps > 0", the second starts at the left edge of "exists N"
        glosses = []
        for w, m, edge in (("ցանկացած", segs[0], RIGHT), ("գոյություն ունի", segs[1], LEFT), ("եթե", segs[2], None),
                           ("ապա", segs[3], None)):
            g = label(w, 22, MUTED).move_to([m.get_center()[0], gy, 0])
            glosses.append(g.align_to(m, edge) if edge is not None else g)
        e, n = eps.get_value(), int(round(nt.get_value()))
        links = [
            VGroup(*[Line(ax.c2p(0, s * e), ax.c2p(NMAX + 1, s * e), color=ORANGE, stroke_width=9) for s in (1, -1)],
                   SurroundingRectangle(self.eps_read.copy(), color=ORANGE, buff=0.12, stroke_width=5)),
            VGroup(Line(ax.c2p(n, -0.4), ax.c2p(n, 1.05), color=BLUE, stroke_width=8),
                   SurroundingRectangle(self.n_read_m.copy(), color=BLUE, buff=0.12, stroke_width=5)),
            VGroup(Rectangle(width=ax.c2p(NMAX + 1, 0)[0] - ax.c2p(n, 0)[0], height=ax.c2p(0, 1.05)[1] - ax.c2p(0, -0.4)[1],
                             stroke_color=BLUE, stroke_width=7, fill_color=BLUE, fill_opacity=0.12)
                   .move_to((ax.c2p(n, -0.4) + ax.c2p(NMAX + 1, 1.05)) / 2),
                   SurroundingRectangle(self.region.copy(), color=BLUE, buff=0.1, stroke_width=4)),
            self.glow(view, color=ORANGE),
        ]
        frame, shown = None, None
        for seg, gloss, link, phrase in zip(segs, glosses, links, ("Ցանկացած դրական էպսիլոնի", "գոյություն ունի մեծ էն",
                                                                   "եթե համարը մեծ է", "ապա իքս էն անդամը")):
            self.until_phrase(phrase)
            box = SurroundingRectangle(seg, color=INK, buff=0.1, stroke_width=2)
            gone = [FadeOut(shown)] if shown is not None else []
            if frame is None:
                self.play(FadeIn(seg), FadeIn(gloss), Create(box), FadeIn(link), *gone, run_time=0.8)
                frame = box
            else:
                self.play(FadeIn(seg), FadeIn(gloss), Transform(frame, box), FadeIn(link), *gone, run_time=0.8)
            shown = link
        # owner, 2026-12-04: the limit 0 belongs to this example only; in general a is any number
        self.until_phrase("Մեր օրինակում")
        self.play(FadeOut(frame), FadeOut(shown), Circumscribe(here, color=INK, buff=0.12, stroke_width=4), run_time=1.0)
        self.until_phrase("ընդհանուր դեպքում")
        self.play(Indicate(defn[11], color=ORANGE, scale_factor=1.15), run_time=1.2)
        self.until_phrase("Կարգը կարևոր է")
        self.play(soft_wiggle(defn[1], scale_value=1.9), run_time=1.0)
        self.play(soft_wiggle(defn[4], scale_value=1.9), run_time=1.0)
        self.until_phrase("գրում ենք մեծ էն էպսիլոնից")
        n_of_eps = VGroup(*defn[4:8])
        self.play(Circumscribe(n_of_eps, color=BLUE, buff=0.08, stroke_width=3), run_time=1.1)
        # the game's two rounds, in the panel under "a = 0" (eps orange, N blue)
        rounds = VGroup(ctex(r"\varepsilon=0{,}3\ \Rightarrow\ N=3", 28),
                        ctex(r"\varepsilon=0{,}05\ \Rightarrow\ N=20", 28)).arrange(DOWN, buff=0.18)
        rounds.move_to([PANEL_X, -1.3, 0])
        self.until_phrase("Խաղում")
        self.play(FadeIn(rounds[0]), run_time=0.7)
        self.until_phrase("պետք եղավ քսանը")
        self.play(FadeIn(rounds[1]), Circumscribe(self.n_read_m, color=BLUE, buff=0.12), run_time=1.0)
        self.finish_beat()

    # beat 8: |x_n - a| < eps without the modulus: the eps-neighbourhood of a on a number line
    def interval_form(self, head):
        self.beat("interval")
        f = MathTex(r"|x_n-a|<", r"\varepsilon", r"\iff", r"a-", r"\varepsilon", r"<", r"x_n", r"<a+", r"\varepsilon",
                    font_size=48, color=INK).move_to([0, 1.9, 0])
        for i in (1, 4, 8):
            f[i].set_color(ORANGE)
        self.play(FadeIn(VGroup(f[0], f[1])), run_time=0.6)
        self.until_phrase("կարելի է գրել առանց մոդուլի")
        self.play(FadeIn(f[2]), FadeIn(VGroup(*f[3:9])), run_time=0.9)
        self.until_phrase("անդամը մեծ է ա հանած էպսիլոնից")
        box = SurroundingRectangle(VGroup(*f[3:7]), color=INK, buff=0.1, stroke_width=2)
        self.play(Create(box), run_time=0.6)
        self.until_phrase("փոքր է ա գումարած էպսիլոնից")
        self.play(Transform(box, SurroundingRectangle(VGroup(*f[6:9]), color=INK, buff=0.1, stroke_width=2)),
                  run_time=0.6)
        self.until_phrase("Թվային առանցքի վրա դա միջակայք է")
        nl = NumberLine(x_range=[-2, 2, 1], length=11, color=MUTED, include_ticks=False).move_to([0, -0.4, 0])
        seg = Line(nl.n2p(-1), nl.n2p(1), color=ORANGE, stroke_width=10)
        ends = VGroup(*[Circle(radius=0.11, color=ORANGE, stroke_width=4).set_fill(BG, opacity=1).move_to(nl.n2p(v))
                        for v in (-1, 1)])
        marks = VGroup(tex(r"a-\varepsilon", 32, ORANGE).next_to(nl.n2p(-1), DOWN, buff=0.25),
                       tex("a", 32, INK).next_to(nl.n2p(0), DOWN, buff=0.25),
                       tex(r"a+\varepsilon", 32, ORANGE).next_to(nl.n2p(1), DOWN, buff=0.25),
                       Dot(nl.n2p(0), radius=0.07, color=INK))
        self.play(FadeOut(box), Create(nl), run_time=0.7)
        self.play(Create(seg), FadeIn(ends), FadeIn(marks), run_time=1.0)
        self.until_phrase("ա կետի էպսիլոն շրջակայքը")
        arrows = VGroup(*[Arrow(nl.n2p(0) + UP * 0.45, nl.n2p(s) + UP * 0.45, buff=0, color=ORANGE, stroke_width=5,
                                max_tip_length_to_length_ratio=0.12) for s in (-1, 1)])
        alabs = VGroup(*[tex(r"\varepsilon", 30, ORANGE).next_to(a, UP, buff=0.08) for a in arrows])
        name = label("a կետի ε շրջակայք", 30, ORANGE).move_to([0, -2.3, 0])
        self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), FadeIn(alabs), FadeIn(name), run_time=1.0)
        self.play(soft_wiggle(name, scale_value=1.3), run_time=1.0)
        self.finish_beat()

    # beat 9: every neighbourhood holds all terms from some index on: only finitely many outside, counted
    def finite_outside(self, head):
        self.beat("finite_out")
        eps = ValueTracker(0.3)
        nl = NumberLine(x_range=[-0.4, 1.1, 0.25], length=11.5, color=MUTED, include_ticks=False).move_to([0, 0.9, 0])
        zero = VGroup(tex("0", 28, INK).next_to(nl.n2p(0), DOWN, buff=0.2), Dot(nl.n2p(0), radius=0.06, color=INK))
        nb = always_redraw(lambda: VGroup(
            Line(nl.n2p(-eps.get_value()), nl.n2p(eps.get_value()), color=ORANGE, stroke_width=10),
            *[Circle(radius=0.1, color=ORANGE, stroke_width=4).set_fill(BG, opacity=1).move_to(nl.n2p(s * eps.get_value()))
              for s in (-1, 1)]))
        nb_labs = always_redraw(lambda: VGroup(
            tex(r"-\varepsilon", 28, ORANGE).next_to(nl.n2p(-eps.get_value()), DOWN, buff=0.22),
            tex(r"\varepsilon", 28, ORANGE).next_to(nl.n2p(eps.get_value()), DOWN, buff=0.22)))
        pts = always_redraw(lambda: VGroup(*[
            Dot(nl.n2p(1 / k), radius=0.06 if 1 / k < eps.get_value() else 0.08,
                color=ORANGE if 1 / k < eps.get_value() else RED) for k in range(1, NMAX + 1)]))
        names = VGroup(*[tex(f"x_{k}", 28, RED).next_to(nl.n2p(1 / k), UP, buff=0.18) for k in range(1, 4)])
        self.play(Create(nl), FadeIn(zero), FadeIn(nb), FadeIn(nb_labs), run_time=0.9)
        self.until_phrase("ա-ի ցանկացած շրջակայք պարունակում է")
        self.play(LaggedStart(*[FadeIn(Dot(nl.n2p(1 / k), radius=0.06, color=BLUE)) for k in range(1, NMAX + 1)],
                              lag_ratio=0.1), run_time=3.0)
        self.add(pts)
        self.until_phrase("ցանկացած շրջակայքից դուրս կարող են լինել")
        self.play(FadeIn(names), run_time=0.6)
        self.play(soft_wiggle(names, scale_value=1.4), run_time=1.0)
        counter = always_redraw(lambda: label(
            f"շրջակայքից դուրս՝ {sum(1 for k in range(1, NMAX + 1) if 1 / k >= eps.get_value())} անդամ", 30, RED)
            .move_to([0, -1.3, 0]))
        self.until_phrase("Հաշվեք դուրս մնացածները")
        for k in range(1, 4):
            self.play(Indicate(names[k - 1], color=RED, scale_factor=1.6), run_time=0.55)
        self.play(FadeIn(counter), run_time=0.6)
        self.until_phrase("Հիմա փոքրացնենք շրջակայքը")
        self.play(FadeOut(names), eps.animate.set_value(0.1), run_time=2.5)
        self.until_phrase("դարձյալ վերջավոր քանակով")
        self.play(Circumscribe(counter, color=RED, buff=0.12, stroke_width=4), run_time=1.1)
        self.finish_beat()

    # helper for the examples: axes, dots, name; returns what the example needs
    def example_axes(self, head, f, y_range, y_labels, name_tex, digits=None, on_axis=False, number=None):
        """With `number`, "Օրինակ <number>" stands above the name and comes with the axes (owner, 2026-12-04)."""
        ax, deco, names = self.seq_axes(head, y_range, y_labels, y_length=3.6, digits=digits, on_axis=on_axis)
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15) if y_range[0] < 0 < y_range[1] else VGroup()
        pts = self.dots(ax, f)
        name = tex(name_tex, 36, BLUE).move_to([PANEL_X, 2.1, 0])
        tag = label(f"Օրինակ {number}", 28, MUTED).move_to([PANEL_X, 2.8, 0]) if number is not None else VGroup()
        return ax, VGroup(deco, zero, names, tag), pts, name

    def why_lines(self, lines, top=1.5, size=30, dx=0.1):
        """Why the example's limit is what it is, one line each, in the panel under the name (a viewer's feedback,
        2026-12-04: the examples named the limit without saying why). Faded by settle(), whose readouts sit there."""
        g = VGroup(*[tex(s, size, INK) for s in lines]).arrange(DOWN, buff=0.25)
        return g.move_to([PANEL_X + dx, top - g.height / 2, 0])

    def settle(self, ax, f, a, eps, n, y0, y1, pts, extra_play=()):
        """Band around a, the N marker, judged dots and readouts, all at once."""
        b = self.band(ax, a, eps)
        bl = self.band_labels(ax, a, eps)
        mk = self.n_marker(ax, n, y0, y1)
        judged = self.dots(ax, f, a, eps, n)
        er = tex(rf"\varepsilon={dec(eps)}", 34, ORANGE).move_to([PANEL_X, 0.9, 0])
        nr = self.n_read(f, a, eps, n)
        self.play(FadeIn(b), FadeIn(bl), FadeIn(mk), FadeOut(pts), FadeIn(judged), FadeIn(er), FadeIn(nr),
                  *extra_play, run_time=1.0)
        self.play(Circumscribe(nr, color=BLUE, buff=0.12, stroke_width=4), run_time=1.0)
        return judged, mk, nr

    # beat 10: 1/n, N = [1/eps] + 1; eps = 0,1 gives 11
    def example_1(self, head):
        self.beat("ex1")
        ax, deco, pts, name = self.example_axes(head, recip, [-0.3, 1.05, 0.25], (0.25, 0.5, 0.75, 1.0), r"x_n=\frac1n",
                                                on_axis=True, number=1)
        self.play(Create(ax), FadeIn(deco), run_time=0.8)          # the plot frame from the first words
        self.until_phrase("Առաջինը՝ մեկ բաժանած էն")
        self.play(FadeIn(pts), FadeIn(name), run_time=1.0)
        # why 0: one divided by ever larger numbers (10, 100, 1000), before the proof
        why = self.why_lines([r"n=10:\ \ x_n=0{,}1", r"n=100:\ \ x_n=0{,}01", r"n=1000:\ \ x_n=0{,}001"], size=28)
        self.until_phrase("տասի դեպքում")
        self.play(FadeIn(why[0]), Indicate(pts[9], color=ORANGE, scale_factor=2.0), run_time=0.9)
        self.until_phrase("հարյուրի դեպքում")
        self.play(FadeIn(why[1]), run_time=0.6)
        self.until_phrase("հազարի դեպքում")
        self.play(FadeIn(why[2]), run_time=0.6)
        self.until_phrase("ուստի սպասում ենք")
        self.play(Circumscribe(why, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        l1a = ctex(r"\left|\frac1n-0\right|<\varepsilon", 38)
        l1b = ctex(r"\iff\ n>1/\varepsilon", 38)   # no \frac around an isolated eps (ctex)
        row1 = VGroup(l1a, l1b).arrange(RIGHT, buff=0.3).next_to(ax, DOWN, buff=0.55).set_x(-1.0)
        l2 = ctex(r"N=[1/\varepsilon]+1", 38)
        l3 = ctex(r"\varepsilon=0{,}1\ \Rightarrow\ N=11", 38)
        row2 = VGroup(l2, l3).arrange(RIGHT, buff=0.8).next_to(row1, DOWN, buff=0.35).set_x(-1.0)
        self.until_phrase("Պետք է, որ մեկ բաժանած էն-ը փոքր լինի")
        self.play(FadeIn(l1a), run_time=0.7)
        self.until_phrase("այսինքն՝ էն-ը մեծ լինի")
        self.play(FadeIn(l1b), run_time=0.7)
        self.until_phrase("ամբողջ մասը գումարած մեկ")
        self.play(FadeIn(l2), run_time=0.7)
        self.play(soft_wiggle(l2, scale_value=1.3), run_time=0.9)
        self.until_phrase("դա տասնմեկ է")
        self.play(FadeIn(l3), run_time=0.5)
        self.settle(ax, recip, 0, 0.1, 11, -0.3, 1.05, pts, extra_play=[FadeOut(why)])
        self.finish_beat()

    # beat 11: (1 + (-1)^n)/n: 0 at odd n, 2/n at even n; zigzag; below 2/n; N = [2/eps] + 1
    def example_2(self, head):
        self.beat("ex2")

        def f(k):
            return (1 + (-1) ** k) / k

        ax, deco, _, name = self.example_axes(head, f, [-0.3, 1.1, 0.25], (0.25, 0.5, 0.75, 1.0),
                                              r"x_n=\frac{1+(-1)^n}{n}", on_axis=True, number=2)
        odd = VGroup(*[Dot(ax.c2p(k, 0), radius=0.055, color=BLUE) for k in range(1, NMAX + 1, 2)])
        even = VGroup(*[Dot(ax.c2p(k, 2 / k), radius=0.055, color=BLUE) for k in range(2, NMAX + 1, 2)])
        self.play(Create(ax), FadeIn(deco), FadeIn(name), run_time=1.0)
        self.until_phrase("որի համարիչը")              # the formula is now said aloud (owner, 2026-12-04)
        self.play(Circumscribe(name, color=BLUE, buff=0.12, stroke_width=4), run_time=1.2)
        # why 0: (-1)^n is -1 for odd n (term 0) and 1 for even n (term 2/n, which shrinks)
        # ":" and size 28: with "=>" at size 30 the first line touched the right edge (VM render, 2026-12-04)
        why = self.why_lines([r"(-1)^n=-1:\ \ x_n=0", r"(-1)^n=1:\ \ x_n=\frac2n"], size=28, dx=0)
        self.until_phrase("Կենտ էն-ի դեպքում")
        self.play(FadeIn(why[0]), run_time=0.7)
        self.until_phrase("կենտ համարներով անդամները զրո են")
        self.play(LaggedStart(*[FadeIn(d) for d in odd], lag_ratio=0.15), run_time=1.6)
        self.until_phrase("Զույգ էն-ի դեպքում")
        self.play(FadeIn(why[1]), run_time=0.7)
        self.until_phrase("զույգ համարներով անդամները")
        self.play(LaggedStart(*[FadeIn(d) for d in even], lag_ratio=0.15), run_time=1.6)
        self.until_phrase("Հաջորդականությունը ցատկոտում է")
        zz = self.zigzag(ax, f)
        self.play(Create(zz), run_time=1.6)
        self.until_phrase("Քանի որ անդամները երկու բաժանած էն-ից մեծ չեն")
        env = DashedVMobject(ax.plot(lambda x: 2 / x, x_range=[1.9, NMAX + 1], color=INK, stroke_width=2), num_dashes=40)
        bound = ctex(r"0\le x_n\le\frac2n", 38).next_to(ax, DOWN, buff=0.55).set_x(-3.0)
        self.play(Create(env), FadeIn(bound), run_time=1.0)
        self.until_phrase("բավական է, որ էն-ը մեծ լինի երկու")
        rule = ctex(r"N=[2/\varepsilon]+1,\quad \varepsilon=0{,}2\ \Rightarrow\ N=11", 38)
        rule.next_to(bound, RIGHT, buff=0.7)
        self.play(FadeIn(rule), run_time=0.6)
        self.settle(ax, f, 0, 0.2, 11, -0.3, 1.1, VGroup(odd, even), extra_play=[FadeOut(why)])
        self.finish_beat()

    # beat 12: n/(n+1) -> 1, a limit that is not 0, as simple as example 1 (owner, 2026-12-04: the n-th root of 5 with
    # Newton's binomial was too complex here): |x_n - 1| = 1/(n+1) < eps iff n + 1 > 1/eps; N = [1/eps]; eps = 0,1 -> 10
    def example_3(self, head):
        self.beat("ex3")

        def f(k):
            return k / (k + 1)

        ax, deco, pts, name = self.example_axes(head, f, [0, 1.2, 0.25], (0.25, 0.5, 0.75, 1.0), r"x_n=\frac{n}{n+1}",
                                                on_axis=True, number=3)
        one = DashedLine(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=MUTED, stroke_width=1.5, dash_length=0.08)
        self.play(Create(ax), FadeIn(deco), FadeIn(name), run_time=1.0)
        self.until_phrase("որի համարիչը էն է")
        self.play(Circumscribe(name, color=BLUE, buff=0.12, stroke_width=4), run_time=1.2)
        self.until_phrase("Անդամներն աճում են")
        self.play(LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.08), Create(one), run_time=2.0)
        # why 1: numerator and denominator differ by one (9/10, 99/100)
        why = self.why_lines([r"\frac{9}{10}=0{,}9", r"\frac{99}{100}=0{,}99"])
        self.until_phrase("ինը տասներորդ")
        self.play(FadeIn(why[0]), Indicate(pts[8], color=ORANGE, scale_factor=2.0), run_time=0.9)
        self.until_phrase("իննսունինը հարյուրերորդ")
        self.play(FadeIn(why[1]), run_time=0.6)
        self.until_phrase("Այստեղ շերտը մեկի շուրջն է")
        b = self.band(ax, 1, 0.1)
        arrows = VGroup(*[Arrow(ax.c2p(3.5, 1), ax.c2p(3.5, 1 + s * 0.1), buff=0, color=ORANGE, stroke_width=5,
                                max_tip_length_to_length_ratio=0.35) for s in (1, -1)])
        self.play(FadeIn(b), GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=0.9)
        self.play(soft_wiggle(b, scale_value=1.05), run_time=0.9)
        # two rows under the plot, as in example 1, each part shown as the voice reaches it
        l1a = ctex(r"\left|\frac{n}{n+1}-1\right|=\frac{1}{n+1}<\varepsilon", 38)
        l1b = ctex(r"\iff\ n+1>1/\varepsilon", 38)
        row1 = VGroup(l1a, l1b).arrange(RIGHT, buff=0.3).next_to(ax, DOWN, buff=0.55).set_x(-1.0)
        l2 = ctex(r"N=[1/\varepsilon]", 38)
        l3 = ctex(r"\varepsilon=0{,}1\ \Rightarrow\ N=10", 38)
        row2 = VGroup(l2, l3).arrange(RIGHT, buff=0.8).next_to(row1, DOWN, buff=0.35).set_x(-1.0)
        self.until_phrase("տարբերության մոդուլը")
        self.play(FadeIn(l1a), FadeOut(arrows), run_time=0.8)
        self.until_phrase("Այն փոքր է էպսիլոնից")
        self.play(FadeIn(l1b), run_time=0.7)
        self.until_phrase("ամբողջ մասը")
        self.play(FadeIn(l2), run_time=0.7)
        self.play(soft_wiggle(l2, scale_value=1.3), run_time=0.9)
        self.until_phrase("դա տասն է")
        self.play(FadeIn(l3), run_time=0.5)
        self.settle(ax, f, 1, 0.1, 10, 0, 1.2, pts, extra_play=[FadeOut(why)])
        self.remove(b)
        self.finish_beat()

    # beat 13: (-0,8)^n: signs alternate, the modulus shrinks; n > lg eps / lg|q|
    def example_4(self, head):
        self.beat("ex4")

        def f(k):
            return (-0.8) ** k

        ax, deco, pts, name = self.example_axes(head, f, [-0.9, 0.75, 0.25], (-0.75, -0.5, -0.25, 0.25, 0.5),
                                                r"x_n=(-0{,}8)^n", on_axis=True, number=4)
        name.move_to([PANEL_X, 2.2, 0])                                        # below "Օրինակ 4" (y 2.8)
        gen = tex(r"q^n\to0,\quad |q|<1", 34, INK).move_to([PANEL_X, 1.6, 0])   # above the x-axis end label "n"
        self.until_phrase("մեկից փոքր մոդուլով թվի")
        self.play(Create(ax), FadeIn(deco), FadeIn(gen), run_time=1.0)
        self.until_phrase("Վերցնենք մինուս զրո ամբողջ ութ")
        self.play(FadeIn(name), LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.08), run_time=2.0)
        self.until_phrase("նշանը փոխում են")
        zz = self.zigzag(ax, f)
        self.play(Create(zz), run_time=1.4)
        self.until_phrase("մոդուլով փոքրանում են")
        envs = VGroup(*[DashedVMobject(ax.plot(lambda x, s=s: s * 0.8 ** x, x_range=[1, NMAX + 1], color=INK,
                                               stroke_width=2), num_dashes=40) for s in (1, -1)])
        self.play(Create(envs), run_time=1.0)
        # why 0: each term is the previous one times -0,8, so the modulus keeps 8/10 of itself at every step
        why = self.why_lines([r"|x_1|=0{,}8", r"|x_2|=0{,}64", r"|x_3|\approx0{,}51"], top=1.25)
        self.until_phrase("մոդուլն ամեն քայլում")
        self.play(FadeIn(why[0]), run_time=0.6)
        self.until_phrase("վաթսունչորս")
        self.play(FadeIn(why[1]), run_time=0.6)
        self.until_phrase("հիսունմեկ")
        self.play(FadeIn(why[2]), run_time=0.6)
        self.until_phrase("Անհավասարությունը լոգարիթմելով")
        r = math.log10(0.1) / math.log10(0.8)
        rule = ctex(rf"|q|^n<\varepsilon\iff n>\lg\varepsilon/\lg|q|\approx{dec(r, 1)},\quad"
                    rf"\varepsilon=0{{,}}1\ \Rightarrow\ N=11", 36).next_to(ax, DOWN, buff=0.55).set_x(-1.0)
        self.play(FadeIn(rule), run_time=0.8)
        self.settle(ax, f, 0, 0.1, 11, -0.9, 0.75, pts, extra_play=[FadeOut(why)])
        self.finish_beat()

    # beat 14: (-1)^n: is there any a? eps = 1/2: the band (width 1) never holds both 1 and -1 (2 apart)
    def no_limit(self, head):
        self.beat("no_limit")

        def f(k):
            return (-1) ** k

        ax, deco, names = self.seq_axes(head, [-1.6, 1.6, 0.5], (-1, 1), y_length=4.3, on_axis=True)
        pts = self.dots(ax, f)
        name = tex(r"x_n=(-1)^n", 36, BLUE).move_to([PANEL_X + 0.3, 2.3, 0])
        firsts = VGroup(*[tex(f"x_{k}", 26, BLUE).next_to(ax.c2p(k, f(k)), UP if f(k) > 0 else DOWN, buff=0.12)
                          for k in range(1, 5)])
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), run_time=1.0)
        self.until_phrase("մինուս մեկ, մեկ, մինուս մեկ, մեկ")
        self.play(LaggedStart(*[FadeIn(VGroup(pts[k], firsts[k])) for k in range(4)], lag_ratio=0.6), run_time=2.2)
        self.play(LaggedStart(*[FadeIn(d) for d in pts[4:]], lag_ratio=0.05), run_time=1.2)
        rx = PANEL_X + 0.3
        a_ask = tex(r"a=\ ?", 34, ORANGE).move_to([rx, 1.4, 0])
        self.until_phrase("Ստուգենք՝ գոյություն ունի՞ որևէ ա թիվ")
        self.play(FadeIn(a_ask), run_time=0.6)
        self.play(soft_wiggle(a_ask, scale_value=1.5), run_time=0.9)
        a, nt = ValueTracker(1.0), ValueTracker(10)
        b = always_redraw(lambda: self.band(ax, a.get_value(), 0.5))
        mk = always_redraw(lambda: self.n_marker(ax, nt.get_value(), -1.6, 1.6))
        view = always_redraw(lambda: self.dots(ax, f, a.get_value(), 0.5, int(round(nt.get_value()))))
        er = tex(r"\varepsilon=\tfrac12", 34, ORANGE).move_to([rx, 0.7, 0])
        ar = always_redraw(lambda: tex(rf"a={dec(round(a.get_value(), 1), 1)}", 34, ORANGE).move_to([rx, 1.4, 0]))
        self.until_phrase("Վերցնենք էպսիլոնը մեկ երկրորդ")
        self.play(FadeOut(firsts), FadeIn(b), FadeIn(mk), FadeOut(pts), FadeIn(view), FadeIn(er), FadeOut(a_ask),
                  FadeIn(ar), run_time=1.0)
        self.until_phrase("Շերտի լայնությունը մեկ է")
        w_arrow = DoubleArrow(ax.c2p(39.5, 0.5), ax.c2p(39.5, 1.5), color=ORANGE, buff=0, stroke_width=4,
                              max_tip_length_to_length_ratio=0.12)
        w_lab = tex("1", 30, ORANGE).next_to(w_arrow, LEFT, buff=0.1).shift(UP * 0.3)   # off the dot row y = 1
        x_r = ax.c2p(NMAX + 1, 0)[0] + 0.35
        d_arrow = DoubleArrow([x_r, ax.c2p(0, -1)[1], 0], [x_r, ax.c2p(0, 1)[1], 0], color=INK, buff=0,
                              stroke_width=4, max_tip_length_to_length_ratio=0.08)
        d_lab = tex("2", 30, INK).next_to(d_arrow, RIGHT, buff=0.1)
        self.play(GrowFromCenter(w_arrow), FadeIn(w_lab), run_time=0.8)
        self.play(GrowFromCenter(d_arrow), FadeIn(d_lab), run_time=0.8)
        self.play(soft_wiggle(VGroup(w_lab, d_lab), scale_value=1.6), run_time=0.9)
        self.until_phrase("Ինչ ա էլ ընտրենք")
        self.play(FadeOut(w_arrow), FadeOut(w_lab), run_time=0.3)
        for target, rt in ((0.0, 1.1), (-1.0, 1.1), (0.4, 1.0)):
            self.play(a.animate.set_value(target), run_time=rt)
        self.play(nt.animate.set_value(30), run_time=1.6)
        self.until_phrase("սահմանը գոյություն չունի")
        verdict = VGroup(MathTex(r"\lim(-1)^n", font_size=34, color=RED), label("գոյություն չունի", 26, RED)
                         ).arrange(DOWN, buff=0.15).move_to([rx, -0.6, 0])
        self.play(FadeIn(verdict), run_time=0.6)
        self.play(Circumscribe(verdict, color=RED, buff=0.12, stroke_width=4), run_time=1.0)
        self.finish_beat()

    # beat 15: sqrt(n) -> +inf: for any E there is N with x_n > E after it; E rises, the search follows
    def infinite(self, head):
        self.beat("infinite")

        def f(k):
            return math.sqrt(k)

        ax, deco, names = self.seq_axes(head, [0, 6.8, 1], (1, 2, 3, 4, 5, 6), y_length=4.3, on_axis=True)
        pts = self.dots(ax, f)
        name = tex(r"x_n=\sqrt n", 36, BLUE).move_to([PANEL_X, 2.1, 0])
        self.until_phrase("Սահմանը կարող է լինել նաև անվերջ")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), LaggedStart(*[FadeIn(d) for d in pts],
                                                                                     lag_ratio=0.05), run_time=2.0)
        to_inf = tex(r"x_n\to+\infty", 36, INK).move_to([PANEL_X, 1.3, 0])
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(FadeIn(to_inf), run_time=0.6)
        self.play(soft_wiggle(to_inf, scale_value=1.4), run_time=0.9)
        E, nt = ValueTracker(3.0), ValueTracker(9)
        e_line = always_redraw(lambda: VGroup(
            Line(ax.c2p(0, E.get_value()), ax.c2p(NMAX + 1, E.get_value()), color=ORANGE, stroke_width=4),
            tex("E", 30, ORANGE).next_to(ax.c2p(NMAX + 1, E.get_value()), RIGHT, buff=0.1)))
        e_read = always_redraw(lambda: tex(rf"E={int(round(E.get_value()))}", 34, ORANGE).move_to([PANEL_X, 0.55, 0]))
        self.until_phrase("ցանկացած թվի համար")
        self.play(Create(e_line), FadeIn(e_read), run_time=0.9)
        mk = always_redraw(lambda: self.n_marker(ax, nt.get_value(), 0, 6.8))
        view = always_redraw(lambda: self.dots(ax, f, n=int(round(nt.get_value())), above=E.get_value()))
        nr = always_redraw(lambda: self.n_read(f, None, None, round(nt.get_value()), y=-0.15, above=E.get_value()))
        rule = MathTex(r"n>", r"N", r"\ \Rightarrow\ x_n>", r"E", font_size=38, color=INK)
        rule[1].set_color(BLUE)
        rule[3].set_color(ORANGE)
        rule.next_to(ax, DOWN, buff=0.55).set_x(-1.0)
        self.until_phrase("գոյություն ունի մեծ էն")
        self.play(FadeIn(mk), FadeOut(pts), FadeIn(view), FadeIn(nr), FadeIn(rule), run_time=1.0)
        self.until_phrase("Օրինակ՝ էն-ի քառակուսի արմատը")
        self.play(Circumscribe(name, color=BLUE, buff=0.12, stroke_width=4), run_time=1.0)
        self.until_phrase("Ինչքան էլ բարձրացնենք գիծը")
        for e_val in (5, 6):
            self.play(E.animate.set_value(e_val), run_time=1.2)          # N stays: some terms after it are lower
            self.wait(0.5)
            self.play(nt.animate.set_value(e_val ** 2), run_time=1.6)   # the search: sqrt(n) > E for n > E^2
        self.finish_beat()

    # beat 16: convergent and divergent
    def convergent(self, head):
        self.beat("convergent")
        left_h = label("զուգամետ", 32, ORANGE)
        right_h = label("տարամետ", 32, RED)
        left = VGroup(*[MathTex(s, font_size=38, color=INK) for s in
                        (r"\frac1n\to0", r"\frac{1+(-1)^n}{n}\to0", r"\frac{n}{n+1}\to1", r"(-0{,}8)^n\to0")])
        left.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        right = VGroup(VGroup(MathTex(r"(-1)^n", font_size=38, color=INK), label("սահմանը գոյություն չունի", 24, MUTED)
                              ).arrange(DOWN, buff=0.12, aligned_edge=LEFT),
                       MathTex(r"\sqrt n\to+\infty", font_size=38, color=INK)).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        col_l = VGroup(left_h, left).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        col_r = VGroup(right_h, right).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        # "a finite limit" is on screen from the first words (no empty opening)
        finite = VGroup(MathTex(r"\lim_{n\to\infty}x_n=a,\quad a\in\mathbb{R}", font_size=40, color=INK),
                        label("վերջավոր սահման", 28, MUTED)).arrange(RIGHT, buff=0.4).next_to(head, DOWN, buff=0.5)
        cols = VGroup(col_l, col_r).arrange(RIGHT, buff=2.0, aligned_edge=UP).next_to(finite, DOWN, buff=0.6)
        self.play(FadeIn(finite), run_time=0.7)
        self.until_phrase("կոչվում է զուգամետ")
        self.play(FadeIn(left_h), run_time=0.6)
        self.play(soft_wiggle(left_h, scale_value=1.4), run_time=0.8)
        self.until_phrase("հակառակ դեպքում՝ տարամետ")
        self.play(FadeIn(right_h), run_time=0.6)
        self.play(soft_wiggle(right_h, scale_value=1.4), run_time=0.8)
        self.until_phrase("առաջին չորսը զուգամետ են")
        self.play(LaggedStart(*[FadeIn(m) for m in left], lag_ratio=0.3), run_time=1.4)
        self.until_phrase("իսկ մինուս մեկի էներորդ աստիճանը")
        self.play(LaggedStart(*[FadeIn(m) for m in right], lag_ratio=0.5), run_time=1.2)
        self.finish_beat()

    # beat 17: uniqueness by contradiction, step by step (owner, 2026-12-04: explain it better). Two limits a < b,
    # eps = (b - a)/2: the bands do not meet; after N_1 every term is in a's band, after N_2 in b's band; after the
    # larger of the two a term would have to be in both. No real sequence is drawn: none has two limits (the old
    # version drew 1/n, whose x_1 = 1 also sat above the plot, next to the title).
    def unique(self, head):
        self.beat("unique")
        ax, deco, names = self.seq_axes(head, [-0.35, 0.85, 0.2], (0.2, 0.4, 0.6, 0.8), y_length=4.3, on_axis=True)
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        names[0].shift(DOWN * 0.32)          # "n" under the axis end: the label "a" goes there (they overlapped)
        ask = VGroup(MathTex(r"\lim x_n=", r"a", font_size=32, color=INK),
                     MathTex(r"\lim x_n=", r"b", r"\ ?", font_size=32, color=INK)).arrange(DOWN, buff=0.15,
                                                                                         aligned_edge=LEFT)
        ask[0][1].set_color(ORANGE)
        ask[1][1].set_color(RED)
        ask.move_to([PANEL_X, 2.25, 0])
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(ask), run_time=1.0)
        a_v, b_v, e_v, n1, n2 = 0.0, 0.4, 0.2, 12, 22
        lines = VGroup(*[VGroup(DashedLine(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=c, stroke_width=2.5, dash_length=0.1),
                                tex(t, 32, c).next_to(ax.c2p(NMAX + 1, v), RIGHT, buff=0.1))
                         for v, t, c in ((a_v, "a", ORANGE), (b_v, "b", RED))])
        self.until_phrase("Ենթադրենք՝ ա-ն և բե-ն")
        self.play(Create(lines), run_time=0.9)
        self.until_phrase("Վերցնենք էպսիլոնը նրանց հեռավորության կեսը")
        dist = DoubleArrow(ax.c2p(36, a_v), ax.c2p(36, b_v), color=INK, buff=0, stroke_width=4,
                           max_tip_length_to_length_ratio=0.12)
        dist_l = tex(r"b-a", 28, INK).next_to(dist, LEFT, buff=0.1)
        eq = tex(r"\varepsilon=\frac{b-a}{2}", 34, ORANGE).move_to([PANEL_X, 1.25, 0])
        self.play(GrowFromCenter(dist), FadeIn(dist_l), FadeIn(eq), run_time=0.9)
        band_a, band_b = self.band(ax, a_v, e_v), self.band(ax, b_v, e_v, color=RED, opacity=0.16)
        self.until_phrase("Այդ դեպքում ա-ի և բե-ի շուրջ շերտերը")
        self.play(FadeIn(band_a), FadeIn(band_b), FadeOut(dist), FadeOut(dist_l), run_time=0.9)
        self.until_phrase("չեն հատվում")
        seam = Line(ax.c2p(0, a_v + e_v), ax.c2p(NMAX + 1, a_v + e_v), color=INK, stroke_width=5)
        self.play(Create(seam), run_time=0.7)
        self.play(soft_wiggle(seam, scale_value=1.05), run_time=0.9)

        def marker(n, name, color):
            return VGroup(DashedLine(ax.c2p(n, -0.35), ax.c2p(n, 0.85), color=color, stroke_width=3, dash_length=0.1),
                          tex(name, 28, color).next_to(ax.c2p(n, 0.85), RIGHT, buff=0.06).shift(DOWN * 0.2))

        def condition(n_tex, ineq, color, y):
            return VGroup(tex(n_tex, 30, color), tex(ineq, 30, color)).arrange(DOWN, buff=0.1).move_to([PANEL_X, y, 0])

        m1, m2 = marker(n1, "N_1", ORANGE), marker(n2, "N_2", RED)
        c1 = condition(r"n>N_1", r"|x_n-a|<\varepsilon", ORANGE, 0.15)
        c2 = condition(r"n>N_2", r"|x_n-b|<\varepsilon", RED, -0.85)
        self.until_phrase("Քանի որ ա-ն սահման է")
        self.play(Create(m1), FadeIn(c1), run_time=0.9)
        self.until_phrase("Քանի որ բե-ն էլ է սահման")
        self.play(Create(m2), FadeIn(c2), run_time=0.9)
        # after the larger N: one term x_n would have to be in the orange band and in the red one
        self.until_phrase("Այս երկու համարներից մեծից հետո")
        lo, hi = ax.c2p(n2, -0.35), ax.c2p(NMAX + 1, 0.85)
        region = Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0, fill_color=INK,
                           fill_opacity=0.08).move_to((lo + hi) / 2)
        region_l = tex(r"n>\max(N_1,N_2)", 28, INK).move_to(ax.c2p((n2 + NMAX + 1) / 2, 0.73))
        probe = Dot(ax.c2p(31, 0.08), radius=0.09, color=ORANGE)
        probe_l = always_redraw(lambda: tex("x_n", 28, INK).next_to(probe, RIGHT, buff=0.1))
        self.play(FadeIn(region), FadeIn(region_l), FadeIn(probe), FadeIn(probe_l), run_time=0.8)
        self.play(probe.animate.move_to(ax.c2p(31, 0.32)).set_color(RED), run_time=1.0)
        self.play(probe.animate.move_to(ax.c2p(31, 0.08)).set_color(ORANGE), run_time=1.0)
        self.until_phrase("Դա անհնար է")
        cross = Cross(probe, stroke_color=RED, stroke_width=6).scale(2.5)
        self.play(Create(cross), Indicate(seam, color=INK, scale_factor=1.0), run_time=1.0)  # 1.2x covered "0,20"
        self.until_phrase("սահմանը միակն է")
        verdict = label("սահմանը միակն է", 28, INK).move_to([PANEL_X, -1.75, 0])
        self.play(FadeIn(verdict), run_time=0.5)
        self.play(Circumscribe(verdict, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

    # beat 18: 1/n > 0 but lim = 0: limits keep only non-strict inequalities
    def strict(self, head):
        self.beat("strict")
        ax, deco, names = self.seq_axes(head, [-0.2, 1.05, 0.25], (0.25, 0.5, 0.75, 1.0), y_length=4.3, on_axis=True)
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        pts = self.dots(ax, recip, base=ORANGE)
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(pts), run_time=1.0)
        pos = tex(r"x_n>0", 34, ORANGE).move_to([PANEL_X, 1.6, 0])
        self.until_phrase("բոլոր անդամները դրական են")
        self.play(FadeIn(pos), Indicate(pts, color=ORANGE, scale_factor=1.15), run_time=1.0)
        self.until_phrase("բայց սահմանը զրո է")
        axis_hl = Line(ax.c2p(0, 0), ax.c2p(NMAX + 1, 0), color=RED, stroke_width=6)
        lim = tex(r"\lim x_n=0", 34, RED).move_to([PANEL_X, 0.9, 0])
        self.play(Create(axis_hl), FadeIn(lim), run_time=0.9)
        self.play(soft_wiggle(lim, scale_value=1.4), run_time=0.9)
        self.until_phrase("եթե բոլոր անդամները մեծ են ինչ-որ թվից")
        no = tex(r"x_n>p\ \not\Rightarrow\ a>p", 32, RED).move_to([PANEL_X, 0.0, 0])
        self.play(FadeIn(no), run_time=0.7)
        self.until_phrase("միայն ոչ խիստ անհավասարությունը")
        yes = tex(r"x_n\ge p\ \Rightarrow\ a\ge p", 32, ORANGE).move_to([PANEL_X, -0.8, 0])
        self.play(FadeIn(yes), run_time=0.6)
        self.play(Circumscribe(yes, color=ORANGE, buff=0.12, stroke_width=4), run_time=1.0)
        self.finish_beat()

    # beat 19: the takeaway card in the plot's colours; parts emphasised as they are named
    def closing(self, head):
        self.beat("closing")
        d = MathTex(r"\forall", r"\varepsilon", r">0\ \ \exists", r"N", r":\ \ n>", r"N", r"\ \Rightarrow\ |x_n-a|<",
                    r"\varepsilon", font_size=40, color=INK)
        for i in (1, 7):
            d[i].set_color(ORANGE)
        for i in (3, 5):
            d[i].set_color(BLUE)
        row1 = VGroup(label("Սահմանը՝", 30), d).arrange(RIGHT, buff=0.25)
        row2 = VGroup(label("Շրջակայքերով՝", 30),
                      label("ցանկացած շրջակայքից դուրս՝ վերջավոր քանակով անդամներ", 26)).arrange(RIGHT, buff=0.25)
        row3 = label("Հաջորդ տեսանյութը՝ ֆունկցիայի սահմանը", 28, MUTED)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(row1, row2, row3, src).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        card = fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.7)
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        self.until_phrase("Սահմանը խաղ է")
        self.play(FadeIn(row1), run_time=0.7)
        self.until_phrase("նախ էպսիլոն")
        self.play(soft_wiggle(d[1], scale_value=1.9), run_time=0.9)
        self.until_phrase("հետո մեծ էն")
        self.play(soft_wiggle(d[3], scale_value=1.9), run_time=0.9)
        self.until_phrase("Շրջակայքերի լեզվով")
        self.play(FadeIn(row2), run_time=0.7)
        self.play(Circumscribe(row2, color=ORANGE, buff=0.1, stroke_width=3), run_time=1.0)
        self.until_phrase("Նույն գաղափարը կտեսնենք")
        self.play(FadeIn(row3), run_time=0.7)
        self.finish_beat()
        self.wait(3.0)
