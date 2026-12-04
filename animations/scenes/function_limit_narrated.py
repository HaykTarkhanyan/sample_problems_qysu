"""Narrated intro to the limit of a function (Musoyan, part 1, 2.5.2-2.5.4): the eps-delta game on sin x / x
(a delta that fails, one that works, eps shrinking with delta following), Cauchy's definition once the game has
made it readable, a jump where no delta works, Heine's sequences, sin(1/x) with two sequences, one-sided limits.
Intuition first; the silent FunctionLimit keeps the book's proofs (DECISIONS #30). Armenian narration, 12 beats
(Gemini TTS, voice Sadaltager, DECISIONS #29); each step is held for as long as its beat is spoken, and the
visuals inside a beat wait for the phrase that names them (until_phrase).

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/function_limit.hy.json \
        media/narration/function_limit/
    uv run python tools/soften_breaths.py media/narration/function_limit/       # Gemini's inhales to near-silence
    uv run python tools/level_narration.py media/narration/function_limit/      # same loudness for every beat
    uv run python tools/render_check.py scenes/function_limit_narrated.py FunctionLimitNarrated
    uv run python tools/render_check.py scenes/function_limit_narrated.py FunctionLimitNarrated --quality f --strict
Video length follows the narration (4:43 since 2026-12-04). Render time, measured on one core: 2-5 min at -ql, 7-15 min
at 1080p30 (--quality f, DECISIONS #31; 15 min for the 4:19 version, ~10 MB). The only --strict warning is manim's "Some options were not used"
notice, printed whenever a sound track is muxed in.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, TAU, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow, FadeIn,
    FadeOut, GrowArrow, GrowFromCenter, Indicate, LaggedStart, Line, MathTex, Rectangle, RoundedRectangle,
    SurroundingRectangle, Transform, ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from _template import HouseScene  # noqa: E402
from narration import NarratedScene  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.5.2-2.5.4"
XR = 2.3                                   # sin x / x is drawn on [-XR, XR]
PANEL_X = 4.75                             # x of the readouts on the right
SEQ1 = [(-1) ** n * 1.8 / n for n in range(1, 11)]                  # x_n -> 0 from both sides
SEQ2 = [2.1 / (n + 0.4) for n in range(1, 11)]                      # another x_n -> 0, from the right
ONES = [1 / (np.pi / 2 + 2 * np.pi * k) for k in range(1, 7)]      # sin(1/x) = 1
ZEROS = [1 / (np.pi * k) for k in range(1, 9)]                      # sin(1/x) = 0: x'_n = 1/(pi n), n = 1..8
Y_TICKS = (0.25, 0.5, 0.75)                                         # labelled left of the axis; 1 sits above


def sinc(x):
    x = np.asarray(x, dtype=float)
    return np.where(np.abs(x) < 1e-12, 1.0, np.sin(x) / np.where(x == 0, 1, x))


def max_delta(eps):
    """Largest delta in (0, XR] with |sin x / x - 1| < eps for 0 < |x| < delta. 1 - sin x / x grows on (0, pi), so
    the boundary is the root of sin x / x = 1 - eps, found by bisection."""
    if 1 - float(sinc(XR)) < eps:
        return XR
    lo, hi = 1e-9, XR
    for _ in range(60):
        mid = (lo + hi) / 2
        if 1 - float(sinc(mid)) < eps:
            lo = mid
        else:
            hi = mid
    return lo


def jump(x):
    """-1 + x/5 left of 0, 1 + x/5 right of 0: one-sided limits -1 and 1, no limit at 0."""
    return np.where(np.asarray(x) < 0, -1 + 0.2 * np.asarray(x), 1 + 0.2 * np.asarray(x))


def dec(v, digits=2):
    """A number with the course's decimal comma, for MathTex."""
    return f"{v:.{digits}f}".replace(".", "{,}")


def step(v, s=0.05):
    """Readouts move in steps of s, so a sweep compiles a few dozen LaTeX strings instead of one per frame."""
    return round(v / s) * s


def soft_wiggle(mob, scale_value=1.1):
    """A calm wiggle: one sway each way per call and a smaller swell. Owner, 2026-12-04: manim's default (6 shakes,
    here in about 1 s, swelling up to 2.2x) was too harsh and too quick. Run times stay as they were, so no timing
    in the video moves."""
    return Wiggle(mob, scale_value=min(scale_value, 1.5), rotation_angle=0.006 * TAU, n_wiggles=2)


