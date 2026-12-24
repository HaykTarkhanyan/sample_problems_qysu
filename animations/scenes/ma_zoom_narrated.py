"""What a microscope shows: derivative and differential, for students who work along (script: math_analysis/active_videos/zoom/PLAN.md,
version 2; narration/ma_zoom.hy.json, 21 beats, five stops).

The Earth and a football pitch; one zoom from 1 to 1000 on the parabola; which graph becomes straight (stop); secant, derivative; reading
a slope off cells (stop) and a root from it; what the microscope hides; the friend's line (stop); differentiable, differential; the parabola
continued by a line (stop); 1,02^3 (stop); takeaway; a question for the comments.

Steps (from animations/, Python of the main checkout; heavy runs on a cloud machine):
    tools/non_essential/check_anchors.py scenes/ma_zoom_narrated.py narration/ma_zoom.hy.json
    tools/non_essential/draft_narration.py narration/ma_zoom.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/ma_zoom_narrated.py MaZoomNarrated
    NARRATION_DRAFT=1 MA_FROM=zoom MA_TO=zoom tools/render_check.py scenes/ma_zoom_narrated.py MaZoomNarrated
MA_FROM / MA_TO show only those beats (without sound); the beats before them run with skipped animations, so every beat finds the picture
it needs. About 9 min of video. The drawing layer is ma_zoom_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_zoom_stage import (  # noqa: E402
    BG, BLUE, DOWN, INK, MUTED, ORANGE, RED, RIGHT, Drawn, Field, Lens, VGroup, ZoomBase, around, arrow, bracket, check_at, corners, cover, cross_at,
    discs, ease_in_out_sine, fit, frame, label, left_at, linear, lines, live_text, mix, off, on, parts, path_mob, pitch, plate, strokes, tex, two_digits, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Ի՞նչ է ցույց տալիս մանրադիտակը",
    "no_scale": "մասշտաբը պահպանված չէ", "when": "Ե՞րբ է կորն ուղիղ դառնում", "what": "Ի՞նչ է ասում այդ ուղիղը",
    "step": "քայլ",
    # the stops
    "choose": "Դադար տվեք և ընտրեք", "compute": "Դադար տվեք և հաշվեք", "solve": "Դադար տվեք և լուծեք",
    "which": ("Խոշորացնելիս ո՞րն է մոտենում", "ուղղի, որն ուղղաձիգ չէ"), "none": "ոչ մեկը",
    "hint": "Հուշում՝ զրոյից մեկ քայլ հեռու բարձրությունը համեմատեք քայլի հետ",
    # secant and derivative
    "delta": "$h$-ը դասընթացի $\\Delta x$-ն է", "right": "մեկ քայլ աջ", "left": "մեկ քայլ ձախ",
    "secant": "հատող", "tangent": "շոշափող", "around": "$f$-ը որոշված է $x_0$ կետի շրջակայքում, $h\\neq0$", "no_limit": "գոյություն չունի",
    "slopes": "թեքությունը՝ $-1$ և $1$", "about": "Մոտավորապես որքա՞ն է",
    # the difference, the friend's line
    "vertical": ("ուղղաձիգ", "տարբերություն"), "the_step": "քայլը", "the_gap": "տարբերությունը",
    "slip": "Գտեք սխալը", "claim_1": "«Տարբերությունը ձգտում է զրոյի,", "claim_2": "ուրեմն կմիաձուլվեն»",
    "in_steps": "Մեկ քայլ աջ՝ քայլերով", "parabola": "պարաբոլը", "line": "ուղիղը", "steps": "քայլ", "slope_3": "թեքությունը՝ $3$",
    # differentiable
    "differentiable_if": "$f$-ը դիֆերենցելի է $x_0$ կետում, եթե", "remainder": "մնացորդ", "differential": "դիֆերենցիալ",
    "conversely": "Եթե ածանցյալը վերջավոր է՝", "then": "դիֆերենցելի $\\ \\Rightarrow\\ $ անընդհատ", "back": "անընդհատ $\\ \\Rightarrow\\ $ դիֆերենցելի",
    # a line that goes on
    "no_break": "1. առանց խզման", "no_corner": "2. առանց անկյան", "from_left": "ձախից", "from_right": "աջից",
    # the last task
    "last": "Վերջին խնդիրը", "smaller": "ճշգրիտ արժեքից փոքր", "larger": "ճշգրիտ արժեքից մեծ",
    # takeaway and closing
    "around_0": "$f$-ը որոշված է $x_0$ կետի շրջակայքում", "take_1": "Ածանցյալը՝", "take_2": "Վերջավոր ածանցյալ $\\ \\Longleftrightarrow$", "take_2b": "գրաֆիկը միաձուլվում է շոշափողին",
    "take_3": "Երբ $h$-ը մոտ է զրոյի՝", "take_4": "Դիֆերենցելի $\\Rightarrow$ անընդհատ, հակառակը ճիշտ չէ",
    "home": "Մի հարց տանը մտածելու համար", "home_1": ("Գոյություն ունի՞", "ածանցյալը զրո կետում"), "home_2": "Ի՞նչ ցույց կտա մանրադիտակը",
    "comments": "Պատասխանը գրեք մեկնաբանություններում", "credit": ("Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ»", "դասագրքի, մաս 1"),
}

BEATS = ["hook", "lens", "zoom", "predict_ask", "predict_answer", "quotient", "definition", "read_ask", "read_answer", "root", "gap", "line_ask",
         "line_answer", "formula", "window", "glue_ask", "glue_answer", "task_ask", "task_answer", "takeaway", "closing"]
THINK = {"predict_ask": 7, "read_ask": 7, "line_ask": 8, "glue_ask": 8, "task_ask": 8}           # seconds, PLAN.md
HOLD = {"zoom": 2, "predict_answer": 1, "line_answer": 1, "task_answer": 2, "closing": 2}

# ---------------------------------------------------------------- the graphs in steps (numbers: math_analysis/active_videos/zoom/check_numbers.py)


def square(t, s):
    """x^2 at 1: ((1 + st)^2 - 1) / s."""
    return 2 * t + s * t * t


def modulus(t, s):
    return np.abs(t)


def glued(t, s):
    """x|x| at 0."""
    return s * t * np.abs(t)


def cube_root_place(v, s):
    """The cube root at 0 by its height: over which t it is v steps high."""
    return v ** 3 * s ** 2


def root_cells(t, s):
    """The square root at 4 in cells of 0,01."""
    return (np.sqrt(4 + 0.01 * np.asarray(t, float)) - 2) / 0.01


A_ANY = 0.6                                                                   # "any function": its derivative at the point


def any_f(t, s):
    return A_ANY * t + 0.35 * s * t * t + 0.03 * s * s * t ** 3


assert square(1, 1) == 3 and abs(square(1, 0.01) - 2.01) < 1e-12 and abs(root_cells(4, 0) - 1) < 0.003

BIG = (-3.6, 0.0)                                                             # the lens
SMALL_X = (-4.45, 0.0, 4.45)                                                  # the three small lenses
SMALL = dict(half=(2.0, 1.75), corner=(0, 0))
COL = 0.05                                                                    # left edge of the panel
OVERVIEW = (0.55, 6.35, -2.95, 2.75, -2.7, 4.74, -2.5, 4.8)
PLOT = (-6.5, -0.7, -3.2, 3.2, -0.55, 2.503, -0.55, 2.818)                    # equal scales
CARD = (-0.12, -2.75, 2.75)                                                   # the bracket beside a task: x, low, high


def col(mob, y, dx=0.0, width=6.65):
    """Into the panel, its left edge on the edge of the panel, never wider than the panel."""
    return left_at(fit(mob, width - dx), COL + dx, y)


def side_by_side(*mobs, buff=0.2):
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


class MaZoomNarrated(ZoomBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_zoom"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        self.partial = (first, last) != (BEATS[0], BEATS[-1])
        self.build()
        for k, name in enumerate(BEATS[:j + 1]):
            if self.partial and k in (0, i):
                self.next_section(name, skip_animations=k < i)
            getattr(self, f"b_{name}")()

    def build(self):
        """The lenses and everything that lives in them, bottom first; all of it is invisible until it is needed."""
        a = self.a = Lens(BIG, corner=(1, 1))                                 # x^2 at 1
        self.glass, self.scale = a.glass(), a.scale(W["step"])
        self.tangent = a.line(2, ORANGE, 15.0, 0.0)                          # under the curve and wider than it
        self.chord = a.chord(square)
        self.curve = a.graph(square)
        self.guide = a.upright(1, -3.15, 2, MUTED, 2.4, dashed=True)
        self.gap = a.upright(1, 2, lambda s: 2 + s)
        self.friend = a.line(3, INK, 4.5, dashed=True)
        self.friend_gap = a.upright(1, lambda s: 2 + s, 3)
        self.two_up = a.stairs(1, 2)                                          # along the tangent
        self.rise, self.fall = a.stairs(1, square), a.stairs(-1, square)      # up to the graph, one step to the right, one to the left
        self.second = a.dot(1.0, square)
        self.other = a.dot(-1.0, square)
        self.point = a.dot()
        self.layers(self.glass, self.tangent, self.chord, self.guide, self.friend, self.curve, self.gap, self.friend_gap, self.two_up, self.rise, self.fall,
                    self.second, self.other, self.point, *self.scale)

        self.small = [Lens((x, 1.1), **SMALL) for x in SMALL_X]               # |x|, x|x|, cube root at 0
        m, g, c = self.small
        self.small_glass = [q.glass() for q in self.small]
        self.small_scale = [q.scale(size=32) for q in self.small]
        self.small_curve = [m.graph(modulus), g.graph(glued), c.graph(cube_root_place, by_height=True)]
        self.flat, self.stands = g.line(0, ORANGE, 14.0, 0.0), c.line(None, ORANGE, 14.0, 0.0)
        self.marks = [q.upright(1, -0.16, 0.16, INK, 5.0, 0.3) for q in self.small]
        self.layers(*self.small_glass, self.flat, self.stands, *self.small_curve, *self.marks, *[s for q in self.small_scale for s in q])

        q = self.q = Lens(BIG, unit=0.5)                                      # the square root at 4: one step is one cell of 0,01
        self.cells = q.glass(cells=1)
        self.root_tangent = q.line(0.25, ORANGE, 14.0, 0.0)
        self.root_curve = q.graph(root_cells)
        self.root_rise, self.root_climb = q.stairs(4, root_cells), q.stairs(4, 1)
        self.root_point = q.dot()
        self.layers(self.cells, self.root_tangent, self.root_curve, self.root_rise, self.root_climb, self.root_point)

        f = self.f = Lens(BIG)                                                # any function
        self.any_glass, self.any_scale = f.glass(), f.scale(W["step"])
        self.any_area = f.between(any_f, A_ANY)
        self.any_tangent = f.line(A_ANY, ORANGE, 5.0, 0.35)
        self.any_curve = f.graph(any_f)
        self.any_base = f.stairs(2, 0.0)
        self.part_a = f.upright(2, 0, 2 * A_ANY, ORANGE, 8.0)
        self.part_b = f.upright(2, 2 * A_ANY, lambda s: float(any_f(2, s)), RED, 8.0)
        self.any_second, self.any_point = f.dot(2.0, any_f), f.dot()
        self.layers(self.any_glass, self.any_area, self.any_tangent, self.any_curve, self.any_base, self.part_a, self.part_b, self.any_second, self.any_point,
                    *self.any_scale)

    @property
    def lens_x2(self):
        """What always belongs to the big lens on x^2."""
        return self.glass, self.curve, self.point, *self.scale

    def in_lens(self, mob, t, v, lens=None):
        """A label at a place of the picture, in steps."""
        return self.new(mob.move_to([*(lens or self.a).at(t, v), 0]))

    def finish_beat(self, hold=None):
        super().finish_beat(HOLD.get(self._key, 0) if hold is None else hold)

    # ================================================================ the Earth, a pitch, a graph

    def b_hook(self):
        x, y, r = -4.3, -0.35, 2.05
        phi = np.linspace(0, 2 * np.pi, 81)

        def globe(s, v):
            s["body"].put(discs(x, y, r), fill=(BLUE, 0.10 * v.a))
            s["edge"].put(discs(x, y, r), BLUE, 6.0, v.a, glow=0.7)
            s["net"].put(np.vstack([corners(np.column_stack([x + k * r * np.cos(phi), y + r * np.sin(phi)])) for k in (0.42, 0.8)]
                                   + [corners(np.column_stack([x + r * np.cos(phi), y + 0.26 * r * np.sin(phi)]))]), stroke=(BLUE, 2.2, 0.38 * v.a))
        earth = Drawn(globe, shapes=("body", "net"), glows=("edge",))
        title = self.new(label(W["title"], 40).move_to([0, 3.4, 0]))
        for m in (earth, title):                                              # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            self.add(m)

        small, large = np.array([x - 0.3, x + 0.3, y + r - 0.22, y + r + 0.22]), np.array([-1.35, 6.75, -2.45, 2.3])

        def window(s, v):
            q = mix(small, large, v.u)
            s["edge"].put(frame(*q, radius=0.05 + 0.13 * v.u).points, fill=(BG, v.a * min(1.0, 3 * v.u)), stroke=(INK, 2.8, v.a))
            s["spot"].put(frame(*small, radius=0.05).points, stroke=(INK, 2.8, v.a))
            s["rays"].put(strokes([[small[1], small[3]], [small[1], small[2]]], [[q[0], q[3] - 0.1], [q[0], q[2] + 0.1]]) if v.u > 0.05 else np.zeros((0, 3)),
                          stroke=(INK, 1.6, 0.5 * v.a))
        opened = Drawn(window, shapes=("rays", "edge", "spot"), u=0.0)
        cx, y0 = 2.7, -0.70
        ground, field = pitch(cx, y0)
        straight = path_mob(strokes([[cx, y0]], [[cx + 3.9, y0]]), ORANGE, 5.0)
        level = self.new(straight)
        centre = self.new(path_mob(discs(cx, y0, 0.085), INK, 0).set_fill(INK, opacity=1))
        self.beat("hook")
        self.until_phrase("ֆուտբոլի դաշտում")
        self.go(on(opened), t=0.4)
        self.go({opened.k.u: 1.0}, {ground.op: win(1.0, 0.6, 1.0), field.op: win(1.0, 0.6, 1.0)}, t=1.4)
        self.until_phrase("հիսուն մետր")
        top = y0 + 1.62
        half = self.new(path_mob(np.vstack([arrow([cx + 1.5, top], [cx + 3, top], 0.16), arrow([cx + 1.5, top], [cx, top], 0.16)]), INK, 3.6),
                        path_mob(strokes([[cx, top + 0.14], [cx + 3, top + 0.14]], [[cx, y0], [cx + 3, y0]]), MUTED, 2.0), tex(r"50\,\text{m}", 38).move_to([cx + 1.5, top + 0.38, 0]))
        self.go(on(centre, half), t=0.7)
        self.go(on(level), t=0.6)
        self.until_phrase("ուղիղ գծից շեղվում է")
        note = self.new(left_at(label(W["no_scale"], 22, MUTED), -1.05, 1.92))
        drop = Drawn(lambda s, v: s["line"].put(strokes([[cx + 3, y0]], [[cx + 3, y0 - 0.85 * v.u]]) if v.u > 0.01 else np.zeros((0, 3)), RED, 8.0, v.a, glow=0.9),
                     glows=("line",), u=0.0)
        size = self.new(tex(r"\approx0{,}2\,\text{mm}", 40, RED).move_to([cx + 1.55, -2.02, 0]))
        drop.op.set_value(1.0)
        self.add(drop)
        self.go({ground.k.bend: 1.0, field.k.bend: 1.0, drop.k.u: 1.0, note.op: win(1.0, 0.0, 0.3), size.op: win(1.0, 0.65, 1.0)}, t=2.0, rate=ease_in_out_sine)
        self.until_phrase("ֆունկցիայի գրաֆիկը")

        def wave(q):
            return 0.35 + 0.95 * np.sin(0.85 * q + 0.5) + 0.35 * np.sin(1.9 * q)
        self.wipe(keep=(title,), t=0.6)

        def thread(s, v):
            q = np.linspace(-6.4, mix(-6.4, 6.4, v.u), 160)
            s["line"].put(corners(np.column_stack([q, wave(q)])), BLUE, 6.0, v.a, glow=0.6)
        graph = Drawn(thread, glows=("line",), u=0.0)

        def glide(s, v):
            c = np.array([v.x, float(wave(v.x))])
            s["glass"].put(frame(c[0] - 0.85, c[0] + 0.85, c[1] - 0.85, c[1] + 0.85, radius=0.14).points, fill=(BG, v.a), stroke=(INK, 3.2, v.a))
        glass = Drawn(glide, shapes=("glass",), x=-4.6)
        unknown = self.new(tex("?", 56), place=lambda: (glass.k.x.get_value(), float(wave(glass.k.x.get_value()))))
        unknown.layout_ok = True                                              # it stands in the glass, over the graph
        self.go(on(graph), {graph.k.u: 1.0}, t=1.0)
        self.go(on(glass, unknown), t=0.4)
        ask = [self.new(label(t, 34).move_to([0, q, 0])) for t, q in ((W["when"], -2.15), (W["what"], -2.95))]
        self.run_to("ի՞նչ կասի մեզ", {glass.k.x: 3.3}, side=[("Ե՞րբ կդառնա", on(ask[0]), 0.6)], rate=ease_in_out_sine)
        self.until_phrase("ի՞նչ կասի մեզ")
        self.go(on(ask[1]), t=0.6)
        self.finish_beat()

    # ================================================================ the lens and the one zoom

    def b_lens(self):
        o = self.o = Field(OVERVIEW)
        a = self.a
        self.beat("lens")
        self.until_phrase("իքս քառակուսին")
        axes, ticks = o.axes(), o.ticks((-1, 1, 2, 3), (1, 2, 3, 4))
        parabola = o.curve(lambda x, v: x * x, BLUE, 5.0)
        name = self.new(left_at(tex("y=x^2", 40, BLUE), 0.6, 3.4))

        def seen(s, v):
            k = max(a.s(), 0.022)
            p, q = o.at(1 - 3 * k, 1 - 3.15 * k), o.at(1 + 3 * k, 1 + 3.15 * k)
            s["edge"].put(frame(p[0], q[0], p[1], q[1], radius=0.12).points, stroke=(INK, 2.8, v.a))
        self.view = Drawn(seen, shapes=("edge",), watch=a.now)
        here = o.dot(lambda v: (1, 1))
        self.wipe(on(axes, ticks, name), t=0.8)
        self.go(on(parabola), t=0.6)
        self.until_phrase("իքս հավասար մեկ կետի")
        zoom, ruler, still, value = self.scale
        x0 = self.new(tex("x_0=1", 36).move_to([-1.2, 3.5, 0]))
        self.go(on(here), self.ripple(o.at(1, 1)), t=0.6)
        self.go(on(self.view), t=0.4)
        self.go(on(self.glass, self.curve, self.point, zoom, x0), t=0.9)
        self.until_phrase("հավասարապես խոշորացնում է")
        c = a.at(0.75, -2.65)
        both = self.new(path_mob(np.vstack([arrow(c, c + [1.6, 0], 0.18), arrow(c, c + [0, 1.6], 0.18)]), INK, 4.5))
        self.go(on(both), t=0.5)
        self.go(*self.swell(both, s=1.12), t=1.0)
        self.until_phrase("Ներքևի հատվածը")
        self.go(off(both), on(ruler, still, value), t=0.6)
        self.beat_of(ruler.k.big, 1.0)
        self.until_phrase("միշտ նույնն է")
        self.beat_of(ruler.k.big, 1.0)
        self.until_phrase("ավելի ու ավելի փոքր")
        later = self.new(left_at(tex(r"\to\ 0{,}1\ \to\ 0{,}01\ \to\ \dots", 32, MUTED), -3.55, -3.51))
        self.go(on(later), t=0.7)
        self.finish_beat()
        self.x0, self.later, self.overview = x0, later, (axes, ticks, name, parabola, here, self.view)

    def b_zoom(self):
        a = self.a
        large = live_text(lambda: two_digits(10.0 ** a.z.get_value()), 4.25, -2.15, 84, watch=a.now, also=tex(r"\times", 84).move_to([3.8, -2.18, 0]))
        self.beat("zoom")
        self.go(off(self.later), on(large), t=0.3)
        self.run_to("Հազար անգամ", {a.z: 3.0}, rate=linear)                   # the high point: one speed, no stop
        self.until_phrase("Հազար անգամ")
        self.wait(0.5)
        self.until_phrase("Մեկ քայլ աջ")
        one, two = self.in_lens(tex("1", 40), 0.5, -0.32), self.in_lens(tex("2", 40), 1.30, 1.0)
        self.go(on(self.two_up), {self.two_up.k.u: 1.0}, {one.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("երկու քայլ վեր")
        self.go({self.two_up.k.u: 2.0}, {two.op: win(1.0, 0.5, 1.0)}, t=0.8)
        self.until_phrase("Գծենք այդ ուղիղը")
        self.tangent.k.u.set_value(0.0)
        self.go({self.tangent.op: win(1.0, 0.0, 0.05), self.tangent.k.u: 1.0}, t=1.6)
        self.beat_of(self.tangent.k.more, 1.2, 0.45)
        self.finish_beat()

    # ================================================================ three graphs at zero

    def b_predict_ask(self):
        self.beat("predict_ask")
        self.until_phrase("Ահա երեք ֆունկցիա", lead=1.0)
        self.wipe(t=0.5)
        self.a.z.set_value(0.0)
        self.go(on(*self.small_glass, *[s for q in self.small_scale for s in q]), t=0.6)
        names = [self.new(plate(i + 1, x - 0.20, 3.21), left_at(tex(s, 38, BLUE), x + 0.20, 3.21)) for i, (x, s) in enumerate(zip(SMALL_X, ("|x|", "x\\,|x|", r"\sqrt[3]{x}")))]
        self.covers = [cover(x, 1.1) for x in SMALL_X]
        self.until_phrase("իքսի մոդուլը")
        self.go(on(names[0], self.small_curve[0], self.covers[0]), t=0.6)
        self.until_phrase("իքսը՝ բազմապատկած")
        self.go(on(names[1], self.small_curve[1], self.covers[1]), t=0.6)
        self.until_phrase("իքսի խորանարդ արմատը")
        self.go(on(names[2], self.small_curve[2], self.covers[2]), t=0.6)
        self.until_phrase("զրո կետի վրա")
        zero = [self.new(tex("x_0=0", 30, MUTED).move_to([x + 1.45, -1.01, 0])) for x in SMALL_X]
        self.go(on(*self.marks, *zero), t=0.5)
        self.go(*self.swell(*self.covers, s=1.12), t=0.9)
        self.until_phrase("ո՞ր գրաֆիկը կմոտենա")
        ask = self.new(lines(W["which"], 29).shift([-6.45, -1.83, 0]))
        four = self.new(plate(4, -6.2, -2.92), left_at(label(W["none"], 28), -5.8, -2.92))
        hint = self.new(left_at(fit(label(W["hint"], 24), 12.6), -6.45, -3.56))
        self.go(on(ask), t=0.6)
        self.until_phrase("թե՞ ոչ մեկը", lead=1.2)
        self.go(on(four, hint), t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["choose"])
        self.go(on(stop), t=0.5)
        self.think(THINK["predict_ask"])
        self.gone, self.names = (stop, ask, four, hint, *zero), names

    def b_predict_answer(self):
        m, g, c = self.small
        x1, x2, x3 = SMALL_X
        y = 3.21
        self.beat("predict_answer")
        self.until_phrase("Երկրորդը")
        yes = self.new(check_at(x2 + 1.72, y))
        self.go({q.op: win(0.0, 0.0, 0.5) for q in (*self.gone, *self.covers)}, {yes.op: win(1.0, 0.2, 0.7)}, t=0.7)
        self.until_phrase("Զրոյից մեկ քայլ")
        ratio = left_at(tex(r"\frac{s^2}{s}=s=", 38), x2 - 1.45, -1.95)
        height = g.upright(1, 0, lambda s: s, INK, 6.0, 0.4)
        share = live_text(lambda: two_digits(g.s()), ratio.get_right()[0] + 0.15, -1.95, 38, watch=g.now)
        r = self.new(ratio)
        self.go(on(r, share, height), t=0.6)
        self.run_to("Այն կազմված է", {g.z: 3.0}, {self.flat.op: win(1.0, 0.85, 1.0), height.op: win(0.0, 0.7, 0.9)}, rate=linear)
        self.until_phrase("կազմված է երկու կտորից")
        halves = [g.graph(glued, BLUE, 8.0, 1.2, lo=-9, hi=0), g.graph(glued, BLUE, 8.0, 1.2, lo=0, hi=9)]
        self.go(on(halves[0]), t=0.4)
        self.go(on(halves[1]), {halves[0].op: 0.0}, t=0.5)
        self.go(off(halves[1]), t=0.4)
        self.until_phrase("Մոդուլի գրաֆիկն")
        no_1 = self.new(cross_at(x1 + 1.72, y))
        arms = [self.new(tex(s, 38).move_to([*m.at(q, 0.55), 0])) for s, q in (("-1", -1.45), ("1", 1.45))]
        both = self.new(left_at(words(W["slopes"], 27), x1 - 1.6, -1.95))
        self.run_to("Իսկ խորանարդ", {m.z: win(3.0, 0.08, 1.0, linear)}, {q.op: win(1.0, 0.0, 0.15) for q in (*arms, both)}, {no_1.op: win(1.0, 0.8, 1.0)})
        self.until_phrase("խորանարդ արմատն")
        slope = left_at(tex(r"\frac{\sqrt[3]{s}}{s}=", 38), x3 - 1.6, -1.95)
        steep = live_text(lambda: two_digits(c.s() ** (1 / 3 - 1)), slope.get_right()[0] + 0.15, -1.95, 38, watch=c.now)
        t = self.new(slope)
        self.go(on(t, steep), t=0.4)
        no_3 = self.new(cross_at(x3 + 1.72, y))
        infinite = self.new(left_at(tex(r"f'(0)=+\infty", 38, ORANGE), x3 - 1.6, -2.95))
        self.run_to("դրա թեքությունն", {c.z: 3.0}, rate=linear, least=3.4)
        self.go(on(self.stands, infinite, no_3), t=0.7)
        self.beat_of(self.stands.k.more, 1.0, 0.45)
        self.finish_beat()

    # ================================================================ secant and derivative

    def b_quotient(self):
        a = self.a
        self.beat("quotient")
        self.wipe(t=0.4)
        for q in self.small:
            q.z.set_value(0.0)
        for k in (self.rise.k.u, self.fall.k.u, self.two_up.k.u):
            k.set_value(0.0)
        x, y, u = 5.75, 2.72, 0.40                                            # the last picture of `zoom`, small
        thumb = VGroup(frame(x - 0.85, x + 0.85, y - 0.95, y + 0.95, INK, 2.2), path_mob(strokes([[x - u, y - 2 * u]], [[x + u, y + 2 * u]]), ORANGE, 11),
                       path_mob(strokes([[x - u, y - 2 * u]], [[x + u, y + 2 * u]]), BLUE, 4), path_mob(strokes([[x, y], [x + u, y]], [[x + u, y], [x + u, y + 2 * u]]), INK, 4),
                       tex(r"\times1000", 28).move_to([x, y - 1.22, 0]))
        old = self.new(thumb)
        two = self.new(tex("2", 34).move_to([x + 0.62, y + 0.40, 0]))
        self.go(on(*self.lens_x2, old, two), t=0.6)
        self.until_phrase("ուղղի թեքությունը")
        why = self.new(tex("?", 46).move_to([x - 0.45, y + 0.50, 0]))
        self.go(on(why), *self.swell(two, s=1.5), t=0.9)
        self.until_phrase("Իքսի աճը")
        h_right = self.in_lens(tex("h", 40), 0.5, -0.32)
        note = self.new(col(words(W["delta"], 23, MUTED), 0.98))
        self.go(on(self.rise), {self.rise.k.u: 1.0}, {h_right.op: win(1.0, 0.4, 1.0), note.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("Ֆունկցիայի աճը")
        first = self.new(col(tex("f(1+h)-f(1)=2h+h^2", 40), 3.1, width=4.4))
        self.go({self.rise.k.u: 2.0, self.second.op: win(1.0, 0.6, 1.0), first.op: win(1.0, 0.2, 0.7)}, t=1.0)
        self.until_phrase("Բաժանենք հաշի")
        quotient = self.new(col(tex(r"\frac{2h+h^2}{h}=2+h", 42), 1.95))
        self.go(on(quotient, self.chord), t=0.8)
        self.until_phrase("Մեկ քայլ աջ")
        xs, ys = (2.75, 3.95, 5.15, 6.30), (0.02, -0.80, -1.62)
        head = self.new(*[tex(rf"\times{z}", 30, MUTED).move_to([q, ys[0], 0]) for q, z in zip(xs, ("1", "10", "100", "1000"))],
                        path_mob(strokes([[COL, -0.38]], [[6.75, -0.38]]), MUTED, 2.0))
        side = [self.new(left_at(tex(s, 36), COL, q), left_at(label(t, 20, MUTED), COL, q - 0.36)) for s, t, q in (("h=s", W["right"], ys[1]), ("h=-s", W["left"], ys[2]))]
        rows = [[self.new(tex(s, 36, ORANGE if i == 3 else INK).move_to([q, yy, 0])) for i, (q, s) in enumerate(zip(xs, texts))]
                for yy, texts in zip(ys[1:], (("3", "2{,}1", "2{,}01", "2{,}001"), ("1", "1{,}9", "1{,}99", "1{,}999")))]
        self.go(on(head, side[0], rows[0][0]), t=0.7)
        self.until_phrase("տասն անգամ խոշորացնելիս")
        self.run_to("ձախից այն", {a.z: 3.0}, {q.op: win(1.0, i / 3 - 0.02, i / 3 + 0.08) for i, q in ((1, rows[0][1]), (2, rows[0][2]))},
                    {rows[0][3].op: win(1.0, 0.92, 1.0)}, rate=linear)
        self.until_phrase("ձախից այն")
        h_left = self.in_lens(tex("h", 40), -0.5, 0.32)
        self.fall.k.u.set_value(0.0)
        goal = self.new(col(tex(r"2+h\ \to\ 2", 44, ORANGE), -2.75))
        self.go(on(self.fall), {self.fall.k.u: 2.0, self.other.op: win(1.0, 0.7, 1.0), h_left.op: win(1.0, 0.2, 0.6)}, on(side[1]),
                {q.op: win(1.0, 0.25 + 0.15 * i, 0.5 + 0.15 * i) for i, q in enumerate(rows[1])}, t=1.2)
        self.go(on(goal), t=0.5)
        self.finish_beat()

    def b_definition(self):
        a = self.a
        self.beat("definition")
        kept = (*self.lens_x2, self.chord, self.second)
        self.wipe({a.z: 0.0}, keep=kept, t=1.0)
        top = 2.75
        law = col(parts(("f'(x_0)", ORANGE), ("=", INK), (r"\lim_{h\to0}", INK), (r"\frac{f(x_0+h)-f(x_0)}{h}", INK), size=46), top)
        left, equals, limit, ratio = (self.new(q) for q in law)
        name = self.in_lens(label(W["secant"], 26, MUTED), 0.55, -2.62)
        self.until_phrase("հատողի թեքությունն է")
        self.go(on(ratio, name), {self.chord.k.lit: 0.8}, t=0.7)
        self.go({self.chord.k.lit: 0.0}, t=0.6)
        self.until_phrase("Դրա սահմանը")
        self.go(on(limit), t=0.6)
        self.until_phrase("կոչվում է ածանցյալ")
        near = self.new(col(words(W["around"], 23, MUTED), 1.62))
        self.go(on(left, equals, near), t=0.7)
        self.until_phrase("Հատողը մոտենում է")
        tangent = a.line(2, ORANGE, 5.5, 0.5)
        self.go({self.chord.k.t: 0.02, self.second.k.t: 0.02}, t=2.6, rate=ease_in_out_sine)
        name_2 = self.in_lens(label(W["tangent"], 26, ORANGE), 0.55, -2.62)
        value = self.new(col(tex("f'(1)=2", 44, ORANGE), 0.72))
        self.go(on(tangent, name_2, value), off(self.chord, name, self.second), t=0.7)
        self.until_phrase("Մեր երկրորդ գրաֆիկի")
        g, m = Lens((1.62, -1.45), half=(1.45, 1.2), unit=0.7, corner=(0, 0)), Lens((5.15, -1.45), half=(1.45, 1.2), unit=0.7, corner=(0, 0))
        glasses, flat, graphs = (g.glass(), m.glass()), g.line(0, ORANGE, 11.0, 0.0), (g.graph(glued, width=4.5), m.graph(modulus, width=4.5))
        zooms = [q.scale(size=26, gap=0.26)[0] for q in (g, m)]
        self.add(glasses[0], flat, graphs[0], zooms[0])
        to_zero = self.new(tex(r"\frac{h\,|h|}{h}=|h|\to0", 34).move_to([1.62, -3.25, 0]))
        self.go(on(glasses[0], zooms[0]), {graphs[0].op: win(1.0, 0.3, 1.0), to_zero.op: win(1.0, 0.3, 1.0)}, t=0.7)
        self.go({g.z: 2.0}, {flat.op: win(1.0, 0.8, 1.0)}, t=1.6)
        self.until_phrase("մոդուլի համար")
        self.go(on(glasses[1], graphs[1], zooms[1]), t=0.6)
        self.until_phrase("գոյություն չունի")
        none = self.new(label(W["no_limit"], 26).move_to([5.15, -3.25, 0]))
        self.go(on(none), t=0.5)
        self.until_phrase("աջից մեկ է")
        arms = [self.new(tex(s, 34).move_to([*m.at(q, -0.85), 0])) for s, q in ((r"\frac{|h|}{h}=1", 1.05), (r"\frac{|h|}{h}=-1", -1.0))]
        self.go(on(arms[0]), t=0.5)
        self.until_phrase("ձախից՝ մինուս")
        self.go(on(arms[1]), t=0.5)
        self.finish_beat()
        self.chord.k.t.set_value(1.0)
        self.second.k.t.set_value(1.0)

    # ================================================================ reading a slope, a root

    def b_read_ask(self):
        q = self.q
        self.beat("read_ask")
        self.until_phrase("մեկ ուրիշ գրաֆիկ")
        self.wipe(on(self.cells, self.root_curve, self.root_point), t=0.9)
        self.until_phrase("իքս հավասար չորս")
        self.x4 = self.new(tex("x_0=4", 38).move_to([BIG[0], -3.52, 0]))
        self.go(on(self.x4), t=0.5)
        self.until_phrase("Վանդակի կողմը")
        a, b = q.at(3, -4), q.at(4, -3)
        side = [tex(r"0{,}01", 32) for _ in range(2)]
        cell = self.new(frame(a[0], b[0], a[1], b[1], INK, 5, 0.02, fill=0.12), side[0].move_to([(a[0] + b[0]) / 2, a[1] - 0.26, 0]), side[1].move_to([b[0] + 0.50, (a[1] + b[1]) / 2, 0]))
        cell.layout_ok = True
        self.go(on(cell), t=0.5)
        self.go(*self.swell(cell, s=1.15), t=0.9)
        self.until_phrase("Մոտավորապես որքա՞ն է")
        card = self.new(bracket(*CARD))
        ask = self.new(col(label(W["about"], 34), 1.75, dx=0.25))
        self.what = self.new(col(tex(r"f'(4)\approx\ ?", 58), 0.45, dx=0.25))
        self.go(on(card, ask, self.what), t=0.7)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["compute"])
        self.go(on(stop), t=0.5)
        self.think(THINK["read_ask"])
        self.gone, self.cell = (stop, ask, card), cell

    def b_read_answer(self):
        q = self.q
        self.beat("read_answer")
        self.until_phrase("Մոտ մեկ քառորդ")
        first = self.new(col(tex(r"\frac{\Delta y}{\Delta x}\approx\frac14", 54), 2.75))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (*self.gone, self.what)}, {first.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("Չորս վանդակ աջ")
        self.root_rise.k.u.set_value(0.0)
        four, one = self.in_lens(tex(r"0{,}04", 34), 2.0, -0.62, q), self.in_lens(tex(r"\approx0{,}01", 32), 4.0, 2.0, q)
        four.layout_ok = one.layout_ok = True
        self.go(on(self.root_rise), {self.root_rise.k.u: 2.0, four.op: win(1.0, 0.4, 0.8), one.op: win(1.0, 0.7, 1.0)}, off(self.cell), t=1.8)
        self.until_phrase("դեր չի խաղում")
        cells = self.new(col(tex(r"\frac{0{,}01}{0{,}04}=\frac14", 44), 1.35))
        wrong = left_at(tex(r"\frac{0{,}04}{0{,}01}=4", 36, MUTED), 3.9, 1.35)
        turned = self.new(wrong, cross_at(wrong.get_right()[0] + 0.45, 1.35, 0.14, 5))
        self.go(on(cells), t=0.6)
        self.go(on(turned), t=0.6)
        self.until_phrase("Գրաֆիկը քառակուսի")
        name = self.new(col(tex(r"f(x)=\sqrt{x}", 44, BLUE), 0.15))
        self.high = self.in_lens(tex(r"(4,\,2)", 34), -1.3, 1.0, q)
        self.high.layout_ok = True
        self.go(on(name, self.high), t=0.6)
        self.until_phrase("երբ հաշը ձգտում է")
        exact = self.new(col(tex(r"\frac{\sqrt{4+h}-2}{h}=\frac{1}{\sqrt{4+h}+2}", 42), -1.10))
        self.go(on(exact), t=0.7)
        self.until_phrase("ճիշտ մեկ քառորդի")
        formula = col(tex(r"f'(4)=\frac14", 50, ORANGE), -2.62, dx=0.2)
        self.quarter = self.new(formula, around(formula, 0.18, color=ORANGE))
        self.go(on(self.quarter), t=0.6)
        self.finish_beat()

    def b_root(self):
        self.beat("root")
        kept = (self.cells, self.root_curve, self.root_point, self.x4, self.high)
        self.wipe(keep=(*kept, self.quarter), t=0.6)
        self.play(self.quarter.animate.shift([0, 5.35, 0]), run_time=0.8)
        self.until_phrase("արմատ չորս ամբողջ")
        ask = left_at(tex(r"\sqrt{4{,}04}\approx", 44), COL, 1.45)
        what = self.new(left_at(tex("?", 46), ask.get_right()[0] + 0.25, 1.45))
        self.go(on(self.new(ask), what), t=0.6)
        self.until_phrase("Չորսից գնում ենք")
        self.root_tangent.k.u.set_value(0.0)
        self.root_climb.k.u.set_value(0.0)
        four, one = self.in_lens(tex(r"0{,}04", 34), 2.0, -0.62, self.q), self.in_lens(tex(r"0{,}01", 32), 4.0, 2.0, self.q)
        four.layout_ok = one.layout_ok = True
        self.go(on(self.root_tangent), {self.root_tangent.k.u: 1.0}, t=0.9)
        self.go(on(self.root_climb), {self.root_climb.k.u: 1.0, four.op: win(1.0, 0.4, 1.0)}, t=1.0)
        self.until_phrase("շոշափողը բարձրանում է")
        self.go({self.root_climb.k.u: 2.0, one.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("մինչև երկու ամբողջ")
        line = self.new(left_at(tex(r"2+\tfrac14\cdot0{,}04=2{,}01", 44, ORANGE), ask.get_right()[0] + 0.18, 1.45))
        self.go({what.op: win(0.0, 0.0, 0.3), line.op: win(1.0, 0.3, 1.0)}, t=0.7)
        self.until_phrase("Դրա քառակուսին")
        squared = self.new(col(tex(r"2{,}01^2=4{,}0401>4{,}04", 44), 0.25))
        self.go(on(squared), t=0.7)
        self.until_phrase("սխալանքն ընդամենը", lead=1.0)
        error = self.new(col(tex(r"2{,}01-\sqrt{4{,}04}=\frac{0{,}0001}{2{,}01+\sqrt{4{,}04}}", 42, RED), -1.15))
        size = self.new(col(tex(r"\approx0{,}000025", 46, RED), -2.45, dx=1.2))
        self.go(on(error), t=0.8)
        self.until_phrase("քսանհինգ միլիոներորդական")
        self.go(on(size), t=0.6)
        self.finish_beat()

    # ================================================================ what the microscope hides, the friend's line

    ROW_Y, NUM_X = (0.05, -0.62, -1.29), 3.1                                  # the column of shares, the same place in gap and line_answer

    def shares(self, values):
        head = [self.new(left_at(tex(rf"\times{z}:", 36, MUTED), COL + 1.2, y)) for z, y in zip(("1", "10", "100"), self.ROW_Y)]
        nums = [self.new(left_at(tex(v, 38, RED), self.NUM_X, y)) for v, y in zip(values, self.ROW_Y)]
        return head, nums

    def bars(self, share):
        """Two bars on the panel: the step and the difference, share(s) of the step, in one scale."""
        a, x, long = self.a, 3.1, 3.0
        names = self.new(left_at(label(W["the_step"], 25), COL, 1.62), left_at(label(W["the_gap"], 25), COL, 0.97))
        step = self.new(path_mob(strokes([[x, 1.62]], [[x + long, 1.62]]), INK, 13))
        other = Drawn(lambda s, v: s["bar"].put(strokes([[x, 0.97]], [[x + max(0.012, long * share(a.s())), 0.97]]), stroke=(RED, 13, v.a)), shapes=("bar",), watch=a.now)
        return names, step, other

    def b_gap(self):
        a = self.a
        self.beat("gap")
        a.z.set_value(3.0)
        self.tangent.k.u.set_value(1.0)
        self.until_phrase("ի՞նչ թաքցրեց մանրադիտակը")
        self.wipe(on(*self.lens_x2, self.tangent), t=0.9)
        self.until_phrase("Վերադառնանք պարաբոլին")
        self.run_to("Մեկ քայլ աջ", {a.z: 0.0}, rate=ease_in_out_sine)          # backwards: the curve opens
        self.until_phrase("դրանց տարբերությունը")
        tag = self.new(lines(W["vertical"], 23, RED, 0.36).shift([a.at(-1.80, 0)[0], a.at(0, 2.66)[1], 0]))
        tag.layout_ok = True
        formula = self.new(col(parts(("(1+s)^2", BLUE), ("-", INK), ("(1+2s)", ORANGE), ("=", INK), ("s^2", RED), size=42), 2.75))
        self.gap.k.u.set_value(0.0)
        self.go(on(self.guide), t=0.4)
        self.go(on(self.gap), {self.gap.k.u: 1.0}, on(tag, formula), t=0.8)
        self.until_phrase("մի ամբողջ քայլ")
        names, step, other = self.bars(lambda s: s)
        head, nums = self.shares(("1", r"0{,}1", r"0{,}01"))
        self.go(on(names, step, other, head[0], nums[0]), t=0.7)
        self.until_phrase("տասն անգամ խոշորացնելիս")
        self.run_to("հարյուր անգամ", {a.z: 1.0}, {q.op: win(1.0, 0.7, 1.0) for q in (head[1], nums[1])}, rate=ease_in_out_sine)
        self.until_phrase("հարյուր անգամ")
        self.run_to("Այսինքն", {a.z: 2.0}, {q.op: win(1.0, 0.7, 1.0) for q in (head[2], nums[2])}, rate=ease_in_out_sine)
        self.until_phrase("քայլի համեմատ", lead=0.9)
        law = col(tex(r"\frac{s^2}{s}=s\ \to\ 0", 46, RED), -2.62, dx=1.2)
        self.go(on(self.new(law, around(law, 0.16, color=INK))), t=0.7)
        self.finish_beat()

    def b_line_ask(self):
        a = self.a
        self.beat("line_ask")
        self.until_phrase("Հիմա գտեք սխալը")
        head = self.new(col(label(W["slip"], 36), 3.1))
        self.wipe({a.z: 0.0}, on(head), keep=self.lens_x2, t=0.9)
        self.until_phrase("ուրիշ ուղիղ")
        self.friend.k.m.set_value(3.0)
        self.friend.k.u.set_value(0.0)
        slope = self.in_lens(words(W["slope_3"], 26), 1.35, -1.6)
        slope.layout_ok = True
        self.go(on(self.friend), {self.friend.k.u: 1.0}, t=1.0)
        self.go(on(slope), t=0.5)
        self.until_phrase("Ասում է")
        card = self.new(bracket(CARD[0], 0.62, 2.45))
        claims = [self.new(col(label(W[k], 27), y, dx=0.25)) for k, y in (("claim_1", 1.95), ("claim_2", 1.15))]
        self.go(on(card, claims[0]), t=0.6)
        self.until_phrase("ուրեմն մանրադիտակի")
        self.go(on(claims[1]), t=0.6)
        self.until_phrase("Ենթադրենք՝ խոշորացրել ենք")
        x0, x1 = -6.6, -0.75                                                  # the lens goes: at zoom 1 it would show a difference of 0
        edge = self.new(frame(x0, x1, -2.9, 2.9, INK, 2.6, 0.16))
        zoom = self.new(left_at(tex(r"\times100", 46), x0 + 0.4, 2.2), left_at(tex(r"h=0{,}01", 46), x0 + 3.0, 2.2))
        self.wipe(on(edge, zoom), keep=(head, card, *claims), t=0.9)
        self.until_phrase("Մեկ քայլ աջ")
        xn = x0 + 3.95
        rise = [self.new(left_at(label(W["in_steps"], 27, MUTED), x0 + 0.4, 1.2)),
                self.new(left_at(label(W["parabola"], 30), x0 + 0.4, 0.35), left_at(tex("2+h", 48, BLUE), xn, 0.35)),
                self.new(left_at(label(W["line"], 30), x0 + 0.4, -0.55), left_at(tex("3", 48), xn, -0.55))]
        self.go({q.op: win(1.0, 0.25 * i, 0.25 * i + 0.4) for i, q in enumerate(rise)}, t=1.2)
        self.until_phrase("քանի՞ քայլ կլինի")
        rule = self.new(path_mob(strokes([[x0 + 0.4, -1.18]], [[x1 - 0.4, -1.18]]), MUTED, 2.2))
        name = self.new(left_at(label(W["the_gap"], 30), x0 + 0.4, -1.85))
        what = self.new(left_at(tex("?", 50, RED), xn, -1.85), left_at(label(W["steps"], 30), xn + 0.55, -1.85))
        self.go(on(rule, name, what), t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["compute"])
        self.go(on(stop), t=0.5)
        self.think(THINK["line_ask"])
        self.claims, self.ask, self.gone = (head, card, *claims), what, (stop,)
        self.answer_at = (x0 + 0.4, -1.85, name)

    def b_line_answer(self):
        a = self.a
        x, y, name = self.answer_at
        self.beat("line_answer")
        self.until_phrase("Գրեթե մեկ քայլ")
        result = self.new(left_at(tex(r"3-2{,}01=0{,}99", 50, RED), x, y))
        self.go({q.op: win(0.0, 0.0, 0.4) for q in (*self.gone, self.ask, name)}, {result.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("Տարբերությունն իսկապես", lead=0.9)
        a.z.set_value(0.0)
        head, nums = self.shares(("0", r"0{,}9", r"0{,}99"))
        self.wipe(on(*self.lens_x2, self.friend, self.friend_gap, self.guide, head[0], nums[0]), keep=self.claims, t=0.9)
        self.run_to("իսկ մանրադիտակը", {a.z: 2.0}, {q.op: win(1.0, 0.45, 0.6) for q in (head[1], nums[1])}, {q.op: win(1.0, 0.88, 1.0) for q in (head[2], nums[2])},
                    rate=linear)
        self.until_phrase("դրանց հարաբերությունը")
        yes, no = self.new(check_at(6.60, 1.95, 40)), self.new(cross_at(6.60, 1.15, 0.15))
        self.go(on(yes, no), t=0.6)
        self.until_phrase("Այստեղ այն ձգտում է")
        limit = self.new(col(tex(r"3-(2+s)=1-s\ \to\ 1", 42), -2.15))
        self.go(on(limit), {self.friend_gap.k.lit: 0.8}, t=0.7)
        self.go({self.friend_gap.k.lit: 0.0}, t=0.5)
        self.until_phrase("Միաձուլվում է միայն")
        general = self.new(col(tex(r"|(2+s)-k|\ \to\ |2-k|", 42), -3.05))
        self.go({self.friend_gap.op: 0.0, self.guide.op: 0.0}, on(general), t=0.4)
        self.go({self.friend.k.m: 2.0}, t=1.6, rate=ease_in_out_sine)
        self.tangent.k.u.set_value(1.0)
        self.go(off(self.friend), on(self.tangent), t=0.6)
        self.finish_beat()

    # ================================================================ differentiable

    def b_formula(self):
        f = self.f
        self.beat("formula")
        zoom, ruler, still, value = self.any_scale
        lens = (self.any_glass, self.any_curve, self.any_point)
        self.wipe(on(*lens), t=0.8)
        x0 = [self.new(tex(s, 34).move_to([f.at(t, 0)[0], -3.5, 0])) for s, t in (("x_0", 0), ("x_0+h", 2))]
        head = self.new(col(words(W["differentiable_if"], 28), 3.25))
        self.until_phrase("ֆունկցիան կոչվում է դիֆերենցելի")
        self.go(on(head, x0[0]), t=0.6)
        law = col(parts(("f(x_0+h)-f(x_0)", BLUE), ("=", INK), (r"A\cdot h", ORANGE), ("+", INK), (r"\alpha(h)\cdot h", RED), size=42), 2.45)
        left, equals, first, plus, rest = (self.new(q) for q in law)
        self.until_phrase("աճը կազմված է")
        self.any_base.k.u.set_value(0.0)
        self.go(on(left, equals, x0[1], self.any_second), on(self.any_base), {self.any_base.k.u: 1.0}, t=0.8)
        self.until_phrase("ինչ-որ հաստատուն")
        self.part_a.k.u.set_value(0.0)
        tag_a = self.in_lens(tex(r"A\cdot h", 38, ORANGE), 2.52, 0.55, f)
        self.go(on(first, plus, self.any_tangent, self.part_a, tag_a), {self.part_a.k.u: 1.0}, t=0.9)       # with the plus: more is to come
        self.until_phrase("մնացորդ, որը")
        self.part_b.k.u.set_value(0.0)
        tag_b = self.in_lens(tex(r"\alpha\cdot h", 38, RED), 2.55, 1.95, f)
        small = self.new(left_at(tex(r"\alpha(h)\to0", 38, RED), 4.55, 1.72), left_at(label(W["remainder"], 24, RED), 3.0, 1.72))
        self.go(on(rest, self.part_b, tag_b), {self.part_b.k.u: 1.0}, t=0.9)
        self.until_phrase("ձգտում է զրոյի նույնիսկ")
        self.go(on(small), t=0.6)
        self.until_phrase("Բաժանենք հաշի")
        divided = self.new(col(tex(r"\frac{f(x_0+h)-f(x_0)}{h}=A+\alpha(h)\ \to\ A", 40), 0.62))
        self.go(on(divided), t=0.8)
        self.until_phrase("այն հենց ածանցյալն է")
        name = col(tex("A=f'(x_0)", 46, ORANGE), -0.62, dx=0.2)
        framed = self.new(name, around(name, 0.17, color=ORANGE))
        self.go(on(framed), t=0.6)
        self.until_phrase("Եվ հակառակը")
        back = self.new(col(label(W["conversely"], 25), -1.52), col(tex(r"\alpha(h)=\frac{f(x_0+h)-f(x_0)}{h}-f'(x_0)\ \to\ 0", 36), -2.25))
        self.go(on(back), t=0.8)
        self.until_phrase("Առաջին մասը")
        d = self.new(col(side_by_side(label(W["differential"], 26, ORANGE), tex(r"df(x_0)=f'(x_0)\cdot h", 40, ORANGE), buff=0.3), -3.35))
        self.go(on(d), {self.part_a.k.lit: 0.9}, t=0.7)
        self.go({self.part_a.k.lit: 0.0}, *self.swell(first, s=1.15), t=0.8)
        self.finish_beat()
        self.law = (left, equals, first, plus, rest)

    def b_window(self):
        f = self.f
        self.beat("window")
        lens = (self.any_glass, self.any_curve, self.any_point, self.any_tangent)
        gone = self.new(col(tex(r"|t\cdot\alpha(st)|\ \to\ 0,\qquad |t|\le3", 44, RED), 0.90))
        self.until_phrase("Պատուհանի բոլոր կետերում")
        self.wipe(on(self.any_area, gone, *self.any_scale), keep=(*lens, *self.law), t=0.9)
        self.until_phrase("ձգտում է զրոյի, դրա")
        self.run_to("Աճի երկու", {f.z: win(3.0, 0.0, 0.85, linear), self.any_tangent.k.more: win(1.8, 0.8, 1.0)})
        self.until_phrase("Աճի երկու մասն")
        zeros = [self.new(path_mob(arrow([q.get_center()[0], 2.12], [q.get_center()[0], 1.62], 0.14), k, 3.5), tex("0", 36, k).move_to([q.get_center()[0], 1.38, 0]))
                 for q, k in ((self.law[2], ORANGE), (self.law[4], RED))]
        self.go(off(gone), {q.op: win(1.0, 0.4, 1.0) for q in zeros}, t=0.8)
        self.until_phrase("այդ կետում անընդհատ է", lead=1.4)
        then = self.new(col(words(W["then"], 34), 0.35))
        self.go(on(then), t=0.6)
        self.until_phrase("Հակառակը ճիշտ չէ")
        back = words(W["back"], 34, MUTED)
        wrong = self.new(col(back, -0.55), cross_at(back.get_right()[0] + 0.5, -0.55, 0.16))
        self.go(on(wrong), t=0.6)
        self.until_phrase("մոդուլը զրոյում")
        m = Lens((1.75, -2.35), half=(1.7, 1.15), unit=0.7, corner=(0, 0))
        glass, graph = m.glass(), m.graph(modulus)
        name = self.new(left_at(tex("|x|", 42, BLUE), 3.8, -2.35))
        self.go(on(glass, graph, name), t=0.6)
        self.beat_of(graph.k.lit, 1.0)
        self.finish_beat()

    # ================================================================ the parabola goes on as a line

    def b_glue_ask(self):
        p = self.p = Field(PLOT)
        self.beat("glue_ask")
        axes, ticks = p.axes(), p.ticks((1, 2), (1, 2))
        self.until_phrase("Հիմա դուք կառուցեք")
        self.wipe(on(axes, ticks), t=0.8)
        self.half = p.curve(lambda x, v: x * x, BLUE, 6.0, hi=1.0)
        self.joint = p.dot(lambda v: (1, 1))
        where = self.new(tex("(1,\\,1)", 36), place=p.spot(1, 1, 0.62, -0.28))
        self.until_phrase("թողնենք պարաբոլը")
        self.half.k.u.set_value(0.0)
        self.go({self.half.op: win(1.0, 0.0, 0.08), self.half.k.u: 1.0}, {self.joint.op: win(1.0, 0.7, 1.0), where.op: win(1.0, 0.7, 1.0)}, t=1.2)
        self.until_phrase("ուղիղ գծով")
        what = self.new(tex("?", 80, MUTED), place=p.spot(1.85, 1.95))
        card = self.new(bracket(*CARD))
        law = self.new(col(tex(r"g(x)=\begin{cases}x^2,&x\le1\\[3pt]kx+b,&x>1\end{cases}", 44), 1.95, dx=0.25))
        self.go(on(what, card, law), t=0.7)
        self.until_phrase("ո՛չ խզում")
        first = self.new(col(label(W["no_break"], 30), 0.62, dx=0.25))
        self.go(on(first), t=0.5)
        self.until_phrase("ո՛չ անկյուն")
        second = self.new(col(label(W["no_corner"], 30), -0.02, dx=0.25))
        self.go(on(second), t=0.5)
        self.until_phrase("այդ ուղղի հավասարումը")
        unknown = self.new(col(tex(r"k=\ ?\qquad b=\ ?", 46), -0.95, dx=0.25))
        self.go(on(unknown), t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["compute"])
        self.go(on(stop), t=0.5)
        self.think(THINK["glue_ask"])
        self.gone, self.conditions, self.plot_things = (stop, what, unknown, where), (first, second), (axes, ticks, self.half, self.joint, card, law)

    def ray(self, p, color, dashed=False, width=5.5):
        """The line through (1, 1) to the right with the slope m, up to the edge of the plot."""
        def ends(v):
            x = min(PLOT[5], 1 + (PLOT[7] - 1) / max(v.m, 1e-6))
            return (1, 1), (x, 1 + v.m * (x - 1))
        return p.seg(ends, color, width, 0.5, dashed, m=2.0)

    def b_glue_answer(self):
        p = self.p
        self.beat("glue_answer")
        good, turning = self.ray(p, ORANGE), self.ray(p, INK, True, 4.5)
        self.until_phrase("Երկու իքս հանած մեկ")
        good.k.u.set_value(0.0)
        answer = self.new(col(tex("y=2x-1", 50, ORANGE), -0.85, dx=0.25))
        self.go({q.op: win(0.0, 0.0, 0.4) for q in self.gone}, {answer.op: win(1.0, 0.3, 0.9), good.op: win(1.0, 0.1, 0.2), good.k.u: win(1.0, 0.2, 1.0)}, t=1.2)
        self.until_phrase("խզում չպետք է")
        x_yes = 5.2
        yes_1 = self.new(check_at(x_yes, 0.62, 44))
        form = self.new(col(tex("y=1+k(x-1)", 44), -1.65, dx=0.25))
        self.go(on(yes_1, form, turning), {good.op: 0.0}, t=0.5)
        self.go({turning.k.m: 0.7}, t=1.0, rate=ease_in_out_sine)
        self.go({turning.k.m: 3.4}, t=1.4, rate=ease_in_out_sine)
        self.until_phrase("անկյուն չպետք է")
        yes_2 = self.new(check_at(x_yes, -0.02, 44))
        slopes = self.new(col(side_by_side(label(W["from_left"], 26), tex("2", 42, BLUE), label(W["from_right"], 26), tex("k", 42), buff=0.22), -2.40, dx=0.25))
        k = self.new(left_at(tex(r"\Rightarrow\ k=2", 44, ORANGE), 4.25, -2.40))
        self.go(on(yes_2, slopes), {turning.k.m: 2.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("ուրեմն աջից էլ")
        self.go(off(turning), on(good, k), t=0.6)
        self.until_phrase("Իգրեկ հավասար իքսն")
        bad = self.ray(p, INK, True, 4.5)
        bad.k.m.set_value(1.0)
        glass = Lens((-1.98, -1.75), half=(1.2, 1.05), unit=0.6)              # what the microscope shows at the joint
        near = (glass.glass(), glass.line(2, BLUE, 5.0, hi=0), glass.line(1, INK, 4.5, dashed=True, lo=0), glass.dot())
        back = path_mob(frame(-3.18, -0.78, -2.8, -0.7, radius=0.16).points, BG, 0).set_fill(BG, opacity=1)
        base = self.new(back)
        name_1 = self.new(tex("y=x", 40), place=p.spot(1.98, 1.52))
        no_1, no_2 = (self.new(cross_at(x_yes, y, 0.14, 5)) for y in (-0.02, 0.62))
        self.go({good.op: 0.0}, on(bad, name_1), t=0.5)
        self.go(on(base, *near), t=0.4)
        self.go(on(no_1), {yes_2.op: 0.0}, t=0.3)
        self.until_phrase("երկու իքսի դեպքում")
        ends = p.seg(lambda v: ((1, 2), (1.405, 2.81)), INK, 4.5, dashed=True)
        hole = p.dot(lambda v: (1, 2), INK, 0.095, hollow=True)
        name_2 = self.new(tex("y=2x", 40), place=p.spot(0.52, 2.35))
        broken = p.seg(lambda v: ((1, 1.06), (1, 1.94)), INK, 3.0, dashed=True)
        self.go(off(bad, name_1, no_1, base, *near), on(ends, hole, name_2, broken), t=0.5)
        self.go(on(no_2, yes_2), {yes_1.op: 0.0}, t=0.4)
        self.wait(0.7)
        name = self.new(label(W["tangent"], 28, ORANGE), place=p.spot(2.02, 1.72))
        self.go(off(ends, hole, name_2, no_2, broken), on(good, name, yes_1), t=0.6)
        self.finish_beat()

    # ================================================================ the last task

    def b_task_ask(self):
        self.beat("task_ask")
        x = -6.45
        self.until_phrase("Վերջին խնդիրը")
        head = self.new(left_at(label(W["last"], 38), x, 3.1))
        self.wipe(on(head), t=0.8)
        self.until_phrase("Մեկ ամբողջ երկու")
        ask = left_at(tex(r"1{,}02^3\approx", 66), x, 1.95)
        what = self.new(left_at(tex("?", 66), ask.get_right()[0] + 0.3, 1.95))
        h = self.new(left_at(tex(r"h=0{,}02", 44), -1.95, 1.95))
        self.power = self.new(ask)
        self.go(on(self.power, what, h), t=0.6)
        self.until_phrase("իքս հավասար մեկ կետում")
        f = self.new(left_at(tex("f(x)=x^3", 44, BLUE), x, 0.75))
        line = self.new(left_at(tex(r"y=1+k(x-1)", 44, ORANGE), -3.35, 0.75))
        self.go(on(f), t=0.5)
        self.go(on(line), t=0.6)
        self.until_phrase("Փակագծերն")
        total = left_at(parts(("(1+h)^3=", INK), ("1+3h", INK), ("+", INK), ("3h^2+h^3", INK), size=48), x, -0.60)
        self.expansion = [self.new(q) for q in total]
        self.go(on(*self.expansion), t=0.7)
        self.until_phrase("փո՞քր կլինի")
        card = self.new(bracket(1.75, -2.75, 2.75))
        choice = [self.new(path_mob(discs(2.35, y, 0.15), INK, 3.2), left_at(fit(label(W[k], 28), 3.9), 2.75, y)) for k, y in (("smaller", 1.55), ("larger", 0.65))]
        self.go(on(card, *choice), t=0.7)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["solve"])
        self.go(on(stop), t=0.5)
        self.think(THINK["task_ask"])
        self.gone, self.what, self.choice, self.sides = (stop,), what, choice, (h, f, line)

    def b_task_answer(self):
        x = -6.45
        self.beat("task_answer")
        self.until_phrase("Մեկ ամբողջ վեց")
        value = self.new(left_at(tex(r"1{,}06", 66, ORANGE), self.power.get_right()[0] + 0.3, 1.95).align_to(self.power, DOWN))
        yes = self.new(check_at(2.38, 1.62, 46))
        yes.layout_ok = True                                                  # it ticks the circle
        self.go({q.op: win(0.0, 0.0, 0.4) for q in (*self.gone, self.what)}, {value.op: win(1.0, 0.4, 1.0), yes.op: win(1.0, 0.4, 1.0)}, {self.choice[1].op: 0.35}, t=0.7)
        self.until_phrase("Աճը բաժանենք")
        ratio = self.new(left_at(tex(r"\frac{f(1+h)-f(1)}{h}=3+3h+h^2\ \to\ 3", 42), x, -1.95))
        self.go(on(ratio), t=0.8)
        self.until_phrase("մնում է երեքը")
        k = self.new(left_at(tex("k=3", 44, ORANGE), 2.35, -0.60))
        self.go(on(k), t=0.6)
        self.until_phrase("Ուրեմն շոշափողը")
        orange = self.new(tex("1+3h", 48, ORANGE).move_to(self.expansion[1]))
        line = self.new(left_at(tex(r"1+3\cdot0{,}02=1{,}06", 44, ORANGE), 2.35, -1.55))
        self.go({self.expansion[1].op: 0.0}, on(orange, line), t=0.7)
        self.until_phrase("Մնացորդը երեք հաշ")
        red = self.new(tex("3h^2+h^3", 48, RED).move_to(self.expansion[3]))
        self.go({self.expansion[3].op: 0.0}, on(red), t=0.6)
        self.until_phrase("այն դրական է")
        positive = self.new(left_at(tex("3h^2+h^3>0", 44, RED), 2.35, -2.50))
        self.go(on(positive), t=0.6)
        self.until_phrase("Հենց այդքան էլ", lead=0.6)
        formula = left_at(tex(r"1{,}061208-1{,}06=0{,}001208", 50, RED), x + 0.2, -3.18)
        exact = self.new(formula, around(formula, 0.17, color=INK))
        self.go(on(exact), {positive.op: 1.0}, t=0.6)
        self.finish_beat()

    # ================================================================ takeaway and the open question

    def b_takeaway(self):
        x = -5.3
        self.beat("takeaway")
        self.wipe(t=0.5)
        card = self.new(frame(-5.65, 5.65, -3.55, 3.55, INK, 2.6, 0.16))
        near = self.new(left_at(words(W["around_0"], 30, MUTED), x, 3.02))
        one = self.new(left_at(label(W["take_1"], 31), x, 2.0), left_at(tex(r"f'(x_0)=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)}{h}", 44), x + 2.55, 2.0))
        two = self.new(left_at(words(W["take_2"], 31), x, 0.85))
        law = left_at(parts(("f(x_0+h)=f(x_0)+", INK), (r"A\cdot h", ORANGE), ("+", INK), (r"\alpha(h)\cdot h", RED), size=44), x + 0.5, 0.05)
        rest = self.new(law[3], left_at(tex(r"\alpha(h)\to0", 42, RED), law.get_right()[0] + 0.6, 0.05))
        first = self.new(law[0], law[1], law[2])
        name = self.new(left_at(tex("A=f'(x_0)", 44, ORANGE), x + 0.5, -0.75), left_at(label(W["take_2b"], 30), x + 3.05, -0.75))
        three = self.new(left_at(words(W["take_3"], 31), x, -1.72), left_at(tex(r"f(x_0+h)\approx f(x_0)+f'(x_0)\cdot h", 44), x + 4.35, -1.72))
        four = self.new(left_at(words(W["take_4"], 31), x, -2.75))
        corner = self.new(path_mob(corners([[4.75, -2.45], [5.1, -3.05], [5.45, -2.45]]), BLUE, 6))
        self.until_phrase("Ածանցյալն աճերի")
        self.go(on(card, near, one), t=0.7)
        self.until_phrase("Վերջավոր ածանցյալի դեպքում")
        self.go(on(two, first, rest, name), t=0.7)                            # whole at once: without its RED part the line would be false
        self.until_phrase("մնացորդը ձգտում է")
        self.go(*self.swell(rest, s=1.12), t=1.0)
        self.until_phrase("կարելի է հաշվել")
        self.go(on(three), t=0.6)
        self.until_phrase("Միայն անընդհատությունը")
        self.go(on(four, corner), t=0.6)
        self.finish_beat()
        self.takeaway = (card, near, one, two, first, name, rest, three, four, corner)

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը")
        s, to = 0.68, np.array([-3.05, 0.72, 0])                              # the card stays, small, until the last frame
        self.play(*[m.animate.scale(s, about_point=np.zeros(3)).shift(to) for m in self.takeaway], run_time=1.2)
        x = 1.15
        home = self.new(left_at(fit(label(W["home"], 29), 5.75), x, 3.3))
        self.go(on(home), t=0.6)
        self.until_phrase("Իքս քառակուսին")
        law = self.new(left_at(fit(tex(r"f(x)=\begin{cases}x^2\sin\frac1x,&x\neq0\\[4pt]0,&x=0\end{cases}", 46, BLUE), 5.6), x, 1.95))
        self.go(on(law), t=0.7)
        self.until_phrase("Զրոյի մոտ")
        glass = self.new(frame(x, x + 1.9, -1.35, 0.55, INK, 2.6, 0.16), tex("?", 66).move_to([x + 0.95, -0.40, 0]))
        zero = self.new(left_at(tex("x_0=0", 38), x + 2.25, -0.40))
        self.go(on(glass, zero), t=0.7)
        self.until_phrase("Գոյություն ունի՞")
        one = self.new(lines(W["home_1"], 28, INK, 0.46).shift([x, -1.92, 0]))
        self.go(on(one), t=0.6)
        self.until_phrase("ի՞նչ ցույց կտա")
        two = self.new(left_at(fit(label(W["home_2"], 28), 5.75), x, -2.92))
        say = self.new(left_at(fit(label(W["comments"], 24, MUTED), 5.75), x, -3.50))
        credit = self.new(lines(W["credit"], 20, MUTED, 0.32).shift([-6.85, -3.22, 0]))
        self.go(on(two), *self.swell(glass, s=1.08), t=0.8)
        self.go(on(say, credit), t=0.6)
        self.finish_beat()

