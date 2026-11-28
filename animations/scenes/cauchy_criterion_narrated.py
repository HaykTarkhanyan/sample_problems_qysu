"""Narrated Cauchy criterion (Musoyan, part 1, 2.4.1, printed pp. 53-54): pairs of late terms, a sliding
strip of width eps, a cutoff search that visibly fails when eps shrinks, and theorem 4.1. The book's proof:
necessity with eps/2; sufficiency via boundedness, Bolzano-Weierstrass and a fixed-n subsequence limit.
Harmonic partial sums: the doubled-index block exceeds 1/2 for n >= 2 (equality at n = 1), so no cutoff
and no finite candidate limit work. Follows BolzanoWeierstrassNarrated; the illustrative dots are 2+(-1)^n/n.

Steps (from animations/, when narration is synthesized):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/cauchy_criterion.hy.json \
        media/narration/cauchy_criterion/
    uv run python tools/soften_breaths.py media/narration/cauchy_criterion/
    uv run python tools/level_narration.py media/narration/cauchy_criterion/
    uv run python tools/render_check.py scenes/cauchy_criterion_narrated.py CauchyCriterionNarrated
    uv run python tools/render_check.py scenes/cauchy_criterion_narrated.py CauchyCriterionNarrated --quality m --strict
Twenty beats, about 7.5 minutes including holds at 700 Armenian characters/minute; actual length follows the narration.
No TTS or render was run while authoring this scene.
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, Indicate, LaggedStart, Line, MathTex, Rectangle, RoundedRectangle,
    SurroundingRectangle, Transform, ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import NMAX, SequenceLimitNarrated, ctex  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետ 2.4.1"
PANEL_X = 5.25
Y0, Y1 = 0.7, 3.2


def example(n):
    return 2 + (-1) ** n / n


def tail_extrema(cut):
    """Exact extrema of the entire infinite example tail: first odd and first even index beyond N.
    Their distances from 2 decrease on each parity; this is not a finite-screen convergence test.
    """
    cut = int(cut)
    values = [Fraction(2) + Fraction((-1) ** k, k) for k in (cut + 1, cut + 2)]
    return min(values), max(values)


def tail_center(cut):
    lo, hi = tail_extrema(cut)
    return float((lo + hi) / 2)


def tail_diameter(cut):
    lo, hi = tail_extrema(cut)
    return hi - lo


def harmonic(n):
    return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction(0))


class CauchyCriterionNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "cauchy_criterion"

    def panel(self, mob, y):
        # The plot ends at x=3.0, its axis-end label before x=3.5; the panel starts at x=3.9.
        return fit(mob, 2.7).move_to([PANEL_X, y, 0])

    def lower(self, mob, y=-1.65):
        return fit(mob, 12.5).move_to([0, y, 0])

    def axes_view(self, harmonic_view=False):
        end, yhi = (21, 3.9) if harmonic_view else (NMAX + 1, Y1)
        ax = Axes(x_range=[0, end, 5], y_range=[Y0, yhi, 1], x_length=8.8, y_length=3.2,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.4, 1.15, 0])
        ticks = (1, 5, 10, 20) if harmonic_view else (1, 10, 20, 40)
        ys = (1, 2, 3) if harmonic_view else (1, 3)
        deco = VGroup(*[tex(str(k), 28, MUTED).next_to(ax.c2p(k, Y0), DOWN, buff=0.12) for k in ticks],
                      *[tex(str(v), 28, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in ys],
                      tex("n", 30, MUTED).next_to(ax.c2p(end, Y0), RIGHT, buff=0.12),
                      tex("x_n", 30, BLUE).next_to(ax.c2p(0, yhi), RIGHT, buff=0.15).shift(DOWN * 0.12))
        f = (lambda k: float(harmonic(k))) if harmonic_view else example
        count = 20 if harmonic_view else NMAX
        pts = VGroup(*[Dot(ax.c2p(k, f(k)), radius=0.055, color=BLUE) for k in range(1, count + 1)])
        return ax, deco, pts

    def strip(self, ax, lo, hi, end=NMAX + 1):
        a, b = ax.c2p(0, lo), ax.c2p(end, hi)
        return VGroup(Rectangle(width=b[0] - a[0], height=b[1] - a[1], stroke_width=0,
                                fill_color=ORANGE, fill_opacity=0.18).move_to((a + b) / 2),
                      *[DashedLine(ax.c2p(0, v), ax.c2p(end, v), color=ORANGE,
                                   stroke_width=2.5, dash_length=0.12) for v in (lo, hi)])

    def measure(self, ax, lo, hi, formula, x=32, color=ORANGE):
        arrow = DoubleArrow(ax.c2p(x, lo), ax.c2p(x, hi), buff=0, color=color, stroke_width=4,
                            max_tip_length_to_length_ratio=0.22)
        return VGroup(arrow, tex(formula, 30, color).next_to(arrow, RIGHT, buff=0.12))

    def ring(self, point, color=BLUE):
        return Circle(radius=0.15, color=color, stroke_width=4).set_fill(color, opacity=0.15).move_to(point)

    def pair(self, ax, n, m, f=example, color=BLUE, symbolic=True, column=25):
        yn, ym = float(f(n)), float(f(m))
        lo, hi = sorted((yn, ym))
        pts = VGroup(*[Dot(ax.c2p(k, float(f(k))), radius=0.09, color=color) for k in (n, m)])
        rings = VGroup(*[self.ring(p, color) for p in pts])
        # Each label is attached to its actual dot, above the higher and below the lower.
        names = VGroup(*[tex(t, 28, color).next_to(p, UP if y == hi else DOWN, buff=0.18)
                         for p, y, t in zip(pts, (yn, ym),
                                            ("x_n", "x_m") if symbolic else (f"x_{{{n}}}", f"x_{{{m}}}"))])
        guides = VGroup(*[DashedLine(ax.c2p(k, float(f(k))), ax.c2p(column, float(f(k))),
                                    color=color, stroke_width=2, dash_length=0.1) for k in (n, m)])
        distance = self.measure(ax, lo, hi, r"|x_n-x_m|", column, color)
        distance[1].next_to(distance[0], UP, buff=0.18)
        return VGroup(pts, rings, names, guides, distance)

    def judged_tail(self, ax, cut, center, eps):
        cut = int(cut)
        return VGroup(*[Dot(ax.c2p(k, example(k)), radius=0.085 if k > cut and abs(example(k) - center) >= eps / 2 else 0.055,
                           color=MUTED if k <= cut else (BLUE if abs(example(k) - center) < eps / 2 else RED))
                        for k in range(1, NMAX + 1)])

    def focus(self, old, piece, color=INK):
        box = SurroundingRectangle(piece, color=color, buff=0.12, stroke_width=3)
        if old is None:
            self.play(Create(box), run_time=0.45)
            return box
        self.play(Transform(old, box), run_time=0.45)
        return old

    def construct(self):
        head = title("Կոշիի զուգամիտության սկզբունքը")
        self.add(head)
        self.intuition(head)
        self.formal_and_contrast(head)
        self.criterion_and_necessity(head)
        self.bounded_and_subsequence(head)
        self.transfer_and_conclude(head)
        self.harmonic_example(head)
        self.closing_card(head)

    # Beats 1-4: a movable strip, then an honest search over cutoffs.
    def intuition(self, head):
        self.beat("hook")
        self.ax, deco, pts = self.axes_view()
        self.deco = deco
        ax = self.ax
        self.until_phrase("Նայեք այս հաջորդականության անդամներին")
        self.play(Create(ax), FadeIn(deco), FadeIn(pts), run_time=1.0)
        question = self.lower(label("Զուգամիտությո՞ւն՝ առանց սահմանը հաշվելու", 30))
        self.until_phrase("Ինչպե՞ս որոշել ամբողջ հաջորդականության զուգամիտությունը")
        self.play(FadeIn(question), run_time=0.7)
        pair = self.pair(ax, 8, 13)
        self.until_phrase("Կհամեմատենք անդամներն իրար հետ")
        self.play(FadeIn(pair), run_time=0.8)
        self.play(Wiggle(pair[1], scale_value=1.2), run_time=0.8)
        self.finish_beat()

        self.beat("pair_strip")
        self.play(FadeOut(pair), FadeOut(question), run_time=0.4)
        first = VGroup(*[tex(f"x_{k}", 30, BLUE).next_to(pts[k - 1], UP, buff=0.18)
                        for k in (1, 2, 3)])
        self.until_phrase("իքս մեկ")
        self.play(FadeIn(first[0]), Indicate(pts[0], color=BLUE, scale_factor=2), run_time=0.6)
        self.until_phrase("իքս երկու")
        self.play(FadeIn(first[1]), Indicate(pts[1], color=BLUE, scale_factor=2), run_time=0.6)
        self.until_phrase("իքս երեք")
        self.play(FadeIn(first[2]), Indicate(pts[2], color=BLUE, scale_factor=2), run_time=0.6)
        epick = self.panel(ctex(r"\varepsilon>0", 38), 2.0)
        self.until_phrase("Ընտրենք դրական էպսիլոն")
        self.play(FadeIn(epick), run_time=0.5)
        pair = self.pair(ax, 8, 13)
        condition = self.lower(ctex(r"|x_n-x_m|<\varepsilon", 44))
        self.until_phrase("իրարից տարբերվեն էպսիլոնից ավելի փոքր չափով")
        self.play(FadeIn(pair), FadeIn(condition), run_time=0.8)
        self.eps, self.cut, self.center = ValueTracker(0.5), ValueTracker(2), ValueTracker(2.0)
        self.sb = always_redraw(lambda: self.strip(ax, self.center.get_value() - self.eps.get_value() / 2,
                                                  self.center.get_value() + self.eps.get_value() / 2))
        width = always_redraw(lambda: self.measure(ax, self.center.get_value() - self.eps.get_value() / 2,
                                                  self.center.get_value() + self.eps.get_value() / 2, r"\varepsilon", x=41))
        self.until_phrase("Նարնջագույն շերտի լայնությունն էպսիլոն է")
        self.play(FadeIn(self.sb), FadeIn(width), run_time=0.8)
        self.until_phrase("Շերտը կարող է վեր ու վար շարժվել")
        self.play(self.center.animate.set_value(2.3), run_time=1.0)
        self.play(self.center.animate.set_value(tail_center(2)), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(first), FadeOut(pair), FadeOut(width), FadeOut(condition), run_time=0.4)

        self.beat("search")
        eps_half = self.panel(ctex(r"\varepsilon=1/2", 36), 2.0)
        self.until_phrase("Վերցնենք էպսիլոնը մեկ երկրորդ")
        self.play(FadeOut(epick), FadeIn(eps_half), run_time=0.5)
        self.marker = always_redraw(lambda: self.n_marker(ax, self.cut.get_value(), Y0, Y1))
        region = self.panel(tex(r"n,m>N", 36, BLUE), 0.65)
        self.until_phrase("Մեծ էն-ից մեծ երկու համարով")
        self.play(FadeIn(self.marker), FadeIn(region), run_time=0.8)
        self.view = always_redraw(lambda: self.judged_tail(ax, self.cut.get_value(), self.center.get_value(), self.eps.get_value()))
        self.nr = always_redraw(lambda: self.panel(tex(f"N={int(self.cut.get_value())}", 36,
                                  RED if float(tail_diameter(self.cut.get_value())) >= self.eps.get_value() else BLUE), 1.3))
        self.until_phrase("Մեծ էն-ը երկու վերցնելիս")
        self.play(FadeOut(pts), FadeIn(self.view), FadeIn(self.nr), run_time=0.7)
        bad = self.pair(ax, 3, 4, color=RED, symbolic=False)
        fail = self.lower(ctex(rf"|x_4-x_3|={tail_diameter(2)}>\varepsilon", 42))
        self.until_phrase("երրորդ և չորրորդ անդամները չափազանց հեռու են")
        halo = self.glow(self.view)
        self.play(FadeIn(bad), FadeIn(fail), FadeIn(halo), run_time=0.8)
        self.play(Circumscribe(self.nr, color=RED, buff=0.1), Wiggle(bad[1]), run_time=0.9)
        self.until_phrase("Փնտրենք ավելի մեծ համար")
        self.play(FadeOut(bad), FadeOut(fail), FadeOut(halo),
                  self.cut.animate.set_value(3), self.center.animate.set_value(tail_center(3)), run_time=2.0)
        good = self.lower(ctex(rf"n,m>3\quad\Rightarrow\quad |x_n-x_m|\le {tail_diameter(3)}<1/2", 38))
        self.until_phrase("Մեծ էն-ը երեք վերցնելիս")
        self.play(FadeIn(good), Circumscribe(self.nr, color=BLUE, buff=0.1), run_time=0.8)
        self.finish_beat()

        self.beat("shrink")
        eps_quarter = self.panel(ctex(r"\varepsilon=1/4", 36), 2.0)
        self.until_phrase("Փոքրացնենք էպսիլոնը՝ մեկ չորրորդ")
        self.play(FadeOut(good), FadeOut(eps_half), FadeIn(eps_quarter), self.eps.animate.set_value(0.25), run_time=1.2)
        bad = self.pair(ax, 4, 5, color=RED, symbolic=False)
        halo = self.glow(self.view)
        fail = self.lower(ctex(rf"|x_4-x_5|={tail_diameter(3)}>1/4", 42))
        self.until_phrase("չորրորդ և հինգերորդ անդամների տարբերությունն արդեն չափազանց մեծ է")
        self.play(FadeIn(bad), FadeIn(halo), FadeIn(fail), run_time=0.8)
        self.until_phrase("Հին ընտրությունը չի բավարարում")
        self.play(Circumscribe(self.nr, color=RED, buff=0.12), Wiggle(bad[1]), run_time=0.9)
        self.until_phrase("Շարժենք մեծ էն-ն աջ")
        self.play(FadeOut(bad), FadeOut(halo), FadeOut(fail), self.cut.animate.set_value(7),
                  self.center.animate.set_value(tail_center(7)), run_time=1.6)
        good = self.lower(ctex(rf"n,m>7\quad\Rightarrow\quad |x_n-x_m|\le {tail_diameter(7)}<1/4", 38))
        self.until_phrase("Յոթը բավական է")
        self.play(FadeIn(good), Circumscribe(self.nr, color=BLUE, buff=0.12), run_time=0.8)
        self.finish_beat()
        self.bottom, self.epanel, self.region = good, eps_quarter, region

    # Beats 5-7: quantifiers, arbitrary offsets, and comparison with the limit definition.
    def formal_and_contrast(self, head):
        ax = self.ax
        self.beat("definition")
        word = self.panel(label("ֆունդամենտալ", 26, BLUE), -0.05)
        self.until_phrase("ֆունդամենտալ հաջորդականությունը")
        self.play(FadeIn(word), FadeOut(self.bottom), run_time=0.6)
        self.play(Wiggle(word, scale_value=1.15), run_time=0.7)
        pieces = [ctex(r"\forall\varepsilon>0", 36), MathTex(r"\exists N\in\mathbb{N}", font_size=36, color=BLUE),
                  ctex(r"n,m>N", 36), ctex(r"\Rightarrow |x_n-x_m|<\varepsilon", 36)]
        cols = [VGroup(p, label(g, 22, MUTED)).arrange(DOWN, buff=0.25)
                for p, g in zip(pieces, ("ամեն", "գոյություն ունի", "եթե", "ապա"))]
        row = self.lower(VGroup(*cols).arrange(RIGHT, buff=0.45), -1.8)
        self.until_phrase("Ամեն դրական էպսիլոնի համար")
        self.play(FadeIn(cols[0]), Circumscribe(self.sb, color=ORANGE, buff=0.05), run_time=0.8)
        box = self.focus(None, pieces[0], ORANGE)
        self.until_phrase("գոյություն ունի մեծ էն բնական թիվ")
        self.play(FadeIn(cols[1]), Circumscribe(self.nr, color=BLUE, buff=0.1), run_time=0.8)
        box = self.focus(box, pieces[1], BLUE)
        self.until_phrase("եթե էն և էմ համարները մեծ են մեծ էն-ից")
        self.play(FadeIn(cols[2]), Circumscribe(self.marker, color=BLUE, buff=0.03), run_time=0.8)
        box = self.focus(box, pieces[2], BLUE)
        pair = self.pair(ax, 8, 13)
        self.until_phrase("ապա այդ անդամներն իրարից տարբերվում են")
        self.play(FadeIn(cols[3]), FadeIn(pair), run_time=0.8)
        box = self.focus(box, pieces[3], ORANGE)
        all_pairs = self.lower(MathTex(r"\forall n,m\in\mathbb{N}", font_size=32, color=BLUE), -3.05)
        self.until_phrase("բոլոր այդպիսի զույգերի մասին է")
        self.play(FadeIn(all_pairs), Wiggle(pair[1]), run_time=0.8)
        self.finish_beat()

        self.beat("offset")
        alt = self.lower(ctex(r"n>N\quad\Rightarrow\quad |x_{n+p}-x_n|<\varepsilon", 42), -1.65)
        every = self.lower(MathTex(r"p=1,2,\ldots", font_size=38, color=BLUE), -2.65)
        self.until_phrase("նույն պայմանը գրված է նաև այս ձևով")
        self.play(FadeOut(row), FadeOut(box), FadeOut(all_pairs), FadeIn(alt), run_time=0.8)
        self.until_phrase("ցանկացած դրական ամբողջ պե-ի համար")
        self.play(FadeIn(every), run_time=0.6)
        self.play(Wiggle(every, scale_value=1.2), run_time=0.8)
        adjacent = self.lower(VGroup(tex(r"|x_{n+1}-x_n|\to0\quad\not\Rightarrow", 36, RED),
                                     label("ֆունդամենտալ", 26, RED)).arrange(RIGHT, buff=0.25), -3.45)
        self.until_phrase("Միայն հարևան անդամների մոտ լինելը բավարար չէ")
        self.play(FadeIn(adjacent), run_time=0.7)
        far_pair = self.pair(ax, 8, 37)
        self.until_phrase("Պե-ն կարող է որքան ասես մեծ լինել")
        self.play(Transform(pair, far_pair), Circumscribe(every, color=BLUE), run_time=1.0)
        self.finish_beat()

        self.beat("contrast")
        self.until_phrase("Հիշենք սահմանի սահմանումը")
        self.play(FadeOut(alt), FadeOut(every), FadeOut(adjacent), FadeOut(pair), run_time=0.5)
        a_line = VGroup(DashedLine(ax.c2p(0, 2), ax.c2p(41, 2), color=INK, stroke_width=3),
                       tex("a", 30, INK).next_to(ax.c2p(0, 2), LEFT, buff=0.16))
        lim = self.lower(ctex(r"|x_n-a|<\varepsilon", 44), -1.5)
        e_arrow = self.measure(ax, 2, 2.3, r"\varepsilon", x=32)
        e_arrow[1].next_to(e_arrow[0], UP, buff=0.18)
        self.until_phrase("տրված ա թվից տարբերվում են")
        self.play(FadeOut(self.sb), FadeIn(a_line), FadeIn(self.band(ax, 2, 0.3)), FadeIn(e_arrow),
                  FadeIn(lim), run_time=0.9)
        pair_formula = self.lower(ctex(r"|x_n-x_m|<\varepsilon", 44), -2.65)
        pair = self.pair(ax, 8, 13)
        self.until_phrase("Այստեղ համեմատում ենք երկու ուշ անդամ")
        self.play(FadeIn(pair_formula), FadeIn(pair), run_time=0.8)
        self.until_phrase("ա թիվ ընդհանրապես չի մասնակցում")
        self.play(Circumscribe(pair_formula, color=BLUE), Wiggle(pair[1]), run_time=1.0)
        self.finish_beat()
        self.fade_all(keep=[head, ax, self.deco])
        # Keep the axes across the transition; the theorem opens on a populated plot.
        self.play(FadeIn(self.dots(ax, example)), run_time=0.5)

    # Beats 8-10: theorem 4.1, then the eps/2 necessity proof.
    def criterion_and_necessity(self, head):
        ax = self.ax
        self.beat("theorem")
        number = self.lower(label("Թեորեմ 4.1", 28, ORANGE), -0.95)
        left = MathTex(r"\exists a\in\mathbb{R}:\ x_n\to a", font_size=38, color=BLUE)
        middle = MathTex(r"\Longleftrightarrow", font_size=44, color=INK)
        right = label("ֆունդամենտալ", 30, BLUE)
        groups = [VGroup(left, label("գոյություն ունի", 22, MUTED)).arrange(DOWN, buff=0.25),
                  VGroup(middle, label("անհրաժեշտ և բավարար", 22, MUTED)).arrange(DOWN, buff=0.25),
                  VGroup(right, label("պայմանը", 22, MUTED)).arrange(DOWN, buff=0.25)]
        row = self.lower(VGroup(*groups).arrange(RIGHT, buff=0.55), -2.1)
        self.until_phrase("չորս կետ մեկ թեորեմն է")
        self.play(FadeIn(number), run_time=0.6)
        a_line = VGroup(Line(ax.c2p(0, 2), ax.c2p(41, 2), color=INK, stroke_width=2.5),
                       tex("a", 30, INK).next_to(ax.c2p(0, 2), LEFT, buff=0.15))
        self.until_phrase("ունենա վերջավոր սահման")
        self.play(FadeIn(groups[0]), FadeIn(a_line), run_time=0.8)
        box = self.focus(None, left, BLUE)
        self.until_phrase("անհրաժեշտ է և բավարար")
        self.play(FadeIn(groups[1]), run_time=0.6)
        box = self.focus(box, middle)
        pair = self.pair(ax, 8, 13)
        self.until_phrase("որ այն լինի ֆունդամենտալ")
        self.play(FadeIn(groups[2]), FadeIn(pair), run_time=0.8)
        box = self.focus(box, right, BLUE)
        self.until_phrase("Կապը երկկողմանի է")
        self.play(Wiggle(middle, scale_value=1.3), run_time=0.8)
        self.finish_beat()

        self.beat("necessity")
        assumption = self.panel(tex(r"x_n\to a", 38, BLUE), 2.0)
        self.until_phrase("հաջորդականությունը ձգտում է ա-ին")
        self.play(FadeOut(row), FadeOut(box), FadeOut(number), FadeOut(pair), FadeIn(assumption), run_time=0.7)
        eps = self.panel(ctex(r"\varepsilon>0", 36), 1.2)
        self.until_phrase("Վերցնենք ցանկացած դրական էպսիլոն")
        self.play(FadeIn(eps), run_time=0.5)
        half = self.band(ax, 2, 0.3)
        measure = self.measure(ax, 2, 2.3, r"\varepsilon/2", x=30)
        measure[1].next_to(measure[0], UP, buff=0.18)
        self.until_phrase("կիրառենք էպսիլոնի կեսով")
        self.play(FadeIn(half), FadeIn(measure), run_time=0.8)
        mark = self.n_marker(ax, 3, Y0, Y1)
        premise = self.lower(ctex(r"n,m>N\quad\Rightarrow\quad |x_n-a|,\ |x_m-a|<\varepsilon/2", 38))
        self.until_phrase("Կգտնենք մեծ էն")
        self.play(FadeIn(mark), FadeIn(premise), run_time=0.8)
        pair = self.pair(ax, 4, 5)
        self.until_phrase("Երկու ուշ անդամ էլ այդ շերտում են")
        self.play(FadeIn(pair), Wiggle(pair[1]), run_time=0.9)
        self.finish_beat()

        self.beat("triangle")
        equality = self.lower(tex(r"x_n-x_m=(x_n-a)+(a-x_m)", 40), -1.35)
        inequality = self.lower(tex(r"|x_n-x_m|\le |x_n-a|+|a-x_m|", 40), -2.2)
        result = self.lower(MathTex(r"<", r"\frac{\varepsilon}{2}", r"+", r"\frac{\varepsilon}{2}", r"=", r"\varepsilon",
                                        font_size=42, color=INK), -3.15)
        for i in (1, 3, 5):
            result[i].set_color(ORANGE)
        self.until_phrase("ավելացնենք և հանենք ա-ն")
        self.play(FadeOut(premise), FadeIn(equality), run_time=0.7)
        self.until_phrase("Եռանկյան անհավասարությամբ")
        self.play(FadeIn(inequality), run_time=0.7)
        self.play(Circumscribe(inequality, color=INK, buff=0.1), run_time=0.8)
        self.until_phrase("Ամեն գումարելի փոքր է էպսիլոնի կեսից")
        self.play(FadeIn(VGroup(*result[:4])), Wiggle(measure), run_time=0.9)
        self.until_phrase("գումարը փոքր է էպսիլոնից")
        self.play(FadeIn(VGroup(*result[4:])), Indicate(pair[4][0], color=ORANGE), run_time=0.8)
        self.until_phrase("Ստացանք ֆունդամենտալության պայմանը")
        self.play(Circumscribe(result, color=ORANGE, buff=0.1), run_time=0.8)
        self.finish_beat()

    # Beats 11-13: fix one late term, include the finite prefix, then use the preceding video's lemma.
    def bounded_and_subsequence(self, head):
        ax = self.ax
        self.beat("bounded_tail")
        self.until_phrase("Հիմա բավարարությունը")
        self.fade_all(keep=[head, ax, self.deco])
        pts = self.dots(ax, example)
        fundamental = self.panel(label("ֆունդամենտալ", 26, BLUE), 2.0)
        self.until_phrase("հաջորդականությունը ֆունդամենտալ է")
        self.play(FadeIn(pts), FadeIn(fundamental), run_time=0.7)
        eps0 = self.panel(MathTex(r"\varepsilon_0>0", font_size=36, color=ORANGE), 1.25)
        mark = self.n_marker(ax, 3, Y0, Y1)
        self.until_phrase("Ֆիքսենք դրական էպսիլոն զրո")
        self.play(FadeIn(eps0), run_time=0.5)
        self.until_phrase("ընտրենք համապատասխան մեծ էն")
        self.play(FadeIn(mark), run_time=0.6)
        fixed = VGroup(self.ring(pts[3]), tex(r"x_{n'}", 30, BLUE).next_to(pts[3], UP, buff=0.2))
        self.until_phrase("Ֆիքսենք նաև մեծ էն-ից մեծ էն շտրիխ համարը")
        self.play(FadeIn(fixed), run_time=0.7)
        self.play(Wiggle(fixed[0]), run_time=0.7)
        lo, hi = example(4) - 0.6, example(4) + 0.6
        tail_band = self.strip(ax, lo, hi)
        radius = self.measure(ax, example(4), hi, r"\varepsilon_0", x=30)
        radius[1].next_to(radius[0], UP, buff=0.18)
        rule = self.lower(MathTex(r"n>N:\quad", r"x_{n'}-", r"\varepsilon_0", r"<x_n<x_{n'}+", r"\varepsilon_0",
                                  font_size=38, color=BLUE))
        rule[2].set_color(ORANGE)
        rule[4].set_color(ORANGE)
        self.until_phrase("ֆիքսված անդամի էպսիլոն զրո շրջակայքում են")
        self.play(FadeIn(tail_band), FadeIn(radius), FadeIn(rule), run_time=0.9)
        self.finish_beat()

        self.beat("bounded_all")
        prefix = VGroup(*[self.ring(p, INK) for p in pts[:3]])
        self.until_phrase("Մինչև մեծ էն մնում են վերջավոր քանակով անդամներ")
        self.play(FadeIn(prefix), FadeOut(radius), FadeOut(rule), run_time=0.7)
        low = self.lower(MathTex(r"m=\min\{x_{n'}-", r"\varepsilon_0", r",x_1,x_2,\ldots,", r"x_N", r"\}",
                                 font_size=36, color=INK), -1.35)
        high = self.lower(MathTex(r"M=\max\{x_{n'}+", r"\varepsilon_0", r",x_1,x_2,\ldots,", r"x_N", r"\}",
                                  font_size=36, color=INK), -2.15)
        for formula in (low, high):
            formula[1].set_color(ORANGE)
            formula[3].set_color(BLUE)
        lower_edge = min(lo, *[example(k) for k in range(1, 4)])
        upper_edge = max(hi, *[example(k) for k in range(1, 4)])
        lower_line = VGroup(Line(ax.c2p(0, lower_edge), ax.c2p(41, lower_edge), color=INK, stroke_width=3),
                            tex("m", 30, INK).next_to(ax.c2p(0, lower_edge), LEFT, buff=0.15))
        # Remove the two y tick labels when m and M take their places at the true bounding heights.
        upper_line = VGroup(Line(ax.c2p(0, upper_edge), ax.c2p(41, upper_edge), color=INK, stroke_width=3),
                            tex("M", 30, INK).next_to(ax.c2p(0, upper_edge), LEFT, buff=0.15))
        self.until_phrase("Ստորին եզրը վերցնենք")
        self.play(FadeOut(VGroup(self.deco[4], self.deco[5])), FadeIn(low), FadeIn(lower_line), run_time=0.8)
        self.play(Circumscribe(low, color=INK, buff=0.08), run_time=0.7)
        self.until_phrase("Վերին եզրը")
        self.play(FadeIn(high), FadeIn(upper_line), run_time=0.8)
        bounded = self.lower(tex(r"m\le x_n\le M\qquad(\forall n\in\mathbb{N})", 38, BLUE), -3.0)
        self.until_phrase("Այս երկու թվի միջև են արդեն բոլոր անդամները")
        self.play(FadeIn(bounded), Indicate(pts, color=BLUE, scale_factor=1.12), run_time=0.9)
        self.finish_beat()

        self.beat("subsequence")
        self.until_phrase("կիրառենք նախորդ դասի Բոլցանո-Վայերշտրասի լեմման")
        self.play(FadeOut(low), FadeOut(high), FadeOut(bounded), FadeOut(prefix), FadeOut(fixed),
                  FadeOut(tail_band), FadeOut(lower_line), FadeOut(upper_line), FadeOut(mark),
                  FadeOut(fundamental), FadeOut(eps0), run_time=0.7)
        lemma = self.lower(VGroup(label("սահմանափակ", 28, BLUE), tex(r"\Rightarrow\ \exists x_{n_k}\to c", 38, BLUE))
                           .arrange(RIGHT, buff=0.3), -1.4)
        rings = VGroup(*[self.ring(pts[k - 1]) for k in range(2, 41, 2)])
        self.until_phrase("կարելի է ընտրել զուգամետ ենթահաջորդականություն")
        self.play(FadeIn(lemma), LaggedStart(*[FadeIn(r) for r in rings], lag_ratio=0.05), run_time=1.4)
        c_line = VGroup(DashedLine(ax.c2p(0, 2), ax.c2p(41, 2), color=INK, stroke_width=3),
                       tex("c", 30, INK).next_to(ax.c2p(0, 2), LEFT, buff=0.15))
        towards = VGroup(*[Arrow(ax.c2p(k, example(k)) + UP * 0.32, ax.c2p(k, 2), color=BLUE,
                                buff=0.02, stroke_width=3, max_tip_length_to_length_ratio=0.25) for k in (10, 20, 30)])
        self.until_phrase("Նրա սահմանը նշանակենք ցե")
        self.play(FadeIn(c_line), *[GrowArrow(a) for a in towards], run_time=0.8)
        picks = VGroup(*[tex(s, 36, BLUE) for s in (r"n_1=2", r"n_2=4", r"n_3=6")]).arrange(RIGHT, buff=0.8)
        self.lower(picks, -2.6)
        self.until_phrase("էն մեկը երկու է")
        self.play(FadeIn(picks[0]), Wiggle(rings[0]), run_time=0.6)
        self.until_phrase("էն երկուսը՝ չորս")
        self.play(FadeIn(picks[1]), Wiggle(rings[1]), run_time=0.6)
        self.until_phrase("էն երեքը՝ վեց")
        self.play(FadeIn(picks[2]), Wiggle(rings[2]), run_time=0.6)
        self.finish_beat()
        self.sub_objects = VGroup(lemma, rings, c_line, towards, picks)

    # Beats 14-15: the book fixes n and lets k go to infinity, giving <= eps, then uses arbitrariness.
    def transfer_and_conclude(self, head):
        ax = self.ax
        self.beat("transfer")
        mark = self.n_marker(ax, 3, Y0, Y1)
        epick = self.panel(ctex(r"\varepsilon>0", 36), 2.0)
        self.until_phrase("Վերցնենք կամայական դրական էպսիլոն")
        self.play(FadeOut(self.sub_objects[0]), FadeOut(self.sub_objects[3]), FadeOut(self.sub_objects[4]),
                  FadeIn(epick), run_time=0.6)
        self.until_phrase("ընտրենք մեծ էն")
        self.play(FadeIn(mark), run_time=0.6)
        pair = self.pair(ax, 9, 10, symbolic=True)
        pair[2][1].become(tex(r"x_{n_k}", 28, BLUE).next_to(pair[0][1], UP, buff=0.18))
        formula = self.lower(ctex(r"n,n_k>N\quad\Rightarrow\quad |x_n-x_{n_k}|<\varepsilon\qquad(4.1)", 38), -1.45)
        self.until_phrase("Էն և էն կա համարները մեծ էն-ից մեծ վերցնելիս")
        self.play(FadeIn(pair), FadeIn(formula), run_time=0.8)
        fixed = self.panel(label("ֆիքսված համար", 24, BLUE), 1.2)
        self.until_phrase("էն-ը ֆիքսենք")
        self.play(FadeIn(fixed), Wiggle(pair[1][0]), run_time=0.8)
        k_infty = self.lower(tex(r"k\to\infty,\qquad x_{n_k}\to c", 38, BLUE), -2.4)
        self.until_phrase("կա-ն ձգտեցնենք անվերջության")
        self.play(FadeIn(k_infty), run_time=0.6)
        for nk in (20, 40):
            target = self.pair(ax, 9, nk)
            target[2][1].become(tex(r"x_{n_k}", 28, BLUE).next_to(target[0][1], UP, buff=0.18))
            self.play(Transform(pair, target), run_time=0.8)
        limit = self.lower(ctex(r"n>N\quad\Rightarrow\quad |x_n-c|\le\varepsilon", 42), -3.3)
        self.until_phrase("մնում է ոչ խիստ անհավասարություն")
        self.play(FadeIn(limit), run_time=0.7)
        self.play(Circumscribe(limit, color=ORANGE, buff=0.1), run_time=0.8)
        self.finish_beat()

        self.beat("sufficiency")
        all_n = self.panel(ctex(r"\forall n>N", 36), 0.45)
        self.until_phrase("մեծ էն-ից մեծ բոլոր համարների համար")
        self.play(FadeIn(all_n), Wiggle(all_n), run_time=0.7)
        half = self.lower(MathTex(r"|x_n-c|\le", r"\frac{\varepsilon}{2}", r"<", r"\varepsilon", font_size=46, color=INK), -2.2)
        half[1].set_color(ORANGE)
        half[3].set_color(ORANGE)
        self.until_phrase("պայմանը կիրառենք էպսիլոնի կեսով")
        self.play(FadeOut(formula), FadeOut(k_infty), FadeOut(limit), FadeOut(pair),
                  Transform(mark, self.n_marker(ax, 7, Y0, Y1)), FadeIn(VGroup(*half[:2])), run_time=1.0)
        band = self.band(ax, 2, 0.6)
        radius = self.measure(ax, 2, 2.6, r"\varepsilon", x=30)
        radius[1].next_to(radius[0], UP, buff=0.18)
        self.until_phrase("հեռավորությունը փոքր կլինի էպսիլոնից")
        self.play(FadeIn(VGroup(*half[2:])), FadeIn(band), FadeIn(radius), run_time=0.8)
        answer = self.lower(tex(r"x_n\longrightarrow c", 48, BLUE), -3.25)
        self.until_phrase("ամբողջ հաջորդականությունը ձգտում է ցե-ին")
        self.play(FadeIn(answer), run_time=0.7)
        self.play(Circumscribe(answer, color=BLUE), run_time=0.9)
        self.finish_beat()

    # Beats 16-19: harmonic sums; a concrete four-term block, arbitrary late blocks, any candidate center.
    def harmonic_example(self, head):
        self.beat("harmonic")
        self.until_phrase("Գրքի օրինակը դիտարկենք")
        self.fade_all(keep=[head])
        ax, deco, pts = self.axes_view(harmonic_view=True)
        self.play(Create(ax), FadeIn(deco), run_time=0.6)
        rows = [tex(r"x_1=1", 36, BLUE), tex(r"x_2=1+1/2", 36, BLUE), tex(r"x_3=1+1/2+1/3", 36, BLUE)]
        table = self.lower(VGroup(*rows).arrange(RIGHT, buff=0.5), -1.45)
        self.until_phrase("Իքս մեկը մեկ է")
        self.play(FadeIn(rows[0]), FadeIn(pts[0]), run_time=0.6)
        self.until_phrase("իքս երկուսը՝ մեկ գումարած մեկ երկրորդ")
        self.play(FadeIn(rows[1]), FadeIn(pts[1]), run_time=0.6)
        self.until_phrase("իքս երեքը՝ դրան գումարած մեկ երրորդ")
        self.play(FadeIn(rows[2]), FadeIn(pts[2]), run_time=0.6)
        definition = self.lower(tex(r"x_n=1+\frac12+\cdots+\frac1n", 42, BLUE), -2.55)
        self.until_phrase("Ընդհանուր անդամը")
        self.play(FadeIn(definition), LaggedStart(*[FadeIn(p) for p in pts[3:]], lag_ratio=0.04), run_time=1.2)
        increments = self.panel(tex(r"x_{n+1}-x_n", 32, BLUE), 2.05)
        small = self.panel(tex(r"=\frac1{n+1}\to0", 32, BLUE), 1.15)
        self.until_phrase("Հարևան անդամների տարբերությունը ձգտում է զրոյի")
        self.play(FadeIn(increments), FadeIn(small), run_time=0.8)
        question = self.lower(label("Ֆունդամենտա՞լ է", 30, ORANGE), -3.45)
        self.until_phrase("Արդյո՞ք հաջորդականությունը ֆունդամենտալ է")
        self.play(FadeIn(question), Wiggle(question), run_time=0.8)
        self.finish_beat()

        self.beat("block")
        block = fit(tex(r"x_{2n}-x_n=\frac1{n+1}+\cdots+\frac1{2n}", 42, BLUE), 12.2).move_to([0, 2.45, 0])
        self.until_phrase("Համեմատենք էն և կրկնակի էն համարներով անդամները")
        self.fade_all(keep=[head])
        self.play(FadeIn(block), run_time=0.6)
        count = self.lower(label("գումարելիների քանակը", 26, BLUE), -2.6)
        count = VGroup(count, tex("n", 36, BLUE).next_to(count, RIGHT, buff=0.2))
        self.until_phrase("Տարբերության մեջ էն գումարելի կա")
        self.play(FadeIn(count), run_time=0.6)
        bars_ax = Axes(x_range=[0, 5, 1], y_range=[0, 0.24, 0.1], x_length=7.6, y_length=2.4,
                       tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.1, 0.5, 0])
        bars, fractions = VGroup(), VGroup()
        for i, k in enumerate(range(5, 9), start=1):
            base, top = bars_ax.c2p(i, 0), bars_ax.c2p(i, 1 / k)
            bars.add(Rectangle(width=0.7, height=top[1] - base[1], stroke_color=BLUE,
                               fill_color=BLUE, fill_opacity=0.35, stroke_width=3).move_to((base + top) / 2))
            fractions.add(tex(rf"\frac1{{{k}}}", 32, BLUE).next_to(base, DOWN, buff=0.15))
        n4 = self.panel(tex("n=4", 38, BLUE), 1.2)
        self.until_phrase("Վերցնենք էն-ը չորս")
        self.play(Create(bars_ax), FadeIn(bars), FadeIn(fractions), FadeIn(n4), run_time=1.0)
        floor = VGroup(Line(bars_ax.c2p(0, 1 / 8), bars_ax.c2p(5, 1 / 8), color=ORANGE, stroke_width=4),
                       tex(r"\frac18", 30, ORANGE).next_to(bars_ax.c2p(0, 1 / 8), LEFT, buff=0.18))
        result = self.lower(tex(r"x_8-x_4>4\cdot\frac18=\frac12", 40, ORANGE), -2.25)
        self.until_phrase("Ամեն գումարելի առնվազն մեկ ութերորդ է")
        self.play(FadeIn(floor), Indicate(bars[:3], color=ORANGE, scale_factor=1.05), run_time=0.8)
        self.until_phrase("գումարը մեծ է մեկ երկրորդից")
        self.play(FadeIn(result), Wiggle(result), FadeOut(count), run_time=0.8)
        general = self.lower(tex(r"n\ge2:\quad x_{2n}-x_n>n\cdot\frac1{2n}=\frac12", 38, ORANGE), -2.25)
        self.until_phrase("խիստ նշանը ճիշտ է էն-ը երկուսից սկսած")
        self.play(FadeOut(result), FadeIn(general), run_time=0.7)
        edge = self.lower(tex(r"n=1:\quad x_2-x_1=\frac12", 32, MUTED), -3.3)
        self.until_phrase("մեկի դեպքում հավասարություն է")
        self.play(FadeIn(edge), Circumscribe(edge, color=MUTED, buff=0.08), run_time=0.8)
        self.finish_beat()

        self.beat("no_cutoff")
        self.until_phrase("Վերցնենք էպսիլոնը մեկ երկրորդ")
        self.fade_all(keep=[head])
        self.play(Create(ax), FadeIn(deco), FadeIn(pts), run_time=0.7)
        eps = self.panel(ctex(r"\varepsilon=1/2", 36), 2.0)
        self.play(FadeIn(eps), run_time=0.4)
        mark = self.harmonic_marker(ax, 2)
        nr = self.panel(tex("N=2", 36, RED), 1.25)
        self.until_phrase("Ինչ մեծ էն էլ առաջարկենք")
        self.play(FadeIn(mark), FadeIn(nr), run_time=0.7)
        pair = self.pair(ax, 3, 6, harmonic, color=BLUE, column=16)
        indices = self.panel(tex(r"n=3,\ m=6", 32, BLUE), 0.45)
        self.until_phrase("ընտրենք դրանից մեծ և առնվազն երկու էն")
        self.play(FadeIn(pair), FadeIn(indices), run_time=0.8)
        failure = self.lower(ctex(r"n,2n>N,\qquad |x_{2n}-x_n|>1/2=\varepsilon", 40), -1.6)
        self.until_phrase("անդամների տարբերությունը մեծ է մեկ երկրորդից")
        self.play(Transform(pair, self.pair(ax, 3, 6, harmonic, color=RED, column=16)), FadeIn(failure),
                  Circumscribe(nr, color=RED), run_time=0.9)
        self.until_phrase("Մեծ էն-ը տեղափոխելը չի օգնում")
        # The cutoffs and their new witnesses are discrete, so only these three readouts are compiled.
        for cutoff in (4, 8):
            n = cutoff + 1
            new_nr = self.panel(tex(f"N={cutoff}", 36, RED), 1.25)
            new_indices = self.panel(tex(rf"n={n},\ m={2*n}", 32, BLUE), 0.45)
            self.play(Transform(mark, self.harmonic_marker(ax, cutoff)), FadeOut(nr), FadeIn(new_nr),
                      FadeOut(indices), FadeIn(new_indices), Transform(pair, self.pair(ax, n, 2*n, harmonic, color=RED, column=16)),
                      run_time=1.1)
            nr, indices = new_nr, new_indices
        verdict = self.lower(label("ֆունդամենտալ չէ", 30, RED), -2.8)
        self.until_phrase("Հաջորդականությունը ֆունդամենտալ չէ")
        self.play(FadeIn(verdict), Wiggle(verdict), run_time=0.9)
        self.finish_beat()

        self.beat("no_candidate")
        candidate = ValueTracker(2.9)
        cb = always_redraw(lambda: self.strip(ax, candidate.get_value() - 0.25, candidate.get_value() + 0.25, end=21))
        center_line = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(0, candidate.get_value()), ax.c2p(21, candidate.get_value()), color=INK, stroke_width=2),
            tex("a", 30, INK).next_to(ax.c2p(0, candidate.get_value()), LEFT, buff=0.15)))
        ask = self.lower(tex(r"a\in\mathbb{R}\ ?", 42, INK), -2.8)
        self.until_phrase("Կարո՞ղ է որևէ ա թիվ լինել վերջավոր սահմանը")
        self.play(FadeOut(verdict), FadeOut(mark), FadeOut(nr), FadeOut(indices), FadeOut(deco[6]), FadeIn(ask), run_time=0.7)
        width = always_redraw(lambda: self.measure(ax, candidate.get_value() - 0.25, candidate.get_value() + 0.25,
                                                   r"\frac12", x=21))
        radius = self.panel(tex(r"|x_n-a|<1/4", 34, ORANGE), 1.2)
        radius_arrow = always_redraw(lambda: self.measure(ax, candidate.get_value(), candidate.get_value()+0.25,
                                                         r"1/4", x=5))
        self.until_phrase("Ա-ի շուրջ մեկ չորրորդ շառավղով շերտի")
        self.play(FadeIn(cb), FadeIn(center_line), FadeIn(radius), FadeIn(radius_arrow), run_time=0.8)
        self.until_phrase("լայնությունը մեկ երկրորդ է")
        self.play(FadeIn(width), run_time=0.6)
        self.until_phrase("ինչ կենտրոն էլ ընտրենք")
        self.play(candidate.animate.set_value(3.2), run_time=0.75)
        self.play(candidate.animate.set_value(3.6), run_time=0.75)
        self.play(candidate.animate.set_value(2.7), run_time=0.75)
        no_finite = self.lower(label("Վերջավոր սահման գոյություն չունի", 30, RED), -2.8)
        self.until_phrase("Վերջավոր սահման գոյություն չունի")
        self.play(FadeOut(ask), FadeIn(no_finite), Wiggle(pair[1]), run_time=0.9)
        grow = VGroup(*[Arrow(ax.c2p(k, float(harmonic(k))), ax.c2p(k+3, float(harmonic(k+3))), buff=0.03,
                             color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.2) for k in (5, 10, 15)])
        self.until_phrase("Գումարներն աճում են")
        self.play(FadeOut(cb), FadeOut(center_line), FadeOut(width), FadeOut(pair), FadeOut(radius), FadeOut(radius_arrow),
                  *[GrowArrow(a) for a in grow], run_time=0.9)
        infinity = self.lower(VGroup(label("Թեորեմ 2.1", 26, MUTED), tex(r"x_n\to+\infty", 44, BLUE))
                              .arrange(RIGHT, buff=0.35), -3.5)
        self.until_phrase("ձգտում են պլյուս անվերջության")
        self.play(FadeIn(infinity), Circumscribe(infinity, color=BLUE), run_time=0.8)
        self.finish_beat()

    def harmonic_marker(self, ax, cutoff):
        lo, hi = ax.c2p(cutoff, Y0), ax.c2p(21, 3.9)
        return VGroup(Rectangle(width=hi[0]-lo[0], height=hi[1]-lo[1], stroke_width=0,
                                fill_color=BLUE, fill_opacity=0.1).move_to((lo+hi)/2),
                      DashedLine(lo, ax.c2p(cutoff, 3.9), color=BLUE, stroke_width=3),
                      tex("N", 30, BLUE).next_to(ax.c2p(cutoff, 3.9), RIGHT, buff=0.08).shift(DOWN*0.2))

    # Beat 20: the final card remains in the scene.
    def closing_card(self, head):
        self.beat("closing")
        first = VGroup(label("վերջավոր սահման", 30, BLUE), tex(r"\Longleftrightarrow", 42),
                       label("ֆունդամենտալություն", 30, BLUE)).arrange(RIGHT, buff=0.3)
        second = MathTex(r"\forall", r"\varepsilon", r">0\ \exists", r"N", r":\ \forall n,m>", r"N",
                         r",\quad |x_n-x_m|<", r"\varepsilon", font_size=38, color=INK)
        for i in (1, 7):
            second[i].set_color(ORANGE)
        for i in (3, 5):
            second[i].set_color(BLUE)
        bridge = VGroup(label("սահմանափակ", 26, BLUE), tex(r"\Rightarrow x_{n_k}\to c", 38, BLUE),
                        tex(r"\Rightarrow x_n\to c", 38, BLUE))
        bridge.arrange(RIGHT, buff=0.3)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(first, second, bridge, src).arrange(DOWN, buff=0.6).move_to([0, 0.2, 0])
        fit(body, 12.3)
        frame = RoundedRectangle(width=body.width+0.65, height=body.height+0.65, corner_radius=0.15,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        self.until_phrase("Ամփոփենք")
        self.fade_all(keep=[head])
        self.play(FadeIn(frame), FadeIn(src), run_time=0.6)
        self.until_phrase("վերջավոր սահմանի գոյությունը համարժեք է ֆունդամենտալությանը")
        self.play(FadeIn(first), run_time=0.7)
        self.play(Circumscribe(first, color=BLUE, buff=0.12), run_time=0.8)
        self.until_phrase("Ամեն էպսիլոնի համար ընտրում ենք մեծ էն")
        self.play(FadeIn(second), run_time=0.7)
        self.play(Wiggle(VGroup(second[1], second[3]), scale_value=1.3), run_time=0.8)
        self.until_phrase("համեմատում դրանից հետո ցանկացած երկու անդամ")
        self.play(Circumscribe(VGroup(*second[4:]), color=ORANGE, buff=0.1), run_time=0.8)
        self.until_phrase("սահմանափակություն")
        self.play(FadeIn(bridge[0]), run_time=0.5)
        self.until_phrase("զուգամետ ենթահաջորդականություն")
        self.play(FadeIn(bridge[1]), run_time=0.6)
        self.until_phrase("ամբողջ հաջորդականության զուգամիտություն")
        self.play(FadeIn(bridge[2]), run_time=0.5)
        self.play(Circumscribe(bridge, color=BLUE, buff=0.1), run_time=0.8)
        self.finish_beat()
        self.wait(3)
