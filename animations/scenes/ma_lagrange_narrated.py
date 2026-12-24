"""The moment of the average speed: Rolle's and Lagrange's theorems, for students who work along (script:
math_analysis/active_videos/lagrange/PLAN.md, version 2; narration/ma_lagrange.hy.json, 22 beats, six stops).

Two cameras and a car; the chord that slides until it touches; how many such points on the sine (stop); the theorem; x^2 (stop) and
x^3; Rolle's theorem and the gap in its proof (stop); subtract the chord (stop) and the picture straightens; a corner and a jump
(stop); what the theorem gives; a bound on the growth (stop) and the car again; takeaway; a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python, every run through tools/non_essential/with_lock.py):
    PY tools/non_essential/check_anchors.py scenes/ma_lagrange_narrated.py narration/ma_lagrange.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_lagrange.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_lagrange_narrated.py MaLagrangeNarrated
    NARRATION_DRAFT=1 MA_FROM=chord MA_TO=touch PY tools/render_check.py scenes/ma_lagrange_narrated.py MaLagrangeNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations. The whole video
is rendered on Google Cloud (cloud/README.md); about 9 min of video. The drawing layer is in ma_lagrange_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_lagrange_stage import *  # noqa: E402,F401,F403
from ma_lagrange_stage import (  # noqa: E402
    BG, BLUE, DOWN, INK, LEFT, MUTED, NOTHING, ORANGE, RED, RIGHT, UP, Digits, Drawn, LagrangeBase, Plot, Shown, VGroup, VMobject, around,
    arrow, check_at, corners, cross_at, dashes, discs, ease_in_out_sine, fit, frame, label, left_at, linear, lines, off, on, parts, smooth,
    strokes, tangent_ends, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Միջին արագության պահը",
    "km": "240 կմ", "hours": "3 ժամ", "per_hour": "կմ/ժ",
    "prove": "Կարո՞ղ ենք ապացուցել, որ խախտում եղել է",
    # the road as a graph
    "s_name": "$s$, կմ", "t_name": "$t$, ժ",
    "average": "միջին արագություն", "slope_chord": "լարի թեքությունը", "coefficient": "(անկյունային գործակիցը)",
    "instant": "ակնթարթային արագություն", "slope_tangent": "շոշափողի թեքությունը",
    "assume": ("Ենթադրում ենք՝ $s$-ն անընդհատ է", "$[0,3]$-ում և ունի ածանցյալ $(0,3)$-ում"),
    "exists": ("Գոյություն ունի՞ լարին", "զուգահեռ շոշափող"),
    "crossing": "եթե հատեր",
    # stops
    "think": "Դադար տվեք և մտածեք", "compute": "Դադար տվեք և հաշվեք", "draw": "Դադար տվեք և գծեք", "solve": "Դադար տվեք և լուծեք",
    "count_q": ("Քանի՞ կետում է շոշափողը", "զուգահեռ լարին"),
    "three_places": "$(0,3\\pi)$-ում ճիշտ երեք կետ",
    "at_least": ("Երաշխավորված է", "առնվազն մեկը"),
    # the theorem
    "lagrange": "Լագրանժի թեորեմ", "rolle": "Ռոլի թեորեմ",
    "cond_1": "1. $f$-ն անընդհատ է $[a,b]$-ում", "cond_2": ("2. $f$-ն ունի վերջավոր", "ածանցյալ $(a,b)$-ում"),
    "there_is": ("Գոյություն ունի առնվազն", "մեկ $c$,  $a<c<b$"),
    "left_side": ("շոշափողի", "թեքություն"), "right_side": ("լարի", "թեքություն"),
    "moment": ("միջին արագության", "պահը"),
    # x^2, x^3
    "any_parabola": "Ցանկացած պարաբոլ՝",
    # Rolle
    "cond_2r": "2. ունի ածանցյալ $(a,b)$-ում", "cond_3": "3. $f(a)=f(b)$",
    "then_c": "Գոյություն ունի $c$, $f'(c)=0$",
    "weierstrass": "ըստ Վայերշտրասի",
    "secant": ("հատողի", "թեքությունը"), "from_left": "ձախից", "from_right": "աջից",
    "always": ("Ամենաբարձր կետը", "միշտ ներսո՞ւմ է"), "not_always": "Ոչ միշտ",
    "flat": "հաստատուն ֆունկցիա",
    # the tilt
    "minus_chord": "հանում ենք լարի բարձրությունը",
    "which": ("Հիմա ո՞ր թեորեմը", "կարող ենք կիրառել"),
    "the_slope": ("լարի և շոշափողի", "թեքությունը՝"),
    "keeps": ("$\\varphi$-ն էլ է անընդհատ $[a,b]$-ում", "և ունի ածանցյալ $(a,b)$-ում"),
    "by_rolle": "Ռոլի թեորեմով՝",
    # break it
    "no_tangent": ("Ներսում հորիզոնական", "շոշափող չլինի"), "gave_up": ("Մեկը պահեք։", "Ո՞ր մեկից հրաժարվեցիք"),
    # use, task
    "constant": "$f$-ը հաստատուն է",
    "last": "Վերջին խնդիրը", "cont_03": "$f$-ն անընդհատ է $[0,3]$-ում", "how_large": "Ամենաշատը որքա՞ն է $f(3)$-ը",
    "if_70": "Եթե միշտ $s'(t)\\le 70$, ապա", "proved": "Ապացուցված է", "some_moment": "ինչ-որ $c$ պահի",
    # takeaway
    "sum_up": "Ամփոփում",
    "take_1": "Եթե $f$-ն անընդհատ է $[a,b]$-ում և ունի վերջավոր ածանցյալ $(a,b)$-ում,",
    "take_1b": "ապա առնվազն մեկ ներքին $c$ կետում շոշափողը զուգահեռ է լարին",
    "take_2": "Տեսանք՝ լարը սահեցնելով",
    "take_3": "Ապացուցեցինք՝ հանեցինք լարի ուղիղը և կիրառեցինք Ռոլի թեորեմը",
    "take_4": "Եթե նաև $f'(x)\\le M$ ներսում, ապա",
    "source": "Թեորեմներ 4.1-4.3՝ Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1",
    # closing
    "home": "Մի հարց տանը մտածելու համար",
    "home_q": ("Կետը մեկ պտույտ արեց և նույն տեղում է։", "Արագությունը ոչ մի պահի զրո չէ։", "Ինչո՞ւ սա չի հակասում Ռոլի թեորեմին"),
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "chord", "slide", "touch", "count_ask", "count_answer", "theorem", "middle_ask", "middle_answer", "cube", "rolle_ask",
         "rolle_answer", "tilt_ask", "tilt", "tilt_why", "break_ask", "break_answer", "use", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "chord", "count_ask", "theorem", "middle_ask", "rolle_ask", "tilt_ask", "break_ask", "use", "task_ask", "takeaway",
            "closing"]                                    # they start from an empty screen

# ---------------------------------------------------------------- the curves (numbers: math_analysis/active_videos/lagrange/check_numbers.py)
R3 = np.sqrt(3.0)
C_ROAD = 3 - R3


def road(t):
    return 152 * t - 36 * t**2 + 4 * t**3


def road_d(t):
    return 152 - 72 * t + 12 * t**2


def road_gap(t):
    return road(t) - 80 * t


def road_other(t1):
    """The second place where the line through (t1, road(t1)) with the slope 80 meets the road."""
    b, c = t1 - 9, t1**2 - 9 * t1 + 18
    return (-b - np.sqrt(max(0.0, b * b - 4 * c))) / 2


def hill(x):
    return x * (3 - x) * (6 - x) / 6


def hill_d(x):
    return (18 - 18 * x + 3 * x**2) / 6


assert abs(road(3) - 240) < 1e-9 and abs(road_gap(C_ROAD) - 24 * R3) < 1e-9 and abs(hill_d(C_ROAD)) < 1e-9

COL = 2.40                                                 # left edge of the right column
WIDE = 4.35                                                # its width


def mix(a, b, u):
    return a + (b - a) * u


def col(mob, y, dx=0.0):
    """Into the right column, its left edge on the edge of the column."""
    fit(mob, WIDE - dx)
    return left_at(mob, COL + dx, y)


def chevrons(p, d, size=0.13):
    """The sign for 'parallel' on a line at p with the direction d (screen)."""
    p, d = np.asarray(p, float), np.asarray(d, float) / np.linalg.norm(d)
    side = np.array([-d[1], d[0]])
    m = VMobject(stroke_color=INK, stroke_width=4)
    m.points = np.vstack([corners([q - size * d + 0.8 * size * side, q, q - size * d - 0.8 * size * side]) for q in (p, p + 0.13 * d)])
    return m


class MaLagrangeNarrated(LagrangeBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_lagrange"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ================================================================ two cameras

    def b_hook(self):
        y, far = 0.05, 5.0
        title = self.new(label(W["title"], 36).move_to([0, 3.35, 0]))
        road_ = VMobject(stroke_color=MUTED, stroke_width=3)
        road_.points = strokes([[-far - 0.9, y + 0.30], [-far - 0.9, y - 0.30]], [[far + 0.9, y + 0.30], [far + 0.9, y - 0.30]])
        middle = VMobject(stroke_color=MUTED, stroke_width=2, stroke_opacity=0.6)
        middle.points = dashes([-far - 0.8, y], [far + 0.8, y], 0.25, 0.22)
        cams = self.new(*[self.camera_sign(x, y + 0.30, s) for x, s in ((-far, 1), (far, -1))])
        ground = self.new(road_, middle)
        for m in (title, ground):                                            # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            self.add(m)
        self.beat("hook")
        self.until_phrase("երկու տեսախցիկ")
        self.go(on(cams), t=0.7)
        self.until_phrase("երկու հարյուր քառասուն")
        span = VMobject(stroke_color=INK, stroke_width=2.6)
        span.points = np.vstack([arrow([0, y - 0.75], [far, y - 0.75]), arrow([0, y - 0.75], [-far, y - 0.75])])
        length = self.new(span, label(W["km"], 30).move_to([0, y - 1.17, 0]))
        self.go(on(length), t=0.7)

        car = Drawn(lambda s, v: s["dot"].put(mix(-far, far, v.go), y, 0.14, BLUE, v.a, glow=0.5), dots=("dot",), go=0.0)
        clock = self.clock_face(0.0, 1.95, 0.62)
        hours = self.new(left_at(label(W["hours"], 30), 0.95, 1.95))
        self.until_phrase("Մեքենան այս ճանապարհն")
        self.go(on(car, clock), t=0.4)
        self.run_to("Թույլատրված է", {car.k.go: 1.0, clock.k.h: 3.0}, {hours.op: win(1.0, 0.75, 1.0)}, rate=ease_in_out_sine, least=1.8)

        sign_ring = VMobject(stroke_color=INK, stroke_width=6)
        sign_ring.points = discs(-3.0, 1.75, 0.52)
        sign = self.new(sign_ring, tex(r"\mathbf{70}", 44).move_to([-3.0, 1.75, 0]), label(W["per_hour"], 24).move_to([-3.0, 1.00, 0]))
        self.until_phrase("Թույլատրված է")
        self.go(on(sign), t=0.6)
        self.until_phrase("ոչ ոք չի չափել")
        cover = VMobject(stroke_color=MUTED, stroke_width=2.5, fill_color=BG, fill_opacity=1)
        cover.points = frame(-far + 0.45, far - 0.45, y - 0.42, y + 0.42).points
        unseen = self.new(cover, tex("?", 54).move_to([0, y, 0]))
        self.allow_overlap(ground)                                            # covered by the strip
        self.go(on(unseen), t=0.7)
        self.until_phrase("Կարո՞ղ ենք ապացուցել")
        question = self.new(label(W["prove"], 34).move_to([0, -2.55, 0]))
        self.go(on(question), t=0.6)
        self.finish_beat()

    def camera_sign(self, x, y, s):
        """A camera on a pole; s: the side it looks to."""
        pole = VMobject(stroke_color=INK, stroke_width=4)
        pole.points = strokes([[x, y]], [[x, y + 0.85]])
        body = frame(x - 0.24, x + 0.24, y + 0.85, y + 1.15, INK, 3, 0.05, fill=0.0)
        lens = VMobject(stroke_width=0, fill_color=INK, fill_opacity=1)
        lens.points = corners([[x + s * 0.24, y + 0.94], [x + s * 0.40, y + 0.86], [x + s * 0.40, y + 1.14], [x + s * 0.24, y + 1.06], [x + s * 0.24, y + 0.94]])
        return VGroup(pole, body, lens)

    def clock_face(self, x, y, r):
        t = np.arange(12) * np.pi / 6
        rim = np.stack([np.sin(t), np.cos(t)], 1)

        def draw(s, v):
            s["face"].put(np.vstack([discs(x, y, r), strokes([x, y] + 0.84 * r * rim, [x, y] + 0.94 * r * rim)]), stroke=(INK, 3, v.a))
            for name, turn, long, w in (("minute", v.h, 0.74, 3), ("hour", v.h / 12, 0.50, 5.5)):
                a = 2 * np.pi * turn
                s[name].put(strokes([[x, y]], [[x + long * r * np.sin(a), y + long * r * np.cos(a)]]), stroke=(INK, w, v.a))
        return Drawn(draw, shapes=("face", "minute", "hour"), h=0.0)

    # ================================================================ the road as a graph

    def road_plot(self, letters=False):
        """The plot of the road: axes, graph, chord, the ends, the line that slides (knob t1: its left meeting point)."""
        self.pl = pl = Plot((-5.25, 1.05, -2.75, 3.05), (0, 3), (0, 290))
        xt = ((0, "a"), (3, "b")) if letters else ((0, "0", -0.18), 1, 2, 3)
        self.axes_ = pl.axes(xt, () if letters else (80, 160, 240), (None, None) if letters else (words(W["t_name"], 24, MUTED), words(W["s_name"], 24, MUTED)))
        self.curve = pl.graph(lambda t, v: road(t), 0, 3)
        self.chord_ = pl.seg(lambda v: ((0, 0), (3, 240)))
        self.ends = pl.bead(lambda v: ([0, 3], [0, 240]))
        self.line = pl.seg(self.line_ends, t1=0.0, long=0.0, short=0.0)
        k = self.line.k

        def lit(s, v):
            a, b = k.t1.get_value(), road_other(k.t1.get_value())
            t = np.linspace(a, b, 60)
            s["line"].put(corners(pl.at(t, road(t))) if b - a > 1e-3 else NOTHING, BLUE, 6.5, v.a, glow=1.3)
        self.between = Drawn(lit, glows=("line",))
        self.rings = pl.bead(lambda v: ([k.t1.get_value(), road_other(k.t1.get_value())],
                                        [road(k.t1.get_value()), road(road_other(k.t1.get_value()))]), INK, 0.10, hollow=True)
        self.c_dot = pl.spot(lambda v: (C_ROAD, road(C_ROAD)))
        self.guide = self.drop_line(pl, C_ROAD, road(C_ROAD), 0)
        self.c_name = self.new(tex("c", 34).move_to([float(pl.X(C_ROAD)), float(pl.Y(0)) - 0.36, 0]))
        return pl

    def line_ends(self, v):
        h = road_gap(v.t1)
        a = mix(-0.14 * v.long, C_ROAD - 0.62, v.short)
        b = mix(3 + 0.14 * v.long, C_ROAD + 0.62, v.short)
        return (a, 80 * a + h), (b, 80 * b + h)

    def drop_line(self, pl, x, y0, y1, color=MUTED):
        """A dashed vertical guide."""
        m = VMobject(stroke_color=color, stroke_width=2.4, stroke_opacity=0.9)
        m.points = dashes(pl.at(x, y0), pl.at(x, y1), 0.08, 0.08)
        return self.below(m)

    def b_chord(self):
        self.clear_all()
        pl = self.road_plot()
        ghosts = [pl.graph(f, 0, 3, MUTED, 3.5, 0.0) for f in (lambda t, v: 80 * t - road_gap(3 - t), lambda t, v: 80 * t + 14 * np.sin(2 * np.pi * t / 3))]
        moving = pl.seg(lambda v: tangent_ends(v.t, road(v.t), road_d(v.t), 0.95, pl), INK, 3.2, 0.2, t=0.12)
        self.layers(self.axes_, *ghosts, self.chord_, self.curve, moving, self.ends)
        self.beat("chord")
        self.go(on(self.axes_), {self.ends.op: win(1.0, 0.5, 1.0)}, t=1.0)
        self.until_phrase("գուցե այսպիսին է")
        self.go({ghosts[0].op: 0.8}, t=0.35)
        self.go({ghosts[0].op: 0.0, ghosts[1].op: 0.8}, t=0.4)
        self.curve.k.u.set_value(0.0)
        self.go({ghosts[1].op: 0.0, self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, t=1.3)
        self.until_phrase("կոչվում է լար")
        self.chord_.k.u.set_value(0.0)
        self.go({self.chord_.op: win(1.0, 0.0, 0.1), self.chord_.k.u: 1.0}, t=1.0)

        self.until_phrase("երկու հարյուր քառասուն բաժանած")
        up = VMobject(stroke_color=INK, stroke_width=3)
        up.points = dashes(pl.at(3, 0), pl.at(3, 240), 0.10, 0.08)
        base = VMobject(stroke_color=INK, stroke_width=3)
        base.points = dashes(pl.at(0, 0), pl.at(3, 0), 0.10, 0.08)
        rise = self.new(up, left_at(tex("240", 34), pl.x1 + 0.14, float(pl.Y(105))))
        run = self.new(base, tex("3", 34).move_to([float(pl.X(2.25)), float(pl.Y(0)) + 0.30, 0]))
        quotient = self.new(col(parts((r"\frac{240}{3}", INK), ("= 80", ORANGE), size=44), 1.72))
        head = self.new(col(words(W["slope_chord"], 26), 3.05))
        note = self.new(col(words(W["coefficient"], 22, MUTED), 2.66))
        self.go(on(rise, run), {quotient.op: win(1.0, 0.4, 1.0)}, on(head, note), t=0.9)
        self.until_phrase("միջին արագությունն է")
        avg = self.new(left_at(words(W["average"], 26), COL, 0.90), left_at(label(W["per_hour"], 24), quotient.get_right()[0] + 0.15, 1.70))
        self.go(on(avg), t=0.6)
        self.until_phrase("ակնթարթային արագությունն")
        inst = self.new(col(words(W["instant"], 26), -0.05))
        self.go(on(inst), off(rise, run), t=0.6)
        self.until_phrase("շոշափողի թեքությունը")
        deriv = self.new(col(words("$s'(t)$՝ " + W["slope_tangent"], 25), -0.55))
        self.go(on(moving, deriv), t=0.4)
        assume = self.new(col(lines(W["assume"], 22, MUTED), -1.45))
        self.run_to("Գոյություն ունի՞", {moving.k.t: 2.88}, side=[("Ենթադրենք՝ այն", on(assume), 0.6)], rate=ease_in_out_sine)
        self.until_phrase("լարին զուգահեռ շոշափող")
        ask = self.new(col(lines(W["exists"], 28), -2.70))
        self.go(off(moving), on(ask), {self.chord_.k.lit: 1.2}, t=0.6)
        self.go({self.chord_.k.lit: 0.0}, t=0.6)
        self.finish_beat()

    def b_slide(self):
        pl, k = self.pl, self.line.k
        tag = Shown(tex("k=80", 34, ORANGE), place=lambda: (float(pl.X(3)) + 0.95, float(pl.Y(80 * 3 + road_gap(k.t1.get_value()))) + 0.06))
        self.beat("slide")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.axes_, self.curve, self.chord_, self.ends)}, {pl.shift: win(2.0, 0.15, 1.0)}, t=1.3)
        self.layers(self.between, self.line, self.rings, self.c_dot)
        self.until_phrase("Երկարացնենք լարը")
        self.line.op.set_value(1.0)
        self.go({k.long: 1.0, self.chord_.op: 0.32}, on(tag), t=0.8)
        self.until_phrase("սահեցնենք վեր")
        self.run_to("մնաց մեկը", {k.t1: C_ROAD}, rate=lambda u: smooth_start(u),
                    side=[("հատում է երկու կետում", on(self.rings), 0.5), ("Էլ ավելի մոտ", on(self.between), 0.8)])
        self.go(on(self.c_dot), off(self.rings, self.between), self.ripple(pl.at(C_ROAD, road(C_ROAD)), size=0.9), t=0.7)
        self.tag = tag
        self.finish_beat(hold=2.0)

    def b_touch(self):
        pl, k = self.pl, self.line.k
        self.beat("touch")
        self.go({pl.shift: 0.0}, t=0.9)
        # the inset: what a crossing would look like
        small = Plot((3.35, 6.25, 1.00, 3.10), (-1, 1), (0, 0.85))
        f = lambda x: 0.45 + 0.34 * x - 0.14 * x**2  # noqa: E731
        box = frame(3.05, 6.55, 0.80, 3.30, MUTED, 2.2)
        bump = VMobject(stroke_color=BLUE, stroke_width=4.5)
        x = np.linspace(-1, 1, 60)
        bump.points = corners(small.at(x, f(x)))
        g = lambda x: f(0.0) + 0.06 * x  # noqa: E731
        cut = VMobject(stroke_color=ORANGE, stroke_width=4)
        cut.points = strokes([small.at(-1, g(-1))], [small.at(1, g(1))])
        inset = self.new(box, bump, cut)
        over = np.linspace(0, 1.0, 40)
        above = Drawn(lambda s, v: s["line"].put(corners(small.at(over, f(over))), BLUE, 6, v.a, glow=1.4), glows=("line",))
        go_up = VMobject(stroke_color=ORANGE, stroke_width=4)
        go_up.points = arrow(small.at(-0.55, 0.50), small.at(-0.55, 0.76))
        lift = self.new(go_up)
        self.until_phrase("Եթե այստեղ ուղիղը հատեր")
        self.go(on(inset), t=0.6)
        self.until_phrase("դեռ ուղղից վեր")
        self.go(on(above), t=0.5)
        self.until_phrase("էլի կսահեցնեինք")
        self.go(on(lift), t=0.5)
        self.until_phrase("ոչինչ չմնաց")
        h = road_gap(C_ROAD)

        def empty(s, v):
            poly = pl.at([0, 3, 3, 0, 0], [h, 240 + h, 290, 290, h])
            s["area"].put(corners(poly), fill=(MUTED, 0.17 * v.a))
        free = Drawn(empty, shapes=("area",))
        self.mobjects.insert(0, free)                                         # under the axes and their names
        no = self.new(cross_at(6.10, 1.25, 0.20))
        self.go(on(free, no), t=0.6)
        self.until_phrase("ուղիղը շոշափում է")
        self.go({k.short: 1.0, self.chord_.op: 1.0}, off(free, self.tag, inset, above, lift, no), t=1.0)
        d = pl.at(1, 80) - pl.at(0, 0)
        marks = self.new(chevrons(pl.at(C_ROAD + 0.42, 80 * (C_ROAD + 0.42) + h), d), chevrons(pl.at(1.85, 80 * 1.85), d))
        self.go(on(marks), t=0.5)
        self.until_phrase("այդ պահին արագությունը")
        dial = self.dial(4.55, 0.35, 1.55)
        value = self.new(col(tex("s'(c)=80", 46), -1.75, dx=1.1), left_at(label(W["per_hour"], 24), 5.55, -1.80))
        self.go(on(self.guide, self.c_name), {dial.op: win(1.0, 0.0, 0.4), dial.k.v: win(80.0, 0.35, 1.0)}, t=1.3)
        self.until_phrase("ճիշտ ութսուն")
        value[1].next_to(value[0], RIGHT, buff=0.18)
        self.go(on(value), {self.c_dot.k.big: 1.0}, t=0.5)
        self.go({self.c_dot.k.big: 0.0}, t=0.5)
        self.finish_beat()

    def dial(self, x, y, r):
        """A speedometer from 0 to 160 km/h; the knob v is the speed."""
        def turn(v):
            return np.radians(205 - 230 * np.asarray(v, float) / 160)
        arc = turn(np.linspace(0, 160, 90))
        rim = np.stack([np.cos(arc), np.sin(arc)], 1)
        tk = turn(np.arange(0, 161, 20))
        t2 = np.stack([np.cos(tk), np.sin(tk)], 1)
        nums = {v: tex(str(v), 30, INK if v == 80 else MUTED).move_to([x + 0.68 * r * np.cos(turn(v)), y + 0.68 * r * np.sin(turn(v)), 0]) for v in (0, 40, 80, 120, 160)}
        face = self.new(*nums.values())

        def draw(s, v):
            s["rim"].put(np.vstack([corners([x, y] + r * rim), strokes([x, y] + 0.86 * r * t2, [x, y] + r * t2)]), stroke=(MUTED, 3.5, v.a))
            a = turn(v.v)
            d = np.array([np.cos(a), np.sin(a)])
            s["needle"].put(strokes([[x, y] - 0.12 * r * d], [[x, y] + 0.50 * r * d]), ORANGE, 6, v.a, glow=0.6)
            s["pin"].put(discs(x, y, 0.09), fill=(INK, v.a))
        out = Drawn(draw, shapes=("rim", "pin"), glows=("needle",), v=152.0)
        out.add(face)
        follow = out.draw_

        def both(s, v):
            follow(s, v)
            face.op.set_value(v.a)
            face.follow()
        out.draw_ = both
        return out

    # ================================================================ how many

    def b_count_ask(self):
        self.clear_all()
        end = 3 * np.pi
        self.pl = pl = Plot((-5.75, 1.15, -1.25, 1.95), (0, end), (-1, 1))
        self.axes_ = pl.axes(((0, "0", -0.2), (np.pi, r"\pi", -0.16), (2 * np.pi, r"2\pi", 0.20), (end, r"3\pi")), ((1, "1"), (-1, "-1")), (None, None))
        self.curve = pl.graph(lambda x, v: np.sin(x), 0, end)
        self.chord_ = pl.seg(lambda v: ((0, 0), (end, 0)))
        self.ends = pl.bead(lambda v: ([0, end], [0, 0]))
        self.line = pl.seg(lambda v: ((-0.35, v.h), (end + 0.35, v.h)), h=0.0)
        self.tops = [pl.spot(lambda v, q=q: (q, float(np.sin(q)))) for q in (np.pi / 2, 3 * np.pi / 2, 5 * np.pi / 2)]
        self.bits = [pl.seg(lambda v, q=q: ((q - 0.85, np.sin(q)), (q + 0.85, np.sin(q)))) for q in (np.pi / 2, 3 * np.pi / 2, 5 * np.pi / 2)]
        self.layers(self.axes_, self.chord_, self.curve, self.line, *self.bits, self.ends, *self.tops)
        self.beat("count_ask")
        self.until_phrase("քանի՞ այդպիսի կետ")
        self.go(on(self.axes_), t=0.8)
        self.until_phrase("Վերցնենք սինուսը")
        self.curve.k.u.set_value(0.0)
        name = self.new(left_at(tex(r"f(x)=\sin x", 38, BLUE), -5.3, 3.05))
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, on(name), {self.ends.op: win(1.0, 0.8, 1.0)}, t=1.6)
        self.until_phrase("Լարը հորիզոնական է")
        self.chord_.k.u.set_value(0.0)
        flat = self.new(left_at(tex("k=0", 38, ORANGE), -2.1, 3.05))
        self.go({self.chord_.op: win(1.0, 0.0, 0.1), self.chord_.k.u: 1.0}, on(flat), t=0.8)
        self.until_phrase("Քանի՞ կետում")
        self.question = self.new(col(lines(W["count_q"], 28), 2.75))
        self.options = [self.new(frame(COL, COL + 1.5, y - 0.38, y + 0.38, MUTED, 2.4), tex(str(i + 1), 44).move_to([COL + 0.75, y, 0]))
                        for i, y in enumerate((1.35, 0.35, -0.65))]
        self.go(on(self.question), t=0.6)
        for i, word in enumerate(("մեկ, երկու", "երկու, թե՞", "երեք։")):
            pause = self.due(word) - self.renderer.time
            if pause > 0.05:
                self.wait(pause)
            self.go(on(self.options[i]), t=0.35)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 6.0)

    def b_count_answer(self):
        k = self.line.k
        self.beat("count_answer")
        ok = self.new(check_at(COL + 1.95, -0.65, 52), around(self.options[2], 0.0, color=INK, width=4.5))
        self.go(on(ok), t=0.5)
        self.until_phrase("Սահեցնենք լարը վեր")
        self.run_to("երկու գագաթը", {self.line.op: win(1.0, 0.0, 0.12), self.chord_.op: win(0.32, 0.0, 0.2), k.h: 1.0}, rate=ease_in_out_sine)
        self.go(on(self.tops[0], self.tops[2]), self.ripple(self.pl.at(np.pi / 2, 1)), self.ripple(self.pl.at(5 * np.pi / 2, 1)), t=0.7)
        self.bits[0].op.set_value(1.0)
        self.bits[2].op.set_value(1.0)
        self.until_phrase("ստացավ երկու")
        no = self.new(cross_at(COL + 1.95, 0.35, 0.18))
        self.go(on(no), t=0.5)
        self.until_phrase("սահեցնել նաև ներքև")
        self.run_to("մեկ կետում", {k.h: -1.0}, rate=ease_in_out_sine)
        self.bits[1].op.set_value(1.0)
        self.go(on(self.tops[1]), off(self.line), self.ripple(self.pl.at(3 * np.pi / 2, -1)), t=0.7)
        self.until_phrase("մեկը երաշխավորված է")
        pl = self.pl
        marks = []
        for q, s, side in ((np.pi / 2, r"\frac{\pi}{2}", -1), (3 * np.pi / 2, r"\frac{3\pi}{2}", 1), (5 * np.pi / 2, r"\frac{5\pi}{2}", -1)):
            m = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
            m.points = dashes(pl.at(q, np.sin(q)), pl.at(q, 0), 0.08, 0.08)
            marks += [m, tex(s, 32).move_to([float(pl.X(q)), float(pl.Y(0)) + side * 0.48, 0])]
        places = self.below(*marks)
        why = self.new(col(tex(r"\cos c=0", 42), 1.55), col(words(W["three_places"], 25), 0.85))
        least = self.new(col(lines(W["at_least"], 30), -0.55))
        self.go(off(self.question, *self.options, ok, no), on(places), {why.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("կարող են լինել")
        self.go(on(least), t=0.6)
        self.finish_beat()

    # ================================================================ the theorem

    def conditions(self):
        """The two conditions, always at the same place."""
        return (self.new(col(words(W["cond_1"], 25), 2.35)), self.new(col(lines(W["cond_2"], 25), 1.55)))

    def b_theorem(self):
        self.clear_all()
        pl = self.road_plot(letters=True)
        moving = pl.seg(lambda v: tangent_ends(v.t, road(v.t), road_d(v.t), 0.95, pl), INK, 3.2, 0.2, t=0.15)
        h = road_gap(C_ROAD)
        self.line.k.t1.set_value(C_ROAD)
        self.line.k.short.set_value(1.0)
        self.layers(self.guide, self.axes_, self.chord_, self.curve, moving, self.line, self.ends, self.c_dot)
        self.beat("theorem")
        head = self.new(col(words(W["lagrange"], 32), 3.15))
        self.go(on(self.axes_, self.curve, self.ends, self.chord_, head), t=0.9)
        one, two = self.conditions()
        self.until_phrase("անընդհատ է")
        self.go(on(one), {self.curve.k.lit: 0.9}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, t=0.6)
        self.until_phrase("ունի վերջավոր ածանցյալ")
        self.go(on(two, moving), t=0.5)
        self.run_to("առնվազն մեկ", {moving.k.t: 2.85}, rate=ease_in_out_sine)
        there = self.new(col(lines(W["there_is"], 25), 0.20))
        self.go(off(moving), on(there, self.c_dot, self.guide, self.c_name), self.ripple(pl.at(C_ROAD, road(C_ROAD))), t=0.7)
        self.until_phrase("ածանցյալը հավասար է")
        formula = parts(("f'(c)", INK), ("=", INK), (r"\frac{f(b)-f(a)}{b-a}", ORANGE), size=42)
        col(formula, -1.20)
        left = lines(W["left_side"], 21, MUTED, 0.30)
        right = lines(W["right_side"], 21, MUTED, 0.30)
        left_at(left, COL, -2.15)
        right.move_to([formula[2].get_center()[0], -2.15, 0])
        self.go(on(self.line), {self.chord_.k.lit: 0.9}, t=0.5)
        self.go(on(f1 := self.new(formula)), {self.chord_.k.lit: 0.0}, t=0.6)
        self.until_phrase("լարի թեքությանը")
        self.go(on(self.new(left, right)), t=0.6)
        self.until_phrase("Մեր ճանապարհի")
        ours = lines(W["moment"], 24)
        left_at(ours, float(pl.X(1.52)), float(pl.Y(52)))
        extra = left_at(tex(r"a=0,\ b=3", 32), float(pl.X(1.52)), float(pl.Y(17)))
        self.go(on(self.new(ours)), {self.c_dot.k.big: 1.0}, t=0.6)
        self.go(on(self.new(extra)), {self.c_dot.k.big: 0.0}, t=0.6)
        self.finish_beat()

    # ================================================================ x^2 and x^3

    def b_middle_ask(self):
        self.clear_all()
        self.pl = pl = Plot((-5.25, 0.85, -2.75, 2.95), (0, 5), (0, 25))
        self.axes_ = pl.axes((1, 5), (1, 25), ("x", None))
        self.curve = pl.graph(lambda x, v: x**2, 1, 5)
        self.a, self.b = (Drawn(lambda s, v: None, at=v) for v in (1.0, 5.0))        # two bare trackers for the ends of the chord
        a, b = self.a.k.at, self.b.k.at
        self.ab = (a, b)
        self.chord_ = pl.seg(lambda v: ((a.get_value(), a.get_value() ** 2), (b.get_value(), b.get_value() ** 2)))
        self.ends = pl.bead(lambda v: ([a.get_value(), b.get_value()], [a.get_value() ** 2, b.get_value() ** 2]))
        self.line = pl.seg(self.parabola_line, x1=1.0, short=0.0)
        k = self.line.k
        self.rings = pl.bead(lambda v: ([k.x1.get_value(), 6 - k.x1.get_value()], [k.x1.get_value() ** 2, (6 - k.x1.get_value()) ** 2]), INK, 0.10, hollow=True)
        self.c_dot = pl.spot(lambda v: ((a.get_value() + b.get_value()) / 2, ((a.get_value() + b.get_value()) / 2) ** 2))
        self.layers(self.axes_, self.chord_, self.curve, self.line, self.rings, self.ends, self.c_dot)
        self.beat("middle_ask")
        self.go(on(self.axes_), t=0.8)
        self.until_phrase("իքս քառակուսի")
        self.curve.k.u.set_value(0.0)
        self.f_name = self.new(col(tex(r"f(x)=x^2,\quad 1\le x\le 5", 38, BLUE), 2.75))
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, on(self.f_name), {self.ends.op: win(1.0, 0.75, 1.0)}, t=1.3)
        self.until_phrase("լարի թեքությունը")
        self.chord_.k.u.set_value(0.0)
        self.k_ask = self.new(col(parts(("k", ORANGE), ("=", INK), ("\\ ?", INK), size=46), 0.85))
        self.go({self.chord_.op: win(1.0, 0.0, 0.1), self.chord_.k.u: 1.0}, on(self.k_ask), t=0.8)
        self.until_phrase("ցե կետը")
        self.c_ask = self.new(col(parts(("c", INK), ("=", INK), ("\\ ?", INK), size=46), -0.20))
        self.d_name = self.new(col(tex("f'(x)=2x", 38), 1.95))
        self.go(on(self.c_ask, self.d_name), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8.0)

    def parabola_line(self, v):
        q = v.x1**2 - 6 * v.x1
        a, b = mix(0.86, 2.15, v.short), mix(5.10, 3.85, v.short)
        return (a, 6 * a + q), (b, 6 * b + q)

    def b_middle_answer(self):
        pl, k = self.pl, self.line.k
        self.beat("middle_answer")
        six = self.new(col(parts(("k", ORANGE), ("=", INK), ("6", ORANGE), size=46), 0.85))
        self.go({self.k_ask.op: win(0.0, 0.0, 0.4), six.op: win(1.0, 0.4, 1.0)}, t=0.6)
        self.until_phrase("քսանչորսով")
        up, base = (VMobject(stroke_color=INK, stroke_width=3) for _ in range(2))
        up.points, base.points = dashes(pl.at(5, 1), pl.at(5, 25), 0.10, 0.08), dashes(pl.at(1, 1), pl.at(5, 1), 0.10, 0.08)
        rise = self.new(up, left_at(tex("24", 36), pl.x1 + 0.14, float(pl.Y(13))))
        self.go(on(rise), t=0.5)
        self.until_phrase("չորս է։")
        run = self.new(base, tex("4", 36).move_to([float(pl.X(3)), float(pl.Y(1)) + 0.28, 0]))
        frac = self.new(col(parts(("k", ORANGE), (r"=\frac{25-1}{5-1}=\frac{24}{4}=", INK), ("6", ORANGE), size=40), 0.90))
        self.go(on(run), {six.op: win(0.0, 0.2, 0.5), frac.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("Ով ստացավ քսանչորս")
        wrong = self.new(tex("k=24", 38, MUTED).move_to([4.1, -1.35, 0]), cross_at(5.15, -1.35))
        self.go(on(wrong), {frac.op: 0.35}, t=0.5)
        self.until_phrase("Ցե կետը երեքն է")
        three = self.new(col(parts(("c", INK), ("=", INK), ("3", INK), size=46), -0.20))
        self.go({self.c_ask.op: win(0.0, 0.0, 0.4), three.op: win(1.0, 0.4, 1.0), frac.op: 1.0}, off(wrong, rise, run), t=0.6)
        self.until_phrase("երկու ցեն պետք է")
        eq = self.new(col(parts((r"f'(c)=2c", INK), ("=", INK), ("6", ORANGE), size=40), -1.00))
        self.guide = self.drop_line(pl, 3, 9, 0)
        self.c_name = self.new(tex("3", 34).move_to([float(pl.X(3)), float(pl.Y(0)) - 0.36, 0]))
        self.run_to("Եվ նայեք", {self.line.op: win(1.0, 0.0, 0.15), k.x1: 3.0, self.chord_.op: win(0.35, 0.0, 0.2)}, {eq.op: win(1.0, 0.0, 0.25), self.rings.op: win(1.0, 0.05, 0.2)}, rate=smooth_start,
                    least=2.0)
        self.go(on(self.c_dot, self.guide, self.c_name), off(self.rings), {k.short: 1.0, self.chord_.op: 1.0}, self.ripple(pl.at(3, 9)), t=0.8)
        self.until_phrase("ճիշտ մեջտեղում է")
        low = float(pl.Y(0)) - 0.78
        both = VMobject(stroke_color=INK, stroke_width=3)
        both.points = np.vstack([arrow([float(pl.X(3)), low], [float(pl.X(x)), low]) for x in (1, 5)])
        self.halves = self.new(both, *[tex("2", 32).move_to([float(pl.X(x)), low + 0.24, 0]) for x in (2, 4)])
        self.go(on(self.halves), t=0.6)
        self.kept = [frac, three, eq]
        self.finish_beat()

    def b_cube(self):
        pl, (a, b) = self.pl, self.ab
        self.beat("cube")
        bare = pl.axes((), (), ("x", None))
        bare.op.set_value(1.0)
        bare.follow()
        self.mobjects.insert(0, bare)
        self.go(off(self.halves, self.f_name, self.d_name, *self.kept, self.line, self.guide, self.c_name, self.axes_), t=0.5)
        touch = pl.seg(lambda v: tangent_ends((a.get_value() + b.get_value()) / 2, ((a.get_value() + b.get_value()) / 2) ** 2, a.get_value() + b.get_value(), 0.95, pl))
        self.add(touch)
        self.remove(self.c_dot)
        self.add(self.c_dot)
        self.until_phrase("Պարաբոլի համար՝ ոչ")
        first = self.new(col(words(W["any_parabola"], 27), 3.00), col(tex(r"f(x)=px^2+qx+r", 38, BLUE), 2.38))
        middle = parts(("p(a+b)+q", ORANGE), ("=", INK), ("2pc+q", INK), size=38)
        col(middle, 1.45)
        tags = self.new(left_at(words(W["slope_chord"], 21, MUTED), COL, 0.96), tex("f'(c)", 30, MUTED).move_to([middle[2].get_center()[0], 0.98, 0]))
        result = self.new(col(tex(r"c=\frac{a+b}{2}", 42), -0.05))
        m2 = self.new(middle)
        names = [Shown(tex(s, 32), place=lambda t=t, dy=dy: (float(pl.X(t())), float(pl.Y(0)) - dy)) for s, t, dy in
                 (("a", a.get_value, 0.38), ("b", b.get_value, 0.38), ("c", lambda: (a.get_value() + b.get_value()) / 2, 0.38))]
        drops = Drawn(lambda s, v: s["d"].put(np.vstack([dashes(pl.at(x, x * x), pl.at(x, 0), 0.08, 0.08) for x in (a.get_value(), (a.get_value() + b.get_value()) / 2, b.get_value())]),
                                              stroke=(MUTED, 2.4, 0.9 * v.a)), shapes=("d",))
        self.mobjects.insert(1, drops)
        self.go(on(first, touch, drops, *names), t=0.4)
        self.go({a: 1.0, b: 3.8}, on(m2, tags), t=1.2)
        self.go({a: 1.8, b: 5.0}, on(result), t=1.2)
        self.until_phrase("վերցնենք իքս խորանարդը")
        self.clear_all(t=0.4)
        self.cube_plot()
        pl = self.pl
        self.curve.k.u.set_value(0.0)
        name = self.new(col(tex(r"f(x)=x^3,\quad 0\le x\le 3", 38, BLUE), 2.75))
        self.go(on(self.axes_, name), {self.curve.op: win(1.0, 0.3, 0.4), self.curve.k.u: win(1.0, 0.3, 1.0), self.ends.op: win(1.0, 0.8, 1.0)}, t=1.2)
        self.until_phrase("Լարի թեքությունն ինն է")
        self.chord_.k.u.set_value(0.0)
        nine = self.new(col(parts((r"k=\frac{27-0}{3-0}=", INK), ("9", ORANGE), size=40), 1.75))
        self.go({self.chord_.op: win(1.0, 0.0, 0.1), self.chord_.k.u: 1.0}, on(nine), t=0.8)
        self.until_phrase("երեք իքս քառակուսի")
        deriv = self.new(col(tex("f'(x)=3x^2", 38), 0.80))
        self.go(on(deriv), t=0.5)
        self.run_to("արմատ երեքում", {self.line.op: win(1.0, 0.0, 0.15), self.line.k.x1: R3, self.chord_.op: win(0.35, 0.0, 0.2), self.rings.op: win(1.0, 0.05, 0.25)}, rate=smooth_start, least=1.4)
        eq = self.new(col(tex(r"3c^2=9,\quad c>0", 38), -0.05))
        root = self.new(col(tex(r"c=\sqrt3\approx 1{,}73", 42), -0.85))
        self.go(on(self.c_dot, self.guide, self.c_name, eq), off(self.rings), {self.line.k.short: 1.0, self.chord_.op: 1.0}, self.ripple(pl.at(R3, R3**3)), t=0.8)
        self.go(on(root), t=0.4)
        self.until_phrase("միջնակետից աջ")
        ax = float(pl.Y(0))
        tick = VMobject(stroke_color=INK, stroke_width=3.5)
        tick.points = strokes([[float(pl.X(1.5)), ax - 0.11]], [[float(pl.X(1.5)), ax + 0.11]])
        half = self.new(tick, tex("1{,}5", 30).move_to([float(pl.X(1.5)) - 0.12, ax - 0.36, 0]))
        self.go(on(half), t=0.5)
        self.finish_beat()

    def cube_plot(self, letters=False):
        """x^3 on [0, 3]; the knob `down` of the graph lowers everything by the height of the chord (0 to 1)."""
        self.pl = pl = Plot((-5.15, 0.85, -3.05, 3.05), (0, 3), (-12, 28))
        ticks = ((0, "a", -0.2), (3, "b", 0.2)) if letters else ((0, "0", -0.2), (1, "1", 0.2), (2, "2", 0.2), (3, "3", 0.2))
        self.axes_ = pl.axes(ticks, () if letters else ((-10, "-10"), (10, "10"), (20, "20")), ("x", None), over=0.55)
        self.curve = pl.graph(lambda x, v: x**3 - 9 * v.down * x, 0, 3, down=0.0)
        down = self.curve.k.down
        self.down = down
        self.chord_ = pl.seg(lambda v: ((0, 0), (3, 27 * (1 - down.get_value()))))
        self.ends = pl.bead(lambda v: ([0, 3], [0, 27 * (1 - down.get_value())]))

        def ends_of(v):
            q = v.x1**3 - 9 * v.x1
            a, b = mix(-0.12, R3 - 0.52, v.short), mix(3.1, R3 + 0.52, v.short)
            return (a, 9 * a + q), (b, 9 * b + q)
        self.line = pl.seg(ends_of, x1=0.0, short=0.0)
        k = self.line.k

        def other(x1):                                                        # x^3 - 9x - (x1^3 - 9 x1) = (x - x1)(x^2 + x1 x + x1^2 - 9)
            return (-x1 + np.sqrt(max(0.0, x1 * x1 - 4 * (x1 * x1 - 9)))) / 2
        self.rings = pl.bead(lambda v: ([k.x1.get_value(), other(k.x1.get_value())], [k.x1.get_value() ** 3, other(k.x1.get_value()) ** 3]), INK, 0.10, hollow=True)
        self.touch_ = pl.seg(lambda v: tangent_ends(R3, R3**3 - 9 * down.get_value() * R3, 9 * (1 - down.get_value()), 1.15, pl))
        self.c_dot = pl.spot(lambda v: (R3, R3**3 - 9 * down.get_value() * R3))
        self.guide = self.drop_line(pl, R3, R3**3, 0)
        self.c_name = self.new(tex("c", 34).move_to([float(pl.X(R3)) + 0.18, float(pl.Y(0)) - 0.32, 0]))
        self.layers(self.guide, self.axes_, self.chord_, self.curve, self.line, self.touch_, self.rings, self.ends, self.c_dot)
        return pl

    # ================================================================ Rolle

    def b_rolle_ask(self):
        self.clear_all()
        self.pl = pl = Plot((-5.25, 0.85, -2.75, 3.0), (0, 3), (0, 4))
        self.axes_ = pl.axes(((0, "a"), (3, "b")), (), ("x", None))
        self.curve = pl.graph(lambda x, v: 2 + v.bend * hill(x), 0, 3, bend=1.0)
        bend = self.curve.k.bend
        self.bend = bend
        self.chord_ = pl.seg(lambda v: ((0, 2), (3, 2)))
        self.ends = pl.bead(lambda v: ([0, 3], [2, 2]))
        self.c_dot = pl.spot(lambda v: (C_ROAD, 2 + bend.get_value() * hill(C_ROAD)))
        self.sec = [pl.seg(lambda v, s=s: self.secant(v, s), INK, 3.0, 0.15, far=1.0) for s in (-1, 1)]
        self.sec_dots = [pl.bead(lambda v, i=i, s=s: self.secant_foot(self.sec[i].k.far.get_value(), s), INK, 0.07) for i, s in enumerate((-1, 1))]
        self.flat = pl.seg(lambda v: ((C_ROAD - 0.55, 2 + bend.get_value() * hill(C_ROAD)), (C_ROAD + 0.55, 2 + bend.get_value() * hill(C_ROAD))))
        self.layers(self.axes_, self.chord_, *self.sec, self.curve, self.flat, *self.sec_dots, self.ends, self.c_dot)
        self.beat("rolle_ask")
        self.go(on(self.axes_), t=0.8)
        self.until_phrase("ծայրերը նույն")
        head = self.new(col(words(W["rolle"], 32), 3.15))
        self.conds = self.new(col(words(W["cond_1"], 24), 2.50), col(words(W["cond_2r"], 24), 2.03), col(words(W["cond_3"], 24), 1.56))
        self.curve.k.u.set_value(0.0)
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: win(1.0, 0.0, 0.8), self.ends.op: win(1.0, 0.0, 0.3), self.chord_.op: win(1.0, 0.6, 1.0)},
                on(self.conds), t=1.4)
        self.until_phrase("Ռոլի թեորեմն ասում է")
        self.go(on(head), t=0.5)
        self.until_phrase("ներսում գոյություն ունի կետ")
        then = self.new(col(words(W["then_c"], 24), 1.02))
        self.go(on(then), t=0.6)
        self.until_phrase("ամենաբարձր կետը")
        top = 2 + hill(C_ROAD)
        level = VMobject(stroke_color=MUTED, stroke_width=2.4)
        level.points = np.vstack([dashes(pl.at(C_ROAD, top), pl.at(0, top), 0.08, 0.08), dashes(pl.at(C_ROAD, top), pl.at(C_ROAD, 0), 0.08, 0.08)])
        self.place = self.below(level, tex("M", 34).move_to([pl.x0 - 0.38, float(pl.Y(top)), 0]), tex("x_0", 34).move_to([float(pl.X(C_ROAD)), float(pl.Y(0)) - 0.36, 0]))
        self.go(on(self.c_dot, self.place), self.ripple(pl.at(C_ROAD, top)), t=0.7)
        self.until_phrase("ըստ Վայերշտրասի")
        who = self.new(words(W["weierstrass"], 22, MUTED).move_to([float(pl.X(C_ROAD)) + 1.7, float(pl.Y(top)) + 0.42, 0]))
        self.go(on(who), t=0.5)
        self.until_phrase("ձախից հատողների")
        ratio = self.new(col(tex(r"\frac{f(x)-f(x_0)}{x-x_0}", 34), 0.24, dx=0.15), left_at(lines(W["secant"], 21, MUTED, 0.30), COL + 2.45, 0.24))
        self.go(on(ratio, self.sec[0], self.sec_dots[0]), t=0.4)
        self.left_row = self.bound(W["from_left"], r"\ge 0", -0.50)
        self.right_row = self.bound(W["from_right"], r"\le 0", -1.15)
        self.run_to("աջից՝ դրական", {self.sec[0].k.far: 0.12, self.left_row.op: win(1.0, 0.45, 0.8)}, rate=ease_in_out_sine)
        self.go(off(self.sec[0], self.sec_dots[0]), on(self.sec[1], self.sec_dots[1]), t=0.35)
        self.run_to("ածանցյալը զրո է։ Բայց", {self.sec[1].k.far: 0.12, self.right_row.op: win(1.0, 0.35, 0.8)}, rate=ease_in_out_sine, least=1.0)
        zero = self.new(z := left_at(tex("f'(x_0)=0", 40), COL + 0.15, -1.98), around(z, 0.13))
        self.go(off(self.sec[1], self.sec_dots[1], who), on(zero, self.flat), t=0.6)
        self.until_phrase("միշտ ներսո՞ւմ է")
        self.question = self.new(col(lines(W["always"], 30), -0.35))
        self.go(off(self.curve, self.c_dot, self.flat, self.place, ratio, self.left_row, self.right_row, zero, then), {self.question.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("Դադար տվեք")
        self.think(W["draw"], 8.0)

    def secant_foot(self, far, s):
        x = C_ROAD - far * (C_ROAD - 0.10) if s < 0 else C_ROAD + far * (2.92 - C_ROAD)
        return x, 2 + self.bend.get_value() * hill(x)

    def secant(self, v, s):
        """The secant through the moving point and the top, a little longer than the two points."""
        x, y = self.secant_foot(v.far, s)
        y0 = 2 + self.bend.get_value() * hill(C_ROAD)
        m = (y - y0) / (x - C_ROAD)
        return tangent_ends((x + C_ROAD) / 2, (y + y0) / 2, m, max(0.75, 0.5 * np.hypot((x - C_ROAD) * self.pl.sx, (y - y0) * self.pl.sy) + 0.35), self.pl)

    def bound(self, side, sign, y):
        return self.new(left_at(words(side, 24, MUTED), COL + 0.15, y), left_at(tex(sign, 34), COL + 1.42, y),
                        left_at(tex(r"\Rightarrow\ f'(x_0)" + sign, 34), COL + 2.15, y))

    def b_rolle_answer(self):
        pl, bend = self.pl, self.bend
        self.beat("rolle_answer")
        answer = self.new(col(words(W["not_always"], 30), -1.55))
        bend.set_value(-1.0)
        self.curve.k.u.set_value(0.0)
        self.go(on(answer), {self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, t=1.2)
        self.until_phrase("ամենաբարձր կետերը ծայրերն են")
        slant = [pl.seg(lambda v, x=x, s=s: ((x, 2), (x + s * 0.32, 2 - s * 0.32 * hill_d(x))), INK, 3.4, 0.2) for x, s in ((0.0, 1), (3.0, -1))]
        high = self.new(tex("M", 34).move_to([pl.x0 - 0.38, float(pl.Y(2)), 0]), tex("M", 34).move_to([pl.x1 + 0.38, float(pl.Y(2)) + 0.25, 0]))
        self.go(on(high), self.ripple(pl.at(0, 2)), self.ripple(pl.at(3, 2)), t=0.7)
        self.until_phrase("այնտեղ ածանցյալը")
        self.go(on(*slant), t=0.6)
        self.until_phrase("ներսում է ամենացածր կետը")
        low = 2 - hill(C_ROAD)
        level = VMobject(stroke_color=MUTED, stroke_width=2.4)
        level.points = np.vstack([dashes(pl.at(C_ROAD, low), pl.at(0, low), 0.08, 0.08), dashes(pl.at(C_ROAD, low), pl.at(C_ROAD, 0), 0.08, 0.08)])
        place = self.below(level, tex("m", 34).move_to([pl.x0 - 0.38, float(pl.Y(low)), 0]), tex("x_0", 34).move_to([float(pl.X(C_ROAD)), float(pl.Y(0)) - 0.36, 0]))
        self.go(off(*slant), on(self.c_dot, place), self.ripple(pl.at(C_ROAD, low)), t=0.7)
        self.until_phrase("դատողությունը նույնն է")
        rows = [self.bound(W["from_left"], r"\le 0", -0.50), self.bound(W["from_right"], r"\ge 0", -1.15)]
        zero = self.new(z := left_at(tex("f'(x_0)=0", 40), COL + 0.15, -1.98), around(z, 0.13))
        self.go({self.question.op: win(0.0, 0.0, 0.35), answer.op: win(0.0, 0.0, 0.35), rows[0].op: win(1.0, 0.35, 0.65), rows[1].op: win(1.0, 0.5, 0.8),
                 zero.op: win(1.0, 0.7, 1.0), self.flat.op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("եթե երկուսն էլ ծայրերում են")
        press = self.new(col(tex(r"m\le f(x)\le M,\quad m=M", 38), -0.55))
        same = self.new(tex("m=M", 34).move_to([pl.x0 - 0.72, float(pl.Y(2)), 0]))
        self.go(off(self.c_dot, place, self.flat, *rows, zero, high), {bend: win(0.0, 0.1, 1.0), press.op: win(1.0, 0.5, 1.0), same.op: win(1.0, 0.7, 1.0)}, t=1.6)
        self.until_phrase("ֆունկցիան հաստատուն է")
        const = self.new(col(words(W["flat"], 27), -1.35), col(tex("f'(x)=0", 38), -1.98))
        self.go(on(const), {self.curve.k.lit: 1.0, self.chord_.op: 0.0}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, t=0.6)
        self.finish_beat()

    # ================================================================ the tilt

    def b_tilt_ask(self):
        self.clear_all()
        pl = self.cube_plot()
        self.beat("tilt_ask")
        self.names_f = self.new(col(tex("f(x)=x^3", 40, BLUE), 2.85))
        self.go(on(self.axes_, self.names_f), {self.curve.op: win(1.0, 0.2, 0.8), self.ends.op: win(1.0, 0.5, 1.0)}, t=1.0)
        self.until_phrase("Այստեղ լարը թեք է")
        self.chord_.k.u.set_value(0.0)
        self.go({self.chord_.op: win(1.0, 0.0, 0.1), self.chord_.k.u: 1.0}, t=0.8)
        self.until_phrase("Գրաֆիկի յուրաքանչյուր կետում")
        # the height of the chord at 2, then the same arrow hung under the graph
        hang = Drawn(lambda s, v: s["arrow"].put(arrow(pl.at(2, 18 - v.low), pl.at(2, 18 - v.low - 18 * v.u), 0.2), stroke=(ORANGE, 5, v.a)), shapes=("arrow",), low=0.0, u=0.0)
        size = Shown(tex("18", 34, ORANGE), place=lambda: (float(pl.X(2)) - 0.34, float(pl.Y(9 - hang.k.low.get_value()))))
        new_dot = pl.bead(lambda v: (2.0, -10.0))
        self.phi = self.new(col(parts((r"\varphi(x)=", INK), ("x^3", BLUE), ("-", INK), ("9x", ORANGE), size=40), 2.05))
        self.go({hang.op: win(1.0, 0.0, 0.1), hang.k.u: 1.0}, {size.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("հանենք լարի բարձրությունը")
        self.go({hang.k.low: 10.0}, {self.phi.op: win(1.0, 0.3, 1.0), new_dot.op: win(1.0, 0.85, 1.0)}, t=1.3)
        self.until_phrase("Ի՞նչ արժեքներ")
        self.blank = [self.new(col(tex(r"\varphi(%d)=\ ?" % x, 42), y)) for x, y in ((0, 0.95), (3, 0.20))]
        self.go({self.blank[0].op: win(1.0, 0.0, 0.6), self.blank[1].op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("ո՞ր թեորեմը")
        self.question = self.new(col(lines(W["which"], 28), -0.90))
        self.go(on(self.question), t=0.6)
        self.hung = [hang, size, new_dot]
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 6.0)

    def b_tilt(self):
        pl, down = self.pl, self.down
        self.beat("tilt")
        fill = [self.new(col(tex(r"\varphi(0)=0", 42), 0.95)), self.new(col(tex(r"\varphi(3)=27-27=0", 42), 0.20))]
        self.go({self.blank[0].op: win(0.0, 0.0, 0.4), fill[0].op: win(1.0, 0.4, 1.0)}, t=0.6)
        self.until_phrase("վերջում քսանյոթից")
        self.go({self.blank[1].op: win(0.0, 0.0, 0.4), fill[1].op: win(1.0, 0.4, 1.0)}, t=0.6)
        self.until_phrase("կիրառել Ռոլի թեորեմը")
        rolle = self.new(z := col(words(W["rolle"], 32), -1.30), around(z, 0.16))
        self.go({self.question.op: win(0.0, 0.0, 0.4), rolle.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("Տեսնենք դա նկարում")
        ghost = pl.graph(lambda x, v: x**3, 0, 3, BLUE, 3.0, 0.0)
        ghost_chord = pl.seg(lambda v: ((0, 0), (3, 27)), ORANGE, 2.5, 0.0)
        xs = np.array([0.5, 1.0, 1.5, 2.0, 2.5])
        rails = Drawn(lambda s, v: s["rails"].put(strokes(pl.at(xs, xs**3), pl.at(xs, xs**3 - 9 * xs)), stroke=(MUTED, 1.8, 0.55 * v.a)), shapes=("rails",))
        riders = pl.bead(lambda v: (xs, xs**3 - 9 * down.get_value() * xs), BLUE, 0.075)
        self.go(off(*self.hung, rolle), on(self.touch_, self.c_dot, self.c_name, riders), t=0.7)
        slope = self.live_slope(COL + 2.42, -1.62)
        name = self.new(col(lines(W["the_slope"], 26), -1.32))
        at = self.mobjects.index(self.axes_) + 1
        for i, m in enumerate((ghost, ghost_chord, rails)):
            m.stays = True
            self.mobjects.insert(at + i, m)
        self.go({ghost.op: 0.28, ghost_chord.op: 0.28, name.op: 1.0, slope.op: 1.0, rails.op: 1.0}, t=0.5)
        self.until_phrase("Լարն իջնում է")
        self.run_to("պառկեց առանցքի վրա", {down: 1.0}, rate=ease_in_out_sine, lead=-0.2)
        self.guide_low = self.drop_line(pl, R3, 0, -6 * R3)
        self.go(on(self.guide_low), off(riders, rails), {self.touch_.k.lit: 1.0}, t=0.6)
        self.go({self.touch_.k.lit: 0.0}, t=0.6)
        self.until_phrase("հենց Ռոլի թեորեմի")
        self.go({self.c_dot.k.big: 1.0}, self.ripple(pl.at(R3, -6 * R3), size=1.0), t=0.7)
        self.go({self.c_dot.k.big: 0.0}, t=0.5)
        self.leave = [*fill, name, slope]
        self.ghosts = [ghost, ghost_chord]
        self.finish_beat(hold=2.0)

    def live_slope(self, x, y):
        """The common slope of chord and tangent, 9 to 0, one decimal."""
        down = self.down

        def draw(s, v):
            q = 9 * (1 - down.get_value())
            text = "9" if q > 8.9999 else "0" if q < 0.0001 else f"{np.clip(np.round(q, 1), 0.1, 8.9):.1f}".replace(".", ",")
            s["n"].put(Digits.text(text, x, y - 0.02, 46)[0], fill=(ORANGE, v.a))
        return Drawn(draw, shapes=("n",))

    def b_tilt_why(self):
        pl = self.pl
        self.beat("tilt_why")
        old = [self.axes_, self.names_f, self.phi, *self.leave]
        letters = pl.axes(((0, "a", -0.2), (3, "b", 0.2)), (), ("x", None), over=0.55)
        rows = [parts((r"\varphi(x)=f(x)-f(a)-", INK), ("k", ORANGE), ("(x-a)", INK), size=34),
                parts(("k", ORANGE), (r"=\frac{f(b)-f(a)}{b-a}", INK), size=34),
                lines(W["keeps"], 22, INK),
                tex(r"\varphi(a)=0", 34),
                parts((r"\varphi(b)=f(b)-f(a)-", INK), ("k", ORANGE), ("(b-a)=0", INK), size=34),
                words(W["by_rolle"] + " $c\\in(a,b)$,", 24),
                parts((r"\varphi'(c)=f'(c)-", INK), ("k", ORANGE), ("=0", INK), size=36),
                parts(("f'(c)=", INK), ("k", ORANGE), size=44)]
        shown = [self.new(col(m, y)) for m, y in zip(rows, (3.20, 2.42, 1.42, 0.62, 0.08, -0.75, -1.35, -2.45))]
        self.go(off(*old), t=0.5)
        self.add(letters)
        self.mobjects.insert(0, self.mobjects.pop(self.mobjects.index(letters)))
        f_, g_ = (self.new(tex(s, 34, BLUE).move_to([float(pl.X(x)), float(pl.Y(y)), 0])) for s, x, y in (("f", 2.72, 13.5), (r"\varphi", 2.72, -7.2)))
        self.go(on(letters, f_, g_), {self.ghosts[0].op: 0.45, self.ghosts[1].op: 0.40}, t=0.4)
        self.until_phrase("հանում ենք լարի ուղիղը")
        self.go({shown[0].op: win(1.0, 0.0, 0.6), shown[1].op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("Նոր ֆունկցիան էլ է անընդհատ")
        self.go(on(shown[2]), {self.curve.k.lit: 0.8}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, t=0.5)
        self.until_phrase("ծայրերում զրո է")
        self.go({shown[3].op: win(1.0, 0.0, 0.5), shown[4].op: win(1.0, 0.4, 1.0)}, self.ripple(pl.at(0, 0)), self.ripple(pl.at(3, 0)), t=0.9)
        self.until_phrase("Ռոլի թեորեմով")
        self.go(on(shown[5]), t=0.5)
        self.until_phrase("որտեղ նրա ածանցյալը")
        self.go(on(shown[6]), {self.c_dot.k.big: 1.0}, t=0.5)
        self.go({self.c_dot.k.big: 0.0}, t=0.4)
        self.until_phrase("սկզբնական ածանցյալը հավասար է")
        ring = self.new(around(shown[7], 0.18))
        self.go(on(shown[7], ring), t=0.6)
        self.until_phrase("թեք նկարի վրա")
        self.go({self.touch_.k.lit: 1.0}, t=0.5)
        self.go({self.touch_.k.lit: 0.0}, t=0.5)
        self.finish_beat()

    # ================================================================ break it

    def b_break_ask(self):
        self.clear_all()
        self.beat("break_ask")
        one, two = self.conds = self.conditions()
        head = self.new(col(words(W["lagrange"], 32), 3.15))
        self.pl = pl = Plot((-4.9, 0.3, -2.45, 2.65), (0, 1), (0, 1))
        field = pl.axes(((0, "a"), (1, "b")), (), ("x", None), over=0.5)
        self.go(on(head, field), t=0.5)
        self.until_phrase("խախտել թեորեմը")
        self.go({one.op: win(1.0, 0.0, 0.6), two.op: win(1.0, 0.4, 1.0)}, t=0.8)
        chord = pl.seg(lambda v: ((0, 0.5), (1, 0.5)), ORANGE, 3.5, dashed=True)
        dots = pl.bead(lambda v: ([0, 1], [0.5, 0.5]), BLUE, 0.11)
        self.until_phrase("Ահա երկու կետ")
        self.go(on(dots), {chord.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("ներսում հորիզոնական շոշափող չունի")
        wish = self.new(col(lines(W["no_tangent"], 27), 0.15))
        self.go(on(wish), t=0.6)
        self.until_phrase("Պահեք պայմաններից մեկը")
        self.go({one.op: 0.45}, t=0.4)
        self.go({one.op: 1.0, two.op: 0.45}, t=0.5)
        ask = self.new(col(lines(W["gave_up"], 27), -1.00))
        self.go({two.op: 1.0}, on(ask), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["draw"], 8.0)
        self.asked = [chord, dots, wish, ask, field]

    def b_break_answer(self):
        one, two = self.conds
        self.beat("break_answer")
        self.go(off(*self.asked), t=0.6)
        p1 = Plot((-5.95, -2.85, -0.75, 1.95), (-1, 1), (0, 1.15))
        ax1 = p1.axes(((-1, "-1"), (0, "0"), (1, "1")), (), (None, None), over=0.25)
        curve = p1.graph(lambda x, v: np.sqrt((1 - v.soft**2) * x**2 + v.soft**2), -1, 1, soft=0.0, n=241)
        top = p1.seg(lambda v: ((-1, 1), (1, 1)))
        e1 = p1.bead(lambda v: ([-1, 1], [1, 1]))
        corner = Drawn(lambda s, v: s["dot"].put(*p1.at(0, 0), 0.11, RED, v.a, glow=1.2), dots=("dot",))
        level = p1.seg(lambda v: ((-0.42, 0.2), (0.42, 0.2)))
        dot = p1.spot(lambda v: (0, 0.2))
        self.layers(ax1, top, curve, level, e1, corner, dot)
        name = self.new(tex("f(x)=|x|", 34, BLUE).move_to([float(p1.X(0)), 2.65, 0]))
        self.until_phrase("Առաջինն անկյունն է")
        curve.k.u.set_value(0.0)
        self.go(on(ax1, name), {curve.op: win(1.0, 0.2, 0.25), curve.k.u: win(1.0, 0.2, 1.0), e1.op: win(1.0, 0.7, 1.0), top.op: win(1.0, 0.7, 1.0)}, t=1.3)
        self.until_phrase("ձախ ածանցյալը մինուս մեկ է")
        minus = self.new(tex("f'=-1", 30).move_to([float(p1.X(-0.80)), float(p1.Y(0.21)), 0]))
        plus = self.new(tex("f'=1", 30).move_to([float(p1.X(0.76)), float(p1.Y(0.21)), 0]))
        self.go(on(minus), t=0.5)
        self.until_phrase("աջ՝ մեկ")
        self.go(on(plus), t=0.5)
        self.until_phrase("գոյություն չունի")
        v1 = self.verdict(p1, True, False)
        self.go(on(corner, v1), self.ripple(p1.at(0, 0), RED), {two.op: 1.0}, t=0.7)
        self.until_phrase("Կլորացնենք անկյունը")
        self.go({curve.k.soft: 0.2, corner.op: win(0.0, 0.0, 0.3), level.op: win(1.0, 0.6, 1.0), dot.op: win(1.0, 0.6, 1.0)}, off(minus, plus, name, v1), t=1.5)
        self.until_phrase("Երկրորդը թռիչքն է")
        self.go({curve.k.soft: 0.0, level.op: win(0.0, 0.0, 0.3), dot.op: win(0.0, 0.0, 0.3), corner.op: win(1.0, 0.7, 1.0)}, on(minus, plus, name, v1), t=0.8)

        p2 = Plot((-1.75, 1.10, -0.75, 1.95), (0, 1), (0, 1.15))
        ax2 = p2.axes(((0, "0"), (1, "1")), (), (None, None), over=0.25)
        rise = p2.graph(lambda x, v: x, 0, 0.965)
        end = p2.bead(lambda v: (1.0, 1.0), BLUE, 0.10, hollow=True)
        e2 = p2.bead(lambda v: ([0, 1], [0, 0]), BLUE, 0.09)
        chord2 = p2.seg(lambda v: ((0, 0), (1, 0)))
        fall = p2.seg(lambda v: ((1, 0.94), (1, 0.06)), RED, 4.5, dashed=True)
        self.layers(ax2, chord2, rise, fall, end, e2)
        name2 = self.new(tex(r"f(x)=x,\ 0\le x<1", 32, BLUE).move_to([float(p2.X(0.5)), 2.92, 0]), tex("f(1)=0", 32, BLUE).move_to([float(p2.X(0.5)), 2.48, 0]))
        rise.k.u.set_value(0.0)
        self.go(on(ax2, name2), {rise.op: win(1.0, 0.1, 0.15), rise.k.u: win(1.0, 0.1, 0.9), end.op: win(1.0, 0.8, 1.0), e2.op: win(1.0, 0.8, 1.0), chord2.op: win(1.0, 0.8, 1.0)}, t=1.1)
        self.until_phrase("ածանցյալն ամենուր մեկ է")
        slope = self.new(tex("f'=1", 30).move_to([float(p2.X(0.33)), float(p2.Y(0.62)), 0]))
        self.go(on(slope), {rise.k.lit: 0.8}, t=0.5)
        self.go({rise.k.lit: 0.0}, t=0.5)
        self.until_phrase("արժեքն ընկնում է զրո")
        v2 = self.verdict(p2, False, True)
        fall.k.u.set_value(0.0)
        self.go({fall.op: win(1.0, 0.0, 0.1), fall.k.u: 1.0}, on(v2), t=0.8)
        self.until_phrase("պետք նաև ծայրերում")
        self.go({one.op: 0.45}, t=0.35)
        ring = self.new(around(one, 0.12))
        self.go({one.op: 1.0}, on(ring), t=0.5)
        self.finish_beat()

    def verdict(self, pl, first, second):
        """Which condition holds and which does not, under a small plot."""
        x = (pl.x0 + pl.x1) / 2 - 0.25
        out = []
        for i, (ok, y) in enumerate(((first, -2.05), (second, -2.65))):
            out.append(label(f"{i + 1}.", 28).move_to([x, y, 0]))
            out.append(check_at(x + 0.6, y, 46) if ok else cross_at(x + 0.6, y, 0.16))
        return self.new(*out)

    # ================================================================ what it gives

    def b_use(self):
        self.clear_all()
        self.beat("use")
        eq = parts(("f(b)-f(a)", INK), ("=", INK), ("f'(c)", INK), ("(b-a)", INK), size=40)
        formula = self.new(col(eq, 2.75))
        self.go(on(formula), t=0.7)
        up = Plot((-5.6, 0.9, 0.75, 3.0), (0, 1), (0, 1))
        ax = up.axes((), (), ("x", None), zero=(0, 0))
        xs = [0.12, 0.34, 0.60, 0.86]
        pairs = [up.seg(lambda v, a=a, b=b: ((xs[a], 0.58), (xs[b], 0.58))) for a, b in ((0, 1), (1, 3), (2, 3))]
        dots = up.bead(lambda v: (xs, [0.58] * 4), BLUE, 0.10)
        const = up.graph(lambda x, v: 0 * x + 0.58, 0.02, 0.96)
        self.layers(ax, *pairs, const, dots)
        self.until_phrase("ամենուր զրո է")
        zero = tex("=0", 40).next_to(eq[2], DOWN, buff=0.28)
        zero.shift([eq[2].get_center()[0] - zero.get_center()[0], 0, 0])
        under = VMobject(stroke_color=INK, stroke_width=3.5)
        under.points = strokes([eq[2].get_corner(DOWN + LEFT)[:2] + [0.03, -0.09]], [eq[2].get_corner(DOWN + RIGHT)[:2] + [-0.03, -0.09]])
        ring = self.new(under, zero)
        self.go(on(ring, ax, dots), t=0.7)
        self.until_phrase("ցանկացած լար հորիզոնական է")
        for m in pairs:
            m.k.u.set_value(0.0)
        self.go({k: win(1.0, a, a + 0.05) for k, a in zip((m.op for m in pairs), (0.0, 0.3, 0.6))},
                {m.k.u: win(1.0, a, a + 0.4) for m, a in zip(pairs, (0.0, 0.3, 0.6))}, t=1.5)
        self.until_phrase("ֆունկցիան հաստատուն է")
        const.k.u.set_value(0.0)
        so = self.new(col(tex("f(b)=f(a)", 40), 1.35), col(words(W["constant"], 26), 0.75))
        self.go({const.op: win(1.0, 0.0, 0.1), const.k.u: 1.0}, off(*pairs), on(so), t=0.9)

        low = Plot((-5.6, 0.9, -2.75, -0.45), (0, 3 * np.pi), (-1, 1))
        ax2 = low.axes((), (), ("x", None), zero=(0, 0))
        wave = low.graph(lambda x, v: np.sin(x), 0, 3 * np.pi)
        chords = [low.seg(lambda v, a=a, b=b: ((a, np.sin(a)), (b, np.sin(b)))) for a, b in ((0.25, 1.9), (2.1, 4.3), (5.2, 8.6))]
        tips = low.bead(lambda v: ([0.25, 1.9, 2.1, 4.3, 5.2, 8.6], np.sin([0.25, 1.9, 2.1, 4.3, 5.2, 8.6])), BLUE, 0.07)
        self.layers(ax2, wave, *chords, tips)
        self.until_phrase("սինուսի ցանկացած լարի")
        wave.k.u.set_value(0.0)
        self.go(on(ax2), {wave.op: win(1.0, 0.0, 0.1), wave.k.u: win(1.0, 0.0, 0.6), tips.op: win(1.0, 0.6, 1.0)}, {m.op: win(1.0, 0.6, 1.0) for m in chords}, t=1.3)
        self.until_phrase("մեկից մեծ չէ")
        bound = self.new(col(tex(r"|\sin b-\sin a|\le |b-a|", 40), -1.15))
        self.go(on(bound), t=0.6)
        self.until_phrase("ածանցյալը կոսինուսն է")
        why = self.new(col(tex(r"|\cos c|\le 1", 38), -2.00))
        self.go(on(why), t=0.5)
        self.finish_beat()

    # ================================================================ the last task and the car again

    def b_task_ask(self):
        self.clear_all()
        self.pl = pl = Plot((-5.15, 0.35, -2.75, 3.05), (0, 3), (0, 8))
        self.axes_ = pl.axes(((0, "0", -0.2), 1, 2, 3), (1,), ("x", None), over=0.75)
        self.start = pl.bead(lambda v: (0.0, 1.0), BLUE, 0.10)
        self.beat("task_ask")
        head = self.new(col(words(W["last"], 32), 3.15))
        self.go(on(self.axes_, head), t=0.8)
        self.until_phrase("անընդհատ է")
        c1 = self.new(col(words(W["cont_03"], 25), 2.42))
        self.go(on(c1), t=0.5)
        self.until_phrase("արժեքը մեկ է")
        c2 = self.new(col(tex("f(0)=1", 38), 1.85))
        self.go(on(c2, self.start), self.ripple(pl.at(0, 1), BLUE), t=0.6)
        self.until_phrase("երկուսից մեծ չէ")
        c3 = self.new(col(tex(r"f'(x)\le 2,\quad 0<x<3", 38), 1.25))
        self.go(on(c3), t=0.6)
        self.until_phrase("արժեքը երեքում")
        wall = VMobject(stroke_color=MUTED, stroke_width=3)
        wall.points = dashes(pl.at(3, 0), pl.at(3, 8), 0.10, 0.09)
        self.wall = self.new(wall)
        self.wall_q = self.new(left_at(tex("?", 46), pl.x1 + 0.18, float(pl.Y(4.0))))
        self.question = self.new(col(lines((W["how_large"],), 26), 0.25))
        self.go(on(self.wall, self.wall_q, self.question), t=0.7)
        self.given = [c1, c2, c3]
        self.until_phrase("Դադար տվեք")
        self.think(W["solve"], 8.0)

    def b_task_answer(self):
        pl = self.pl
        self.beat("task_answer")
        seven = self.new(left_at(tex("7", 46), pl.x1 + 0.24, float(pl.Y(7)) + 0.04), Drawnless(pl.at(3, 7)))
        self.go(off(self.wall_q), on(seven), t=0.35)
        self.until_phrase("Լարի թեքությունը")
        own = pl.graph(lambda x, v: 1 + 2 * x - x**2 / 3, 0, 3)
        chord = pl.seg(lambda v: ((0, 1), (3, 4)))
        tip = pl.bead(lambda v: (3.0, 4.0), BLUE, 0.09)
        self.remove(self.start)
        self.layers(chord, own, self.start, tip)
        own.k.u.set_value(0.0)
        first = self.new(col(parts((r"\frac{f(3)-1}{3}", ORANGE), (r"=f'(c)\le 2", INK), size=40), 0.10))
        self.go(off(self.question), {own.op: win(1.0, 0.0, 0.05), own.k.u: win(1.0, 0.0, 0.7), tip.op: win(1.0, 0.65, 0.8), chord.op: win(1.0, 0.7, 1.0), first.op: win(1.0, 0.4, 0.8)}, t=1.5)
        self.until_phrase("ամենաշատը վեցով")
        rise = self.bracket(pl, 1, 4, r"\le 6")
        self.go(on(rise), {seven.op: 0.35}, t=0.5)
        self.until_phrase("սկսում է մեկից")
        second = self.new(col(tex(r"f(3)\le 1+6=7", 42), -0.95))
        self.go(on(second), {self.start.op: 1.0, seven.op: 1.0}, self.ripple(pl.at(0, 1), BLUE), t=0.6)
        self.until_phrase("Ով ասաց վեց")
        wrong = self.new(left_at(tex("6", 40, MUTED), COL + 0.15, -1.80), cross_at(COL + 0.75, -1.80))
        self.go(on(wrong), t=0.5)
        self.until_phrase("Մեկ գումարած երկու իքս")
        roof = pl.seg(lambda v: ((0, 1), (3, 7)))
        top = pl.bead(lambda v: (3.0, 7.0), ORANGE, 0.09)
        self.layers(roof, top)
        roof.k.u.set_value(0.0)
        exact = self.bracket(pl, 1, 7, "6")
        reach = self.new(col(tex(r"f(x)=1+2x", 40, ORANGE), -1.80))
        self.go(off(rise, chord), {roof.op: win(1.0, 0.0, 0.1), roof.k.u: win(1.0, 0.0, 0.8), top.op: win(1.0, 0.75, 1.0), exact.op: win(1.0, 0.7, 1.0), reach.op: win(1.0, 0.45, 0.8), wrong.op: win(0.0, 0.0, 0.3)}, t=1.4)

        # the car: the same picture with the axes of the road
        self.until_phrase("Վարորդի խնդիրը")
        self.clear_all(t=0.5)
        pl = Plot((-5.25, 1.05, -2.75, 3.05), (0, 3), (0, 290))
        self.pl = pl
        ax = pl.axes(((0, "0", -0.18), 1, 2, 3), (80, 160, 240), (words(W["t_name"], 24, MUTED), words(W["s_name"], 24, MUTED)))
        roof = pl.seg(lambda v: ((0, 0), (3, 210)))
        under = Drawn(lambda s, v: s["area"].put(corners(pl.at([0, 3 * v.u, 3 * v.u, 0], [0, 210 * v.u, 0, 0])) if v.u > 0.01 else NOTHING, fill=(ORANGE, 0.10 * v.a)), shapes=("area",), u=0.0)
        begin = pl.bead(lambda v: (0.0, 0.0), BLUE, 0.10)
        self.layers(under, ax, roof, begin)
        rule = self.new(col(words(W["if_70"], 27), 2.62))
        self.go(on(ax, begin), {rule.op: win(1.0, 0.3, 1.0)}, t=0.7)
        roof.k.u.set_value(0.0)
        roof.op.set_value(1.0)
        under.op.set_value(1.0)
        most = self.new(left_at(tex("210", 36, ORANGE), pl.x1 + 0.16, float(pl.Y(210)) - 0.12))
        product = self.new(col(tex(r"s(3)\le 70\cdot 3=210", 40), 1.80))
        self.run_to("երկու հարյուր տասը", {roof.k.u: 1.0, under.k.u: 1.0}, rate=ease_in_out_sine, least=1.2)
        self.go(on(most, product), t=0.5)
        self.until_phrase("անցել է երկու հարյուր քառասուն")
        real = Drawn(lambda s, v: s["dot"].put(*pl.at(3, 240), 0.11, BLUE, v.a, glow=0.8), dots=("dot",))
        gap = pl.seg(lambda v: ((3, 214), (3, 236)), RED, 6, 0.8)
        far = self.new(left_at(tex("240", 36), pl.x1 + 0.16, float(pl.Y(240)) + 0.16))
        fact = self.new(col(parts(("s(3)=240", INK), (">210", RED), size=40), 1.00))
        self.add(gap)
        self.go(on(real, far, fact), self.ripple(pl.at(3, 240), BLUE), {gap.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("ինչ-որ պահի")
        done = self.new(col(words(W["some_moment"], 27), -0.45), col(tex(r"s'(c)>70", 46), -1.15))
        self.go(on(done), t=0.6)
        self.until_phrase("յոթանասունից մեծ էր")
        stamp = self.new(z := col(words(W["proved"], 28), -2.20, dx=0.1), around(z, 0.16))
        self.go(on(stamp), t=0.5)
        self.finish_beat()

    def bracket(self, pl, y0, y1, text):
        """A vertical measure to the right of the wall at 3."""
        x = pl.x1 + 0.62
        m = VMobject(stroke_color=INK, stroke_width=3)
        a, b = float(pl.Y(y0)), float(pl.Y(y1))
        m.points = np.vstack([arrow([x, (a + b) / 2], [x, b]), arrow([x, (a + b) / 2], [x, a])])
        return self.new(m, left_at(tex(text, 36), x + 0.14, (a + b) / 2))

    # ================================================================ takeaway and the question

    def b_takeaway(self):
        self.clear_all()
        self.beat("takeaway")
        head = self.new(left_at(words(W["sum_up"], 32), -6.45, 3.35))
        self.go(on(head), t=0.5)
        ys = (2.05, 0.15, -1.00, -2.35)
        pics = [self.small_picture(i, -5.45, y) for i, y in enumerate(ys)]
        t1 = self.new(left_at(fit(words(W["take_1"], 26), 10.6), -4.05, 2.62))
        t1b = self.new(left_at(fit(words(W["take_1b"], 27), 10.6), -4.05, 2.02), left_at(parts(("f'(c)=", INK), (r"\frac{f(b)-f(a)}{b-a}", ORANGE), size=42), -4.05, 1.22))
        t2 = self.new(left_at(words(W["take_2"], 26), -4.05, ys[1]))
        t3 = self.new(left_at(fit(words(W["take_3"], 26), 10.6), -4.05, ys[2]))
        t4 = self.new(left_at(words(W["take_4"], 26), -4.05, ys[3] + 0.33), z := left_at(tex(r"f(b)-f(a)\le M(b-a)", 42), -4.05, ys[3] - 0.30))
        self.until_phrase("ֆունկցիան անընդհատ է")
        self.go(on(t1), t=0.6)
        self.until_phrase("առնվազն մեկ ներքին")
        self.go(on(t1b, pics[0]), t=0.7)
        self.until_phrase("լարը սահեցնելով")
        self.go(on(t2, pics[1]), t=0.6)
        self.until_phrase("նկարն ուղղելով")
        self.go(on(t3, pics[2]), t=0.6)
        self.until_phrase("Իսկ օգուտը")
        box = self.new(frame(-6.75, 6.75, ys[3] - 0.80, ys[3] + 0.78, INK, 2.6))
        self.go(on(t4, pics[3], box), t=0.7)
        self.until_phrase("աճի վերին եզրը")
        src = self.new(left_at(words(W["source"], 20, MUTED), -6.45, -3.55))
        self.go(on(src), t=0.5)
        self.finish_beat()

    def small_picture(self, i, x, y):
        """The still pictures of the card, 2 units wide."""
        tall = 0.62 if i == 0 else 0.42
        p = Plot((x - 0.95, x + 0.95, y - tall, y + tall), (0, 3), (0, 240))
        t = np.linspace(0, 3, 50)
        bow = VMobject(stroke_color=BLUE, stroke_width=4)
        chord = VMobject(stroke_color=ORANGE, stroke_width=3.5)
        out = [bow, chord]
        dot = VMobject(stroke_width=0, fill_color=INK, fill_opacity=1)
        f = lambda s: 80 * s + 1.7 * road_gap(s)  # noqa: E731
        h = 1.7 * road_gap(C_ROAD)
        if i in (0, 1):
            bow.points = corners(p.at(t, f(t)))
            chord.points = strokes([p.at(0, 0)], [p.at(3, 240)])
            line = VMobject(stroke_color=ORANGE, stroke_width=3.5)
            line.points = strokes([p.at(C_ROAD - 0.95, 80 * (C_ROAD - 0.95) + h)], [p.at(C_ROAD + 0.95, 80 * (C_ROAD + 0.95) + h)])
            dot.points = discs(*p.at(C_ROAD, 80 * C_ROAD + h), 0.065)
            out += [line, dot]
            if i == 1:
                mid = VMobject(stroke_color=ORANGE, stroke_width=2.5, stroke_opacity=0.5)
                mid.points = np.vstack([strokes([p.at(0, q)], [p.at(3, 240 + q)]) for q in (h / 3, 2 * h / 3)])
                out.insert(1, mid)
        elif i == 2:
            bow.points = corners(np.stack([p.X(t), y - 0.30 + 0.62 * road_gap(t) / road_gap(C_ROAD)], 1))
            chord.points = strokes([[x - 0.95, y - 0.30]], [[x + 0.95, y - 0.30]])
            line = VMobject(stroke_color=ORANGE, stroke_width=3.5)
            cx = float(p.X(C_ROAD))
            line.points = strokes([[cx - 0.5, y + 0.32]], [[cx + 0.5, y + 0.32]])
            dot.points = discs(cx, y + 0.32, 0.065)
            out += [line, dot]
        else:
            bow.points = corners(p.at(t, 60 * t - 6 * t**2 + 12 * np.sin(2 * t)))
            chord.points = strokes([p.at(0, 0)], [p.at(3, 240)])
        return self.new(*out)

    def b_closing(self):
        self.clear_all()
        cx, cy, r, start = -3.9, -0.05, 2.15, np.radians(212)

        def draw(s, v):
            a = start + 2 * np.pi * v.turn
            p, d = np.array([cx + r * np.cos(a), cy + r * np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
            s["path"].put(discs(cx, cy, r), stroke=(MUTED, 3, 0.8 * v.a))
            e = np.array([np.cos(start), np.sin(start)])
            s["mark"].put(strokes([[cx, cy] + (r - 0.16) * e], [[cx, cy] + (r + 0.16) * e]), stroke=(INK, 4, v.a))
            s["arrow"].put(arrow(p, p + 1.15 * d, 0.24), stroke=(ORANGE, 5, v.a * v.speed))
            s["dot"].put(*p, 0.12, BLUE, v.a, glow=0.9)
        ball = Drawn(draw, shapes=("path", "mark", "arrow"), dots=("dot",), turn=0.0, speed=0.0)
        self.beat("closing")
        head = self.new(left_at(fit(words(W["home"], 32), 6.6), 0.10, 2.75))
        text = [self.new(left_at(fit(words(s, size), 6.7), 0.10, y)) for s, size, y in zip(W["home_q"], (26, 26, 30), (1.50, 0.82, -0.40))]
        foot = self.new(left_at(fit(words(W["comments"], 24, MUTED), 6.7), 0.10, -1.75))
        # one steady speed from the first frame to the last; the dot passes its mark at «Կետը» and, a turn later, at «նույն տեղում»
        turn_time = self.due("նույն տեղում", 0) - self.due("Կետը շրջանագծով", 0)
        begin = self.renderer.time
        ball.k.turn.set_value((begin - self.due("Կետը շրջանագծով", 0)) / turn_time)
        cues = [("Կետը շրջանագծով", text[0].op), ("Նրա արագությունը", text[1].op), ("Ինչո՞ւ սա", text[2].op)]
        # the last frame stays on the screen of the player: the arrow must stand askew there, a level or an upright one is half the answer
        stop = self._beat_end + 1.7
        angle = np.degrees(start) + 360 * (ball.k.turn.get_value() + (stop - begin) / turn_time)
        stop += ((45 - angle) % 90) / 360 * turn_time
        total = stop - begin
        side = {k: win(1.0, max(0.0, (self.due(w) - begin) / total), min(1.0, max(0.0, (self.due(w) - begin) / total) + 0.6 / total)) for w, k in cues}
        a = (self.due("արագությունը ոչ մի") - begin) / total
        side[ball.k.speed] = win(1.0, a, a + 0.5 / total)
        side.update({head.op: win(1.0, 0.0, 0.8 / total), ball.op: win(1.0, 0.0, 0.8 / total), foot.op: win(1.0, 0.4 / total, 1.2 / total)})
        self.go({ball.k.turn: win(ball.k.turn.get_value() + total / turn_time, 0.0, 1.0, linear)}, side, t=total)


def smooth_start(u):
    """Starts softly and keeps an even pace to the end."""
    a = 0.18
    v = 1 / (1 - a / 2)
    return v * u * u / (2 * a) if u < a else v * (u - a / 2)


def Drawnless(p):
    """A small open ring on the wall."""
    m = VMobject(stroke_color=INK, stroke_width=3.5, fill_color=BG, fill_opacity=1)
    m.points = discs(p[0], p[1], 0.10)
    return m