class FunctionLimitNarrated(NarratedScene, HouseScene):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "function_limit"

    def beat(self, key):
        """Start a narration beat and remember it, for until() and until_phrase()."""
        self._key, self._t0 = key, self.renderer.time
        self._dur = self.say(key)
        return self._dur

    def until(self, frac):
        """Wait until frac of the current beat's clip has been spoken."""
        rest = self._t0 + frac * self._dur - self.renderer.time
        if rest > 0.01:
            self.wait(rest)

    def until_phrase(self, phrase, lead=0.3):
        """Wait until the voice reaches `phrase` (its position in the beat's text, as a share of the clip), minus
        `lead` seconds so the picture arrives with the words. Raises if the phrase is not in the text."""
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        self.until(max(0.0, i / len(text) - lead / self._dur))

    def fade_all(self, keep=(), run_time=0.7):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def sinc_axes(self, head):
        ax = Axes(x_range=[-XR, XR, 1], y_range=[0, 1.3, 0.5], x_length=9.2, y_length=4.3, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.45).set_x(-1.2)
        graph = VGroup(ax.plot(sinc, x_range=[-XR, -0.02], color=BLUE, stroke_width=4),
                       ax.plot(sinc, x_range=[0.02, XR], color=BLUE, stroke_width=4))
        hole = Circle(radius=0.08, color=BLUE, stroke_width=3).set_fill(BG, opacity=1).move_to(ax.c2p(0, 1))
        ticks = VGroup(*[Line(ax.c2p(0, y) + LEFT * 0.09, ax.c2p(0, y) + RIGHT * 0.09, color=MUTED, stroke_width=2)
                         for y in (*Y_TICKS, 1.0)])
        # height 1: a dashed guide across the plot through the hole, labelled at the left edge (at its true height;
        # next to the axis the label would sit on the curve)
        one_guide = DashedLine(ax.c2p(-XR, 1), ax.c2p(XR, 1), color=MUTED, stroke_width=1.5, dash_length=0.08)
        one_lab = tex("1", 28, MUTED).next_to(ax.c2p(-XR, 1), LEFT, buff=0.15)
        nums = VGroup(*[tex(dec(y, 2 if y != 0.5 else 1), 26, MUTED).next_to(ax.c2p(0, y), LEFT, buff=0.16)
                        for y in Y_TICKS],
                      tex("0", 28, MUTED).next_to(ax.c2p(0, 0), DOWN, buff=0.12), ticks, one_guide)
        name = tex(r"f(x)=\frac{\sin x}{x}", 34, BLUE).move_to([PANEL_X, 2.1, 0])
        self.one_lab = one_lab
        nums.add(one_lab)
        return ax, graph, hole, nums, name

    def jump_axes(self, head):
        ax = Axes(x_range=[-2.2, 2.2, 1], y_range=[-1.6, 1.6, 1], x_length=9.2, y_length=4.3, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.45).set_x(-1.2)
        graph = VGroup(ax.plot(jump, x_range=[-2.2, -0.002], color=BLUE, stroke_width=4),
                       ax.plot(jump, x_range=[0.002, 2.2], color=BLUE, stroke_width=4))
        holes = VGroup(*[Circle(radius=0.08, color=BLUE, stroke_width=3).set_fill(BG, opacity=1).move_to(ax.c2p(0, v))
                         for v in (-1, 1)])
        nums = VGroup(tex("1", 28, MUTED).next_to(ax.c2p(0, 1), LEFT, buff=0.3),
                      tex("-1", 28, MUTED).next_to(ax.c2p(0, -1), RIGHT, buff=0.3))
        return ax, graph, holes, nums

    def band(self, ax, center, eps, x0, x1):
        """The orange strip |y - center| < eps across the plot, with dashed edges at center +- eps."""
        lo, hi = ax.c2p(x0, center - eps), ax.c2p(x1, center + eps)
        fill = Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0, fill_color=ORANGE,
                         fill_opacity=0.22).move_to((lo + hi) / 2)
        edges = VGroup(*[DashedLine(ax.c2p(x0, center + s * eps), ax.c2p(x1, center + s * eps), color=ORANGE,
                                    stroke_width=2.5, dash_length=0.12) for s in (1, -1)])
        return VGroup(fill, edges)

    def band_labels(self, ax, eps):
        """1 + eps and 1 - eps at the left end of the edges; one 1 +- eps once the band is too thin for two."""
        if ax.c2p(0, 1 + eps)[1] - ax.c2p(0, 1 - eps)[1] < 0.6:
            return VGroup(tex(r"1\pm\varepsilon", 30, ORANGE).next_to(ax.c2p(-XR, 1), LEFT, buff=0.12))
        return VGroup(tex(r"1+\varepsilon", 30, ORANGE).next_to(ax.c2p(-XR, 1 + eps), LEFT, buff=0.12),
                      tex(r"1-\varepsilon", 30, ORANGE).next_to(ax.c2p(-XR, 1 - eps), LEFT, buff=0.12))

    def window(self, ax, d, y0, y1):
        """The blue window 0 < |x| < delta, full height."""
        lo, hi = ax.c2p(-d, y0), ax.c2p(d, y1)
        return Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0, fill_color=BLUE,
                         fill_opacity=0.16).move_to((lo + hi) / 2)

    def judged(self, ax, f, d, center, eps, red_width=9):
        """The graph over 0 < |x| < d, orange where |f - center| < eps and thick red where it escapes the band."""
        xs = np.concatenate([np.linspace(-d, -0.004, 160), np.linspace(0.004, d, 160)])
        inside = np.abs(f(xs) - center) < eps
        pieces, start = VGroup(), 0
        for i in range(1, len(xs) + 1):
            if i == len(xs) or inside[i] != inside[start] or (xs[i - 1] < 0 < xs[i]):
                if i - start >= 2:
                    pieces.add(ax.plot_line_graph(xs[start:i], f(xs[start:i]), add_vertex_dots=False,
                                                  line_color=ORANGE if inside[start] else RED,
                                                  stroke_width=6 if inside[start] else red_width)["line_graph"])
                start = i
        return pieces

    def gaps(self, ax, d, eps):
        """Red dashed segments at x = +-d from the curve up to the band's lower edge, while the curve is outside."""
        g = VGroup()
        y = float(sinc(d))
        if 1 - y >= eps:
            for s in (-1, 1):
                g.add(DashedLine(ax.c2p(s * d, y), ax.c2p(s * d, 1 - eps), color=RED, stroke_width=4,
                                 dash_length=0.08))
        return g

    def construct(self):
        head = title("Ֆունկցիայի սահմանը՝ էպսիլոն և դելտա լեզվով")
        self.add(head)
        ax, graph, hole, nums, name = self.sinc_axes(head)

        # beat 1: the graph of sin x / x, with a hole at 0, highlighted when the voice says it is undefined there
        self.beat("hook")
        self.play(Create(ax), FadeIn(nums), run_time=0.8)
        self.play(Create(graph), FadeIn(hole), FadeIn(name), run_time=2.0)
        self.until_phrase("Զրո կետում հարաբերությունը որոշված չէ")
        undef = tex(r"f(0)=\ ?", 34, RED).next_to(hole, UP, buff=0.35)
        self.play(Circumscribe(hole, Circle, color=RED, buff=0.12, stroke_width=5), FadeIn(undef), run_time=1.2)
        self.play(soft_wiggle(hole, scale_value=2.0), soft_wiggle(undef), run_time=1.2)
        self.finish_beat()
        self.play(FadeOut(undef), run_time=0.4)

        # beat 2: x slides towards 0 from the right, then from the left; f(x) gets close to 1
        dur = self.beat("intuition")
        xt = ValueTracker(1.8)
        probe = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(xt.get_value(), 0), ax.c2p(xt.get_value(), float(sinc(xt.get_value()))),
                       color=MUTED, stroke_width=1.5, dash_length=0.06),
            Dot(ax.c2p(xt.get_value(), float(sinc(xt.get_value()))), radius=0.07, color=ORANGE)))

        def probe_read():
            x = step(xt.get_value())
            return tex(rf"x={dec(x)}\qquad f(x)\approx{dec(float(sinc(x)), 3)}", 30, ORANGE).move_to([-1.2, -2.6, 0])

        read = always_redraw(probe_read)
        self.play(FadeIn(probe), FadeIn(read), run_time=0.6)
        self.play(xt.animate.set_value(0.05), run_time=dur * 0.35)
        xt.set_value(-1.8)
        self.wait(0.3)
        self.play(xt.animate.set_value(-0.05), run_time=dur * 0.3)
        self.finish_beat()
        self.play(FadeOut(probe), FadeOut(read), run_time=0.5)

        # beat 3: you pick eps; the orange band from 1 - eps to 1 + eps
        self.beat("eps_band")
        eps, dl = ValueTracker(0.3), ValueTracker(1.8)
        eb = always_redraw(lambda: self.band(ax, 1, eps.get_value(), -XR, XR))
        eb_labs = always_redraw(lambda: self.band_labels(ax, eps.get_value()))
        eps_read = always_redraw(lambda: tex(rf"\varepsilon={dec(eps.get_value())}", 34, ORANGE)
                                 .move_to([PANEL_X, 0.9, 0]))
        eps_pick = tex(r"\varepsilon>0", 34, ORANGE).move_to([PANEL_X, 0.9, 0])
        self.play(FadeIn(eps_pick), run_time=0.6)
        self.play(soft_wiggle(eps_pick, scale_value=1.4), run_time=1.0)
        # "within eps of 1": two arrows of length eps from the line y = 1, shown as the voice says it
        self.until_phrase("մեկից պետք է տարբերվեն")
        x0 = 1.75                                  # the curve is far below the band there
        e_arrows = VGroup(*[Arrow(ax.c2p(x0, 1), ax.c2p(x0, 1 + s * 0.3), buff=0, color=ORANGE, stroke_width=5,
                                  max_tip_length_to_length_ratio=0.25) for s in (1, -1)])
        e_labs = VGroup(*[tex(r"\varepsilon", 34, ORANGE).next_to(a, RIGHT, buff=0.1) for a in e_arrows])
        self.play(GrowArrow(e_arrows[0]), GrowArrow(e_arrows[1]), FadeIn(e_labs), run_time=1.0)
        self.play(soft_wiggle(e_labs, scale_value=1.5), run_time=1.0)
        self.until_phrase("Դա նարնջագույն շերտն է")
        self.play(FadeIn(eb), run_time=0.8)
        self.until_phrase("մեկ հանած էպսիլոնից")
        edge_flash = VGroup(*[Line(ax.c2p(-XR, 1 + s * 0.3), ax.c2p(XR, 1 + s * 0.3), color=ORANGE, stroke_width=9)
                              for s in (-1, 1)])
        self.play(FadeIn(eb_labs), FadeOut(self.one_lab), Create(edge_flash), run_time=1.2)   # 1 +- eps replaces 1
        self.play(FadeOut(edge_flash), run_time=0.8)
        self.until_phrase("Սկսենք զրո ամբողջ")
        self.play(FadeOut(eps_pick), FadeIn(eps_read), run_time=0.6)
        self.play(Circumscribe(eps_read, color=ORANGE, buff=0.12, stroke_width=4), run_time=1.0)
        self.finish_beat()

        # beat 4: we pick delta; this one is too wide: the curve leaves the band at the edges (thick red, gap shown)
        self.beat("delta_fail")
        wb = always_redraw(lambda: self.window(ax, dl.get_value(), 0, 1.3))
        piece = always_redraw(lambda: self.judged(ax, sinc, dl.get_value(), 1, eps.get_value()))
        gap = always_redraw(lambda: self.gaps(ax, dl.get_value(), eps.get_value()))
        dl_read = always_redraw(lambda: tex(rf"\delta={dec(step(dl.get_value(), 0.01))}", 34,
                                            RED if dl.get_value() > max_delta(eps.get_value()) else BLUE)
                                .move_to([PANEL_X, 0.25, 0]))   # red while this delta fails
        dl_labs = always_redraw(lambda: VGroup(
            tex(r"-\delta", 30, BLUE).next_to(ax.c2p(-dl.get_value(), 0), DOWN, buff=0.12),
            tex(r"\delta", 30, BLUE).next_to(ax.c2p(dl.get_value(), 0), DOWN, buff=0.12)))
        # "within delta of 0": two arrows of length delta from 0 along the x-axis, with the window, as it is said
        d_arrows = always_redraw(lambda: VGroup(*[
            Arrow(ax.c2p(0, 0.07), ax.c2p(s * dl.get_value(), 0.07), buff=0, color=BLUE, stroke_width=5,
                  max_tip_length_to_length_ratio=min(0.25, 0.25 / max(dl.get_value(), 0.25))) for s in (1, -1)]))
        self.play(FadeOut(e_arrows), FadeOut(e_labs), FadeIn(dl_read), run_time=0.6)   # "Մեր քայլը՝ գտնել ... դելտա"
        self.until_phrase("որոնց հեռավորությունը զրոյից")
        self.play(FadeIn(wb), FadeIn(d_arrows), FadeIn(dl_labs), run_time=1.0)
        self.until_phrase("գրաֆիկը պետք է մնա շերտի մեջ")
        self.play(FadeIn(piece), run_time=0.8)
        self.until_phrase("Այս դելտան չափազանց մեծ է")
        glow = VGroup(*[p.copy().set_stroke(RED, width=22, opacity=0.5) for p in piece
                        if p.get_stroke_color().to_hex().lower() == RED.lower()])
        self.play(FadeIn(gap), FadeIn(glow), run_time=0.8)
        self.play(soft_wiggle(glow, scale_value=1.15), Circumscribe(dl_read, color=RED, buff=0.12, stroke_width=4),
                  run_time=1.4)
        self.finish_beat()

        # beat 5: a smaller delta works; the point 0 itself is left out
        dur = self.beat("delta_ok")
        self.play(FadeOut(glow), dl.animate.set_value(1.15), run_time=min(3.0, dur * 0.35))
        self.until_phrase("Զրո կետը չենք դիտարկում")
        self.play(Circumscribe(hole, Circle, color=INK, buff=0.12, stroke_width=5), soft_wiggle(hole, scale_value=2.2),
                  run_time=1.4)
        self.finish_beat()

        # beat 6 (showcase): eps shrinks first and the old delta fails (red); then the search for a new delta
        self.beat("shrink")
        for i, target in enumerate((0.1, 0.03)):
            self.play(eps.animate.set_value(target), run_time=1.6)        # delta stays: the window now fails
            if i == 0:
                self.until_phrase("Ամեն անգամ գտնում ենք")
            else:
                self.wait(0.8)
            self.play(dl.animate.set_value(0.92 * max_delta(target)), run_time=2.4)   # the search, until it fits
            self.wait(0.4)
        self.finish_beat()

        # beat 7: Cauchy's definition, built segment by segment as the voice reads it; eps first, then delta
        self.beat("cauchy")
        here = tex(r"a=0,\quad A=1", 30, MUTED).move_to([PANEL_X, -0.45, 0])
        self.play(FadeOut(dl_labs), FadeOut(d_arrows), FadeIn(here), run_time=0.5)   # the formula needs that space
        parts = [r"\forall", r"\varepsilon", r">0", r"\ \ \exists", r"\delta", r">0:", r"\quad 0<|x-a|<", r"\delta",
                 r"\ \Rightarrow\ ", r"|f(x)-A|<", r"\varepsilon"]
        defn = MathTex(*parts, font_size=46, color=INK)
        for i in (1, 10):
            defn[i].set_color(ORANGE)
        for i in (4, 7):
            defn[i].set_color(BLUE)
        defn.next_to(ax, DOWN, buff=0.5).set_x(0)   # ~11.8 units wide: centred on the frame, not under the axes
        segs = [VGroup(*defn[0:3]), VGroup(*defn[3:6]), VGroup(*defn[6:8]), VGroup(*defn[8:11])]
        gloss_y = defn.get_bottom()[1] - 0.34       # below the active-segment frame (buff 0.1)
        # owner, 2026-12-04: "ցանկացած" for the quantifier, "գոյություն ունի" for "exists" (style guide A84). The two
        # long words overlap when centred (-0.2 units at size 24), so they lean apart: the first ends at the right edge
        # of "for all eps > 0", the second starts at the left edge of "exists delta > 0" (0.37 apart at size 22)
        glosses = []
        for w, m, edge in (("ցանկացած", segs[0], RIGHT), ("գոյություն ունի", segs[1], LEFT), ("եթե", segs[2], None),
                           ("ապա", defn[8], None)):
            g = label(w, 22, MUTED).move_to([m.get_center()[0], gloss_y, 0])
            glosses.append(g.align_to(m, edge) if edge is not None else g)
        # what each piece means in the picture: the band, the window, the x-interval without 0, the curve in the band
        e, d = eps.get_value(), dl.get_value()

        def x_link():   # 0 < |x - 0| < delta: the interval on the x-axis with 0 cut out
            return VGroup(Line(ax.c2p(-d, 0), ax.c2p(d, 0), color=BLUE, stroke_width=12),
                          Circle(radius=0.1, color=BLUE, stroke_width=4).set_fill(BG, opacity=1).move_to(ax.c2p(0, 0)))

        links = [
            VGroup(*[Line(ax.c2p(-XR, 1 + s * e), ax.c2p(XR, 1 + s * e), color=ORANGE, stroke_width=10) for s in (1, -1)],
                   SurroundingRectangle(eps_read.copy(), color=ORANGE, buff=0.12, stroke_width=5)),
            VGroup(self.window(ax, d, 0, 1.3).set_fill(BLUE, opacity=0.12).set_stroke(BLUE, width=8),
                   SurroundingRectangle(dl_read.copy(), color=BLUE, buff=0.12, stroke_width=5)),
            x_link(),
            VGroup(ax.plot(sinc, x_range=[-d, -0.01], color=ORANGE, stroke_width=20).set_stroke(opacity=0.65),
                   ax.plot(sinc, x_range=[0.01, d], color=ORANGE, stroke_width=20).set_stroke(opacity=0.65)),
        ]
        frame, shown = None, None
        for seg, gloss, link, phrase in zip(segs, glosses, links, ("Ցանկացած դրական էպսիլոնի",
                                                                   "գոյություն ունի դրական դելտա",
                                                                   "եթե իքսը տարբեր է", "ապա ֆունկցիայի արժեքը")):
            self.until_phrase(phrase)
            box = SurroundingRectangle(seg, color=INK, buff=0.1, stroke_width=2)
            gone = [FadeOut(shown)] if shown is not None else []
            if frame is None:
                self.play(FadeIn(seg), FadeIn(gloss), Create(box), FadeIn(link), *gone, run_time=0.8)
                frame = box
            else:
                self.play(FadeIn(seg), FadeIn(gloss), Transform(frame, box), FadeIn(link), *gone, run_time=0.8)
            shown = link
        # owner, 2026-12-04: say that x != 0 came from a = 0 in this example; in general the point a is left out
        self.until_phrase("Մեր օրինակում")
        self.play(FadeOut(shown), Circumscribe(here, color=INK, buff=0.12, stroke_width=4), run_time=1.0)
        self.until_phrase("Ահա թե ինչու")
        shown = x_link()
        self.play(Transform(frame, SurroundingRectangle(segs[2], color=INK, buff=0.1, stroke_width=2)),
                  FadeIn(shown), run_time=0.8)
        self.until_phrase("Ընդհանուր դեպքում")
        self.play(Indicate(defn[6], color=BLUE, scale_factor=1.15), run_time=1.2)
        self.until_phrase("Կարգը կարևոր է")
        self.play(FadeOut(frame), FadeOut(shown), run_time=0.3)
        self.play(soft_wiggle(defn[1], scale_value=1.9), run_time=1.1)
        self.play(soft_wiggle(defn[4], scale_value=1.9), run_time=1.1)
        self.finish_beat()

        # beat 8: a jump; is there any A? With eps = 1/2 the band (width 1) never holds both sides (2 apart)
        self.beat("jump")
        self.fade_all(keep=[head])
        jx, jgraph, jholes, jnums = self.jump_axes(head)
        center, jeps, jd = ValueTracker(1.0), 0.5, ValueTracker(1.5)
        jb = always_redraw(lambda: self.band(jx, center.get_value(), jeps, -2.2, 2.2))
        jw = always_redraw(lambda: self.window(jx, jd.get_value(), -1.6, 1.6))
        jp = always_redraw(lambda: self.judged(jx, jump, jd.get_value(), center.get_value(), jeps))
        rx = PANEL_X + 0.65                        # readouts further right: the measuring arrows need the space
        jread = tex(r"\varepsilon=\tfrac12", 34, ORANGE).move_to([rx, 2.2, 0])
        aask = tex(r"A=\ ?", 34, ORANGE).move_to([rx, 1.45, 0])
        aread = always_redraw(lambda: tex(rf"A={dec(step(center.get_value(), 0.1), 1)}", 34, ORANGE)
                              .move_to([rx, 1.45, 0]))
        self.play(Create(jx), Create(jgraph), FadeIn(jholes), FadeIn(jnums), run_time=1.5)
        self.until_phrase("Ստուգենք")
        self.play(FadeIn(aask), run_time=0.6)
        self.until_phrase("Վերցնենք էպսիլոնը")
        self.play(FadeIn(jb), FadeIn(jw), FadeIn(jp), FadeIn(jread), FadeOut(aask), FadeIn(aread), run_time=1.0)
        self.until_phrase("Որքան էլ դելտան")
        self.play(jd.animate.set_value(0.3), run_time=3.0)
        self.until_phrase("Փոխենք Ա թիվը")
        for a, rt in ((0.0, 1.2), (-1.0, 1.2), (0.4, 1.0), (0.0, 0.8)):   # fits "զրո, մինուս մեկ, ցանկացած այլ թիվ"
            self.play(center.animate.set_value(a), run_time=rt)
        self.until_phrase("Շերտի լայնությունը")
        ax_r = jx.c2p(2.2, 0)[0]
        w_arrow = DoubleArrow(jx.c2p(2.0, -0.5), jx.c2p(2.0, 0.5), color=ORANGE, buff=0, stroke_width=4,
                              max_tip_length_to_length_ratio=0.12)
        w_lab = tex("1", 32, ORANGE).next_to(w_arrow, LEFT, buff=0.12)
        guides = VGroup(*[DashedLine(jx.c2p(0, v), [ax_r + 0.5, jx.c2p(0, v)[1], 0], color=MUTED, stroke_width=1.5,
                                     dash_length=0.07) for v in (-1, 1)])
        d_arrow = DoubleArrow([ax_r + 0.5, jx.c2p(0, -1)[1], 0], [ax_r + 0.5, jx.c2p(0, 1)[1], 0], color=INK, buff=0,
                              stroke_width=4, max_tip_length_to_length_ratio=0.08)
        d_lab = tex("2", 32, INK).next_to(d_arrow, RIGHT, buff=0.12)
        self.play(GrowFromCenter(w_arrow), FadeIn(w_lab), run_time=0.9)
        self.play(Create(guides), GrowFromCenter(d_arrow), FadeIn(d_lab), run_time=1.1)
        self.play(soft_wiggle(VGroup(w_lab, d_lab), scale_value=1.6), run_time=1.0)
        self.until_phrase("Ոչ մի Ա սահման չէ")
        self.play(Circumscribe(aread, color=ORANGE, buff=0.12, stroke_width=4), run_time=1.1)
        self.finish_beat()

        # beat 9: Heine; a sequence x_n -> 0, x_n != 0, and the values f(x_n) carried over to the vertical axis
        dur = self.beat("heine")
        self.fade_all(keep=[head])
        ax, graph, hole, nums, name = self.sinc_axes(head)
        self.play(Create(ax), FadeIn(nums), Create(graph), FadeIn(hole), FadeIn(name), run_time=1.2)

        def seq_marks(xs, color):
            """x_n on the x-axis, the point on the graph, and the line down to x_n."""
            g = VGroup()
            for x in xs:
                y = float(sinc(x))
                g.add(VGroup(Dot(ax.c2p(x, 0), radius=0.05, color=color),
                             Dot(ax.c2p(x, y), radius=0.055, color=color),
                             DashedLine(ax.c2p(x, 0), ax.c2p(x, y), color=MUTED, stroke_width=1, dash_length=0.05)))
            return g

        def projections(xs, color):
            """f(x_n) carried across to the vertical axis: a dashed line from each point and a bold tick."""
            g = VGroup()
            for x in xs:
                y = float(sinc(x))
                g.add(VGroup(DashedLine(ax.c2p(x, y), ax.c2p(0, y), color=color, stroke_width=1.5, dash_length=0.06,
                                        stroke_opacity=0.7),
                             Line(ax.c2p(0, y) + LEFT * 0.2, ax.c2p(0, y) + RIGHT * 0.2, color=color, stroke_width=5)))
            return g

        m1 = seq_marks(SEQ1, ORANGE)
        for n, (m, x) in enumerate(zip(m1, SEQ1), start=1):     # x_1 .. x_5 named in order: they close in on 0
            if n <= 5:
                m.add(tex(f"x_{n}", 28, ORANGE).next_to(ax.c2p(x, 0), DOWN, buff=0.14))
        f1 = tex(r"x_n=(-1)^n\frac{1{,}8}{n}", 32, ORANGE).move_to([PANEL_X, 0.6, 0])
        self.until_phrase("Վերցնենք իքսերի")
        self.play(FadeIn(f1), LaggedStart(*[FadeIn(m) for m in m1], lag_ratio=0.45), run_time=dur * 0.27)
        p1 = projections(SEQ1, ORANGE)
        fx_lab = tex(r"f(x_n)", 34, ORANGE).move_to(ax.c2p(0.75, 0.55))
        fx_arrow = Arrow(fx_lab.get_top(), ax.c2p(0.06, 0.86), buff=0.1, color=ORANGE, stroke_width=4,
                         max_tip_length_to_length_ratio=0.18)
        self.until_phrase("Ուղղաձիգ առանցքի նշանները")
        self.play(LaggedStart(*[Create(p) for p in p1], lag_ratio=0.15), run_time=2.0)
        self.play(FadeIn(fx_lab), Create(fx_arrow), Indicate(VGroup(*[p[1] for p in p1]), color=ORANGE,
                                                              scale_factor=1.5), run_time=1.2)
        self.play(soft_wiggle(fx_lab, scale_value=1.5), run_time=1.0)
        m2 = seq_marks(SEQ2, INK)
        p2 = projections(SEQ2, INK)
        self.until_phrase("Մեկը սահմանն է")
        self.play(VGroup(m1, p1).animate.set_opacity(0.25), FadeOut(fx_lab), FadeOut(fx_arrow),
                  LaggedStart(*[FadeIn(VGroup(m, p)) for m, p in zip(m2, p2)], lag_ratio=0.3), run_time=dur * 0.25)
        self.finish_beat()

        # beat 10: sin(1/x); f = 1 on one sequence, f = 0 on another: two limits, so no limit
        dur = self.beat("sin_inv")
        self.fade_all(keep=[head])
        ax2 = Axes(x_range=[0, 0.42, 0.1], y_range=[-1.3, 1.3, 1], x_length=9.2, y_length=4.3, tips=False,
                   axis_config={"color": MUTED, "include_ticks": False})
        ax2.next_to(head, DOWN, buff=0.45).set_x(-1.2)
        g2 = ax2.plot(lambda x: np.sin(1 / x), x_range=[0.008, 0.42, 0.0002], color=MUTED, stroke_width=2,
                      use_smoothing=False)
        ylabs = VGroup(tex("1", 28, MUTED).next_to(ax2.c2p(0, 1), LEFT, buff=0.12),
                       tex("0", 28, MUTED).next_to(ax2.c2p(0, 0), LEFT, buff=0.12))
        name2 = tex(r"f(x)=\sin\frac1x", 34, INK).move_to([PANEL_X, 2.1, 0])
        self.play(Create(ax2), FadeIn(ylabs), Create(g2), FadeIn(name2), run_time=dur * 0.2)
        # each point also marked on the x-axis, revealed right to left (in sequence order), then x_n -> 0 shown
        ones = VGroup(*[VGroup(Dot(ax2.c2p(x, 1), radius=0.07, color=ORANGE),
                               Dot(ax2.c2p(x, 0), radius=0.05, color=ORANGE),
                               DashedLine(ax2.c2p(x, 0), ax2.c2p(x, 1), color=ORANGE, stroke_width=1.2,
                                          dash_length=0.05, stroke_opacity=0.6)) for x in ONES])
        zeros = VGroup(*[Dot(ax2.c2p(x, 0), radius=0.07, color=BLUE) for x in ZEROS])
        # each sequence defined on the right in its colour, its first points named on the plot
        d1 = tex(r"x_n=\frac{1}{\frac{\pi}{2}+2\pi n}", 32, ORANGE).move_to([PANEL_X, 1.0, 0])
        r1 = tex(r"f(x_n)=1", 32, ORANGE).next_to(d1, DOWN, buff=0.2)
        d0 = tex(r"x'_n=\frac{1}{\pi n}", 32, BLUE).next_to(r1, DOWN, buff=0.45)
        r0 = tex(r"f(x'_n)=0", 32, BLUE).next_to(d0, DOWN, buff=0.2)
        n1 = VGroup(*[tex(f"x_{n}", 26, ORANGE).next_to(ax2.c2p(x, 1), UP, buff=0.12) for n, x in ((1, ONES[0]),
                                                                                               (2, ONES[1]))])
        n0 = VGroup(*[tex(f"x'_{n}", 26, BLUE).next_to(ax2.c2p(x, 0), DOWN, buff=0.14) for n, x in ((1, ZEROS[0]),
                                                                                                (2, ZEROS[1]))])
        y_arrow = ax2.c2p(0, -1.3)[1] - 0.25       # below the plot: the curve fills the band down to -1
        to_zero = Arrow([ax2.c2p(0.2, 0)[0], y_arrow, 0], [ax2.c2p(0.004, 0)[0], y_arrow, 0], buff=0, color=INK,
                        stroke_width=4, max_tip_length_to_length_ratio=0.08)
        to_zero_lab = MathTex(r"x_n\to0", r",\quad ", r"x'_n\to0", font_size=32, color=INK)
        to_zero_lab[0].set_color(ORANGE)
        to_zero_lab[2].set_color(BLUE)
        to_zero_lab.next_to(to_zero, DOWN, buff=0.15)
        self.until_phrase("Նարնջագույն կետերում")
        self.play(LaggedStart(*[FadeIn(d) for d in ones], lag_ratio=0.4), FadeIn(d1), FadeIn(r1), FadeIn(n1),
                  run_time=dur * 0.12)
        self.until_phrase("կապույտ կետերում")
        self.play(LaggedStart(*[FadeIn(d) for d in zeros], lag_ratio=0.3), FadeIn(d0), FadeIn(r0), FadeIn(n0),
                  run_time=dur * 0.08)
        self.until_phrase("Երկու հաջորդականությունն էլ ձգտում են զրոյի")
        self.play(GrowArrow(to_zero), FadeIn(to_zero_lab), run_time=1.2)
        self.play(soft_wiggle(to_zero_lab, scale_value=1.4), run_time=1.0)
        self.finish_beat()

        # beat 11: one-sided limits on the jump: -1 from the left, 1 from the right
        dur = self.beat("one_sided")
        self.fade_all(keep=[head])
        jx, jgraph, jholes, jnums = self.jump_axes(head)
        self.play(Create(jx), Create(jgraph), FadeIn(jholes), FadeIn(jnums), run_time=1.2)
        st = ValueTracker(-1.8)
        mover = always_redraw(lambda: Dot(jx.c2p(st.get_value(), float(jump(st.get_value()))), radius=0.08,
                                          color=ORANGE))
        lim_l = tex(r"\lim_{x\to0-}f(x)=-1", 32, ORANGE).move_to([PANEL_X, 0.9, 0])
        lim_r = tex(r"\lim_{x\to0+}f(x)=1", 32, ORANGE).move_to([PANEL_X, 0.0, 0])
        self.play(FadeIn(mover), run_time=0.4)
        self.play(st.animate.set_value(-0.04), run_time=dur * 0.13)
        self.play(FadeIn(lim_l), run_time=0.6)
        st.set_value(1.8)
        self.wait(0.2)
        self.play(st.animate.set_value(0.04), run_time=dur * 0.13)
        self.play(FadeIn(lim_r), run_time=0.6)
        self.finish_beat()

        # beat 12: both definitions, equivalent; the takeaway stays on the last frame
        # in the plot's colours (eps orange, delta blue, the sequence orange), each part emphasised as it is named
        self.beat("closing")
        self.fade_all(keep=[head])
        cau = MathTex(r"\forall", r"\varepsilon", r">0\ \ \exists", r"\delta", r">0:\ \ 0<|x-a|<", r"\delta",
                      r"\ \Rightarrow\ |f(x)-A|<", r"\varepsilon", font_size=40, color=INK)
        for i in (1, 7):
            cau[i].set_color(ORANGE)
        for i in (3, 5):
            cau[i].set_color(BLUE)
        hei = MathTex(r"x_n", r"\to a,\ \ ", r"x_n", r"\ne a\ \ \Rightarrow\ \ f(", r"x_n", r")\to A", font_size=40,
                      color=INK)
        for i in (0, 2, 4):
            hei[i].set_color(ORANGE)
        row_c = VGroup(label("Կոշի՝", 30), cau).arrange(RIGHT, buff=0.25)
        row_h = VGroup(label("Հայնե՝", 30), hei).arrange(RIGHT, buff=0.25)
        equiv = VGroup(MathTex(r"\Updownarrow", font_size=44, color=INK), label("համարժեք են", 30)).arrange(RIGHT, buff=0.2)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(row_c, equiv, row_h, src).arrange(DOWN, buff=0.35)
        row_h.align_to(row_c, LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        final = fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.7)
        self.play(FadeIn(frame), FadeIn(row_c), FadeIn(row_h), FadeIn(src), run_time=0.9)
        self.until_phrase("համարժեք են")
        self.play(FadeIn(equiv), run_time=0.6)
        self.play(soft_wiggle(equiv, scale_value=1.3), run_time=1.0)
        self.until_phrase("Կոշիի սահմանումը խաղ է")
        self.play(Circumscribe(row_c, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        self.until_phrase("նախ էպսիլոն")
        self.play(soft_wiggle(cau[1], scale_value=1.9), run_time=0.9)
        self.until_phrase("հետո դելտա")
        self.play(soft_wiggle(cau[3], scale_value=1.9), run_time=0.9)
        self.until_phrase("Հայնեինը հարմար գործիք է")
        self.play(Circumscribe(row_h, color=ORANGE, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()
        self.wait(3.0)
