"""Narrated long video: properties of limits (Musoyan, part 1, 2.1.2 property 4 and 2.1.3-2.1.7). The hook: a sum of n
terms, each about 1/n and tending to 0, whose value tends to 1. Then: a convergent sequence is bounded (eps = 1, the
max and min of the first terms); infinitesimals and x_n -> a <=> x_n - a -> 0 (the plot slides down by a); the sum of
two infinitesimals (eps/2 bands, N_1, N_2, their max); bounded times infinitesimal (cos n jumping, then squeezed by
+-1/n); infinitely large and the reciprocal; the arithmetic theorem; the geometric series; the 0/0 and inf/inf
indeterminate forms (three outcomes); limits keep non-strict inequalities; the squeeze theorem and its proof; the
hook's sum squeezed between n/sqrt(n^2+n) and n/sqrt(n^2+1), so it tends to 1. Same building blocks and the owner's
feedback as SequenceLimitNarrated (DECISIONS #32, #33).

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/limit_arithmetic.hy.json \
        media/narration/limit_arithmetic/
    uv run python tools/soften_breaths.py media/narration/limit_arithmetic/
    uv run python tools/level_narration.py media/narration/limit_arithmetic/
    uv run python tools/render_check.py scenes/limit_arithmetic_narrated.py LimitArithmeticNarrated
    uv run python tools/render_check.py scenes/limit_arithmetic_narrated.py LimitArithmeticNarrated --quality f --strict
Video length follows the narration (6:00). Render time, measured 2026-11-28 on one core: 5.3 min at -ql, 9.7 min at
1080p30. --strict lists only manim's "Some options were not used" notice (sound track muxed).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Brace, Circle, Circumscribe, Create, Cross, DashedLine, DashedVMobject, Dot,
    DoubleArrow, FadeIn, FadeOut, GrowArrow, GrowFromCenter, Indicate, LaggedStart, Line, MathTex, RoundedRectangle,
    SurroundingRectangle, Transform, ValueTracker, VGroup, VMobject, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import NMAX, PANEL_X, SequenceLimitNarrated, ctex, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.1.2-2.1.7"


def hook_sum(n):
    """1/sqrt(n^2+1) + ... + 1/sqrt(n^2+n): n terms, each about 1/n."""
    return sum(1 / math.sqrt(n * n + k) for k in range(1, n + 1))


def hook_low(n):
    return n / math.sqrt(n * n + n)


def hook_high(n):
    return n / math.sqrt(n * n + 1)


class LimitArithmeticNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "limit_arithmetic"

    def construct(self):
        head = title("Սահմանների թվաբանություն և անհավասարություններ")
        self.add(head)
        steps = (self.hook, self.bounded, self.infinitesimal, self.sum_small, self.bounded_small, self.large,
                 self.arithmetic, self.geometric, self.zero_zero, self.inf_inf, self.inequality, self.squeeze,
                 self.back_and_answer, self.closing_card)
        for i, step in enumerate(steps):
            step(head)
            if i < len(steps) - 1:      # the card stays on the last frame
                self.fade_all(keep=[head])

    def poly(self, ax, f, color, n_max=NMAX, width=1.5, opacity=0.6):
        """Thin line through the dots of a sequence (to tell several sequences apart)."""
        path = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
        path.set_points_as_corners([ax.c2p(k, f(k)) for k in range(1, n_max + 1)])
        return path

    def coloured_dots(self, ax, f, color, radius=0.05):
        return VGroup(*[Dot(ax.c2p(k, f(k)), radius=radius, color=color) for k in range(1, NMAX + 1)])

    # beat 1: the sum of n terms, each about 1/n and tending to 0: what does it tend to?
    def hook(self, head):
        self.beat("hook")
        parts = [r"z_n=", r"\frac{1}{\sqrt{n^2+1}}", r"+", r"\frac{1}{\sqrt{n^2+2}}", r"+\dots+", r"\frac{1}{\sqrt{n^2+n}}"]
        z = MathTex(*parts, font_size=52, color=INK).move_to([0, 1.3, 0])
        for i in (1, 3, 5):
            z[i].set_color(BLUE)
        self.until_phrase("Դիտարկենք էն գումարելիից կազմված այս գումարը")
        self.play(FadeIn(z), run_time=1.0)
        approx = VGroup(*[MathTex(r"\approx\frac1n", font_size=32, color=ORANGE).next_to(z[i], DOWN, buff=0.3)
                          for i in (1, 3, 5)])
        self.until_phrase("Յուրաքանչյուր գումարելի մոտավորապես մեկ բաժանած էն է")
        self.play(LaggedStart(*[FadeIn(a) for a in approx], lag_ratio=0.3), run_time=1.2)
        self.play(Wiggle(approx, scale_value=1.2), run_time=0.9)
        brace = Brace(VGroup(*z[1:]), DOWN, buff=1.0, color=INK)
        count = VGroup(MathTex("n", font_size=34, color=INK), label("գումարելի", 28, INK)).arrange(RIGHT, buff=0.15)
        count.next_to(brace, DOWN, buff=0.15)
        self.until_phrase("Բայց գումարելիների թիվն էլ աճում է")
        self.play(GrowFromCenter(brace), FadeIn(count), run_time=0.9)
        ask = MathTex(r"z_n\to\ ?", font_size=48, color=INK).move_to([0, -2.6, 0])
        self.until_phrase("Ինչի՞ է ձգտում գումարը")
        self.play(FadeIn(ask), run_time=0.7)
        self.play(Wiggle(ask, scale_value=1.4), run_time=1.0)
        self.finish_beat()

    # beat 2: convergent => bounded: eps = 1, then the max and min of the first terms
    def bounded(self, head):
        self.beat("bounded")

        def f(k):
            return 1 + 2.6 * (-1) ** k / k

        y0, y1 = -2.0, 2.7
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.5], (-1.5, -1, 0, 1, 2))
        pts = self.dots(ax, f)
        name = tex(r"x_n=1+\frac{2{,}6\,(-1)^n}{n}", 32, BLUE).move_to([PANEL_X, 1.7, 0])   # below the "M" label
        self.until_phrase("զուգամետ հաջորդականությունը սահմանափակ է")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(name), FadeIn(pts), run_time=1.2)
        b = self.band(ax, 1, 1)
        arrows = VGroup(*[Arrow(ax.c2p(20, 1), ax.c2p(20, 1 + s), buff=0, color=ORANGE, stroke_width=5,
                                max_tip_length_to_length_ratio=0.2) for s in (1, -1)])
        e1 = tex(r"\varepsilon=1", 34, ORANGE).move_to([PANEL_X, 0.9, 0])
        self.until_phrase("Վերցնենք էպսիլոնը մեկ")
        self.play(FadeIn(b), GrowArrow(arrows[0]), GrowArrow(arrows[1]), FadeIn(e1), run_time=1.0)
        n_cut = 2                                   # |2.6/n| < 1 for n > 2
        mk = self.n_marker(ax, n_cut, y0, y1)
        judged = self.dots(ax, f, 1, 1, n_cut)
        self.until_phrase("Ինչ-որ համարից սկսած բոլոր անդամներն")
        self.play(FadeOut(arrows), FadeIn(mk), FadeOut(pts), FadeIn(judged), run_time=0.9)
        rings = VGroup(*[Circle(radius=0.16, color=INK, stroke_width=3).move_to(ax.c2p(k, f(k))) for k in range(1, n_cut + 1)])
        self.until_phrase("Դրանից առաջ մնում են վերջավոր քանակով անդամներ")
        self.play(Create(rings), run_time=0.7)
        self.play(Wiggle(rings, scale_value=1.3), run_time=0.9)
        hi_v, lo_v = max(2.0, f(1), f(2)), min(0.0, f(1), f(2))
        lines = VGroup(*[VGroup(Line(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=INK, stroke_width=3),
                                tex(t, 30, INK).next_to(ax.c2p(NMAX + 1, v), RIGHT, buff=0.1))
                         for v, t in ((hi_v, "M"), (lo_v, "m"))])
        rule = MathTex(r"m\le x_n\le M", font_size=38, color=INK).next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Ամենամեծն ու ամենափոքրը վերցնելով")
        self.play(Create(lines), FadeOut(rings), run_time=0.9)
        self.play(FadeIn(rule), run_time=0.6)
        self.play(Circumscribe(rule, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

    # beat 3: infinitesimal; x_n -> a <=> x_n - a -> 0: the plot slides down by a
    def infinitesimal(self, head):
        self.beat("infinitesimal")
        a = 1.5

        def f(k):
            return a + 0.9 * (-1) ** k / k

        y0, y1 = -1.0, 2.6
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.5], (-0.5, 0.5, 1.0, 1.5, 2.0))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        lab = VGroup(label("անվերջ փոքր", 30, ORANGE), MathTex(r"\alpha_n\to0", font_size=36, color=ORANGE)
                     ).arrange(DOWN, buff=0.15).move_to([PANEL_X, 2.0, 0])
        self.until_phrase("Զրոյին ձգտող հաջորդականությունը կոչվում է անվերջ փոքր")
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(lab), run_time=1.0)
        self.play(Wiggle(lab, scale_value=1.2), run_time=0.9)
        shift = ValueTracker(0)
        pts = always_redraw(lambda: VGroup(*[Dot(ax.c2p(k, f(k) - shift.get_value()), radius=0.055, color=BLUE)
                                             for k in range(1, NMAX + 1)]))
        b = always_redraw(lambda: self.band(ax, a - shift.get_value(), 0.3))
        eq = MathTex(r"x_n\to a\iff x_n-a\to0", font_size=38, color=INK).next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Հաջորդականությունը ձգտում է ա-ին այն և միայն այն դեպքում")
        self.play(FadeIn(pts), FadeIn(b), FadeIn(eq), run_time=1.0)
        self.until_phrase("Պատկերը պարզապես ա-ով իջնում է ներքև")
        self.play(shift.animate.set_value(a), run_time=2.4)
        self.play(Circumscribe(eq, color=ORANGE, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

    # beat 4: alpha_n + beta_n: eps/2 bands, N_1 and N_2, after their max the sum is within eps
    def sum_small(self, head):
        self.beat("sum_small")

        def al(k):
            return 0.9 * (-1) ** k / k

        def be(k):
            return 0.6 / math.sqrt(k)

        y0, y1 = -0.95, 0.75
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.25], (-0.75, -0.5, -0.25, 0.25, 0.5))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        pa, pb = self.coloured_dots(ax, al, BLUE), self.coloured_dots(ax, be, INK)
        leg = VGroup(MathTex(r"\alpha_n", font_size=34, color=BLUE), MathTex(r"\beta_n", font_size=34, color=INK)
                     ).arrange(RIGHT, buff=0.5).move_to([PANEL_X, 2.2, 0])
        self.until_phrase("Երկու անվերջ փոքրերի գումարը")
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(pa), FadeIn(pb), FadeIn(leg), run_time=1.2)
        half = self.band(ax, 0, 0.15)
        hl = tex(r"\frac{\varepsilon}{2}", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 0.15), RIGHT, buff=0.1)
        self.until_phrase("Վերցնենք էպսիլոն")
        self.play(FadeIn(half), FadeIn(hl), run_time=0.8)
        n1, n2 = 6, 16                              # 0,9/n < 0,15 for n > 6; 0,6/sqrt(n) < 0,15 for n > 16
        m1 = VGroup(DashedLine(ax.c2p(n1, y0), ax.c2p(n1, y1), color=BLUE, stroke_width=3, dash_length=0.1),
                    tex("N_1", 28, BLUE).next_to(ax.c2p(n1, y1), RIGHT, buff=0.06).shift(DOWN * 0.2))
        m2 = VGroup(DashedLine(ax.c2p(n2, y0), ax.c2p(n2, y1), color=INK, stroke_width=3, dash_length=0.1),
                    tex("N_2", 28, INK).next_to(ax.c2p(n2, y1), RIGHT, buff=0.06).shift(DOWN * 0.2))
        self.until_phrase("Առաջինը որոշ համարից հետո մոդուլով փոքր է էպսիլոնի կեսից")
        self.play(Create(m1), Indicate(VGroup(*pa[n1:]), color=BLUE, scale_factor=1.3), run_time=1.1)
        self.until_phrase("երկրորդը՝ մեկ այլ համարից հետո")
        self.play(Create(m2), Indicate(VGroup(*pb[n2:]), color=INK, scale_factor=1.3), run_time=1.1)
        nmax = MathTex(r"N=\max\{N_1,N_2\}", font_size=32, color=INK).move_to([PANEL_X, -0.6, 0])   # below the band labels
        self.until_phrase("Այդ երկու համարներից մեծից հետո")
        self.play(FadeIn(nmax), Circumscribe(m2, color=INK, buff=0.05), run_time=1.0)
        full = self.band(ax, 0, 0.3)
        el = tex(r"\varepsilon", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 0.3), RIGHT, buff=0.1)
        total = self.dots(ax, lambda k: al(k) + be(k), 0, 0.3, n2)
        ineq = MathTex(r"|\alpha_n+\beta_n|\le|\alpha_n|+|\beta_n|<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon",
                       font_size=34, color=INK).next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("ուրեմն գումարը՝ էպսիլոնից")
        self.play(Transform(half, full), Transform(hl, el), FadeOut(pa), FadeOut(pb), FadeIn(total), FadeIn(ineq),
                  run_time=1.2)
        self.play(Circumscribe(ineq, color=ORANGE, buff=0.1, stroke_width=3), run_time=1.0)
        self.finish_beat()

    # beat 5: bounded * infinitesimal: cos n jumps, cos(n)/n is squeezed by +-1/n
    def bounded_small(self, head):
        self.beat("bounded_small")
        y0, y1 = -1.2, 1.2
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.5], (-1, -0.5, 0.5, 1))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        rule = MathTex(r"|x_n|\le L,\ \ \alpha_n\to0\ \Rightarrow\ x_n\alpha_n\to0", font_size=34, color=INK)
        rule.next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Սահմանափակ հաջորդականության և անվերջ փոքրի արտադրյալը")
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(rule), run_time=1.1)
        name = tex(r"x_n=\frac{\cos n}{n}", 34, BLUE).move_to([PANEL_X, 2.2, 0])
        self.until_phrase("Օրինակ՝ էն-ի կոսինուսը բաժանած էն-ի")
        self.play(FadeIn(name), run_time=0.6)
        cos_pts = self.coloured_dots(ax, lambda k: math.cos(k), MUTED, radius=0.055)
        cos_lab = tex(r"\cos n", 32, MUTED).move_to([PANEL_X, 1.2, 0])
        self.until_phrase("Կոսինուսը տատանվում է մինուս մեկի և մեկի միջև")
        self.play(LaggedStart(*[FadeIn(d) for d in cos_pts], lag_ratio=0.05), FadeIn(cos_lab), run_time=1.6)
        self.play(Wiggle(cos_lab, scale_value=1.4), run_time=0.8)
        target = self.coloured_dots(ax, lambda k: math.cos(k) / k, BLUE, radius=0.055)
        self.until_phrase("Բայց մեկ բաժանած էն-ով բազմապատկվելով")
        self.play(Transform(cos_pts, target), run_time=2.0)
        envs = VGroup(*[DashedVMobject(ax.plot(lambda x, s=s: s / x, x_range=[1, NMAX + 1], color=ORANGE, stroke_width=2.5),
                                       num_dashes=50) for s in (1, -1)])
        env_lab = tex(r"\pm\frac1n", 32, ORANGE).move_to([PANEL_X, 0.3, 0])
        self.until_phrase("Անդամները միշտ մնում են")
        self.play(Create(envs), FadeIn(env_lab), run_time=1.1)
        self.play(Wiggle(env_lab, scale_value=1.4), run_time=0.8)
        self.finish_beat()

    # beat 6: infinitely large <=> the reciprocal is infinitesimal: n^2 and 1/n^2
    def large(self, head):
        self.beat("large")
        d1 = MathTex(r"|x_n|\to\infty", font_size=40, color=INK).move_to([0, 2.3, 0])
        self.until_phrase("Հաջորդականությունը կոչվում է անվերջ մեծ")
        self.play(FadeIn(d1), run_time=0.7)
        d2 = MathTex(r"|x_n|\to\infty\iff\frac{1}{x_n}\to0", font_size=40, color=INK).move_to([0, 2.3, 0])
        self.until_phrase("Այն անվերջ մեծ է այն և միայն այն դեպքում")
        self.play(Transform(d1, d2), run_time=0.8)
        self.play(Circumscribe(d1, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        n_max = 10
        axes = []
        for cx, f, top, nm in ((-3.4, lambda k: k * k, 105, r"x_n=n^2"), (3.4, lambda k: 1 / (k * k), 1.05, r"\frac{1}{x_n}=\frac{1}{n^2}")):
            a = Axes(x_range=[0, n_max + 1, 1], y_range=[0, top, top / 2], x_length=5.4, y_length=3.0, tips=False,
                     axis_config={"color": MUTED, "include_ticks": False}).move_to([cx, -0.6, 0])
            pts = VGroup(*[Dot(a.c2p(k, f(k)), radius=0.06, color=BLUE) for k in range(1, n_max + 1)])
            axes.append((a, pts, tex(nm, 32, BLUE).next_to(a, DOWN, buff=0.25)))
        self.until_phrase("Օրինակ՝ էն քառակուսին անվերջ մեծ է")
        a, pts, nm = axes[0]
        self.play(Create(a), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.15), FadeIn(nm), run_time=1.4)
        self.until_phrase("իսկ մեկ բաժանած էն քառակուսին")
        a, pts, nm = axes[1]
        self.play(Create(a), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.15), FadeIn(nm), run_time=1.4)
        self.finish_beat()

    # beat 7: the arithmetic theorem
    def arithmetic(self, head):
        self.beat("arithmetic")
        rows = [MathTex(r"x_n\pm y_n\to a\pm b", font_size=42, color=INK),
                MathTex(r"x_n\,y_n\to ab", font_size=42, color=INK),
                MathTex(r"\frac{x_n}{y_n}\to\frac{a}{b},\quad", r"y_n\ne0,\ b\ne0", font_size=42, color=INK)]
        rows[2][1].set_color(ORANGE)
        given = MathTex(r"x_n\to a,\quad y_n\to b", font_size=40, color=BLUE)
        body = VGroup(label("Թեորեմ 1.3", 30, ORANGE), given, *rows).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.6)
        self.until_phrase("Այս լեմմաներից հետևում է գլխավոր թեորեմը")
        self.play(FadeIn(frame), FadeIn(body[0]), run_time=0.7)
        self.until_phrase("Եթե երկու հաջորդականություն ունեն վերջավոր սահմաններ")
        self.play(FadeIn(given), run_time=0.6)
        self.until_phrase("գումարի, տարբերության")
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.until_phrase("և արտադրյալի սահմանները")
        self.play(FadeIn(rows[1]), run_time=0.6)
        self.until_phrase("Քանորդի համար նույնն է")
        self.play(FadeIn(rows[2]), run_time=0.6)
        self.until_phrase("եթե հայտարարի սահմանը զրո չէ")
        self.play(Wiggle(rows[2][1], scale_value=1.4), run_time=1.0)
        self.finish_beat()

    # beat 8: 1 + 1/2 + 1/4 + ...: S_n = 2(1 - (1/2)^n) -> 2; the general formula
    def geometric(self, head):
        self.beat("geometric")

        def s(k):
            return 2 * (1 - 0.5 ** k)

        y0, y1 = 0.8, 2.2
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.2], (1.0, 1.4, 1.8, 2.0), y_length=3.4, digits=1)
        series = MathTex(r"1+\frac12+\frac14+\frac18+\dots", font_size=40, color=INK).move_to([PANEL_X - 0.3, 2.2, 0])
        self.until_phrase("Մեկ գումարած մեկ երկրորդ գումարած մեկ չորրորդ")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(series), run_time=1.1)
        sn = MathTex(r"S_n=2\left(1-", r"\left(\tfrac12\right)^n", r"\right)", font_size=40, color=BLUE)
        sn.next_to(ax, DOWN, buff=0.5).set_x(-3.0)
        pts = self.dots(ax, s)
        self.until_phrase("Առաջին էն գումարելիների գումարը")
        self.play(FadeIn(sn), LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.05), run_time=1.6)
        self.until_phrase("Աստիճանը ձգտում է զրոյի")
        self.play(Circumscribe(sn[1], color=ORANGE, buff=0.08, stroke_width=3), run_time=1.0)
        two = VGroup(DashedLine(ax.c2p(0, 2), ax.c2p(NMAX + 1, 2), color=ORANGE, stroke_width=3, dash_length=0.1),
                     tex("2", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 2), RIGHT, buff=0.1))
        lim = MathTex(r"S_n\to2", font_size=44, color=ORANGE).next_to(sn, RIGHT, buff=0.8)
        self.until_phrase("ուստի թեորեմով գումարը ձգտում է երկուսի")
        self.play(Create(two), FadeIn(lim), run_time=0.8)
        self.play(Wiggle(lim, scale_value=1.4), run_time=0.9)
        gen = MathTex(r"a+aq+aq^2+\dots=\frac{a}{1-q},\quad |q|<1", font_size=34, color=INK).move_to([PANEL_X - 0.6, 1.0, 0])
        fit(gen, 4.2)
        self.until_phrase("Ընդհանուր դեպքում")
        self.play(FadeIn(gen), run_time=0.8)
        self.finish_beat()

    # beat 9: 0/0: three outcomes: 3, +inf, no limit
    def zero_zero(self, head):
        self.beat("zero_zero")
        form = MathTex(r"\frac{x_n}{y_n},\quad x_n\to0,\ \ y_n\to0", font_size=40, color=INK).move_to([0, 2.4, 0])
        self.until_phrase("Իսկ եթե և՛ համարիչի, և՛ հայտարարի սահմանը զրո է")
        self.play(FadeIn(form), run_time=0.8)
        big = VGroup(MathTex(r"\frac00", font_size=64, color=RED), label("անորոշություն", 30, RED)).arrange(RIGHT, buff=0.4)
        big.next_to(form, DOWN, buff=0.4)
        self.until_phrase("զրո բաժանած զրո տեսքի անորոշություն")
        self.play(FadeIn(big), run_time=0.7)
        self.play(Wiggle(big[0], scale_value=1.4), run_time=0.9)
        cols = [(r"\frac{3/n}{1/n}=3", r"\to3", "Առաջինում հարաբերությունը ձգտում է երեքի", ORANGE),
                (r"\frac{1/n^2}{1/n^3}=n", r"\to+\infty", "երկրորդում՝ պլյուս անվերջության", BLUE),
                (r"\frac{(-1)^n/n}{1/n}=(-1)^n", None, "իսկ երրորդում սահմանը գոյություն չունի", RED)]
        xs = (-4.4, 0, 4.4)
        for (expr, res, phrase, col), x in zip(cols, xs):
            e = MathTex(expr, font_size=36, color=INK).move_to([x, -0.9, 0])
            r = (MathTex(res, font_size=40, color=col) if res else label("սահման գոյություն չունի", 24, col)
                 ).next_to(e, DOWN, buff=0.35)   # A83 wording
            self.until_phrase(phrase)
            self.play(FadeIn(e), FadeIn(r), run_time=0.8)
            self.play(Indicate(r, color=col, scale_factor=1.3), run_time=0.7)
        self.until_phrase("Անորոշությունը նշանակում է")
        self.play(Circumscribe(big, color=RED, buff=0.12, stroke_width=3), run_time=1.1)
        self.finish_beat()

    # beat 10: inf/inf: (2 + (-1)^n) n / n jumps between 1 and 3
    def inf_inf(self, head):
        self.beat("inf_inf")

        def r(k):
            return 2 + (-1) ** k

        form = MathTex(r"\frac{\infty}{\infty}", font_size=56, color=RED).move_to([PANEL_X, 2.1, 0])
        y0, y1 = 0, 3.6
        ax, deco, names = self.seq_axes(head, [y0, y1, 1], (1, 2, 3))
        self.until_phrase("Նույն ձևով սահմանվում է անվերջ բաժանած անվերջ տեսքի անորոշությունը")
        self.play(FadeIn(form), Create(ax), FadeIn(deco), FadeIn(names), run_time=1.0)   # no near-empty opening
        self.play(Wiggle(form, scale_value=1.3), run_time=0.9)
        ex = MathTex(r"x_n=\left(2+(-1)^n\right)n,\quad y_n=n", font_size=36, color=INK).next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Օրինակ՝ երկու գումարած մինուս մեկի էներորդ աստիճան")
        self.play(FadeIn(ex), run_time=0.8)
        both = MathTex(r"x_n\to\infty,\ \ y_n\to\infty", font_size=32, color=INK).move_to([PANEL_X, 1.0, 0])
        self.until_phrase("Համարիչն ու հայտարարը ձգտում են անվերջության")
        self.play(FadeIn(both), run_time=0.6)
        pts = self.dots(ax, r)
        zz = self.zigzag(ax, r)
        ratio = MathTex(r"\frac{x_n}{y_n}=2+(-1)^n", font_size=34, color=BLUE).move_to([PANEL_X, 0.0, 0])
        self.until_phrase("իսկ հարաբերությունը ցատկում է մեկի և երեքի միջև")
        self.play(FadeIn(ratio), LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.04), Create(zz), run_time=1.6)
        self.play(Wiggle(ratio, scale_value=1.3), run_time=0.9)
        self.finish_beat()

    # beat 11: x_n <= y_n => a <= b; otherwise a number between gives the opposite inequality
    def inequality(self, head):
        self.beat("inequality")

        def xf(k):
            return 1 - 0.8 / k

        def yf(k):
            return 1.5 + 0.6 * (-1) ** k / k

        y0, y1 = 0, 2.3
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.5], (0.5, 1, 1.5, 2))
        px, py = self.coloured_dots(ax, xf, BLUE), self.coloured_dots(ax, yf, INK)
        leg = MathTex(r"x_n", r"\le", r"y_n", font_size=40, color=INK).move_to([PANEL_X, 2.1, 0])
        leg[0].set_color(BLUE)
        self.until_phrase("Եթե բոլոր համարների համար")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(px), FadeIn(py), FadeIn(leg), run_time=1.2)
        lines = VGroup(*[VGroup(DashedLine(ax.c2p(0, v), ax.c2p(NMAX + 1, v), color=c, stroke_width=2.5, dash_length=0.1),
                                tex(t, 30, c).next_to(ax.c2p(NMAX + 1, v), RIGHT, buff=0.1))
                         for v, t, c in ((1.0, "a", BLUE), (1.5, "b", INK))])
        ab = MathTex(r"a\le b", font_size=40, color=ORANGE).move_to([PANEL_X, 1.2, 0])
        self.until_phrase("ապա սահմաններն էլ նույն կարգով են")
        self.play(Create(lines), FadeIn(ab), run_time=0.9)
        self.play(Wiggle(ab, scale_value=1.4), run_time=0.9)
        no = MathTex(r"b<c<a\ \Rightarrow\ y_n<c<x_n", font_size=34, color=RED).next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Հակառակ դեպքում նրանց միջև մի թիվ վերցնելով")
        self.play(FadeIn(no), run_time=0.7)
        cross = Cross(no, stroke_color=RED, stroke_width=5)
        self.until_phrase("կստանայինք հակառակ անհավասարություն")
        self.play(Create(cross), run_time=0.6)
        self.finish_beat()

    # beats 12-13: the squeeze theorem and its proof (asymmetric bounds, so N_1 and N_2 differ)
    def squeeze(self, head):
        self.beat("squeeze")

        def lo(k):
            return 1 - 1.2 / k

        def hi(k):
            return 1 + 0.6 / k

        def mid(k):
            return 1 + (0.9 * math.sin(k) - 0.3) / k

        y0, y1 = -0.3, 1.8
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.5], (0.5, 1, 1.5))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        p_lo, p_hi = self.coloured_dots(ax, lo, INK, 0.045), self.coloured_dots(ax, hi, INK, 0.045)
        l_lo, l_hi = self.poly(ax, lo, INK), self.poly(ax, hi, INK)
        p_mid = self.coloured_dots(ax, mid, BLUE, 0.06)
        rule = MathTex(r"x_n", r"\le", r"z_n", r"\le", r"y_n", font_size=42, color=INK).move_to([PANEL_X, 2.1, 0])
        rule[2].set_color(BLUE)
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), run_time=0.9)
        self.until_phrase("Եթե հաջորդականությունը գտնվում է երկու հաջորդականությունների միջև")
        self.play(FadeIn(p_lo), FadeIn(p_hi), Create(l_lo), Create(l_hi), FadeIn(p_mid), FadeIn(rule), run_time=1.3)
        a_line = VGroup(Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=3),
                        tex("a", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 1), RIGHT, buff=0.1))
        both = MathTex(r"x_n\to a,\ \ y_n\to a", font_size=34, color=INK).move_to([PANEL_X, 1.6, 0])   # above the "a" label
        self.until_phrase("և այդ երկուսն էլ ձգտում են նույն ա թվին")
        self.play(Create(a_line), FadeIn(both), run_time=0.9)
        res = MathTex(r"\Rightarrow\ z_n\to a", font_size=40, color=BLUE).move_to([PANEL_X, 0.5, 0])
        self.until_phrase("ապա միջինն էլ է ձգտում ա-ին")
        self.play(FadeIn(res), run_time=0.6)
        self.play(Wiggle(res, scale_value=1.4), Indicate(p_mid, color=BLUE, scale_factor=1.3), run_time=1.0)
        self.finish_beat()

        self.beat("squeeze_proof")
        eps = 0.15
        b = self.band(ax, 1, eps)
        er = tex(r"\varepsilon=0{,}15", 32, ORANGE).move_to([PANEL_X, -0.3, 0])
        self.until_phrase("Վերցնենք էպսիլոն")
        self.play(FadeIn(b), FadeIn(er), FadeOut(res), run_time=0.8)
        n1 = next(k for k in range(1, NMAX) if all(lo(j) > 1 - eps for j in range(k + 1, NMAX + 1)))
        n2 = next(k for k in range(1, NMAX) if all(hi(j) < 1 + eps for j in range(k + 1, NMAX + 1)))
        m1 = VGroup(DashedLine(ax.c2p(n1, y0), ax.c2p(n1, y1), color=INK, stroke_width=3, dash_length=0.1),
                    tex("N_1", 28, INK).next_to(ax.c2p(n1, y0), UP, buff=0.06).shift(RIGHT * 0.25))
        m2 = VGroup(DashedLine(ax.c2p(n2, y0), ax.c2p(n2, y1), color=INK, stroke_width=3, dash_length=0.1),
                    tex("N_2", 28, INK).next_to(ax.c2p(n2, y1), DOWN, buff=0.06).shift(RIGHT * 0.25))
        self.until_phrase("Ներքևի հաջորդականությունը որոշ համարից հետո")
        self.play(Create(m1), Indicate(VGroup(*p_lo[n1:]), color=INK, scale_factor=1.4), run_time=1.1)
        self.until_phrase("վերևինը մեկ այլ համարից հետո")
        self.play(Create(m2), Indicate(VGroup(*p_hi[n2:]), color=INK, scale_factor=1.4), run_time=1.1)
        n = max(n1, n2)
        mk = self.n_marker(ax, n, y0, y1, label_n=False)
        judged = self.dots(ax, mid, 1, eps, n)
        self.until_phrase("Այդ համարներից մեծից հետո միջինը սեղմված է նրանց միջև")
        self.play(FadeIn(mk), FadeOut(p_mid), FadeIn(judged), run_time=1.0)
        self.until_phrase("ուրեմն շերտի մեջ է")
        halo = self.glow(judged, color=ORANGE)
        self.play(FadeIn(halo), run_time=0.5)
        self.play(FadeOut(halo), run_time=0.5)
        self.finish_beat()

    # beats 14-15: back to the hook: n times the smallest and largest term; both bounds -> 1; the sum -> 1
    def back_and_answer(self, head):
        self.beat("back")
        parts = [r"z_n=", r"\frac{1}{\sqrt{n^2+1}}", r"+", r"\frac{1}{\sqrt{n^2+2}}", r"+\dots+", r"\frac{1}{\sqrt{n^2+n}}"]
        z = MathTex(*parts, font_size=46, color=INK).move_to([0, 2.1, 0])
        for i in (1, 3, 5):
            z[i].set_color(BLUE)
        self.until_phrase("Վերադառնանք մեր գումարին")
        self.play(FadeIn(z), run_time=0.8)
        self.until_phrase("Յուրաքանչյուր գումարելի մեծ է կամ հավասար ամենափոքր գումարելիից")
        small = label("ամենափոքրը", 26, ORANGE).next_to(z[5], DOWN, buff=0.25)
        self.play(Circumscribe(z[5], color=ORANGE, buff=0.08), FadeIn(small), run_time=1.0)
        big = label("ամենամեծը", 26, ORANGE).next_to(z[1], DOWN, buff=0.25)
        self.until_phrase("և փոքր է կամ հավասար ամենամեծից")
        self.play(Circumscribe(z[1], color=ORANGE, buff=0.08), FadeIn(big), run_time=1.0)
        sq = MathTex(r"\frac{n}{\sqrt{n^2+n}}", r"\le", r"z_n", r"\le", r"\frac{n}{\sqrt{n^2+1}}", font_size=48, color=INK)
        sq[2].set_color(BLUE)
        sq.move_to([0, -0.6, 0])
        self.until_phrase("Ուրեմն գումարը գտնվում է այս երկու արտահայտությունների միջև")
        self.play(FadeIn(sq), run_time=0.9)
        self.play(Circumscribe(sq, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

        self.beat("answer")
        self.play(FadeOut(z), FadeOut(small), FadeOut(big), FadeOut(sq), run_time=0.5)
        y0, y1 = 0.65, 1.05
        ax, deco, names = self.seq_axes(head, [y0, y1, 0.1], (0.7, 0.8, 0.9, 1.0), y_length=3.6, digits=1)
        p_lo, p_hi = self.coloured_dots(ax, hook_low, INK, 0.045), self.coloured_dots(ax, hook_high, INK, 0.045)
        l_lo, l_hi = self.poly(ax, hook_low, INK), self.poly(ax, hook_high, INK)
        one = VGroup(Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=3),
                     tex("1", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 1), RIGHT, buff=0.1))
        lims = MathTex(r"\frac{n}{\sqrt{n^2+n}}\to1,\quad\frac{n}{\sqrt{n^2+1}}\to1", font_size=36, color=INK)
        lims.next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Երկու արտահայտություններն էլ ձգտում են մեկի")
        self.play(Create(ax), FadeIn(deco), FadeIn(names), FadeIn(p_lo), FadeIn(p_hi), Create(l_lo), Create(l_hi),
                  Create(one), FadeIn(lims), run_time=1.4)
        p_z = self.coloured_dots(ax, hook_sum, BLUE, 0.06)
        res = MathTex(r"z_n\to1", font_size=48, color=BLUE).move_to([PANEL_X, 1.4, 0])
        self.until_phrase("Ուրեմն այս թեորեմով մեր գումարը ձգտում է մեկի")
        self.play(LaggedStart(*[FadeIn(d) for d in p_z], lag_ratio=0.05), FadeIn(res), run_time=1.6)
        self.play(Wiggle(res, scale_value=1.5), run_time=1.0)
        self.until_phrase("Գումարելիները փոքրանում են")
        self.play(Indicate(p_z, color=BLUE, scale_factor=1.25), run_time=1.0)
        self.finish_beat()

    # beat 16: the takeaway card
    def closing_card(self, head):
        self.beat("closing")
        rows = [VGroup(label("զուգամետ", 30, ORANGE), MathTex(r"\Rightarrow", font_size=36, color=INK), label("սահմանափակ", 30)
                       ).arrange(RIGHT, buff=0.2),
                MathTex(r"\lim(x_n\pm y_n),\ \ \lim x_ny_n,\ \ \lim\frac{x_n}{y_n}\ \ (b\ne0)", font_size=36, color=INK),
                VGroup(MathTex(r"\frac00,\ \ \frac{\infty}{\infty}", font_size=36, color=RED), label("՝ անորոշություններ", 28, RED)
                       ).arrange(RIGHT, buff=0.15),
                MathTex(r"x_n\le z_n\le y_n,\ \ x_n,y_n\to a\ \Rightarrow\ z_n\to a", font_size=36, color=BLUE)]
        src = label(SOURCE, 22, MUTED)
        body = VGroup(*rows, src).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.6)
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        for row, phrase in zip(rows, ("Զուգամետ հաջորդականությունները սահմանափակ են", "նրանց սահմանները կարելի է գումարել",
                                      "բայց անորոշությունները", "Իսկ երկու կողմից սեղմված")):
            self.until_phrase(phrase)
            self.play(FadeIn(row), run_time=0.7)
        self.play(Circumscribe(rows[3], color=BLUE, buff=0.1, stroke_width=3), run_time=1.0)
        self.finish_beat()
        self.wait(3.0)
