"""1, 2, 4, 8, 16, and then 31: points on a circle, all lines between them, how many pieces (V3, Moser's circle problem; script:
standalone_videos/circle_31/PLAN.md; narration/circle_31.hy.json).

Small cases, the count of 31, pieces = 1 + lines + crossings, 15 and 15, Pascal's triangle and the 1 that is left out, 256 at ten
points, a pizza as the closing question. The picture's geometry is in _circle.py: every piece on the screen is really cut.

Steps (from animations/; heavy ones in the cloud, cloud/README.md):
    python tools/non_essential/check_anchors.py scenes/circle_31_narrated.py narration/circle_31.hy.json
    python tools/non_essential/draft_narration.py narration/circle_31.hy.json
    NARRATION_DRAFT=1 python tools/non_essential/layout_check.py scenes/circle_31_narrated.py Circle31Narrated
Colours: BLUE = lines, ORANGE = crossings and questions, INK = points, pieces, results, RED = lost or wrong.
"""
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, TAU, UP, Arc, Arrow, Brace, Circle, Create, CurvedArrow, DashedLine, Dot, FadeIn, FadeOut,
    Flash, Indicate, LaggedStart, Line, Polygon, SurroundingRectangle, UpdateFromAlphaFunc, VGroup, smooth,
)

from _circle import REGULAR, SIX, SIX_B, Chords, Glide  # noqa: E402
from _discrete import BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, fit, label, pause_icon, tex, title  # noqa: E402

RX = 3.6                       # middle of the right half
FIRST = (1, 2, 4, 8, 16)
LONG = ((0, 1), (3, 4), (2, 5))            # the three long lines of the six points: each crosses the two others
QUADS = ((3, 5, 0, 2), (5, 0, 4, 1), (3, 0, 4, 2), (3, 5, 4, 1))     # four points in the order round the circle


def num(n, size=48, color=INK):
    return tex(rf"\mathbf{{{n}}}", size, color)


def strike(mob, color=RED, width=7):
    return Line(mob.get_corner(DOWN + LEFT) + 0.06 * (DOWN + LEFT), mob.get_corner(UP + RIGHT) + 0.06 * (UP + RIGHT),
                color=color, stroke_width=width).set_z_index(6)


