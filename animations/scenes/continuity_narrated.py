"""Narrated continuity at a point (Musoyan, part 1, 3.1.1-3.1.3; printed pages 67-70).

A changed point of x squared; an eps-delta search that fails before succeeding, including a narrower band;
Cauchy's definition linked clause by clause to the picture, the limit and Heine forms, isolated points and C(X).
Theorem 1.1 and the book's arithmetic proof; polynomials, rational functions, the exponential and sine with the
book's identities; one-sided continuity, theorem 1.2, the book's one-sided discontinuity terminology, sign and
integer part. The square and the two schematic curves illustrate the definitions, rather than add book examples.

Steps (from animations/, after narration review):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/continuity.hy.json \
        media/narration/continuity/
    uv run python tools/soften_breaths.py media/narration/continuity/
    uv run python tools/level_narration.py media/narration/continuity/
    uv run python tools/render_check.py scenes/continuity_narrated.py ContinuityNarrated
    uv run python tools/render_check.py scenes/continuity_narrated.py ContinuityNarrated --quality f --strict
Twenty Armenian beats, about 7.4 minutes at 700 characters/minute; actual length follows the future clips.
No rendering or synthesis is required for the syntax, language and literal-anchor checks.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, GrowFromCenter, Indicate, LaggedStart, Line, MathTex, NumberLine,
    Rectangle, RoundedRectangle, SurroundingRectangle, Transform, ValueTracker, VGroup, Wiggle,
    always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from function_limit_narrated import FunctionLimitNarrated, dec, step  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 3.1.1-3.1.3"
PANEL_X = 5.2


def square(x):
    return np.asarray(x) ** 2


def square_error(delta):
    """Supremum of |x^2-1| for |x-1|<delta, for the positive windows used here.

    The supremum is not attained: equality with eps would also suffice on the open window.
    """
    return delta * (2 + delta)


class ContinuityNarrated(FunctionLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "continuity"

    # Fixed layout: plot x=-5.4..2.6, panel x=3.6..6.8, lower statements y=-1.3..-3.45.
    # Curve/tick labels use data coordinates; panel labels never sit on an axis-end name.
    def axes(self, xr, yr, xticks=(), yticks=()):
        ax = Axes(x_range=xr, y_range=yr, x_length=8.0, y_length=3.15, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.4, 1.0, 0])
        deco = VGroup(tex("x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.13))
        for value, text in xticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(value, yr[0]), DOWN, buff=0.13))
        for value, text in yticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(xr[0], value), LEFT, buff=0.15))
        return ax, deco

    def panel(self, mob, y, width=3.2):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def bottom(self, mob, y=-1.8, width=12.4):
        return fit(mob, width).move_to([0, y, 0])

    def replace_view(self, head, *new):
        """Cross-fade old and new content in one play: transitions never leave a blank plot."""
        old = [m for m in self.mobjects if m is not head]
        self.play(*[FadeOut(m) for m in old], *[FadeIn(m) for m in new], run_time=0.75)

    def hole(self, point, color=BLUE):
        return Circle(radius=0.075, color=color, stroke_width=3).set_fill(BG, opacity=1).move_to(point)

    def halo(self, mob, color=RED):
        return mob.copy().set_stroke(color, width=22, opacity=0.30)

    def active(self, piece, gloss, frame=None, link=None, color=INK):
        """Reveal a whole reading clause, with a moving frame and a gloss under that clause."""
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.18)
        box = SurroundingRectangle(piece, color=color, buff=0.10, stroke_width=3)
        anims = [FadeIn(piece), FadeIn(word), Create(box) if frame is None else Transform(frame, box)]
        if link is not None:
            anims.append(Circumscribe(link, color=color, buff=0.06, stroke_width=4))
        self.play(*anims, run_time=0.75)
        return box if frame is None else frame, word

    def square_view(self, symbolic=False):
        xticks = ((0, "0"),) if symbolic else ((0, "0"), (1, "1"))
        ax, deco = self.axes([0, 1.6, 1], [0, 2.65, 1], xticks, ((1, "1"), (2, "2")))
        curve = ax.plot(square, x_range=[0, 1.6], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=x^2", 38, BLUE), 2.1)
        point = Dot(ax.c2p(1, 1), radius=0.08, color=BLUE)
        return ax, deco, curve, name, point

    def near_window(self, ax, delta, x0=1, yr=(0, 2.65)):
        lo, hi = ax.c2p(x0 - delta, yr[0]), ax.c2p(x0 + delta, yr[1])
        shade = Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0,
                          fill_color=BLUE, fill_opacity=0.13).move_to((lo + hi) / 2)
        edges = VGroup(*[DashedLine(ax.c2p(x0 + s * delta, yr[0]), ax.c2p(x0 + s * delta, yr[1]),
                                   color=BLUE, stroke_width=2, dash_length=0.10) for s in (-1, 1)])
        return VGroup(shade, edges)

    def delta_measure(self, ax, delta):
        arrows = VGroup(*[Arrow(ax.c2p(1, 0), ax.c2p(1 + s * delta, 0), buff=0,
                                color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.22)
                         for s in (-1, 1)])
        # Only one label, so very small deltas cannot make two labels collide.
        name = tex(r"\delta", 30, BLUE).next_to(ax.c2p(1 + delta, 0), DOWN, buff=0.18)
        return VGroup(arrows, name)

    def eps_measure(self, ax, eps):
        arrow = DoubleArrow(ax.c2p(1.48, 1), ax.c2p(1.48, 1 + eps), color=ORANGE,
                            buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.20)
        name = tex(r"\varepsilon", 30, ORANGE).next_to(arrow, RIGHT, buff=0.12)
        return VGroup(arrow, name)

    def square_judged(self, ax, delta, eps):
        """Exact band crossings split the curve; failures are thick red and retain a red halo."""
        left, right = 1 - delta, 1 + delta
        roots = (np.sqrt(max(0, 1 - eps)), np.sqrt(1 + eps))
        cuts = sorted({left, right, *[r for r in roots if left < r < right]})
        out = VGroup()
        for a, b in zip(cuts[:-1], cuts[1:]):
            bad = abs(((a + b) / 2) ** 2 - 1) >= eps
            part = ax.plot(square, x_range=[a, b], color=RED if bad else BLUE,
                           stroke_width=10 if bad else 6)
            if bad:
                out.add(self.halo(part))
            out.add(part)
        return out

    def construct(self):
        head = title("Ֆունկցիայի անընդհատությունը")
        self.add(head)
        # Each next section cross-fades its own first named picture; the last card stays.
        self.game(head)
        self.definitions(head)
        self.heine(head)
        self.isolated(head)
        self.arithmetic(head)
        self.book_examples(head)
        self.one_sided(head)
        self.breaks(head)
        self.sign_example(head)
        self.floor_example(head)
        self.closing_card(head)

    def game(self, head):
        self.beat("hook")
        ax, deco, curve, name, point = self.square_view()
        self.until_phrase("Սա քառակուսի ֆունկցիայի գրաֆիկն է")
        self.play(Create(ax), FadeIn(deco), run_time=0.65)
        self.play(Create(curve), FadeIn(name), FadeIn(point), run_time=1.0)
        punctured = VGroup(ax.plot(square, x_range=[0, 0.985], color=BLUE, stroke_width=4),
                           ax.plot(square, x_range=[1.015, 1.6], color=BLUE, stroke_width=4))
        hole = self.hole(ax.c2p(1, 1))
        wrong = Dot(ax.c2p(1, 2), radius=0.09, color=RED)
        wrong_name = self.panel(tex(r"f(1)=2", 38, RED), 2.1)
        self.until_phrase("Մեկ կետի արժեքը դարձնենք երկու")
        self.play(FadeOut(curve), FadeOut(point), FadeOut(name), FadeIn(punctured), FadeIn(hole),
                  FadeIn(wrong), FadeIn(wrong_name), run_time=0.8)
        self.until_phrase("Մոտակա արժեքները շարունակում են ձգտել մեկի")
        approach = VGroup(*[Arrow(ax.c2p(x, x * x), ax.c2p(1 + s * 0.04, (1 + s * 0.04) ** 2),
                                  color=BLUE, buff=0.04, stroke_width=4,
                                  max_tip_length_to_length_ratio=0.15) for x, s in ((0.65, -1), (1.35, 1))])
        self.play(*[GrowArrow(a) for a in approach], run_time=0.9)
        mismatch = self.bottom(tex(r"\lim_{x\to1}f(x)=1\ne2=f(1)", 44, RED), -1.8)
        self.until_phrase("սահմանն այլևս չի համընկնում ֆունկցիայի արժեքին")
        self.play(FadeIn(mismatch), Circumscribe(wrong, Circle, color=RED, buff=0.12), run_time=0.85)
        self.play(Wiggle(mismatch, scale_value=1.08), run_time=0.8)
        self.finish_beat()

        self.beat("eps_band")
        self.until_phrase("Վերականգնենք մեկ արժեքը")
        self.play(FadeOut(wrong), FadeOut(wrong_name), FadeOut(hole), FadeOut(punctured), FadeOut(mismatch),
                  FadeOut(approach), FadeIn(curve), FadeIn(point), FadeIn(name), run_time=0.7)
        eps, delta = ValueTracker(0.5), ValueTracker(0.5)
        eb = always_redraw(lambda: self.band(ax, 1, eps.get_value(), 0, 1.6))
        em = always_redraw(lambda: self.eps_measure(ax, eps.get_value()))
        er = always_redraw(lambda: self.panel(tex(rf"\varepsilon={dec(step(eps.get_value(), 0.01))}",
                                                  36, ORANGE), 1.15))
        requirement = self.bottom(MathTex(r"|f(x)-f(1)|<", r"\varepsilon", font_size=42, color=INK), -1.8)
        requirement[1].set_color(ORANGE)
        self.until_phrase("տարբերվեն էպսիլոնից ավելի փոքր չափով")
        self.play(FadeIn(eb), FadeIn(em), FadeIn(requirement), run_time=0.9)
        self.until_phrase("Նարնջագույն շերտն այդ պահանջն է պատկերում")
        self.play(Circumscribe(eb, color=ORANGE, buff=0.03), run_time=0.9)
        self.until_phrase("Վերցնենք էպսիլոնը մեկ երկրորդ")
        self.play(FadeIn(er), run_time=0.6)
        self.play(Circumscribe(er, color=ORANGE), run_time=0.8)
        self.finish_beat()

        self.beat("delta_search")
        wb = always_redraw(lambda: self.near_window(ax, delta.get_value()))
        dm = always_redraw(lambda: self.delta_measure(ax, delta.get_value()))
        judged = always_redraw(lambda: self.square_judged(ax, delta.get_value(), eps.get_value()))
        dr = always_redraw(lambda: self.panel(
            tex(rf"\delta={dec(step(delta.get_value(), 0.01))}", 36,
                RED if square_error(delta.get_value()) > eps.get_value() else BLUE), 0.35))
        self.until_phrase("մեկից դելտայից փոքր հեռավորության վրա")
        # The old tick at 1 would collide with the delta label when the window becomes very narrow.
        self.play(FadeOut(deco[2]), FadeIn(wb), FadeIn(dm), run_time=0.8)
        self.until_phrase("բոլոր իքսերի արժեքները պետք է շերտի մեջ լինեն")
        self.play(FadeIn(judged), run_time=0.75)
        self.until_phrase("Դելտա մեկ երկրորդը մեծ է")
        self.play(FadeIn(dr), Circumscribe(dr, color=RED), run_time=0.8)
        # Circumscribe works on an always_redraw group; Wiggle would be overwritten by its updater.
        self.play(Circumscribe(judged, color=RED, buff=0.05), run_time=0.9)
        self.until_phrase("Փոքրացնենք դելտան մինչև մեկ հինգերորդ")
        self.play(delta.animate.set_value(0.2), run_time=2.2)
        self.play(Circumscribe(dr, color=BLUE), run_time=0.8)
        self.finish_beat()

        self.beat("shrink")
        self.until_phrase("Էպսիլոնը փոքրացնենք մինչև մեկ տասներորդ")
        self.play(eps.animate.set_value(0.1), run_time=1.4)
        self.until_phrase("Հին դելտան այլևս հարմար չէ")
        self.play(Circumscribe(dr, color=RED, stroke_width=5), run_time=0.9)
        self.play(Circumscribe(judged, color=RED, stroke_width=5, buff=0.06), run_time=0.9)
        self.until_phrase("Փնտրենք ավելի փոքր դելտա՝ մեկ քսանհինգերորդ")
        self.play(delta.animate.set_value(0.04), run_time=2.2)
        self.until_phrase("ներառյալ հենց կետի արժեքը")
        self.play(Circumscribe(point, Circle, color=BLUE, buff=0.14), Wiggle(point, scale_value=1.8), run_time=1.0)
        self.finish_beat()
        self.ax, self.point, self.eb, self.wb = ax, point, eb, wb
        self.game_extras = VGroup(requirement, em, dm)

    def definitions(self, head):
        self.beat("cauchy")
        context = self.panel(tex(r"f:X\to\mathbb R,\quad x_0\in X", 30), -0.55)
        self.until_phrase("ֆունկցիան որոշված է իքս բազմության վրա")
        self.play(FadeOut(self.game_extras), FadeIn(context), run_time=0.6)
        # Explicit parts, with no isolation inside fractions. Glosses belong to entire clauses.
        definition = MathTex(r"\forall", r"\varepsilon", r">0", r"\exists", r"\delta", r">0",
                             r"x\in X,\quad |x-x_0|<", r"\delta", r"\Rightarrow\ |f(x)-f(x_0)|<",
                             r"\varepsilon", font_size=38, color=INK)
        for i in (1, 9):
            definition[i].set_color(ORANGE)
        for i in (4, 7):
            definition[i].set_color(BLUE)
        clauses = [VGroup(*definition[:3]), VGroup(*definition[3:6]),
                   VGroup(*definition[6:8]), VGroup(*definition[8:])]
        VGroup(*clauses[:2]).arrange(RIGHT, buff=2.5).move_to([0, -1.45, 0])
        self.bottom(VGroup(*clauses[2:]).arrange(RIGHT, buff=0.75), -2.7)
        self.until_phrase("Ամեն դրական էպսիլոնի համար")
        frame, w1 = self.active(clauses[0], "ամեն", link=self.eb, color=ORANGE)
        self.until_phrase("գոյություն ունի դրական դելտա")
        frame, w2 = self.active(clauses[1], "գոյություն ունի", frame, self.wb, BLUE)
        self.until_phrase("եթե իքսը բազմությունից է")
        segment = Line(self.ax.c2p(0.96, 0), self.ax.c2p(1.04, 0), color=BLUE, stroke_width=10)
        self.play(Create(segment), run_time=0.3)
        frame, w3 = self.active(clauses[2], "եթե", frame, segment, BLUE)
        self.until_phrase("ապա արժեքները տարբերվում են")
        frame, w4 = self.active(clauses[3], "ապա", frame, self.point, ORANGE)
        self.finish_beat()
        formal = VGroup(*clauses, w1, w2, w3, w4, frame, segment)

        self.beat("limit_form")
        assumption = self.bottom(VGroup(tex(r"x_0\in X", 34), label("կուտակման կետ", 26))
                                 .arrange(RIGHT, buff=0.35), -1.4)
        self.until_phrase("Եթե իքս զրոն նաև բազմության կուտակման կետ է")
        self.play(FadeOut(formal), FadeIn(assumption), run_time=0.7)
        identity = self.bottom(MathTex(r"\lim_{x\to x_0}f(x)", r"=", r"f(x_0)",
                                       font_size=48, color=INK), -2.25)
        identity[2].set_color(BLUE)
        self.until_phrase("ֆունկցիայի սահմանը հավասար է կետի արժեքին")
        self.play(FadeIn(identity), run_time=0.75)
        self.play(Circumscribe(identity, color=BLUE), run_time=0.8)
        included = self.bottom(tex(r"x=x_0:\quad |f(x_0)-f(x_0)|=0", 36, BLUE), -3.25)
        self.until_phrase("Այստեղ այն պարտադիր որոշված է")
        self.play(FadeIn(included), Circumscribe(self.point, Circle, color=BLUE, buff=0.14), run_time=0.8)
        self.play(Wiggle(identity[2], scale_value=1.15), run_time=0.8)
        self.finish_beat()

    def heine(self, head):
        self.beat("heine")
        ax, deco = self.axes([0.7, 2.1, 1], [0, 4.4, 1], (), ((1, "1"),))
        curve = ax.plot(square, x_range=[0.7, 2.08], color=BLUE, stroke_width=4)
        point = Dot(ax.c2p(1, 1), radius=0.08, color=BLUE)
        name = self.panel(tex(r"x_n=1+\frac1n", 36, BLUE), 2.1)
        hei = MathTex(r"\forall(x_n)\subset X", r"x_n\to x_0", r"\Rightarrow f(x_n)\to f(x_0)",
                      font_size=36, color=BLUE)
        fit(hei.arrange(RIGHT, buff=0.6), 12.3).move_to([0, -2.5, 0])
        self.until_phrase("Հայնեի ձևով՝ վերցնենք բազմության ցանկացած հաջորդականություն")
        self.replace_view(head, ax, deco, curve, point)
        frame, w1 = self.active(hei[0], "ամեն")
        self.until_phrase("որը ձգտում է իքս զրոյին")
        frame, w2 = self.active(hei[1], "եթե", frame, point, BLUE)

        def marks(n):
            x = 1 + 1 / n
            return VGroup(Dot(ax.c2p(x, 0), radius=0.055, color=BLUE),
                          Dot(ax.c2p(x, x * x), radius=0.065, color=BLUE),
                          DashedLine(ax.c2p(x, 0), ax.c2p(x, x * x), color=MUTED, stroke_width=1.4),
                          tex(rf"x_{n}", 28, BLUE).next_to(ax.c2p(x, 0), DOWN, buff=0.15))

        first, second, third = marks(1), marks(2), marks(3)
        self.until_phrase("առաջին կետը՝ իքս մեկ")
        self.play(FadeIn(first), FadeIn(name), run_time=0.55)
        self.until_phrase("հետո՝ իքս երկու")
        self.play(FadeIn(second), run_time=0.55)
        self.until_phrase("իքս երեք")
        self.play(FadeIn(third), run_time=0.55)
        tail = VGroup(*[Dot(ax.c2p(1 + 1 / n, (1 + 1 / n) ** 2), radius=0.05, color=BLUE)
                        for n in range(4, 15)])
        toward_x = Arrow(ax.c2p(1.9, 0) + DOWN * 0.8, ax.c2p(1.02, 0) + DOWN * 0.8,
                         color=BLUE, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.07)
        self.until_phrase("Արգումենտները մոտենում են մեկին")
        self.play(GrowArrow(toward_x), LaggedStart(*[FadeIn(p) for p in tail], lag_ratio=0.12), run_time=1.2)
        eb = self.band(ax, 1, 0.3, 0.7, 2.1)
        toward_y = Arrow(ax.c2p(2.04, 3.8), ax.c2p(2.04, 1.04), color=BLUE, buff=0,
                         stroke_width=4, max_tip_length_to_length_ratio=0.08)
        self.until_phrase("իսկ քառակուսիները՝ մեկին")
        self.play(FadeIn(eb), GrowArrow(toward_y), Circumscribe(point, Circle, color=BLUE, buff=0.1), run_time=1.0)
        self.until_phrase("Անընդհատության համար այդ անցումը պետք է տեղի ունենա ամեն")
        frame, w3 = self.active(hei[2], "ապա", frame, tail, BLUE)
        self.play(Wiggle(hei[0], scale_value=1.08), run_time=0.8)
        self.finish_beat()

    def isolated(self, head):
        self.beat("isolated")
        nl = NumberLine(x_range=[-1.5, 1.5, 1], length=9, include_ticks=False, color=MUTED).move_to([0, 1.1, 0])
        word = self.bottom(label("Մեկուսացված կետում՝ անընդհատ", 30, BLUE), 2.8)
        self.until_phrase("Իսկ մեկուսացված կետում անընդհատության պայմանը միշտ կատարվում է")
        self.replace_view(head, nl, word)
        pts = VGroup(*[Dot(nl.n2p(k), radius=0.08, color=BLUE) for k in (-1, 0, 1)])
        names = VGroup(*[tex(str(k), 30, MUTED).next_to(nl.n2p(k), DOWN, buff=0.16) for k in (-1, 0, 1)])
        set_name = self.bottom(tex(r"X=\{-1,0,1\}", 38, BLUE), -0.3)
        self.until_phrase("Այս երեք կետից")
        self.play(FadeIn(pts), FadeIn(names), FadeIn(set_name), run_time=0.75)
        shade = Rectangle(width=nl.n2p(0.5)[0] - nl.n2p(-0.5)[0], height=1.0,
                          stroke_color=BLUE, fill_color=BLUE, fill_opacity=0.14).move_to(nl.n2p(0))
        dm = VGroup(*[Arrow(nl.n2p(0) + UP * 0.23, nl.n2p(s * 0.5) + UP * 0.23,
                            color=BLUE, buff=0, stroke_width=4) for s in (-1, 1)],
                    tex(r"\delta=\frac12", 32, BLUE).next_to(shade, UP, buff=0.18))
        self.until_phrase("զրոն առանձնացնենք փոքր պատուհանով")
        self.play(FadeIn(shade), FadeIn(dm), run_time=0.8)
        zero = self.bottom(tex(r"x\in X,\ |x|<\tfrac12\ \Rightarrow\ x=0\ \Rightarrow\ |f(x)-f(0)|=0", 36, BLUE), -1.4)
        self.until_phrase("ներսում միայն զրոն է, և արժեքների տարբերությունը զրո է")
        self.play(FadeIn(zero), Circumscribe(pts[1], Circle, color=BLUE, buff=0.15), run_time=0.9)
        all_points = self.bottom(label("Անընդհատ է բազմության բոլոր կետերում", 28, BLUE), -2.35)
        self.until_phrase("Բազմության վրա անընդհատ նշանակում է")
        self.play(FadeIn(all_points), *[Circumscribe(p, Circle, color=BLUE, buff=0.12) for p in pts], run_time=1.0)
        notation = self.bottom(tex(r"C(X)", 42, BLUE), -3.2)
        self.until_phrase("Այդ ֆունկցիաների դասը նշանակում ենք այսպես")
        self.play(FadeIn(notation), run_time=0.6)
        self.play(Wiggle(notation, scale_value=1.2), run_time=0.8)
        self.finish_beat()

    def arithmetic(self, head):
        self.beat("arithmetic")
        ax, deco = self.axes([-2, 2, 1], [0, 1.6, 1])
        f = ax.plot(lambda x: 1 + 0.2 * x, x_range=[-2, 2], color=BLUE, stroke_width=4)
        # The lower dashed curve is g. Neither curve is presented as a new numerical example.
        g = DashedLine(ax.c2p(-2, 0.75), ax.c2p(2, 0.35), color=BLUE, stroke_width=4, dash_length=0.12)
        points = VGroup(Dot(ax.c2p(0, 1), color=BLUE), Dot(ax.c2p(0, 0.55), color=BLUE))
        names = VGroup(tex("f", 32, BLUE).next_to(ax.c2p(-1.6, 0.68), UP, buff=0.12),
                       tex("g", 32, BLUE).next_to(ax.c2p(-1.6, 0.71), DOWN, buff=0.15),
                       tex("x_0", 30, BLUE).next_to(ax.c2p(0, 0), DOWN, buff=0.14))
        theorem = self.panel(label("Թեորեմ 1.1", 30), 2.25)
        self.until_phrase("Գրքի թեորեմ մեկ ամբողջ մեկ")
        self.replace_view(head, ax, deco, theorem)
        context = self.bottom(tex(r"f,g:X\to\mathbb R,\quad x_0\in X", 34), -1.25)
        given = VGroup(tex("f,g", 36, BLUE), label("անընդհատ են", 26), tex("x_0", 36, BLUE), label("կետում", 26))
        result = VGroup(tex(r"f\pm g,\quad fg", 36, BLUE), label("անընդհատ են", 26))
        self.bottom(VGroup(given.arrange(RIGHT, buff=0.15), result.arrange(RIGHT, buff=0.18))
                    .arrange(RIGHT, buff=0.75), -2.2)
        self.until_phrase("Եթե երկու ֆունկցիա նույն բազմության վրա որոշված են")
        self.play(Create(f), Create(g), FadeIn(names[:2]), run_time=0.65)
        frame, w1 = self.active(context, "տրված է", link=VGroup(f, g))
        self.until_phrase("նրա կուտակման կետում անընդհատ են")
        self.play(FadeIn(points), FadeIn(names[2]), run_time=0.4)
        frame, w2 = self.active(given, "եթե", frame, points, BLUE)
        self.until_phrase("նրանց գումարը, տարբերությունն ու արտադրյալը")
        frame, w3 = self.active(result, "ապա", frame, VGroup(f, g), BLUE)
        quotient = VGroup(tex(r"f/g", 36, BLUE), label("անընդհատ է", 26), tex(r"g(x_0)\ne0", 36, BLUE))
        self.bottom(quotient.arrange(RIGHT, buff=0.4), -2.95)
        self.until_phrase("Քանորդը նույնպես անընդհատ է")
        self.play(FadeIn(quotient[:2]), run_time=0.65)
        self.until_phrase("եթե հայտարարի արժեքը կետում զրո չէ")
        frame, w4 = self.active(quotient[2], "եթե", frame, points[1], BLUE)
        self.finish_beat()
        statement = VGroup(context, given, result, quotient, w1, w2, w3, w4, frame)

        self.beat("arithmetic_proof")
        self.until_phrase("Ապացույցը սահմանների թվաբանական կանոններն են")
        recall = self.bottom(label("Սահմանների թվաբանական կանոնները", 28), -1.25)
        self.play(FadeOut(statement), FadeIn(recall), run_time=0.6)
        lf = self.panel(tex(r"\lim_{x\to x_0}f(x)=f(x_0)", 30, BLUE), 1.05)
        lg = self.panel(tex(r"\lim_{x\to x_0}g(x)=g(x_0)", 30, BLUE), 0.0)
        self.until_phrase("Երկու սահմանը փոխարինում ենք կետային արժեքներով")
        self.play(FadeIn(lf), FadeIn(lg), Circumscribe(points, color=BLUE), run_time=0.9)
        sums = self.bottom(tex(r"\lim_{x\to x_0}(f\pm g)(x)=f(x_0)\pm g(x_0)=(f\pm g)(x_0)", 36, BLUE), -2.0)
        products = self.bottom(tex(r"\lim_{x\to x_0}(fg)(x)=f(x_0)g(x_0)=(fg)(x_0)", 36, BLUE), -2.8)
        self.until_phrase("Գումարի ու արտադրյալի սահմանները դառնում են նրանց կետային արժեքները")
        self.play(FadeIn(sums), run_time=0.65)
        self.play(FadeIn(products), run_time=0.65)
        near = self.bottom(tex(r"\exists\delta>0:\quad x\in X,\ |x-x_0|<\delta\ \Rightarrow\ g(x)\ne0", 34, BLUE), -3.35)
        self.until_phrase("Քանորդի դեպքում ոչ զրո սահմանը նաև ապահովում է")
        self.play(FadeIn(near), run_time=0.75)
        self.play(Circumscribe(lg, color=BLUE), run_time=0.8)
        self.finish_beat()

    def book_examples(self, head):
        self.beat("polynomial")
        polynomial = self.bottom(tex(r"P(x)=a_0+a_1x+a_2x^2+\dots+a_nx^n", 46, BLUE), 2.1)
        self.until_phrase("Գրքի առաջին օրինակը բազմանդամն է")
        self.replace_view(head, polynomial)
        constants = VGroup(label("հաստատուն", 28, BLUE), tex(r"a_k\quad(0\le k\le n)", 38, BLUE))
        identity = VGroup(label("նույնական", 28, BLUE), tex(r"f(x)=x", 38, BLUE))
        bases = VGroup(constants.arrange(DOWN, buff=0.2), identity.arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=2.0)
        bases.move_to([0, 0.5, 0])
        self.until_phrase("Հաստատուն ֆունկցիան և իքս ֆունկցիան անընդհատ են")
        self.play(FadeIn(bases), run_time=0.75)
        powers = self.bottom(tex(r"a_kx^k=a_k\cdot\underbrace{x\cdot x\cdots x}_{k}\quad(1\le k\le n)", 42, BLUE), -1.1)
        self.until_phrase("Բազմապատկելով՝ ստանում ենք իքսի աստիճաններն ու գործակցով բազմապատկված անդամները")
        self.play(FadeIn(powers), run_time=0.8)
        self.play(Wiggle(powers, scale_value=1.06), run_time=0.8)
        result = self.bottom(tex(r"P\in C(\mathbb R)", 48, BLUE), -2.75)
        self.until_phrase("Վերջավոր գումարի կանոնով ամեն բազմանդամ անընդհատ է")
        self.play(FadeIn(result), Circumscribe(polynomial, color=BLUE), run_time=0.9)
        self.finish_beat()

        self.beat("rational")
        rational = self.bottom(tex(r"R(x)=\frac{P(x)}{Q(x)}=\frac{a_0+a_1x+\dots+a_nx^n}{b_0+b_1x+\dots+b_mx^m}", 44, BLUE), 1.7)
        self.until_phrase("Երկրորդ օրինակը ռացիոնալ ֆունկցիան է")
        self.replace_view(head, rational)
        domain = self.bottom(tex(r"D=\{x\in\mathbb R:Q(x)\ne0\}", 42, BLUE), -0.1)
        result = self.bottom(tex(r"R\in C(D)", 48, BLUE), -1.35)
        self.until_phrase("Այն անընդհատ է յուրաքանչյուր կետում, որտեղ հայտարարը զրո չէ")
        self.play(FadeIn(domain), FadeIn(result), run_time=0.85)
        self.play(Circumscribe(domain, color=BLUE), run_time=0.8)
        excluded = self.bottom(VGroup(tex(r"Q(x)=0", 36, RED), label("որոշված չէ", 28, RED))
                               .arrange(RIGHT, buff=0.4), -2.75)
        self.until_phrase("Զրո հայտարարով կետը որոշման տիրույթին չի պատկանում")
        self.play(FadeIn(excluded), run_time=0.75)
        self.play(Wiggle(excluded, scale_value=1.08), run_time=0.8)
        self.finish_beat()

        self.beat("exponential")
        ax, deco = self.axes([-1.5, 1.5, 1], [0, 3, 1])
        name = self.panel(tex(r"f(x)=a^x,\quad a>0", 32, BLUE), 2.1)
        self.until_phrase("Երրորդ օրինակը ցուցչային ֆունկցիան է՝ դրական հիմքով")
        self.replace_view(head, ax, deco, name)
        curve = ax.plot(lambda x: 2 ** x, x_range=[-1.5, 1.5], color=BLUE, stroke_width=4)
        base = self.panel(tex(r"a=2", 36, BLUE), 1.15)
        point = Dot(ax.c2p(0, 1), radius=0.08, color=BLUE)
        at = VGroup(tex("x_0", 30, BLUE).next_to(ax.c2p(0, 0), DOWN, buff=0.15),
                    tex(r"a^{x_0}", 30, BLUE).next_to(ax.c2p(-1.5, 1), LEFT, buff=0.15))
        self.until_phrase("Պատկերում հիմքը երկուսն է")
        self.play(Create(curve), FadeIn(base), FadeIn(point), FadeIn(at), run_time=1.0)
        difference = MathTex(r"a^x-a^{x_0}=", r"a^{x_0}", r"\bigl(a^{x-x_0}-1\bigr)", r"\longrightarrow0",
                             font_size=44, color=BLUE)
        self.bottom(difference, -1.75)
        self.until_phrase("Արժեքների տարբերությունից դուրս բերենք կետի արժեքը")
        self.play(FadeIn(difference[:2]), run_time=0.75)
        self.play(Indicate(difference[1], color=BLUE), run_time=0.7)
        self.until_phrase("մնում է հիմքի՝ իքս հանած իքս զրո աստիճանը, հանած մեկ")
        self.play(FadeIn(difference[2]), run_time=0.75)
        known = self.bottom(tex(r"\lim_{h\to0}(a^h-1)=0\quad(a>0)", 36, BLUE), -2.85)
        self.until_phrase("Նախկինում ստացած ցուցչային սահմանի շնորհիվ")
        self.play(FadeIn(known), FadeIn(difference[3]), run_time=0.8)
        self.play(Circumscribe(difference[2], color=BLUE), Wiggle(point, scale_value=1.8), run_time=0.9)
        self.finish_beat()

        self.beat("sine")
        # sin(x_0) is close to 1 in this picture; keep only the distant -1 tick beside its true-height label.
        ax, deco = self.axes([-3.1, 3.1, 1], [-1.3, 1.3, 1], (), ((-1, "-1"),))
        curve = ax.plot(np.sin, x_range=[-3.1, 3.1], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=\sin x", 36, BLUE), 2.1)
        point = Dot(ax.c2p(1, np.sin(1)), radius=0.08, color=BLUE)
        at = VGroup(tex("x_0", 30, BLUE).next_to(ax.c2p(1, 0), DOWN, buff=0.16),
                    tex(r"\sin x_0", 28, BLUE).next_to(ax.c2p(-3.1, np.sin(1)), LEFT, buff=0.15))
        self.until_phrase("Չորրորդ օրինակը սինուսն է")
        self.replace_view(head, ax, deco, curve, name, point, at)
        identity = MathTex(r"\sin x-\sin x_0=", r"2", r"\sin\frac{x-x_0}{2}",
                           r"\cos\frac{x+x_0}{2}", r"\longrightarrow0", font_size=40, color=BLUE)
        self.bottom(identity, -1.75)
        self.until_phrase("Տարբերության բանաձևում առաջին արտադրիչը երկուսն է")
        self.play(FadeIn(identity[:2]), run_time=0.75)
        self.until_phrase("երկրորդը՝ տարբերության կեսի սինուսը")
        self.play(FadeIn(identity[2]), run_time=0.65)
        self.until_phrase("երրորդը՝ գումարի կեսի կոսինուսը")
        self.play(FadeIn(identity[3]), run_time=0.65)
        zero = tex(r"\sin\frac{x-x_0}{2}\to0", 34, BLUE)
        bounded = tex(r"\left|\cos\frac{x+x_0}{2}\right|\le1", 34, BLUE)
        self.bottom(VGroup(zero, bounded).arrange(RIGHT, buff=1.2), -2.95)
        self.until_phrase("սինուսի արտադրիչը ձգտում է զրոյի")
        self.play(FadeIn(zero), Circumscribe(identity[2], color=BLUE), run_time=0.8)
        self.until_phrase("իսկ կոսինուսը սահմանափակ է")
        self.play(FadeIn(bounded), Circumscribe(identity[3], color=BLUE), run_time=0.8)
        self.until_phrase("Տարբերությունը ձգտում է զրոյի")
        self.play(FadeIn(identity[4]), Wiggle(identity[4], scale_value=1.15), run_time=0.9)
        self.finish_beat()

    def one_sided(self, head):
        self.beat("one_sided")
        ax, deco, curve, name, point = self.square_view(symbolic=True)
        at = tex("x_0", 30, BLUE).next_to(ax.c2p(1, 0), DOWN, buff=0.15)
        right = MathTex(r"\lim_{x\to x_0+}f(x)", r"=f(x_0)", font_size=42, color=BLUE)
        self.bottom(right, -1.6)
        left = self.bottom(tex(r"\lim_{x\to x_0-}f(x)=f(x_0)", 42, BLUE), -2.5)
        self.until_phrase("Աջից անընդհատության համար")
        self.replace_view(head, ax, deco, curve, name, point, at)
        right_arrow = Arrow(ax.c2p(1.48, 1.48 ** 2), ax.c2p(1.04, 1.04 ** 2), color=BLUE,
                            buff=0.03, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        self.until_phrase("աջակողմյան սահմանը")
        frame, w1 = self.active(right[0], "աջից", link=right_arrow, color=BLUE)
        self.play(GrowArrow(right_arrow), run_time=0.6)
        self.until_phrase("հավասար լինի կետի արժեքին")
        self.play(FadeIn(right[1]), Transform(frame, SurroundingRectangle(right[1], color=BLUE, buff=0.1)),
                  Circumscribe(point, Circle, color=BLUE, buff=0.12), run_time=0.75)
        left_arrow = Arrow(ax.c2p(0.5, 0.25), ax.c2p(0.96, 0.96 ** 2), color=BLUE,
                           buff=0.03, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        self.until_phrase("Ձախից անընդհատության համար")
        self.play(FadeOut(w1), GrowArrow(left_arrow), run_time=0.6)
        frame, w2 = self.active(left, "ձախից", frame, left_arrow, BLUE)
        assumption = self.panel(tex(r"x_0\in X", 34, BLUE), 1.0)
        self.until_phrase("Կետը պատկանում է որոշման տիրույթին")
        self.play(FadeIn(assumption), run_time=0.6)
        ends = VGroup(tex("a:", 34, BLUE), label("աջից", 26, BLUE), tex(r"\qquad b:", 34, BLUE),
                      label("ձախից", 26, BLUE)).arrange(RIGHT, buff=0.2)
        self.bottom(ends, -3.35)
        self.until_phrase("Միջակայքի ծայրակետում խոսում ենք միայն ներսից անընդհատության մասին")
        self.play(FadeOut(frame), FadeOut(w2), FadeIn(ends), run_time=0.75)
        self.finish_beat()

        self.beat("two_sided")
        theorem = self.panel(label("Թեորեմ 1.2", 30), 2.1)
        self.until_phrase("Թեորեմ մեկ ամբողջ երկու")
        self.play(FadeOut(name), FadeOut(right), FadeOut(left), FadeOut(ends), FadeIn(theorem), run_time=0.6)
        interior = self.panel(tex(r"x_0\in(a,b)", 34, BLUE), -0.05)
        self.until_phrase("Միջակայքի ներքին կետում")
        self.play(FadeIn(interior), run_time=0.6)
        main = label("անընդհատ է", 28, BLUE)
        iff = tex(r"\Longleftrightarrow", 38)
        rhs = VGroup(label("աջից անընդհատ է", 26, BLUE), tex(r"\land", 34),
                     label("ձախից անընդհատ է", 26, BLUE)).arrange(RIGHT, buff=0.2)
        self.bottom(VGroup(main, iff, rhs).arrange(RIGHT, buff=0.35), -1.65)
        self.until_phrase("ֆունկցիան անընդհատ է")
        frame, w1 = self.active(main, "պնդումը", link=point, color=BLUE)
        self.until_phrase("այն և միայն այն դեպքում")
        self.play(FadeIn(iff), run_time=0.5)
        self.until_phrase("երբ անընդհատ է թե՛ աջից, թե՛ ձախից")
        frame, w2 = self.active(rhs, "համարժեք պայմանը", frame, VGroup(left_arrow, right_arrow), BLUE)
        equal = self.bottom(tex(r"\lim_{x\to x_0-}f(x)=f(x_0)=\lim_{x\to x_0+}f(x)", 40, BLUE), -2.95)
        self.until_phrase("Այստեղ երկուսն էլ պետք է հավասար լինեն կետի արժեքին")
        self.play(FadeIn(equal), Circumscribe(point, Circle, color=BLUE, buff=0.12), run_time=0.85)
        self.play(Wiggle(equal, scale_value=1.05), run_time=0.8)
        self.finish_beat()

    def breaks(self, head):
        self.beat("breaks")
        scope = self.bottom(VGroup(tex(r"x_0\in X", 36), label("աջից կամ ձախից", 28))
                            .arrange(RIGHT, buff=0.5), 2.3)
        finite = self.bottom(tex(r"L=\lim_{x\to x_0\pm}f(x)\in\mathbb R,\quad L\ne f(x_0)", 40, RED), 1.2)
        first = self.bottom(label("Առաջին սեռի խզում", 30, RED), 0.3)
        self.until_phrase("Եթե միակողմանի սահմանը վերջավոր է")
        self.replace_view(head, scope, finite)
        self.until_phrase("այդ կողմից խզումն առաջին սեռի է")
        self.play(FadeIn(first), Circumscribe(finite, color=RED), run_time=0.8)
        absent = self.bottom(label("Սահմանը գոյություն չունի կամ անվերջ է", 28, RED), -1.0)
        second = self.bottom(label("Երկրորդ սեռի խզում", 30, RED), -1.9)
        self.until_phrase("Եթե այն գոյություն չունի կամ անվերջ է")
        self.play(FadeIn(absent), run_time=0.65)
        self.until_phrase("խզումը երկրորդ սեռի է")
        self.play(FadeIn(second), Circumscribe(absent, color=RED), run_time=0.8)
        ax, deco, curve, name, point = self.square_view()
        punctured = VGroup(ax.plot(square, x_range=[0, 0.985], color=BLUE, stroke_width=4),
                           ax.plot(square, x_range=[1.015, 1.6], color=BLUE, stroke_width=4))
        hole = self.hole(ax.c2p(1, 1))
        removable = self.panel(VGroup(label("Վերացնելի", 28, BLUE), label("խզում", 28, BLUE))
                               .arrange(DOWN, buff=0.15), 2.0)
        limit = self.bottom(tex(r"1\notin X,\qquad \lim_{x\to1}f(x)=1", 42, BLUE), -1.6)
        self.until_phrase("Իսկ չորոշված կետում վերջավոր սահմանով լրացվող խզումը վերացնելի է")
        self.replace_view(head, ax, deco, punctured, hole, removable, limit)
        filled = self.bottom(tex(r"f(1):=1", 44, BLUE), -2.8)
        self.until_phrase("բաց կետը լրացնում ենք սահմանին համապատասխան բարձրությամբ")
        self.play(FadeOut(hole), FadeIn(point), FadeIn(filled), run_time=0.75)
        self.play(Wiggle(point, scale_value=1.8), Circumscribe(filled, color=BLUE), run_time=0.9)
        self.finish_beat()

    def sign_example(self, head):
        self.beat("sign")
        ax, deco = self.axes([-2, 2, 1], [-1.6, 1.6, 1], (), ((-1, "-1"), (1, "1")))
        name = self.panel(tex(r"f(x)=\operatorname{sgn}x", 34, BLUE), 2.25)
        self.until_phrase("Գրքի նշանի ֆունկցիան")
        self.replace_view(head, ax, deco, name)
        left = Line(ax.c2p(-2, -1), ax.c2p(0, -1), color=BLUE, stroke_width=4)
        right = Line(ax.c2p(0, 1), ax.c2p(2, 1), color=BLUE, stroke_width=4)
        lh, rh = self.hole(ax.c2p(0, -1)), self.hole(ax.c2p(0, 1))
        zero = Dot(ax.c2p(0, 0), radius=0.085, color=BLUE)
        definition = self.bottom(tex(r"\operatorname{sgn}x=\begin{cases}-1,&x<0,\\0,&x=0,\\1,&x>0.\end{cases}",
                                     38, BLUE), -2.1)
        self.until_phrase("ձախում մինուս մեկ է")
        self.play(Create(left), FadeIn(lh), run_time=0.55)
        self.until_phrase("զրոյում՝ զրո")
        self.play(FadeIn(zero), run_time=0.45)
        self.until_phrase("աջում՝ մեկ")
        self.play(Create(right), FadeIn(rh), FadeIn(definition), run_time=0.65)
        limits = VGroup(self.bottom(tex(r"\lim_{x\to0-}f(x)=-1\ne0=f(0)", 38, RED), -1.55),
                        self.bottom(tex(r"\lim_{x\to0+}f(x)=1\ne0=f(0)", 38, RED), -2.5))
        kind = self.panel(VGroup(label("Երկու կողմից՝", 26, RED), label("առաջին սեռի խզում", 24, RED))
                         .arrange(DOWN, buff=0.15), 0.85)
        self.until_phrase("Զրոյում երկու կողմից էլ խզումն առաջին սեռի է")
        self.play(FadeOut(definition), FadeIn(limits), FadeIn(kind), run_time=0.8)
        ask = self.bottom(tex(r"A=\ ?", 44, ORANGE), -3.35)
        self.until_phrase("Կա՞ որևէ թեկնածու երկկողմանի սահմանի համար")
        self.play(FadeIn(ask), run_time=0.65)
        center = ValueTracker(1.0)
        eb = always_redraw(lambda: self.band(ax, center.get_value(), 0.5, -2, 2))

        def failed_sides():
            parts = VGroup()
            for curve, value in ((left, -1), (right, 1)):
                if abs(value - center.get_value()) >= 0.5:
                    parts.add(self.halo(curve), curve.copy().set_stroke(RED, width=10),
                              self.hole(ax.c2p(0, value), RED))
            return parts

        failures = always_redraw(failed_sides)
        read = always_redraw(lambda: self.bottom(tex(rf"A={dec(step(center.get_value(), 0.1), 1)}", 40, ORANGE), -1.6))
        er = self.bottom(tex(r"\varepsilon=\frac12", 38, ORANGE), -2.5)
        self.until_phrase("Կես շառավղով շերտը տեղափոխենք")
        self.play(FadeOut(ask), FadeOut(limits), FadeIn(read), FadeIn(eb), FadeIn(er), FadeIn(failures), run_time=0.75)
        self.play(center.animate.set_value(-1), run_time=1.5)
        self.play(center.animate.set_value(0), run_time=1.0)
        width = DoubleArrow(ax.c2p(1.6, -0.5), ax.c2p(1.6, 0.5), color=ORANGE, buff=0,
                            stroke_width=4, max_tip_length_to_length_ratio=0.12)
        width_name = tex("1", 30, ORANGE).next_to(width, LEFT, buff=0.12)
        self.until_phrase("լայնությունը մեկ է")
        self.play(GrowFromCenter(width), FadeIn(width_name), run_time=0.75)
        distance = DoubleArrow(ax.c2p(2.25, -1), ax.c2p(2.25, 1), color=BLUE, buff=0,
                               stroke_width=4, max_tip_length_to_length_ratio=0.08)
        distance_name = tex("2", 30, BLUE).next_to(distance, RIGHT, buff=0.1)
        self.until_phrase("երկու մակարդակների հեռավորությունը՝ երկու")
        self.play(GrowFromCenter(distance), FadeIn(distance_name), run_time=0.75)
        conclusion = self.bottom(label("Սահմանը գոյություն չունի", 30, RED), -3.35)
        self.until_phrase("ուրեմն ոչ մի թեկնածու չի համապատասխանում")
        self.play(FadeIn(conclusion), Circumscribe(failures, color=RED, buff=0.06), run_time=0.85)
        self.finish_beat()

    def floor_example(self, head):
        self.beat("floor")
        ax, deco = self.axes([-2, 3, 1], [-2.4, 2.7, 1],
                              tuple((k, str(k)) for k in range(-2, 4)), ((-2, "-2"), (-1, "-1"), (1, "1"), (2, "2")))
        graph = VGroup()
        for k in range(-2, 3):
            graph.add(Line(ax.c2p(k, k), ax.c2p(k + 1, k), color=BLUE, stroke_width=4),
                      Dot(ax.c2p(k, k), radius=0.07, color=BLUE), self.hole(ax.c2p(k + 1, k)))
        name = self.panel(tex(r"f(x)=[x]", 38, BLUE), 2.25)
        self.until_phrase("Վերջին օրինակն իքսի ամբողջ մասն է")
        self.replace_view(head, ax, deco, graph, name)
        right_arrow = Arrow(ax.c2p(0.85, 0) + UP * 0.18, ax.c2p(0.04, 0) + UP * 0.18,
                            color=BLUE, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        right = self.bottom(tex(r"\lim_{x\to0+}[x]=0=[0]", 42, BLUE), -1.6)
        rword = self.panel(VGroup(label("Աջից", 28, BLUE), label("անընդհատ է", 28, BLUE))
                          .arrange(DOWN, buff=0.1), 1.1)
        self.until_phrase("Զրոյին աջից մոտենալիս արժեքը զրո է")
        self.play(GrowArrow(right_arrow), FadeIn(right), FadeIn(rword), run_time=0.9)
        self.play(Circumscribe(graph[7], Circle, color=BLUE, buff=0.15), run_time=0.75)
        left_arrow = Arrow(ax.c2p(-0.85, -1) + UP * 0.18, ax.c2p(-0.04, -1) + UP * 0.18,
                           color=RED, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        left = self.bottom(tex(r"\lim_{x\to0-}[x]=-1\ne[0]", 42, RED), -2.45)
        fail = Line(ax.c2p(-1, -1), ax.c2p(0, -1), color=RED, stroke_width=10)
        lword = self.panel(VGroup(label("Ձախից՝", 26, RED), label("առաջին սեռի խզում", 24, RED))
                          .arrange(DOWN, buff=0.1), -0.15)
        self.until_phrase("Ձախից մոտենալիս արժեքը մինուս մեկ է")
        self.play(GrowArrow(left_arrow), FadeIn(self.halo(fail)), Create(fail), FadeIn(left),
                  FadeIn(self.hole(ax.c2p(0, -1), RED)), run_time=0.9)
        self.until_phrase("ձախից ունի առաջին սեռի խզում")
        self.play(FadeIn(lword), Circumscribe(left, color=RED), run_time=0.85)
        general = self.bottom(VGroup(tex(r"\lim_{x\to k+}[x]=k=[k]", 32, BLUE),
                                     tex(r"\lim_{x\to k-}[x]=k-1,\quad k\in\mathbb Z", 32, RED))
                              .arrange(RIGHT, buff=0.6), -3.3)
        self.until_phrase("նույնը տեղի ունի ցանկացած ամբողջ կետում")
        self.play(FadeIn(general), run_time=0.75)
        self.play(Wiggle(general, scale_value=1.04), run_time=0.8)
        self.finish_beat()

    def closing_card(self, head):
        self.beat("closing")
        limit = self.bottom(tex(r"x_0\in X:\qquad \lim_{x\to x_0}f(x)=f(x_0)", 40, BLUE), 2.15)
        scope = self.bottom(label("կուտակման կետում", 24, MUTED), 2.8)
        cauchy = MathTex(r"\forall", r"\varepsilon", r">0\ \exists", r"\delta", r">0:\quad x\in X,\ |x-x_0|<",
                         r"\delta", r"\Rightarrow |f(x)-f(x_0)|<", r"\varepsilon", font_size=34, color=INK)
        for i in (1, 7):
            cauchy[i].set_color(ORANGE)
        for i in (3, 5):
            cauchy[i].set_color(BLUE)
        self.bottom(cauchy, 1.05)
        heine = self.bottom(tex(r"\forall(x_n)\subset X:\quad x_n\to x_0\ \Rightarrow\ f(x_n)\to f(x_0)", 36, BLUE), -0.05)
        arithmetic = self.bottom(VGroup(tex(r"f\pm g,\ fg,\ f/g", 36, BLUE), label("անընդհատ են", 26, BLUE),
                                       tex(r"g(x_0)\ne0", 36, BLUE)).arrange(RIGHT, buff=0.4), -1.2)
        sides = self.bottom(VGroup(label("Ներքին կետում՝", 26), label("աջից և ձախից", 28, BLUE),
                                  tex(r"\Longleftrightarrow", 36), label("անընդհատ", 28, BLUE))
                            .arrange(RIGHT, buff=0.3), -2.35)
        source = self.bottom(label(SOURCE, 22, MUTED), -3.3)
        frame = RoundedRectangle(corner_radius=0.15, width=13.15, height=6.65,
                                 stroke_color=MUTED, stroke_width=2).move_to([0, -0.2, 0])
        self.until_phrase("Ամփոփենք")
        self.replace_view(head, frame, source, scope)
        self.until_phrase("Կուտակման կետում անընդհատությունը սահմանի և կետի արժեքի համընկնումն է")
        self.play(FadeIn(limit), run_time=0.75)
        self.play(Circumscribe(limit, color=BLUE), run_time=0.8)
        self.until_phrase("էպսիլոն ու դելտա պայմանը")
        self.play(FadeIn(cauchy), run_time=0.75)
        self.play(Wiggle(cauchy[1], scale_value=1.5), Wiggle(cauchy[3], scale_value=1.5), run_time=0.8)
        self.until_phrase("Հայնեի հաջորդականությունները")
        self.play(FadeIn(heine), Circumscribe(heine, color=BLUE), run_time=0.85)
        self.until_phrase("Թվաբանական գործողությունները պահպանում են անընդհատությունը")
        self.play(FadeIn(arithmetic), run_time=0.75)
        self.until_phrase("քանորդի նշված պայմանով")
        self.play(Circumscribe(arithmetic[2], color=BLUE), run_time=0.8)
        self.until_phrase("ներքին կետում ստուգում ենք երկու կողմն էլ")
        self.play(FadeIn(sides), Circumscribe(sides[1], color=BLUE), run_time=0.85)
        self.finish_beat()
        self.wait(3)
