"""Narrated properties of function limits (Musoyan, part 1, 2.5.1 and 2.5.5-2.5.9).

Accumulation points and lemma 5.1; the general formula for e, proved with the book's integer-part squeeze
and its left-hand substitution; sign, local boundedness and arithmetic; theorem 5.1 and its supremum proof,
including a narrower band that first invalidates the old witness; theorem 5.1'; Cauchy's criterion (theorem
5.2), its sequential proof and its two versions at infinity. The reciprocal set illustrates the accumulation
definition; the finite-set/max argument, e proof and theorem numbers follow the supplied page images.
The straight-line plots are illustrations, not additional examples attributed to the book.

Steps (from animations/, only after the narration has been approved):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/function_limit_properties.hy.json \
        media/narration/function_limit_properties/
    uv run python tools/soften_breaths.py media/narration/function_limit_properties/
    uv run python tools/level_narration.py media/narration/function_limit_properties/
    uv run python tools/render_check.py scenes/function_limit_properties_narrated.py FunctionLimitPropertiesNarrated
    uv run python tools/render_check.py scenes/function_limit_properties_narrated.py FunctionLimitPropertiesNarrated --quality f --strict
Twenty Armenian beats, about seven minutes at 700 characters/minute; duration follows the future clips.
No synthesis or video rendering is needed for source/anchor checks. Every anchor below is a literal.
"""
import math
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
from function_limit_narrated import FunctionLimitNarrated  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 2.5.1, 2.5.5-2.5.9"
PANEL_X = 5.1


def e_expression(x):
    """Stable evaluation of (1+x)^(1/x); the extension at zero is used only for computation."""
    x = np.asarray(x, dtype=float)
    return np.exp(np.divide(np.log1p(x), x, out=np.ones_like(x), where=x != 0))


def e_bounds(n):
    """The exact two bounding expressions on printed page 61."""
    return (1 + 1 / (n + 1)) ** n, (1 + 1 / n) ** (n + 1)


