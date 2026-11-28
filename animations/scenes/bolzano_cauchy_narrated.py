"""Narrated Bolzano-Cauchy theorems and the continuous inverse (Musoyan, part 1, 3.2.1-3.2.2).

Theorem 2.1: sign-preserving bisection, nested segments, Heine continuity and the two inequalities at the zero.
Theorem 2.2: translate by C; an interval has an interval image. Strict monotonicity gives a unique inverse;
its interval range gives continuity by the book's theorem 1.3. The polynomial is an illustrative example,
not an example attributed to these pages. Every new object waits for its spoken phrase.

Steps (from animations/, after review; synthesis and rendering are deliberately separate from authoring):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/bolzano_cauchy.hy.json \
        media/narration/bolzano_cauchy/
    uv run python tools/soften_breaths.py media/narration/bolzano_cauchy/
    uv run python tools/level_narration.py media/narration/bolzano_cauchy/
    uv run python tools/render_check.py scenes/bolzano_cauchy_narrated.py BolzanoCauchyNarrated
    uv run python tools/render_check.py scenes/bolzano_cauchy_narrated.py BolzanoCauchyNarrated --quality m --strict
Twenty beats, about 7-8 minutes at 700 Armenian characters per minute. Runtime follows the narration manifest.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, DashedLine, Dot, DoubleArrow,
    FadeIn, FadeOut, GrowArrow, Indicate, Line, MathTex, NumberLine, Rectangle, RoundedRectangle,
    SurroundingRectangle, Transform, UpdateFromAlphaFunc, VGroup, Wiggle,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import SequenceLimitNarrated  # noqa: E402

SOURCE = "Վ. Մուսոյան, մաս 1, կետեր 3.2.1-3.2.2, էջեր 75-79"
PANEL_X = 4.75
LEFT_END, RIGHT_END = 1.0, 2.0
BISECTION_STEPS = 6
LEVEL = 1.0


def example(x):
    return np.asarray(x) ** 2 - 2


def inverse(y):
    return np.sqrt(np.asarray(y) + 2)


def bisections(count=BISECTION_STEPS):
    """Book's indexing: x_0 is the first midpoint, [a_1,b_1] is the first retained half."""
    a, b = LEFT_END, RIGHT_END
    rows = []
    for n in range(1, count + 1):
        mid = (a + b) / 2
        value = float(example(mid))
        if value == 0:
            rows.append((n, a, b, mid, value, mid, mid))
            break
        lo, hi = (mid, b) if value < 0 else (a, mid)
        rows.append((n, a, b, mid, value, lo, hi))
        a, b = lo, hi
    return rows


class BolzanoCauchyNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "bolzano_cauchy"

    def panel(self, mob, y, width=3.65):
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def bottom(self, mob, y=-2.25, width=12.3):
        return fit(mob, width).move_to([0, y, 0])

    def axes(self, xr=(0.75, 2.15, 0.5), yr=(-1.35, 2.35, 1), height=3.4, center_y=0.9):
        # Plot's screen right edge is 2.25; panel's left edge is at least 2.925.
        ax = Axes(x_range=xr, y_range=yr, x_length=7.8, y_length=height, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.65, center_y, 0])
        names = VGroup(tex("x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.12))
        return ax, names

    def endpoint_marks(self, ax, a, b, names=("a", "b")):
        return VGroup(*[
            VGroup(Dot(ax.c2p(v, float(example(v))), color=BLUE, radius=0.075),
                   DashedLine(ax.c2p(v, ax.y_range[0]), ax.c2p(v, float(example(v))),
                              color=MUTED, stroke_width=1.6),
                   tex(name, 30, BLUE).next_to(ax.c2p(v, ax.y_range[0]), DOWN, buff=0.16))
            for v, name in zip((a, b), names)
        ])

    def window(self, ax, a, b):
        lo, hi = ax.c2p(a, ax.y_range[0]), ax.c2p(b, ax.y_range[1])
        return VGroup(Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0,
                               fill_color=BLUE, fill_opacity=0.12).move_to((lo + hi) / 2),
                      *[DashedLine(ax.c2p(v, ax.y_range[0]), ax.c2p(v, ax.y_range[1]),
                                   color=BLUE, stroke_width=2) for v in (a, b)])

    def halo(self, mob):
        return mob.copy().set_stroke(RED, width=20, opacity=0.22)

    def active(self, piece, gloss, frame=None, link=None, color=BLUE):
        """Read complete clauses; a moving frame and a gloss link each clause to its geometry."""
        box = SurroundingRectangle(piece, color=color, buff=0.11, stroke_width=3)
        word = label(gloss, 22, MUTED).next_to(piece, DOWN, buff=0.20)
        animations = [FadeIn(piece), FadeIn(word)]
        animations.append(Create(box) if frame is None else Transform(frame, box))
        if link is not None:
            animations.append(Circumscribe(link, color=color, buff=0.07, stroke_width=4))
        self.play(*animations, run_time=0.75)
        return box if frame is None else frame, word

    def construct(self):
        head = title("Բոլցանո-Կոշիի թեորեմները")
        self.add(head)
        steps = (self.zero_proof, self.jump_example, self.intermediate_value, self.interval_image,
                 self.inverse_existence, self.reflection, self.continuous_inverse, self.closing_card)
        for index, step in enumerate(steps):
            step(head)
            if index < len(steps) - 1 and index != 5:
                self.fade_all(keep=[head])

    def zero_proof(self, head):
        self.beat("hook")
        ax, names = self.axes()
        self.until_phrase("Դիտարկենք իքս քառակուսի հանած երկու ֆունկցիան")
        self.play(Create(ax), FadeIn(names), run_time=0.8)
        graph = ax.plot(example, x_range=[1, 2], color=BLUE, stroke_width=4)
        name = self.panel(tex(r"f(x)=x^2-2", 36, BLUE), 2.35)
        ends = self.endpoint_marks(ax, 1, 2, ("1", "2"))
        self.play(Create(graph), FadeIn(name), FadeIn(ends), run_time=1.0)
        left_read = self.panel(tex(r"f(1)=-1", 36, BLUE), 1.3)
        right_read = self.panel(tex(r"f(2)=2", 36, BLUE), 0.35)
        self.until_phrase("Ձախ ծայրում արժեքը մինուս մեկ է")
        self.play(FadeIn(left_read), Indicate(ends[0][0], color=BLUE, scale_factor=1.6), run_time=0.8)
        self.until_phrase("աջում՝ երկու")
        self.play(FadeIn(right_read), Indicate(ends[1][0], color=BLUE, scale_factor=1.6), run_time=0.8)
        zero_guide = DashedLine(ax.c2p(0.75, 0), ax.c2p(2.15, 0), color=ORANGE, stroke_width=2.5)
        zero_label = tex("0", 30, ORANGE).next_to(ax.c2p(0.75, 0), LEFT, buff=0.15)
        root = Dot(ax.c2p(math.sqrt(2), 0), color=ORANGE, radius=0.085)
        self.until_phrase("Գրաֆիկը հատում է զրոյական մակարդակը")
        self.play(Create(zero_guide), FadeIn(zero_label), FadeIn(root), run_time=0.8)
        continuity = self.bottom(label("Անհրաժեշտ է անընդհատություն", 30, BLUE))
        self.until_phrase("Պետք է նաև անընդհատություն")
        self.play(FadeIn(continuity), Circumscribe(graph, color=BLUE, buff=0.08), run_time=0.9)
        self.finish_beat()

        self.beat("first_theorem")
        number = self.panel(label("Թեորեմ 2.1", 28, ORANGE), -0.65)
        self.until_phrase("Բոլցանո-Կոշիի առաջին թեորեմը")
        self.play(FadeIn(number), FadeOut(continuity), FadeOut(root), run_time=0.5)
        general_ends = self.endpoint_marks(ax, 1, 2)
        self.play(FadeOut(ends), FadeOut(left_read), FadeOut(right_read), FadeIn(general_ends), run_time=0.5)
        clauses = VGroup(
            VGroup(label("անընդհատ է", 26, BLUE), tex(r"[a,b]", 34, BLUE)).arrange(RIGHT, buff=0.13),
            tex(r"f(a)f(b)<0", 36, BLUE), tex(r"\exists\ c\in(a,b)", 36, ORANGE),
            tex(r"f(c)=0", 36, ORANGE),
        ).arrange(RIGHT, buff=0.55)
        self.bottom(clauses, -2.15)
        self.until_phrase("Եթե ֆունկցիան անընդհատ է ա-ից բե հատվածում")
        reading, _ = self.active(clauses[0], "եթե", link=graph)
        self.until_phrase("ծայրակետերում ընդունում է տարբեր նշանի արժեքներ")
        reading, _ = self.active(clauses[1], "և", reading, general_ends)
        self.until_phrase("ապա գոյություն ունի հատվածի ներքին ցե կետ")
        reading, _ = self.active(clauses[2], "գոյություն ունի", reading, color=ORANGE)
        c_lab = tex("c", 30, ORANGE).next_to(root, DOWN, buff=0.17)
        self.play(FadeIn(root), FadeIn(c_lab), run_time=0.5)
        self.until_phrase("որտեղ ֆունկցիայի արժեքը զրո է")
        self.active(clauses[3], "ապա", reading, root, ORANGE)
        note = self.bottom(label("Գոյություն. միակություն չի պնդվում", 24, MUTED), -3.25)
        self.until_phrase("Միակություն չի պնդում")
        self.play(FadeIn(note), run_time=0.5)
        self.finish_beat()
        self.fade_all(keep=[head, ax, names, graph, name, zero_guide, zero_label, general_ends])

        self.beat("midpoint")
        self.until_phrase("Ապացուցենք գրքի կիսման մեթոդով")
        proof = self.panel(label("Կիսման մեթոդ", 28, BLUE), 1.3)
        self.play(FadeIn(proof), run_time=0.6)
        invariant = self.panel(VGroup(tex(r"f(a_n)<0", 36, BLUE), tex(r"f(b_n)>0", 36, BLUE))
                               .arrange(DOWN, buff=0.25), 0.05)
        self.until_phrase("ձախ ծայրի արժեքը բացասական է, աջինը՝ դրական")
        self.play(Circumscribe(general_ends, color=BLUE, buff=0.08), run_time=0.8)
        mid_formula = self.bottom(tex(r"x_0=\frac{a+b}{2}", 40, BLUE), -1.95)
        midpoint = Dot(ax.c2p(1.5, float(example(1.5))), color=BLUE, radius=0.08)
        mid_line = DashedLine(ax.c2p(1.5, -1.35), ax.c2p(1.5, 2.35), color=BLUE, stroke_width=2.5)
        self.until_phrase("Վերցնենք հատվածի միջնակետը՝ իքս զրո")
        self.play(FadeIn(mid_formula), Create(mid_line), FadeIn(midpoint), run_time=0.8)
        stop = self.bottom(tex(r"f(x_0)=0\ \Longrightarrow\ c=x_0", 38, ORANGE), -2.95)
        self.until_phrase("Եթե այնտեղ արժեքը զրո է")
        self.play(FadeIn(stop), run_time=0.6)
        self.until_phrase("կպահենք այն կեսը")
        self.play(Indicate(midpoint, color=BLUE, scale_factor=1.6), run_time=0.8)
        self.finish_beat()

        # Bars use one common scale, so their physical lengths really halve.
        nl = NumberLine(x_range=[0.75, 2.15, 0.25], length=7.8, include_ticks=False, color=MUTED)
        nl.move_to([-1.65, -1.65, 0])

        def bar(n, a, b):
            y = -1.65 - 0.30 * (n - 1)
            line = Line(nl.n2p(a), nl.n2p(b), color=BLUE, stroke_width=6).set_y(y)
            caps = VGroup(*[Line(p + DOWN * 0.07, p + UP * 0.07, color=BLUE, stroke_width=3)
                            for p in (line.get_start(), line.get_end())])
            name_n = tex(rf"[a_{n},b_{n}]", 28, BLUE).next_to([nl.n2p(1)[0], y, 0], LEFT, buff=0.18)
            return VGroup(line, caps, name_n)

        rows = bisections()
        self.beat("first_half")
        first_read = self.panel(tex(r"x_0=\frac32", 38, BLUE), 1.25)
        first_value = self.panel(tex(r"f(x_0)=\frac14>0", 36, BLUE), 0.15)
        self.until_phrase("միջնակետը երեք երկրորդն է")
        self.play(FadeOut(proof), FadeOut(mid_formula), FadeOut(stop), FadeIn(first_read), run_time=0.6)
        self.until_phrase("ֆունկցիայի արժեքը՝ մեկ քառորդը")
        self.play(FadeIn(first_value), Wiggle(midpoint, scale_value=1.7), run_time=0.8)
        retained = self.window(ax, 1, 1.5)
        bars = VGroup(bar(1, 1, 1.5))
        self.until_phrase("Պահում ենք ձախ կեսը")
        self.play(FadeIn(retained), FadeIn(bars), FadeOut(mid_line), FadeOut(general_ends), run_time=0.8)
        pair = self.endpoint_marks(ax, 1, 1.5, ("a_1", "b_1"))
        self.until_phrase("Նոր ծայրերը նշանակենք ա մեկ և բե մեկ")
        self.play(FadeIn(pair), run_time=0.6)
        self.until_phrase("Ձախում արժեքը դարձյալ բացասական է, աջում՝ դրական")
        self.play(Indicate(pair, color=BLUE, scale_factor=1.1), run_time=0.8)
        self.finish_beat()

        self.beat("second_half")
        self.until_phrase("Երկրորդ միջնակետը՝ իքս մեկ, հինգ քառորդն է")
        second_read = self.panel(tex(r"x_1=\frac54", 38, BLUE), 1.25)
        self.play(FadeOut(first_read), FadeOut(first_value), FadeIn(second_read),
                  midpoint.animate.move_to(ax.c2p(1.25, float(example(1.25)))), run_time=0.8)
        second_value = self.panel(tex(r"f(x_1)=-\frac7{16}<0", 36, BLUE), 0.15)
        self.until_phrase("արժեքը մինուս յոթ տասնվեցերորդն է")
        self.play(FadeIn(second_value), Wiggle(midpoint, scale_value=1.7), run_time=0.8)
        self.until_phrase("այս անգամ պահում ենք աջ կեսը")
        self.play(Transform(retained, self.window(ax, 1.25, 1.5)), run_time=0.8)
        second_pair = self.endpoint_marks(ax, 1.25, 1.5, ("a_2", "b_2"))
        # The lower labels are deliberately removed once the endpoints get close.
        second_pair[0].remove(second_pair[0][2])
        second_pair[1].remove(second_pair[1][2])
        self.until_phrase("Դրա ծայրերն ա երկու և բե երկուսն են")
        bars.add(bar(2, 1.25, 1.5))
        self.play(FadeOut(pair), FadeIn(second_pair), FadeIn(bars[-1]), run_time=0.7)
        self.finish_beat()

        self.beat("bisect")
        self.until_phrase("Շարունակենք նույն որոնումը")
        self.play(FadeOut(second_read), FadeOut(second_value), run_time=0.6)
        self.until_phrase("նախ ստուգում ենք միջնակետի արժեքի նշանը")
        sign_read = None
        # Sign is evaluated and held BEFORE the corresponding interval is shortened.
        for n, a, b, mid, value, lo, hi in rows[2:]:
            new_read = self.panel(tex(rf"f(x_{n-1}){'<' if value < 0 else '>'}0", 38, BLUE), 1.3)
            fades = [FadeOut(sign_read)] if sign_read is not None else []
            self.play(*fades, FadeIn(new_read), midpoint.animate.move_to(ax.c2p(mid, value)), run_time=0.5)
            self.play(Wiggle(midpoint, scale_value=1.6), run_time=0.45)
            if n == 3:
                self.until_phrase("հետո ընտրում համապատասխան կեսը")
            next_bar = bar(n, lo, hi)
            bars.add(next_bar)
            self.play(Transform(retained, self.window(ax, lo, hi)), FadeIn(next_bar), run_time=0.6)
            sign_read = new_read
        self.until_phrase("ձախ ծայրերում արժեքները բացասական են, աջ ծայրերում՝ դրական")
        self.play(FadeIn(invariant), run_time=0.5)
        self.play(Circumscribe(invariant, color=BLUE, buff=0.12), run_time=0.9)
        self.finish_beat()

        self.beat("nested")
        length = self.bottom(tex(r"b_n-a_n=\frac{b-a}{2^n}\longrightarrow0", 40, BLUE), -2.5)
        self.until_phrase("հատվածի երկարությունը")
        self.play(FadeOut(bars), FadeIn(length), FadeOut(sign_read), FadeOut(second_pair), run_time=0.7)
        self.until_phrase("Այն ձգտում է զրոյի")
        self.play(Circumscribe(length, color=BLUE, buff=0.1), run_time=0.8)
        lemma = self.panel(VGroup(label("Ներդրված հատվածներ", 24, BLUE),
                                 tex(r"a_n\to c\leftarrow b_n", 36, BLUE)).arrange(DOWN, buff=0.3), 1.4)
        self.until_phrase("Հիշենք ներդրված հատվածների լեմման")
        self.play(FadeIn(lemma), run_time=0.7)
        c_line = DashedLine(ax.c2p(math.sqrt(2), -1.35), ax.c2p(math.sqrt(2), 2.35),
                            color=ORANGE, stroke_width=2)
        self.until_phrase("ճիշտ մեկ ընդհանուր ցե կետ")
        self.play(Create(c_line), FadeIn(root), FadeIn(c_lab), FadeOut(midpoint), run_time=0.7)
        arrows = VGroup(*[Arrow(ax.c2p(v, -0.95), ax.c2p(math.sqrt(2), -0.95), buff=0.05,
                               color=BLUE, stroke_width=4) for v in (1.1, 1.9)])
        self.until_phrase("երկու ծայրերի հաջորդականություններն էլ ձգտում են այդ կետին")
        self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=1.0)
        self.finish_beat()

        self.beat("limits")
        self.until_phrase("Հիմա պետք է անընդհատությունը")
        self.play(FadeOut(length), FadeOut(arrows), FadeOut(lemma), run_time=0.6)
        heine = self.panel(VGroup(tex(r"a_n\to c", 36, BLUE), tex(r"b_n\to c", 36, BLUE))
                           .arrange(DOWN, buff=0.25), 1.4)
        self.until_phrase("Հայնեի սահմանմամբ")
        self.play(FadeIn(heine), Circumscribe(graph, color=BLUE, buff=0.08), run_time=0.8)
        lower = self.bottom(MathTex(r"f(c)=\lim_{n\to\infty}f(a_n)", r"\le0", font_size=40, color=INK), -1.95)
        upper = self.bottom(MathTex(r"f(c)=\lim_{n\to\infty}f(b_n)", r"\ge0", font_size=40, color=INK), -2.95)
        lower[0].set_color(BLUE)
        upper[0].set_color(BLUE)
        self.until_phrase("ֆունկցիայի արժեքները ձգտում են ցե կետի արժեքին")
        self.play(FadeIn(lower[0]), FadeIn(upper[0]), run_time=0.8)
        self.until_phrase("նրանց սահմանը մեծ չէ զրոյից")
        self.play(FadeIn(lower[1]), Circumscribe(invariant[0], color=BLUE, buff=0.09), run_time=0.8)
        self.until_phrase("նույն սահմանը փոքր չէ զրոյից")
        self.play(FadeIn(upper[1]), Circumscribe(invariant[1], color=BLUE, buff=0.09), run_time=0.8)
        self.finish_beat()

        self.beat("zero")
        answer = self.bottom(tex(r"f(c)\le0\ \wedge\ f(c)\ge0\quad\Longrightarrow\quad f(c)=0", 42, ORANGE), -2.05)
        self.until_phrase("թիվը միայն զրոն է")
        self.play(FadeOut(lower), FadeOut(upper), FadeIn(answer), run_time=0.8)
        self.until_phrase("ցե կետում ֆունկցիայի արժեքը զրո է")
        self.play(Wiggle(root, scale_value=1.8), Circumscribe(answer, color=ORANGE, buff=0.1), run_time=1.0)
        interior = self.bottom(tex(r"f(a)\ne0,\ f(b)\ne0\quad\Longrightarrow\quad a<c<b", 38, BLUE), -3.1)
        self.until_phrase("Ցե-ն ծայրակետ լինել չի կարող")
        self.play(FadeIn(interior), run_time=0.7)
        self.until_phrase("առաջին թեորեմն ապացուցված է")
        self.play(Circumscribe(root, Circle, color=ORANGE, buff=0.14), run_time=0.8)
        self.finish_beat()

    def jump_example(self, head):
        self.beat("continuity_needed")
        # The condition remains visible from the first word while the new axes arrive.
        condition = self.bottom(label("Անընդհատությունը բաց թողնել չի կարելի", 30, BLUE), -2.0)
        ax, names = self.axes((-2.2, 2.2, 1), (-1.45, 1.45, 1))
        self.until_phrase("Անընդհատությունը բաց թողնել չի կարելի")
        self.play(FadeIn(condition), Create(ax), FadeIn(names), run_time=0.6)
        graph = VGroup(Line(ax.c2p(-2, -1), ax.c2p(0, -1), color=BLUE, stroke_width=5),
                       Line(ax.c2p(0, 1), ax.c2p(2, 1), color=BLUE, stroke_width=5))
        hole = Circle(radius=0.075, color=BLUE, stroke_width=3).set_fill(BG, opacity=1).move_to(ax.c2p(0, -1))
        filled = Dot(ax.c2p(0, 1), color=BLUE, radius=0.075)
        values = VGroup(*[tex(str(v), 30, BLUE).next_to(ax.c2p(-2.2, v), LEFT, buff=0.15) for v in (-1, 1)])
        definition = self.panel(tex(r"h(x)=\begin{cases}-1,&x<0\\1,&x\ge0\end{cases}", 34, BLUE), 1.95)
        self.until_phrase("Նայեք թռիչքով ֆունկցիային")
        self.play(Circumscribe(condition, color=BLUE, buff=0.1), run_time=0.6)
        self.until_phrase("զրոյից ձախ արժեքը մինուս մեկ է")
        self.play(Create(graph[0]), FadeIn(hole), FadeIn(values[0]), run_time=0.7)
        self.until_phrase("զրոյից սկսած՝ մեկ")
        self.play(Create(graph[1]), FadeIn(filled), FadeIn(values[1]), FadeIn(definition), run_time=0.7)
        signs = self.panel(tex(r"h(-2)h(2)=-1<0", 34, BLUE), 0.55)
        self.until_phrase("Ծայրերի նշանները տարբեր են")
        self.play(FadeIn(signs), run_time=0.6)
        zero = DashedLine(ax.c2p(-2.2, 0), ax.c2p(2.2, 0), color=ORANGE, stroke_width=3)
        zero_name = tex("0", 30, ORANGE).next_to(ax.c2p(-2.2, 0), LEFT, buff=0.15)
        self.until_phrase("կա՞ որևէ կետ, որտեղ արժեքը զրո է")
        self.play(Create(zero), FadeIn(zero_name), run_time=0.7)
        probe = Dot(ax.c2p(-2, -1), color=RED, radius=0.10)
        self.until_phrase("Ամբողջ հատվածով անցնելիս")
        self.play(FadeIn(probe), run_time=0.4)
        self.play(probe.animate.move_to(ax.c2p(-0.01, -1)), run_time=1.1)
        # Jump, never draw a spurious connecting curve at the discontinuity.
        self.remove(probe)
        probe.move_to(ax.c2p(0, 1))
        self.add(probe)
        self.play(probe.animate.move_to(ax.c2p(2, 1)), run_time=1.1)
        red_graph = graph.copy().set_color(RED).set_stroke(width=8).set_z_index(1)
        distances = VGroup(*[DoubleArrow(ax.c2p(v, 0), ax.c2p(v, y), buff=0, color=RED,
                                        stroke_width=4, max_tip_length_to_length_ratio=0.15)
                             for v, y in ((-1.35, -1), (1.35, 1))])
        measure = VGroup(*[tex("1", 30, RED).next_to(a, RIGHT, buff=0.12) for a in distances])
        no_zero = self.bottom(tex(r"\forall x\in[-2,2]:\quad |h(x)|=1\ne0", 40, RED), -3.05)
        self.until_phrase("ընդունվում են միայն այս երկու արժեքները")
        # The thick overlay must not fill the open endpoint at (0,-1).
        hole.set_stroke(RED).set_z_index(3)
        filled.set_color(RED).set_z_index(3)
        self.play(FadeIn(self.halo(red_graph)), FadeIn(red_graph), Create(distances), FadeIn(measure),
                  FadeIn(no_zero), run_time=0.9)
        self.until_phrase("զրո գոյություն չունի")
        self.play(Circumscribe(no_zero, color=RED, buff=0.12), run_time=0.9)
        self.finish_beat()

    def intermediate_value(self, head):
        self.beat("intermediate")
        ax, names = self.axes(height=2.7, center_y=1.25)
        self.until_phrase("Բոլցանո-Կոշիի երկրորդ թեորեմը")
        number = self.panel(label("Թեորեմ 2.2", 28, ORANGE), 2.35)
        self.play(Create(ax), FadeIn(names), FadeIn(number), run_time=0.8)
        graph = ax.plot(example, x_range=[1, 2], color=BLUE, stroke_width=4)
        ends = self.endpoint_marks(ax, 1, 2)
        conditions = VGroup(
            VGroup(label("անընդհատ է", 26, BLUE), tex(r"[a,b]", 34, BLUE)).arrange(RIGHT, buff=0.12),
            tex(r"f(a)\ne f(b)", 36, BLUE),
        ).arrange(RIGHT, buff=0.6)
        self.bottom(conditions, -1.15)
        every = self.bottom(tex(r"\forall C:\quad \min(f(a),f(b))<C<\max(f(a),f(b))", 36, ORANGE), -2.05)
        conclusions = VGroup(tex(r"\exists c\in(a,b)", 38, BLUE), tex(r"f(c)=C", 38, ORANGE))
        conclusions.arrange(RIGHT, buff=1.0).move_to([0, -3.0, 0])
        self.until_phrase("Եթե ֆունկցիան անընդհատ է հատվածում")
        self.play(Create(graph), run_time=0.6)
        reading, _ = self.active(conditions[0], "եթե", link=graph)
        self.until_phrase("ծայրերի արժեքները տարբեր են")
        self.play(FadeIn(ends), run_time=0.5)
        reading, _ = self.active(conditions[1], "և", reading, ends)
        level_line = DashedLine(ax.c2p(0.75, LEVEL), ax.c2p(2.15, LEVEL), color=ORANGE, stroke_width=3)
        level_label = tex("C", 32, ORANGE).next_to(ax.c2p(0.75, LEVEL), LEFT, buff=0.16)
        self.until_phrase("դրանց միջև ընկած յուրաքանչյուր մեծ ցե թվի համար")
        self.play(Create(level_line), FadeIn(level_label), run_time=0.6)
        reading, _ = self.active(every, "ամեն", reading, level_line, ORANGE)
        root = Dot(ax.c2p(math.sqrt(LEVEL + 2), LEVEL), color=ORANGE, radius=0.085)
        self.until_phrase("գոյություն ունի հատվածի ներքին կետ")
        reading, _ = self.active(conclusions[0], "գոյություն ունի", reading, color=BLUE)
        self.play(FadeIn(root), run_time=0.4)
        self.until_phrase("որտեղ ֆունկցիայի արժեքը մեծ ցե է")
        self.active(conclusions[1], "ապա", reading, root, ORANGE)
        self.finish_beat()
        self.fade_all(keep=[head, ax, names, graph, level_line, level_label, root, ends])

        self.beat("translate")
        order = self.panel(tex(r"f(a)<C<f(b)", 36, ORANGE), 2.3)
        self.until_phrase("մեծ ցե-ն ձախ ծայրի արժեքից մեծ է և աջ ծայրի արժեքից փոքր")
        self.play(FadeIn(order), run_time=0.6)
        definition = self.bottom(MathTex(r"\varphi(x)=", r"f(x)", r"-C", font_size=44, color=INK), -1.9)
        definition[1].set_color(BLUE)
        definition[2].set_color(ORANGE)
        self.until_phrase("Դիտարկենք օժանդակ ֆի ֆունկցիան՝ էֆ իքս հանած մեծ ցե")
        self.play(FadeIn(definition), run_time=0.7)
        # Same physical axes for both functions; expanded range keeps the translated left end visible.
        shifted_ax, shifted_names = self.axes(yr=(-2.4, 2.4, 1))
        source_graph = shifted_ax.plot(example, x_range=[1, 2], color=BLUE, stroke_width=4)
        source_level = DashedLine(shifted_ax.c2p(0.75, LEVEL), shifted_ax.c2p(2.15, LEVEL),
                                 color=ORANGE, stroke_width=3)
        source_root = Dot(shifted_ax.c2p(math.sqrt(LEVEL + 2), LEVEL), color=ORANGE, radius=0.085)
        self.until_phrase("սա գրաֆիկը մեծ ցե-ով իջեցնելն է")
        self.play(Transform(ax, shifted_ax), Transform(graph, source_graph), Transform(level_line, source_level),
                  Transform(root, source_root), FadeOut(ends), FadeOut(level_label), FadeOut(names), run_time=0.7)
        self.add(shifted_names)
        translated = shifted_ax.plot(lambda x: example(x) - LEVEL, x_range=[1, 2], color=BLUE, stroke_width=5)
        to_zero = DashedLine(shifted_ax.c2p(0.75, 0), shifted_ax.c2p(2.15, 0), color=ORANGE, stroke_width=3)
        arrow = Arrow(shifted_ax.c2p(1.9, float(example(1.9))),
                      shifted_ax.c2p(1.9, float(example(1.9)) - LEVEL), buff=0, color=ORANGE, stroke_width=4)
        delta_label = tex("C", 32, ORANGE).next_to(arrow, RIGHT, buff=0.12)
        self.play(GrowArrow(arrow), FadeIn(delta_label), run_time=0.6)
        self.play(Transform(graph, translated), Transform(level_line, to_zero),
                  root.animate.move_to(shifted_ax.c2p(math.sqrt(LEVEL + 2), 0)), run_time=1.2)
        signs = self.panel(VGroup(tex(r"\varphi(a)<0", 36, BLUE), tex(r"\varphi(b)>0", 36, BLUE))
                          .arrange(DOWN, buff=0.25), 0.75)
        self.until_phrase("Նոր ֆունկցիան անընդհատ է, և ծայրերի նշանները տարբեր են")
        self.play(FadeIn(signs), Wiggle(definition, scale_value=1.05), run_time=0.8)
        zero = self.bottom(MathTex(r"\varphi(c)=0", r"\Longrightarrow", r"f(c)=C", font_size=42, color=INK), -3.0)
        zero[0].set_color(BLUE)
        zero[2].set_color(ORANGE)
        self.until_phrase("առաջին թեորեմով ունի զրո")
        self.play(FadeIn(zero[:2]), Circumscribe(root, Circle, color=ORANGE, buff=0.14), run_time=0.8)
        self.until_phrase("սկզբնական ֆունկցիայի արժեքը մեծ ցե է")
        self.play(FadeIn(zero[2]), Circumscribe(zero[2], color=ORANGE, buff=0.12), run_time=0.8)
        self.finish_beat()

    def interval_image(self, head):
        self.beat("image_interval")
        claim = self.bottom(VGroup(
            label("Միջակայքում՝ անընդհատ և հաստատունից տարբեր", 26, BLUE),
            VGroup(tex(r"\Rightarrow f(X)", 40, ORANGE), label("միջակայք է", 28, ORANGE))
            .arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.3), -2.5)
        self.until_phrase("Միջակայքում անընդհատ, հաստատունից տարբեր ֆունկցիայի արժեքների բազմությունը միջակայք է")
        ax, names = self.axes()
        graph = ax.plot(example, x_range=[1, 2], color=BLUE, stroke_width=4)
        self.play(Create(ax), FadeIn(names), Create(graph), FadeIn(claim), run_time=0.9)
        # A vertical number line is kept outside the plotting rectangle, away from axis names.
        image_x = 3.35
        y0, y1 = ax.c2p(1, -1)[1], ax.c2p(2, 2)[1]
        image = Line([image_x, y0, 0], [image_x, y1, 0], color=ORANGE, stroke_width=6)
        image_name = label("արժեքներ", 24, ORANGE).next_to(image, UP, buff=0.2)
        image_ends = VGroup(*[Dot([image_x, y, 0], color=ORANGE, radius=0.07) for y in (y0, y1)])
        end_names = VGroup(*[tex(t, 30, ORANGE).next_to([image_x, y, 0], RIGHT, buff=0.2)
                            for t, y in (("y_1", y0), ("y_2", y1))])
        domain_ends = self.endpoint_marks(ax, 1, 2, ("x_1", "x_2"))
        self.until_phrase("Վերցնենք երկու արժեք")
        self.play(FadeIn(image_ends), FadeIn(end_names), FadeIn(image_name), run_time=0.6)
        self.until_phrase("դրանց համապատասխան իքս մեկ ու իքս երկու կետերը")
        self.play(FadeIn(domain_ends), run_time=0.6)
        level = float(example(1.5))
        moving_level = DashedLine(ax.c2p(1, level), [image_x, ax.c2p(1, level)[1], 0],
                                 color=ORANGE, stroke_width=2)
        point = Dot(ax.c2p(1.5, level), color=BLUE, radius=0.085)
        marker = Dot([image_x, ax.c2p(1, level)[1], 0], color=ORANGE, radius=0.085)
        self.until_phrase("այդ արժեքների միջև ընկած յուրաքանչյուր թիվը")
        self.play(Create(image), FadeIn(moving_level), FadeIn(point), FadeIn(marker), run_time=0.7)
        # A continuous sweep, not a finite list offered as proof of all intermediate values.
        sweep = VGroup(point, marker, moving_level)

        def update_level(group, x):
            y = float(example(x))
            group[0].move_to(ax.c2p(x, y))
            group[1].move_to([image_x, ax.c2p(x, y)[1], 0])
            group[2].put_start_and_end_on(ax.c2p(x, y), group[1].get_center())

        self.play(UpdateFromAlphaFunc(sweep, lambda group, alpha: update_level(group, 1.5 - 0.5 * alpha)), run_time=0.8)
        self.play(UpdateFromAlphaFunc(sweep, lambda group, alpha: update_level(group, 1 + alpha)), run_time=1.3)
        self.until_phrase("արժեքների բազմության մեջ բացեր չեն մնում")
        self.play(Circumscribe(image, color=ORANGE, buff=0.14), run_time=0.9)
        self.finish_beat()

    def inverse_existence(self, head):
        self.beat("inverse_setup")
        small_title = self.bottom(label("Հակադարձ ֆունկցիայի գոյությունը", 30, BLUE), -2.3)
        ax, names = self.axes()
        self.until_phrase("Անցնենք հակադարձ ֆունկցիային")
        self.play(FadeIn(small_title), Create(ax), FadeIn(names), run_time=0.6)
        graph = ax.plot(example, x_range=[1, 2], color=BLUE, stroke_width=4)
        self.until_phrase("Դիցուք էֆը խիստ աճող և անընդհատ է իքս միջակայքում")
        self.play(Create(graph), run_time=0.9)
        domain = Line(ax.c2p(1, -1.35), ax.c2p(2, -1.35), color=BLUE, stroke_width=6)
        x_name = tex("X", 32, BLUE).next_to(domain, DOWN, buff=0.18)
        self.play(Create(domain), FadeIn(x_name), run_time=0.5)
        image_x = 3.35
        y0, y1 = ax.c2p(1, -1)[1], ax.c2p(2, 2)[1]
        image = Line([image_x, y0, 0], [image_x, y1, 0], color=ORANGE, stroke_width=6)
        y_name = tex(r"Y=f(X)", 34, ORANGE).next_to(image, UP, buff=0.18)
        self.until_phrase("Նրա արժեքների բազմությունը նշանակենք իգրեկ")
        self.play(Create(image), FadeIn(y_name), run_time=0.7)
        self.until_phrase("իգրեկը միջակայք է")
        self.play(Circumscribe(image, color=ORANGE, buff=0.12), run_time=0.9)
        name = self.panel(tex(r"f(x)=x^2-2", 36, BLUE), 1.35)
        ranges = self.panel(VGroup(tex(r"X=[1,2]", 36, BLUE), tex(r"Y=[-1,2]", 36, ORANGE))
                           .arrange(DOWN, buff=0.25), -0.2)
        self.until_phrase("Օրինակն արդեն ծանոթ է")
        self.play(FadeIn(name), FadeIn(ranges), run_time=0.7)
        self.finish_beat()

        self.beat("unique_preimage")
        level = float(example(1.5))
        y_point = Dot([image_x, ax.c2p(1.5, level)[1], 0], color=ORANGE, radius=0.085)
        point = Dot(ax.c2p(1.5, level), color=BLUE, radius=0.085)
        level_line = DashedLine(point.get_center(), y_point.get_center(), color=ORANGE, stroke_width=2.5)
        projection = DashedLine(point.get_center(), ax.c2p(1.5, -1.35), color=BLUE, stroke_width=2.5)
        y_symbol = tex("y", 30, ORANGE).next_to(y_point, RIGHT, buff=0.15)
        x_symbol = tex("x", 30, BLUE).next_to(ax.c2p(1.5, -1.35), DOWN, buff=0.15)
        self.until_phrase("Իգրեկ միջակայքի յուրաքանչյուր արժեք ունի նախապատկեր")
        self.play(FadeOut(small_title), FadeOut(x_name), FadeOut(ranges), FadeIn(y_point), FadeIn(y_symbol),
                  Create(level_line), FadeIn(point), Create(projection), FadeIn(x_symbol), run_time=0.9)
        exists = self.bottom(tex(r"\forall y\in Y\quad\exists x\in X:\ f(x)=y", 40, BLUE), -2.2)
        self.play(FadeIn(exists), run_time=0.6)
        unique = self.bottom(tex(r"f(x_1)=f(x_2)\ \Longrightarrow\ x_1=x_2", 38, BLUE), -3.15)
        self.until_phrase("Նախապատկերը ճիշտ մեկն է")
        self.play(FadeIn(unique), Circumscribe(point, Circle, color=BLUE, buff=0.12), run_time=0.8)
        backward = Arrow(y_point.get_center() + DOWN * 0.25, point.get_center() + DOWN * 0.25,
                         color=BLUE, buff=0.12, stroke_width=4)
        inverse_name = self.bottom(tex(r"x=g(y),\qquad g:Y\longrightarrow X", 42, BLUE), -2.2)
        self.until_phrase("կարող ենք միարժեք որոշել իքսը՝ ժե իգրեկ")
        self.play(FadeOut(exists), FadeIn(inverse_name), GrowArrow(backward), run_time=0.8)
        identities = self.bottom(MathTex(r"f(g(y))=y", r"\qquad", r"g(f(x))=x", font_size=38, color=BLUE), -3.15)
        self.until_phrase("Ժե-ն էֆի հակադարձ ֆունկցիան է")
        self.play(FadeOut(unique), FadeIn(identities), Wiggle(inverse_name, scale_value=1.06), run_time=0.9)
        self.finish_beat()

        self.beat("inverse_monotone")
        self.until_phrase("Հակադարձ ֆունկցիան նույնպես խիստ աճող է")
        self.play(FadeOut(identities), FadeOut(inverse_name), FadeOut(backward), FadeOut(y_point), FadeOut(point),
                  FadeOut(level_line), FadeOut(projection), FadeOut(y_symbol), FadeOut(x_symbol), run_time=0.7)
        p1, p2 = Dot(ax.c2p(1, -1), color=BLUE), Dot(ax.c2p(2, 2), color=BLUE)
        levels = VGroup(*[DashedLine(ax.c2p(x, y), [image_x, ax.c2p(x, y)[1], 0], color=ORANGE, stroke_width=2)
                         for x, y in ((1, -1), (2, 2))])
        ys = VGroup(*[tex(t, 30, ORANGE).next_to([image_x, ax.c2p(x, y)[1], 0], LEFT, buff=0.16)
                      for t, x, y in (("y_1", 1, -1), ("y_2", 2, 2))])
        order = self.bottom(MathTex(r"y_1<y_2", r"\Longrightarrow", r"g(y_1)<g(y_2)", font_size=42, color=INK), -2.3)
        order[0].set_color(ORANGE)
        order[2].set_color(BLUE)
        self.until_phrase("իգրեկ մեկից մեծ իգրեկ երկու արժեքին")
        self.play(FadeIn(p1), FadeIn(p2), Create(levels), FadeIn(ys), FadeIn(order[0]), run_time=0.7)
        contradiction = self.bottom(tex(r"g(y_2)\le g(y_1)\ \Longrightarrow\ y_2\le y_1", 38, RED), -3.2)
        self.until_phrase("չի կարող համապատասխանել ավելի փոքր կամ հավասար նախապատկեր")
        self.play(FadeIn(contradiction), run_time=0.7)
        xs = VGroup(*[tex(t, 30, BLUE).next_to(ax.c2p(x, -1.35), DOWN, buff=0.18)
                      for t, x in ((r"g(y_1)", 1), (r"g(y_2)", 2))])
        arrow = Arrow(ax.c2p(1, -1.35) + DOWN * 0.72, ax.c2p(2, -1.35) + DOWN * 0.72,
                      color=BLUE, buff=0.1, stroke_width=4)
        self.until_phrase("նախապատկերներն էլ նույն կարգով են դասավորված")
        self.play(FadeOut(contradiction), FadeIn(order[1:]), FadeIn(xs), GrowArrow(arrow), run_time=0.8)
        decreasing = self.bottom(label("Խիստ նվազող ֆունկցիա → խիստ նվազող հակադարձ", 26, BLUE), -3.2)
        self.until_phrase("Խիստ նվազող ֆունկցիայի հակադարձը")
        self.play(FadeIn(decreasing), Circumscribe(order, color=BLUE, buff=0.12), run_time=0.8)
        self.finish_beat()

    def reflection(self, head):
        self.beat("reflected")
        # Equal units on both axes are essential: the geometric reflection must be genuine.
        ax = Axes(x_range=[-1.4, 2.4, 1], y_range=[-1.4, 2.4, 1], x_length=5.0, y_length=5.0,
                  tips=False, axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.3, 0.3, 0])
        names = VGroup(tex("x", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15),
                       tex("y", 30, MUTED).next_to(ax.y_axis.get_end(), UP, buff=0.15))
        original = ax.plot(example, x_range=[1, 2], color=BLUE, stroke_width=4)
        original_name = self.panel(tex(r"y=f(x)", 38, BLUE), 2.0)
        self.until_phrase("Գրաֆիկի վրա հակադարձումը նշանակում է փոխել կետի կոորդինատների տեղերը")
        self.play(Create(ax), FadeIn(names), Create(original), FadeIn(original_name), run_time=0.9)
        swap = self.bottom(MathTex(r"(x,y)", r"\longmapsto", r"(y,x)", font_size=42, color=INK), -3.05)
        swap[0].set_color(BLUE)
        swap[2].set_color(ORANGE)
        point = Dot(ax.c2p(1.5, float(example(1.5))), color=BLUE, radius=0.09)
        reflected_point = Dot(ax.c2p(float(example(1.5)), 1.5), color=BLUE, radius=0.09)
        self.until_phrase("Իքս, իգրեկ կետը դառնում է իգրեկ, իքս")
        self.play(FadeIn(swap), FadeIn(point), run_time=0.6)
        self.play(Transform(point, reflected_point), run_time=0.9)
        diagonal = DashedLine(ax.c2p(-1.2, -1.2), ax.c2p(2.2, 2.2), color=MUTED, stroke_width=2)
        diagonal_name = tex("y=x", 30, MUTED).next_to(ax.c2p(-1.0, -1.0), LEFT, buff=0.22)
        inverse_graph = ax.plot(inverse, x_range=[-1, 2], color=BLUE, stroke_width=5)
        reflection_path = original.copy()
        self.until_phrase("Երկու գրաֆիկները համաչափ են իգրեկ հավասար իքս ուղղի նկատմամբ")
        self.play(Create(diagonal), FadeIn(diagonal_name), original.animate.set_stroke(MUTED, width=3), run_time=0.6)
        self.add(reflection_path)
        self.play(Transform(reflection_path, inverse_graph), run_time=1.2)
        inverse_name = self.panel(tex(r"g(y)=\sqrt{y+2}", 38, BLUE), 0.85)
        self.until_phrase("հակադարձ ֆունկցիան իգրեկ գումարած երկուսի քառակուսի արմատն է")
        self.play(FadeIn(inverse_name), Circumscribe(reflection_path, color=BLUE, buff=0.1), run_time=0.9)
        interval = self.panel(tex(r"y\in[-1,2]", 36, ORANGE), -0.25)
        self.until_phrase("մինուս մեկից երկու հատվածում")
        self.play(FadeIn(interval), run_time=0.6)
        self.finish_beat()
        self.inverse_ax, self.inverse_curve, self.inverse_names = ax, reflection_path, names

    def continuous_inverse(self, head):
        self.beat("inverse_continuity")
        ax, curve, names = self.inverse_ax, self.inverse_curve, self.inverse_names
        self.until_phrase("Մնում է հակադարձի անընդհատությունը")
        self.fade_all(keep=[head, ax, curve, names], run_time=0.6)
        topic = self.bottom(label("Հակադարձ ֆունկցիան անընդհատ է", 30, BLUE), -2.8)
        self.play(FadeIn(topic), run_time=0.6)
        criterion = self.bottom(label("Մոնոտոն ֆունկցիայի անընդհատության թեորեմ 1.3", 24, MUTED), -3.45)
        self.until_phrase("Գրքում կիրառվում է ավելի վաղ ապացուցված փաստը")
        self.play(FadeIn(criterion), run_time=0.7)
        premise = self.panel(VGroup(tex(r"g:Y\to X", 38, BLUE), label("մոնոտոն է", 26, BLUE))
                             .arrange(DOWN, buff=0.18), 2.05)
        image = self.panel(VGroup(tex(r"g(Y)=X", 38, BLUE), label("միջակայք է", 26, BLUE))
                           .arrange(DOWN, buff=0.18), 0.45)
        conclusion = self.panel(VGroup(tex("g", 38, BLUE), label("անընդհատ է", 26, BLUE))
                                .arrange(DOWN, buff=0.18), -1.15)
        # The general criterion is spoken first; its application is then framed clause by clause.
        self.until_phrase("Ժե-ն մոնոտոն է իգրեկ միջակայքում")
        reading, _ = self.active(premise, "եթե", link=curve)
        image_segment = Line([2.1, ax.c2p(0, 1)[1], 0], [2.1, ax.c2p(0, 2)[1], 0], color=BLUE, stroke_width=6)
        image_label = tex("X", 30, BLUE).next_to(image_segment, LEFT, buff=0.15)
        self.until_phrase("նրա արժեքների բազմությունը սկզբնական իքս միջակայքն է")
        self.play(Create(image_segment), FadeIn(image_label), run_time=0.5)
        reading, _ = self.active(image, "և", reading, image_segment)
        self.until_phrase("Ուրեմն ժե-ն անընդհատ է")
        self.active(conclusion, "ապա", reading, curve)
        self.play(Wiggle(conclusion, scale_value=1.08), run_time=0.8)
        self.finish_beat()

        self.beat("endpoints")
        self.until_phrase("Սա վերաբերում է ամբողջ իգրեկ միջակայքին")
        self.fade_all(keep=[head, ax, curve, names], run_time=0.6)
        domain = Line(ax.c2p(-1, 0), ax.c2p(2, 0), color=ORANGE, stroke_width=5)
        domain_numbers = VGroup(*[tex(t, 30, ORANGE).next_to(ax.c2p(v, 0), DOWN, buff=0.16)
                                 for v, t in ((-1, "-1"), (2, "2"))])
        self.play(Create(domain), FadeIn(domain_numbers), run_time=0.7)
        endpoint_dots = VGroup(Dot(ax.c2p(-1, 1), color=BLUE, radius=0.085),
                              Dot(ax.c2p(2, 2), color=BLUE, radius=0.085))
        endpoint_heights = VGroup(*[tex(str(v), 30, BLUE).next_to(ax.c2p(-1.4, v), LEFT, buff=0.16)
                                   for v in (1, 2)])
        self.until_phrase("նրա մեջ մտնող ծայրակետերին էլ")
        self.play(FadeIn(endpoint_dots), FadeIn(endpoint_heights), run_time=0.6)
        left_probe = Dot(ax.c2p(-0.55, float(inverse(-0.55))), color=BLUE, radius=0.08)
        left_arrow = Arrow(ax.c2p(-0.45, 0) + DOWN * 0.65, ax.c2p(-1, 0) + DOWN * 0.65,
                           color=ORANGE, buff=0.03, stroke_width=4)
        left_limit = self.panel(tex(r"\lim_{y\to-1+}g(y)=1", 38, BLUE), 1.6)
        self.until_phrase("իգրեկը մինուս մեկին մոտեցնենք աջից")
        self.play(FadeIn(left_probe), GrowArrow(left_arrow), run_time=0.6)
        self.play(UpdateFromAlphaFunc(left_probe, lambda mob, alpha: mob.move_to(
            ax.c2p(-0.55 - 0.45 * alpha, float(inverse(-0.55 - 0.45 * alpha))))), run_time=1.2)
        self.until_phrase("հակադարձի արժեքը մոտենում է մեկին")
        self.play(FadeIn(left_limit), Wiggle(endpoint_dots[0], scale_value=1.7), run_time=0.8)
        right_probe = Dot(ax.c2p(1.55, float(inverse(1.55))), color=BLUE, radius=0.08)
        right_arrow = Arrow(ax.c2p(1.45, 0) + DOWN * 0.65, ax.c2p(2, 0) + DOWN * 0.65,
                            color=ORANGE, buff=0.03, stroke_width=4)
        right_limit = self.panel(tex(r"\lim_{y\to2-}g(y)=2", 38, BLUE), 0.2)
        self.until_phrase("Իսկ երկուսին մոտենալիս՝ ձախից")
        self.play(FadeIn(right_probe), GrowArrow(right_arrow), run_time=0.6)
        self.play(UpdateFromAlphaFunc(right_probe, lambda mob, alpha: mob.move_to(
            ax.c2p(1.55 + 0.45 * alpha, float(inverse(1.55 + 0.45 * alpha))))), run_time=1.2)
        self.until_phrase("արժեքը մոտենում է երկուսին")
        self.play(FadeIn(right_limit), Wiggle(endpoint_dots[1], scale_value=1.7), run_time=0.8)
        relative = self.bottom(label("Ծայրակետերին մոտենում ենք միջակայքի ներսից", 28, BLUE), -3.1)
        self.until_phrase("Ծայրակետերում անընդհատությունը հասկանում ենք որոշման տիրույթի ներսից")
        self.play(FadeIn(relative), Circumscribe(domain, color=ORANGE, buff=0.12), run_time=0.9)
        self.finish_beat()

    def closing_card(self, head):
        self.beat("closing")
        rows = VGroup(
            VGroup(label("Անընդհատություն և տարբեր նշաններ", 28, BLUE),
                   tex(r"\Longrightarrow", 36, INK), label("ներքին զրո", 28, ORANGE)).arrange(RIGHT, buff=0.2),
            VGroup(label("Անընդհատություն", 28, BLUE), tex(r"\Longrightarrow", 36, INK),
                   label("բոլոր միջանկյալ արժեքները", 28, ORANGE)).arrange(RIGHT, buff=0.2),
            VGroup(label("Խիստ մոնոտոնություն և անընդհատություն", 28, BLUE),
                   label("հակադարձը գոյություն ունի և անընդհատ է", 28, BLUE)).arrange(DOWN, buff=0.25),
        ).arrange(DOWN, buff=0.65, aligned_edge=LEFT)
        fit(rows, 11.5).move_to([0, 0.35, 0])
        frame = RoundedRectangle(width=12.3, height=5.3, corner_radius=0.15,
                                 stroke_color=MUTED, stroke_width=2).move_to([0, 0.1, 0])
        source = fit(label(SOURCE, 22, MUTED), 11.4).move_to([0, -2.0, 0])
        self.until_phrase("Հիշենք երեք կապ")
        self.play(Create(frame), FadeIn(source), run_time=0.7)
        self.until_phrase("Անընդհատություն և ծայրերի տարբեր նշաններ")
        self.play(FadeIn(rows[0][0]), run_time=0.6)
        self.until_phrase("գոյություն ունի ներքին զրո")
        self.play(FadeIn(rows[0][1:]), Circumscribe(rows[0], color=ORANGE, buff=0.1), run_time=0.8)
        self.until_phrase("Անընդհատություն՝ ընդունվում են")
        self.play(FadeIn(rows[1]), Circumscribe(rows[1], color=ORANGE, buff=0.1), run_time=0.9)
        self.until_phrase("Խիստ մոնոտոնություն և անընդհատություն միջակայքում")
        self.play(FadeIn(rows[2][0]), run_time=0.6)
        self.until_phrase("հակադարձ ֆունկցիան գոյություն ունի և անընդհատ է")
        self.play(FadeIn(rows[2][1]), Wiggle(rows[2], scale_value=1.04), run_time=1.0)
        self.finish_beat()
        self.wait(3)
