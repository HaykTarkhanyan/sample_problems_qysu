"""How many ways lead to a point: the limit of a function of two variables (script: math_analysis/active_videos/two_vars/PLAN.md,
version 2). Narration: narration/ma_two_vars.hy.json (22 beats, six stops); surface, layer, ways, camera: ma_two_vars_stage.py.

Endlessly many ways; the definition with a layer and a disc; xy/(x² + y²) along the axes (stop 1), along a line of the student's
choice (stop 2), no limit, the turning line draws the surface; x²y/(x⁴ + y²): all lines give 0 (stop 3), the parabola does not
(stop 4), why the lines hide it; x²y/(x² + y²): a bound (stop 5), two cones; two functions for the student (stop 6); takeaway
and an open question.

Steps (from animations/, Python of the main checkout, every run through tools/non_essential/with_lock.py):
    tools/non_essential/check_anchors.py scenes/ma_two_vars_narrated.py narration/ma_two_vars.hy.json
    tools/non_essential/draft_narration.py narration/ma_two_vars.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/ma_two_vars_narrated.py MaTwoVarsNarrated
    NARRATION_DRAFT=1 MA_FROM=turn MA_TO=turn tools/render_check.py scenes/ma_two_vars_narrated.py MaTwoVarsNarrated
The whole video (about 8:50) is rendered on Google Cloud (cloud/README.md).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Create, Ellipse, FadeIn, FadeOut, Line, Rectangle, RoundedRectangle, TransformFromCopy, ValueTracker,
    VGroup, VMobject, config, there_and_back,
)

from _discrete import pause_icon, tex_parts  # noqa: E402
from ma_two_vars_stage import (  # noqa: E402
    BG, BLUE, FLOOR, INK, MUTED, ORANGE, R, RED, SLOPES, VIEWS, Film, LiveNumber, Picture, Track, bent, f1, f2, f3, f_p,
    f_q, fit, label, parabola, ray, sheet, smooth, spiral, straight, tex,
)

# ---------------------------------------------------------------- the words on the screen (PLAN.md, "Words on screen")
TITLE = "Քանի՞ ճանապարհ է տանում դեպի կետը"
TITLE_2 = "Երկու փոփոխականի ֆունկցիայի սահմանը"
W = {
    "how": "Ինչպե՞ս ստուգել անվերջ շատ ճանապարհ",
    "height": "բարձրություն", "way": "ճանապարհ",
    "all": "ցանկացած", "exists": "գոյություն ունի", "if": "եթե", "then": "ապա",
    "every": "Եթե սահմանը գոյություն ունի, ցանկացած ճանապարհ տանում է դրան",
    "limit": "Սահմանը սկզբնակետում՝",
    "yours": "Ձեր թիվը՝",
    "two_ways": "Բավական է երկու ճանապարհ, որոնք տանում են տարբեր թվերի",
    "fixed": "ֆիքսված",
    "claim": ("«Բոլոր ուղիղները տանում են 0-ի,", "ուրեմն սահմանը 0 է»"), "agree": "Համաձա՞յն եք",
    "most": "ամենաշատը՝",
    "one_bound": "Մեկ գնահատական՝ բոլոր ճանապարհները միանգամից",
    "no": "Սահմանը գոյություն չունի", "zero": "Սահմանը 0 է",
    "your_turn": "Ձեր հերթն է", "exists?": "Սահմանը գոյություն ունի՞",
    "by_ways": "երկու ճանապարհ", "by_bound": "գնահատական",
    "near": "Կետի մոտ",
    "home": "Մի հարց տանը մտածելու համար", "justify": "Հիմնավորեք պատասխանը",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}
EXAMPLE = "Օրինակ {}"
THINK, COMPUTE = "Դադար տվեք և մտածեք", "Դադար տվեք և հաշվեք"             # A98; the second one for the computing stops
PREDICT = ("0 է", "0 է կամ գոյություն չունի", "կարող է ցանկացած թիվ լինել")
SLIP = ("այո", "ոչ, մի ուղիղ ստուգված չէ", "ոչ, ուղիղները բավական չեն")
LETTERS = ("ա)", "բ)", "գ)")
TAKEAWAY = (("Երկու ճանապարհ, տարբեր թվեր՝", "սահմանը գոյություն չունի"),
            ("Բոլոր ուղիղները, նույն թիվը՝", "սահմանը դեռ ապացուցված չէ"))
PAUSES = dict(predict_ask=6, choose_ask=7, slip_ask=6, slip_answer=5, bound_ask=6, task_ask=8)      # seconds of the ring

# ---------------------------------------------------------------- places
HOME = dict(x=-2.95, y=0.25)                                             # the picture beside the right column
PX, PW = 1.35, 5.5                                                       # the right column: its left edge, its width
FN_Y = 2.72                                                              # the function
SLOPE2 = float(np.degrees(np.arctan(2)))                                 # the line y = 2x
P = np.array([*ray(40.0, 0.9), 0.0])                                     # the point with the triangle and the cones
FOOT = P * [1, 0, 0]
FALL = 1.2                                                               # seconds of a usual appearance of several things


# ---------------------------------------------------------------- small flat things

def put(mob, x, y, width=PW):
    """Left end at x, middle at y, never wider than `width`."""
    fit(mob, width)
    return mob.move_to([x + mob.width / 2, y, 0])


def words(rows, size=26, color=INK, buff=0.12):
    rows = (rows,) if isinstance(rows, str) else rows
    return VGroup(*[label(r, size, color) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def check_mark(size=40):
    return tex(r"\checkmark", size, INK)


def cross_mark(size=0.14, color=INK):
    return VGroup(Line([-size, -size, 0], [size, size, 0]), Line([-size, size, 0], [size, -size, 0])).set_stroke(color, 4.5)


def pulse(*mobs, s=1.16):
    return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]


def box(w, h, color=INK, fill=0.0):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2.5).set_fill(BG, opacity=fill)


def framed(mob, pad=0.12, color=INK):
    return box(mob.width + 2 * pad, mob.height + 2 * pad, color).move_to(mob)


class Frac(VGroup):
    """lead num/den: the pieces of the numerator and of the denominator can be shown and framed one by one."""

    def __init__(self, num, den, lead=None, size=42, color=INK, tail=None, gap=0.14):
        super().__init__()
        self.num, self.den = tex_parts(num, size, color), tex_parts(den, size, color)
        wide = max(self.num.width, self.den.width) + 0.16
        self.bar = Line([-wide / 2, 0, 0], [wide / 2, 0, 0], color=color, stroke_width=2.6)
        self.num.next_to(self.bar, UP, buff=0.12)
        self.den.next_to(self.bar, DOWN, buff=0.13)
        self.lead = self.tail = None
        self.add(self.num, self.bar, self.den)
        if lead is not None:
            self.lead = tex_parts(lead if isinstance(lead, (list, tuple)) else [lead], size, color).next_to(self.bar, LEFT, buff=gap)
            self.add(self.lead)
        if tail is not None:
            self.tail = tex(tail, size, color).next_to(self.bar, RIGHT, buff=0.16)
            self.add(self.tail)


class Ways:
    """The table of ways: every way that has been walked leaves a row with its height."""
    TOP, STEP = 1.72, 0.47

    def __init__(self, x=PX, x1=PX + 2.35, y=None, size=36):
        self.x, self.x1, self.y, self.size, self.rows = x, x1, self.TOP if y is None else y, size, []
        a, b = label(W["way"], 22, MUTED), label(W["height"], 22, MUTED)
        a.move_to([x + a.width / 2, self.y, 0])
        b.move_to([x1 + b.width / 2, self.y, 0])
        b.align_to(a, UP)
        rule = Line([x, self.y - 0.24, 0], [x1 + b.width + 0.1, self.y - 0.24, 0], color=MUTED, stroke_width=1.8)
        self.head = VGroup(a, b, rule)

    def at(self, i):
        return self.y - 0.52 - self.STEP * i

    def cell(self, i, s, right=True, color=INK):
        m = s if not isinstance(s, str) else tex(s, self.size, color)
        x = self.x1 if right else self.x
        return m.move_to([x + m.width / 2, self.at(i), 0])

    def row(self, left, right, color=INK):
        """A new row; returns the animations."""
        i = len(self.rows)
        r = VGroup(self.cell(i, left, False, color), self.cell(i, right, True, color))
        self.rows.append(r)
        return [FadeIn(r, shift=UP * 0.08)]

    def value(self, i, right, color=INK):
        """Another height in row i."""
        old, new = self.rows[i][1], self.cell(i, right, True, color)
        self.rows[i] = VGroup(self.rows[i][0], new)
        return [FadeOut(old), FadeIn(new, scale=1.3)]

    def frame(self, i):
        r = self.rows[i]
        return box(r.width + 0.3, 0.46).move_to([r.get_left()[0] + r.width / 2, self.at(i), 0])

    def mobs(self):
        return [self.head, *self.rows]


class Card:
    """A question with three lettered options in the right column, under the function and the table."""

    def __init__(self, question, options, top, size=25, low=-2.52):
        x0, x1 = PX - 0.22, PX + PW + 0.12
        self.frame = box(x1 - x0, top - low).move_to([(x0 + x1) / 2, (top + low) / 2, 0])
        self.question = put(question, PX, 0, PW - 0.1)
        self.rows = VGroup(*[label(f"{a}  {o}", size) for a, o in zip(LETTERS, options)])      # one text: one baseline
        self.rows.scale(min(1.0, (PW - 0.7) / max(r.width for r in self.rows)))      # all three in one size
        room = top - 0.18 - (Film.STOP[1] + 0.36)                         # between the upper edge and the pause sign
        heights = [self.question.height, *[r.height for r in self.rows]]
        gap = (room - sum(heights)) / len(heights)
        y = top - 0.18
        for m, h in zip((self.question, *self.rows), heights):
            put(m, PX + (0 if m is self.question else 0.12), y - h / 2, PW - 0.7)
            y -= h + gap
        self.marks = []

    def mark(self, i, good):
        m = check_mark() if good else cross_mark()
        m.next_to(self.rows[i], RIGHT, buff=0.25)
        self.marks.append(m)
        return FadeIn(m, scale=1.4)

    def mobs(self):
        return [self.frame, self.question, self.rows, *self.marks]


class Bars(VMobject):
    """A bar of the length get() with its left end at (x, y); the same mobject in every frame."""

    def __init__(self, get, x, y, h=0.2, color=INK, fill=0.55):
        super().__init__(stroke_color=color, stroke_width=2.4)
        self.set_fill(color, opacity=fill)

        def redo(m):
            a, b = get()
            m.set_points_as_corners([[x + a, y - h / 2, 0], [x + b, y - h / 2, 0], [x + b, y + h / 2, 0], [x + a, y + h / 2, 0], [x + a, y - h / 2, 0]])
        redo(self)
        self.add_updater(redo)


class MaTwoVarsNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_two_vars"
    BEATS = ("hook", "definition", "every_way", "axes", "predict_ask", "predict_answer", "choose_ask", "choose_answer", "no_limit",
             "turn", "lines", "slip_ask", "slip_answer", "parabola", "crest", "bound_ask", "bound_answer", "cones", "task_ask",
             "task_answer", "takeaway", "closing")

    def construct(self):
        self.p = Picture(self, fn=sheet, x=0.0, y=0.08, zoom=0.78)
        self.gone, self.items = [], []                                   # flat things and parts of the picture to clear later
        self.run_beats()

    # ---------- helpers

    def leave(self, *mobs):
        self.gone += mobs

    def leave_items(self, *items):
        self.items += items

    def clear(self, *more, keep=()):
        """Animations that take away what the last beats left."""
        out = [FadeOut(m) for m in (*self.gone, *more) if m not in keep]
        for i in self.items:
            h = i.hide()                                                 # a Way gives several animations
            out += h if isinstance(h, list) else [h]
        self.gone, self.items = [m for m in self.gone if m in keep], []
        return out

    def rows(self, *mobs):
        """Bring flat things in and remember them."""
        self.leave(*mobs)
        return [FadeIn(m, shift=UP * 0.08) for m in mobs]

    def rest(self, until):
        """Wait until this time of the scene, if it is at least a frame away."""
        if until - self.renderer.time > 1 / config.frame_rate:
            self.wait(until - self.renderer.time)

    def stop(self, text):
        """The pause sign, at its fixed place."""
        s = VGroup(pause_icon(INK), label(text, 26)).arrange(RIGHT, buff=0.25)
        fit(s, 3.7)
        return s.move_to([self.STOP[0] + s.width / 2, self.STOP[1], 0])

    def example(self, n):
        m = label(EXAMPLE.format(n), 24, MUTED)
        return m.move_to([-6.75 + m.width / 2, 3.55, 0])

    def function(self, name, num, den):
        """The function at the top of the right column, in pieces."""
        return put(Frac(num, den, lead=f"{name}(x,y)=", size=42), PX, FN_Y)

    def walk(self, way, seconds, delay=0.0):
        """The walker comes in along the way; returns the animations that show him."""
        way.s.go(1.0, seconds, delay)
        return [*way.show(), way.walker.show()]

    def verdict(self, text, y=-2.17):
        return put(label(text, 28), PX, y)

    # ================================================================ how many ways

    def b_hook(self):
        self.beat("hook")
        p = self.p
        self.head = VGroup(label(TITLE, 36).move_to([0, 3.52, 0]), label(TITLE_2, 24, MUTED).move_to([0, 3.02, 0]))
        p.hole.now()                                                     # the first frame is the title and the point
        p.mob.update(0)
        self.add(self.head)
        self.until_phrase("մոտենալ կետին")
        p.flash((0, 0, 0))
        line = p.seg((-1.45, 0, 0), (1.45, 0, 0), MUTED, 2.4, band=FLOOR)
        self.play(line.grow(), run_time=1.2)
        self.until_phrase("ձախ և աջ")
        sides = [p.way(straight(a, both=False), veil=False) for a in (180.0, 0.0)]
        self.play(*self.walk(sides[0], 1.7), run_time=0.3)
        self.wait(0.4)
        self.play(*self.walk(sides[1], 1.7), run_time=0.3)
        self.until_phrase("հարթության վրա")
        self.play(p.floor.show(), line.hide(), *[a for w in sides for a in w.to(0.35)], *[w.walker.hide() for w in sides], run_time=1.0)
        self.trails = [p.way(g, veil=False) for g in self.three_ways()]
        self.until_phrase("ուղիղ, կոր")
        self.play(*self.walk(self.trails[0], 2.0), run_time=0.3)
        self.until_phrase("կոր, պարուրաձև")
        self.play(*self.walk(self.trails[1], 2.2), run_time=0.3)
        self.until_phrase("պարուրաձև")
        self.play(*self.walk(self.trails[2], 3.2), run_time=0.3)
        self.until_phrase("նույն թվին")
        a = p.tag(tex("A", 46), (0, 0, 0), (-0.24, 0.42))
        p.flash((0, 0, 0), size=1.4)
        self.play(a.show(), *[w.glow.animate(rate_func=there_and_back).set_value(1.7) for w in self.trails], run_time=1.4)
        self.until_phrase("ինչպե՞ս ստուգել")
        self.play(*self.subtitle(W["how"]), run_time=0.7)
        self.finish_beat()
        self.wait(0.5)
        self.leave_items(*sides, *self.trails, a)

    @staticmethod
    def three_ways():
        """A straight, a curved and a spiral way (the curve bends evenly with the distance: no power of x or y)."""
        return [[straight(205.0, both=False)[0]], [bent(35.0, 75.0)], [spiral(-55.0, 1.25)]]

    # ================================================================ the definition

    def b_definition(self):
        self.beat("definition")
        p = self.p
        self.until_phrase("Ֆունկցիայի արժեքը")
        p.view.fly(2.5, **VIEWS["M"], **HOME, zoom=1.0)
        self.play(*self.clear(self.head), *self.subtitle(None), run_time=0.8)
        spots = [np.array([*ray(a, r), 0.0]) for a, r in ((14, 1.0), (-35, 0.85), (75, 0.8), (130, 0.9), (185, 0.75), (240, 0.95), (290, 0.55), (60, 0.4))]
        tops = [p.up(q[:2])[0] for q in spots]
        posts = [p.seg(a, b, INK, 2.6, alpha=0.75) for a, b in zip(spots, tops)]
        feet, heads = [p.dot(q, INK, 0.055, glow=0) for q in spots], [p.dot(q, INK, 0.07) for q in tops]
        self.wait(0.7)
        self.play(feet[0].show(), posts[0].grow(), heads[0].show(), run_time=0.9)
        self.until_phrase("որպես բարձրություն")
        name = p.tag(label(W["height"], 24), (spots[0] + tops[0]) / 2, (1.2, 0.0))
        self.play(name.show(), *[a for f, s, h in zip(feet[1:], posts[1:], heads[1:]) for a in (f.show(), s.grow(), h.show())], run_time=1.0)
        self.until_phrase("կստացվի մակերևույթ")
        p.grown = Track(self, 0.02)
        p.grown.go(1.0, 1.7)
        p0 = p.tag(tex("P_0", 34), (0, 0, 0), (-0.46, -0.17))
        setup = put(tex(r"f\colon E\to\mathbb{R},\quad P_0\in E'", 32, MUTED), PX, 3.3)
        self.play(p.net.show(), *self.rows(setup), p0.show(), run_time=0.8)
        self.play(*[i.hide() for i in (*posts, *feet, *heads, name)], run_time=0.8)

        self.until_phrase("դրական էպսիլոն")
        p.A, p.eps, p.delta = Track(self, 0.5), Track(self, 0.2), Track(self, 1.0)
        axis = p.seg((0, 0, 0), (0, 0, 1.15), MUTED, 2.2)
        tags = [p.tag(tex(s, 32, c), (lambda k=k: p.side(p.A() + k * p.eps(), -1)), sh) for s, c, k, sh in
                (("A", INK, 0, (-0.28, 0.0)), (r"A+\varepsilon", ORANGE, 1, (-0.52, 0.14)), (r"A-\varepsilon", ORANGE, -1, (-0.52, -0.14)))]
        arrows = [p.measure(lambda: p.side(p.A(), 1, 1.15 * R), lambda s=s: p.side(p.A() + s * p.eps(), 1, 1.15 * R), ORANGE, 3.0, tip=0.13) for s in (1, -1)]
        tags += [p.tag(tex(r"\varepsilon", 32, ORANGE), lambda s=s: p.side(p.A() + s * p.eps() / 2, 1, 1.15 * R), (0.22, 0.02 * s)) for s in (1, -1)]
        q1 = put(tex(r"\forall\varepsilon>0", 40, ORANGE), PX, 2.3)
        g1 = label(W["all"], 22, MUTED).next_to(q1, DOWN, buff=0.12)
        self.play(axis.show(), p.layer.show(), *[t.show() for t in tags], *[a.show() for a in arrows], *self.rows(q1, g1), run_time=1.0)
        self.until_phrase("դրական դելտա")
        q2 = put(tex(r"\exists\delta>0", 40, BLUE), PX + 2.4, 2.3)
        g2 = label(W["exists"], 22, MUTED).next_to(q2, DOWN, buff=0.12)
        self.play(p.round.show(), *self.rows(q2, g2), run_time=0.8)
        self.until_phrase("շրջանի շառավիղը")
        d_tag = p.tag(tex(r"\delta", 36, BLUE), lambda: np.array([*(0.62 * p.delta() * ray(-20.0)), 0.0]), (0.06, -0.26))
        self.play(p.radius.grow(), d_tag.show(), run_time=0.8)
        self.until_phrase("մակերևույթը պետք է")
        p.broken.go(1.0, 0.5)
        p.delta.go(0.5, 1.7, delay=1.0)                                  # the largest disc of this picture that fits
        self.until_phrase("միայն կենտրոնը")
        self.play(p.hole.op.animate(rate_func=there_and_back).set_value(0.2), run_time=0.8)
        rule = put(tex_parts([r"P\in E,\ 0<|P-P_0|<\delta", r"\ \Rightarrow\ ", r"|f(P)-A|<\varepsilon"], 34), 0.75, 0.95, 6.1)
        g3, g4 = label(W["if"], 22, MUTED).next_to(rule[0], DOWN, buff=0.14), label(W["then"], 22, MUTED).next_to(rule[2], DOWN, buff=0.14)
        self.play(*self.rows(rule, g3, g4), run_time=0.9)
        self.until_phrase("ցանկացած էպսիլոնի")
        ring = framed(q1, 0.1, ORANGE)
        p.eps.go(0.1, 0.9)                                               # the old disc does not fit any more
        bad = p.dot((0.4, 0, 0.62), RED, 0.085, glow=1.4)
        self.play(Create(ring), run_time=0.8)
        self.play(bad.show(), run_time=0.5)
        self.wait(0.9)
        p.delta.go(0.25, 1.6)
        self.play(bad.hide(), FadeOut(ring), run_time=0.6)
        self.until_phrase("սահմանն է")
        lim = put(tex(r"\lim_{P\to P_0} f(P)=A", 44), PX, -0.6)
        self.play(*self.rows(lim), run_time=0.8)
        self.finish_beat()
        self.frame3d = (p.layer, p.round, p.radius, p.net, axis, *tags, *arrows, d_tag, p0)

    def b_every_way(self):
        self.beat("every_way")
        p = self.p
        p.broken.go(0.0, 0.3)
        p.eps.go(0.2, 0.9)
        p.delta.go(0.5, 0.9)
        self.until_phrase("ցանկացած ճանապարհ")
        ways = [p.way(g, sheet, width=3.8) for g in self.three_ways()]
        for w in ways:
            w.lift = Track(self, 1.0)
            w.thick = p.delta
        self.play(*[a for w, t in zip(ways, (3.4, 3.8, 5.0)) for a in self.walk(w, t)], run_time=0.6)
        self.until_phrase("շրջանի ներսում է")
        self.play(p.round.op.animate(rate_func=there_and_back).set_value(0.4), *[w.bold.animate.set_value(1.0) for w in ways], run_time=1.0)
        self.until_phrase("եթե սահմանը գոյություն ունի")
        self.play(*self.subtitle(W["every"]), run_time=0.7)
        self.until_phrase("ցանկացած ճանապարհ տանում է")
        p.flash((0, 0, 0.5), size=0.9)
        self.play(*[w.glow.animate(rate_func=there_and_back).set_value(1.6) for w in ways], run_time=1.4)
        self.finish_beat()
        self.leave_items(*self.frame3d, *ways)

    # ================================================================ the first function: two ways

    def b_axes(self):
        self.beat("axes")
        p = self.p
        self.until_phrase("Առաջին ֆունկցիայի")
        self.play(*self.clear(), *self.subtitle(None), run_time=0.7)
        p.set_surface(f1)
        self.ex = self.example(1)
        fn = self.fn = self.function("f", ["x", "y"], ["x^2", "+", "y^2"])
        self.play(FadeIn(self.ex), FadeIn(fn.lead), FadeIn(fn.bar), FadeIn(fn.num), run_time=0.6)
        self.until_phrase("իքս քառակուսի գումարած")
        self.play(FadeIn(fn.den), run_time=0.6)
        self.add(fn)
        self.until_phrase("որոշված չէ")
        p.flash((0, 0, 0), size=0.8)
        self.play(*pulse(fn.den), run_time=0.9)
        self.until_phrase("իքսերի առանցքով")
        self.wx, self.wy = p.way(straight(0.0), f1), p.way(straight(90.0), f1)
        self.play(*self.walk(self.wx, 2.6), run_time=0.4)
        self.until_phrase("ամբողջ ճանապարհին զրո է")
        self.t = t = Ways()
        self.play(FadeIn(t.head), *t.row("y=0", "0"), run_time=0.7)
        self.until_phrase("Իգրեկների առանցքով")
        self.play(*self.walk(self.wy, 1.7), self.wx.walker.hide(), run_time=0.4)
        self.play(*t.row("x=0", "0"), run_time=0.6)
        self.finish_beat()
        self.play(self.wy.walker.hide(), run_time=0.3)

    def b_predict_ask(self):
        self.beat("predict_ask")
        t = self.t
        self.until_phrase("Երկու ճանապարհով էլ")
        self.frames = [t.frame(0), t.frame(1)]
        self.play(*[Create(f) for f in self.frames], run_time=0.8)
        self.until_phrase("Ի՞նչ կարելի է ասել")
        c = self.card = Card(label(W["limit"], 27), PREDICT, 0.25)
        self.allow_overlap(c.frame)
        self.play(FadeIn(c.frame), FadeIn(c.question), run_time=0.6)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(c.rows[0], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երկրորդ")
        self.play(FadeIn(c.rows[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երրորդ")
        self.play(FadeIn(c.rows[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        s = self.stop(THINK)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES["predict_ask"])
        self.play(FadeOut(s), run_time=0.3)

    def b_predict_answer(self):
        self.beat("predict_answer")
        p, c = self.p, self.card
        self.until_phrase("Ճիշտ է երկրորդը")
        right = framed(c.rows[1], 0.09)
        self.allow_overlap(right)
        self.play(c.mark(1, True), FadeIn(right), run_time=0.6)
        self.until_phrase("բոլոր մոտ կետերն")
        y, x0, x1 = Film.STOP[1] + 0.02, PX + 0.4, PX + 4.6               # at the place of the pause sign
        mid = (x0 + x1) / 2
        dot = VGroup(Rectangle(width=0.2, height=0.2, stroke_width=0).set_fill(BG, 1), Ellipse(0.17, 0.17, color=INK, stroke_width=3)).move_to([mid, y, 0])
        base = Line([x0, y, 0], [x1, y, 0], color=MUTED, stroke_width=2.4)
        sides = [Line([a, y, 0], [mid + s * 0.1, y, 0], color=INK, stroke_width=7) for a, s in ((x0, -1), (x1, 1))]
        self.play(FadeIn(base), FadeIn(dot), run_time=0.4)
        self.play(*[Create(s) for s in sides], run_time=1.2)
        self.until_phrase("երկու առանցքից դուրս")
        asks = [p.tag(tex("?", 48, INK), np.array([*ray(a, 0.78), 0.0]), (0, 0)) for a in (45, 135, 225, 315)]
        self.play(*[m.show() for m in asks], run_time=0.8)
        self.play(c.mark(0, False), run_time=0.5)
        self.until_phrase("այն զրո է")
        self.play(*pulse(self.t.rows[0], self.t.rows[1], s=1.1), c.mark(2, False), run_time=0.9)
        self.finish_beat()
        self.leave(*c.mobs(), right, base, dot, *sides, *self.frames)
        self.leave_items(*asks)

    # ================================================================ a line of one's own choice

    def b_choose_ask(self):
        self.beat("choose_ask")
        p, t = self.p, self.t
        self.until_phrase("դուք գտեք ճանապարհ")
        self.play(*self.clear(), run_time=0.6)
        self.play(*t.row("?", r"\neq 0\ ?"), run_time=0.6)
        hole = t.frame(2)
        self.play(Create(hole), run_time=0.6)
        self.until_phrase("սկզբնակետով անցնող ուղիղ")
        faint = [p.way(straight(a), f1, start=1.0, veil=False) for a in (28.0, SLOPE2, 112.0, 152.0)]
        own = put(tex(r"y=kx,\quad k\neq 0", 34, MUTED), PX, -0.35)
        self.play(*[a for w in faint for a in w.to(0.34)], *self.rows(own), run_time=0.8)
        self.until_phrase("իգրեկը հավասար է երկու իքսի")
        self.w2 = p.way(straight(SLOPE2), f1, start=1.0)
        old = t.rows[2]
        t.rows[2] = VGroup(t.cell(2, "y=2x", False), t.cell(2, "?"))
        name = p.tag(tex("y=2x", 34), np.array([*ray(SLOPE2, 1.32), 0.0]), (0.52, 0.14))
        self.play(*self.w2.show(), name.show(), FadeOut(old), FadeIn(t.rows[2]), run_time=0.7)
        self.until_phrase("Տեղադրեք")
        put_in = put(Frac([r"x\cdot", r"\square"], ["x^2", "+", r"\square^2"], size=42, tail="=\\ ?"), PX, -1.15)
        self.play(FadeIn(put_in, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        s = self.stop(COMPUTE)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES["choose_ask"])
        self.play(FadeOut(s), run_time=0.3)
        self.leave(put_in, hole)
        self.leave_items(*faint)
        self.name2 = name

    def b_choose_answer(self):
        self.beat("choose_answer")
        p, t = self.p, self.t
        self.until_phrase("երկու հինգերորդ")
        self.w2.lift.go(1.0, 1.3)
        self.play(*t.value(2, tex(r"\tfrac25", 31)), *self.clear(), run_time=0.8)
        self.until_phrase("երկու իքս քառակուսի")
        a = Frac([r"x\cdot 2x"], ["x^2", "+", "4x^2"], size=40)
        b = Frac(["2", "x^2"], ["5", "x^2"], lead="=", size=40, tail=r"=\tfrac25")
        calc = put(VGroup(a, b).arrange(RIGHT, buff=0.16), PX, -1.13)
        b.shift(UP * (a.bar.get_y() - b.bar.get_y()))
        self.play(FadeIn(a.num), FadeIn(a.bar), FadeIn(b.lead), FadeIn(b.num), FadeIn(b.bar), run_time=0.7)
        self.until_phrase("հինգ իքս քառակուսի")
        self.play(FadeIn(a.den), FadeIn(b.den), run_time=0.7)
        self.until_phrase("իքսի քառակուսին կրճատվում է")
        cuts = [Line(m.get_corner(DOWN + LEFT), m.get_corner(UP + RIGHT), color=INK, stroke_width=2.6) for m in (b.num[1], b.den[1])]
        self.allow_overlap(*cuts)
        note = tex(r"x\neq 0", 32, MUTED).next_to(calc, RIGHT, buff=0.35)
        self.play(*[Create(c) for c in cuts], FadeIn(b.tail), FadeIn(note), run_time=0.8)
        self.until_phrase("հայտարարը՝ նույնպես")
        small, y1, y2 = ValueTracker(1.0), -1.96, -2.3
        bars = [Bars(lambda n=n: (0.0, 0.72 * n * small.get_value() + 0.01), PX + 0.75, y) for n, y in ((2, y1), (5, y2))]
        names = [tex(s, 30).move_to([PX + 0.3, y, 0]) for s, y in (("2x^2", y1), ("5x^2", y2))]
        self.play(*[FadeIn(m) for m in (*bars, *names)], run_time=0.5)
        self.play(small.animate.set_value(0.04), run_time=1.8)
        self.until_phrase("ձեր թիվը ստուգեք")
        self.play(*[FadeOut(m) for m in (*bars, *names)], *t.row("y=kx", tex_parts([r"k/(1+k^2)", r"\ \neq 0"], 34)), run_time=0.7)
        nonzero = t.rows[3][1][1]
        self.until_phrase("այն էլ զրո չէ")
        self.play(*pulse(nonzero, s=1.35), run_time=0.9)
        self.until_phrase("Ամեն ուղղի երկայնքով")
        run = p.way(straight(SLOPE2), f1)
        run.lift = Track(self, 1.0)
        run.s.go(1.0, 3.2)
        self.play(run.walker.show(), run_time=0.4)
        self.finish_beat()
        self.wait(1.0)
        self.leave(a, b, *cuts, note)
        self.leave_items(run.walker, self.name2)

    # ================================================================ two ways, two numbers

    def b_no_limit(self):
        self.beat("no_limit")
        p, t = self.p, self.t
        self.until_phrase("երկու ճանապարհ տանում են")
        # another picture of the same two ways: from the side and with taller heights, so it comes with an axis of heights
        self.play(p.master.animate.set_value(0.0), *self.clear(), FadeOut(t.rows[3]), run_time=0.5)
        for i in (self.wy.line, self.wy.shadow):
            i.now(0.0)
        p.view.jump(**VIEWS["S"], y=-0.75)
        p.tall = 2.3
        foot = lambda z: p.side(z, -1, 1.25 * R)
        axis = [p.seg(lambda: foot(-0.05), lambda: foot(0.53), MUTED, 2.6)]
        for z in (0.0, 0.2, 0.4):
            axis.append(p.seg(lambda z=z: p.side(z, -1, 1.23 * R), lambda z=z: p.side(z, -1, 1.27 * R), MUTED, 2.6))
        marks = [p.tag(tex(s, 32, MUTED), (lambda z=z: foot(z)), (-0.3, 0.0)) for s, z in (("0", 0.0), (r"\tfrac15", 0.2), (r"\tfrac25", 0.4))]
        marks.append(p.tag(label(W["height"], 22, MUTED), lambda: foot(0.53), (0.42, 0.24)))
        marks += [p.tag(tex(s, 32), np.array([*-ray(a, 0.86), z]), (0.0, 0.27)) for s, a, z in (("y=2x", SLOPE2, 0.4),)]
        marks.append(p.tag(tex("y=0", 32), np.array([*-ray(0.0, 0.86), 0.0]), (0.0, -0.4)))
        for i in axis:
            i.now()
        for m in marks:
            m.op.set_value(1.0)
        self.play(p.master.animate.set_value(1.0), run_time=0.6)
        self.until_phrase("զրոյի և")
        f0 = t.frame(0)
        self.play(Create(f0), run_time=0.5)
        self.until_phrase("երկու հինգերորդի")
        f2_ = t.frame(2)
        self.play(Create(f2_), run_time=0.5)

        self.until_phrase("էպսիլոնը մեկ տասներորդ")
        p.A, p.eps, p.delta = Track(self, 0.0), Track(self, 0.1), Track(self, 1.0)
        a_tag = p.tag(VGroup(Line([0, 0, 0], [0.2, 0, 0], color=INK, stroke_width=3), tex("A", 34)).arrange(RIGHT, buff=0.1), lambda: p.side(p.A(), 1), (0.38, 0.0))
        e1 = put(tex(r"\varepsilon=\tfrac1{10}", 40, ORANGE), PX, -0.34)
        own = put(VGroup(label(W["yours"], 22, MUTED), tex(r"c\neq 0,\ \ \varepsilon=\tfrac{|c|}{4}", 32, MUTED)).arrange(RIGHT, buff=0.18), PX, -1.6)
        self.play(p.layer.show(), a_tag.show(), *self.rows(e1, own), run_time=0.8)
        self.until_phrase("լայնությունը մեկ հինգերորդ է")
        wide = p.measure(lambda: p.side(p.A() - p.eps(), 1), lambda: p.side(p.A() + p.eps(), 1), ORANGE)
        e2 = tex(r"2\varepsilon=\tfrac15", 40, ORANGE).next_to(e1, RIGHT, buff=0.7)
        self.play(wide.show(), *self.rows(e2), run_time=0.7)

        self.until_phrase("Ցանկացած շրջանի մեջ")
        out = lambda z: abs(z - p.A()) >= p.eps() - 1e-9
        spot = [lambda: np.array([p.delta() / 2, 0.0, 0.0]), lambda: np.array([*ray(SLOPE2, p.delta() / 2), 0.4])]
        dots = [p.dot(s, (lambda z=z: RED if out(z) else INK), 0.095, glow=1.2) for s, z in zip(spot, (0.0, 0.4))]
        post = p.seg(lambda: spot[1]() * [1, 1, 0], spot[1], INK, 2.0, alpha=0.5)
        for w in (self.wx, self.w2):
            w.thick = p.delta
        self.play(p.round.show(), post.show(), *[d.show() for d in dots], *[w.bold.animate.set_value(1.0) for w in (self.wx, self.w2)], run_time=0.6)
        p.delta.go(0.2, 3.4)
        self.until_phrase("երկու հինգերորդ բարձրության")
        gap = p.measure(lambda: p.side(0.0, -1), lambda: p.side(0.4, -1))
        e3 = put(tex_parts([r"\tfrac25-0=\tfrac25", ">", r"\tfrac15"], 40), PX, -1.0)
        e3[2].set_color(ORANGE)
        self.play(gap.show(), *self.rows(e3), run_time=0.7)
        self.until_phrase("Ինչ Ա թիվ էլ")
        p.A.go(0.4, 1.7)
        p.A.go(0.2, 1.2, delay=2.0)
        self.until_phrase("չեն տեղավորվում")
        self.play(*[d.op.animate(rate_func=there_and_back).set_value(0.35) for d in dots], run_time=0.9)
        self.until_phrase("Սահմանը գոյություն չունի")
        v = self.verdict(W["no"])
        self.play(*self.rows(v), run_time=0.6)
        self.until_phrase("բավական էր երկու ճանապարհ")
        self.play(*self.subtitle(W["two_ways"]), *pulse(f0, f2_, s=1.1), run_time=0.8)
        self.finish_beat()
        self.leave(f0, f2_, *t.mobs()[:4])
        self.leave_items(p.layer, p.round, a_tag, wide, gap, post, *dots, *axis, *marks, self.wx, self.w2)

    # ================================================================ all lines at once

    def b_turn(self):
        self.beat("turn")
        p = self.p
        self.until_phrase("պտտենք ուղիղը")
        self.play(p.master.animate.set_value(0.0), *self.clear(), *self.subtitle(None), run_time=0.5)
        p.view.jump(**VIEWS["M"], **HOME)                                # back to the picture in which heights are true
        p.tall, p.sweep = 1.0, Track(self, 0.0)
        p.net.now()
        arc = p.curve(lambda: np.column_stack([ray(np.linspace(14, 62, 30), 1.36), np.zeros(30)]), MUTED, 3.2, glow=0, band=FLOOR, head=0.2)
        self.play(p.master.animate.set_value(1.0), run_time=0.6)
        self.play(arc.grow(), run_time=0.8)
        self.until_phrase("Սկսենք իքսերի առանցքից")
        angle = lambda: p.sweep()
        bar = p.way(straight(angle), f1, start=1.0, width=5.4, veil=False)      # the surface behind it is only being drawn
        bar.lift = Track(self, 1.0)
        end = lambda k: np.array([*(k * ray(angle(), 1.25)), np.sin(2 * np.radians(angle())) / 2])
        posts = [p.seg(lambda k=k: end(k) * [1, 1, 0], lambda k=k: end(k), INK, 2.4, alpha=0.6) for k in (1, -1)]
        tips = [p.dot(lambda k=k: end(k), INK, 0.075) for k in (1, -1)]
        word = put(label(W["height"], 28), PX, 0.85)
        # always two decimals and the sign in front of a fixed place: the digits stay where they are (2e-6: not a whole number)
        num = LiveNumber(lambda: abs(round(float(end(1)[2]), 2)) + 2e-6, [PX + 3.28, 0.85, 0], size=60, left=True)
        sign = tex("-", 60).move_to([PX + 3.0, 0.85, 0])
        sign.add_updater(lambda m: m.set_opacity(num.op.get_value() if end(1)[2] < -0.005 else 0.0))
        self.add(num, sign)
        self.play(*bar.show(), *[i.show() for i in (*posts, *tips)], FadeIn(word), num.show(), run_time=0.8)

        self.until_phrase("Ուղիղը միշտ")
        p.sweep.go(45.0, self.cue("երբ իգրեկը հավասար է իքսի"))
        self.play(arc.hide(), run_time=0.6)
        self.until_phrase("երբ իգրեկը հավասար է իքսի")
        on_x = p.tag(tex("y=x", 34), np.array([*ray(45.0, 1.34), 0.0]), (0.5, -0.1))
        self.play(on_x.show(), run_time=0.5)
        self.until_phrase("մեկ երկրորդ։ Իգրեկների")
        p.sweep.go(90.0, max(2.0, self.cue("նորից զրո է") - 0.4), delay=0.4, speed=14.0)
        half = p.tag(tex(r"\tfrac12", 44), lambda: np.array([*ray(45.0, 1.25), 0.5]), (0.02, 0.5))
        self.play(half.show(), *[t.op.animate(rate_func=there_and_back).set_value(0.4) for t in tips], run_time=0.6)
        self.until_phrase("Իգրեկների առանցքի վրա")
        self.until_phrase("նորից զրո է")
        p.sweep.go(135.0, max(1.5, self.cue("մինուս մեկ երկրորդ")))
        self.play(on_x.hide(), half.hide(), run_time=0.6)
        self.until_phrase("մինուս մեկ երկրորդ")
        low = p.tag(tex(r"-\tfrac12", 44), lambda: np.array([*-ray(135.0, 1.25), -0.5]), (0.3, -0.42))
        self.play(low.show(), run_time=0.5)
        self.until_phrase("Ուղղի թողած հետքը")
        p.sweep.go(180.0, max(2.0, self.cue("ամեն ինչ որոշում է ուղղությունը")))
        self.play(low.hide(), run_time=0.8)
        self.until_phrase("ամեն ինչ որոշում է ուղղությունը", lead=0.0)
        self.play(*bar.hide(), *[i.hide() for i in (*posts, *tips)], num.hide(), FadeOut(word), run_time=0.7)
        self.remove(sign)
        p.shine.go(1.0, 0.7)
        p.shine.go(0.0, 1.0, delay=0.75)
        rule = put(tex(r"y=kx:\quad f=\frac{k}{1+k^2}", 42), PX, 0.75)
        self.play(*self.rows(rule), run_time=0.7)
        self.finish_beat()
        self.wait(1.5)
        self.leave_items(p.net)

    # ================================================================ the second function: all lines

    def b_lines(self):
        self.beat("lines")
        p = self.p
        self.until_phrase("Երկրորդ ֆունկցիայի")
        self.play(*self.clear(self.fn, self.ex), run_time=0.7)
        p.sweep = Track(self, 180.0)
        p.set_surface(f2, SLOPES)
        self.ex = self.example(2)
        fn = self.fn = self.function("g", ["x^2", "y"], ["x^4", "+", "y^2"])
        self.play(FadeIn(self.ex), FadeIn(fn.lead), FadeIn(fn.bar), FadeIn(fn.num), run_time=0.6)
        self.until_phrase("իքսի չորրորդ աստիճան")
        self.play(FadeIn(fn.den), run_time=0.6)
        self.add(fn)
        self.until_phrase("Առանցքների վրա")
        t = self.t = Ways()
        axes = [p.way(straight(a), f2) for a in (0.0, 90.0)]
        self.play(*[a for w in axes for a in self.walk(w, 1.5)], FadeIn(t.head), *t.row("y=0", "0"), *t.row("x=0", "0"), run_time=0.7)
        self.until_phrase("կրճատելուց հետո")
        fr = put(Frac(["k", "x"], ["x^2", "+", "k^2"], lead="y=kx:", size=42, gap=0.35), PX, -0.95)
        fixed = VGroup(tex(r"k\neq 0", 32, MUTED), label(W["fixed"], 22, MUTED)).arrange(RIGHT, buff=0.15)
        put(fixed, PX, -1.72)
        self.play(*[w.walker.hide() for w in axes], *self.rows(fr, fixed), run_time=0.8)
        self.until_phrase("համարիչը ձգտում է զրոյի")
        n0 = tex(r"\to 0", 38).next_to(fr.num, RIGHT, buff=0.55)
        d0 = tex(r"\to k^2>0", 38).next_to(fr.den, RIGHT, buff=0.25)
        n0.align_to(d0, LEFT)
        self.play(*self.rows(n0), *pulse(fr.num), run_time=0.7)
        self.until_phrase("հայտարարը՝ ոչ")
        around = framed(fr.den, 0.07)
        self.allow_overlap(around)
        self.play(Create(around), *self.rows(d0), run_time=0.7)
        self.leave(around)
        self.until_phrase("դրանք էլ են տանում զրոյի")
        three = [p.way(straight(a), f2) for a in (45.0, float(np.degrees(np.arctan(0.5))), 135.0)]
        for w in three:
            w.lift = Track(self, 1.0)
        self.play(*[a for w, s in zip(three, (1.6, 1.8, 2.0)) for a in self.walk(w, s)], *t.row("y=kx", r"\to 0"), run_time=0.7)
        self.finish_beat()
        self.lines3 = [*axes, *three]

    def b_slip_ask(self):
        self.beat("slip_ask")
        self.until_phrase("Ահա մի դատողություն")
        said = self.said = words(W["claim"], 24, buff=0.08)
        said.move_to([-6.75 + said.width / 2, 2.96, 0])
        c = self.card = Card(label(W["agree"], 27), SLIP, 0.0)
        self.allow_overlap(c.frame)
        self.play(*self.clear(), *[w.walker.hide() for w in self.lines3], *[a for w in self.lines3 for a in w.to(0.6)], run_time=0.5)
        self.play(FadeIn(said, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Համաձա՞յն եք")
        self.play(FadeIn(c.frame), FadeIn(c.question), run_time=0.5)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(c.rows[0], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երկրորդ")
        self.play(FadeIn(c.rows[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երրորդ")
        self.play(FadeIn(c.rows[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        s = self.stop(THINK)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES["slip_ask"])
        self.play(FadeOut(s), run_time=0.3)

    # ================================================================ not all ways are lines

    def b_slip_answer(self):
        self.beat("slip_answer")
        p, c, t, fn = self.p, self.card, self.t, self.fn
        self.until_phrase("Ճիշտ է երրորդը")
        right = framed(c.rows[2], 0.09)
        self.allow_overlap(right)
        self.play(c.mark(2, True), FadeIn(right), run_time=0.6)
        self.until_phrase("Իգրեկների առանցքն էլ")
        self.play(*pulse(t.rows[1], s=1.15), c.mark(1, False), run_time=0.8)
        self.until_phrase("նաև կորով")
        self.play(c.mark(0, False), run_time=0.4)
        self.par = p.way([parabola(1), parabola(-1)], f2)
        self.par.s.go(1.0, 2.0)
        self.play(*self.par.show(), *[a for w in self.lines3 for a in w.to(0.28)], *[FadeOut(m) for m in (*c.mobs(), right, self.said)], run_time=0.8)
        self.until_phrase("իգրեկը հավասար է իքսի քառակուսուն")
        self.par_name = p.tag(tex("y=x^2", 36), np.array([0.92, 0.846, 0.0]), (0.62, 0.2))
        self.play(self.par_name.show(), *t.row("y=x^2", "?"), run_time=0.7)
        self.until_phrase("հավասար են")
        around = [framed(m, 0.07) for m in (fn.den[0], fn.den[2])]
        self.allow_overlap(*around)
        eq = put(tex("y^2=(x^2)^2=x^4", 38), PX, -1.0)
        self.play(*[Create(a) for a in around], FadeIn(eq, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("Դադար տվեք")
        s = self.stop(COMPUTE)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES["slip_answer"])
        self.play(FadeOut(s), run_time=0.3)
        self.leave(*around, eq)

    def b_parabola(self):
        self.beat("parabola")
        p, t = self.p, self.t
        self.until_phrase("Մեկ երկրորդ")
        self.par.lift.go(1.0, 1.3)
        self.par.red.go(1.0, 1.3)
        self.play(*t.value(3, tex(r"\tfrac12", 31, RED), RED), *self.clear(), run_time=0.8)
        t.rows[3][0].set_color(RED)
        self.until_phrase("ամբողջ ճանապարհին")
        run = p.way([parabola(1), parabola(-1)], f2)
        run.lift, run.red = Track(self, 1.0), Track(self, 1.0)
        run.s.go(1.0, 2.6)
        self.play(run.walker.show(), run_time=0.4)
        self.until_phrase("իքսի չորրորդ աստիճանն")
        a = Frac([r"x^2\cdot x^2"], ["x^4", "+", "x^4"], size=40)
        b = Frac(["x^4"], ["2x^4"], lead="=", size=40, tail=r"=\tfrac12")
        put(VGroup(a, b).arrange(RIGHT, buff=0.16), PX, -1.12)
        b.shift(UP * (a.bar.get_y() - b.bar.get_y()))
        self.play(*[FadeIn(m) for m in (a.num, a.bar, b.lead, b.num, b.bar)], run_time=0.7)
        self.until_phrase("դրա կրկնապատիկը")
        self.play(*[FadeIn(m) for m in (a.den, b.den, b.tail)], run_time=0.7)
        self.until_phrase("սահմանը մեկ երկրո՞րդ է")
        lim = put(tex(r"\lim g=\tfrac12\ ?", 42), PX, -2.12)
        self.play(FadeIn(lim, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Ոչ։")
        no = cross_mark(0.2).next_to(lim, RIGHT, buff=0.3)
        self.play(FadeIn(no, scale=1.4), run_time=0.4)
        self.until_phrase("Ուղիղները տանում են")
        g1 = t.frame(2)
        self.play(Create(g1), run_time=0.5)
        self.until_phrase("պարաբոլը՝ մեկ երկրորդի")
        g2 = t.frame(3).set_stroke(RED)
        self.play(Create(g2), run_time=0.5)
        self.until_phrase("գոյություն չունի")
        v = self.verdict(W["no"])
        self.play(FadeOut(lim), FadeOut(no), FadeIn(v), run_time=0.6)
        self.finish_beat()
        self.leave(a, b, v, g1, g2)
        self.leave_items(run.walker, self.par_name)

    def b_crest(self):
        self.beat("crest")
        p = self.p
        self.until_phrase("Ինչո՞ւ ուղիղները")
        self.play(*self.clear(), p.net.show(), *[a for w in self.lines3 for a in w.hide()], run_time=1.1)
        self.until_phrase("Ցանկացած թեք ուղիղ")
        lk = Track(self, np.log(0.8))                                    # ln k: the crossing moves evenly on its way to the hole
        k = lambda: float(np.exp(lk()))
        line = p.way(straight(lambda: float(np.degrees(np.arctan(k()))), dense=True), f2, start=1.0, n=140)
        line.lift = Track(self, 1.0)
        self.play(*line.show(), run_time=0.8)
        self.until_phrase("ևս մեկ կետում")
        foot, top = (lambda: np.array([k(), k() ** 2, 0.0])), (lambda: np.array([k(), k() ** 2, 0.5]))
        post, low, high = p.seg(foot, top, INK, 2.8, alpha=0.8), p.dot(foot, INK, 0.06, glow=0.3), p.dot(top, INK, 0.1, glow=1.3)
        name = p.tag(tex("(k,k^2)", 32), foot, (0.62, -0.2))
        half = p.tag(tex(r"\tfrac12", 38), top, (0.1, 0.5))
        self.play(post.grow(), low.show(), high.show(), name.show(), half.show(), run_time=0.8)
        self.until_phrase("Ուղիղը մոտեցնենք")
        lk.go(np.log(0.15), 5.0)
        note = put(tex_parts([r"k\to 0^+", r":\quad (k,k^2)\to(0,0)"], 38), PX, -0.75)
        keep = put(tex(r"g(k,k^2)=\frac{k^4}{2k^4}=\frac12", 38), PX, -1.6)
        self.play(*self.rows(note), run_time=0.7)
        self.until_phrase("բարձրությունը չի փոխվում")
        self.play(*self.rows(keep), run_time=0.7)
        self.until_phrase("Ամեն ուղիղ առանձին")
        self.rest(lk.arrives)
        p.flash((0, 0, 0), size=0.7)
        self.play(*pulse(self.t.rows[2], s=1.12), run_time=0.9)
        self.until_phrase("ցանկացած շրջանի մեջ")
        p.delta = Track(self, 0.6)
        p.delta.go(0.12, 2.6, delay=0.4)
        lk.go(np.log(0.05), 2.6, delay=0.3)                              # ahead of the disc, always inside
        self.play(p.round.show(), name.hide(), run_time=0.4)
        self.finish_beat()
        self.rest(p.delta.arrives)
        self.leave(*self.t.mobs())
        self.leave_items(line, post, low, high, half, p.round, self.par, p.net)

    # ================================================================ a bound

    def b_bound_ask(self):
        self.beat("bound_ask")
        p = self.p
        self.until_phrase("ինչպե՞ս ապացուցել")
        self.play(*self.clear(self.fn, self.ex), *self.subtitle(W["how"]), run_time=0.8)
        p.set_surface(f3)
        self.until_phrase("Երրորդ ֆունկցիայի")
        self.ex = self.example(3)
        fn = self.fn = self.function("h", ["x^2", "y"], ["x^2", "+", "y^2"])
        self.play(FadeIn(self.ex), *[FadeIn(m) for m in (fn.lead, fn.bar, fn.num)], p.net.show(), run_time=0.8)
        self.until_phrase("իքս քառակուսի գումարած")
        self.play(FadeIn(fn.den), *self.subtitle(None), run_time=0.6)
        self.add(fn)
        self.until_phrase("Միակ թեկնածուն")
        t = self.t = Ways()
        axes = [p.way(straight(a), f3, start=1.0) for a in (0.0, 90.0)]
        guess = tex(r"A=0\ ?", 38).move_to([PX + 4.75, t.at(0) - 0.23, 0])
        self.play(FadeIn(t.head), *t.row("y=0", "0"), *t.row("x=0", "0"), *[a for w in axes for a in w.show()], FadeIn(guess), run_time=0.8)
        self.until_phrase("Իգրեկը դուրս բերենք")
        fr = self.fr = put(Frac(["x^2"], ["x^2", "+", "y^2"], lead=["h=", "y", r"\cdot"], size=42, gap=0.3), PX, -0.45)
        self.play(TransformFromCopy(fn.num[1], fr.lead[1]), FadeIn(fr.lead[0]), FadeIn(fr.lead[2]), run_time=0.8)
        self.play(FadeIn(fr.num), FadeIn(fr.bar), FadeIn(fr.den), run_time=0.5)
        self.until_phrase("Ամենաշատը որքա՞ն")
        around = self.around = box(fr.den.width + 0.36, fr.num.height + fr.den.height + 0.5).move_to([fr.bar.get_x(), (fr.num.get_top()[1] + fr.den.get_bottom()[1]) / 2, 0])
        self.allow_overlap(around)
        most = self.most = VGroup(label(W["most"], 25), tex("?", 40)).arrange(RIGHT, buff=0.18).next_to(around, DOWN, buff=0.14)
        self.play(Create(around), FadeIn(most), run_time=0.8)
        self.until_phrase("Դադար տվեք")
        s = self.stop(THINK)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES["bound_ask"])
        self.play(FadeOut(s), run_time=0.3)
        self.leave(*t.mobs(), guess)
        self.leave_items(*axes)

    def b_bound_answer(self):
        self.beat("bound_answer")
        p = self.p
        one = tex("1", 42).move_to(self.most[1])
        at_x = put(tex(r"y=0,\ x\neq 0:\quad \frac{x^2}{x^2+y^2}=1", 31, MUTED), PX, -2.27)
        self.until_phrase("Մեկ")
        self.play(FadeOut(self.most[1]), FadeIn(one, scale=1.4), *self.clear(), run_time=0.6)
        self.play(FadeIn(at_x, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("դրա մի մասն է")
        size, y = ValueTracker(1.0), 1.17
        part = Bars(lambda: (0.0, 2.5 * size.get_value() + 0.01), PX + 0.1, y, 0.34, INK, 0.6)
        rest = Bars(lambda: (2.5 * size.get_value() + 0.01, 4.3 * size.get_value() + 0.02), PX + 0.1, y, 0.34, MUTED, 0.2)
        n1 = tex("x^2", 32).add_updater(lambda m: m.move_to([PX + 0.1 + max(0.25, 1.25 * size.get_value()), y + 0.42, 0]))
        n2 = tex("y^2", 32, MUTED).add_updater(lambda m: m.move_to([PX + 0.1 + max(0.8, 3.4 * size.get_value()), y + 0.42, 0]))
        whole = tex("x^2+y^2", 32, MUTED).add_updater(lambda m: m.move_to([PX + 0.1 + max(0.6, 2.15 * size.get_value()), y - 0.46, 0]))
        for m in (n1, n2, whole):
            m.update(0)
        self.play(*[FadeIn(m) for m in (part, rest, n1, n2, whole)], run_time=0.6)
        self.play(size.animate.set_value(0.18), run_time=2.0)
        self.until_phrase("մեկից մեծ չի լինում")
        ineq = put(tex(r"0\le\frac{x^2}{x^2+y^2}\le 1", 40), PX, 1.02)
        self.play(*[FadeOut(m) for m in (part, rest, n1, n2, whole)], run_time=0.4)
        self.play(FadeIn(ineq, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("իգրեկի մոդուլից")
        chain = self.chain = put(tex_parts([r"|h|\le|y|", r"\le r"], 48), PX, -2.05)
        self.play(FadeOut(at_x), run_time=0.3)
        self.play(FadeIn(chain[0]), run_time=0.5)
        legs = [p.seg((0, 0, 0), FOOT, INK, 3.4, glow=0.3), p.seg(FOOT, P, INK, 4.6, glow=0.8), p.seg((0, 0, 0), P, INK, 4.6, glow=0.8)]
        tags = [p.tag(tex(s, 34), q, sh) for s, q, sh in (("|x|", FOOT / 2, (0.0, -0.3)), ("|y|", (FOOT + P) / 2, (0.34, -0.1)), ("r", P / 2, (-0.2, 0.22)))]
        spot = p.dot(P, INK, 0.08)
        self.play(p.net.to(0.35), spot.show(), legs[0].grow(), legs[1].grow(), tags[0].show(), tags[1].show(), run_time=0.9)
        self.until_phrase("հեռավորությունից")
        self.play(legs[2].grow(), tags[2].show(), FadeIn(chain[1]), run_time=0.8)
        self.until_phrase("էջը մեծ չէ")
        turn = ValueTracker(0.0)                                         # the leg |y| turns about P onto the hypotenuse
        a0, a1 = -90.0, 180.0 + 40.0 - 360.0
        leg = p.seg(P, lambda: P + np.array([*ray(a0 + (a1 - a0) * turn.get_value(), P[1]), 0.0]), INK, 7.0, glow=1.2)
        self.play(leg.show(), run_time=0.3)
        self.play(turn.animate(rate_func=lambda t: float(smooth(t))).set_value(1.0), run_time=1.4)
        self.finish_beat()
        self.leave(self.fr, self.around, self.most[0], one, ineq)
        self.triangle = (*legs[:2], *tags[:2], leg)
        self.hyp, self.r_tag, self.spot = legs[2], tags[2], spot

    # ================================================================ two cones

    def b_cones(self):
        self.beat("cones")
        p = self.p
        self.until_phrase("Ամեն կետից")
        p.view.fly(2.5, delay=0.5, **VIEWS["S"], zoom=0.95)
        up, down = (p.seg(P, P + [0, 0, s * 0.9], INK, 4.6, glow=0.8) for s in (1, -1))
        r_tags = [p.tag(tex("r", 34), P + [0, 0, s * 0.45], (0.24, 0.0)) for s in (1, -1)]
        self.play(*self.clear(), *[i.hide() for i in self.triangle], run_time=0.5)
        self.play(self.chain.animate.move_to([PX + self.chain.width / 2, 1.35, 0]), up.grow(), down.grow(), *[t.show() for t in r_tags], p.net.show(), run_time=1.2)
        self.until_phrase("երկու կոն")
        p.cones.now()
        p.cone.go(180.0, 2.6)                                            # from P half round: both ends of both generators
        self.until_phrase("դրանց միջև է")
        between = put(tex(r"-r\le h\le r", 42), PX, 0.65)
        self.rest(p.cone.arrives - 0.5)
        p.shine.go(1.0, 0.6)
        p.shine.go(0.0, 0.9, delay=0.65)
        p.view.fly(2.6, delay=0.3, zoom=1.14)                             # a little nearer before the layer comes
        self.play(*self.rows(between), *[i.hide() for i in (up, down, self.hyp, self.spot, *r_tags, self.r_tag)], run_time=0.8)
        self.until_phrase("Ցանկացած էպսիլոնի")
        p.A, p.eps, p.delta = Track(self, 0.0), Track(self, 0.5), Track(self, 0.5)
        e = put(tex_parts([r"\delta", "=", r"\varepsilon"], 44), PX, -0.2)
        e[0].set_color(BLUE)
        e[2].set_color(ORANGE)
        e_tag = p.tag(tex(r"\varepsilon", 36, ORANGE), lambda: p.side(p.eps(), -1), (-0.26, 0.0))
        self.play(p.layer.show(), e_tag.show(), run_time=0.7)
        self.until_phrase("դելտան վերցնենք հավասար")
        d_tag = p.tag(tex(r"\delta", 36, BLUE), lambda: np.array([*(p.delta() * ray(-20.0)), 0.0]), (0.24, -0.16))
        self.play(p.round.show(), p.radius.show(), d_tag.show(), *self.rows(e), run_time=0.8)
        self.until_phrase("Շրջանի ներսում")
        p.only.go(1.0, 1.0)
        strict = put(tex_parts([r"0<r<\delta=\varepsilon", r"\ \Rightarrow\ ", r"|h|\le r<\varepsilon"], 40), PX, -1.05)
        self.play(*self.rows(strict), p.cones.to(0.55), run_time=0.9)
        self.until_phrase("Սահմանը զրո է")
        p.eps.go(0.2, 2.4)
        p.delta.go(0.2, 2.4)
        v = VGroup(self.verdict(W["zero"], -1.95), check_mark(46)).arrange(RIGHT, buff=0.25)
        put(v, PX, -1.95)
        self.play(*self.rows(v), run_time=0.7)
        self.until_phrase("մեկ գնահատականը բավական է")
        ways = [p.way(g, f3, width=3.8) for g in (straight(28.0, both=False), [parabola(-1)], [bent(215.0, 65.0)])]
        for w in ways:
            w.lift = Track(self, 1.0)
        self.play(*[a for w, s in zip(ways, (2.3, 2.5, 3.0)) for a in self.walk(w, s)], *self.subtitle(W["one_bound"]), run_time=0.7)
        self.finish_beat()
        self.wait(0.5)
        self.leave(self.chain)

    # ================================================================ the student's turn

    def b_task_ask(self):
        self.beat("task_ask")
        old = self.p
        views = dict(VIEWS["M"])
        self.two = [Picture(self, fn=f, unit_=0.9, pool=700, weight=0.8, x=x, y=0.76, **views) for f, x in ((f_p, -3.45), (f_q, 3.45))]
        for q in self.two:
            q.master.set_value(0.0)
            q.floor.now(), q.hole.now()
        self.until_phrase("ձեր հերթն է")
        head = label(W["your_turn"], 32).move_to([0, 3.55, 0])
        flat = [FadeOut(m) for m in (*self.gone, self.fn, self.ex)]
        self.gone, self.items = [], []
        self.play(old.master.animate.set_value(0.0), *flat, *self.subtitle(None), FadeIn(head), run_time=0.6)
        self.play(*[q.master.animate.set_value(1.0) for q in self.two], run_time=0.5)
        self.remove(old.mob)
        self.until_phrase("նույն հայտարարով")
        fr = [Frac(n, ["x^2", "+", "y^2"], lead=f"{s}(x,y)=", size=42).move_to([x, 2.55, 0]) for s, n, x in
              (("p", ["x^2", "-", "y^2"], -3.45), ("q", ["x^3"], 3.45))]
        self.play(*[FadeIn(m) for g in fr for m in (g.lead, g.bar, g.den)], run_time=0.7)
        self.until_phrase("Առաջինի համարիչը")
        self.play(FadeIn(fr[0].num, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("երկրորդինը")
        self.play(FadeIn(fr[1].num, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Յուրաքանչյուրի մասին ասեք")
        ask = [label(W["exists?"], 25).move_to([x, -0.95, 0]) for x in (-3.45, 3.45)]
        self.play(*[FadeIn(m, shift=UP * 0.08) for m in ask], run_time=0.6)
        names = []                                                       # the two methods as two buttons, the same under both
        for x in (-3.45, 3.45):
            pair = VGroup(*[VGroup(framed(m, 0.13, MUTED), m) for m in (label(W["by_ways"], 24), label(W["by_bound"], 24))])
            names.append(list(pair.arrange(RIGHT, buff=0.3).move_to([x, -1.52, 0])))
        self.until_phrase("երկու ճանապարհո՞վ")
        self.play(*[FadeIn(n[0]) for n in names], run_time=0.5)
        self.until_phrase("թե՞ գնահատականով")
        self.play(*[FadeIn(n[1]) for n in names], run_time=0.5)
        self.until_phrase("Դադար տվեք")
        s = self.stop(THINK)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES["task_ask"])
        self.play(FadeOut(s), run_time=0.3)
        self.task = (head, fr, ask, names)

    def b_task_answer(self):
        self.beat("task_answer")
        a, b = self.two
        head, fr, ask, names = self.task
        self.until_phrase("Առաջինի սահմանը")
        v1 = label(W["no"], 27).move_to([-3.45, -0.95, 0])
        self.play(FadeOut(ask[0]), FadeIn(v1), run_time=0.6)
        self.until_phrase("Բավական է երկու ճանապարհ")
        m1 = names[0][0]
        self.play(m1[0].animate.set_stroke(INK, 4.5), FadeOut(names[0][1]), run_time=0.6)
        self.until_phrase("տանում է մեկի")
        wx, wy = a.way(straight(0.0), f_p, start=1.0), a.way(straight(90.0), f_p, start=1.0)
        for w in (wx, wy):
            w.lift.go(1.0, 1.2, delay=0.0 if w is wx else self.cue("մինուս մեկի"))
        r1 = VGroup(tex("y=0:", 36), tex("1", 36)).arrange(RIGHT, buff=0.25).move_to([-4.6, -2.15, 0])
        r2 = VGroup(tex("x=0:", 36), tex("-1", 36)).arrange(RIGHT, buff=0.25).move_to([-2.4, -2.15, 0])
        self.play(*wx.show(), *wy.to(0.5), FadeIn(r1), run_time=0.7)
        self.until_phrase("մինուս մեկի")
        self.play(*wy.to(1.0), FadeIn(r2), a.net.show(), run_time=0.8)
        self.until_phrase("Երկրորդի սահմանը")
        left = [fr[0], v1, m1[1], r1, r2]
        v2 = label(W["zero"], 27).move_to([3.45, -0.95, 0])
        self.play(a.master.animate.set_value(0.35), *[m.animate.set_opacity(0.35) for m in left], m1[0].animate.set_stroke(opacity=0.35), FadeOut(ask[1]), FadeIn(v2), b.net.show(), run_time=0.8)
        self.until_phrase("պետք է գնահատական")
        m2 = names[1][1]
        self.play(m2[0].animate.set_stroke(INK, 4.5), FadeOut(names[1][0]), run_time=0.6)
        self.until_phrase("իքսն է՝ բազմապատկած")
        out = Frac(["x^2"], ["x^2", "+", "y^2"], lead=["=", "x", r"\cdot"], size=40, gap=0.27)
        first = fr[1]
        goal = VGroup(first.copy(), out).arrange(RIGHT, buff=0.16).move_to([3.45, 2.55, 0])
        fit(goal, 5.5)
        goal.move_to([3.45, 2.55, 0])
        out.shift(UP * (goal[0].bar.get_y() - out.bar.get_y()))
        self.play(first.animate.become(goal[0]), FadeIn(out, shift=LEFT * 0.1), run_time=0.9)
        self.until_phrase("մեկից մեծ չէ")
        around = box(out.den.width + 0.26, out.num.height + out.den.height + 0.42).move_to([out.bar.get_x(), (out.num.get_top()[1] + out.den.get_bottom()[1]) / 2, 0])
        self.allow_overlap(around)
        le = tex(r"\le 1", 36).next_to(around, DOWN, buff=0.12)      # under the frame: it is said of the fraction alone
        self.play(Create(around), FadeIn(le), run_time=0.7)
        self.until_phrase("հեռավորությունից")
        chain = tex(r"|q|\le|x|\le r", 40).move_to([3.45, -2.15, 0])
        strict = tex(r"0<r<\delta=\varepsilon\ \Rightarrow\ |q|\le r<\varepsilon", 36).move_to([3.45, -2.78, 0])
        b.cones.now()
        b.cone.go(180.0, 1.8)
        self.play(FadeIn(chain, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(strict, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        self.wait(1.0)
        self.leave(head, *fr, v1, v2, m1, m2, r1, r2, out, le, around, chain, strict)

    # ================================================================ takeaway, the open question

    def minis(self, s=1.0):
        """The three small pictures of the card."""
        floor = lambda: Ellipse(1.7 * s, 0.62 * s, color=MUTED, stroke_width=1.8)
        thick = 4.5
        a = VGroup(floor(), Line([-0.72 * s, -0.12 * s, 0], [0.72 * s, 0.1 * s, 0], color=INK, stroke_width=thick),
                   Line([-0.3 * s, 0.42 * s, 0], [0.36 * s, 0.72 * s, 0], color=INK, stroke_width=thick))
        rays = [Line(-0.72 * s * np.array([*ray(t), 0]), 0.72 * s * np.array([*ray(t), 0]), color=INK, stroke_width=2.6) for t in (0, 30, 62, 90, 118, 150)]
        x = np.linspace(-0.62, 0.62, 25)
        curve = VMobject(stroke_color=RED, stroke_width=thick).set_points_smoothly([[s * v, 1.6 * s * v * v, 0] for v in x])
        b = VGroup(*rays, curve)
        c = VGroup(*[Line([-0.62 * s, k * 0.55 * s, 0], [0.62 * s, -k * 0.55 * s, 0], color=MUTED, stroke_width=3) for k in (1, -1)],
                   *[Ellipse(1.24 * s, 0.24 * s, color=MUTED, stroke_width=2.4).shift(UP * k * 0.55 * s) for k in (1, -1)],
                   VMobject(stroke_color=BLUE, stroke_width=thick).set_points_smoothly([[-0.66 * s, -0.2 * s, 0], [-0.3 * s, -0.1 * s, 0], [0, 0, 0], [0.3 * s, 0.1 * s, 0], [0.66 * s, 0.2 * s, 0]]))
        return [a, b, c]

    def third_line(self, size):
        return VGroup(label(W["near"], size), tex(r"|f-A|\le r", size * 1.5), tex(r"\Rightarrow", size * 1.5), tex(r"\lim f=A", size * 1.5)).arrange(RIGHT, buff=0.22)

    def b_takeaway(self):
        self.beat("takeaway")
        frame = box(12.6, 5.6, MUTED).move_to([0, 0.35, 0])
        self.allow_overlap(frame)
        pics, ys = self.minis(), (2.05, 0.35, -1.35)
        texts = [label(" ".join(TAKEAWAY[0]), 28), label(" ".join(TAKEAWAY[1]), 28), self.third_line(28)]
        for m, t, y in zip(pics, texts, ys):
            m.move_to([-4.95, y, 0])
            put(t, -3.6, y, 9.5)
        self.play(*self.clear(), *[q.master.animate.set_value(0.0) for q in self.two], FadeIn(frame), run_time=0.55)
        for q in self.two:
            self.remove(q.mob)
        self.until_phrase("Երկու ճանապարհ տանում են")
        self.play(FadeIn(pics[0]), FadeIn(texts[0], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Բոլոր ուղիղները")
        self.play(FadeIn(pics[1]), FadeIn(texts[1], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Կետի մոտ")
        self.play(FadeIn(pics[2]), FadeIn(texts[2], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("սահմանը Ա թիվն է")
        last = framed(texts[2], 0.2)
        self.allow_overlap(last)
        self.play(Create(last), run_time=0.7)
        self.finish_beat()
        self.wait(1.0)
        self.big = [frame, *pics, *texts, last]

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը")
        # the takeaway stays, small, at the left: the same three lines, without the parabola of another function
        frame = box(6.35, 5.3, MUTED).move_to([-3.6, 0.35, 0])
        self.allow_overlap(frame)
        pics, ys = self.minis(0.62), (1.95, 0.35, -1.25)
        texts = [words(TAKEAWAY[0], 22, buff=0.1), words(TAKEAWAY[1], 22, buff=0.1), self.third_line(22)]
        for i, (t, y) in enumerate(zip(texts, ys)):
            pics[i].move_to([-6.1, y, 0])
            put(t, -5.42, y, 4.8)
        pics[1].remove(pics[1][-1])
        rest = [frame, *pics, *texts]
        x = 0.35
        home = put(label(W["home"], 30), x, 2.75, 6.4)
        self.play(*[FadeOut(m) for m in self.big], run_time=0.5)
        self.play(*[FadeIn(m) for m in rest], FadeIn(home), run_time=0.7)
        self.until_phrase("Համարիչը")
        fr = put(Frac(["x", "y^3"], ["x^2", "+", "y^6"], lead="f(x,y)=", size=44), x, 1.65, 6.4)
        self.play(*[FadeIn(m) for m in (fr.lead, fr.bar, fr.num)], run_time=0.6)
        self.until_phrase("հայտարարը")
        self.play(FadeIn(fr.den), run_time=0.6)
        self.until_phrase("Բոլոր ուղիղները")
        t = Ways(x=x, x1=x + 2.35, y=0.6)
        self.play(FadeIn(t.head), *t.row("y=kx", r"\to 0"), *t.row("x=0", "0"), run_time=0.7)
        self.until_phrase("Արդյո՞ք սահմանը")
        ask = put(tex(r"\lim_{(x,y)\to(0,0)} f(x,y)=0\ ?", 42), x, -1.15, 6.4)
        why = put(label(W["justify"], 27), x, -1.9, 6.4)
        say = put(label(W["comments"], 22, MUTED), x, -2.4, 6.4)
        self.play(FadeIn(ask, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(why), FadeIn(say), run_time=0.6)
        self.finish_beat()
        self.wait(2.0)
