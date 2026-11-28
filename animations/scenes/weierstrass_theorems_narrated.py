"""Narrated Weierstrass theorems (Musoyan, part 1, 3.2.3, printed pp. 79-81).

Theorems 2.3 and 2.4: boundedness and attainment on a segment. The first proof selects f(x_n)>n,
uses Bolzano-Weierstrass and sequential continuity, then applies the argument to -f. Both of the
book's proofs of attainment appear: the reciprocal auxiliary function and the maximizing sequence.
Counterexamples remove closedness, boundedness, or continuity separately. The opening/attainment
plot is the illustrative parabola 2-(x-1)^2 on [0,2], with symbolic endpoint/extremum labels;
the impossible unboundedness assumption is drawn on a schematic input segment, never on that curve.
Near-supremum witnesses have x_n=1+(-1)^n sqrt(4/(5n)), hence f(x_n)=2-4/(5n)>2-1/n.
These illustrations and counterexamples supplement the book's general proofs.

Steps (from animations/, after the narration clips have been prepared):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/weierstrass_theorems.hy.json \
        media/narration/weierstrass_theorems/
    uv run python tools/soften_breaths.py media/narration/weierstrass_theorems/
    uv run python tools/level_narration.py media/narration/weierstrass_theorems/
    uv run python tools/render_check.py scenes/weierstrass_theorems_narrated.py WeierstrassTheoremsNarrated
    uv run python tools/render_check.py scenes/weierstrass_theorems_narrated.py WeierstrassTheoremsNarrated --quality f --strict
Twenty Armenian beats, about seven and a half minutes at 700 characters/minute; length follows the clips.
Source checks require neither synthesis nor rendering. All phrase anchors are direct string literals.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, Indicate, LaggedStart, Line, MathTex, NumberLine, Rectangle,
    RoundedRectangle, SurroundingRectangle, Transform, ValueTracker, VGroup, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import SequenceLimitNarrated  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետ 3.2.3, թեորեմներ 2.3 և 2.4"
PANEL_X = 5.1


def arch(x):
    return 2 - (np.asarray(x) - 1) ** 2


def near_top(n):
    return 1 + (-1) ** n * math.sqrt(4 / (5 * n))


class WeierstrassTheoremsNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "weierstrass_theorems"

    def construct(self):
        head = title("Վայերշտրասի երկու թեորեմները")
        self.add(head)
        steps = (self.opening, self.first_proof, self.extrema_statement, self.reciprocal_proof,
                 self.maximizing_sequence, self.open_unbounded, self.open_unattained,
                 self.unbounded_domain, self.discontinuous_unbounded, self.discontinuous_bounded,
                 self.proof_map, self.closing_card)
        for index, step in enumerate(steps):
            step(head)
            if index < len(steps) - 1:
                self.fade_all(keep=[head], run_time=0.45)

    # Plot box: screen x=-5.4..2.8, y=-0.75..2.45. The panel begins at x=3.6.
    # Equations live at y=-1.5 and -2.65; glosses stay above the -3.65 margin.
    def axes(self, xr, yr, xticks=(), yticks=()):
        ax = Axes(x_range=xr, y_range=yr, x_length=8.2, y_length=3.2, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.3, 0.85, 0])
        deco = VGroup(tex("x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15))
        for value, text in xticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(value, yr[0]), DOWN, buff=0.16))
        for value, text in yticks:
            deco.add(tex(text, 28, MUTED).next_to(ax.c2p(xr[0], value), LEFT, buff=0.16))
        return ax, deco

    def panel(self, mob, y, width=3.0):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def bottom(self, mob, y=-1.6, width=12.3):
        return fit(mob, width).move_to([0, y, 0])

    def hole(self, point, color=BLUE):
        return Circle(radius=0.075, color=color, stroke_width=3).set_fill(BG, opacity=1).move_to(point)

    def halo(self, mob):
        return mob.copy().clear_updaters().set_stroke(RED, width=20, opacity=0.23)

    def hline(self, ax, y, name, xr, color=ORANGE):
        line = DashedLine(ax.c2p(xr[0], y), ax.c2p(xr[1], y), color=color, stroke_width=3,
                          dash_length=0.10)
        # Names stay at their true heights, on the plot's left, away from the panel.
        if name is None:
            return VGroup(line)
        return VGroup(line, tex(name, 30, color).next_to(ax.c2p(xr[0], y), LEFT, buff=0.16))

    def strip(self, ax, low, high, xr):
        lo, hi = ax.c2p(xr[0], low), ax.c2p(xr[1], high)
        return Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0,
                         fill_color=ORANGE, fill_opacity=0.14).move_to((lo + hi) / 2).set_z_index(-2)

    def reading(self, piece, gloss, frame=None, link=None, color=INK):
        """Reveal a whole clause, move the reading frame, and connect it to the diagram."""
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.18)
        box = SurroundingRectangle(piece, color=color, buff=0.12, stroke_width=3)
        animations = [FadeIn(piece), FadeIn(word)]
        animations.append(Create(box) if frame is None else Transform(frame, box))
        if link is not None:
            animations.append(Circumscribe(link, color=color, buff=0.08, stroke_width=4))
        self.play(*animations, run_time=0.65)
        return box if frame is None else frame, word

    def arch_view(self):
        ax, deco = self.axes([-0.12, 2.12, 1], [0, 3.35, 1], ((0, "a"), (2, "b")))
        graph = ax.plot(arch, x_range=[0, 2], color=BLUE, stroke_width=4)
        ends = VGroup(*[Dot(ax.c2p(x, float(arch(x))), color=BLUE, radius=0.075) for x in (0, 2)])
        segment = Line(ax.c2p(0, 0), ax.c2p(2, 0), color=BLUE, stroke_width=6)
        segment.add(*[Dot(ax.c2p(x, 0), color=BLUE, radius=0.07) for x in (0, 2)])
        name = self.panel(tex("f(x)", 38, BLUE), 2.0)
        return ax, deco, graph, ends, segment, name

    def opening(self, head):
        self.beat("hook")
        ax, deco, graph, ends, segment, name = self.arch_view()
        self.until_phrase("Նայեք այս կապույտ գրաֆիկին")
        self.play(Create(ax), FadeIn(deco), Create(graph), FadeIn(name), run_time=1.0)
        self.until_phrase("հատվածի երկու ծայրերն էլ ներառված են")
        self.play(Create(segment), FadeIn(ends), run_time=0.7)
        self.play(Wiggle(ends, scale_value=1.5), run_time=0.8)
        question = self.panel(VGroup(label("սահմանափա՞կ է", 26),
                                    label("ընդունո՞ւմ է եզրը", 26)).arrange(DOWN, buff=0.35), 0.35)
        self.until_phrase("Կարո՞ղ են արժեքները բարձրանալ")
        self.play(FadeIn(question[0]), run_time=0.6)
        self.until_phrase("Իսկ վերին եզրը")
        self.play(FadeIn(question[1]), run_time=0.6)
        self.finish_beat()

        self.beat("first_statement")
        number = self.panel(label("Թեորեմ 2.3", 28, ORANGE), 0.6)
        self.until_phrase("Թեորեմ երկու կետ երեք")
        self.play(FadeOut(question), FadeIn(number), run_time=0.55)
        premise = self.bottom(VGroup(tex("f", 34, BLUE), label("անընդհատ է", 26),
                                     tex("[a,b]", 34, BLUE)).arrange(RIGHT, buff=0.2), -1.4)
        self.until_phrase("Եթե ֆունկցիան անընդհատ է ա, բե հատվածում")
        frame, word = self.reading(premise, "եթե", link=VGroup(graph, segment), color=BLUE)
        bounds = VGroup(self.hline(ax, 0.5, "m", (-0.12, 2.12)),
                        self.hline(ax, 3, "M", (-0.12, 2.12)))
        shade = self.strip(ax, 0.5, 3, (-0.12, 2.12))
        self.until_phrase("ապա այն սահմանափակ է")
        self.play(FadeIn(shade), Create(bounds), run_time=0.7)
        clauses = VGroup(tex(r"\exists m,M\in\mathbb R", 34, ORANGE),
                         tex(r"m\le f(x)\le M", 34, ORANGE),
                         tex(r"\forall x\in[a,b]", 34, BLUE)).arrange(RIGHT, buff=0.65)
        self.bottom(clauses, -2.65)
        self.until_phrase("Գոյություն ունեն փոքր էմ և մեծ էմ թվեր")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(clauses[0], "գոյություն ունի", frame, bounds, ORANGE)
        self.until_phrase("որոնց միջև գտնվում են ֆունկցիայի բոլոր արժեքները")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(clauses[1], "ապա", frame, graph, ORANGE)
        self.until_phrase("հատվածի յուրաքանչյուր իքսի համար")
        self.play(FadeOut(word), run_time=0.15)
        self.reading(clauses[2], "ամեն", frame, segment, BLUE)
        self.finish_beat()

    def first_proof(self, head):
        self.beat("unbounded_choice")
        heading = label("Հակասող ենթադրություն", 30, RED).move_to([-1.3, 2.5, 0])
        nl = NumberLine(x_range=[-0.15, 2.15, 1], length=8.2, include_ticks=False,
                        color=MUTED).move_to([-1.3, 0.65, 0])
        segment = VGroup(Line(nl.n2p(0), nl.n2p(2), color=BLUE, stroke_width=5),
                         *[Dot(nl.n2p(x), color=BLUE, radius=0.07) for x in (0, 2)])
        ends = VGroup(tex("a", 30, BLUE).next_to(nl.n2p(0), DOWN, buff=0.18),
                      tex("b", 30, BLUE).next_to(nl.n2p(2), DOWN, buff=0.18))
        schematic = label("Կետերի սխեմատիկ պատկեր", 22, MUTED).move_to([-1.3, -0.7, 0])
        self.until_phrase("Ապացուցենք հակասող ենթադրությամբ")
        self.play(FadeIn(heading), Create(nl), Create(segment), FadeIn(ends), FadeIn(schematic), run_time=0.8)
        assumption = self.bottom(label("վերևից սահմանափակ չէ", 28, RED), -1.45)
        self.until_phrase("Ենթադրենք՝ ֆունկցիան վերևից սահմանափակ չէ")
        self.play(FadeIn(assumption), run_time=0.6)
        xs = [1 + (-1) ** n * 0.8 / n for n in range(1, 17)]
        points = VGroup(*[Dot(nl.n2p(x), color=BLUE, radius=0.065) for x in xs])
        names = VGroup(*[tex(f"x_{n}", 30, BLUE).next_to(points[n - 1], UP, buff=0.2)
                         for n in (1, 2, 3)])
        values = VGroup(*[self.panel(tex(rf"f(x_{n})>{n}", 34, RED), 1.9 - 0.8 * (n - 1))
                          for n in (1, 2, 3)])
        self.until_phrase("Ընտրենք իքս մեկ՝ արժեքը մեկից մեծ")
        self.play(FadeIn(points[0]), FadeIn(names[0]), FadeIn(values[0]), run_time=0.65)
        self.until_phrase("իքս երկու՝ արժեքը երկուսից մեծ")
        self.play(FadeIn(points[1]), FadeIn(names[1]), FadeIn(values[1]), run_time=0.65)
        self.until_phrase("իքս երեք՝ արժեքը երեքից մեծ")
        self.play(FadeIn(points[2]), FadeIn(names[2]), FadeIn(values[2]), run_time=0.65)
        general = self.bottom(tex(r"x_n\in[a,b],\qquad f(x_n)>n,\quad n=1,2,\ldots", 38, RED), -2.5)
        self.until_phrase("Յուրաքանչյուր բնական էն-ի համար")
        self.play(FadeIn(points[3:]), FadeIn(general), run_time=0.9)
        self.finish_beat()

        self.beat("compactness")
        self.until_phrase("Ընտրված կետերը մնում են ա, բե հատվածում")
        self.play(Circumscribe(segment, color=BLUE, buff=0.12), run_time=0.8)
        selection = self.bottom(tex(r"x_{n_k}\longrightarrow c", 42, BLUE), -1.4)
        self.until_phrase("Բոլցանո-Վայերշտրասի լեմմայով")
        self.play(FadeOut(assumption), FadeOut(heading), FadeIn(selection), run_time=0.65)
        # Only a schematic of the extraction: no values of f are assigned to the input positions.
        picks = (0, 2, 4)
        rings = VGroup(*[Circle(radius=0.14, color=ORANGE, stroke_width=4).move_to(points[i]) for i in picks])
        subnames = VGroup(*[tex(rf"x_{{n_{k}}}", 30, BLUE).next_to(rings[k - 1], UP, buff=0.15)
                            for k in (1, 2, 3)])
        subnames[2].shift(UP * 0.75)
        self.until_phrase("առաջին")
        self.play(FadeOut(names), Create(rings[0]), FadeIn(subnames[0]), run_time=0.55)
        self.until_phrase("երկրորդ")
        self.play(Create(rings[1]), FadeIn(subnames[1]), run_time=0.55)
        self.until_phrase("երրորդ անդամները")
        self.play(Create(rings[2]), FadeIn(subnames[2]), run_time=0.55)
        c = VGroup(Dot(nl.n2p(1), color=ORANGE, radius=0.075),
                   tex("c", 32, ORANGE).next_to(nl.n2p(1), DOWN, buff=0.2))
        neighborhood = Rectangle(width=0.5, height=0.5, stroke_width=0, fill_color=ORANGE,
                                 fill_opacity=0.16).move_to(nl.n2p(1)).set_z_index(-1)
        approaches = VGroup(*[Arrow(nl.n2p(xs[i]) + DOWN * 0.7, nl.n2p(1) + DOWN * 0.7,
                                    color=BLUE, buff=0.05, stroke_width=3) for i in (0, 1)])
        self.until_phrase("Սահմանը նշանակենք ցե")
        self.play(FadeIn(c), FadeIn(neighborhood), *[GrowArrow(a) for a in approaches], run_time=0.9)
        closed = self.panel(tex(r"a\le c\le b", 36, BLUE), -0.8)
        self.until_phrase("Քանի որ հատվածը փակ է")
        self.play(FadeIn(closed), Circumscribe(c, color=ORANGE, buff=0.1), run_time=0.8)
        self.finish_beat()

        self.beat("contradiction")
        finite = self.bottom(tex(r"f(x_{n_k})\longrightarrow f(c)\in\mathbb R", 42, BLUE), -1.4)
        self.until_phrase("Ցե կետում անընդհատությունից")
        self.play(FadeOut(selection), FadeIn(finite), run_time=0.7)
        self.until_phrase("Հիշենք հաջորդականային հատկությունը")
        self.play(Wiggle(finite, scale_value=1.1), run_time=0.8)
        infinite = self.bottom(tex(r"f(x_{n_k})>n_k\longrightarrow+\infty", 42, RED), -2.5)
        self.until_phrase("Բայց արժեքները մեծ են իրենց աճող համարներից")
        self.play(FadeOut(general), FadeIn(infinite), run_time=0.7)
        self.until_phrase("Ստացանք հակասություն")
        self.play(Circumscribe(finite, color=RED, stroke_width=4),
                  Circumscribe(infinite, color=RED, stroke_width=4), run_time=1.0)
        self.finish_beat()

        self.beat("lower_bound")
        self.fade_all(keep=[head], run_time=0.4)
        upper = tex(r"f(x)\le M", 46, ORANGE).move_to([0, 2.0, 0])
        self.until_phrase("Ուրեմն ֆունկցիան վերևից սահմանափակ է")
        self.play(FadeIn(upper), run_time=0.6)
        negative = VGroup(tex("-f", 44, BLUE), label("անընդհատ է", 30)).arrange(RIGHT, buff=0.3)
        negative.move_to([0, 0.8, 0])
        self.until_phrase("Նույն դատողությունը կիրառենք անընդհատ մինուս էֆ ֆունկցիային")
        self.play(FadeIn(negative), run_time=0.7)
        bound = tex(r"-f(x)\le C", 44, BLUE).move_to([0, -0.35, 0])
        self.until_phrase("Այն վերևից սահմանափակ է")
        self.play(FadeIn(bound), run_time=0.6)
        lower = tex(r"m=-C\le f(x)\le M", 48, ORANGE).move_to([0, -1.7, 0])
        self.until_phrase("Նշանը փոխելով")
        self.play(FadeIn(lower), run_time=0.7)
        self.until_phrase("Առաջին թեորեմն ապացուցված է")
        self.play(Circumscribe(lower, color=ORANGE, stroke_width=4), run_time=0.9)
        self.finish_beat()

    def extrema_statement(self, head):
        self.beat("supremum")
        ax, deco, graph, ends, segment, name = self.arch_view()
        top = self.hline(ax, 2, "M", (-0.12, 2.12))
        low = self.hline(ax, 1, "m", (-0.12, 2.12))
        definitions = VGroup(tex(r"M=\sup_{[a,b]} f(x)", 38, ORANGE),
                             tex(r"m=\inf_{[a,b]} f(x)", 38, ORANGE)).arrange(RIGHT, buff=0.8)
        self.bottom(definitions, -1.55)
        self.until_phrase("Մեծ էմը նշանակի արժեքների ճշգրիտ վերին եզրը")
        self.play(Create(ax), FadeIn(deco), Create(graph), FadeIn(ends), Create(segment), FadeIn(name),
                  Create(top), FadeIn(definitions[0]), run_time=1.0)
        self.until_phrase("փոքր էմը՝ ճշգրիտ ստորին եզրը")
        self.play(Create(low), FadeIn(definitions[1]), run_time=0.7)
        distinction = self.bottom(label("վերին եզր լինելը և արժեք լինելը տարբեր են", 28), -2.65)
        self.until_phrase("Վերին եզր լինելը դեռ չի նշանակում ֆունկցիայի արժեք լինել")
        self.play(FadeIn(distinction), run_time=0.65)
        candidate = self.hline(ax, 1.6, "E<M", (-0.12, 2.12), RED)
        radius = math.sqrt(2 - 1.6)
        escaping = ax.plot(arch, x_range=[1 - radius, 1 + radius], color=RED, stroke_width=9)
        self.until_phrase("Ճշգրիտ վերին եզրից փոքր թիվն այլևս վերին եզր չէ")
        self.play(Create(candidate), Create(escaping), FadeIn(self.halo(escaping)), run_time=0.8)
        self.play(Wiggle(candidate[1], scale_value=1.2), run_time=0.8)
        self.finish_beat()

        self.beat("second_statement")
        number = self.panel(label("Թեորեմ 2.4", 28, ORANGE), 0.6)
        self.until_phrase("Թեորեմ երկու կետ չորս")
        # Remove both the red curve and its halo without disturbing the blue graph.
        self.fade_all(keep=[head, ax, deco, graph, ends, segment, name, top, low], run_time=0.4)
        self.play(FadeIn(number), run_time=0.5)
        premise = self.bottom(VGroup(tex("f", 34, BLUE), label("անընդհատ է", 26),
                                     tex("[a,b]", 34, BLUE)).arrange(RIGHT, buff=0.2), -1.35)
        self.until_phrase("Եթե ֆունկցիան անընդհատ է հատվածում")
        frame, word = self.reading(premise, "եթե", link=VGroup(graph, segment), color=BLUE)
        maximum = Dot(ax.c2p(1, 2), color=ORANGE, radius=0.09)
        minimum = VGroup(*[Dot(ax.c2p(x, 1), color=ORANGE, radius=0.09) for x in (0, 2)])
        self.until_phrase("ընդունում է իր մեծագույն")
        self.play(FadeIn(maximum), Circumscribe(maximum, Circle, color=ORANGE, buff=0.1), run_time=0.7)
        self.until_phrase("փոքրագույն արժեքները")
        self.play(FadeIn(minimum), run_time=0.4)
        self.play(Wiggle(minimum, scale_value=1.4), run_time=0.7)
        clauses = VGroup(tex(r"\exists c,d\in[a,b]", 36, BLUE), tex("f(c)=M", 36, ORANGE),
                         tex("f(d)=m", 36, ORANGE)).arrange(RIGHT, buff=0.75)
        self.bottom(clauses, -2.65)
        self.until_phrase("հատվածում գոյություն ունեն կետեր")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(clauses[0], "գոյություն ունի", frame, segment, BLUE)
        self.until_phrase("արժեքները հավասար են մեծ էմին")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(clauses[1], "ապա", frame, maximum, ORANGE)
        self.until_phrase("փոքր էմին")
        self.play(FadeOut(word), run_time=0.15)
        self.reading(clauses[2], "ապա", frame, minimum, ORANGE)
        self.finish_beat()

    def reciprocal_proof(self, head):
        self.beat("reciprocal")
        assumption = VGroup(label("Ենթադրենք՝", 28, RED), tex(r"M\notin f([a,b])", 42, RED))
        assumption.arrange(RIGHT, buff=0.3).move_to([0, 2.1, 0])
        self.until_phrase("Գրքի առաջին ապացույցում ենթադրում ենք")
        self.play(FadeIn(assumption), run_time=0.7)
        positive = tex(r"M-f(x)>0,\qquad x\in[a,b]", 42, BLUE).move_to([0, 0.9, 0])
        self.until_phrase("Մեծ էմ հանած էֆ իքսն ամեն կետում դրական է")
        frame, word = self.reading(positive, "ամեն", color=BLUE)
        auxiliary = tex(r"\varphi(x)=\frac{1}{M-f(x)}", 52, BLUE).move_to([0, -0.7, 0])
        self.until_phrase("Դիտարկենք օժանդակ ֆունկցիան")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(auxiliary, "օժանդակ ֆունկցիա", frame, color=BLUE)
        continuous = self.bottom(VGroup(tex(r"\varphi", 36, BLUE), label("անընդհատ է հատվածում", 28))
                                 .arrange(RIGHT, buff=0.25), -2.3)
        self.until_phrase("Հայտարարը չի զրոյանում")
        self.play(Circumscribe(auxiliary, color=BLUE, stroke_width=4), run_time=0.8)
        self.until_phrase("օժանդակ ֆունկցիան անընդհատ է նույն հատվածում")
        self.play(FadeIn(continuous), run_time=0.7)
        self.finish_beat()

        self.beat("reciprocal_bound")
        self.until_phrase("Առաջին թեորեմով")
        self.play(FadeOut(positive), FadeOut(auxiliary), FadeOut(continuous), FadeOut(frame), FadeOut(word),
                  run_time=0.45)
        first = tex(r"0<\frac{1}{M-f(x)}\le\mu,\qquad\mu>0", 44, BLUE).move_to([0, 0.85, 0])
        self.until_phrase("օժանդակ ֆունկցիան սահմանափակ է մի դրական մյու թվով")
        self.play(FadeIn(first), run_time=0.75)
        second = tex(r"M-f(x)\ge\frac1\mu", 44, INK).move_to([0, -0.35, 0])
        self.until_phrase("Քանի որ բոլոր մեծությունները դրական են")
        self.play(FadeIn(second), run_time=0.7)
        smaller = tex(r"f(x)\le M-\frac1\mu<M", 46, RED).move_to([0, -1.65, 0])
        self.until_phrase("էֆ իքսը մեծ չէ մեծ էմ հանած մեկ բաժանած մյու թվից")
        self.play(FadeIn(smaller), run_time=0.75)
        left, right = np.array([-2.1, -2.95, 0]), np.array([2.1, -2.95, 0])
        distance = DoubleArrow(left, right, buff=0, color=ORANGE, stroke_width=4)
        distance_name = tex(r"1/\mu>0", 32, ORANGE).next_to(distance, DOWN, buff=0.1)
        endpoints = VGroup(tex(r"M-1/\mu", 32, RED).move_to(left + UP * 0.4),
                           tex("M", 32, ORANGE).move_to(right + UP * 0.4))
        self.until_phrase("Ահա մեծ էմից խիստ փոքր վերին եզր")
        self.play(GrowArrow(distance), FadeIn(distance_name), FadeIn(endpoints), run_time=0.65)
        self.until_phrase("Սա հակասում է")
        self.play(Circumscribe(smaller, color=RED, stroke_width=4), Wiggle(assumption), run_time=1.0)
        self.finish_beat()

    def maximizing_sequence(self, head):
        self.beat("near_sup")
        ax, deco, graph, ends, segment, name = self.arch_view()
        top = self.hline(ax, 2, "M", (-0.12, 2.12))
        tag = self.panel(label("Երկրորդ ապացույցը", 24, ORANGE), 0.8)
        self.until_phrase("Երկրորդ ապացույցը հաջորդականություններով է")
        self.play(Create(ax), FadeIn(deco), Create(graph), FadeIn(ends), Create(segment), FadeIn(name),
                  Create(top), FadeIn(tag), run_time=0.9)
        level = self.hline(ax, 1, "M-1", (-0.12, 2.12))
        shade = self.strip(ax, 1, 2, (-0.12, 2.12))
        points = VGroup(*[Dot(ax.c2p(near_top(n), float(arch(near_top(n)))), color=BLUE, radius=0.075)
                          for n in (1, 2, 3)])
        inputs = VGroup(*[Dot(ax.c2p(near_top(n), 0), color=BLUE, radius=0.055) for n in (1, 2, 3)])
        guides = VGroup(*[DashedLine(inputs[n - 1].get_center(), points[n - 1].get_center(),
                                    color=BLUE, stroke_width=1.5) for n in (1, 2, 3)])
        read = self.bottom(tex(r"f(x_1)>M-1", 40, BLUE), -1.65)
        self.until_phrase("Մեծ էմ հանած մեկ թիվը վերին եզր չէ")
        self.play(Create(level), FadeIn(shade), run_time=0.65)
        self.until_phrase("ընտրենք իքս մեկ")
        self.play(FadeIn(points[0]), FadeIn(inputs[0]), Create(guides[0]), FadeIn(read),
                  run_time=0.7)
        self.until_phrase("Հետո իքս երկու՝ մեծ էմ հանած մեկ երկրորդից վեր")
        self.play(Transform(level, self.hline(ax, 1.5, None, (-0.12, 2.12))),
                  Transform(shade, self.strip(ax, 1.5, 2, (-0.12, 2.12))),
                  points[0].animate.set_color(RED).scale(1.3), read.animate.set_color(RED), run_time=0.6)
        failure = Circle(radius=0.16, color=RED, stroke_width=5).set_fill(RED, opacity=0.22).move_to(points[0])
        bad_read = self.bottom(tex(r"f(x_1)<M-\frac12", 40, RED), -1.65)
        self.play(FadeIn(failure), FadeOut(read), FadeIn(bad_read), run_time=0.35)
        read = self.bottom(tex(r"f(x_2)>M-\frac12", 40, BLUE), -1.65)
        self.play(FadeOut(failure), FadeOut(bad_read), FadeIn(read), points[0].animate.set_opacity(0.35),
                  FadeIn(points[1]), FadeIn(inputs[1]), Create(guides[1]), run_time=0.7)
        self.until_phrase("իքս երեք՝ մեծ էմ հանած մեկ երրորդից վեր")
        self.play(Transform(level, self.hline(ax, 2 - 1 / 3, None, (-0.12, 2.12))),
                  Transform(shade, self.strip(ax, 2 - 1 / 3, 2, (-0.12, 2.12))),
                  points[1].animate.set_color(RED).scale(1.3), read.animate.set_color(RED), run_time=0.6)
        failure = Circle(radius=0.16, color=RED, stroke_width=5).set_fill(RED, opacity=0.22).move_to(points[1])
        bad_read = self.bottom(tex(r"f(x_2)<M-\frac13", 40, RED), -1.65)
        self.play(FadeIn(failure), FadeOut(read), FadeIn(bad_read), run_time=0.35)
        read = self.bottom(tex(r"f(x_3)>M-\frac13", 40, BLUE), -1.65)
        self.play(FadeOut(failure), FadeOut(bad_read), FadeIn(read), points[1].animate.set_opacity(0.35),
                  FadeIn(points[2]), FadeIn(inputs[2]), Create(guides[2]), run_time=0.7)
        general = self.bottom(tex(r"M-\frac1n<f(x_n)\le M,\qquad x_n\in[a,b]", 40, BLUE), -2.7)
        extra = VGroup(*[Dot(ax.c2p(near_top(n), float(arch(near_top(n)))), color=BLUE, radius=0.055)
                         for n in (4, 6, 10, 16, 25, 40)])
        self.until_phrase("Ընդհանուր դեպքում արժեքը մեծ էմից տարբերվում է")
        self.play(FadeIn(general), FadeIn(extra), run_time=0.8)
        self.play(Circumscribe(shade, color=ORANGE, buff=0.06, stroke_width=4), run_time=0.8)
        self.finish_beat()

        self.beat("attain")
        sequence = self.bottom(tex(r"x_{n_k}\to c\in[a,b]", 40, BLUE), -1.6)
        self.until_phrase("Բոլցանո-Վայերշտրասով ընտրենք")
        self.play(Circumscribe(segment, color=BLUE, buff=0.08), run_time=0.6)
        c = tex("c", 32, BLUE).next_to(ax.c2p(1, 0), DOWN, buff=0.18)
        approaching = VGroup(Arrow(ax.c2p(0.65, 0.35), ax.c2p(0.98, 0.35), color=BLUE, buff=0),
                             Arrow(ax.c2p(1.35, 0.35), ax.c2p(1.02, 0.35), color=BLUE, buff=0))
        self.until_phrase("դեպի ցե կետը")
        self.play(FadeOut(read), FadeIn(sequence), FadeOut(tag), FadeIn(c),
                  *[GrowArrow(a) for a in approaching], run_time=0.65)
        continuity = self.panel(tex(r"f(x_{n_k})\to f(c)", 34, BLUE), 0.65)
        self.until_phrase("անընդհատությունից արժեքները ձգտում են էֆ ցե-ին")
        self.play(FadeIn(continuity), run_time=0.65)
        subseq = self.bottom(tex(r"M-\frac1{n_k}<f(x_{n_k})\le M", 40, BLUE), -2.7)
        self.until_phrase("Անցնենք սահմանի")
        self.play(FadeOut(general), FadeIn(subseq), run_time=0.6)
        weak = self.panel(tex(r"f(c)\ge M", 36, ORANGE), -0.25)
        self.until_phrase("էֆ ցեն մեծ է կամ հավասար մեծ էմից")
        self.play(FadeIn(weak), run_time=0.4)
        self.play(Wiggle(weak, scale_value=1.15), run_time=0.7)
        reverse = self.panel(tex(r"f(c)\le M", 36, ORANGE), -1.05)
        self.until_phrase("Բայց վերին եզրից մեծ լինել չի կարող")
        self.play(FadeIn(reverse), run_time=0.6)
        equality = self.bottom(tex(r"f(c)=M=\max_{[a,b]} f", 44, ORANGE), -2.7)
        hit = Dot(ax.c2p(1, 2), color=ORANGE, radius=0.1)
        self.until_phrase("Հետևաբար, էֆ ցեն հավասար է մեծ էմին")
        self.play(FadeOut(subseq), FadeIn(equality), FadeIn(hit),
                  Circumscribe(hit, Circle, color=ORANGE, buff=0.12), run_time=0.9)
        self.finish_beat()

        self.beat("minimum")
        negate = self.bottom(tex(r"\max_{[a,b]}(-f)=-\min_{[a,b]}f", 42, BLUE), -1.6)
        self.until_phrase("Փոքրագույն արժեքի համար ապացույցը կիրառենք մինուս էֆին")
        self.play(FadeOut(sequence), FadeOut(weak), FadeOut(reverse), FadeOut(continuity),
                  FadeOut(approaching), FadeIn(negate), run_time=0.7)
        self.until_phrase("Նրա մեծագույն արժեքը")
        self.play(Wiggle(negate, scale_value=1.1), run_time=0.8)
        maximum_identity = self.bottom(tex(r"M=\sup f=\max f", 40, ORANGE), -2.55)
        minimum_identity = self.bottom(tex(r"m=\inf f=\min f", 40, ORANGE), -3.25)
        self.until_phrase("Ճշգրիտ վերին եզրը մաքսիմումն է")
        self.play(FadeOut(equality), FadeIn(maximum_identity), run_time=0.6)
        low = self.hline(ax, 1, "m", (-0.12, 2.12))
        hits = VGroup(*[Dot(ax.c2p(x, 1), color=ORANGE, radius=0.095) for x in (0, 2)])
        self.until_phrase("ճշգրիտ ստորին եզրը՝ մինիմումը")
        self.play(FadeIn(minimum_identity), Create(low), FadeIn(hits), run_time=0.7)
        self.until_phrase("հնարավոր է՝ նաև ծայրերում")
        self.play(Wiggle(hits, scale_value=1.5), run_time=0.9)
        self.finish_beat()

    def inverse_view(self, include_zero):
        ax, deco = self.axes([0, 1.12, 1], [0, 8.6, 2], ((0, "0"), (1, "1")))
        graph = VGroup(ax.plot(lambda x: 1 / x, x_range=[1 / 8.3, 1], color=BLUE, stroke_width=4),
                       Arrow(ax.c2p(1 / 7.5, 7.5), ax.c2p(1 / 8.55, 8.55),
                             color=BLUE, buff=0, stroke_width=4))
        endpoint = Dot(ax.c2p(1, 1), color=BLUE, radius=0.075)
        origin = Dot(ax.c2p(0, 0), color=BLUE, radius=0.075) if include_zero else self.hole(ax.c2p(0, 0))
        if include_zero:
            formula = VGroup(tex("f(x)=", 34, BLUE),
                             tex(r"\begin{cases}0,&x=0\\1/x,&0<x\le1\end{cases}", 34, BLUE))
        else:
            formula = VGroup(tex("f(x)=1/x", 34, BLUE), tex(r"x\in(0,1]", 34, BLUE))
        formula.arrange(DOWN, buff=0.2)
        return ax, deco, graph, endpoint, origin, self.panel(formula, 1.8)

    def inverse_witnesses(self, ax):
        return VGroup(*[VGroup(Dot(ax.c2p(1 / (n + 1), n + 1), radius=0.065, color=BLUE),
                                Dot(ax.c2p(1 / (n + 1), 0), radius=0.05, color=BLUE),
                                DashedLine(ax.c2p(1 / (n + 1), 0), ax.c2p(1 / (n + 1), n + 1),
                                           color=BLUE, stroke_width=1.3)) for n in range(1, 8)])

    def inverse_search(self, ax):
        level = ValueTracker(2)
        candidate = always_redraw(lambda: self.hline(ax, level.get_value(), "M", (0, 1.12)))
        escaped = always_redraw(lambda: ax.plot(lambda x: 1 / x,
                                               x_range=[1 / 8.3, 1 / level.get_value()],
                                               color=RED, stroke_width=9))
        halo = always_redraw(lambda: self.halo(escaped))
        gap = always_redraw(lambda: DoubleArrow(ax.c2p(1 / (level.get_value() + 1), level.get_value()),
                                                ax.c2p(1 / (level.get_value() + 1), level.get_value() + 1),
                                                buff=0, color=RED, stroke_width=4))
        return level, candidate, escaped, halo, gap

    def open_unbounded(self, head):
        self.beat("open_unbounded")
        ax, deco, graph, end, origin, name = self.inverse_view(False)
        self.until_phrase("Ինչո՞ւ է պետք փակությունը")
        self.play(Create(ax), FadeIn(deco), run_time=0.65)
        self.until_phrase("Մեկ բաժանած իքսը դիտարկենք")
        self.play(Create(graph), FadeIn(end), FadeIn(origin), FadeIn(name), run_time=0.9)
        level, candidate, escaped, halo, gap = self.inverse_search(ax)
        self.until_phrase("Կա՞ որևէ վերին եզր")
        self.play(Create(candidate), FadeIn(escaped), FadeIn(halo), GrowArrow(gap), run_time=0.6)
        self.play(level.animate.set_value(6), run_time=1.6)
        seq = self.bottom(tex(r"x_n=\frac1{n+1}\to0,\qquad f(x_n)=n+1\to+\infty", 40, BLUE), -1.6)
        witnesses = self.inverse_witnesses(ax)
        self.until_phrase("Իքս էնը վերցնենք մեկ բաժանած էն գումարած մեկ")
        self.play(FadeIn(seq), LaggedStart(*[FadeIn(p) for p in witnesses], lag_ratio=0.12), run_time=1.4)
        arrow = Arrow(ax.c2p(0.5, 0) + DOWN * 1.4, ax.c2p(0.02, 0) + DOWN * 1.4,
                      color=BLUE, buff=0, stroke_width=4)
        self.until_phrase("Կետերը ձգտում են զրոյի")
        self.play(GrowArrow(arrow), run_time=0.7)
        outside = self.bottom(tex(r"0\notin(0,1]", 44, RED), -2.75)
        self.until_phrase("Զրոն տիրույթից դուրս է")
        self.play(FadeIn(outside), Circumscribe(origin, Circle, color=RED, buff=0.12), run_time=0.9)
        self.finish_beat()

    def diagonal_view(self, broken=False):
        ax, deco = self.axes([0, 1.12, 1], [0, 1.2, 1], ((0, "0"), (1, "1")), ((1, "1"),))
        graph = ax.plot(lambda x: x, x_range=[0, 1], color=BLUE, stroke_width=4)
        hole = self.hole(ax.c2p(1, 1))
        left = Dot(ax.c2p(0, 0), color=BLUE, radius=0.07)
        end = Dot(ax.c2p(1, 0), color=BLUE, radius=0.075) if broken else VGroup()
        return ax, deco, graph, hole, left, end

    def rival_search(self, ax):
        t = ValueTracker(0.2)
        chosen = always_redraw(lambda: Dot(ax.c2p(t.get_value(), t.get_value()), radius=0.09, color=BLUE))
        rival = always_redraw(lambda: Dot(ax.c2p((t.get_value() + 1) / 2, (t.get_value() + 1) / 2),
                                          radius=0.10, color=RED))
        bad = always_redraw(lambda: Line(ax.c2p(t.get_value(), t.get_value()),
                                         ax.c2p((t.get_value() + 1) / 2, (t.get_value() + 1) / 2),
                                         color=RED, stroke_width=9))
        halo = always_redraw(lambda: self.halo(bad))
        distance = always_redraw(lambda: DoubleArrow(ax.c2p((t.get_value() + 1) / 2, t.get_value()),
                                                     ax.c2p((t.get_value() + 1) / 2, (t.get_value() + 1) / 2),
                                                     buff=0, color=RED, stroke_width=4,
                                                     max_tip_length_to_length_ratio=0.22))
        return t, chosen, rival, bad, halo, distance

    def open_unattained(self, head):
        self.beat("open_unattained")
        ax, deco, graph, hole, left, _ = self.diagonal_view()
        self.until_phrase("Փակության բացակայությունը")
        self.play(Create(ax), FadeIn(deco), run_time=0.65)
        name = self.panel(VGroup(tex("f(x)=x", 34, BLUE), tex(r"x\in[0,1)", 34, BLUE))
                          .arrange(DOWN, buff=0.2), 1.8)
        self.until_phrase("Էֆ իքս հավասար իքս")
        self.play(Create(graph), FadeIn(hole), FadeIn(left), FadeIn(name), run_time=0.8)
        top = self.hline(ax, 1, "1", (0, 1.12))
        supremum = self.panel(tex(r"\sup f=1", 34, ORANGE), 0.6)
        # Replace the ordinary y=1 tick before the longer edge label occupies that height.
        self.until_phrase("Ճշգրիտ վերին եզրը մեկ է")
        self.play(FadeOut(deco[-1]), Create(top), FadeIn(supremum),
                  Circumscribe(hole, Circle, color=ORANGE, buff=0.12), run_time=0.8)
        t, chosen, rival, bad, halo, distance = self.rival_search(ax)
        question = self.bottom(tex(r"f(x)=x=\max f\quad ?", 40, BLUE), -1.6)
        self.until_phrase("Կարո՞ղ է այլ արժեք մաքսիմում լինել")
        self.play(FadeIn(chosen), FadeIn(question), run_time=0.65)
        witness = self.bottom(tex(r"x'=\frac{x+1}{2},\qquad x<x'<1,\qquad f(x')>f(x)", 38, RED), -2.75)
        self.until_phrase("Ցանկացած ընտրված կետից աջ")
        self.play(FadeIn(rival), FadeIn(bad), FadeIn(halo), GrowArrow(distance), FadeIn(witness), run_time=0.7)
        self.play(t.animate.set_value(0.8), run_time=2.1)
        self.play(Circumscribe(witness, color=RED, stroke_width=4), run_time=0.8)
        self.finish_beat()

    def unbounded_domain(self, head):
        self.beat("unbounded_domain")
        ax, deco = self.axes([0, 7.8, 2], [0, 7.8, 2], ((0, "0"),))
        domain = self.bottom(tex(r"[0,+\infty)", 44, BLUE), -1.6)
        self.until_phrase("Հիմա պահենք փակությունը")
        self.play(Create(ax), FadeIn(deco), FadeIn(domain), run_time=0.7)
        graph = ax.plot(lambda x: x, x_range=[0, 7.3], color=BLUE, stroke_width=4)
        extension = Arrow(ax.c2p(6.6, 6.6), ax.c2p(7.6, 7.6), color=BLUE, buff=0, stroke_width=4)
        name = self.panel(tex("f(x)=x", 38, BLUE), 1.9)
        self.until_phrase("Էֆ իքս հավասար իքս ֆունկցիան")
        self.play(Create(graph), FadeIn(Dot(ax.c2p(0, 0), color=BLUE)), GrowArrow(extension), FadeIn(name), run_time=0.8)
        m = ValueTracker(1.5)
        candidate = always_redraw(lambda: self.hline(ax, m.get_value(), "M", (0, 7.8)))
        failure = always_redraw(lambda: Line(ax.c2p(m.get_value(), m.get_value()), ax.c2p(7.3, 7.3),
                                             color=RED, stroke_width=9))
        halo = always_redraw(lambda: self.halo(failure))
        distance = always_redraw(lambda: DoubleArrow(ax.c2p(m.get_value() + 1, m.get_value()),
                                                     ax.c2p(m.get_value() + 1, m.get_value() + 1),
                                                     color=RED, buff=0, stroke_width=4))
        self.until_phrase("Ցանկացած մեծ էմ վերին եզրի թեկնածուից")
        self.play(Create(candidate), FadeIn(failure), FadeIn(halo), GrowArrow(distance), run_time=0.65)
        self.play(m.animate.set_value(5.8), run_time=2.0)
        divergence = self.bottom(tex(r"x_n=n\to+\infty,\qquad f(x_n)=n\to+\infty", 40, RED), -2.75)
        self.until_phrase("Ընտրված կետերը հեռանում են անվերջություն")
        self.play(FadeIn(divergence), run_time=0.7)
        self.until_phrase("զուգամետ ենթահաջորդականություն ընտրել չենք կարող")
        self.play(Wiggle(divergence, scale_value=1.1), run_time=0.8)
        self.finish_beat()

    def discontinuous_unbounded(self, head):
        self.beat("discontinuous_unbounded")
        ax, deco, graph, end, origin, name = self.inverse_view(True)
        self.until_phrase("Իսկ անընդհատությո՞ւնը")
        self.play(Create(ax), FadeIn(deco), run_time=0.65)
        self.until_phrase("զրոյում արժեքը զրո")
        zero = self.panel(tex("f(0)=0", 36, BLUE), 0.65)
        self.play(FadeIn(origin), FadeIn(zero), run_time=0.6)
        self.until_phrase("դրական իքսերի համար՝ մեկ բաժանած իքս")
        self.play(Create(graph), FadeIn(end), FadeIn(name), run_time=0.8)
        seq = self.bottom(tex(r"x_n=\frac1{n+1}\to0,\qquad f(x_n)=n+1\to+\infty", 40, BLUE), -1.6)
        witnesses = self.inverse_witnesses(ax)
        self.until_phrase("Կետերը կրկին ձգտում են զրոյի")
        self.play(FadeIn(seq), LaggedStart(*[FadeIn(p) for p in witnesses], lag_ratio=0.1), run_time=1.2)
        broken = self.bottom(tex(r"f(x_n)\not\longrightarrow f(0)", 42, RED), -2.75)
        self.until_phrase("Ֆունկցիան զրոյում անընդհատ չէ")
        self.play(FadeIn(broken), Circumscribe(origin, Circle, color=RED, buff=0.12), run_time=0.8)
        level, candidate, escaped, halo, gap = self.inverse_search(ax)
        self.until_phrase("Կա՞ որևէ վերին եզր")
        self.play(Create(candidate), FadeIn(escaped), FadeIn(halo), GrowArrow(gap), run_time=0.6)
        self.play(level.animate.set_value(6), run_time=1.6)
        self.finish_beat()

    def discontinuous_bounded(self, head):
        self.beat("discontinuous_bounded")
        ax, deco, graph, hole, left, end = self.diagonal_view(True)
        self.until_phrase("Խզումով ֆունկցիան կարող է նաև սահմանափակ լինել")
        self.play(Create(ax), FadeIn(deco), run_time=0.65)
        formula = self.panel(VGroup(tex("f(x)=", 34, BLUE),
                                    tex(r"\begin{cases}x,&0\le x<1\\0,&x=1\end{cases}", 34, BLUE))
                             .arrange(DOWN, buff=0.2), 1.8)
        self.until_phrase("էֆ իքս հավասար իքս՝ մինչև մեկ")
        self.play(Create(graph), FadeIn(hole), FadeIn(left), run_time=0.75)
        self.until_phrase("իսկ մեկում արժեքը սահմանենք զրո")
        self.play(FadeIn(end), FadeIn(formula), run_time=0.65)
        self.play(Wiggle(end, scale_value=1.5), run_time=0.7)
        bound = self.bottom(tex(r"0\le f(x)<1,\quad x\in[0,1]", 40, BLUE), -1.6)
        top = self.hline(ax, 1, "1", (0, 1.12))
        supremum = self.panel(tex(r"\sup f=1", 34, ORANGE), 0.2)
        self.until_phrase("Ճշգրիտ վերին եզրը մեկ է")
        self.play(FadeOut(deco[-1]), Create(top), FadeIn(supremum), FadeIn(bound), run_time=0.7)
        self.until_phrase("ոչ մի կետում չի ընդունվում")
        self.play(Circumscribe(hole, Circle, color=RED, buff=0.12), run_time=0.7)
        t, chosen, rival, bad, halo, distance = self.rival_search(ax)
        self.until_phrase("Որևէ ավելի փոքր արժեք մաքսիմո՞ւմ է")
        self.play(FadeIn(chosen), run_time=0.6)
        witness = self.bottom(tex(r"x'=\frac{y+1}{2}<1,\qquad f(x')>y", 40, RED), -2.75)
        self.until_phrase("Նրանից մեծ, բայց մեկից փոքր արժեք միշտ կգտնենք")
        self.play(FadeIn(rival), FadeIn(bad), FadeIn(halo), GrowArrow(distance), FadeIn(witness), run_time=0.7)
        self.play(t.animate.set_value(0.8), run_time=1.8)
        self.until_phrase("Այստեղ երկրորդ թեորեմը կիրառելի չէ")
        self.play(Circumscribe(formula, color=RED, stroke_width=4), run_time=0.8)
        self.finish_beat()

    def proof_map(self, head):
        self.beat("proof_map")
        rows = [VGroup(label("սահմանափակ տիրույթ", 28, BLUE), tex(r"\Longrightarrow", 36),
                       tex(r"x_{n_k}\to c", 38, BLUE)).arrange(RIGHT, buff=0.4),
                VGroup(label("փակ տիրույթ", 28, BLUE), tex(r"\Longrightarrow", 36),
                       tex(r"c\in[a,b]", 38, BLUE)).arrange(RIGHT, buff=0.4),
                VGroup(label("անընդհատ ֆունկցիա", 28, BLUE), tex(r"\Longrightarrow", 36),
                       tex(r"f(x_{n_k})\to f(c)", 38, ORANGE)).arrange(RIGHT, buff=0.4)]
        body = VGroup(*rows).arrange(DOWN, buff=0.75, aligned_edge=LEFT).move_to([0, 0.2, 0])
        fit(body, 11.5)
        heading = label("Ապացույցի երեք պայմանը", 30).move_to([0, 2.35, 0])
        self.until_phrase("Տիրույթի սահմանափակությունը")
        self.play(FadeIn(heading), run_time=0.6)
        frame = None
        self.until_phrase("Տիրույթի սահմանափակությունը")
        frame, word = self.reading(rows[0], "Բոլցանո-Վայերշտրաս", frame, color=BLUE)
        self.until_phrase("Փակությունը պահում է սահմանային կետը տիրույթում")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(rows[1], "սահմանը տիրույթում է", frame, color=BLUE)
        self.until_phrase("Անընդհատությունը կետերի սահմանը փոխանցում է ֆունկցիայի արժեքներին")
        self.play(FadeOut(word), run_time=0.15)
        frame, word = self.reading(rows[2], "անցնում ենք սահմանի", frame, color=ORANGE)
        self.until_phrase("Օղակներից մեկի բացակայությամբ")
        self.play(Wiggle(frame, scale_value=1.05), run_time=0.8)
        self.finish_beat()

    def closing_card(self, head):
        self.beat("closing")
        premise = label("Հատվածում անընդհատ ֆունկցիան", 30, BLUE)
        first = VGroup(label("Թեորեմ 2.3", 26, MUTED), label("սահմանափակ է", 30, ORANGE),
                       tex(r"m\le f(x)\le M", 38, ORANGE)).arrange(RIGHT, buff=0.35)
        second = VGroup(label("Թեորեմ 2.4", 26, MUTED),
                        tex(r"M=\max f,\quad m=\min f", 38, ORANGE)).arrange(RIGHT, buff=0.35)
        conditions = VGroup(label("փակ և սահմանափակ տիրույթ", 26, BLUE),
                            label("անընդհատ ֆունկցիա", 26, BLUE)).arrange(RIGHT, buff=0.7)
        src = label(SOURCE, 22, MUTED)
        body = VGroup(premise, first, second, conditions, src).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.7, height=body.height + 0.7,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body), 12.7).move_to([0, 0.05, 0])
        self.until_phrase("Ամփոփենք")
        self.play(FadeIn(frame), FadeIn(src), run_time=0.65)
        self.until_phrase("Հատվածում անընդհատ ֆունկցիան")
        self.play(FadeIn(premise), run_time=0.6)
        self.until_phrase("սահմանափակ է")
        self.play(FadeIn(first), Circumscribe(first, color=ORANGE, stroke_width=4), run_time=0.8)
        self.until_phrase("ընդունում է իր մեծագույն և փոքրագույն արժեքները")
        self.play(FadeIn(second), run_time=0.4)
        self.play(Wiggle(second, scale_value=1.08), run_time=0.8)
        self.until_phrase("Միայն վերին ու ստորին եզրերի գոյությունը բավարար չէ")
        self.play(Indicate(second[1], color=ORANGE, scale_factor=1.1), run_time=0.8)
        self.until_phrase("փակ ու սահմանափակ տիրույթը")
        self.play(FadeIn(conditions[0]), run_time=0.6)
        self.until_phrase("ֆունկցիայի անընդհատությունը")
        self.play(FadeIn(conditions[1]), Circumscribe(conditions, color=BLUE, stroke_width=4), run_time=0.8)
        self.finish_beat()
        self.wait(3)