class FunctionLimitPropertiesNarrated(FunctionLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "function_limit_properties"

    def construct(self):
        head = title("Ֆունկցիայի սահմանի հատկությունները")
        self.add(head)
        steps = (self.accumulation, self.accumulation_definition, self.accumulation_sequence,
                 self.infinite_points, self.general_e, self.sign_and_bounded, self.arithmetic,
                 self.monotone_proof, self.unbounded_monotone, self.cauchy, self.cauchy_infinity,
                 self.closing_card)
        for i, step in enumerate(steps):
            step(head)
            if i < len(steps) - 1:
                self.fade_all(keep=[head])

    # The plot ends at x=2.9 in screen coordinates; the panel begins at x=3.6.
    # Lower formulas occupy y=-1.5..-3.5, independently of the plot's data origin.
    def axes(self, xr, yr, xticks=(), yticks=()):
        ax = Axes(x_range=xr, y_range=yr, x_length=8.2, y_length=3.2, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.2, 1.0, 0])
        deco = VGroup(tex("x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15))
        for v, text in xticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(v, yr[0]), DOWN, buff=0.16))
        for v, text in yticks:
            # The left plot border is empty, even when the vertical axis passes through a curve.
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(xr[0], v), LEFT, buff=0.16))
        return ax, deco

    def panel(self, mob, y, width=3.0):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def bottom(self, mob, y=-1.65, width=12.4):
        return fit(mob, width).move_to([0, y, 0])

    def hole(self, point, color=BLUE):
        return Circle(radius=0.075, color=color, stroke_width=3).set_fill(BG, opacity=1).move_to(point)

    def halo(self, mob, color=RED):
        return mob.copy().set_stroke(color, width=20, opacity=0.24)

    def active(self, piece, gloss, frame=None, link=None, color=INK):
        """Reveal one whole clause, move its reading frame, and light its geometric meaning."""
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.20)
        box = SurroundingRectangle(piece, color=color, buff=0.11, stroke_width=3)
        animations = [FadeIn(piece), FadeIn(word)]
        if frame is None:
            animations.append(Create(box))
        else:
            animations.append(Transform(frame, box))
        if link is not None:
            animations.append(Circumscribe(link, color=color, buff=0.07, stroke_width=4))
        self.play(*animations, run_time=0.75)
        return box if frame is None else frame, word

    def eps_measure(self, ax, center, eps, x):
        arrows = VGroup(*[Arrow(ax.c2p(x, center), ax.c2p(x, center + s * eps), buff=0,
                               color=ORANGE, stroke_width=4, max_tip_length_to_length_ratio=0.22)
                         for s in (-1, 1)])
        names = VGroup(*[tex(r"\varepsilon", 30, ORANGE).next_to(a, RIGHT, buff=0.10) for a in arrows])
        return VGroup(arrows, names)

    def right_tail(self, ax, x1, a, yr):
        lo, hi = ax.c2p(x1, yr[0]), ax.c2p(a, yr[1])
        shade = Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0,
                          fill_color=BLUE, fill_opacity=0.12).move_to((lo + hi) / 2)
        line = DashedLine(ax.c2p(x1, yr[0]), ax.c2p(x1, yr[1]), color=BLUE, stroke_width=3)
        return VGroup(shade, line)

    def accumulation(self, head):
        self.beat("accumulation")
        nl = NumberLine(x_range=[-0.15, 1.15, 1], length=10.2, include_ticks=False, color=MUTED)
        nl.move_to([0, 0.9, 0])
        pts = VGroup(*[Dot(nl.n2p(1 / n), color=BLUE, radius=0.052) for n in range(1, 41)])
        first = VGroup(tex("1", 30, BLUE).next_to(pts[0], UP, buff=0.25),
                       tex(r"\frac12", 30, BLUE).next_to(pts[1], UP, buff=0.25),
                       tex(r"\frac13", 30, BLUE).next_to(pts[2], UP, buff=0.25))
        self.until_phrase("Դիտարկենք մեկ")
        self.play(Create(nl), FadeIn(pts[0]), FadeIn(first[0]), run_time=0.65)
        self.until_phrase("մեկ երկրորդ")
        self.play(FadeIn(pts[1]), FadeIn(first[1]), run_time=0.65)
        self.until_phrase("մեկ երրորդ")
        self.play(FadeIn(pts[2]), FadeIn(first[2]), run_time=0.65)
        self.until_phrase("այսպես շարունակ")
        self.play(LaggedStart(*[FadeIn(p) for p in pts[3:]], lag_ratio=0.05), run_time=1.5)
        self.until_phrase("Կետերը մոտենում են զրոյին")
        zero = tex("0", 30, MUTED).next_to(nl.n2p(0), DOWN, buff=0.18)
        toward = Arrow(nl.n2p(0.65) + DOWN * 0.85, nl.n2p(0.02) + DOWN * 0.85,
                       buff=0, color=BLUE, stroke_width=4)
        self.play(FadeIn(zero), GrowArrow(toward), run_time=0.8)
        self.until_phrase("զրոն բազմությանը չի պատկանում")
        missing = self.bottom(tex(r"X=\{1,\tfrac12,\tfrac13,\ldots\},\qquad0\notin X", 40, BLUE), -1.6)
        self.play(FadeIn(missing), Circumscribe(zero, color=ORANGE), run_time=0.8)
        self.until_phrase("Զրոն նրա կուտակման կետն է")
        name = label("կուտակման կետ", 30, ORANGE).next_to(missing, DOWN, buff=0.5)
        self.play(FadeIn(name), Wiggle(zero, scale_value=1.5), run_time=1.0)
        self.finish_beat()

    def accumulation_definition(self, head):
        self.beat("accumulation_def")
        nl = NumberLine(x_range=[-1.3, 1.3, 1], length=9.0, include_ticks=False, color=MUTED)
        nl.move_to([-1.0, 1.0, 0])
        a = self.hole(nl.n2p(0), ORANGE)
        al = tex("a", 32, ORANGE).next_to(a, DOWN, buff=0.2)
        self.until_phrase("Ա կետը կուտակման կետ է")
        self.play(Create(nl), FadeIn(a), FadeIn(al), run_time=0.75)
        every = self.bottom(tex(r"\forall r>0", 38, BLUE), -1.3).set_x(-4.1)
        infinite = self.bottom(tex(r"\#\bigl(X\cap(a-r,a+r)\bigr)=\infty", 36), -1.3).set_x(1.4)
        interval = Line(nl.n2p(-0.75), nl.n2p(0.75), color=BLUE, stroke_width=12)
        ends = VGroup(tex("a-r", 30, BLUE).next_to(nl.n2p(-0.75), DOWN, buff=0.25),
                      tex("a+r", 30, BLUE).next_to(nl.n2p(0.75), DOWN, buff=0.25))
        self.until_phrase("եթե նրա ամեն շրջակայք")
        self.play(Create(interval), FadeIn(ends), run_time=0.6)
        frame, gloss1 = self.active(every, "ամեն", link=interval, color=BLUE)
        pts = VGroup(*[Dot(nl.n2p(0.7 / n), color=BLUE, radius=0.05) for n in range(1, 37)])
        self.until_phrase("պարունակում է բազմության անվերջ թվով տարրեր")
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.06), run_time=1.3)
        frame, gloss2 = self.active(infinite, "անվերջ թվով", frame, link=pts)
        equivalent = self.bottom(MathTex(r"\forall r>0", r"\quad\exists x\in X:\quad0<|x-a|<r",
                                         font_size=38, color=BLUE), -2.7)
        self.until_phrase("Համարժեք է պահանջել")
        self.play(FadeOut(frame), run_time=0.3)
        self.until_phrase("ամեն շրջակայքում")
        frame, alt1 = self.active(equivalent[0], "ամեն", link=interval, color=BLUE)
        self.until_phrase("լինի ա-ից տարբեր գոնե մեկ տարր")
        frame, alt2 = self.active(equivalent[1], "գոյություն ունի", frame, link=pts, color=BLUE)
        self.play(FadeOut(frame), run_time=0.3)
        self.until_phrase("Եթե տարրերը վերջավոր լինեին")
        # The book's contradiction: r = min |x_i-a| excludes a finite collection of other points.
        finite = VGroup(*[Dot(nl.n2p(v), radius=0.08, color=BLUE) for v in (-0.6, 0.3, 0.7)])
        small = Line(nl.n2p(-0.3), nl.n2p(0.3), color=BLUE, stroke_width=12)
        self.play(FadeOut(pts), FadeIn(finite), run_time=0.5)
        self.until_phrase("շրջակայքը կփոքրացնեինք")
        radius = self.panel(tex(r"r=\min_{x_i\ne a}|x_i-a|", 30, BLUE), 1.9)
        self.play(Transform(interval, small), FadeOut(ends), FadeIn(radius), run_time=1.1)
        self.until_phrase("բոլորը դուրս թողնելով")
        excluded = VGroup(*[self.hole(nl.n2p(v), RED) for v in (-0.3, 0.3)])
        self.play(FadeIn(excluded), Wiggle(finite, scale_value=1.35), run_time=0.9)
        self.finish_beat()

    def accumulation_sequence(self, head):
        self.beat("accumulation_sequence")
        nl = NumberLine(x_range=[-1.15, 1.15, 1], length=9.2, include_ticks=False, color=MUTED)
        nl.move_to([0, 1.25, 0])
        a = tex("a", 32, ORANGE).next_to(nl.n2p(0), DOWN, buff=0.2)
        lemma = label("Լեմմա 5.1", 28, ORANGE).move_to([0, 2.6, 0])
        self.until_phrase("Գրքի լեմման")
        self.play(Create(nl), FadeIn(a), FadeIn(lemma), run_time=0.75)
        radii = VGroup(*[Line(nl.n2p(-1 / n), nl.n2p(1 / n), color=BLUE, stroke_width=5)
                         .shift(DOWN * (0.55 + (n - 1) * 0.42)) for n in range(1, 4)])
        rlabels = VGroup(*[tex(rf"r=\frac1{{{n}}}", 28, BLUE).next_to(radii[n - 1], RIGHT, buff=0.18)
                          for n in range(1, 4)])
        self.until_phrase("Մեկ, մեկ երկրորդ, մեկ երրորդ շառավղով")
        self.play(LaggedStart(*[FadeIn(VGroup(r, t)) for r, t in zip(radii, rlabels)], lag_ratio=0.4), run_time=1.8)
        picks = [0.7, -0.35, 0.2]
        pts = VGroup(*[Dot(nl.n2p(x), color=BLUE, radius=0.075) for x in picks])
        names = VGroup(*[tex(rf"x_{n}", 30, BLUE).next_to(p, UP, buff=0.2) for n, p in enumerate(pts, 1)])
        self.until_phrase("իքս մեկ")
        self.play(FadeIn(pts[0]), FadeIn(names[0]), run_time=0.65)
        self.until_phrase("իքս երկու")
        self.play(FadeIn(pts[1]), FadeIn(names[1]), run_time=0.65)
        self.until_phrase("իքս երեք")
        self.play(FadeIn(pts[2]), FadeIn(names[2]), run_time=0.65)
        condition = self.bottom(tex(r"x_n\in X,\qquad0<|x_n-a|<\frac1n", 40, BLUE), -1.8)
        self.until_phrase("Էներորդ կետի հեռավորությունն")
        self.play(FadeIn(condition), run_time=0.7)
        self.until_phrase("ընտրված հաջորդականությունը ձգտում է ա-ին")
        conclusion = self.bottom(tex(r"x_n\longrightarrow a", 44, ORANGE), -2.8)
        arrows = VGroup(*[Arrow(nl.n2p(x), nl.n2p(0), buff=0.12, color=BLUE, stroke_width=3)
                         .shift(UP * 0.7) for x in (0.7, -0.7)])
        self.play(FadeIn(conclusion), GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=0.8)
        self.play(Wiggle(conclusion, scale_value=1.2), run_time=0.8)
        self.finish_beat()

    def infinite_points(self, head):
        self.beat("infinite_points")
        nl = NumberLine(x_range=[-1, 8, 1], length=9.3, include_ticks=False, color=MUTED)
        nl.move_to([-0.6, 1.1, 0])
        pts = VGroup(*[Dot(nl.n2p(k), radius=0.065, color=BLUE) for k in range(1, 8)])
        self.until_phrase("Անվերջ կետն էլ")
        self.play(Create(nl), FadeIn(pts), run_time=0.8)
        ray = Arrow(nl.n2p(3.5) + DOWN * 0.45, nl.n2p(7.9) + DOWN * 0.45, color=BLUE, buff=0)
        formula = self.bottom(tex(r"\forall E\in\mathbb R:\quad\#(X\cap(E,+\infty))=\infty", 38, BLUE))
        self.until_phrase("ամեն աջ ճառագայթ")
        self.play(GrowArrow(ray), FadeIn(formula), run_time=0.8)
        self.until_phrase("Վերջավոր թվով տարրերի դեպքում")
        finite = VGroup(*[Dot(nl.n2p(k), radius=0.08, color=BLUE) for k in (1, 3, 5)])
        self.play(FadeOut(pts), FadeIn(finite), run_time=0.6)
        self.until_phrase("նրանց մաքսիմումից աջ")
        mx = tex(r"E=\max_i x_i", 32, BLUE).next_to(nl.n2p(5), UP, buff=0.25)
        empty = label("տարր չի պարունակում", 24, RED).next_to(ray, DOWN, buff=0.25)
        later = Arrow(nl.n2p(5) + DOWN * 0.45, nl.n2p(7.9) + DOWN * 0.45, color=RED, buff=0)
        self.play(Transform(ray, later), FadeIn(mx), FadeIn(empty), run_time=0.9)
        self.until_phrase("Մինուս անվերջության դեպքում")
        left = self.bottom(tex(r"\forall E\in\mathbb R:\quad\#(X\cap(-\infty,E))=\infty", 38, BLUE), -2.7)
        self.play(FadeIn(left), run_time=0.7)
        self.play(Circumscribe(left, color=BLUE), run_time=0.9)
        self.finish_beat()

    def general_e(self, head):
        self.beat("e_formula")
        ax, deco = self.axes([-0.5, 1.05, 1], [1.8, 4.3, 1], ((0, "0"),), ())
        self.until_phrase("Անցնենք է թվի ընդհանուր բանաձևին")
        self.play(Create(ax), FadeIn(deco), run_time=0.75)
        formula = self.bottom(MathTex(r"\lim_{x\to0}", r"(1+x)^{1/x}", r"=e", font_size=44, color=INK))
        formula[1].set_color(BLUE)
        formula[2].set_color(ORANGE)
        graph = VGroup(ax.plot(e_expression, x_range=[-0.5, -0.008], color=BLUE, stroke_width=4),
                       ax.plot(e_expression, x_range=[0.008, 1.05], color=BLUE, stroke_width=4))
        hole = self.hole(ax.c2p(0, math.e))
        self.until_phrase("Մեկ գումարած իքսի")
        self.play(Create(graph), FadeIn(hole), FadeIn(formula[1]), run_time=1.2)
        e_line = DashedLine(ax.c2p(-0.5, math.e), ax.c2p(1.05, math.e), color=ORANGE, stroke_width=2)
        elab = tex("e", 30, ORANGE).next_to(ax.c2p(-0.5, math.e), LEFT, buff=0.16)
        self.until_phrase("ձգտում է է թվին")
        self.play(FadeIn(formula[0]), FadeIn(formula[2]), Create(e_line), FadeIn(elab), run_time=0.8)
        domain = self.bottom(tex(r"x>-1,\quad x\ne0", 34, BLUE), -2.65)
        self.until_phrase("Իքսը մեծ է մինուս մեկից")
        self.play(FadeIn(domain), run_time=0.6)
        self.until_phrase("աջ և ձախ մոտեցումները")
        approach = VGroup(Arrow(ax.c2p(-0.45, 2.1), ax.c2p(-0.03, 2.1), color=BLUE, buff=0),
                          Arrow(ax.c2p(0.85, 2.1), ax.c2p(0.03, 2.1), color=BLUE, buff=0))
        self.play(GrowArrow(approach[0]), GrowArrow(approach[1]), run_time=0.8)
        self.finish_beat()

        self.beat("e_right")
        self.until_phrase("Աջից մոտենալիս")
        self.play(FadeOut(domain), FadeOut(approach), FadeOut(formula), graph[0].animate.set_opacity(0.2), run_time=0.6)
        integer = self.panel(tex(r"n=[1/x]", 32, BLUE), 2.2)
        inequality = self.bottom(tex(r"n\le\frac1{x}<n+1,\qquad x>0,\quad x\to0", 36, BLUE), -1.45)
        self.until_phrase("Մեկ բաժանած իքսի ամբողջ մասը")
        self.play(FadeIn(integer), FadeIn(inequality), run_time=0.8)
        self.play(Wiggle(integer, scale_value=1.2), run_time=0.8)
        lower = tex(r"\left(1+\frac1{n+1}\right)^{n}", 36)
        middle = tex(r"<(1+x)^{1/x}<", 36, BLUE)
        upper = tex(r"\left(1+\frac1{n}\right)^{n+1}", 36)
        squeeze = self.bottom(VGroup(lower, middle, upper).arrange(RIGHT, buff=0.2), -2.65)
        self.until_phrase("սեղմվում է այս երկու աստիճանների միջև")
        self.play(FadeIn(squeeze), run_time=0.9)
        self.play(Circumscribe(middle, color=BLUE), run_time=0.8)
        self.until_phrase("Էն-ը ձգտում է անվերջության")
        nk = self.panel(tex(r"n\to+\infty", 34, BLUE), 1.25)
        self.play(FadeIn(nk), run_time=0.6)
        # A concrete moving squeeze, without decimal readouts: all three values are evaluated, never guessed.
        nt = ValueTracker(5)

        def squeeze_marks():
            n = max(5, int(nt.get_value()))
            x = 1 / (n + 0.5)  # floor(1/x)=n; all three values refer to this very same input
            lo, hi = e_bounds(n)
            return VGroup(Line(ax.c2p(x, lo), ax.c2p(x, hi), color=INK, stroke_width=3),
                          Dot(ax.c2p(x, lo), radius=0.075, color=INK),
                          Dot(ax.c2p(x, hi), radius=0.075, color=INK),
                          Dot(ax.c2p(x, float(e_expression(x))), radius=0.08, color=BLUE))

        marks = always_redraw(squeeze_marks)
        self.until_phrase("երկու եզրային արտահայտություններն էլ ձգտում են է թվին")
        ends = VGroup(tex(r"\to e", 28, ORANGE).next_to(lower, DOWN, buff=0.17),
                      tex(r"\to e", 28, ORANGE).next_to(upper, DOWN, buff=0.17))
        self.play(FadeIn(marks), FadeIn(ends), run_time=0.6)
        self.play(nt.animate.set_value(40), run_time=2.2)
        self.play(Circumscribe(e_line, color=ORANGE), run_time=0.8)
        self.finish_beat()

        self.beat("e_left")
        self.until_phrase("Ձախից մոտենալիս")
        self.play(FadeOut(integer), FadeOut(inequality), FadeOut(squeeze), FadeOut(ends), FadeOut(nk),
                  FadeOut(marks), graph[0].animate.set_opacity(1), graph[1].animate.set_opacity(0.2), run_time=0.6)
        substitution = self.bottom(MathTex(r"y=-x,", r"\qquad z=\frac{y}{1-y}",
                                            font_size=38, color=BLUE), -1.4)
        self.until_phrase("իգրեկը նշանակենք մինուս իքս")
        self.play(FadeIn(substitution[0]), run_time=0.6)
        self.until_phrase("իսկ զետը")
        self.play(FadeIn(substitution[1]), run_time=0.6)
        zto = self.panel(tex(r"z>0,\quad z\to0", 32, BLUE), 2.0)
        self.until_phrase("Զետը դրական է և ձգտում է զրոյի")
        self.play(FadeIn(zto), run_time=0.6)
        left_identity = self.bottom(MathTex(r"(1+x)^{1/x}=", r"(1+z)^{1/z}", r"(1+z)",
                                           font_size=40, color=INK), -2.5)
        left_identity[1].set_color(BLUE)
        self.until_phrase("Սկզբնական աստիճանը հավասար է")
        self.play(FadeIn(left_identity[:2]), run_time=0.8)
        self.until_phrase("բազմապատկած մեկ գումարած զետով")
        self.play(FadeIn(left_identity[2]), run_time=0.6)
        limits = VGroup(tex(r"\to e", 30, ORANGE).next_to(left_identity[1], DOWN, buff=0.25),
                        tex(r"\to1", 30, ORANGE).next_to(left_identity[2], DOWN, buff=0.25))
        self.until_phrase("Արտադրիչները ձգտում են է թվին և մեկին")
        self.play(FadeIn(limits), run_time=0.7)
        self.until_phrase("ստանում ենք է թիվը")
        result = self.panel(tex(r"e\cdot1=e", 36, ORANGE), 1.0)
        self.play(FadeIn(result), Wiggle(result, scale_value=1.2), run_time=1.0)
        self.finish_beat()

    def sign_and_bounded(self, head):
        self.beat("sign")
        ax, deco = self.axes([-1.4, 1.4, 1], [-0.5, 2.5, 1], ((0, "a"),), ((1, "A"), (0, "p")))
        graph = ax.plot(lambda x: 1 + x, x_range=[-1.4, 1.4], color=BLUE, stroke_width=4)
        given = self.bottom(tex(r"\lim_{x\to a}f(x)=A>p", 40, BLUE), -1.45).set_x(-2.7)
        result = self.bottom(tex(r"f(x)>p", 40, ORANGE), -1.45).set_x(4.0)
        self.until_phrase("Եթե ֆունկցիայի վերջավոր սահմանը մեծ է պե թվից")
        self.play(Create(ax), FadeIn(deco), Create(graph), run_time=0.9)
        frame, g1 = self.active(given, "եթե", link=graph, color=BLUE)
        window = self.window(ax, 0.5, -0.5, 2.5)
        selected = self.judged(ax, lambda x: 1 + x, 0.5, 1, 0.6)
        self.until_phrase("ապա ա-ին բավականաչափ մոտ")
        self.play(FadeIn(window), FadeIn(selected), run_time=0.6)
        frame, g2 = self.active(result, "ապա", frame, link=selected, color=ORANGE)
        b = self.band(ax, 1, 0.6, -1.4, 1.4)
        measure = self.eps_measure(ax, 1, 0.6, -1.12)
        eps_condition = self.bottom(MathTex(r"0<", r"\varepsilon", r"<A-p", font_size=38, color=INK), -2.65)
        eps_condition[1].set_color(ORANGE)
        self.until_phrase("Վերցնենք էպսիլոնը")
        self.play(FadeOut(frame), FadeIn(eps_condition), FadeIn(measure), run_time=0.8)
        self.until_phrase("Նարնջագույն շերտն ամբողջությամբ պե-ից վերև է")
        self.play(FadeIn(b), Circumscribe(eps_condition, color=ORANGE), run_time=0.9)
        self.until_phrase("Դրական սահմանի դեպքում")
        positive = self.panel(tex(r"A>0\Rightarrow f(x)>0", 32, ORANGE), 2.05)
        self.play(FadeIn(positive), Wiggle(positive, scale_value=1.1), run_time=0.9)
        self.finish_beat()

        self.beat("bounded")
        self.until_phrase("Վերջավոր սահմանը տալիս է նաև սահմանափակություն")
        self.play(FadeOut(given), FadeOut(result), FadeOut(g1), FadeOut(g2), FadeOut(eps_condition),
                  FadeOut(positive), FadeOut(measure), FadeOut(selected), run_time=0.6)
        one = self.panel(tex(r"\varepsilon=1", 36, ORANGE), 2.05)
        self.until_phrase("Վերցնենք էպսիլոնը մեկ")
        measure1 = self.eps_measure(ax, 1, 1, -1.1)
        self.play(Transform(b, self.band(ax, 1, 1, -1.4, 1.4)), FadeIn(measure1), FadeIn(one), run_time=0.9)
        inequality = self.bottom(MathTex(r"|f(x)-A|<1", r"\Rightarrow", r"|f(x)|<|A|+1",
                                        font_size=40, color=INK), -1.65)
        inequality[0].set_color(ORANGE)
        self.until_phrase("Արժեքները սահմանից տարբերվում են")
        self.play(FadeIn(inequality[0]), run_time=0.7)
        self.until_phrase("մոդուլով փոքր են")
        self.play(FadeIn(inequality[1:]), run_time=0.7)
        self.play(Circumscribe(inequality[2], color=BLUE), run_time=0.9)
        punctured = self.bottom(tex(r"0<|x-a|<\delta,\quad x\in X", 36, BLUE), -2.75)
        self.until_phrase("Խոսքը միայն շրջակայքի մասին է")
        self.play(FadeIn(punctured), Circumscribe(window, color=BLUE), run_time=0.9)
        self.until_phrase("ա կետի արժեքն առանձին ենք դիտարկում")
        hole = self.hole(ax.c2p(0, 1))
        self.play(FadeIn(hole), Circumscribe(hole, Circle, color=BLUE, buff=0.1), run_time=0.8)
        self.finish_beat()

    def arithmetic(self, head):
        self.beat("arithmetic")
        ax, deco = self.axes([-1, 1, 1], [0, 3.2, 1], ((0, "a"),), ((1, "A"), (2, "B")))
        f = ax.plot(lambda x: 1 + x / 2, x_range=[-1, 1], color=BLUE, stroke_width=4)
        g = ax.plot(lambda x: 2 - x / 2, x_range=[-1, 1], color=BLUE, stroke_width=3)
        given = self.panel(VGroup(tex(r"f(x)\to A", 34, BLUE), tex(r"g(x)\to B", 34, BLUE))
                           .arrange(DOWN, buff=0.25), 1.9)
        self.until_phrase("Եթե երկու ֆունկցիա նույն կետում ունեն վերջավոր սահմաններ")
        self.play(Create(ax), FadeIn(deco), Create(f), Create(g), FadeIn(given), run_time=1.0)
        frame = SurroundingRectangle(given, color=BLUE, buff=0.14, stroke_width=3)
        gloss = label("եթե", 22, MUTED).next_to(given, DOWN, buff=0.2)
        self.play(Create(frame), FadeIn(gloss), run_time=0.6)
        sum_rule = self.bottom(tex(r"\lim_{x\to a}[f(x)+g(x)]=A+B", 40), -1.5)
        product_rule = self.bottom(tex(r"\lim_{x\to a}[f(x)g(x)]=AB", 40), -2.7)
        self.until_phrase("ապա գումարի սահմանը")
        frame, sgloss = self.active(sum_rule, "ապա", frame, link=VGroup(f, g), color=BLUE)
        self.until_phrase("իսկ արտադրյալի սահմանը")
        frame, pgloss = self.active(product_rule, "ապա", frame, link=VGroup(f, g), color=BLUE)
        self.until_phrase("Հայնեի սահմանմամբ")
        self.play(FadeOut(frame), FadeOut(gloss), run_time=0.5)
        seq = self.panel(tex(r"a\ne x_n\to a", 32, BLUE), 0.5)
        self.play(FadeIn(seq), run_time=0.7)
        self.until_phrase("ընտրում ենք նույն")
        self.play(Circumscribe(seq, color=BLUE), Wiggle(given, scale_value=1.1), run_time=1.0)
        self.finish_beat()

        self.beat("quotient")
        self.until_phrase("Քանորդի սահմանը")
        self.play(FadeOut(sum_rule), FadeOut(product_rule), FadeOut(sgloss), FadeOut(pgloss), FadeOut(seq), run_time=0.5)
        quotient = self.bottom(tex(r"\lim_{x\to a}\frac{f(x)}{g(x)}=\frac AB", 44), -1.6)
        condition = self.bottom(tex(r"B\ne0", 40, ORANGE), -2.7)
        self.play(FadeIn(quotient), run_time=0.7)
        self.until_phrase("եթե հայտարարի սահմանը զրո չէ")
        frame, word = self.active(condition, "եթե", link=g, color=ORANGE)
        nozero = self.panel(tex(r"g(x)\ne0", 36, BLUE), 0.45)
        self.until_phrase("հայտարարն ա-ին բավականաչափ մոտ նույնպես զրո չէ")
        self.play(FadeIn(nozero), Wiggle(nozero, scale_value=1.25), run_time=0.9)
        self.until_phrase("Եթե հայտարարի սահմանը զրո է")
        invalid = self.panel(tex(r"B=0\quad ?", 34, RED), -0.5)
        self.play(FadeIn(invalid), Circumscribe(condition, color=RED), run_time=0.9)
        self.until_phrase("ա-ն անվերջ կետ է")
        infinity = self.bottom(tex(r"a\in\{-\infty,+\infty\}", 34, BLUE), -3.25)
        self.play(FadeIn(infinity), FadeOut(frame), FadeOut(word), run_time=0.7)
        self.finish_beat()

    def monotone_proof(self, head):
        self.beat("monotone")
        # f(x)=x on X=[0,1); a=1; A=sup f(X)=1. Labels show the abstract roles a and A.
        yr = [-0.1, 1.4, 1]
        ax, deco = self.axes([0, 1.08, 1], yr, ((1, "a"),), ((1, "A"),))
        graph = ax.plot(lambda x: x, x_range=[0, 1], color=BLUE, stroke_width=4)
        hole = self.hole(ax.c2p(1, 1))
        self.until_phrase("Հիմա աճող ֆունկցիան")
        self.play(Create(ax), FadeIn(deco), Create(graph), FadeIn(hole), run_time=1.0)
        tag = self.panel(label("Թեորեմ 5.1", 28, ORANGE), 2.2)
        self.until_phrase("Գրքի թեորեմի համաձայն")
        self.play(FadeIn(tag), run_time=0.6)
        hypotheses = self.bottom(VGroup(label("աճող", 28, BLUE), tex(r"x<a", 36, BLUE),
                                       label("վերևից սահմանափակ", 28, BLUE)).arrange(RIGHT, buff=0.4), -1.5)
        self.until_phrase("եթե այն սահմանափակ է վերևից")
        frame, word = self.active(hypotheses, "եթե", link=graph, color=BLUE)
        conclusion = self.bottom(tex(r"\lim_{x\to a}f(x)=A=\sup_{x\in X}f(x)", 40, ORANGE), -2.7)
        self.until_phrase("ապա ա-ին ձգտելիս վերջավոր սահման գոյություն ունի")
        frame, then = self.active(conclusion, "ապա", frame, link=hole, color=ORANGE)
        ceiling = DashedLine(ax.c2p(0, 1), ax.c2p(1, 1), color=ORANGE, stroke_width=3)
        self.until_phrase("ճշգրիտ վերին եզրն է")
        self.play(Create(ceiling), Circumscribe(conclusion, color=ORANGE), run_time=0.9)
        self.finish_beat()

        self.beat("supremum_proof")
        self.until_phrase("Ապացուցենք")
        self.play(FadeOut(hypotheses), FadeOut(conclusion), FadeOut(frame), FadeOut(word), FadeOut(then), run_time=0.5)
        eps, witness = ValueTracker(0.3), ValueTracker(0.76)
        b = always_redraw(lambda: self.band(ax, 1, eps.get_value(), 0, 1))
        measure = self.eps_measure(ax, 1, 0.3, 0.18)
        self.until_phrase("Վերցնենք ցանկացած դրական էպսիլոն")
        self.play(FadeIn(b), FadeIn(measure), run_time=0.8)
        lower = tex(r"A-\varepsilon", 30, ORANGE).next_to(ax.c2p(0, 0.7), LEFT, buff=0.16)
        self.until_phrase("Ճշգրիտ վերին եզրից էպսիլոն հանելով")
        self.play(FadeIn(lower), run_time=0.6)
        self.play(Wiggle(lower, scale_value=1.2), run_time=0.8)
        point = always_redraw(lambda: Dot(ax.c2p(witness.get_value(), witness.get_value()), radius=0.08,
                                         color=BLUE if witness.get_value() > 1 - eps.get_value() else RED))
        x1label = always_redraw(lambda: tex("x_1", 30, BLUE).next_to(ax.c2p(witness.get_value(), yr[0]), DOWN, buff=0.15))
        self.until_phrase("կգտնվի իքս մեկ կետ")
        self.play(FadeIn(point), FadeIn(x1label), FadeOut(measure), run_time=0.7)
        tail = always_redraw(lambda: self.right_tail(ax, witness.get_value(), 1, yr))
        def selected_tail():
            start, boundary = witness.get_value(), 1 - eps.get_value()
            pieces = VGroup()
            if start < boundary:
                pieces.add(ax.plot(lambda x: x, x_range=[start, boundary], color=RED, stroke_width=9))
            pieces.add(ax.plot(lambda x: x, x_range=[max(start, boundary), 1], color=ORANGE, stroke_width=7))
            return pieces

        selected = always_redraw(selected_tail)
        self.until_phrase("Իքս մեկից աջ ֆունկցիան չի նվազում")
        self.play(FadeIn(tail), FadeIn(selected), run_time=0.8)
        chain = self.bottom(MathTex(r"x_1<x<a\ \Rightarrow\ A-", r"\varepsilon",
                                   r"<f(x_1)\le f(x)\le A<A+", r"\varepsilon", font_size=36, color=INK), -1.6)
        chain[1].set_color(ORANGE)
        chain[3].set_color(ORANGE)
        self.until_phrase("բոլոր արժեքները շերտի մեջ են")
        self.play(FadeIn(chain), Circumscribe(selected, color=ORANGE), run_time=0.9)
        self.finish_beat()

        self.beat("narrower_band")
        self.until_phrase("Փոքրացնենք էպսիլոնը")
        self.play(FadeOut(chain), FadeOut(lower), eps.animate.set_value(0.1), run_time=1.4)
        # Old witness x_1=0.76 fails: f(x_1)=0.76 < A-eps=0.9. Show its entire failing tail segment.
        bad = ax.plot(lambda x: x, x_range=[0.76, 0.9], color=RED, stroke_width=9)
        glow = self.halo(bad)
        failed = self.panel(tex(r"f(x_1)<A-\varepsilon", 32, RED), 1.2)
        self.until_phrase("Հին իքս մեկ կետի արժեքը նոր շերտից դուրս է")
        self.play(FadeIn(glow), Create(bad), FadeIn(failed), run_time=0.7)
        self.play(Circumscribe(failed, color=RED), Circumscribe(point, Circle, color=RED, buff=0.12), run_time=0.9)
        self.until_phrase("Փնտրենք նոր կետ")
        self.play(FadeOut(bad), FadeOut(glow), FadeOut(failed), witness.animate.set_value(0.94), run_time=2.0)
        works = self.panel(tex(r"f(x_1)>A-\varepsilon", 32, BLUE), 1.2)
        self.until_phrase("այդպիսի կետ միշտ կգտնվի")
        self.play(FadeIn(works), Circumscribe(point, Circle, color=BLUE, buff=0.12), run_time=0.8)
        self.until_phrase("բոլոր արժեքներն էլ շերտի մեջ կլինեն")
        final = self.bottom(tex(r"x_1<x<a\Rightarrow |f(x)-A|<\varepsilon", 38, ORANGE), -1.8)
        self.play(FadeIn(final), Circumscribe(selected, color=ORANGE), run_time=0.9)
        self.finish_beat()

    def unbounded_monotone(self, head):
        self.beat("unbounded_monotone")
        ax, deco = self.axes([0, 1.08, 1], [0, 5.5, 1], ((1, "a"),), ())
        graph = ax.plot(lambda x: 1 / (1 - x), x_range=[0, 0.8], color=BLUE, stroke_width=4)
        self.until_phrase("Եթե աճող ֆունկցիան վերևից սահմանափակ չէ")
        self.play(Create(ax), FadeIn(deco), Create(graph), run_time=0.9)
        result = self.panel(tex(r"f(x)\to+\infty", 36, BLUE), 2.0)
        self.until_phrase("ձգտում է պլյուս անվերջության")
        self.play(FadeIn(result), Wiggle(result, scale_value=1.2), run_time=0.9)
        level = Line(ax.c2p(0, 3), ax.c2p(1, 3), color=ORANGE, stroke_width=3)
        elab = tex("E", 30, ORANGE).next_to(ax.c2p(0, 3), LEFT, buff=0.16)
        onward = ax.plot(lambda x: 1 / (1 - x), x_range=[2 / 3, 0.8], color=ORANGE, stroke_width=7)
        self.until_phrase("Ցանկացած մակարդակ անցնելուց հետո")
        self.play(Create(level), FadeIn(elab), Create(onward), run_time=0.8)
        decreased = self.bottom(VGroup(label("Թեորեմ 5.1′", 28, ORANGE),
                                      tex(r"\lim_{x\to a}f(x)=\inf_X f", 36, BLUE),
                                      label("կամ", 26), tex(r"-\infty", 36, BLUE))
                                .arrange(RIGHT, buff=0.4), -1.5)
        self.until_phrase("Նվազող ֆունկցիայի համար")
        self.play(FadeIn(decreased), run_time=0.8)
        opposite = self.bottom(VGroup(tex(r"x>a:\quad", 34, BLUE), label("աճող՝", 26, BLUE),
                                     tex(r"\inf_Xf", 34, ORANGE), label("նվազող՝", 26, BLUE),
                                     tex(r"\sup_Xf", 34, ORANGE)).arrange(RIGHT, buff=0.3), -2.7)
        self.until_phrase("Ա-ից աջ գտնվող բազմության դեպքում")
        self.play(FadeIn(opposite), Circumscribe(opposite, color=BLUE), run_time=0.9)
        self.finish_beat()

    def cauchy(self, head):
        self.beat("cauchy_picture")
        ax, deco = self.axes([-1.2, 1.2, 1], [-1.2, 1.2, 1], ((0, "a"),), ())
        question = self.bottom(label("Վերջավոր սահման գոյություն ունի՞", 30), -1.6)
        self.until_phrase("Կարո՞ղ ենք ստուգել")
        self.play(Create(ax), FadeIn(deco), FadeIn(question), run_time=0.8)
        graph = ax.plot(lambda x: x, x_range=[-1.2, 1.2], color=BLUE, stroke_width=4)
        d, pair = ValueTracker(0.9), ValueTracker(0.7)
        win = always_redraw(lambda: self.window(ax, d.get_value(), -1.2, 1.2))
        points = always_redraw(lambda: VGroup(*[Dot(ax.c2p(s * pair.get_value(), s * pair.get_value()),
                                                  radius=0.075, color=BLUE) for s in (-1, 1)]))
        self.until_phrase("համեմատում է ֆունկցիայի երկու արժեք")
        self.play(Create(graph), FadeIn(points), run_time=0.8)
        eps = 0.8
        target = DoubleArrow(ax.c2p(-1.05, -eps / 2), ax.c2p(-1.05, eps / 2), buff=0,
                             color=ORANGE, stroke_width=4, max_tip_length_to_length_ratio=0.18)
        et = tex(r"\varepsilon", 30, ORANGE).next_to(target, LEFT, buff=0.12)
        self.until_phrase("Ընտրենք դրական էպսիլոն")
        self.play(GrowFromCenter(target), FadeIn(et), run_time=0.7)
        gap = always_redraw(lambda: DoubleArrow(ax.c2p(1.05, -pair.get_value()), ax.c2p(1.05, pair.get_value()),
                                               buff=0, color=RED if 2 * pair.get_value() >= eps else ORANGE,
                                               stroke_width=5, max_tip_length_to_length_ratio=0.17))
        bad = ax.plot(lambda x: x, x_range=[-0.7, 0.7], color=RED, stroke_width=9)
        glow = self.halo(bad)
        read = self.panel(tex(r"|f(x')-f(x'')|>\varepsilon", 32, RED), 1.9)
        self.until_phrase("այս պատուհանը լայն է")
        self.play(FadeIn(win), Create(bad), FadeIn(glow), FadeIn(gap), FadeIn(read), run_time=0.8)
        self.until_phrase("երկու արժեքների տարբերությունն էպսիլոնից մեծ է")
        self.play(Circumscribe(read, color=RED), Wiggle(glow, scale_value=1.1), run_time=1.0)
        self.until_phrase("Փոքրացնենք պատուհանը")
        self.play(FadeOut(bad), FadeOut(glow), FadeOut(read), d.animate.set_value(0.3), pair.animate.set_value(0.2), run_time=2.0)
        fits = self.panel(tex(r"|f(x')-f(x'')|<\varepsilon", 32, ORANGE), 1.9)
        whole_window = ax.plot(lambda x: x, x_range=[-0.3, 0.3], color=ORANGE, stroke_width=7)
        self.until_phrase("բոլոր զույգերի տարբերությունը դառնա էպսիլոնից փոքր")
        self.play(FadeIn(fits), Create(whole_window), Circumscribe(win, color=BLUE), run_time=0.8)
        self.play(pair.animate.set_value(0.27), run_time=0.8)
        self.play(pair.animate.set_value(0.1), run_time=0.8)
        self.finish_beat()

        self.beat("cauchy_statement")
        self.until_phrase("Սա գրքի թեորեմն է")
        self.play(FadeOut(question), FadeOut(target), FadeOut(et), FadeOut(gap), run_time=0.5)
        theorem = self.panel(label("Թեորեմ 5.2", 28, ORANGE), 2.6)
        iff = self.panel(VGroup(label("վերջավոր սահման", 24), label("գոյություն ունի", 24),
                               tex(r"\iff", 36)).arrange(DOWN, buff=0.15), 0.65)
        self.play(FadeIn(theorem), run_time=0.6)
        self.until_phrase("Վերջավոր սահման գոյություն ունի այն և միայն այն դեպքում")
        self.play(FadeIn(iff), run_time=0.7)
        each = tex(r"\forall\varepsilon>0", 36, ORANGE).move_to([-3.4, -1.2, 0])
        exists = tex(r"\exists\delta>0", 36, BLUE).move_to([2.5, -1.2, 0])
        premise = tex(r"0<|x'-a|<\delta,\quad0<|x-a|<\delta,\quad x,x'\in X", 34, BLUE)
        self.bottom(premise, -2.15)
        consequence = self.bottom(tex(r"\Rightarrow\quad|f(x')-f(x)|<\varepsilon", 36, ORANGE), -3.0)
        self.until_phrase("ամեն դրական էպսիլոնի համար")
        frame, eg = self.active(each, "ամեն", color=ORANGE)
        # This strip's total height is eps, rather than 2 eps; Cauchy compares two values, not a known A.
        diameter_strip = self.band(ax, 0, eps / 2, -1.2, 1.2)
        self.play(FadeIn(diameter_strip), run_time=0.5)
        self.until_phrase("գոյություն ունի դրական դելտա")
        frame, dg = self.active(exists, "գոյություն ունի", frame, link=win, color=BLUE)
        delta_arrows = VGroup(*[Arrow(ax.c2p(0, -0.95), ax.c2p(s * d.get_value(), -0.95), buff=0,
                                     color=BLUE, stroke_width=4) for s in (-1, 1)])
        delta_names = VGroup(*[tex(r"\delta", 28, BLUE).next_to(a, DOWN, buff=0.1) for a in delta_arrows])
        self.until_phrase("եթե երկու կետն էլ ա-ից դելտայից փոքր հեռավորության վրա են")
        self.play(GrowArrow(delta_arrows[0]), GrowArrow(delta_arrows[1]), FadeIn(delta_names), run_time=0.7)
        # Compact layout: the gloss under the premise sits between the two full-width rows.
        frame, pg = self.active(premise, "եթե", frame, link=points, color=BLUE)
        self.until_phrase("և տարբեր են ա-ից")
        excluded = self.hole(ax.c2p(0, 0))
        self.play(FadeIn(excluded), run_time=0.5)
        self.until_phrase("ապա ֆունկցիայի արժեքներն իրարից տարբերվում են")
        frame, cg = self.active(consequence, "ապա", frame, link=fits, color=ORANGE)
        # Keep the final gloss inside the bottom margin.
        self.play(Circumscribe(consequence, color=ORANGE), run_time=0.9)
        self.finish_beat()

        self.beat("cauchy_proof")
        self.until_phrase("Անհրաժեշտությունը եռանկյան անհավասարությունն է")
        self.play(FadeOut(each), FadeOut(exists), FadeOut(premise), FadeOut(consequence), FadeOut(frame),
                  FadeOut(eg), FadeOut(dg), FadeOut(pg), FadeOut(cg), FadeOut(delta_arrows), FadeOut(delta_names), run_time=0.5)
        triangle = self.bottom(MathTex(r"|f(x')-f(x)|\le|f(x')-A|+|f(x)-A|<", r"\frac\varepsilon2",
                                      r"+", r"\frac\varepsilon2", r"=\varepsilon", font_size=36, color=INK), -1.6)
        for index in (1, 3, 4):
            triangle[index].set_color(ORANGE)
        self.play(FadeIn(triangle), run_time=0.9)
        self.until_phrase("Բավարարության համար")
        fundamental = self.bottom(VGroup(tex(r"x_n\ne a,\quad x_n\to a\ \Rightarrow\ (f(x_n))", 34, BLUE),
                                         label("ֆունդամենտալ", 26, BLUE)).arrange(RIGHT, buff=0.2), -2.7)
        self.play(FadeIn(fundamental), run_time=0.7)
        self.until_phrase("Նրանց սահմանը կախված չէ ընտրությունից")
        self.play(Circumscribe(fundamental, color=BLUE), run_time=0.8)
        self.until_phrase("երկու ընտրություն հերթագայելով")
        self.play(FadeOut(triangle), FadeOut(fundamental), run_time=0.4)
        interleave = self.bottom(MathTex(r"x_1,", r"x'_1,", r"x_2,", r"x'_2,", r"\ldots\to a",
                                        font_size=38, color=BLUE), -1.65)
        same = self.bottom(tex(r"f(x_n)\to A,\qquad f(x'_n)\to A", 38, ORANGE), -2.7)
        self.until_phrase("իքս մեկ,")
        self.play(FadeIn(interleave[0]), run_time=0.5)
        self.until_phrase("իքս մեկ շտրիխ")
        self.play(FadeIn(interleave[1]), run_time=0.5)
        self.until_phrase("իքս երկու,")
        self.play(FadeIn(interleave[2]), run_time=0.5)
        self.until_phrase("իքս երկու շտրիխ")
        self.play(FadeIn(interleave[3:]), run_time=0.5)
        self.until_phrase("ստանում ենք նույն սահմանը")
        self.play(FadeIn(same), Wiggle(same, scale_value=1.1), run_time=0.9)
        self.finish_beat()

    def cauchy_infinity(self, head):
        self.beat("cauchy_infinity")
        nl = NumberLine(x_range=[-3, 3, 1], length=10, include_ticks=False, color=MUTED).move_to([0, 1.4, 0])
        self.until_phrase("Անվերջ կետում նույն սկզբունքն է")
        self.play(Create(nl), run_time=0.7)
        right_ray = Arrow(nl.n2p(0.2) + DOWN * 0.4, nl.n2p(2.8) + DOWN * 0.4, buff=0, color=BLUE)
        plus = self.bottom(tex(r"x\to+\infty:\qquad x',x''>E", 38, BLUE), -0.3)
        self.until_phrase("Պլյուս անվերջության դեպքում")
        self.play(GrowArrow(right_ray), FadeIn(plus), run_time=0.8)
        left_ray = Arrow(nl.n2p(-0.2) + UP * 0.4, nl.n2p(-2.8) + UP * 0.4, buff=0, color=BLUE)
        minus = self.bottom(tex(r"x\to-\infty:\qquad x',x''<E", 38, BLUE), -1.5)
        self.until_phrase("մինուս անվերջության դեպքում")
        self.play(GrowArrow(left_ray), FadeIn(minus), run_time=0.8)
        final = self.bottom(MathTex(r"\forall\varepsilon>0", r"\ \exists E\in\mathbb R:",
                                   r"\quad|f(x')-f(x'')|<\varepsilon", font_size=36, color=INK), -2.8)
        final[0].set_color(ORANGE)
        final[1].set_color(BLUE)
        final[2].set_color(ORANGE)
        self.until_phrase("Ամեն դրական էպսիլոնի համար")
        frame, word = self.active(final[0], "ամեն", color=ORANGE)
        self.until_phrase("համապատասխան թիվ պետք է գտնվի")
        frame, exists = self.active(final[1], "գոյություն ունի", frame, color=BLUE)
        self.until_phrase("երկու արժեքների տարբերությունն էպսիլոնից փոքր լինի")
        frame, then = self.active(final[2], "ապա", frame, color=ORANGE)
        domain = tex(r"x',x''\in X", 30, MUTED).next_to(nl, DOWN, buff=0.9)
        self.play(FadeIn(domain), FadeOut(frame), run_time=0.6)
        self.finish_beat()

    def closing_card(self, head):
        self.beat("closing")
        rows = [VGroup(label("կուտակման կետ", 28, BLUE), tex(r"\Rightarrow\quad x_n\to a,\ x_n\ne a", 34, BLUE))
                .arrange(RIGHT, buff=0.3),
                tex(r"\lim_{x\to0}(1+x)^{1/x}=e", 36, ORANGE),
                tex(r"\lim(f+g)=A+B,\quad\lim fg=AB,\quad\lim(f/g)=A/B\ (B\ne0)", 34, BLUE),
                VGroup(label("մոնոտոն՝ ճշգրիտ եզր", 28, BLUE),
                       label("Կոշի՝ արժեքներն իրար մոտ են", 28, ORANGE)).arrange(RIGHT, buff=0.5)]
        source = label(SOURCE, 22, MUTED)
        body = VGroup(*rows, source).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        fit(body, 11.6).next_to(head, DOWN, buff=0.75).set_x(0)
        frame = RoundedRectangle(width=body.width + 0.6, height=body.height + 0.6, corner_radius=0.15,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        self.until_phrase("Ամփոփենք")
        self.play(FadeIn(frame), FadeIn(source), run_time=0.6)
        self.until_phrase("կուտակման կետը թույլ է տալիս մոտենալ")
        self.play(FadeIn(rows[0]), Circumscribe(rows[0], color=BLUE), run_time=0.9)
        self.until_phrase("Է թվի բանաձևը")
        self.play(FadeIn(rows[1]), Wiggle(rows[1], scale_value=1.08), run_time=0.9)
        self.until_phrase("Վերջավոր սահմանները պահպանում են թվաբանական կանոնները")
        self.play(FadeIn(rows[2]), Circumscribe(rows[2], color=BLUE), run_time=0.9)
        self.until_phrase("Մոնոտոնությունը տալիս է սահման ճշգրիտ եզրով")
        self.play(FadeIn(rows[3][0]), Wiggle(rows[3][0], scale_value=1.08), run_time=0.9)
        self.until_phrase("իսկ Կոշիի սկզբունքը")
        self.play(FadeIn(rows[3][1]), Circumscribe(rows[3][1], color=ORANGE), run_time=0.9)
        self.finish_beat()
        self.wait(3)
