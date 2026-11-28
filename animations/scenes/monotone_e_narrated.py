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
Video length follows the narration (6:00). Render time, measured 2026-11-28 on one core: 5.8 min at -ql, 8-15 min
at 1080p30 (14.4 MB). --strict lists only the ValueTracker and "options not used" notices (see sequence_limit_narrated.py).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, FadeIn, FadeOut, GrowArrow,
    Indicate, LaggedStart, Line, MathTex, Rectangle, RoundedRectangle, SurroundingRectangle, Transform,
    ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import NMAX, PANEL_X, SequenceLimitNarrated, ctex, dec  # noqa: E402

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

    def construct(self):
        head = title("Մոնոտոն հաջորդականություններ և e թիվը")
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
        self.play(FadeIn(coin), run_time=0.8)
        rate = label("տարեկան 100 %", 30, INK).next_to(coin, RIGHT, buff=0.5)
        self.until_phrase("տարեկան հարյուր տոկոսով")
        self.play(FadeIn(rate), run_time=0.6)
        once = MathTex(r"n=1:\quad 1\cdot(1+1)=2", font_size=40, color=INK).move_to([0, 0.4, 0])
        self.until_phrase("Եթե տոկոսը գումարվի տարին մեկ անգամ")
        self.play(FadeIn(once), run_time=0.7)
        # the year split into n parts: n = 4 shown, each part multiplies by (1 + 1/n)
        year = VGroup(*[Rectangle(width=2.4, height=0.45, stroke_color=MUTED, stroke_width=2) for _ in range(4)]
                      ).arrange(RIGHT, buff=0).move_to([0, -0.8, 0])
        marks = VGroup(*[MathTex(r"\times\left(1+\tfrac14\right)", font_size=28, color=BLUE).next_to(p, DOWN, buff=0.15)
                         for p in year])
        self.until_phrase("Իսկ եթե տարին բաժանենք էն հավասար մասի")
        self.play(FadeOut(once), Create(year), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.4), run_time=1.6)
        formula = MathTex(r"\left(1+\frac1n\right)^n", font_size=60, color=BLUE).move_to([0, -2.6, 0])
        self.until_phrase("կունենանք մեկ գումարած մեկ բաժանած էն թվի էներորդ աստիճանը")
        self.play(FadeIn(formula), run_time=0.8)
        self.play(Wiggle(formula, scale_value=1.3), run_time=1.0)
        ask = MathTex(r"n\to\infty\ \ ?", font_size=44, color=INK).next_to(formula, RIGHT, buff=0.6)
        self.until_phrase("Որքա՞ն կլինի այն")
        self.play(FadeIn(ask), run_time=0.6)
        self.finish_beat()

    # beat 2: monthly 2,61, daily 2,71; it grows but never passes 3
    def values(self, head):
        self.beat("values")
        ax, deco, names = self.seq_axes(head, [1.8, 3.2, 0.2], (2.0, 2.2, 2.4, 2.6, 2.8, 3.0), digits=1)
        pts = self.dots(ax, bank)
        name = tex(r"x_n=\left(1+\frac1n\right)^n", 34, BLUE).move_to([PANEL_X, 1.7, 0])   # below the "3" label
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name),
                  LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.05), run_time=2.0)
        rows = [(12, "Ամսական գումարելիս"), (365, "ամեն օր")]
        table = VGroup()
        for i, (n, phrase) in enumerate(rows):
            row = MathTex(rf"n={n}:\ \ {dec(bank(n), 3)}", font_size=34, color=INK).move_to([PANEL_X, 0.8 - 0.7 * i, 0])
            self.until_phrase(phrase)
            self.play(FadeIn(row), run_time=0.6)
            self.play(Indicate(row, color=ORANGE, scale_factor=1.3), run_time=0.8)
            table.add(row)
        self.until_phrase("Գումարն աճում է")
        self.play(Indicate(pts, color=BLUE, scale_factor=1.2), run_time=1.0)
        three = VGroup(DashedLine(ax.c2p(0, 3), ax.c2p(NMAX + 1, 3), color=RED, stroke_width=3, dash_length=0.12),
                       tex("3", 30, RED).next_to(ax.c2p(NMAX + 1, 3), RIGHT, buff=0.1))
        self.until_phrase("բայց կարծես երբեք չի անցնում երեքը")
        self.play(Create(three), run_time=0.8)
        self.play(Wiggle(three[1], scale_value=1.8), run_time=0.9)
        self.until_phrase("Պատասխանը մոնոտոն հաջորդականությունների թեորեմն է")
        self.play(Circumscribe(name, color=BLUE, buff=0.12, stroke_width=4), run_time=1.0)
        self.finish_beat()

    def mini_axes(self, center, f, n_max=10, y_range=(0, 1.2)):
        ax = Axes(x_range=[0, n_max + 1, 1], y_range=[y_range[0], y_range[1], 0.5], x_length=5.4, y_length=3.0,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to(center)
        pts = VGroup(*[Dot(ax.c2p(k, f(k)), radius=0.06, color=BLUE) for k in range(1, n_max + 1)])
        steps = VGroup(*[Arrow(ax.c2p(k, f(k)), ax.c2p(k + 1, f(k + 1)), buff=0.08, color=ORANGE, stroke_width=3,
                               max_tip_length_to_length_ratio=0.3) for k in range(1, 5)])
        return ax, pts, steps

    # beat 3: increasing, strictly increasing, decreasing; monotone
    def definitions(self, head):
        self.beat("definitions")
        ax1, p1, s1 = self.mini_axes([-3.4, 0.6, 0], lambda k: 1 - 0.85 / k)
        ax2, p2, s2 = self.mini_axes([3.4, 0.6, 0], lambda k: 0.15 + 0.85 / k)
        d1 = MathTex(r"x_{n+1}", r"\ge", r"x_n", font_size=40, color=INK).next_to(ax1, DOWN, buff=0.4)
        d2 = MathTex(r"x_{n+1}\le x_n", font_size=40, color=INK).next_to(ax2, DOWN, buff=0.4)
        self.until_phrase("Հաջորդականությունը կոչվում է աճող")
        self.play(Create(ax1), FadeIn(p1), run_time=0.9)
        self.play(LaggedStart(*[GrowArrow(s) for s in s1], lag_ratio=0.3), FadeIn(d1),
                  FadeIn(label("աճող", 30, BLUE).next_to(ax1, UP, buff=0.2)), run_time=1.4)
        self.until_phrase("Եթե միշտ մեծ է")
        strict = MathTex(r">", font_size=40, color=ORANGE).move_to(d1[1])
        strict_lab = label("խիստ աճող", 26, ORANGE).next_to(d1, DOWN, buff=0.2)
        self.play(Transform(d1[1], strict), FadeIn(strict_lab), run_time=0.8)
        self.play(Wiggle(d1[1], scale_value=1.8), run_time=0.9)
        self.until_phrase("Նույն ձևով սահմանվում են նվազող")
        self.play(Create(ax2), FadeIn(p2), run_time=0.9)
        self.play(LaggedStart(*[GrowArrow(s) for s in s2], lag_ratio=0.3), FadeIn(d2),
                  FadeIn(label("նվազող", 30, BLUE).next_to(ax2, UP, buff=0.2)), run_time=1.4)
        self.until_phrase("Աճող կամ նվազող հաջորդականությունը կոչվում է մոնոտոն")
        mono = label("մոնոտոն", 40, ORANGE).move_to([0, -2.9, 0])
        self.play(FadeIn(mono), run_time=0.6)
        self.play(Wiggle(mono, scale_value=1.4), run_time=1.0)
        self.finish_beat()

    # beat 4: the theorem
    def theorem(self, head):
        self.beat("theorem")
        r1a = label("աճող և վերևից սահմանափակ", 32, INK)
        r1b = VGroup(MathTex(r"\Rightarrow", font_size=40, color=INK), label("զուգամետ", 32, ORANGE)).arrange(RIGHT, buff=0.2)
        r2a = label("աճող և վերևից անսահմանափակ", 32, INK)
        r2b = MathTex(r"\Rightarrow\ \ x_n\to+\infty", font_size=40, color=RED)
        row1 = VGroup(r1a, r1b).arrange(RIGHT, buff=0.3)
        row2 = VGroup(r2a, r2b).arrange(RIGHT, buff=0.3)
        body = VGroup(label("Թեորեմ 2.1", 30, ORANGE), row1, row2).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.9)
        self.play(FadeIn(frame), FadeIn(body[0]), run_time=0.6)
        self.until_phrase("Եթե աճող հաջորդականությունը սահմանափակ է վերևից")
        self.play(FadeIn(r1a), run_time=0.7)
        self.until_phrase("ապա այն զուգամետ է")
        self.play(FadeIn(r1b), run_time=0.6)
        self.play(Wiggle(r1b[1], scale_value=1.4), run_time=0.9)
        self.until_phrase("Հակառակ դեպքում")
        self.play(FadeIn(row2), run_time=0.8)
        self.finish_beat()

    # beats 5-8: upper bounds sliding down to the sup a; the proof as an eps-game with n_0
    def sup_and_proof(self, head):
        self.beat("sup")
        y0, y1 = 0.8, 2.7
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.2], (1.0, 1.4, 1.8, 2.2, 2.6), digits=1)
        pts = self.dots(ax, climb)
        name = tex(r"x_n=2-\frac1n", 34, BLUE).move_to([PANEL_X, 2.2, 0])
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(pts), run_time=1.2)
        M = ValueTracker(2.45)
        ceiling = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(0, M.get_value()), ax.c2p(NMAX + 1, M.get_value()), color=INK, stroke_width=3,
                       dash_length=0.12),
            tex("M", 30, INK).next_to(ax.c2p(NMAX + 1, M.get_value()), RIGHT, buff=0.1)))
        above = always_redraw(lambda: VGroup(*[Circle(radius=0.15, color=RED, stroke_width=4).move_to(ax.c2p(k, climb(k)))
                                               for k in range(1, NMAX + 1) if climb(k) > M.get_value()]))
        self.until_phrase("Վերևից սահմանափակ նշանակում է")
        self.play(Create(ceiling), FadeIn(above), run_time=0.8)
        ub = label("վերին եզր", 28, INK).move_to([PANEL_X, 1.3, 0])
        self.until_phrase("Այդպիսի թիվը կոչվում է վերին եզր")
        self.play(FadeIn(ub), run_time=0.6)
        self.play(Wiggle(ub, scale_value=1.4), run_time=0.8)
        others = VGroup(*[DashedLine(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=MUTED, stroke_width=2, dash_length=0.1)
                          for v in (2.6, 2.3, 2.15)])
        self.until_phrase("Վերին եզրերը շատ են")
        self.play(LaggedStart(*[Create(o) for o in others], lag_ratio=0.3), run_time=1.0)
        self.until_phrase("Դրանցից ամենափոքրը")
        self.play(FadeOut(others), M.animate.set_value(1.9), run_time=2.2)   # too low: some terms poke above (red)
        self.wait(0.4)
        self.play(M.animate.set_value(2.0), run_time=0.8)                    # the lowest ceiling: the sup
        sup_lab = MathTex(r"a=\sup x_n", font_size=34, color=ORANGE).move_to([PANEL_X, 0.55, 0])
        self.until_phrase("Իրական թվերի լրիվության շնորհիվ")
        self.play(FadeIn(sup_lab), run_time=0.6)
        self.until_phrase("Նշանակենք այն ա տառով")
        a_line = VGroup(Line(ax.c2p(0, 2), ax.c2p(NMAX + 1, 2), color=ORANGE, stroke_width=4),
                        tex("a", 32, ORANGE).next_to(ax.c2p(NMAX + 1, 2), RIGHT, buff=0.1))
        self.play(FadeOut(ceiling), FadeOut(above), Create(a_line), run_time=0.8)
        self.play(Wiggle(a_line[1], scale_value=1.8), run_time=0.9)
        self.finish_beat()

        # beat 6: any eps; a - eps is not an upper bound, so some x_{n_0} > a - eps
        self.beat("proof")
        eps = ValueTracker(0.3)
        eb = always_redraw(lambda: self.band(ax, 2, eps.get_value()))
        er = always_redraw(lambda: tex(rf"\varepsilon={dec(eps.get_value())}", 34, ORANGE).move_to([PANEL_X, -0.2, 0]))
        self.until_phrase("Վերցնենք ցանկացած դրական էպսիլոն")
        self.play(FadeIn(eb), FadeIn(er), run_time=0.8)
        low = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(0, 2 - eps.get_value()), ax.c2p(NMAX + 1, 2 - eps.get_value()), color=RED,
                       stroke_width=3, dash_length=0.1),
            tex(r"a-\varepsilon", 28, RED).next_to(ax.c2p(NMAX + 1, 2 - eps.get_value()), RIGHT, buff=0.1)))
        self.until_phrase("Ա հանած էպսիլոնն արդեն վերին եզր չէ")
        self.play(Create(low), run_time=0.7)
        n0 = first_above(climb, 1.7)
        ring = Circle(radius=0.18, color=ORANGE, stroke_width=5).move_to(ax.c2p(n0, climb(n0)))
        self.until_phrase("Ուրեմն կա մի անդամ")
        self.play(Create(ring), run_time=0.7)
        self.play(Wiggle(ring, scale_value=1.4), run_time=0.8)
        nt = ValueTracker(n0)
        mk = always_redraw(lambda: self.n_marker(ax, nt.get_value(), y0, y1, label_n=False))
        n0_lab = always_redraw(lambda: tex("n_0", 30, BLUE).next_to(ax.c2p(nt.get_value(), y1), RIGHT, buff=0.08)
                               .shift(DOWN * 0.2))
        self.until_phrase("Նրա համարը նշանակենք էն զրո")
        self.play(FadeIn(mk), FadeIn(n0_lab), run_time=0.8)
        self.finish_beat()

        # beat 7: increasing, so every later term is above a - eps; all <= a; so all in the band
        self.beat("monotone_step")
        view = always_redraw(lambda: self.dots(ax, climb, 2, eps.get_value(), int(round(nt.get_value())) - 1))
        self.until_phrase("Հաջորդականությունն աճող է")
        self.play(FadeOut(pts), FadeIn(view), FadeOut(ring), run_time=0.9)
        self.until_phrase("Եվ բոլորը փոքր են կամ հավասար ա-ից")
        self.play(Indicate(a_line, color=ORANGE, scale_factor=1.05), run_time=1.0)
        self.until_phrase("Ուրեմն բոլորը շերտի մեջ են")
        halo = self.glow(view, color=ORANGE)
        self.play(FadeIn(halo), run_time=0.6)
        self.play(FadeOut(halo), run_time=0.6)
        chain = MathTex(r"n\ge n_0\ \Rightarrow\ a-", r"\varepsilon", r"<x_{n_0}\le x_n\le a<a+", r"\varepsilon",
                        font_size=38, color=INK)
        chain[1].set_color(ORANGE)
        chain[3].set_color(ORANGE)
        chain.next_to(ax, DOWN, buff=0.55).set_x(-0.6)
        self.until_phrase("Սա հենց սահմանի սահմանումն է")
        self.play(FadeIn(chain), run_time=0.8)
        self.play(Circumscribe(chain, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

        # beat 8: a smaller eps: the old n_0 fails, a new one further right; the two ingredients
        self.beat("shrink")
        self.play(FadeOut(chain), eps.animate.set_value(0.1), run_time=1.5)
        self.until_phrase("Նոր էն զրոն ավելի աջ է")
        self.play(nt.animate.set_value(first_above(climb, 1.9)), run_time=2.0)
        self.until_phrase("Ապացույցը հենվում է երկու բանի վրա")
        two = VGroup(label("a-ն ամենափոքր վերին եզրն է", 26, ORANGE), label("հաջորդականությունն աճող է", 26, BLUE)
                     ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.play(FadeIn(two[0]), run_time=0.6)
        self.play(FadeIn(two[1]), run_time=0.6)
        self.play(Wiggle(two, scale_value=1.15), run_time=0.9)
        self.finish_beat()

    # beat 9: increasing and unbounded: any level is passed and stays passed: +inf
    def unbounded(self, head):
        self.beat("unbounded")

        def f(k):
            return math.sqrt(k)

        ax, deco, names = self.seq_axes(head, [0, 6.8, 1], (1, 2, 3, 4, 5, 6))
        pts = self.dots(ax, f)
        name = tex(r"x_n=\sqrt n", 34, BLUE).move_to([PANEL_X, 2.2, 0])
        self.until_phrase("Իսկ եթե աճող հաջորդականությունը վերևից սահմանափակ չէ")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(pts), run_time=1.2)
        e_line = VGroup(Line(ax.c2p(0, 3), ax.c2p(NMAX + 1, 3), color=ORANGE, stroke_width=4),
                        tex("E", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 3), RIGHT, buff=0.1))
        n0 = first_above(f, 3)
        ring = Circle(radius=0.18, color=ORANGE, stroke_width=5).move_to(ax.c2p(n0, f(n0)))
        self.until_phrase("ցանկացած թվի համար կգտնվի դրանից մեծ անդամ")
        self.play(Create(e_line), run_time=0.7)
        self.play(Create(ring), run_time=0.6)
        self.play(Wiggle(ring, scale_value=1.4), run_time=0.8)
        mk = self.n_marker(ax, n0, 0, 6.8, label_n=False)
        judged = self.dots(ax, f, n=n0 - 1, above=3)
        self.until_phrase("Աճելու շնորհիվ")
        self.play(FadeIn(mk), FadeOut(pts), FadeIn(judged), FadeOut(ring), run_time=0.9)
        to_inf = tex(r"x_n\to+\infty", 36, INK).move_to([PANEL_X, 1.0, 0])
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(FadeIn(to_inf), run_time=0.6)
        self.play(Wiggle(to_inf, scale_value=1.4), run_time=0.9)
        self.finish_beat()

    # beat 10: decreasing and bounded below: to the inf; enough to be monotone from some index on
    def decreasing(self, head):
        self.beat("decreasing")

        def f(k):
            return 1 + 1 / k

        ax, deco, names = self.seq_axes(head, [0.6, 2.2, 0.2], (0.8, 1.0, 1.2, 1.6, 2.0), digits=1)
        pts = self.dots(ax, f)
        floor = VGroup(Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=4),
                       MathTex(r"\inf x_n", font_size=30, color=ORANGE).next_to(ax.c2p(NMAX + 1, 1), RIGHT, buff=0.1))
        self.until_phrase("Նույն ձևով՝ ներքևից սահմանափակ նվազող")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(pts), run_time=1.2)
        self.until_phrase("ձգտում է իր ճշգրիտ ստորին եզրին")
        self.play(Create(floor), run_time=0.8)
        self.play(Wiggle(floor[1], scale_value=1.6), run_time=0.9)
        # eventually monotone: an irregular start, then decreasing
        start = [1.3, 1.9, 1.15, 1.75, 1.5]

        def g(k):
            return start[k - 1] if k <= len(start) else 1 + 1.6 / k

        alt = self.dots(ax, g)
        self.until_phrase("Եվ քանի որ սահմանը կախված չէ առաջին մի քանի անդամներից")
        self.play(Transform(pts, alt), run_time=1.2)
        mk = self.n_marker(ax, len(start), 0.6, 2.2, label_n=False)
        tag = label("ինչ-որ համարից սկսած", 26, BLUE).move_to(ax.c2p(22, 2.0))
        self.until_phrase("բավական է, որ հաջորդականությունը մոնոտոն լինի")
        self.play(FadeIn(mk), FadeIn(tag), run_time=0.8)
        self.play(Wiggle(tag, scale_value=1.3), run_time=0.9)
        self.finish_beat()

    # beats 11-12: 5^n / n!: rises, then falls from n = 5 on; positive; limit c = c * 0 = 0
    def example(self, head):
        self.beat("example")

        def f(k):
            return 5 ** k / math.factorial(k)

        ax, deco, names = self.seq_axes(head, [0, 28, 5], (5, 10, 15, 20, 25), y_length=3.6)
        pts = self.dots(ax, f)
        name = tex(r"x_n=\frac{5^n}{n!}", 34, BLUE).move_to([PANEL_X, 2.2, 0])
        self.until_phrase("Օրինակ՝ հինգի էներորդ աստիճանը")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name),
                  LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.05), run_time=2.0)
        ups = VGroup(*[Arrow(ax.c2p(k, f(k)), ax.c2p(k + 1, f(k + 1)), buff=0.1, color=ORANGE, stroke_width=3,
                             max_tip_length_to_length_ratio=0.3) for k in range(1, 4)])
        self.until_phrase("Սկզբում անդամներն աճում են")
        self.play(LaggedStart(*[GrowArrow(u) for u in ups], lag_ratio=0.3), run_time=1.2)
        rec = MathTex(r"x_{n+1}=x_n\cdot\frac{5}{n+1}", font_size=40, color=INK).next_to(ax, DOWN, buff=0.5).set_x(-3.0)
        self.until_phrase("Բայց հաջորդ անդամը ստացվում է")
        self.play(FadeIn(rec), FadeOut(ups), run_time=0.8)
        less = MathTex(r"n\ge5:\ \ \frac{5}{n+1}<1", font_size=40, color=ORANGE).next_to(rec, RIGHT, buff=0.8)
        mk = self.n_marker(ax, 5, 0, 28, label_n=False)
        self.until_phrase("էն-ը հինգից սկսած այդ արտադրիչը մեկից փոքր է")
        self.play(FadeIn(less), FadeIn(mk), run_time=0.8)
        self.play(Wiggle(less, scale_value=1.3), run_time=0.9)
        down = self.dots(ax, f, n=4, a=0, eps=100)           # from n = 5 on: orange (the decreasing tail)
        self.until_phrase("Ուրեմն հաջորդականությունն ի վերջո նվազող է")
        self.play(FadeOut(pts), FadeIn(down), run_time=0.8)
        zero_hl = Line(ax.c2p(0, 0), ax.c2p(NMAX + 1, 0), color=ORANGE, stroke_width=6)
        self.until_phrase("իսկ բոլոր անդամները դրական են")
        self.play(Create(zero_hl), run_time=0.7)
        conv = label("զուգամետ", 30, ORANGE).move_to([PANEL_X, 1.0, 0])
        self.until_phrase("Հետևաբար, այն զուգամետ է")
        self.play(FadeIn(conv), run_time=0.6)
        self.play(Wiggle(conv, scale_value=1.4), run_time=0.9)
        self.finish_beat()

        self.beat("example_limit")
        c_lab = MathTex(r"x_n\to c", font_size=36, color=INK).move_to([PANEL_X, 0.2, 0])
        self.until_phrase("Նշանակենք այն ցե")
        self.play(FadeIn(c_lab), FadeOut(less), run_time=0.6)
        lim = MathTex(r"c=c\cdot0", font_size=44, color=INK).next_to(rec, RIGHT, buff=0.8)
        self.until_phrase("Այս հավասարության երկու կողմում անցնենք սահմանի")
        self.play(Indicate(rec, color=ORANGE, scale_factor=1.1), run_time=0.9)
        self.play(FadeIn(lim), run_time=0.7)
        res = MathTex(r"c=0", font_size=48, color=ORANGE).next_to(lim, RIGHT, buff=0.6)
        self.until_phrase("Ուրեմն ցե-ն զրո է")
        self.play(FadeIn(res), run_time=0.6)
        self.play(Wiggle(res, scale_value=1.5), Indicate(zero_hl, color=ORANGE), run_time=1.0)
        self.finish_beat()

    # beats 13-16: e: the binomial expansion; increasing (brackets grow, one more term); below 3; e ~ 2,71828
    def e_proof(self, head):
        self.beat("e_intro")
        ax, deco, names = self.seq_axes(head, [1.8, 3.2, 0.2], (2.0, 2.4, 2.8, 3.0), y_length=3.0, digits=1)
        pts = self.dots(ax, bank)
        name = tex(r"x_n=\left(1+\frac1n\right)^n", 34, BLUE).move_to([PANEL_X, 1.75, 0])   # below the "3" label
        self.until_phrase("Վերադառնանք մեր բանկին")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(pts), run_time=1.2)
        goals = VGroup(label("աճող ?", 28, INK), label("սահմանափակ ?", 28, INK)).arrange(DOWN, buff=0.25,
                                                                                    aligned_edge=LEFT).move_to([PANEL_X, 0.95, 0])
        self.until_phrase("Ցույց տանք, որ այս հաջորդականությունն աճող է")
        self.play(FadeIn(goals), run_time=0.7)
        exp = MathTex(r"x_n=1+1", r"+\frac{1}{2!}", r"\left(1-\frac1n\right)", r"+\dots+\frac{1}{k!}",
                      r"\left(1-\frac1n\right)\cdots\left(1-\frac{k-1}{n}\right)", r"+\dots+\frac{1}{n!}",
                      r"\left(1-\frac1n\right)\cdots\left(1-\frac{n-1}{n}\right)", font_size=32, color=INK)
        fit(exp.next_to(ax, DOWN, buff=0.5).set_x(0))
        self.until_phrase("Նյուտոնի երկանդամի բանաձևով")
        self.play(FadeIn(exp), run_time=1.0)
        self.finish_beat()

        self.beat("e_increasing")
        brackets = VGroup(exp[2], exp[4], exp[6])
        self.until_phrase("Երբ էն-ը մեծանում է, փակագծերում գրված թվերը մեծանում են")
        self.play(*[Circumscribe(b, color=ORANGE, buff=0.06, stroke_width=3) for b in brackets], run_time=1.2)
        self.play(Wiggle(brackets, scale_value=1.1), run_time=0.9)
        extra = MathTex(r"+\ \frac{1}{(n+1)!}(\dots)>0", font_size=32, color=ORANGE).next_to(exp, DOWN, buff=0.25)
        self.until_phrase("և ավելանում է ևս մեկ դրական գումարելի")
        self.play(FadeIn(extra), run_time=0.7)
        tick1 = VGroup(label("աճող", 28, ORANGE), MathTex(r"\checkmark", font_size=32, color=ORANGE)
                       ).arrange(RIGHT, buff=0.15).move_to(goals[0], aligned_edge=LEFT)   # Arial may lack the glyph
        self.until_phrase("Ուրեմն հաջորդականությունը խիստ աճող է")
        self.play(Transform(goals[0], tick1), run_time=0.6)
        self.play(Wiggle(goals[0], scale_value=1.3), run_time=0.8)
        self.finish_beat()

        self.beat("e_bounded")
        self.until_phrase("Մյուս կողմից, փակագծերում գրված թվերը մեկից փոքր են")
        b1 = MathTex(r"x_n<1+1+\frac{1}{2!}+\dots+\frac{1}{n!}", font_size=34, color=INK)
        b1.move_to(extra).align_to(exp, LEFT)
        self.play(FadeOut(extra), FadeIn(b1), run_time=0.8)
        b2 = MathTex(r"<1+1+\frac12+\frac1{2^2}+\dots+\frac1{2^{n-1}}<1+\frac{1}{1-1/2}=3", font_size=34, color=INK)
        b2.next_to(b1, RIGHT, buff=0.2)
        fit(VGroup(b1, b2))
        self.until_phrase("Հայտարարներում երկուսից մեծ արտադրիչները")
        self.play(FadeIn(b2), run_time=0.9)
        three = VGroup(DashedLine(ax.c2p(0, 3), ax.c2p(NMAX + 1, 3), color=RED, stroke_width=3, dash_length=0.12),
                       tex("3", 30, RED).next_to(ax.c2p(NMAX + 1, 3), RIGHT, buff=0.1))
        self.until_phrase("որի գումարը երեքից փոքր է")
        self.play(Create(three), run_time=0.8)
        tick2 = VGroup(label("սահմանափակ", 28, ORANGE), MathTex(r"\checkmark", font_size=32, color=ORANGE)
                       ).arrange(RIGHT, buff=0.15).move_to(goals[1], aligned_edge=LEFT)
        self.until_phrase("Ուրեմն բոլոր անդամները երեքից փոքր են")
        self.play(Transform(goals[1], tick2), run_time=0.6)
        self.play(Wiggle(goals[1], scale_value=1.3), run_time=0.8)
        self.finish_beat()

        self.beat("e_limit")
        conv = VGroup(MathTex(r"\Rightarrow", font_size=36, color=INK), label("զուգամետ", 28, ORANGE)).arrange(RIGHT, buff=0.15)
        conv.next_to(goals, DOWN, buff=0.2).align_to(goals, LEFT)   # stays above the x-axis label "n"
        self.until_phrase("Աճող է և վերևից սահմանափակ")
        self.play(FadeIn(conv), run_time=0.7)
        e_big = MathTex(r"\lim_{n\to\infty}\left(1+\frac1n\right)^n=", r"e", font_size=40, color=INK)
        e_big[1].set_color(ORANGE)
        e_big.move_to(VGroup(exp, b1, b2)).shift(UP * 0.1)
        self.until_phrase("Դրա սահմանը նշանակում են լատինական է տառով")
        self.play(FadeOut(exp), FadeOut(b1), FadeOut(b2), FadeIn(e_big), run_time=0.9)
        self.play(Wiggle(e_big[1], scale_value=1.8), run_time=0.9)
        e_val = MathTex(r"e\approx2{,}71828", font_size=40, color=ORANGE).next_to(e_big, RIGHT, buff=0.7)
        e_line = VGroup(DashedLine(ax.c2p(0, math.e), ax.c2p(NMAX + 1, math.e), color=ORANGE, stroke_width=3,
                                   dash_length=0.1),
                        tex("e", 30, ORANGE).next_to(ax.c2p(37, math.e), UP, buff=0.08))   # inside: the panel is right
        self.until_phrase("Այդ թիվը մոտավորապես")
        self.play(FadeIn(e_val), Create(e_line), run_time=0.9)
        coin = label("1 դրամ  →  e դրամից պակաս", 28, ORANGE).next_to(VGroup(e_big, e_val), DOWN, buff=0.4)
        self.until_phrase("Ուրեմն մեր մեկ դրամը")
        self.play(FadeIn(coin), run_time=0.7)
        self.play(Wiggle(coin, scale_value=1.15), run_time=0.9)
        self.finish_beat()

    # beat 17: the sums 1 + 1 + 1/2! + ... reach e far faster; errors at n = 10
    def e_series(self, head):
        self.beat("e_series")
        ax = Axes(x_range=[0, 13, 1], y_range=[1.9, 2.8, 0.1], x_length=9.6, y_length=4.0, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.45).set_x(-1.0)
        ticks = VGroup(*[tex(str(n), 24, MUTED).next_to(ax.c2p(n, 1.9), DOWN, buff=0.12) for n in (1, 5, 10, 12)],
                       *[tex(dec(v, 1), 24, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in (2.0, 2.4)])
        e_line = VGroup(DashedLine(ax.c2p(0, math.e), ax.c2p(13, math.e), color=ORANGE, stroke_width=3, dash_length=0.1),
                        tex("e", 30, ORANGE).next_to(ax.c2p(13, math.e), RIGHT, buff=0.1))
        xs = VGroup(*[Dot(ax.c2p(k, bank(k)), radius=0.07, color=BLUE) for k in range(1, 13)])
        ys = VGroup(*[Dot(ax.c2p(k, taylor_e(k)), radius=0.07, color=ORANGE) for k in range(1, 13)])
        leg = VGroup(MathTex(r"x_n=\left(1+\frac1n\right)^n", font_size=30, color=BLUE),
                     MathTex(r"y_n=1+1+\frac{1}{2!}+\dots+\frac{1}{n!}", font_size=30, color=ORANGE)
                     ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        fit(leg, 2.9).move_to([PANEL_X - 0.1, 0.8, 0])   # below the e line's label, inside the right margin
        self.play(Create(ax), FadeIn(ticks), Create(e_line), FadeIn(xs), FadeIn(leg[0]), run_time=1.2)
        self.until_phrase("Գիրքը ցույց է տալիս նաև")
        self.play(FadeIn(leg[1]), run_time=0.7)
        self.until_phrase("նույնպես ձգտում են այդ թվին, բայց շատ ավելի արագ")
        self.play(LaggedStart(*[FadeIn(d) for d in ys], lag_ratio=0.2), run_time=2.0)
        err_y = MathTex(r"e-y_{10}<\frac{1}{10!\cdot10}\approx2{,}8\cdot10^{-8}", font_size=34, color=ORANGE)
        err_x = MathTex(r"e-x_{10}\approx0{,}12", font_size=34, color=BLUE)
        errs = VGroup(err_y, err_x).arrange(RIGHT, buff=0.9).next_to(ax, DOWN, buff=0.5).set_x(-0.6)
        fit(errs)
        self.until_phrase("Էն հավասար տասի դեպքում սխալը")
        self.play(FadeIn(err_y), Circumscribe(ys[9], Circle, color=ORANGE, buff=0.1), run_time=1.0)
        gap = Line(ax.c2p(10, bank(10)), ax.c2p(10, math.e), color=BLUE, stroke_width=5)
        self.until_phrase("իսկ բանկի բանաձևը դեռ")
        self.play(FadeIn(err_x), Create(gap), run_time=0.9)
        self.play(Wiggle(VGroup(gap, err_x), scale_value=1.15), run_time=0.9)
        self.finish_beat()

    # beat 18: the takeaway card
    def closing_card(self, head):
        self.beat("closing")
        r1 = VGroup(label("աճող և վերևից սահմանափակ", 30), MathTex(r"\Rightarrow", font_size=36, color=INK),
                    label("զուգամետ,", 30, ORANGE), MathTex(r"\lim x_n=\sup x_n", font_size=36, color=ORANGE)
                    ).arrange(RIGHT, buff=0.2)
        r2 = MathTex(r"e=\lim_{n\to\infty}\left(1+\frac1n\right)^n=1+1+\frac1{2!}+\frac1{3!}+\dots\approx2{,}71828",
                     font_size=36, color=INK)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(r1, r2, src).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.9)
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        self.until_phrase("Աճող և վերևից սահմանափակ հաջորդականությունը զուգամետ է")
        self.play(FadeIn(r1), run_time=0.8)
        self.play(Circumscribe(r1, color=ORANGE, buff=0.1, stroke_width=3), run_time=1.0)
        self.until_phrase("Այդ թեորեմով ստացանք է թիվը")
        self.play(FadeIn(r2), run_time=0.8)
        self.play(Wiggle(r2, scale_value=1.1), run_time=1.0)
        self.finish_beat()
        self.wait(3.0)