class Circle31Narrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "circle_31"

    def construct(self):
        self.head = title("1, 2, 4, 8, 16, հետո՞")
        self.pics = {n: Chords(SIX[:n]) for n in range(1, 7)}
        self.b_hook()
        self.b_rules()
        self.b_small()
        self.b_ask()
        self.b_count()
        self.b_doubt()
        self.b_line()
        self.b_rule()
        self.b_lines()
        self.b_cross()
        self.b_formula()
        self.fade_all(keep=[self.head])
        self.b_pascal()
        self.b_secret()
        self.fade_all(keep=[self.head])
        self.b_ten()
        self.fade_all(keep=[self.head])
        self.b_lesson()
        self.fade_all(keep=[self.head])
        self.b_yours()
        self.wait(2.5)

    # ---------------------------------------------------------------- small tools

    def rp(self, mob, y, x=RX, width=6.3):
        return fit(mob, width).move_to([x, y, 0])

    def think(self, where, seconds):
        """The thinking ring: it grows for `seconds` without voice, then goes."""
        ring = Arc(radius=0.36, start_angle=TAU / 4, angle=-TAU, color=ORANGE, stroke_width=7).move_to(where)
        self.play(Create(ring), run_time=seconds, rate_func=lambda t: t)
        self.play(FadeOut(ring), run_time=0.3)

    def swap_faces(self, new, *more, run_time=0.6):
        self.play(FadeOut(self.faces), FadeIn(new), *more, run_time=run_time)
        self.faces = new

    # ---------------------------------------------------------------- opening

    def b_hook(self):
        xs = np.linspace(-5.5, 5.5, 6)
        big = [num(v, 92).move_to([x, 0.3, 0]) for v, x in zip(FIRST, xs)]
        qm = tex("?", 110, ORANGE).move_to([xs[5], 0.3, 0])
        self.beat("hook")
        self.play(FadeIn(big[0], scale=1.7), run_time=0.3)
        for m, phrase in zip(big[1:], ("երկու, չորս", "չորս, ութ", "ութ, տասնվեց", "տասնվեց։")):
            self.until_phrase(phrase, lead=0.15)
            self.play(FadeIn(m, scale=1.7), run_time=0.3)
        self.until_phrase("Ո՞րն է հաջորդ թիվը")
        self.play(FadeIn(qm, scale=1.7), run_time=0.4)
        self.until_phrase("Պատասխանեք մտքում")
        self.play(Indicate(qm, color=ORANGE, scale_factor=1.25), run_time=1.2)
        self.until_phrase("Այս թվերը մի պարզ նկարից են")
        minis = VGroup(*[Chords(SIX[:n], centre=(x, -1.25), radius=0.82, dot=0.055, width=1.8).everything() for n, x in zip(range(1, 6), xs)])
        empty = Circle(radius=0.82, color=ORANGE, stroke_width=3).move_to([xs[5], -1.25, 0])
        self.play(*[m.animate.shift(UP * 0.9) for m in (*big, qm)], run_time=0.5)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.3) for m in (*minis, empty)], lag_ratio=0.18), run_time=1.6)
        self.finish_beat()
        self.fade_all()

    def b_rules(self):
        p = self.pics[4]
        self.beat("rules")
        self.play(Create(p.ring), FadeIn(self.head), run_time=1.0)
        self.until_phrase("դնենք մի քանի կետ")
        self.play(LaggedStart(*[FadeIn(d, scale=2.5) for d in p.dots], lag_ratio=0.3), run_time=1.1)
        self.until_phrase("յուրաքանչյուր երկու կետ")
        self.play(LaggedStart(*[Create(m) for m in p.line_group], lag_ratio=0.45), run_time=2.0)
        self.until_phrase("Միայն մեկ պայման")
        self.condition()
        self.until_phrase("բաժանում են մասերի")
        self.play(LaggedStart(*[FadeIn(f) for f in p.faces], lag_ratio=0.15), run_time=1.2)
        self.until_phrase("քանի՞ մաս")
        q = self.rp(label("Քանի՞ մաս", 48, ORANGE), -1.9)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=0.5)
        self.finish_beat()
        self.play(FadeOut(VGroup(p.line_group, p.faces, p.dots, q, self.cond)), run_time=0.6)

    def condition(self):
        """The condition in a small picture: three lines through one point, crossed out."""
        c, r = np.array([RX, 0.75, 0]), 1.05
        ends = [c + r * np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a)), 0]) for a in (20, 75, 140, 200, 255, 320)]
        pic = VGroup(Circle(radius=r, color=MUTED, stroke_width=3).move_to(c),
                     *[Line(ends[i], ends[i + 3], color=BLUE, stroke_width=3) for i in range(3)], Dot(c, radius=0.1, color=RED))
        no = VGroup(Line(c + [-1.2, -1.2, 0], c + [1.2, 1.2, 0], color=RED, stroke_width=7))
        self.cond = VGroup(pic, no)
        self.play(FadeIn(pic), run_time=0.5)
        self.until_phrase("նույն կետով չեն")
        self.play(Create(no), run_time=0.5)

    # ---------------------------------------------------------------- the small cases and the count

    def table_x(self, k):
        return 1.95 + 0.84 * k

    def b_small(self):
        names = VGroup(label("կետեր", 26), label("մասեր", 26))
        for m, y in zip(names, (1.55, 0.7)):
            m.move_to([0.85, y, 0])
        rule = Line([0.15, 1.12, 0], [self.table_x(5) + 0.45, 1.12, 0], color=MUTED, stroke_width=2)
        self.table = VGroup(names, rule)
        self.vals, self.nums, self.faces = [], None, None
        self.beat("small")
        self.play(FadeIn(self.table), run_time=0.4)
        for n, phrase in ((1, "Մեկ կետ"), (2, "Երկու կետ"), (3, "Երեք կետ")):
            self.until_phrase(phrase)
            self.next_case(n)
        self.finish_beat()
        self.wait(0.4)
        self.beat("small_2")
        for n, phrase in ((4, "Չորս կետը"), (5, "Հինգ կետի")):
            self.until_phrase(phrase)
            self.next_case(n, cross_dot=n == 4)
        self.until_phrase("կրկնապատկվում է")
        self.doubles = VGroup(*[self.double(k) for k in range(4)])
        self.play(LaggedStart(*[FadeIn(d, shift=RIGHT * 0.2) for d in self.doubles], lag_ratio=0.35), run_time=1.6)
        self.finish_beat()

    def double(self, k, color=MUTED):
        a, b = self.table_x(k), self.table_x(k + 1)
        arc = CurvedArrow([a + 0.1, 0.38, 0], [b - 0.1, 0.38, 0], angle=TAU / 4, color=color, stroke_width=2.5, tip_length=0.13)
        return VGroup(arc, tex(r"\times 2", 28, color).move_to([(a + b) / 2, -0.08, 0]))

    def column(self, n, value, color=INK):
        x = self.table_x(n - 1)
        return VGroup(tex(str(n), 38, MUTED).move_to([x, 1.55, 0]), num(value, 42, color).move_to([x, 0.7, 0]))

    def next_case(self, n, numbers=True, cross_dot=False):
        """The next point, its lines, the new pieces, their numbers, and the column of the table."""
        p = self.pics[n]
        first = [FadeIn(p.dots[n - 1], scale=2.5)] + ([FadeOut(self.nums)] if self.nums else [])
        self.play(*first, run_time=0.35)
        new = [p.lines[i, n - 1] for i in range(n - 1)]
        if new:
            self.play(LaggedStart(*[Create(m) for m in new], lag_ratio=0.2), run_time=0.45 + 0.13 * n)
        dot = VGroup(*[p.x_dot(x) for x in p.crossings().values()]) if cross_dot else VGroup()
        if cross_dot:
            self.play(FadeIn(dot, scale=2.5), run_time=0.3)
        self.play(*([FadeOut(self.faces)] if self.faces else []), FadeIn(p.faces), run_time=0.35)
        self.faces = p.faces
        self.lines_now = VGroup(*p.lines.values())
        if not numbers:
            return
        self.nums = p.numbers()
        col = self.column(n, len(p.polys))
        self.vals.append(col)
        self.play(*([FadeOut(dot)] if cross_dot else []), LaggedStart(*[FadeIn(m, scale=1.5) for m in self.nums], lag_ratio=0.12),
                  FadeIn(col), run_time=0.3 + 0.05 * len(p.polys))

    def b_ask(self):
        self.beat("ask")
        self.next_case(6, numbers=False)
        self.until_phrase("Քանի՞ մաս ստացվեց")
        self.q6 = self.column(6, 0)
        self.q6[1].become(tex("?", 48, ORANGE).move_to(self.q6[1]))
        self.play(FadeIn(self.q6, scale=1.4), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        chip = VGroup(pause_icon(), label("Դադար տվեք և հաշվեք", 30, ORANGE)).arrange(RIGHT, buff=0.3)
        self.rp(chip, -1.5)
        self.play(FadeIn(chip, shift=UP * 0.2), run_time=0.5)
        self.finish_beat()
        self.think([RX, -2.5, 0], 6)
        self.play(FadeOut(chip), run_time=0.3)

    def b_count(self):
        p = self.pics[6]
        total = len(p.polys)
        assert total == 31
        self.beat("count")
        self.finish_beat()
        self.nums = VGroup()
        counter = None
        for k in range(total):
            m, new = p.number(k), num(k + 1, 120).move_to([RX, -1.75, 0])
            if counter is not None:
                self.remove(counter)
            self.add(new)
            counter = new
            lit = p.face(k, INK, 0.55)
            self.play(FadeIn(m, scale=1.6), FadeOut(lit), run_time=0.34 if k < 6 or k > 27 else 0.24)
            self.nums.add(m)
        self.counter = counter
        self.beat("result")
        c31 = self.column(6, 31)[1]
        self.play(Flash(p.at(p.hearts[-1][0]), color=INK, line_length=0.2, flash_radius=0.3), FadeOut(self.q6[1]),
                  FadeIn(c31, scale=1.6), run_time=0.7)
        self.until_phrase("Ոչ թե երեսուներկու")
        n32 = num(32, 90, MUTED).move_to([RX + 1.9, -1.75, 0])
        self.play(self.counter.animate.shift(LEFT * 1.1), FadeIn(n32), run_time=0.5)
        last = self.double(4)
        s1, s2 = strike(n32), strike(last[1], width=5)
        self.allow_overlap(s1, s2)
        self.play(FadeIn(last), run_time=0.3)
        self.play(Create(s1), Create(s2), run_time=0.4)
        self.until_phrase("այլ երեսունմեկ")
        self.play(Indicate(self.counter, color=INK, scale_factor=1.2), run_time=0.8)
        self.finish_beat()
        self.wait(0.6)
        self.play(FadeOut(VGroup(self.table, *self.vals, self.q6[0], c31, self.doubles, last, s1, s2, n32, self.counter)),
                  FadeOut(self.nums), run_time=0.7)

    def glide(self, g, run):
        """The points move, the picture is rebuilt on every frame."""
        live = g.picture(0)
        p = self.pics[6]
        self.remove(p.faces, p.dots, *p.lines.values(), *self.static)
        self.play(UpdateFromAlphaFunc(live, lambda m, t: m.become(g.picture(smooth(t)))), run_time=run)
        self.static = [live]

    def b_doubt(self):
        self.static = [self.lines_now, self.faces, *[self.pics[n].dots[n - 1] for n in range(1, 7)],
                       *[self.pics[n].lines[i, n - 1] for n in range(2, 7) for i in range(n - 1)]]
        ys = (1.3, 0.0, -1.3)
        texts = ("սովորական դասավորություն", "երեք գիծ նույն կետով", "երբեք")
        rows = [VGroup(num(v, 66, c).move_to([1.05, y, 0]), label(t, 26, c)) for v, t, y, c in
                zip((31, 30, 32), texts, ys, (INK, INK, MUTED))]
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.45)
        p = self.pics[6]
        self.beat("doubt")
        self.until_phrase("Տեղաշարժենք դրանք")
        self.glide(Glide(p, SIX, SIX_B), 3.0)
        self.play(FadeIn(rows[0], shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("երեք գիծ անցնում է", lead=1.2)
        self.glide(Glide(p, SIX_B, REGULAR, red_middle=True), 3.2)
        spot = p.x_dot(p.c, 0.12, RED)
        self.play(FadeIn(spot, scale=2), run_time=0.3)
        self.until_phrase("մնում է երեսուն")
        self.play(FadeIn(rows[1], shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("Մեր պայմանով")
        self.play(FadeOut(spot), rows[1].animate.set_opacity(0.45), run_time=0.3)
        self.glide(Glide(p, REGULAR, SIX), 1.8)
        self.until_phrase("Իսկ երեսուներկու")
        s = strike(rows[2][0])
        self.allow_overlap(s)
        self.play(FadeIn(rows[2], shift=LEFT * 0.2), run_time=0.4)
        self.play(Create(s), run_time=0.4)
        self.finish_beat()
        self.play(FadeOut(VGroup(*rows, s)), run_time=0.5)

    # ---------------------------------------------------------------- the rule: 1 + lines + crossings

    def ledger(self, row, name, blue, orange):
        """One line of the account: a name, then +1 for the line (blue) and +1 for every crossing (orange)."""
        y = 2.0 - 0.95 * row
        cells = VGroup()
        for k in range(blue + orange):
            cells.add(num("+1", 46, BLUE if k < blue else ORANGE).move_to([3.4 + 1.05 * k, y, 0]))
        t = label(name, 28)
        t.move_to([0.6 + t.width / 2, y, 0])
        return VGroup(t, cells)

    def b_line(self):
        p = self.pics[6]
        self.beat("why")
        self.until_phrase("Ջնջենք բոլոր գծերը")
        whole = Chords(SIX, pairs=[])
        self.play(FadeIn(whole.dots), FadeIn(whole.faces), *[FadeOut(m) for m in self.static], run_time=1.0)
        self.dots, self.faces, self.whole = whole.dots, whole.faces, whole.faces.copy()
        self.until_phrase("ամբողջ շրջանը մեկ մաս")
        start = VGroup(label("սկզբում", 28), num(1, 46))
        start[0].move_to([0.6 + start[0].width / 2, 2.0, 0])
        start[1].move_to([3.4, 2.0, 0])
        self.play(FadeIn(start), run_time=0.5)
        self.finish_beat()

        self.beat("line")
        cuts = [Chords(SIX, pairs=LONG[:k]) for k in range(4)]
        l1, l2, l3 = (p.line(*ab, width=5) for ab in LONG)
        for m in (l1, l2, l3):
            m.set_z_index(2)
        self.until_phrase("առաջին գիծը")
        self.play(Create(l1), run_time=0.8)
        self.until_phrase("բաժանվում է երկուսի")
        self.swap_faces(cuts[1].faces)
        r1 = self.ledger(1, "1-ին գիծ", 1, 0)
        self.until_phrase("ավելանում է մեկ մաս")
        self.play(FadeIn(r1, shift=LEFT * 0.2), run_time=0.5)

        self.until_phrase("երկրորդ գիծը")
        self.play(Create(l2), run_time=1.1)
        x12 = p.x_dot(cuts[2].crossings()[LONG[0], LONG[1]], 0.11)
        self.play(FadeIn(x12, scale=2.5), run_time=0.35)
        self.until_phrase("անցնում է երկու մասով")
        self.light(cuts[1], LONG[1], cuts[2], 1.1)
        self.until_phrase("երկուսն էլ բաժանում")
        self.swap_faces(cuts[2].faces)
        r2 = self.ledger(2, "2-րդ գիծ", 1, 1)
        self.until_phrase("ավելանում է երկու մաս")
        self.play(FadeIn(r2, shift=LEFT * 0.2), run_time=0.5)

        self.until_phrase("Երրորդը")
        self.play(Create(l3), run_time=1.1)
        at = cuts[3].crossings()
        x3 = VGroup(*[p.x_dot(v, 0.11) for k, v in at.items() if LONG[2] in k])
        self.play(LaggedStart(*[FadeIn(m, scale=2.5) for m in x3], lag_ratio=0.4), run_time=0.5)
        self.until_phrase("անցնում է երեք մասով")
        self.light(cuts[2], LONG[2], cuts[3], 1.1)
        self.swap_faces(cuts[3].faces, run_time=0.4)
        r3 = self.ledger(3, "3-րդ գիծ", 1, 2)
        self.until_phrase("ավելանում է երեք մաս")
        self.play(FadeIn(r3, shift=LEFT * 0.2), run_time=0.5)
        self.finish_beat()

        self.beat("line_2")
        self.until_phrase("բաժանում են հատվածների")
        stops = self.stops(cuts[3], LONG[2])
        u = (stops[-1] - stops[0]) / np.linalg.norm(stops[-1] - stops[0])
        bits = VGroup(*[Line(a + 0.13 * u, b - 0.13 * u, color=INK, stroke_width=11) for a, b in zip(stops, stops[1:])]).set_z_index(4)
        self.play(LaggedStart(*[Create(m) for m in bits], lag_ratio=0.5), run_time=1.4)
        self.until_phrase("ամեն հատված մի մասը")
        self.light(cuts[2], LONG[2], cuts[3], 1.6)
        self.play(FadeOut(bits), run_time=0.3)
        self.until_phrase("ամեն նոր գիծ")
        self.play(*[Indicate(r[1][0], color=BLUE, scale_factor=1.4) for r in (r1, r2, r3)],
                  *[Indicate(m, color=BLUE, scale_factor=1.03) for m in (l1, l2, l3)], run_time=1.0)
        self.until_phrase("ամեն հատում")
        self.play(*[Indicate(c, color=ORANGE, scale_factor=1.4) for r in (r2, r3) for c in r[1][1:]],
                  *[Indicate(m, color=ORANGE, scale_factor=1.6) for m in (x12, *x3)], run_time=1.0)
        self.until_phrase("միայն մեկ անգամ")
        for m, cells in ((x12, r2[1][1:]), (x3, r3[1][1:])):
            self.play(*[Indicate(d, color=ORANGE, scale_factor=1.8) for d in ([m] if m is x12 else m)],
                      *[Indicate(c, color=ORANGE, scale_factor=1.4) for c in cells], run_time=1.0)
        self.finish_beat()
        self.old = VGroup(l1, l2, l3, x12, x3, start, r1, r2, r3)

    def stops(self, cut, ab):
        """The line ab from end to end with its crossings in between."""
        at = [v for k, v in cut.crossings().items() if ab in k]
        a, b = cut.pt(ab[0]), cut.pt(ab[1])
        return [a, *sorted(at, key=lambda v: np.linalg.norm(v - a)), b]

    def light(self, before, ab, after, run):
        """The pieces of `before` that the new line ab goes through light up, one after the other."""
        st, which = self.stops(after, ab), []
        for a, b in zip(st, st[1:]):
            m = ((a + b) / 2 - before.c)[:2] / before.r
            for k, poly in enumerate(before.polys):
                q = np.roll(poly, -1, 0)
                side = (q - poly)[:, 0] * (m[1] - poly[:, 1]) - (q - poly)[:, 1] * (m[0] - poly[:, 0])
                if (side > -1e-9).all() or (side < 1e-9).all():
                    which.append(k)
        assert len(which) == len(st) - 1, "every part of the line must lie in one piece"
        g = VGroup(*[before.face(k, INK, 0.45) for k in which])
        self.play(LaggedStart(*[FadeIn(m) for m in g], lag_ratio=0.6), run_time=run * 0.65)
        self.play(FadeOut(g), run_time=run * 0.35)

    def b_rule(self):
        self.beat("rule")
        words = VGroup(label("մասեր", 30), VGroup(tex("=", 44), tex("1", 44), tex("+", 44)).arrange(RIGHT, buff=0.16), label("գծեր", 30, BLUE), tex("+", 44), label("հատումներ", 30, ORANGE))
        self.rule = self.rp(words.arrange(RIGHT, buff=0.2), 2.35)
        self.play(FadeOut(self.old), FadeOut(self.faces), FadeIn(self.whole), run_time=0.5)
        self.faces = self.whole
        self.until_phrase("մեկ, գումարած")
        self.play(FadeIn(VGroup(words[0], words[1])), run_time=0.4)
        self.until_phrase("գծերի քանակը")
        self.play(FadeIn(VGroup(words[2], words[3]), scale=1.2), run_time=0.4)
        self.until_phrase("հատումների քանակը")
        self.play(FadeIn(words[4], scale=1.2), run_time=0.4)
        p = self.pics[4]
        self.until_phrase("Ստուգենք չորս կետով")
        self.play(FadeOut(self.dots[4]), FadeOut(self.dots[5]), run_time=0.4)
        eq = VGroup(num(1, 60), tex("+", 56), num(6, 60, BLUE), tex("+", 56), num(1, 60, ORANGE), tex("=", 56), num(8, 60)).arrange(RIGHT, buff=0.24)
        self.rp(eq, 0.9)
        self.until_phrase("վեց գիծ")
        self.play(LaggedStart(*[Create(m) for m in p.line_group], lag_ratio=0.2), run_time=1.0)
        self.until_phrase("մեկ հատում")
        x = VGroup(*[p.x_dot(v, 0.12) for v in p.crossings().values()])
        self.play(FadeIn(x, scale=2.5), run_time=0.4)
        self.until_phrase("Մեկ գումարած վեց")
        self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in eq[:5]], lag_ratio=0.3), run_time=1.6)
        self.until_phrase("ութ։", lead=0.5)
        self.swap_faces(p.faces, run_time=0.4)
        nums = p.numbers()
        self.play(FadeOut(x), FadeIn(eq[5:]), LaggedStart(*[FadeIn(m, scale=1.4) for m in nums], lag_ratio=0.12), run_time=0.9)
        self.finish_beat()
        self.wait(0.6)
        self.play(FadeOut(VGroup(nums, eq, p.line_group)), FadeOut(self.faces), FadeOut(VGroup(*self.dots[:4])), run_time=0.6)

    # ---------------------------------------------------------------- fifteen and fifteen

    def star(self, i, width=4.5):
        """The five lines of one point."""
        p = self.pics[6]
        return VGroup(*[p.line(i, j, BLUE, width) for j in range(6) if j != i], Dot(p.pt(i), radius=0.15, color=BLUE)).set_z_index(3)

    def b_lines(self):
        p = Chords(SIX, line_color=MUTED, width=1.8)
        p.line_group.set_stroke(opacity=0.6)
        self.six = p
        self.beat("lines")
        self.play(FadeIn(p.line_group), FadeIn(p.dots), run_time=0.7)
        eq = VGroup(num(1, 60), tex("+", 56), num(15, 60, BLUE), tex("+", 56), num(15, 60, ORANGE), tex("=", 56), num(31, 60))
        self.rp(eq.arrange(RIGHT, buff=0.24), 1.35)
        self.eq = eq
        gaps = [tex("?", 60, c).move_to(eq[k]) for k, c in ((2, BLUE), (4, ORANGE))]
        self.gap2 = gaps[1]
        self.until_phrase("Քանի՞ գիծ կա")
        self.play(FadeIn(VGroup(eq[0], eq[1], gaps[0], eq[3], gaps[1])), run_time=0.6)
        self.until_phrase("դուրս է գալիս հինգ գիծ")
        order = (5, 0, 4, 2, 1, 3)
        star = self.star(order[0])
        self.play(LaggedStart(*[Create(m) for m in star[:5]], lag_ratio=0.2), FadeIn(star[5]), run_time=1.2)
        self.until_phrase("վեց անգամ հինգ")
        w1 = self.rp(tex(r"6 \cdot 5 = 30", 52), 0.0)
        self.play(FadeIn(w1), run_time=0.3)
        for i in order[1:]:
            nxt = self.star(i)
            self.play(FadeOut(star), FadeIn(nxt), run_time=0.28)
            star = nxt
        self.until_phrase("ամեն գիծ հաշվեցինք")
        one = p.line(0, 1, BLUE, 6).set_z_index(3)
        self.play(FadeOut(star), FadeIn(one), run_time=0.4)
        self.until_phrase("ամեն ծայրից")
        ends = VGroup(*[Dot(p.pt(i), radius=0.15, color=BLUE).set_z_index(5) for i in (0, 1)])
        self.play(LaggedStart(*[FadeIn(m, scale=2.5) for m in ends], lag_ratio=0.7), run_time=0.8)
        self.until_phrase("Ուրեմն գծերը տասնհինգն են")
        w2 = self.rp(tex(r"30 : 2 = \mathbf{15}", 52), -0.95)
        blue = VGroup(*[p.line(*ab, BLUE, 3) for ab in p.pairs]).set_z_index(2)
        self.play(FadeOut(ends), FadeOut(one), FadeIn(blue), FadeIn(w2), run_time=0.7)
        self.play(FadeOut(gaps[0]), FadeIn(eq[2], scale=1.6), run_time=0.5)
        self.finish_beat()
        self.play(FadeOut(VGroup(w1, w2, blue)), run_time=0.5)

    def quad(self, q, left_out=False):
        """Four points, their quadrilateral, the two diagonals and the crossing; with left_out the line of the other two."""
        p = self.six
        a, b, c, d = q
        g = VGroup(Polygon(*[p.pt(i) for i in q], color=INK, stroke_width=2.5).set_z_index(2),
                   p.line(a, c, ORANGE, 5).set_z_index(3), p.line(b, d, ORANGE, 5).set_z_index(3),
                   *[Dot(p.pt(i), radius=0.15, color=ORANGE).set_z_index(5) for i in q],
                   p.x_dot(self.xs[frozenset(q)], 0.14))
        if left_out:
            i, j = sorted(set(range(6)) - set(q))
            g.add(p.line(i, j, BLUE, 6).set_z_index(3), *[Dot(p.pt(k), radius=0.15, color=BLUE).set_z_index(5) for k in (i, j)])
        return g

    def b_cross(self):
        p = self.six
        found = p.crossings()
        assert len(found) == 15
        self.xs = {frozenset({*ab, *cd}): v for (ab, cd), v in found.items()}
        a, b, c, d = QUADS[0]
        self.beat("cross_ask")
        self.until_phrase("կա ավելի գեղեցիկ ճանապարհ", lead=0)
        self.until_phrase("Նայեք այս հատմանը")
        x = p.x_dot(self.xs[frozenset(QUADS[0])], 0.14)
        halo = Circle(radius=0.32, color=ORANGE, stroke_width=5).move_to(x).set_z_index(5)
        self.play(FadeIn(x, scale=3), Create(halo), run_time=0.7)
        self.until_phrase("Եզրի քանի՞ կետ")
        q = self.rp(label("Քանի՞ կետ", 40, ORANGE), -0.2)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=0.5)
        self.finish_beat()
        self.think([RX, -1.3, 0], 4)

        self.beat("cross_answer")
        four = self.rp(num(4, 90, ORANGE), -0.2)
        ends = VGroup(*[Dot(p.pt(i), radius=0.15, color=ORANGE).set_z_index(5) for i in QUADS[0]])
        self.play(FadeOut(q), FadeIn(four, scale=1.5), run_time=0.4)
        self.until_phrase("հատվող երկու գիծն")
        two = VGroup(p.line(a, c, ORANGE, 5), p.line(b, d, ORANGE, 5)).set_z_index(3)
        self.play(FadeOut(halo), Create(two[0]), Create(two[1]), run_time=0.7)
        self.until_phrase("չորս տարբեր ծայր")
        self.play(LaggedStart(*[FadeIn(m, scale=2.5) for m in ends], lag_ratio=0.3), run_time=0.9)
        self.until_phrase("ցանկացած չորս կետ")
        cur = VGroup(two, ends, x)
        for q4, phrase in zip((QUADS[1], QUADS[2], (5, 0, 4, 2), (0, 4, 2, 1), QUADS[3]),
                              ("ցանկացած չորս կետ", "որի անկյունագծերը", "Տարբեր քառյակները", "տարբեր հատումներ", "քանի որ երեք գիծ")):
            self.until_phrase(phrase)
            nxt = self.quad(q4)
            self.play(FadeOut(cur), FadeIn(nxt), run_time=0.5)
            cur = nxt
        self.until_phrase("վեց կետից ընտրել չորսը")
        way = VGroup(tex(r"\binom{6}{4}", 52, ORANGE), label("6 կետից 4-ը", 28)).arrange(RIGHT, buff=0.45)
        self.rp(way, 0.0, x=RX - 0.7)
        self.play(FadeOut(four), FadeIn(way), run_time=0.6)
        self.finish_beat()

        self.beat("cross_count")
        self.until_phrase("երկուսը դուրս թողնել")
        nxt = self.quad(QUADS[3], left_out=True)
        rest = nxt[8:]
        self.play(FadeIn(rest), run_time=0.6)
        cur = VGroup(cur, rest)
        way2 = VGroup(tex(r"\binom{6}{2}", 52, BLUE), label("6 կետից 2-ը", 28)).arrange(RIGHT, buff=0.45)
        self.rp(way2, -1.6).align_to(way, LEFT)
        for q4, phrase in zip((QUADS[1], QUADS[0]), ("Իսկ երկու կետ ընտրելու", "արդեն հաշվել ենք")):
            self.until_phrase(phrase)
            nxt = self.quad(q4, left_out=True)
            self.play(FadeOut(cur), FadeIn(nxt), *([FadeIn(way2)] if q4 == QUADS[1] else []), run_time=0.5)
            cur = nxt
        self.until_phrase("դրանք գծերն են")
        eq2 = tex(r"= 15", 60, BLUE).next_to(way2, RIGHT, buff=0.35)
        self.play(FadeIn(eq2), run_time=0.4)
        self.until_phrase("Ուրեմն հատումներն էլ")
        eq4 = tex(r"= 15", 60, ORANGE).move_to([eq2.get_x(), way.get_y(), 0])
        dots = VGroup(*[p.x_dot(v, 0.1) for v in self.xs.values()])
        self.play(FadeOut(cur), LaggedStart(*[FadeIn(m, scale=2) for m in dots], lag_ratio=0.08), FadeIn(eq4), run_time=1.2)
        self.play(FadeOut(self.gap2), FadeIn(self.eq[4], scale=1.6), run_time=0.4)
        self.until_phrase("Մեկ գումարած տասնհինգ")
        for k in (0, 2, 4):
            self.play(Indicate(self.eq[k], color=(INK, BLUE, ORANGE)[k // 2], scale_factor=1.3), run_time=0.55)
        self.until_phrase("երեսունմեկ։")
        self.play(FadeIn(self.eq[5:], scale=1.3), run_time=0.5)
        box = SurroundingRectangle(self.eq, color=INK, buff=0.2, corner_radius=0.1, stroke_width=3)
        self.play(Create(box), run_time=0.6)
        self.finish_beat()
        self.wait(0.6)

    # ---------------------------------------------------------------- why the powers of two

    def b_formula(self):
        self.fade_all(keep=[self.head])
        self.beat("formula")
        f = VGroup(tex("1", 76), tex("+", 70), tex(r"\binom{n}{2}", 76, BLUE), tex("+", 70), tex(r"\binom{n}{4}", 76, ORANGE)).arrange(RIGHT, buff=0.35)
        f.move_to([0, 1.55, 0])
        names = VGroup(label("գծեր", 28, BLUE).next_to(f[2], DOWN, buff=0.25), label("հատումներ", 28, ORANGE).next_to(f[4], DOWN, buff=0.25))
        six = [tex(r"\binom{6}{2}", 76, BLUE).move_to(f[2]), tex(r"\binom{6}{4}", 76, ORANGE).move_to(f[4])]
        self.play(FadeIn(VGroup(f[0], f[1], f[3], *six)), FadeIn(names), run_time=0.6)
        self.until_phrase("զուգորդություն էնից երկուական")
        self.play(FadeOut(six[0]), FadeIn(f[2]), run_time=0.6)
        self.until_phrase("զուգորդություն էնից չորսական")
        self.play(FadeOut(six[1]), FadeIn(f[4]), run_time=0.6)
        self.until_phrase("կրկնապատկում այստեղ")
        xs = np.linspace(-4.5, 4.5, 6)
        row = VGroup(*[num(1 + comb(n, 2) + comb(n, 4), 60).move_to([x, -0.9, 0]) for n, x in zip(range(1, 7), xs)])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in row], lag_ratio=0.15), run_time=1.2)
        self.finish_beat()
        self.beat("puzzle")
        self.until_phrase("հինգ անգամ անընդմեջ")
        powers = VGroup(*[tex(rf"2^{k}", 48, MUTED).move_to([x, -1.85, 0]) for k, x in zip(range(5), xs)])
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in powers], lag_ratio=0.2), run_time=1.2)
        self.until_phrase("Պատահակա՞ն էր")
        br = Brace(powers, DOWN, color=ORANGE, buff=0.15)
        why = label("ինչո՞ւ", 32, ORANGE).next_to(br, DOWN, buff=0.12)
        self.play(FadeIn(br), FadeIn(why), run_time=0.5)
        self.finish_beat()
        self.wait(0.5)

    CX, DX, TOP, DY, SX = -2.45, 0.94, 2.3, 0.8, 1.75       # Pascal's triangle: middle, steps, first row, column of the sums

    def cell(self, r, k):
        return np.array([self.CX + (k - r / 2) * self.DX, self.TOP - r * self.DY, 0])

    def row_mobs(self, r):
        return VGroup(*[num(comb(r, k), 38).move_to(self.cell(r, k)) for k in range(r + 1)])

    def feed(self, a, b, color):
        """An arrow from one number of the triangle to one below it."""
        p, q = self.cell(*a), self.cell(*b)
        u = (q - p) / np.linalg.norm(q - p)
        return Arrow(p + 0.27 * u, q - 0.27 * u, buff=0, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.4)

    def b_pascal(self):
        self.beat("pascal")
        self.until_phrase("Պասկալի եռանկյան")
        self.rows = [self.row_mobs(r) for r in range(7)]
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in self.rows[:6]], lag_ratio=0.3), run_time=1.8)
        self.until_phrase("վերև գտնվող երկու թվերի")
        up = VGroup(self.feed((4, 1), (5, 2), ORANGE), self.feed((4, 2), (5, 2), ORANGE))
        note = tex(r"4 + 6 = 10", 48).move_to([4.4, -0.9, 0])
        self.play(Create(up[0]), Create(up[1]), FadeIn(note), run_time=0.8)
        self.until_phrase("Ամեն թիվ հաջորդ տող")
        down = VGroup(self.feed((4, 2), (5, 2), BLUE), self.feed((4, 2), (5, 3), BLUE))
        self.play(FadeOut(up), FadeOut(note), Create(down[0]), Create(down[1]), Indicate(self.rows[4][2], color=BLUE), run_time=0.9)
        self.until_phrase("ամեն տողի գումարը")
        head = label("տողի գումարը", 24, MUTED).move_to([self.SX, 2.85, 0])
        self.play(FadeOut(down), FadeIn(head), run_time=0.4)
        self.sums = VGroup(*[num(2 ** r, 40, MUTED).move_to([self.SX, self.TOP - r * self.DY, 0]) for r in range(7)])
        self.sum_head = head
        for r, phrase in enumerate(("մեկ, երկու, չորս", "երկու, չորս, ութ", "չորս, ութ, տասնվեց", "ութ, տասնվեց", "տասնվեց, երեսուներկու", "երեսուներկու։")):
            self.until_phrase(phrase, lead=0.2)
            self.play(FadeIn(self.sums[r], shift=RIGHT * 0.2), run_time=0.3)
        self.finish_beat()

        self.b_meaning()
        self.beat("fold")
        r5, r6 = self.rows[5], self.rows[6]
        self.play(FadeIn(r6, shift=DOWN * 0.2), run_time=0.6)
        self.until_phrase("մեկը, գծերի տասնհինգը")
        marks = VGroup(*[SurroundingRectangle(r6[k], color=c, buff=0.1, corner_radius=0.06, stroke_width=3.5)
                         for k, c in ((0, INK), (2, BLUE), (4, ORANGE))])
        t1 = VGroup(num(1, 46), tex("+", 44), num(15, 46, BLUE), tex("+", 44), num(15, 46, ORANGE)).arrange(RIGHT, buff=0.18)
        t2 = VGroup(num(1, 46), tex("+", 44), tex(r"(5+10)", 46, BLUE), tex("+", 44), tex(r"(10+5)", 46, ORANGE)).arrange(RIGHT, buff=0.14)
        t3 = tex(r"1+5+10+10+5=\mathbf{31}", 46)
        for m, y in zip((t1, t2, t3), (1.2, 0.3, -0.6)):
            fit(m, 4.0).move_to([4.75, y, 0])
        self.play(Create(marks[0]), FadeIn(t1[0]), run_time=0.4)
        self.play(Create(marks[1]), FadeIn(t1[1:3]), run_time=0.5)
        self.until_phrase("հատումների տասնհինգը")
        self.play(Create(marks[2]), FadeIn(t1[3:]), run_time=0.5)
        self.until_phrase("Առաջին տասնհինգը")
        fa = VGroup(self.feed((5, 1), (6, 2), BLUE), self.feed((5, 2), (6, 2), BLUE))
        self.play(Create(fa[0]), Create(fa[1]), FadeIn(t2[:3]), run_time=0.8)
        self.until_phrase("երկրորդը՝ վերևի")
        fb = VGroup(self.feed((5, 3), (6, 4), ORANGE), self.feed((5, 4), (6, 4), ORANGE))
        self.play(Create(fb[0]), Create(fb[1]), FadeIn(t2[3:]), run_time=0.8)
        self.until_phrase("վերևի տողի առաջին հինգ թվերի")
        self.frame5 = self.first_five(5)
        self.play(Create(self.frame5), FadeIn(t3), run_time=0.8)
        self.finish_beat()
        self.wait(0.5)
        self.play(FadeOut(VGroup(r6, marks, fa, fb, t1, t2, t3, self.frame5)), run_time=0.6)

    def b_meaning(self):
        """15 = 5 + 10 and 15 = 10 + 5 on the circle itself: with one chosen point and without it."""
        self.beat("meaning")
        p = Chords(SIX, centre=(4.75, 0.75), radius=1.75, dot=0.07, width=2.2)
        self.until_phrase("Ահա վեց կետի")
        self.play(FadeIn(p.ring), FadeIn(p.line_group), FadeIn(p.dots), run_time=0.7)
        self.until_phrase("Առանձնացնենք մեկ կետ")
        one = Dot(p.pt(5), radius=0.15, color=INK).set_z_index(5)
        halo = Circle(radius=0.27, color=INK, stroke_width=4).move_to(one).set_z_index(5)
        self.play(FadeIn(one, scale=2), Create(halo), p.line_group.animate.set_stroke(opacity=0.25), run_time=0.6)
        eq = VGroup(tex("5", 48, BLUE), tex("+", 44), tex("10", 48, BLUE), tex("=", 44), num(15, 48, BLUE)).arrange(RIGHT, buff=0.2).move_to([4.75, -1.65, 0])
        ex = VGroup(tex("10", 48, ORANGE), tex("+", 44), tex("5", 48, ORANGE), tex("=", 44), num(15, 48, ORANGE)).arrange(RIGHT, buff=0.2).move_to([4.75, -2.45, 0])
        self.until_phrase("դուրս է գալիս հինգ գիծ")
        five = VGroup(*[p.line(i, 5, BLUE, 5) for i in range(5)]).set_z_index(2)
        self.play(LaggedStart(*[Create(m) for m in five], lag_ratio=0.15), FadeIn(eq[0]), run_time=0.8)
        self.until_phrase("կա տասը գիծ")
        ten = VGroup(*[p.line(i, j, BLUE, 5) for i, j in p.pairs if j != 5]).set_z_index(2)
        self.play(FadeOut(five), LaggedStart(*[Create(m) for m in ten], lag_ratio=0.08), FadeIn(eq[1:3]), run_time=0.9)
        self.until_phrase("հինգ գումարած տասը")
        self.play(FadeIn(five), FadeIn(eq[3:]), run_time=0.5)
        self.until_phrase("Հատումների հետ նույնն է")
        self.play(FadeOut(five), FadeOut(ten), run_time=0.4)
        at = {frozenset({*ab, *cd}): v for (ab, cd), v in p.crossings().items()}
        has = VGroup(*[p.x_dot(v, 0.09) for k, v in at.items() if 5 in k])
        no = VGroup(*[p.x_dot(v, 0.09) for k, v in at.items() if 5 not in k])
        assert (len(has), len(no)) == (10, 5)
        self.until_phrase("տասի մեջ")
        self.play(LaggedStart(*[FadeIn(m, scale=2.2) for m in has], lag_ratio=0.1), FadeIn(ex[0]), run_time=0.9)
        self.until_phrase("հինգի մեջ՝ չկա")
        self.play(has.animate.set_opacity(0.3), LaggedStart(*[FadeIn(m, scale=2.2) for m in no], lag_ratio=0.1), FadeIn(ex[1:3]), run_time=0.7)
        self.until_phrase("էլի տասնհինգ")
        self.play(has.animate.set_opacity(1), FadeIn(ex[3:]), run_time=0.5)
        self.finish_beat()
        self.play(FadeOut(VGroup(p.ring, p.line_group, p.dots, one, halo, has, no, eq, ex)), run_time=0.5)

    def first_five(self, r, color=INK):
        """The frame around the first five numbers of row r (or the whole row, when it has fewer)."""
        return SurroundingRectangle(VGroup(*self.rows[r][:5]), color=color, buff=0.13, corner_radius=0.1, stroke_width=3.5)

    def b_secret(self):
        self.beat("secret")
        self.until_phrase("համապատասխան տողի")
        names = VGroup(*[label(f"{r + 1} կետ", 24, MUTED).move_to([-6.1, self.TOP - r * self.DY, 0]) for r in range(7)])
        self.play(LaggedStart(*[FadeIn(m) for m in names[:6]], lag_ratio=0.15), run_time=1.1)
        self.until_phrase("Մինչև հինգ կետ")
        frames = [self.first_five(r, BLUE) for r in range(5)]
        self.play(LaggedStart(*[Create(m) for m in frames], lag_ratio=0.3), run_time=2.2)
        self.until_phrase("ստացվում է երկուսի աստիճան")
        self.play(*[self.sums[r].animate.set_color(BLUE) for r in range(5)], run_time=0.6)
        self.until_phrase("վեց կետի տողում վեց թիվ")
        f5 = self.first_five(5)
        self.play(Create(f5), Indicate(names[5], color=INK), run_time=0.8)
        self.until_phrase("Վերջին մեկը")
        lost = self.rows[5][5]
        self.play(lost.animate.set_color(RED).scale(1.35), run_time=0.5)
        self.until_phrase("երեսուներկուսից մնում է")
        e5 = VGroup(num("-1", 40, RED), tex("=", 40), num(31, 44)).arrange(RIGHT, buff=0.2).next_to(self.sums[5], RIGHT, buff=0.25)
        self.play(FadeIn(e5, shift=LEFT * 0.2), self.sums[5].animate.set_color(INK), run_time=0.6)
        self.finish_beat()
        self.wait(0.8)

        self.beat("seven")
        r6 = self.rows[6]
        self.play(FadeIn(r6), FadeIn(names[6]), FadeIn(self.sums[6].set_color(INK)), run_time=0.6)
        f6 = self.first_five(6)
        self.play(Create(f6), run_time=0.5)
        self.until_phrase("դուրս են մնում վեցը")
        self.play(*[r6[k].animate.set_color(RED).scale(1.25) for k in (5, 6)], run_time=0.5)
        self.until_phrase("մնում է հիսունյոթ")
        e6 = VGroup(num("-7", 40, RED), tex("=", 40), num(57, 44)).arrange(RIGHT, buff=0.2).next_to(self.sums[6], RIGHT, buff=0.25)
        self.play(FadeIn(e6, shift=LEFT * 0.2), run_time=0.5)
        self.finish_beat()
        self.wait(0.6)

    def b_ten(self):
        self.beat("ten")
        ang = np.arange(10) * 36 + np.array([0, 5, -6, 7, -4, 3, 8, -7, 4, -5]) + 90
        c = Circle(radius=1.75, color=INK, stroke_width=3).move_to([-4.3, 0.85, 0])
        pts = [c.get_center() + 1.75 * np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a)), 0]) for a in ang]
        lines = VGroup(*[Line(pts[i], pts[j], color=BLUE, stroke_width=1.3) for i in range(10) for j in range(i + 1, 10)])
        dots = VGroup(*[Dot(p, radius=0.06, color=INK) for p in pts])
        far = VGroup(*[num(1 + comb(n, 2) + comb(n, 4), 60, INK if n < 6 else MUTED) for n in range(1, 9)], tex(r"\ldots", 60, MUTED), tex(r"2^{\,?}", 72, ORANGE))
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.2) for m in far.arrange(RIGHT, buff=0.6).move_to([0, 0.3, 0])], lag_ratio=0.12), run_time=1.3)
        self.until_phrase("Նայեք տասը կետի տողին")
        self.play(FadeOut(far), run_time=0.3)
        self.play(Create(c), LaggedStart(*[Create(m) for m in lines], lag_ratio=0.03), FadeIn(dots), run_time=1.4)
        xs = np.linspace(-5.6, 5.6, 10)
        row = VGroup(*[num(comb(9, k), 50).move_to([x, -2.0, 0]) for k, x in zip(range(10), xs)])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in row], lag_ratio=0.1), run_time=1.0)
        self.until_phrase("տողը համաչափ է")
        mirror = DashedLine([0, -1.35, 0], [0, -2.65, 0], color=ORANGE, stroke_width=4)
        self.play(Create(mirror), run_time=0.4)
        self.play(*[Indicate(VGroup(row[k], row[9 - k]), color=ORANGE, scale_factor=1.15) for k in range(5)], run_time=0.9)
        self.until_phrase("առաջին հինգը գումարի")
        half = SurroundingRectangle(VGroup(*row[:5]), color=INK, buff=0.2, corner_radius=0.1, stroke_width=3.5)
        self.play(Create(half), *[row[k].animate.set_opacity(0.45) for k in range(5, 10)], run_time=0.7)
        self.until_phrase("Հինգ հարյուր տասներկուսի")
        e = VGroup(tex(r"512 : 2 =", 60), num(256, 72), tex(r"= 2^8", 60)).arrange(RIGHT, buff=0.25)
        self.rp(e, 1.6, x=2.4, width=7)
        self.play(FadeIn(e[0]), run_time=0.5)
        self.until_phrase("երկու հարյուր հիսունվեց")
        self.play(FadeIn(e[1], scale=1.3), run_time=0.5)
        self.until_phrase("նորից երկուսի աստիճան")
        self.play(FadeIn(e[2]), run_time=0.5)
        self.until_phrase("մեկ միլիոն կետ")
        m = VGroup(tex(r"n \le 1\,000\,000", 44, MUTED), tex(r"1,\ 2,\ 4,\ 8,\ 16,\ \mathbf{256}", 52)).arrange(DOWN, buff=0.3)
        self.rp(m, 0.05, x=2.4)
        self.play(FadeIn(m), run_time=0.6)
        self.finish_beat()
        self.wait(0.6)

    # ---------------------------------------------------------------- end

    def b_lesson(self):
        self.beat("lesson")
        xs = np.linspace(-5.5, 5.5, 6)
        big = VGroup(*[num(v, 80).move_to([x, 1.5, 0]) for v, x in zip(FIRST, xs)])
        self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in big], lag_ratio=0.25), run_time=1.6)
        self.until_phrase("վեցերորդը՝ ոչ")
        n31 = num(31, 92).move_to([xs[5], 1.5, 0])
        box = SurroundingRectangle(n31, color=ORANGE, buff=0.2, corner_radius=0.1, stroke_width=4)
        self.play(FadeIn(n31, scale=1.6), Create(box), run_time=0.6)
        rows = [label("Օրինակները՝ կռահելու համար", 36, MUTED), label("Ապացույցը՝ համոզվելու համար", 36)]
        for m, y in zip(rows, (-0.55, -1.45)):
            m.move_to([0, y, 0])
        self.until_phrase("Օրինակներն օգնում են")
        self.play(FadeIn(rows[0], shift=UP * 0.2), run_time=0.6)
        self.until_phrase("միայն ապացույցն")
        self.play(FadeIn(rows[1], shift=UP * 0.2), run_time=0.6)
        self.finish_beat()
        self.wait(0.6)

    def b_yours(self):
        c, r = np.array([-3.5, -0.45, 0]), 2.45
        at = lambda a, q=1.0: c + q * r * np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a)), 0])     # noqa: E731
        crust = Circle(radius=r + 0.2, color=ORANGE, stroke_width=0).set_fill(ORANGE, 0.55).move_to(c)
        cheese = Circle(radius=r, color=ORANGE, stroke_width=0).set_fill(ORANGE, 1).move_to(c)
        salami = VGroup(*[Circle(radius=0.27, stroke_width=0).set_fill(RED, 0.95).move_to(at(a, q))
                          for a, q in ((15, .62), (78, .7), (140, .55), (200, .72), (262, .6), (318, .74), (45, .15), (228, .22))])
        self.beat("yours")
        self.play(FadeIn(VGroup(crust, cheese, salami), scale=0.8), run_time=0.8)
        self.until_phrase("պատասխանը գրեք")
        q3 = self.rp(label("Պատասխանը գրեք մեկնաբանություններում", 26, MUTED), -1.75)
        self.play(FadeIn(q3), run_time=0.5)
        self.until_phrase("Պիցցան կտրում եք")
        q1 = self.rp(label("5 ուղիղ կտրվածք", 40), 0.9)
        self.play(FadeIn(q1), run_time=0.4)
        self.until_phrase("ուղիղ գծով")
        ends = ((112, 305), (30, 190))
        cuts = VGroup(*[Line(at(a, 1.14), at(b, 1.14), color="#1b2430", stroke_width=9) for a, b in ends])
        self.play(Create(cuts[0]), run_time=0.6)
        self.until_phrase("պարտադիր չէ")
        self.play(Create(cuts[1]), run_time=0.6)
        self.until_phrase("Կտորները տեղից")
        q4 = self.rp(label("կտորները մնում են տեղում", 28), 0.25)
        self.play(FadeIn(q4), run_time=0.4)
        self.until_phrase("Ամենաշատը քանի՞ կտոր")
        q2 = self.rp(label("ամենաշատը քանի՞ կտոր", 40, ORANGE), -0.65)
        self.play(FadeIn(q2, shift=UP * 0.2), run_time=0.5)
        self.finish_beat()
