"""Narrated long video: monotone sequences and the number e (Musoyan, part 1, 2.2.1-2.2.3). The hook is compound
interest: 1 dram at 100% a year, added n times, gives (1 + 1/n)^n, which grows but never passes 3. Then: increasing
and decreasing; theorem 2.1 (increasing and bounded above converges to its sup, otherwise tends to +inf), with the
sup as the lowest ceiling and the proof as an eps-game with n_0; the decreasing case and eventually monotone
sequences; the example 5^n / n!; e: the binomial expansion shows (1 + 1/n)^n increasing and below 3, e ~ 2,71828;
the faster sums 1 + 1 + 1/2! + ... + 1/n! with error below 1/(n! n). Same building blocks and the owner's feedback
as SequenceLimitNarrated (DECISIONS #32, #33).

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/monotone_e.hy.json \
        media/narration/monotone_e/
    uv run python tools/soften_breaths.py media/narration/monotone_e/
    uv run python tools/level_narration.py media/narration/monotone_e/
    uv run python tools/render_check.py scenes/monotone_e_narrated.py MonotoneENarrated
    uv run python tools/render_check.py scenes/monotone_e_narrated.py MonotoneENarrated --quality f --strict
Twenty beats; length follows the revised narration (about 7-8 minutes). This revision has not been rendered.
Owner's 2026-12-04 rules: axis ticks, numbered examples, gentle emphasis, literal phrase anchors, incremental
proofs, a visible failed index before a new search, and a self-contained derivation of the faster sums.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, FadeIn, FadeOut, GrowArrow,
    Indicate, LaggedStart, Line, MathTex, Rectangle, RoundedRectangle, SurroundingRectangle, Transform,
    ValueTracker, VGroup, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import NMAX, PANEL_X, SequenceLimitNarrated, ctex, dec  # noqa: E402
from narration import soft_wiggle  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.2.1-2.2.3"


def bank(n):
    """(1 + 1/n)^n: one dram at 100% a year, with interest added n times."""
    return (1 + 1 / n) ** n


def taylor_e(n):
    """1 + 1 + 1/2! + ... + 1/n!."""
    return sum(1 / math.factorial(k) for k in range(n + 1))


def climb(n):
    """2 - 1/n: increasing, bounded above, sup 2."""
    return 2 - 1 / n


def first_above(f, level, n_max=NMAX):
    """The first index whose term is above level."""
    for k in range(1, n_max + 1):
        if f(k) > level:
            return k
    raise ValueError(f"no term above {level} among the first {n_max}")


class MonotoneENarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "monotone_e"

    def panel(self, mob, y, width=2.65):
        """Reserve the right panel; its widest edge stays inside the frame's 0.3 margin."""
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def seq_axes(self, *args, **kwargs):
        """Keep the shared axis ticks; put n below the end, away from the right panel."""
        ax, deco, names = super().seq_axes(*args, **kwargs)
        names[0].next_to(ax.x_axis.get_end(), DOWN, buff=0.5)
        return ax, deco, names

    def bottom_rows(self, *rows, buff=0.28):
        """Two or three readable proof lines below a short plot, fitted as one block."""
        group = fit(VGroup(*rows).arrange(DOWN, buff=buff, aligned_edge=LEFT), 12.6)
        if group.height > 2.45:
            group.scale_to_fit_height(2.45)
        return group.move_to([0, -2.35, 0])

    def focus(self, mob, frame=None):
        """Move a frame over the current whole assumption/conclusion, never over individual glyphs."""
        box = SurroundingRectangle(mob, color=INK, buff=0.1, stroke_width=2)
        self.play(Create(box) if frame is None else Transform(frame, box), run_time=0.6)
        return box if frame is None else frame

    def construct(self):
        head = title("Մոնոտոնությունից ստանում ենք e թիվը")
        self.add(head)
        steps = (self.hook, self.values, self.definitions, self.theorem, self.sup_and_proof, self.unbounded,
                 self.decreasing, self.example, self.e_proof, self.e_series, self.closing_card)
        for i, step in enumerate(steps):
            step(head)
            if i < len(steps) - 1:      # the card stays on the last frame (bound methods are never `is`-equal)
                self.fade_all(keep=[head])

    # beat 1: one dram, 100% a year, added n times: (1 + 1/n)^n
    def hook(self, head):
        self.beat("hook")
        coin = VGroup(Circle(radius=0.55, color=ORANGE, stroke_width=5).set_fill(ORANGE, opacity=0.2),
                      label("1 դրամ", 26, ORANGE)).move_to([-4.6, 1.6, 0])
        coin[1].move_to(coin[0])
        self.until_phrase("Մեկ դրամը դնենք բանկում")
        self.play(FadeIn(coin), FadeIn(label("Օրինակ 1", 28, MUTED).move_to([4.9, 2.45, 0])), run_time=0.8)
        rate = label("տարեկան 100 %", 30, INK).next_to(coin, RIGHT, buff=0.5)
        self.until_phrase("տարեկան հարյուր տոկոսով")
        self.play(FadeIn(rate), run_time=0.6)
        once = MathTex(r"n=1:\quad 1\cdot(1+1)=2", font_size=40, color=INK).move_to([0, 0.4, 0])
        self.until_phrase("Եթե տոկոսը գումարվի տարին մեկ անգամ")
        self.play(FadeIn(once), run_time=0.7)
        cycle = MathTex(r"1\ \longrightarrow\ \times\left(1+\frac1n\right)\ \longrightarrow\ \cdots",
                        font_size=42, color=BLUE).move_to([0, -0.8, 0])
        self.until_phrase("Իսկ եթե տարին բաժանենք էն հավասար մասի")
        self.play(FadeOut(once), FadeIn(cycle), run_time=0.9)
        formula = MathTex(r"x_n=\left(1+\frac1n\right)^n", font_size=52, color=BLUE).move_to([-0.8, -2.2, 0])
        self.until_phrase("կստանանք իքս էն անդամը")
        self.play(FadeIn(formula), run_time=0.8)
        self.play(soft_wiggle(formula, scale_value=1.1), run_time=1.2)
        ask = MathTex(r"n\to\infty\ \ ?", font_size=44, color=INK).next_to(formula, RIGHT, buff=0.6)
        self.until_phrase("Ի՞նչ կստանանք էն-ը մեծացնելիս")
        self.play(FadeIn(ask), run_time=0.6)
        self.finish_beat()

    # beat 2: monthly 2,61, daily 2,71; it grows but never passes 3
    def values(self, head):
        self.beat("values")
        ax, deco, names = self.seq_axes(head, [1.8, 3.2, 0.2], (2.0, 2.4, 2.8), digits=1,
                                        y_length=3.6, on_axis=True)
        pts = self.dots(ax, bank)
        name = self.panel(tex(r"x_n=\left(1+\frac1n\right)^n", 34, BLUE), 2.0)
        tag = self.panel(label("Օրինակ 1", 28, MUTED), 2.75)
        first = VGroup(tex("x_1=2", 34, BLUE), tex(r"x_2=2{,}25", 34, BLUE),
                       tex(r"x_3\approx2{,}37", 34, BLUE)).arrange(RIGHT, buff=0.8).move_to([0, -2.15, 0])
        self.until_phrase("Առաջին անդամը երկուսն է")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(tag),
                  FadeIn(pts[0]), FadeIn(first[0]), run_time=0.8)
        self.until_phrase("երկրորդը՝")
        self.play(FadeIn(pts[1]), FadeIn(first[1]), run_time=0.6)
        self.until_phrase("երրորդը՝")
        self.play(FadeIn(pts[2]), FadeIn(first[2]), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(d) for d in pts[3:]], lag_ratio=0.04), run_time=1.2)
        month = self.panel(tex(rf"n=12:\ \ x_n\approx{dec(bank(12), 2)}", 30), 1.05)
        day = self.panel(tex(rf"n=365:\ \ x_n\approx{dec(bank(365), 2)}", 30), 0.3)
        self.until_phrase("Ամսական գումարելիս")
        self.play(FadeIn(month), run_time=0.6)
        self.until_phrase("ամեն օր")
        self.play(FadeIn(day), run_time=0.6)
        self.until_phrase("Գումարն աճում է")
        self.play(Indicate(pts, color=BLUE, scale_factor=1.03), run_time=1.0)
        three = VGroup(DashedLine(ax.c2p(0, 3), ax.c2p(NMAX + 1, 3), color=INK, stroke_width=3, dash_length=0.12),
                       tex("3", 30, INK).next_to(ax.c2p(NMAX + 1, 3), RIGHT, buff=0.1))
        self.until_phrase("բայց կարծես երբեք չի անցնում երեքը")
        self.play(Create(three), run_time=0.8)
        self.play(soft_wiggle(three[1]), run_time=1.2)
        self.finish_beat()

    def mini_axes(self, center, f, n_max=10, y_range=(0, 1.2)):
        ax = Axes(x_range=[0, n_max + 1, 1], y_range=[y_range[0], y_range[1], 0.5], x_length=5.4, y_length=3.0,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to(center)
        y_axis_at = min(max(0, y_range[0]), y_range[1])
        marks = VGroup()
        for n in (1, 5, 10):
            p = ax.c2p(n, y_axis_at)
            marks.add(Line(p + DOWN * 0.06, p + UP * 0.06, color=MUTED, stroke_width=2),
                      tex(str(n), 24, MUTED).next_to(p, DOWN, buff=0.13))
        marks.add(tex("n", 28, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.12))
        pts = VGroup(*[Dot(ax.c2p(k, f(k)), radius=0.06, color=BLUE) for k in range(1, n_max + 1)])
        steps = VGroup(*[Arrow(ax.c2p(k, f(k)), ax.c2p(k + 1, f(k + 1)), buff=0.08, color=ORANGE, stroke_width=3,
                               max_tip_length_to_length_ratio=0.3) for k in range(1, 5)])
        return VGroup(ax, marks), pts, steps

    # beat 3: increasing, strictly increasing, decreasing; monotone
    def definitions(self, head):
        self.beat("definitions")
        ax1, p1, s1 = self.mini_axes([-3.4, 0.6, 0], lambda k: 1 - 0.85 / k)
        ax2, p2, s2 = self.mini_axes([3.4, 0.6, 0], lambda k: 0.15 + 0.85 / k)
        d1 = MathTex(r"x_{n+1}", r"\ge", r"x_n", font_size=40, color=INK).next_to(ax1, DOWN, buff=0.4)
        d2 = MathTex(r"x_{n+1}", r"\le", r"x_n", font_size=40, color=INK).next_to(ax2, DOWN, buff=0.25)
        self.until_phrase("Հաջորդականությունը կոչվում է աճող")
        self.play(Create(ax1), FadeIn(p1), run_time=0.9)
        self.play(LaggedStart(*[GrowArrow(s) for s in s1], lag_ratio=0.3), FadeIn(d1),
                  FadeIn(label("աճող", 30, BLUE).next_to(ax1, UP, buff=0.2)), run_time=1.4)
        frame = self.focus(d1)
        self.until_phrase("Եթե միշտ մեծ է")
        strict = MathTex(r">", font_size=40, color=ORANGE).move_to(d1[1])
        strict_lab = label("խիստ աճող", 26, ORANGE).next_to(d1, DOWN, buff=0.2)
        self.play(Transform(d1[1], strict), FadeIn(strict_lab), run_time=0.8)
        self.play(soft_wiggle(d1[1]), run_time=1.2)
        self.until_phrase("Նույն ձևով սահմանվում են նվազող")
        self.play(Create(ax2), FadeIn(p2), run_time=0.9)
        self.play(LaggedStart(*[GrowArrow(s) for s in s2], lag_ratio=0.3), FadeIn(d2),
                  FadeIn(label("նվազող", 30, BLUE).next_to(ax2, UP, buff=0.2)), run_time=1.4)
        self.focus(d2, frame)
        self.until_phrase("խիստ նվազող")
        self.play(Transform(d2[1], tex("<", 40, ORANGE).move_to(d2[1])),
                  FadeIn(label("խիստ նվազող", 26, ORANGE).next_to(d2, DOWN, buff=0.2)), run_time=0.7)
        self.until_phrase("Աճող կամ նվազող հաջորդականությունը կոչվում է մոնոտոն")
        mono = label("մոնոտոն", 40, ORANGE).move_to([0, -2.9, 0])
        self.play(FadeOut(frame), FadeIn(mono), run_time=0.6)
        self.play(soft_wiggle(mono), run_time=1.2)
        self.finish_beat()

    # beat 4: the theorem
    def theorem(self, head):
        self.beat("theorem")
        r1a = label("աճող և վերևից սահմանափակ", 28, BLUE)
        r1b = VGroup(MathTex(r"\Rightarrow", font_size=40, color=INK), label("զուգամետ", 32, ORANGE)).arrange(RIGHT, buff=0.2)
        r2a = label("աճող և վերևից անսահմանափակ", 28, BLUE)
        r2b = MathTex(r"\Rightarrow\ \ x_n\to+\infty", font_size=40, color=BLUE)
        gloss1, gloss2, gloss3, gloss4 = (label(w, 22, MUTED) for w in ("եթե", "ապա", "եթե", "ապա"))
        row1 = VGroup(VGroup(r1a, gloss1).arrange(DOWN, buff=0.12, aligned_edge=LEFT),
                      VGroup(r1b, gloss2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
                      ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        row2 = VGroup(VGroup(r2a, gloss3).arrange(DOWN, buff=0.12, aligned_edge=LEFT),
                      VGroup(r2b, gloss4).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
                      ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        body = VGroup(label("Թեորեմ 2.1", 30, ORANGE), row1, row2).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body), 6.2).next_to(head, DOWN, buff=0.65).set_x(-3.3)
        bounded = VGroup(*[Dot([1.5 + 0.38 * k, 1.0 + 0.65 * (1 - 1 / k), 0], radius=0.06, color=BLUE)
                          for k in range(1, 11)])
        ceiling = Line([1.6, 1.8, 0], [5.8, 1.8, 0], color=ORANGE, stroke_width=3)
        growing = VGroup(*[Dot([1.5 + 0.38 * k, -2.0 + 0.15 * k, 0], radius=0.06, color=BLUE)
                          for k in range(1, 11)])
        arrow = Arrow(growing[-2].get_center(), [5.9, -0.15, 0], buff=0.08, color=BLUE)
        self.until_phrase("Թեորեմ երկու կետ մեկ")
        self.play(FadeIn(frame), FadeIn(body[0]), run_time=0.6)
        self.until_phrase("Եթե աճող հաջորդականությունը սահմանափակ է վերևից")
        self.play(FadeIn(r1a), FadeIn(gloss1), FadeIn(bounded), Create(ceiling), run_time=0.7)
        active = self.focus(r1a)
        self.play(Indicate(ceiling, color=ORANGE, scale_factor=1.0), run_time=0.6)
        self.until_phrase("ապա այն զուգամետ է")
        self.play(FadeIn(r1b), FadeIn(gloss2), run_time=0.6)
        self.focus(r1b, active)
        self.play(soft_wiggle(r1b[1]), run_time=1.2)
        self.until_phrase("Հակառակ դեպքում")
        self.play(FadeIn(r2a), FadeIn(gloss3), FadeIn(growing), run_time=0.8)
        self.focus(r2a, active)
        self.until_phrase("այն ձգտում է պլյուս անվերջության")
        self.play(FadeIn(r2b), FadeIn(gloss4), GrowArrow(arrow), run_time=0.8)
        self.focus(r2b, active)
        self.finish_beat()

    # beats 5-8: upper bounds sliding down to the sup a; the proof as an eps-game with n_0
    def sup_and_proof(self, head):
        self.beat("sup")
        y0, y1 = 0.8, 2.7
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.2], (1.0, 1.4, 1.8, 2.2, 2.6), digits=1,
                                        y_length=3.4, on_axis=True)
        pts = self.dots(ax, climb)
        name = self.panel(tex(r"x_n=2-\frac1n", 34, BLUE), 2.0)
        tag = self.panel(label("Օրինակ 2", 28, MUTED), 2.75)
        first = VGroup(tex("x_1=1", 32, BLUE), tex(r"x_2=\frac32", 32, BLUE),
                       tex(r"x_3=\frac53", 32, BLUE)).arrange(RIGHT, buff=0.8).move_to([0, -2.0, 0])
        self.until_phrase("Պատկերում իքս էն անդամը")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(tag), run_time=0.8)
        self.until_phrase("մեկ, երեք երկրորդ, հինգ երրորդ")
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.04),
                  LaggedStart(*[FadeIn(row) for row in first], lag_ratio=0.4), run_time=1.8)
        M = ValueTracker(2.45)
        ceiling = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(0, M.get_value()), ax.c2p(NMAX + 1, M.get_value()), color=INK, stroke_width=3,
                       dash_length=0.12),
            tex("M", 30, INK).next_to(ax.c2p(NMAX + 1, M.get_value()), RIGHT, buff=0.1)))
        self.until_phrase("Վերևից սահմանափակ նշանակում է")
        self.play(Create(ceiling), FadeOut(first), run_time=0.8)
        ub = self.panel(label("վերին եզր", 28, INK), 1.15)
        self.until_phrase("վերին եզր")
        self.play(FadeIn(ub), run_time=0.6)
        self.play(soft_wiggle(ub), run_time=1.2)
        others = VGroup(*[DashedLine(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=MUTED, stroke_width=2, dash_length=0.1)
                          for v in (2.6, 2.3, 2.15)])
        self.until_phrase("Վերին եզրերից ամենափոքրը")
        self.play(LaggedStart(*[Create(o) for o in others], lag_ratio=0.2), run_time=0.8)
        self.play(FadeOut(others), M.animate.set_value(2.0), run_time=1.4)
        sup_lab = self.panel(tex(r"\sup x_n=2", 34, ORANGE), 0.4)
        self.until_phrase("Այստեղ դա երկուսն է")
        self.play(FadeIn(sup_lab), run_time=0.6)
        toward = Arrow(ax.c2p(28, climb(28)), ax.c2p(39, 2), color=BLUE, buff=0.02, stroke_width=3)
        self.until_phrase("քանի որ հանվող մասը ձգտում է զրոյի")
        self.play(GrowArrow(toward), run_time=0.8)
        self.until_phrase("ընդհանուր դեպքում այն նշանակենք ա տառով")
        a_line = VGroup(Line(ax.c2p(0, 2), ax.c2p(NMAX + 1, 2), color=ORANGE, stroke_width=4),
                        tex("a", 32, ORANGE).next_to(ax.c2p(NMAX + 1, 2), RIGHT, buff=0.1))
        general = self.panel(tex(r"a=\sup x_n", 34, ORANGE), 0.4)
        self.play(FadeOut(ceiling), FadeOut(toward), FadeOut(sup_lab), FadeIn(general), Create(a_line), run_time=0.8)
        self.play(soft_wiggle(a_line[1]), run_time=1.2)
        self.finish_beat()

        # beat 6: any eps; a - eps is not an upper bound, so some x_{n_0} > a - eps
        self.beat("proof")
        self.play(FadeOut(ub), run_time=0.4)
        eps = ValueTracker(0.3)
        eb = always_redraw(lambda: self.band(ax, 2, eps.get_value()))
        er = always_redraw(lambda: self.panel(tex(rf"\varepsilon={dec(round(eps.get_value(), 2))}", 32, ORANGE), -0.4))
        self.until_phrase("Վերցնենք ցանկացած դրական էպսիլոն")
        pick = self.panel(ctex(r"\forall\varepsilon>0", 32), -0.4)
        any_gloss = label("ցանկացած", 22, MUTED).next_to(pick, DOWN, buff=0.15)
        self.play(FadeIn(pick), FadeIn(any_gloss), run_time=0.6)
        self.until_phrase("ա-ի շուրջ շերտը")
        arrows = VGroup(*[Arrow(ax.c2p(30, 2), ax.c2p(30, 2 + s * 0.3), color=ORANGE, buff=0,
                               max_tip_length_to_length_ratio=0.18, stroke_width=4) for s in (-1, 1)])
        arrow_names = VGroup(*[tex(r"\varepsilon", 28, ORANGE).next_to(a, LEFT, buff=0.08) for a in arrows])
        self.play(FadeIn(eb), FadeOut(pick), FadeOut(any_gloss), FadeIn(er),
                  *[GrowArrow(a) for a in arrows], FadeIn(arrow_names), run_time=0.8)
        low = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(0, 2 - eps.get_value()), ax.c2p(NMAX + 1, 2 - eps.get_value()), color=ORANGE,
                       stroke_width=3, dash_length=0.1),
            *([tex(r"a-\varepsilon", 28, ORANGE).next_to(ax.c2p(NMAX + 1, 2 - eps.get_value()), RIGHT, buff=0.1)]
              if abs(ax.c2p(0, 2)[1] - ax.c2p(0, 2 - eps.get_value())[1]) >= 0.5 else [])))
        self.until_phrase("Ա հանած էպսիլոնը վերին եզր չէ")
        self.play(Create(low), FadeOut(arrows), FadeOut(arrow_names), run_time=0.7)
        n0 = first_above(climb, 1.7)
        ring = Circle(radius=0.18, color=ORANGE, stroke_width=5).move_to(ax.c2p(n0, climb(n0)))
        nt = ValueTracker(n0)
        mk = always_redraw(lambda: self.n_marker(ax, nt.get_value(), y0, y1, label_n=False))
        n0_lab = always_redraw(lambda: tex("n_0", 30, BLUE).next_to(ax.c2p(nt.get_value(), y1), RIGHT, buff=0.08)
                               .shift(DOWN * 0.2))
        n_read = always_redraw(lambda: self.panel(tex(rf"n_0={int(round(nt.get_value()))}", 32,
            RED if 2 - climb(int(round(nt.get_value()))) >= round(eps.get_value(), 2) else BLUE), -1.1))
        exists = MathTex(r"\exists n_0:\quad", r"a-\varepsilon<x_{n_0}", font_size=36, color=INK)
        exists[0].set_color(BLUE)
        exists[1].set_color(ORANGE)
        exists.move_to([0, -2.0, 0])
        exists_gloss = label("գոյություն ունի", 22, MUTED).next_to(exists[0], DOWN, buff=0.2).align_to(exists[0], LEFT)
        self.until_phrase("Ուրեմն գոյություն ունի էն զրո համար")
        self.play(FadeIn(mk), FadeIn(n0_lab), FadeIn(n_read), FadeIn(exists[0]), FadeIn(exists_gloss), run_time=0.8)
        active = self.focus(exists[0])
        self.until_phrase("որի իքս էն զրո անդամը մեծ է")
        self.play(Create(ring), FadeIn(exists[1]), run_time=0.7)
        self.focus(exists[1], active)
        self.play(soft_wiggle(ring), run_time=1.2)
        self.finish_beat()

        # beat 7: increasing, so every later term is above a - eps; all <= a; so all in the band
        self.beat("monotone_step")
        view = always_redraw(lambda: self.dots(ax, climb, 2, eps.get_value(), int(round(nt.get_value())) - 1))
        chain = MathTex(r"n\ge n_0:\quad", r"a-\varepsilon<x_{n_0}", r"\le x_n", r"\le a", r"<a+\varepsilon",
                        font_size=36, color=INK)
        chain[0].set_color(BLUE)
        chain[1].set_color(ORANGE)
        chain[4].set_color(ORANGE)
        chain.move_to([0, -2.0, 0])
        self.until_phrase("Հաջորդականությունն աճող է")
        self.play(FadeOut(exists), FadeOut(exists_gloss), FadeOut(active), FadeOut(pts), FadeIn(view), FadeOut(ring),
                  FadeIn(VGroup(*chain[:3])), run_time=0.9)
        active = self.focus(VGroup(*chain[:3]))
        self.until_phrase("Եվ բոլորը փոքր են կամ հավասար ա-ից")
        self.play(FadeIn(chain[3]), Indicate(a_line, color=ORANGE, scale_factor=1.0), run_time=0.8)
        self.focus(chain[3], active)
        self.until_phrase("Ուրեմն իքս էն անդամը տարբերվում է ա-ից")
        self.play(FadeIn(chain[4]), Circumscribe(eb, color=ORANGE, buff=0.02), run_time=0.8)
        self.focus(VGroup(*chain[1:]), active)
        result = tex(r"\lim_{n\to\infty}x_n=a", 38, ORANGE).move_to([0, -2.9, 0])
        self.until_phrase("Սա հենց սահմանի սահմանումն է")
        self.play(FadeIn(result), FadeOut(active), run_time=0.8)
        self.finish_beat()

        # beat 8: a smaller eps: the old n_0 fails, a new one further right; the two ingredients
        self.beat("shrink")
        self.until_phrase("Փոքրացնենք էպսիլոնը")
        self.play(FadeOut(chain), FadeOut(result), eps.animate.set_value(0.1), run_time=1.5)
        self.until_phrase("Հին էն զրոն այլևս չի բավականացնում")
        halo = self.glow(view)
        self.play(FadeIn(halo), Circumscribe(n_read, color=RED, buff=0.1), run_time=0.8)
        self.play(soft_wiggle(halo), run_time=1.2)
        self.until_phrase("Նոր էն զրոն ավելի աջ է")
        self.play(FadeOut(halo), nt.animate.set_value(first_above(climb, 1.9)), run_time=2.0)
        rounds = VGroup(ctex(r"\varepsilon=0{,}3\ \Rightarrow\ n_0=4", 34),
                        ctex(r"\varepsilon=0{,}1\ \Rightarrow\ n_0=11", 34)).arrange(RIGHT, buff=1.0)
        rounds.move_to([0, -2.0, 0])
        self.until_phrase("պատկերում էպսիլոն")
        self.play(FadeIn(rounds[0]), run_time=0.6)
        self.until_phrase("իսկ մեկ տասնորդականի համար տասնմեկն է")
        self.play(FadeIn(rounds[1]), Circumscribe(n_read, color=BLUE, buff=0.1), run_time=0.7)
        self.until_phrase("Պետք եղավ երկու բան")
        two = VGroup(label("a-ն ամենափոքր վերին եզրն է", 26, ORANGE), label("հաջորդականությունն աճող է", 26, BLUE)
                     ).arrange(RIGHT, buff=0.8).move_to([0, -2.9, 0])
        self.play(FadeIn(two[0]), run_time=0.6)
        self.play(FadeIn(two[1]), run_time=0.6)
        self.play(soft_wiggle(two, scale_value=1.05), run_time=1.2)
        self.finish_beat()

    # beat 9: increasing and unbounded: any level is passed and stays passed: +inf
    def unbounded(self, head):
        self.beat("unbounded")

        def f(k):
            return math.sqrt(k)

        ax, deco, names = self.seq_axes(head, [0, 6.8, 1], (1, 2, 3, 4, 5, 6), y_length=3.6, on_axis=True)
        pts = self.dots(ax, f)
        name = self.panel(tex(r"x_n=\sqrt n", 34, BLUE), 2.1)
        tag = self.panel(label("Օրինակ 3", 28, MUTED), 2.75)
        self.until_phrase("Իսկ եթե աճող հաջորդականությունը վերևից սահմանափակ չէ")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(pts), run_time=0.8)
        level_line = VGroup(Line(ax.c2p(0, 3), ax.c2p(NMAX + 1, 3), color=ORANGE, stroke_width=4),
                            tex("M", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 3), RIGHT, buff=0.1))
        n0 = first_above(f, 3)
        ring = Circle(radius=0.18, color=ORANGE, stroke_width=5).move_to(ax.c2p(n0, f(n0)))
        self.until_phrase("ցանկացած թվի համար գոյություն ունի դրանից մեծ անդամ")
        self.play(Create(level_line), run_time=0.7)
        self.until_phrase("Օրինակ՝ իքս էն անդամը էն-ի քառակուսի արմատն է")
        self.play(FadeIn(name), FadeIn(tag), Create(ring), run_time=0.9)
        self.play(soft_wiggle(ring), run_time=1.2)
        mk = self.n_marker(ax, n0, 0, 6.8, label_n=False)
        judged = self.dots(ax, f, n=n0 - 1, above=3)
        rule = tex(r"n\ge n_0\ \Rightarrow\ x_n\ge x_{n_0}>M", 38).move_to([0, -2.0, 0])
        self.until_phrase("Աճելու շնորհիվ")
        self.play(FadeIn(mk), FadeOut(pts), FadeIn(judged), FadeOut(ring), run_time=0.9)
        self.play(FadeIn(rule), run_time=0.6)
        to_inf = tex(r"x_n\to+\infty", 36, INK).move_to([PANEL_X, 1.0, 0])
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(FadeIn(to_inf), run_time=0.6)
        up = Arrow(ax.c2p(30, f(30)), ax.c2p(39, f(39)), color=BLUE, buff=0.05, stroke_width=4)
        self.play(soft_wiggle(to_inf), GrowArrow(up), run_time=1.2)
        self.finish_beat()

    # beat 10: decreasing and bounded below: to the inf; enough to be monotone from some index on
    def decreasing(self, head):
        self.beat("decreasing")

        def f(k):
            return 1 + 1 / k

        # A schematic for the general statement: no numerical vertical scale or new example formula.
        ax, deco, names = self.seq_axes(head, [0.6, 2.2, 0.2], (),
                                        y_length=3.6, on_axis=True)
        pts = self.dots(ax, f)
        floor = VGroup(Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=4),
                       tex("a", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 1), RIGHT, buff=0.1))
        assumption = self.panel(VGroup(label("նվազող", 28, BLUE), label("ներքևից սահմանափակ", 24, BLUE))
                                .arrange(DOWN, buff=0.2), 2.0)
        conclusion = self.panel(tex(r"x_n\to a=\inf x_n", 32, ORANGE), 0.65)
        self.until_phrase("Նույն ձևով՝ ներքևից սահմանափակ նվազող")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(pts), FadeIn(assumption), run_time=1.0)
        self.until_phrase("ձգտում է իր ճշգրիտ ստորին եզրին")
        self.play(Create(floor), FadeIn(conclusion), run_time=0.8)
        self.play(soft_wiggle(floor[1]), run_time=1.2)
        # eventually monotone: an irregular start, then decreasing
        start = [1.3, 1.9, 1.15, 1.75, 1.5]

        def g(k):
            return start[k - 1] if k <= len(start) else 1 + 1.6 / k

        alt = self.dots(ax, g)
        self.until_phrase("Եվ քանի որ սահմանը կախված չէ առաջին մի քանի անդամներից")
        self.play(Transform(pts, alt), run_time=1.2)
        mk = self.n_marker(ax, len(start), 0.6, 2.2, label_n=False)
        tag = label("ինչ-որ համարից սկսած", 26, BLUE).move_to(ax.c2p(24, 2.0))
        self.until_phrase("բավական է, որ հաջորդականությունը մոնոտոն լինի")
        self.play(FadeIn(mk), FadeIn(tag), run_time=0.8)
        self.play(soft_wiggle(tag), run_time=1.2)
        self.finish_beat()

    # 5^n / n!: the recurrence, a numerical why, then c = c * 0 = 0, each on its own beat.
    def example(self, head):
        self.beat("example")

        def f(k):
            return 5 ** k / math.factorial(k)

        ax, deco, pts, name = self.example_axes(head, f, [0, 28, 5], (0, 5, 10, 15, 20, 25), r"x_n=\frac{5^n}{n!}",
                                                on_axis=True, number=4)
        self.panel(name, 2.1)
        self.until_phrase("Օրինակ՝ իքս էն անդամը կոտորակ է")
        self.play(Create(ax), FadeIn(deco), FadeIn(name),
                  LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.04), run_time=1.4)
        l1 = tex(r"x_{n+1}=\frac{5^{n+1}}{(n+1)!}", 36)
        l2 = tex(r"=\frac{5^n}{n!}\cdot\frac5{n+1}", 36)
        rec = tex(r"x_{n+1}=x_n\cdot\frac5{n+1}", 36)
        self.bottom_rows(VGroup(l1, l2).arrange(RIGHT, buff=0.2), rec)
        self.until_phrase("Հաջորդ անդամը ստացվում է")
        self.play(FadeIn(l1), run_time=0.7)
        self.until_phrase("նախորդը հինգ բաժանած էն գումարած մեկով")
        self.play(FadeIn(l2), run_time=0.7)
        self.until_phrase("բազմապատկելով")
        self.play(FadeIn(rec), run_time=0.7)
        less = self.panel(tex(r"n\ge5:\ \frac5{n+1}<1", 32, BLUE), 1.15)
        mk = self.n_marker(ax, 5, 0, 28, label_n=False)
        self.until_phrase("Էն-ը հինգից սկսած այդ արտադրիչը մեկից փոքր է")
        self.play(FadeIn(less), FadeIn(mk), run_time=0.8)
        self.play(soft_wiggle(less), run_time=1.2)
        self.until_phrase("ուրեմն հաջորդականությունն ի վերջո նվազող է")
        falling = VGroup(*[Arrow(ax.c2p(k, f(k)), ax.c2p(k + 1, f(k + 1)), buff=0.06, color=BLUE,
                                 max_tip_length_to_length_ratio=0.22, stroke_width=3) for k in range(5, 9)])
        self.play(Create(falling), run_time=0.8)
        zero_hl = Line(ax.c2p(0, 0), ax.c2p(NMAX + 1, 0), color=ORANGE, stroke_width=6)
        self.until_phrase("Բոլոր անդամները դրական են")
        self.play(Create(zero_hl), run_time=0.7)
        conv = self.panel(label("զուգամետ", 30, ORANGE), 0.3)
        self.until_phrase("հետևաբար այն զուգամետ է")
        self.play(FadeIn(conv), run_time=0.6)
        self.play(soft_wiggle(conv), run_time=1.2)
        self.finish_beat()

        self.beat("example_why")
        why = self.why_lines([r"x_{10}\approx2{,}69", r"x_{15}\approx0{,}02", r"x_{20}\approx0{,}00004"], top=1.5, size=28)
        for row in why:
            self.panel(row, row.get_y())
        self.until_phrase("Ինչո՞ւ սպասել զրոյի")
        self.play(FadeOut(l1), FadeOut(l2), FadeOut(less), FadeOut(conv), FadeOut(falling),
                  rec.animate.move_to([0, -2.0, 0]), run_time=0.7)
        self.until_phrase("Տասներորդ անդամը")
        self.play(FadeIn(why[0]), Circumscribe(pts[9], Circle, color=BLUE, buff=0.1), run_time=0.8)
        self.until_phrase("տասնհինգերորդը՝")
        self.play(FadeIn(why[1]), run_time=0.6)
        self.until_phrase("քսաներորդը՝")
        self.play(FadeIn(why[2]), run_time=0.6)
        self.until_phrase("Հայտարարի նոր արտադրիչը մեծանում է")
        self.play(Circumscribe(rec, color=BLUE, buff=0.1), run_time=1.0)
        self.until_phrase("Հիմա ապացուցենք")
        self.play(soft_wiggle(why, scale_value=1.05), run_time=1.2)
        self.finish_beat()

        self.beat("example_limit")
        c_lab = self.panel(tex(r"x_n\to c", 36), 1.3)
        shifted = self.panel(tex(r"x_{n+1}\to c", 32), 0.55)
        factor = self.panel(tex(r"\frac5{n+1}\to0", 32), -0.3)
        self.until_phrase("Նշանակենք սահմանը ցե")
        self.play(FadeOut(why), FadeIn(c_lab), run_time=0.6)
        self.until_phrase("Իքս էն գումարած մեկ անդամն էլ է ձգտում ցե-ի")
        self.play(FadeIn(shifted), run_time=0.7)
        self.until_phrase("իսկ հինգ բաժանած էն գումարած մեկը՝ զրոյի")
        self.play(FadeIn(factor), run_time=0.7)
        lim = MathTex(r"c", r"=", r"c\cdot0", r"=0", font_size=44, color=INK).move_to([0, -2.9, 0])
        lim[3].set_color(ORANGE)
        self.until_phrase("Անցնենք սահմանի")
        self.play(FadeIn(VGroup(*lim[:2])), Indicate(shifted, color=BLUE, scale_factor=1.0), run_time=0.7)
        self.until_phrase("ցե հավասար է ցե բազմապատկած զրո")
        self.play(FadeIn(lim[2]), Indicate(factor, color=BLUE, scale_factor=1.0), run_time=0.7)
        self.until_phrase("Ուրեմն այս օրինակի սահմանը զրո է")
        self.play(FadeIn(lim[3]), Indicate(zero_hl, color=ORANGE, scale_factor=1.0), run_time=0.8)
        self.play(soft_wiggle(lim[3]), run_time=1.2)
        self.finish_beat()

    # beats 13-16: e: the binomial expansion; increasing (brackets grow, one more term); below 3; e ~ 2,71828
    def e_proof(self, head):
        self.beat("e_intro")
        ax, deco, names = self.seq_axes(head, [1.8, 3.2, 0.2], (2.0, 2.4, 2.8), y_length=2.7, digits=1, on_axis=True)
        pts = self.dots(ax, bank)
        name = self.panel(tex(r"x_n=\left(1+\frac1n\right)^n", 34, BLUE), 1.8)
        tag = self.panel(label("Օրինակ 1", 28, MUTED), 2.75)
        self.until_phrase("Վերադառնանք մեր բանկին")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(tag), FadeIn(pts), run_time=1.0)
        goals = self.panel(VGroup(label("աճող ?", 28, INK), label("սահմանափակ ?", 28, INK)).arrange(DOWN, buff=0.25,
                                                                                    aligned_edge=LEFT), 0.8)
        self.until_phrase("Ցույց տանք աճն ու սահմանափակությունը")
        self.play(FadeIn(goals), run_time=0.7)
        first = MathTex(r"x_n=1+1", r"+\frac{1}{2!}", r"\left(1-\frac1n\right)", font_size=36, color=INK)
        last = MathTex(r"+\cdots+\frac{1}{n!}", r"\left(1-\frac1n\right)\cdots\left(1-\frac{n-1}{n}\right)",
                       font_size=36, color=INK)
        exp = self.bottom_rows(first, last).shift(UP * 0.45)
        qualifier = tex(r"n\ge3", 28, MUTED).next_to(exp, LEFT, buff=0.3)
        self.until_phrase("Նյուտոնի երկանդամի բանաձևով")
        self.play(FadeIn(qualifier), run_time=0.5)
        self.until_phrase("առաջին երկու գումարելիները մեկն են")
        self.play(FadeIn(first[0]), run_time=0.7)
        self.until_phrase("հաջորդը մեկ բաժանած երկու ֆակտորիալն է")
        self.play(FadeIn(first[1]), run_time=0.7)
        self.until_phrase("բազմապատկած մեկ հանած մեկ բաժանած էն-ով")
        self.play(FadeIn(first[2]), run_time=0.7)
        self.until_phrase("Մինչև վերջին գումարելին")
        self.play(FadeIn(last), run_time=0.8)
        self.finish_beat()

        self.beat("e_increasing")
        # Compare the same k-th summand in x_n and x_{n+1}. Following the moving last summand would be wrong:
        # its last factor is 1/n, which decreases. Here k and j stay fixed while n increases.
        fixed_label = label("ֆիքսված k", 24, MUTED).move_to([0, -0.7, 0])
        fixed = MathTex(r"2\le k\le n:\quad\frac1{k!}",
                        r"\left(1-\frac1n\right)\cdots\left(1-\frac{k-1}{n}\right)", font_size=34, color=INK)
        fixed.move_to([0, -1.35, 0])
        comparison = tex(r"0<1-\frac jn<1-\frac j{n+1}\quad(1\le j\le k-1)", 32, BLUE).move_to([0, -2.25, 0])
        self.until_phrase("Երբ էն-ը մեծանում է, փակագծերում գրված թվերը մեծանում են")
        self.play(FadeOut(exp), FadeOut(qualifier), FadeIn(fixed_label), FadeIn(fixed), FadeIn(comparison), run_time=0.8)
        exp = VGroup(fixed_label, fixed, comparison)
        self.play(Circumscribe(fixed[1], color=ORANGE, buff=0.06, stroke_width=3), run_time=1.0)
        self.play(soft_wiggle(fixed[1], scale_value=1.04), run_time=1.2)
        extra = MathTex(r"+\ \frac{1}{(n+1)!}\left(1-\frac1{n+1}\right)\cdots\left(1-\frac n{n+1}\right)>0",
                        font_size=32, color=BLUE)
        fit(extra, 12.2).move_to([0, -3.1, 0])
        if extra.height > 0.9:
            extra.scale_to_fit_height(0.9)
        self.until_phrase("և ավելանում է ևս մեկ դրական գումարելի")
        self.play(FadeIn(extra), run_time=0.7)
        tick1 = VGroup(label("աճող", 28, ORANGE), MathTex(r"\checkmark", font_size=32, color=ORANGE)
                       ).arrange(RIGHT, buff=0.15).move_to(goals[0], aligned_edge=LEFT)   # Arial may lack the glyph
        self.until_phrase("Ուրեմն հաջորդականությունը խիստ աճող է")
        initial = self.panel(tex(r"2<\frac94<\frac{64}{27}", 30, BLUE), -0.75)
        self.play(FadeOut(goals[0]), FadeIn(tick1), FadeIn(initial), run_time=0.6)
        self.play(soft_wiggle(tick1), run_time=1.2)
        self.finish_beat()

        self.beat("e_bounded")
        b1 = tex(r"x_n\le1+1+\frac1{2!}+\cdots+\frac1{n!}", 34)
        factors = tex(r"k!=1\cdot2\cdots k\ge2^{k-1}\quad(k\ge2)", 32, BLUE)
        b2 = tex(r"x_n\le1+1+\frac12+\cdots+\frac1{2^{n-1}}=3-\frac1{2^{n-1}}<3", 34)
        bounds = self.bottom_rows(b1, factors, b2).shift(UP * 0.1)
        self.until_phrase("Մյուս կողմից, փակագծերում գրված թվերը մեկից փոքր են")
        self.play(FadeOut(exp), FadeOut(extra), FadeOut(initial), run_time=0.5)
        self.until_phrase("դրանք մեկով փոխարինելիս գումարը չի փոքրանում")
        self.play(FadeIn(b1), run_time=0.8)
        active = self.focus(b1)
        self.until_phrase("Ֆակտորիալի մեջ առաջինից հետո բոլոր արտադրիչներն առնվազն երկու են")
        self.play(FadeIn(factors), run_time=0.8)
        self.focus(factors, active)
        self.until_phrase("Ստանում ենք երկրաչափական պրոգրեսիայի վերջավոր գումար")
        self.play(FadeIn(b2), run_time=0.8)
        self.focus(b2, active)
        three = VGroup(DashedLine(ax.c2p(0, 3), ax.c2p(NMAX + 1, 3), color=INK, stroke_width=3, dash_length=0.12),
                       tex("3", 30, INK).next_to(ax.c2p(NMAX + 1, 3), RIGHT, buff=0.1))
        self.until_phrase("որը երեքից փոքր է")
        self.play(Create(three), run_time=0.8)
        tick2 = VGroup(label("սահմանափակ", 28, ORANGE), MathTex(r"\checkmark", font_size=32, color=ORANGE)
                       ).arrange(RIGHT, buff=0.15).move_to(goals[1], aligned_edge=LEFT)
        self.until_phrase("Ուրեմն բոլոր անդամները երեքից փոքր են")
        self.play(FadeOut(goals[1]), FadeIn(tick2), FadeOut(active), run_time=0.6)
        self.play(soft_wiggle(tick2), run_time=1.2)
        self.finish_beat()

        self.beat("e_limit")
        conv = VGroup(MathTex(r"\Rightarrow", font_size=36, color=INK), label("զուգամետ", 28, ORANGE)).arrange(RIGHT, buff=0.15)
        self.panel(conv, -0.25)
        self.until_phrase("Աճող է և վերևից սահմանափակ")
        self.play(FadeIn(conv), run_time=0.7)
        e_big = MathTex(r"\lim_{n\to\infty}\left(1+\frac1n\right)^n=", r"e", font_size=40, color=INK)
        e_big[1].set_color(ORANGE)
        e_big.move_to([0, -1.7, 0])
        self.until_phrase("Դրա սահմանը նշանակում են լատինական է տառով")
        self.play(FadeOut(bounds), FadeIn(e_big), run_time=0.9)
        self.play(soft_wiggle(e_big[1]), run_time=1.2)
        e_val = MathTex(rf"e\approx{dec(math.e, 5)}", font_size=40, color=ORANGE).next_to(e_big, DOWN, buff=0.35)
        e_line = VGroup(DashedLine(ax.c2p(0, math.e), ax.c2p(NMAX + 1, math.e), color=ORANGE, stroke_width=3,
                                   dash_length=0.1),
                        tex("e", 30, ORANGE).next_to(ax.c2p(NMAX + 1, math.e), RIGHT, buff=0.1))
        self.until_phrase("Այդ թիվը մոտավորապես")
        self.play(FadeOut(name), FadeIn(e_val), Create(e_line), run_time=0.9)
        coin = VGroup(label("1 դրամ", 28, BLUE), tex(r"\longrightarrow", 32), label("e դրամից փոքր", 28, ORANGE)
                      ).arrange(RIGHT, buff=0.2).next_to(e_val, DOWN, buff=0.35)
        self.until_phrase("Ուրեմն մեր մեկ դրամը")
        self.play(FadeIn(coin), run_time=0.7)
        self.play(soft_wiggle(coin, scale_value=1.05), run_time=1.2)
        self.finish_beat()

    # The faster sums: prove their limit is e, then derive the error bound on a separate beat.
    def e_series(self, head):
        self.beat("e_series")
        ax = Axes(x_range=[0, 13, 1], y_range=[1.9, 2.8, 0.1], x_length=9.6, y_length=2.8, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.45).set_x(-1.0)
        ticks = VGroup(*[tex(str(n), 24, MUTED).next_to(ax.c2p(n, 1.9), DOWN, buff=0.12) for n in (1, 5, 10, 12)],
                       *[Line(ax.c2p(n, 1.9) + DOWN * 0.07, ax.c2p(n, 1.9) + UP * 0.07,
                              color=MUTED, stroke_width=2) for n in (1, 5, 10, 12)],
                       *[VGroup(tex(dec(v, 1), 24, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.15),
                                Line(ax.c2p(0, v) + LEFT * 0.07, ax.c2p(0, v) + RIGHT * 0.07,
                                     color=MUTED, stroke_width=2)) for v in (2.0, 2.4)])
        names = VGroup(tex("n", 28, MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.5),
                       tex(r"x_n,\ y_n", 28, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.12))
        e_line = VGroup(DashedLine(ax.c2p(0, math.e), ax.c2p(13, math.e), color=ORANGE, stroke_width=3, dash_length=0.1),
                        tex("e", 30, ORANGE).next_to(ax.c2p(13, math.e), RIGHT, buff=0.1))
        xs = VGroup(*[Dot(ax.c2p(k, bank(k)), radius=0.07, color=BLUE) for k in range(1, 13)])
        ys = VGroup(*[Dot(ax.c2p(k, taylor_e(k)), radius=0.07, color=ORANGE) for k in range(1, 13)])
        bank_name = self.panel(tex(r"x_n=\left(1+\frac1n\right)^n", 32, BLUE), 1.45)
        sum_name = self.panel(tex("y_n", 36, ORANGE), 0.65)
        tag = self.panel(label("Օրինակ 5", 28, MUTED), 2.75)
        formula = tex(r"y_n=1+1+\frac1{2!}+\cdots+\frac1{n!}", 38, ORANGE).move_to([0, -1.15, 0])
        self.until_phrase("Հաշվենք է-ն ավելի արագ")
        self.play(Create(ax), FadeIn(ticks), FadeIn(names), Create(e_line), FadeIn(xs), FadeIn(bank_name), FadeIn(tag), run_time=0.8)
        self.until_phrase("մեկ գումարած մեկ գումարած մեկ բաժանած երկու ֆակտորիալ")
        self.play(FadeIn(formula), FadeIn(sum_name),
                  LaggedStart(*[FadeIn(d) for d in ys], lag_ratio=0.12), run_time=1.4)
        converges = tex(r"y_n\uparrow,\quad y_n<3\ \Rightarrow\ y_n\to b", 36).move_to([0, -2.25, 0])
        self.until_phrase("Այս գումարներն աճող են և երեքից փոքր")
        self.play(FadeIn(converges), run_time=0.8)
        self.until_phrase("Ինչո՞ւ է այն է-ն")
        self.play(FadeOut(ax), FadeOut(ticks), FadeOut(names), FadeOut(e_line), FadeOut(xs), FadeOut(ys),
                  FadeOut(bank_name), FadeOut(sum_name), FadeOut(tag), formula.animate.move_to([0, 2.1, 0]),
                  converges.animate.move_to([0, 1.1, 0]), run_time=0.8)
        trunc = tex(r"n\ge m\ge2:\quad x_n\ge1+1+\cdots+\frac1{m!}"
                    r"\left(1-\frac1n\right)\cdots\left(1-\frac{m-1}{n}\right)", 32)
        fit(trunc, 12.2).move_to([0, 0, 0])
        fixed = tex(r"n\to\infty:\quad e\ge1+1+\frac1{2!}+\cdots+\frac1{m!}=y_m", 34).move_to([0, -1.0, 0])
        upper = tex(r"x_n\le y_n\ \Rightarrow\ e\le b", 36).move_to([0, -2.0, 0])
        lower = tex(r"e\ge y_m\ (\forall m)\ \Rightarrow\ e\ge b\ \Rightarrow\ b=e", 36, ORANGE).move_to([0, -3.0, 0])
        self.until_phrase("բանկի բացվածքի ֆիքսված քանակով գումարելիներում")
        self.play(FadeIn(trunc), run_time=0.7)
        active = self.focus(trunc)
        self.until_phrase("փակագծերը ձգտում են մեկի")
        self.play(FadeIn(fixed), run_time=0.7)
        self.focus(fixed, active)
        self.until_phrase("Բանկի անդամները գումարներից մեծ չեն")
        self.play(FadeIn(upper), run_time=0.7)
        self.focus(upper, active)
        self.until_phrase("բանկի սահմանը փոքր չէ ցանկացած ֆիքսված մասնակի գումարից")
        self.play(FadeIn(lower), run_time=0.7)
        self.focus(lower, active)
        self.until_phrase("ուրեմն սահմանները հավասար են")
        self.play(Circumscribe(lower, color=ORANGE, buff=0.1), run_time=1.0)
        self.finish_beat()

        self.beat("series_error")
        remainder = tex(r"0<e-y_n=\frac1{n!}\left(\frac1{n+1}+\frac1{(n+1)(n+2)}+\cdots\right)", 36, ORANGE)
        estimate = tex(r"e-y_n<\frac1{n!}\left(\frac1{n+1}+\frac1{(n+1)^2}+\cdots\right)", 36, ORANGE)
        result = tex(r"=\frac1{n!}\cdot\frac{1/(n+1)}{1-1/(n+1)}=\frac1{n!\,n}", 36, ORANGE)
        calculation = fit(VGroup(remainder, estimate, result).arrange(DOWN, buff=0.4, aligned_edge=LEFT), 12.2)
        if calculation.height > 3.4:
            calculation.scale_to_fit_height(3.4)
        calculation.move_to([0, 0.35, 0])
        self.until_phrase("Մնացորդում դուրս բերենք մեկ բաժանած էն ֆակտորիալը")
        self.play(FadeOut(formula), FadeOut(converges), FadeOut(trunc), FadeOut(fixed), FadeOut(upper), FadeOut(lower), FadeOut(active),
                  FadeIn(remainder), run_time=0.8)
        self.until_phrase("հայտարարի արտադրիչները փոքրացնենք մինչև էն գումարած մեկ")
        self.play(FadeIn(estimate), run_time=0.8)
        active = self.focus(estimate)
        self.until_phrase("Երկրաչափական շարքը տալիս է սխալանքի վերին եզր")
        self.play(FadeIn(result), run_time=0.8)
        self.focus(result, active)
        err_y = tex(r"0<e-y_{10}<\frac1{10!\cdot10}<3\cdot10^{-8}", 34, ORANGE).move_to([0, -2.15, 0])
        err_x = tex(rf"e-x_{{10}}\approx{dec(math.e - bank(10), 2)}", 34, BLUE).move_to([0, -3.0, 0])
        self.until_phrase("Տասի դեպքում")
        self.play(FadeIn(err_y), run_time=0.8)
        self.until_phrase("իսկ բանկի բանաձևի սխալանքը՝")
        self.play(FadeIn(err_x), FadeOut(active), run_time=0.8)
        self.play(soft_wiggle(err_x), run_time=1.2)
        self.finish_beat()

    # beat 18: the takeaway card
    def closing_card(self, head):
        self.beat("closing")
        r1 = VGroup(label("աճող և վերևից սահմանափակ", 30, BLUE), MathTex(r"\Rightarrow", font_size=36, color=INK),
                    label("զուգամետ,", 30, ORANGE), MathTex(r"\lim x_n=\sup x_n", font_size=36, color=ORANGE)
                    ).arrange(RIGHT, buff=0.2)
        r2 = MathTex(r"e", r"=\lim_{n\to\infty}\left(1+\frac1n\right)^n", r"=1+1+\frac1{2!}+\frac1{3!}+\dots",
                     rf"\approx{dec(math.e, 5)}", font_size=36, color=ORANGE)
        r2[1].set_color(BLUE)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(r1, r2, src).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.9)
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        self.until_phrase("Աճող և վերևից սահմանափակ հաջորդականությունը")
        self.play(FadeIn(r1[0]), run_time=0.6)
        self.until_phrase("զուգամետ է")
        self.play(FadeIn(VGroup(r1[1], r1[2])), run_time=0.6)
        self.until_phrase("իր ճշգրիտ վերին եզրին")
        self.play(FadeIn(r1[3]), Circumscribe(r1[3], color=ORANGE, buff=0.1), run_time=0.8)
        self.until_phrase("Այդ թեորեմով ստացանք է թիվը")
        self.play(FadeIn(r2), run_time=0.8)
        self.play(soft_wiggle(r2, scale_value=1.03), run_time=1.2)
        self.finish_beat()
        self.wait(3.0)
